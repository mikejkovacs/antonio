#!/usr/bin/env python3
"""
measure_context_tokens.py — the EXACT size of the served artifacts, in real tokens.

The size budgets in `validate_data.py` are absolute real-token numbers (core warn 280K /
fail 300K; slice warn 60K / fail 80K — raised from 45K/50K in W0, 2026-08-17, on the first
measurement of a completed area; served prefix core+slice warn 320K / fail 350K) because
ratios go blind at scale: at 47 areas the compact artifact is ~1.18M tokens, so the old
8%-of-compact slice warn would sit at ~94K — a slice could breach its architecture trigger
and never warn (`notes/spec_ontario_expansion_prereqs.md` §4, R3). `validate_data.py` is
canonical for the budget numbers; keep this file's constants in sync with it.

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
import validate_data as vd  # noqa: E402  — canonical budget constants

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
    ap.add_argument("--write-calibration", action="store_true",
                    help="write the exact per-artifact tok/char factors to "
                         "scripts/fixtures/token_calibration.json for the offline estimator")
    args = ap.parse_args()
    if args.write_calibration and args.estimate:
        sys.stderr.write("--write-calibration needs the API (drop --estimate).\n")
        return 2

    count = None if args.estimate else exact_counter()
    if count is None and not args.estimate:
        sys.stderr.write("No ANTHROPIC_API_KEY — falling back to the calibrated estimate.\n")
    mode = "EXACT (count_tokens)" if count else "ESTIMATED (calibrated factors)"

    def verdict_for(n, warn, fail):
        if warn is None:
            return "— (not budgeted; it is the golden suite's full-context arm)"
        if n > fail:
            return f"FAIL (>{fail:,})"
        if n > warn:
            return f"WARN (>{warn:,})"
        return f"ok ({100.0 * n / fail:.0f}% of the {fail:,} trigger)"

    print(f"CONTEXT SIZE — {mode}, {'built artifacts' if args.built else 'rebuilt from data/'}")
    print(f"{'artifact':<22}{'chars':>10}{'tokens':>10}{'tok/char':>10}  budget")
    core_tokens = None
    slice_tokens = {}
    calibration = {}
    # Budgets are IMPORTED from validate_data.py (canonical) rather than mirrored. They used to
    # be restated here with a "keep in sync" comment, and that comment is the whole failure mode:
    # R1 raised the slice and prefix bands and this file would have gone on reporting the old
    # ones, printing a green budget line against a number nobody was checking any more.
    for label, kind, text in artifacts(args.built):
        n = count(text) if count else bac.real_tokens(text, kind)
        warn, fail = ((vd.SIZE_WARN_CORE_TOKENS, vd.SIZE_FAIL_CORE_TOKENS) if kind == "core"
                      else (vd.SIZE_WARN_SLICE_TOKENS, vd.SIZE_FAIL_SLICE_TOKENS) if kind == "slice"
                      else (None, None))
        if kind == "core":
            core_tokens = n
        elif kind == "slice":
            slice_tokens[label.removeprefix("slice ")] = n
        if count:
            key = label.removeprefix("slice ")
            calibration[key] = {"tok_per_char": round(n / len(text), 5), "chars": len(text),
                                "tokens": n}
        print(f"{label:<22}{len(text):>10,}{n:>10,}{n / len(text):>10.5f}  {verdict_for(n, warn, fail)}")

    # The served prefix (core + that area's slice) is what a family is actually served; nothing
    # checked the sum until W0 added this budget alongside the slice raise.
    if core_tokens is not None and slice_tokens:
        print(f"\nSERVED PREFIX (core + slice) — warn {vd.SIZE_WARN_PREFIX_TOKENS:,} "
              f"/ fail {vd.SIZE_FAIL_PREFIX_TOKENS:,}")
        for slug, n in sorted(slice_tokens.items(), key=lambda kv: -kv[1]):
            total = core_tokens + n
            print(f"{'prefix ' + slug:<22}{'':>10}{total:>10,}{'':>10}  "
                  f"{verdict_for(total, vd.SIZE_WARN_PREFIX_TOKENS, vd.SIZE_FAIL_PREFIX_TOKENS)}")
    if args.write_calibration and calibration:
        import datetime
        import json
        out = {"_measured": datetime.date.today().isoformat(),
               "_source": "claude-sonnet-5 count_tokens via scripts/measure_context_tokens.py "
                          "--write-calibration; read by build_alpha_context.real_tokens",
               "factors": calibration}
        bac.TOKEN_CALIBRATION.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
        print(f"\nwrote {bac.TOKEN_CALIBRATION.relative_to(bac.ROOT)} — {len(calibration)} artifacts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
