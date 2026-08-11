#!/usr/bin/env python3
"""
measure_context_tokens.py — the EXACT size of the served artifacts, in real tokens.

The size budgets in `validate_data.py` are absolute real-token numbers (core warn 280K /
fail 300K; slice warn 45K / fail 50K) because ratios go blind at scale: at 47 areas the
compact artifact is ~1.18M tokens, so the old 8%-of-compact slice warn would sit at ~94K —
a slice could breach its 50K architecture trigger and never warn
(`notes/spec_ontario_expansion_prereqs.md` §4, R3).

That only works if "tokens" means real tokens. chars/4 understates these artifacts by ~54%
(memory `golden-run-cost-forecasting`), so this script asks the model's own tokenizer via the
free `count_tokens` endpoint. Verified 2026-08-11 against production: the API count and the
Neon cache-write rows agree to within ~5 tokens (core 235,652 vs 235,650 written cold; peel
13,436 vs 13,431; hamilton 28,041 vs 28,036), so this IS the wire number, not a proxy.

`validate_data.py` runs on a pre-commit hook and in CI, where there is neither network nor a
key, so it uses the calibrated chars→token factors in `build_alpha_context.TOKENS_PER_CHAR`
(accurate to +0/+6%, erring high). Run THIS script when a number has to be exact: a gate, a
close-out record, a wave's budget report, or to re-calibrate those factors after a change to
what the artifacts contain.

Usage:
    python3 scripts/measure_context_tokens.py              # exact, via the API (needs a key)
    python3 scripts/measure_context_tokens.py --estimate   # offline, the calibrated factors
    python3 scripts/measure_context_tokens.py --built      # measure the built artifacts on
                                                           # disk instead of rebuilding
Exit 0 always — this reports, it does not gate. The gate is validate_data.py.
"""
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_alpha_context as bac  # noqa: E402
import shard_classify  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MODEL = "claude-sonnet-5"


def artifacts(built: bool) -> list:
    """[(label, kind, text)] in report order: core, then each slice, then compact."""
    if built:
        out = [("core", "core", (ROOT / bac.CORE_FILENAME).read_text(encoding="utf-8"))]
        for slug in shard_classify.area_slugs():
            out.append((f"slice {slug}", "slice",
                        (ROOT / bac.SLICE_FILENAME.format(slug=slug)).read_text(encoding="utf-8")))
        out.append(("compact", "compact", (ROOT / "alpha_context_compact.txt").read_text(encoding="utf-8")))
        return out
    out = [("core", "core", bac.build_core())]
    out += [(f"slice {slug}", "slice", bac.build_slice(slug)) for slug in shard_classify.area_slugs()]
    out.append(("compact", "compact", bac.build_compact()))
    return out


def exact_counter():
    """A text -> token-count function backed by the count_tokens endpoint, or None if no key."""
    try:
        from dotenv import load_dotenv
        load_dotenv(ROOT / ".env")
    except ImportError:
        pass
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        return None
    import anthropic
    client = anthropic.Anthropic(api_key=key)

    def count(text: str) -> int:
        return client.messages.count_tokens(
            model=MODEL, messages=[{"role": "user", "content": text}]).input_tokens
    return count


def main():
    ap = argparse.ArgumentParser(description="Measure the served artifacts in real tokens.")
    ap.add_argument("--estimate", action="store_true",
                    help="skip the API; use the calibrated chars→token factors")
    ap.add_argument("--built", action="store_true",
                    help="measure the committed artifacts on disk rather than rebuilding")
    args = ap.parse_args()

    count = None if args.estimate else exact_counter()
    if count is None and not args.estimate:
        sys.stderr.write("No ANTHROPIC_API_KEY — falling back to the calibrated estimate.\n")
    mode = "EXACT (count_tokens)" if count else "ESTIMATED (calibrated factors)"

    print(f"CONTEXT SIZE — {mode}, {'built artifacts' if args.built else 'rebuilt from data/'}")
    print(f"{'artifact':<22}{'chars':>10}{'tokens':>10}{'tok/char':>10}  budget")
    for label, kind, text in artifacts(args.built):
        n = count(text) if count else bac.real_tokens(text, kind)
        warn, fail = ((280_000, 300_000) if kind == "core"
                      else (45_000, 50_000) if kind == "slice" else (None, None))
        if warn is None:
            verdict = "— (not budgeted; it is the golden suite's full-context arm)"
        elif n > fail:
            verdict = f"FAIL (>{fail:,})"
        elif n > warn:
            verdict = f"WARN (>{warn:,})"
        else:
            verdict = f"ok ({100.0 * n / fail:.0f}% of the {fail:,} trigger)"
        print(f"{label:<22}{len(text):>10,}{n:>10,}{n / len(text):>10.5f}  {verdict}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
