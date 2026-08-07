#!/usr/bin/env python3
"""
Run the golden test scenarios against the V1 alpha system.

Scenarios are imported from scripts/golden_scenarios.py (THE SINGLE SOURCE OF TRUTH;
golden_test_scenarios.md is generated from it by gen_scenarios_doc.py). For each scenario:
1. Loads alpha_context_compact.txt as the system prompt
2. Constructs the user message(s): family context + user query
3. Calls Anthropic API (Claude Opus 4.8)
4. Captures the response(s)
5. Writes all results to golden_test_results.json for downstream grading

SINGLE-TURN scenarios (user_query) → one API call, flat result record.
MULTI-TURN scenarios (turns=[...]) → the conversation is THREADED: each turn's user
message is appended after the prior assistant reply, so later turns see the real history.
The result record carries a per-turn list so the grader can grade each turn.

Setup:
  1. Create .env at the project root with: ANTHROPIC_API_KEY=sk-ant-...
  2. pip install anthropic python-dotenv
  3. python3 scripts/run_golden_tests.py

Output:
  golden_test_results.json  — structured results for grading
  (also prints summary to stderr)
"""
import json
import os
import sys
import time
from pathlib import Path

try:
    from anthropic import Anthropic
except ImportError:
    sys.stderr.write(
        "ERROR: `anthropic` package not installed. Run:\n"
        "    pip3 install anthropic python-dotenv\n"
    )
    sys.exit(1)

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from golden_scenarios import SCENARIOS  # noqa: E402  (the single source)

try:
    from dotenv import load_dotenv
    env_file = ROOT / ".env"
    sys.stderr.write("Loading env from: " + str(env_file) + " (exists=" + str(env_file.exists()) + ")\n")
    loaded = load_dotenv(env_file, override=True)
    sys.stderr.write("load_dotenv returned: " + str(loaded) + "\n")
    _k = os.environ.get("ANTHROPIC_API_KEY")
    sys.stderr.write("After load: key set=" + str(bool(_k)) + ", length=" + str(len(_k) if _k else 0) + "\n")
except ImportError:
    sys.stderr.write(
        "WARNING: `python-dotenv` not installed. ANTHROPIC_API_KEY must be set in shell env.\n"
        "(To load from .env automatically: pip3 install python-dotenv)\n"
    )
CONTEXT_PATH = ROOT / "alpha_context_compact.txt"
RESULTS_PATH = ROOT / "golden_test_results.json"

# Kept in lockstep with web/app/api/chat/route.ts (same model, same max tokens,
# same thinking mode) — the clean-eval rule: grade the exact configuration that
# serves real caregivers.
MODEL = "claude-sonnet-5"
MAX_TOKENS = 16000

# Thinking mode. This MUST be stated explicitly rather than left to the model
# default, because the default FLIPPED between model generations: omitting
# `thinking` runs WITHOUT thinking on claude-opus-4-8, but runs adaptive
# thinking on claude-sonnet-5. Leaving it unset silently made every
# Opus-vs-Sonnet comparison thinking-off vs thinking-on — a confound that cost
# a full run to notice (2026-08-07). "disabled" | "adaptive".
THINKING = "disabled"

# Per-model rates ($/M tokens, input/output) for the run-cost estimate. This
# used to hardcode the Opus rates, which silently overstated every non-Opus run
# by ~2x. The dashboard is still the source of truth; this is a sanity check.
PRICING = {
    # Sonnet 5 intro pricing ($2/$10) runs through 2026-08-31, then $3/$15.
    "claude-sonnet-5": (2.0, 10.0),
    "claude-sonnet-4-6": (3.0, 15.0),
    "claude-opus-4-8": (5.0, 25.0),
    "claude-opus-4-7": (5.0, 25.0),
    "claude-opus-5": (5.0, 25.0),
    "claude-haiku-4-5": (1.0, 5.0),
}
FALLBACK_PRICING = (5.0, 25.0)  # unknown model → assume Opus-tier, i.e. don't under-quote


def cached_system(system_prompt: str):
    """System prompt as a single cacheable block. The ~245K-token prefix is identical
    across every call in a run, so the first call writes the cache and the rest read it
    (~10% of input cost) — an ~85% saving. Caching is transparent to generation, so it
    does NOT change model outputs (no eval confound)."""
    return [{"type": "text", "text": system_prompt, "cache_control": {"type": "ephemeral"}}]


def thinking_param():
    """The `thinking` kwarg for this run. Always sent explicitly — see THINKING."""
    return {"type": "adaptive"} if THINKING == "adaptive" else {"type": "disabled"}


def usage_of(response):
    """Extract token usage incl. cache metrics (fields may be absent on older SDKs)."""
    u = response.usage
    return {
        "input_tokens": u.input_tokens,
        "output_tokens": u.output_tokens,
        "cache_read_input_tokens": getattr(u, "cache_read_input_tokens", 0) or 0,
        "cache_creation_input_tokens": getattr(u, "cache_creation_input_tokens", 0) or 0,
    }


def first_user_message(scenario: dict, query: str) -> str:
    """Turn-0 message: family context prepended once, then the query."""
    return (
        f"[Family context: {scenario['family_context']}]\n\n"
        f"User asks: {query}"
    )


def parse_args(argv):
    """Minimal flag parsing: --ids 3,16  --out path.json  --model ID  --max-tokens N"""
    ids = None
    out = None
    model = None
    max_tokens = None
    thinking = None
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--ids" and i + 1 < len(argv):
            ids = [int(x) for x in argv[i + 1].replace(" ", "").split(",") if x]
            i += 2
        elif a.startswith("--ids="):
            ids = [int(x) for x in a.split("=", 1)[1].replace(" ", "").split(",") if x]
            i += 1
        elif a == "--out" and i + 1 < len(argv):
            out = argv[i + 1]
            i += 2
        elif a.startswith("--out="):
            out = a.split("=", 1)[1]
            i += 1
        elif a == "--model" and i + 1 < len(argv):
            model = argv[i + 1]
            i += 2
        elif a.startswith("--model="):
            model = a.split("=", 1)[1]
            i += 1
        elif a == "--max-tokens" and i + 1 < len(argv):
            max_tokens = int(argv[i + 1])
            i += 2
        elif a.startswith("--max-tokens="):
            max_tokens = int(a.split("=", 1)[1])
            i += 1
        elif a == "--thinking" and i + 1 < len(argv):
            thinking = argv[i + 1]
            i += 2
        elif a.startswith("--thinking="):
            thinking = a.split("=", 1)[1]
            i += 1
        else:
            sys.stderr.write(f"WARNING: ignoring unrecognized arg: {a}\n")
            i += 1
    return ids, out, model, max_tokens, thinking


def run_single(client, system_prompt, sc):
    """One-shot scenario. Returns a flat result record (backward-compatible shape)."""
    user_message = first_user_message(sc, sc["user_query"])
    t0 = time.time()
    response = client.messages.create(
        model=MODEL, max_tokens=MAX_TOKENS, system=cached_system(system_prompt),
        thinking=thinking_param(),
        messages=[{"role": "user", "content": user_message}],
    )
    duration = time.time() - t0
    text = "".join(b.text for b in response.content if b.type == "text")
    u = usage_of(response)
    sys.stderr.write(
        f"     OK ({duration:.1f}s, {u['input_tokens']} in / {u['output_tokens']} out / "
        f"cache {u['cache_read_input_tokens']} read, {u['cache_creation_input_tokens']} write)\n"
    )
    return {
        "id": sc["id"], "title": sc["title"],
        "family_context": sc["family_context"], "user_query": sc["user_query"],
        "response": text, "duration_seconds": round(duration, 2),
        **u, "stop_reason": response.stop_reason,
        "model": MODEL, "thinking": THINKING, "max_tokens": MAX_TOKENS,
    }


def run_multi(client, system_prompt, sc):
    """Multi-turn scenario: thread the conversation across turns. Returns a record with
    a per-turn list. `response` (top-level) = the LAST turn's text, so the universal
    guards still apply to a flat read if needed."""
    messages = []
    turn_records = []
    total_in = total_out = total_cr = total_cw = 0
    for i, turn in enumerate(sc["turns"]):
        q = turn["user_query"]
        content = first_user_message(sc, q) if i == 0 else f"User asks: {q}"
        messages.append({"role": "user", "content": content})
        t0 = time.time()
        response = client.messages.create(
            model=MODEL, max_tokens=MAX_TOKENS, system=cached_system(system_prompt),
            thinking=thinking_param(), messages=messages,
        )
        duration = time.time() - t0
        text = "".join(b.text for b in response.content if b.type == "text")
        messages.append({"role": "assistant", "content": text})
        u = usage_of(response)
        total_in += u["input_tokens"]; total_out += u["output_tokens"]
        total_cr += u["cache_read_input_tokens"]; total_cw += u["cache_creation_input_tokens"]
        sys.stderr.write(
            f"       turn {i}: OK ({duration:.1f}s, {u['input_tokens']} in / {u['output_tokens']} out / "
            f"cache {u['cache_read_input_tokens']} read, {u['cache_creation_input_tokens']} write)\n"
        )
        turn_records.append({
            "turn": i, "user_query": q, "response": text,
            "duration_seconds": round(duration, 2), **u,
            "stop_reason": response.stop_reason,
        })
    return {
        "id": sc["id"], "title": sc["title"], "family_context": sc["family_context"],
        "multi_turn": True, "turns": turn_records,
        "response": turn_records[-1]["response"] if turn_records else "",
        "input_tokens": total_in, "output_tokens": total_out,
        "cache_read_input_tokens": total_cr, "cache_creation_input_tokens": total_cw,
        "model": MODEL, "thinking": THINKING, "max_tokens": MAX_TOKENS,
    }


def main():
    global MODEL, MAX_TOKENS, THINKING
    ids, out, model, max_tokens, thinking = parse_args(sys.argv[1:])
    if model is not None:
        MODEL = model
    if max_tokens is not None:
        MAX_TOKENS = max_tokens
    if thinking is not None:
        if thinking not in ("adaptive", "disabled"):
            sys.stderr.write(f"ERROR: --thinking must be 'adaptive' or 'disabled', got {thinking!r}\n")
            sys.exit(1)
        THINKING = thinking

    scenarios = SCENARIOS
    results_path = RESULTS_PATH
    if ids is not None:
        known = {sc["id"] for sc in SCENARIOS}
        unknown = [i for i in ids if i not in known]
        if unknown:
            sys.stderr.write(f"ERROR: unknown scenario id(s): {unknown}. Known: {sorted(known)}\n")
            sys.exit(1)
        scenarios = [sc for sc in SCENARIOS if sc["id"] in ids]
        # Don't clobber the full-run results file when running a subset.
        results_path = ROOT / "golden_test_results_subset.json"
    if out is not None:
        results_path = Path(out) if os.path.isabs(out) else (ROOT / out)

    if not CONTEXT_PATH.exists():
        sys.stderr.write(
            f"ERROR: {CONTEXT_PATH} not found.\n"
            f"Run: python3 scripts/build_alpha_context.py --mode=compact > alpha_context_compact.txt\n"
        )
        sys.exit(1)

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        sys.stderr.write(
            "ERROR: ANTHROPIC_API_KEY not set.\n"
            "Either set it in your shell:\n"
            "    export ANTHROPIC_API_KEY=sk-ant-...\n"
            "Or create .env at the project root with:\n"
            "    ANTHROPIC_API_KEY=sk-ant-...\n"
            "And install python-dotenv: pip3 install python-dotenv\n"
        )
        sys.exit(1)

    system_prompt = CONTEXT_PATH.read_text(encoding="utf-8")
    sys.stderr.write(
        f"Loaded alpha context: {len(system_prompt):,} chars "
        f"(~{len(system_prompt)//4:,} tokens estimated)\n"
    )
    if scenarios is not SCENARIOS:
        sys.stderr.write(
            f"Running SUBSET: {len(scenarios)} of {len(SCENARIOS)} tests "
            f"(ids {[sc['id'] for sc in scenarios]}) against {MODEL}...\n\n"
        )
    else:
        sys.stderr.write(f"Running {len(scenarios)} golden tests against {MODEL} "
                         f"(thinking={THINKING}, max_tokens={MAX_TOKENS})...\n\n")

    client = Anthropic(api_key=api_key)
    results = []

    for sc in scenarios:
        kind = "multi-turn" if "turns" in sc else "single"
        sys.stderr.write(f"[{sc['id']:>2}] {sc['title']}  ({kind})\n")
        t0 = time.time()
        try:
            rec = run_multi(client, system_prompt, sc) if "turns" in sc else run_single(client, system_prompt, sc)
            results.append(rec)
        except Exception as e:
            duration = time.time() - t0
            sys.stderr.write(f"     ERROR ({duration:.1f}s): {e}\n")
            results.append({
                "id": sc["id"], "title": sc["title"],
                "family_context": sc["family_context"],
                "user_query": sc.get("user_query"),
                "response": None, "error": str(e),
                "duration_seconds": round(duration, 2),
            })

    results_path.write_text(
        json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    sys.stderr.write(f"\nWrote {results_path}\n")

    # Summary
    n_ok = sum(1 for r in results if r.get("response"))
    n_err = sum(1 for r in results if r.get("error"))
    total_in = sum(r.get("input_tokens", 0) for r in results)
    total_out = sum(r.get("output_tokens", 0) for r in results)
    total_cr = sum(r.get("cache_read_input_tokens", 0) for r in results)
    total_cw = sum(r.get("cache_creation_input_tokens", 0) for r in results)
    # Rough cost estimate at THIS run's model rates (cache write 1.25x, cache read 0.1x).
    # The dashboard is the source of truth.
    in_rate, out_rate = PRICING.get(MODEL, FALLBACK_PRICING)
    known = MODEL in PRICING
    BASE_IN, OUT = in_rate / 1e6, out_rate / 1e6
    est = total_in * BASE_IN + total_cw * BASE_IN * 1.25 + total_cr * BASE_IN * 0.10 + total_out * OUT
    rate_note = f"{MODEL} @ ${in_rate:g}/${out_rate:g} per M" + ("" if known else ", ASSUMED — model not in PRICING")
    sys.stderr.write(
        f"\nSummary: {n_ok} responses, {n_err} errors. "
        f"Tokens: {total_in:,} in / {total_out:,} out / cache {total_cr:,} read + {total_cw:,} write.\n"
        f"Cache hit rate: {(100*total_cr/(total_cr+total_cw)) if (total_cr+total_cw) else 0:.0f}% of cacheable input read from cache.\n"
        f"Rough cost estimate: ${est:.2f}  ({rate_note}; dashboard is authoritative)\n"
    )


if __name__ == "__main__":
    main()
