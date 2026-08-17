#!/usr/bin/env python3
"""
Run the golden test scenarios against the V1 alpha system.

Scenarios are imported from scripts/golden_scenarios.py (THE SINGLE SOURCE OF TRUTH;
golden_test_scenarios.md is generated from it by gen_scenarios_doc.py). For each scenario:
1. Assembles the system prompt for the chosen --context-mode
2. Constructs the user message(s): family context + user query
3. Calls the Anthropic API
4. Captures the response(s)
5. Writes all results to golden_test_results.json for downstream grading

CONTEXT MODES — the arms of a context gate (notes/retrieval_design.md §5):
  --context-mode=full     alpha_context_compact.txt as one cached block. The original
                          control arm: everything, undivided.
  --context-mode=sharded  alpha_context_core.txt plus the scenario's area slice(s), as
                          separate system blocks with a cache breakpoint on the core and
                          on the last slice — the same shape web/lib/context.ts sends.
  --context-mode=wave     core plus EVERY area named in --wave-areas, merged into ONE
                          cached block, identically for every scenario. The WAVE CONTROL
                          ARM. See below.

THE WAVE CONTROL ARM (added 2026-08-12, E0b — `notes/spec_ontario_expansion_prereqs.md` §4.2)

  `full` dies as coverage grows: the compact artifact at 47 service areas is projected at
  0.8M–1.2M tokens and straddles the model's window (risk R5). But the control never needed
  to be the WHOLE corpus. What full-vs-sharded proves is *"does a sliced context answer as
  well as one holding everything the scenarios touch?"* — and that does not require the
  other 40 areas to be present.

  So a wave's control is **core + the areas under test**, in one undivided block. It stays
  under the window forever, because a wave is bounded, and it is arguably the better
  control: the comparison stops being padded with regions no scenario references.

      python3 scripts/run_golden_tests.py --context-mode wave \
          --wave-areas ottawa,durham,waterloo,london,niagara,toronto --out arm_control.json
      python3 scripts/run_golden_tests.py --context-mode sharded --out arm_wave.json

  The area set is STAMPED into every result record as `wave_areas`, and `context_digest`
  hashes the exact bytes. `diff_golden_arms.py` reads both: a control that does not hold
  every area the treatment attaches is thinner than the treatment, which inverts what the
  gate is measuring, and it says so rather than quietly comparing them.

The two arms must differ in NOTHING but the context. Same model, same max_tokens, same
thinking mode, same scenarios, same assertions; the stamped config inside the results file
is what proves it, not the command line you believe you typed.

Which slice a sharded run attaches comes from the scenario's `area` field: a slug attaches
deterministically, None means core-only, and "auto" runs the production locale matcher
(scripts/locale_match.py, held in lockstep with web/lib/locale.ts by
scripts/check_locale_parity.py) over the conversation as it grows. Scenarios with an
explicit slug are ALSO run past the matcher as an advisory cross-check — a mismatch is
printed, never enforced, because the gate is measuring the context and not the matcher.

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
import hashlib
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
import locale_match  # noqa: E402  (the mirror of web/lib/locale.ts)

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
CORE_PATH = ROOT / "alpha_context_core.txt"
RESULTS_PATH = ROOT / "golden_test_results.json"

CONTEXT_MODE = "full"     # "full" | "sharded" | "wave" — see the module docstring
CONTEXT_MODES = ("full", "sharded", "wave")
WAVE_AREAS = []           # the wave control arm's area set; empty in every other mode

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


def _read(path):
    if not path.exists():
        sys.stderr.write(
            f"ERROR: {path} not found.\nRun: sh scripts/regenerate_artifacts.sh\n")
        sys.exit(1)
    return path.read_text(encoding="utf-8")


_slice_cache = {}


def slice_text(area: str) -> str:
    if area not in _slice_cache:
        _slice_cache[area] = _read(ROOT / f"alpha_context_slice_{area}.txt")
    return _slice_cache[area]


def wave_context() -> str:
    """The wave control arm's single block: core plus every area under test, concatenated in
    canonical slice order. Built once and cached — it is identical for every scenario, which
    is the point: the control holds everything the wave's scenarios could touch, so the only
    thing the treatment varies is which of it a given family actually reads."""
    if "_" not in _slice_cache:
        _slice_cache["_"] = "\n".join([_read(CORE_PATH)] + [slice_text(a) for a in WAVE_AREAS])
    return _slice_cache["_"]


def cached_system(areas=()):
    """The system prefix for one call, as the API's block list.

    full mode    one block: the whole compact artifact.
    wave mode    one block: core + every area under test (the wave control arm).
    sharded mode the core block plus one block per attached slice, in canonical order.

    A cache_control breakpoint goes on the FIRST block and on the LAST — the same two
    breakpoints web/lib/context.ts sends, so the arm exercises the real cache cascade
    rather than a flattened approximation of it. Every call in a run shares the core
    block, so the first call writes it and the rest read it at ~10% of input cost.
    Caching is transparent to generation and does NOT change model outputs (no eval
    confound); the block SPLIT is not, which is exactly why it is graded.
    """
    if CONTEXT_MODE == "full":
        return [{"type": "text", "text": _read(CONTEXT_PATH),
                 "cache_control": {"type": "ephemeral"}}]
    if CONTEXT_MODE == "wave":
        return [{"type": "text", "text": wave_context(),
                 "cache_control": {"type": "ephemeral"}}]

    blocks = [{"type": "text", "text": _read(CORE_PATH)}]
    blocks += [{"type": "text", "text": slice_text(a)} for a in areas]
    blocks[0]["cache_control"] = {"type": "ephemeral"}
    blocks[-1]["cache_control"] = {"type": "ephemeral"}
    return blocks


_CONTEXT_DIGEST = {}


def context_digest(areas=()) -> str:
    """A short hash of the EXACT served bytes this call used — core, plus each attached slice.

    The clean-eval rule is "grade the configuration you think you graded", and until 2026-08-11
    the stamped config could not express the thing E0's gate actually varied. Both of E0's arms
    ran `--context-mode sharded`; what differed was the ARTIFACT (cross-area rows promoted to
    core vs duplicated into slices, then counts in core vs out). `diff_golden_arms.py` saw two
    identical mode strings and reported "nothing was compared" — a false alarm, but the same
    check would stay silent on a REAL accident: re-running one arm twice against unchanged
    artifacts and reading the churn as a result.

    So the arm stamps what it served. Comparing digests answers "did these two runs actually
    see different bytes?" mechanically, which the mode string only ever approximated. Every
    wave gate from here on gets this for free.
    """
    key = tuple(areas)
    if key not in _CONTEXT_DIGEST:
        h = hashlib.sha256()
        if CONTEXT_MODE == "full":
            h.update(_read(CONTEXT_PATH).encode("utf-8"))
        elif CONTEXT_MODE == "wave":
            h.update(wave_context().encode("utf-8"))
        else:
            h.update(_read(CORE_PATH).encode("utf-8"))
            for a in areas:
                h.update(slice_text(a).encode("utf-8"))
        _CONTEXT_DIGEST[key] = h.hexdigest()[:16]
    return _CONTEXT_DIGEST[key]


def scenario_areas(sc: dict, history=()) -> list:
    """The slices this scenario's sharded arm attaches, in canonical order.

    `history` is the conversation so far as [{"role","content"}, ...] — used only when the
    scenario's area is "auto", where the production matcher decides, exactly as it does on
    a live turn (recomputed from the whole history, never accumulated in a variable)."""
    if CONTEXT_MODE == "full":
        return []
    if CONTEXT_MODE == "wave":
        # Every call in the control arm serves the same bytes: core + the whole wave. The
        # record says what was SERVED, not what a matcher would have picked.
        return list(WAVE_AREAS)
    area = sc.get("area")
    if area == "auto":
        return locale_match.detect_areas(list(history))
    if area is None:
        return []
    return [area] if isinstance(area, str) else list(area)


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
    """Minimal flag parsing: --ids 3,16  --out path.json  --model ID  --max-tokens N
    --thinking adaptive|disabled  --context-mode full|sharded|wave
    --wave-areas slug,slug,...  --observe-wire"""
    ids = None
    out = None
    model = None
    max_tokens = None
    thinking = None
    context_mode = None
    wave_areas = None
    observe_wire = False
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--context-mode" and i + 1 < len(argv):
            context_mode = argv[i + 1]
            i += 2
        elif a.startswith("--context-mode="):
            context_mode = a.split("=", 1)[1]
            i += 1
        elif a == "--wave-areas" and i + 1 < len(argv):
            wave_areas = argv[i + 1]
            i += 2
        elif a.startswith("--wave-areas="):
            wave_areas = a.split("=", 1)[1]
            i += 1
        elif a == "--observe-wire":
            observe_wire = True
            i += 1
        elif a == "--ids" and i + 1 < len(argv):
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
    return ids, out, model, max_tokens, thinking, context_mode, wave_areas, observe_wire


def with_locale_signal(messages: list, areas: list) -> list:
    """Production's per-request LOCATION NOTE, reproduced for the gate.

    Since session S1 the chat route appends a one-line note to the last user message when no
    slice could be attached and the family nonetheless named a place — an Ontario
    municipality we do not serve, an ambiguous name, or something a speech-to-text pass
    appears to have mangled (web/lib/locale.ts detectLocale, app/api/chat/route.ts).

    It is reproduced here on the SAME condition production uses — only when the arm attaches
    no slice — because a gate that graded turns production never sends is a gate on a system
    nobody ships. It rides in the message stream, after the cached blocks, so it costs the
    prefix nothing and the cache cascade is untouched."""
    if areas:
        return messages
    signal = locale_match.detect_locale(list(messages))["signal"]
    if not signal:
        return messages
    out = [dict(m) for m in messages]
    out[-1]["content"] = out[-1]["content"] + "\n\n" + signal
    return out


def run_single(client, sc):
    """One-shot scenario. Returns a flat result record (backward-compatible shape)."""
    user_message = first_user_message(sc, sc["user_query"])
    messages = [{"role": "user", "content": user_message}]
    areas = scenario_areas(sc, messages)
    t0 = time.time()
    response = client.messages.create(
        model=MODEL, max_tokens=MAX_TOKENS, system=cached_system(areas),
        thinking=thinking_param(),
        messages=with_locale_signal(messages, areas),
    )
    duration = time.time() - t0
    text = "".join(b.text for b in response.content if b.type == "text")
    u = usage_of(response)
    sys.stderr.write(
        f"     OK ({duration:.1f}s, {u['input_tokens']} in / {u['output_tokens']} out / "
        f"cache {u['cache_read_input_tokens']} read, {u['cache_creation_input_tokens']} write"
        f"{'' if CONTEXT_MODE == 'full' else ' / slices ' + (','.join(areas) or 'core-only')})\n"
    )
    return {
        "id": sc["id"], "title": sc["title"],
        "family_context": sc["family_context"], "user_query": sc["user_query"],
        "response": text, "duration_seconds": round(duration, 2),
        **u, "stop_reason": response.stop_reason,
        "model": MODEL, "thinking": THINKING, "max_tokens": MAX_TOKENS,
        "context_mode": CONTEXT_MODE, "areas": areas,
        "wave_areas": list(WAVE_AREAS),
        "context_digest": context_digest(areas),
    }


def run_multi(client, sc):
    """Multi-turn scenario: thread the conversation across turns. Returns a record with
    a per-turn list. `response` (top-level) = the LAST turn's text, so the universal
    guards still apply to a flat read if needed."""
    messages = []
    turn_records = []
    turn_areas = []
    total_in = total_out = total_cr = total_cw = 0
    for i, turn in enumerate(sc["turns"]):
        q = turn["user_query"]
        content = first_user_message(sc, q) if i == 0 else f"User asks: {q}"
        messages.append({"role": "user", "content": content})
        # Recomputed from the whole history before EVERY turn, exactly as the chat route
        # does — which is what makes a mid-conversation slice attach (test 47) observable
        # here at all.
        areas = scenario_areas(sc, messages)
        turn_areas.append(areas)
        t0 = time.time()
        response = client.messages.create(
            model=MODEL, max_tokens=MAX_TOKENS, system=cached_system(areas),
            thinking=thinking_param(), messages=with_locale_signal(messages, areas),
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
            "stop_reason": response.stop_reason, "areas": areas,
        })
    return {
        "id": sc["id"], "title": sc["title"], "family_context": sc["family_context"],
        "multi_turn": True, "turns": turn_records,
        "response": turn_records[-1]["response"] if turn_records else "",
        "input_tokens": total_in, "output_tokens": total_out,
        "cache_read_input_tokens": total_cr, "cache_creation_input_tokens": total_cw,
        "model": MODEL, "thinking": THINKING, "max_tokens": MAX_TOKENS,
        "context_mode": CONTEXT_MODE, "areas": turn_areas[-1] if turn_areas else [],
        "wave_areas": list(WAVE_AREAS),
        "context_digest": context_digest(turn_areas[-1] if turn_areas else []),
    }


def observe_wire_probe(scenarios):
    """Print the OUTGOING REQUEST SHAPE for a few scenarios and exit. No network, $0.

    The point is the same one lib/anthropic.ts makes on the web side: two config bugs
    shipped to real caregivers because reading the source proved nothing. A malformed
    request would grade the wrong thing invisibly — which is how Session 1 burned two
    paid runs — so the request is observed BEFORE the gate is authorised, not after it
    disappoints. A stub transport captures the body the SDK would have sent and returns a
    canned 401, so nothing is billed and nothing leaves the machine."""
    import httpx
    seen = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(json.loads(request.content))
        # A canned SUCCESS, not an error: a multi-turn scenario has to get past turn 0 for
        # the mid-conversation slice attach to be observable at all, which is the single
        # most important shape to see before paying for the gate.
        return httpx.Response(200, json={
            "id": "msg_wire_probe", "type": "message", "role": "assistant", "model": MODEL,
            "content": [{"type": "text", "text": "(wire probe — no model was called)"}],
            "stop_reason": "end_turn", "stop_sequence": None,
            "usage": {"input_tokens": 0, "output_tokens": 0},
        })

    client = Anthropic(api_key="wire-probe", http_client=httpx.Client(transport=httpx.MockTransport(handler)))
    sys.stderr.write(f"\nWIRE PROBE — context-mode={CONTEXT_MODE}, no API calls\n\n")
    for sc in scenarios:
        try:
            run_multi(client, sc) if "turns" in sc else run_single(client, sc)
        except Exception:
            pass  # the canned 401 is expected; the body is already captured
    ok = True
    for sc, body in zip([s for s in scenarios for _ in range(len(s.get("turns", [1])))], seen):
        system = body.get("system") or []
        marks = [bool(b.get("cache_control")) for b in system]
        sizes = [len(b.get("text", "")) for b in system]
        expected = 2 if len(system) > 1 else 1
        good = (body.get("thinking") == {"type": "disabled"}
                and body.get("model") == MODEL
                and marks and marks[0] and marks[-1] and sum(marks) == expected)
        ok = ok and good
        sys.stderr.write(
            f"  [{sc['id']:>2}] {'OK ' if good else 'BAD'} model={body.get('model')} "
            f"thinking={body.get('thinking')} max_tokens={body.get('max_tokens')} "
            f"system_blocks={len(system)} breakpoints={marks} block_chars={sizes}\n")
    sys.stderr.write("\n" + ("WIRE PROBE OK — request shape is what the seam intends\n"
                             if ok else "WIRE PROBE FAILED — do NOT start a paid run\n"))
    sys.exit(0 if ok else 1)


def main():
    global MODEL, MAX_TOKENS, THINKING, CONTEXT_MODE, WAVE_AREAS
    ids, out, model, max_tokens, thinking, context_mode, wave_areas, observe_wire = parse_args(sys.argv[1:])
    if model is not None:
        MODEL = model
    if max_tokens is not None:
        MAX_TOKENS = max_tokens
    if thinking is not None:
        if thinking not in ("adaptive", "disabled"):
            sys.stderr.write(f"ERROR: --thinking must be 'adaptive' or 'disabled', got {thinking!r}\n")
            sys.exit(1)
        THINKING = thinking
    if context_mode is not None:
        if context_mode not in CONTEXT_MODES:
            sys.stderr.write(f"ERROR: --context-mode must be one of {CONTEXT_MODES}, "
                             f"got {context_mode!r}\n")
            sys.exit(1)
        CONTEXT_MODE = context_mode
    if wave_areas is not None:
        WAVE_AREAS = [s.strip() for s in wave_areas.split(",") if s.strip()]
    if CONTEXT_MODE == "wave":
        # A wave control arm with no areas is just the core, which is not a control for
        # anything — and an unbuilt slice must fail here, not halfway through a paid run.
        if not WAVE_AREAS:
            sys.stderr.write("ERROR: --context-mode wave needs --wave-areas slug,slug,... "
                             "(the areas under test, plus this wave's retro area)\n")
            sys.exit(1)
        known = locale_match._load()["area_slugs"]
        unknown = [a for a in WAVE_AREAS if a not in known]
        if unknown:
            sys.stderr.write(f"ERROR: unknown area slug(s) {unknown}. Built areas: {known}\n")
            sys.exit(1)
        WAVE_AREAS = [a for a in known if a in WAVE_AREAS]     # canonical slice order
    elif WAVE_AREAS:
        sys.stderr.write(f"ERROR: --wave-areas is only meaningful with --context-mode wave "
                         f"(got mode {CONTEXT_MODE!r})\n")
        sys.exit(1)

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

    if observe_wire:
        observe_wire_probe(scenarios if ids is not None else
                           [sc for sc in SCENARIOS if sc["id"] in (1, 20, 47)])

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

    if CONTEXT_MODE == "full":
        sys.stderr.write(
            f"Context mode FULL — alpha_context_compact.txt, {len(_read(CONTEXT_PATH)):,} chars\n")
    elif CONTEXT_MODE == "wave":
        sys.stderr.write(
            f"Context mode WAVE (control arm) — core + {len(WAVE_AREAS)} area(s) "
            f"[{','.join(WAVE_AREAS)}] as ONE block, {len(wave_context()):,} chars\n")
    else:
        core_chars = len(_read(CORE_PATH))
        sys.stderr.write(
            f"Context mode SHARDED — core {core_chars:,} chars + per-scenario slice(s)\n")
        # Advisory only. Where a scenario pins its area, run the production matcher over
        # the same text and report any disagreement: it is a cheap early warning that the
        # matcher would route a real family differently than the gate assumes, without
        # letting the matcher's judgement decide what the gate measures.
        drift = []
        for sc in scenarios:
            if sc.get("area") in (None, "auto"):
                continue
            q = sc.get("user_query") or sc["turns"][0]["user_query"]
            matched = locale_match.detect_areas(
                [{"role": "user", "content": first_user_message(sc, q)}])
            if matched != [sc["area"]]:
                drift.append(f"    [{sc['id']:>2}] pinned {sc['area']!r}, matcher says {matched}")
        if drift:
            sys.stderr.write("  ADVISORY — matcher disagrees with a pinned area (not enforced):\n"
                             + "\n".join(drift) + "\n")

    if scenarios is not SCENARIOS:
        sys.stderr.write(
            f"Running SUBSET: {len(scenarios)} of {len(SCENARIOS)} tests "
            f"(ids {[sc['id'] for sc in scenarios]}) against {MODEL}...\n\n"
        )
    else:
        sys.stderr.write(f"Running {len(scenarios)} golden tests against {MODEL} "
                         f"(thinking={THINKING}, max_tokens={MAX_TOKENS}, "
                         f"context-mode={CONTEXT_MODE})...\n\n")

    client = Anthropic(api_key=api_key)
    results = []

    for sc in scenarios:
        kind = "multi-turn" if "turns" in sc else "single"
        sys.stderr.write(f"[{sc['id']:>2}] {sc['title']}  ({kind})\n")
        t0 = time.time()
        try:
            rec = run_multi(client, sc) if "turns" in sc else run_single(client, sc)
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
