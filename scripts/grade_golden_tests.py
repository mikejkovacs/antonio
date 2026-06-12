#!/usr/bin/env python3
"""
Grade golden-test results against deterministic, machine-checkable assertions (F14 harness V1).

Reads a results JSON produced by run_golden_tests.py and applies the assertions in
scripts/golden_assertions.py — substring/regex presence (must_include), absence
(must_not_include, incl. universal guards), and length bounds. Prints a per-scenario
PASS/FAIL report and a summary, and exits non-zero if any RUN scenario has a machine FAIL.

This is the regression gate's mechanical half. It does NOT judge tone, warmth, or whether
an answer is genuinely "good" — those are surfaced as human-review reminders (LLM-judge is
deliberately excluded from V1; see golden_assertions.py header). A scenario with only
human-review items reports HUMAN-ONLY (no machine verdict).

Usage:
  python3 scripts/grade_golden_tests.py                                  # grades golden_test_results.json
  python3 scripts/grade_golden_tests.py --results golden_test_results_subset.json
  python3 scripts/grade_golden_tests.py --ids 28,29,30                   # grade only these
  python3 scripts/grade_golden_tests.py --results <f> --quiet            # summary + failures only

Typical loop (confound-free, real model):
  python3 scripts/run_golden_tests.py --ids 28,29,30      # -> golden_test_results_subset.json
  python3 scripts/grade_golden_tests.py --results golden_test_results_subset.json
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from golden_assertions import ASSERTIONS, UNIVERSAL_MUST_NOT  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
DIM = "\033[2m"
BOLD = "\033[1m"
RESET = "\033[0m"


def _supports_color() -> bool:
    return sys.stderr.isatty()


def c(text: str, color: str) -> str:
    return f"{color}{text}{RESET}" if _supports_color() else text


def item_matches(item: dict, text: str):
    """Return (matched: bool, evidence: str|None) for a single assertion item."""
    low = text.lower()
    for lit in item.get("literals", []):
        if lit.lower() in low:
            return True, repr(lit)
    for pat in item.get("rx", []):
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            return True, f"/{pat}/ -> {m.group(0)!r}"
    return False, None


def grade_one(scenario_id: int, response: str):
    """Apply assertions to one response. Returns a dict with verdict + per-item detail."""
    spec = ASSERTIONS.get(scenario_id, {})
    must_include = spec.get("must_include", [])
    must_not = list(spec.get("must_not_include", [])) + UNIVERSAL_MUST_NOT
    max_chars = spec.get("max_chars")
    min_chars = spec.get("min_chars")
    human = spec.get("human", [])

    checks = []  # (ok, kind, desc, detail)

    for item in must_include:
        ok, ev = item_matches(item, response)
        checks.append((ok, "include", item["desc"], ev if ok else "NOT FOUND"))

    for item in must_not:
        matched, ev = item_matches(item, response)
        checks.append((not matched, "exclude", item["desc"], f"matched {ev}" if matched else "absent (ok)"))

    n = len(response)
    if max_chars is not None:
        checks.append((n <= max_chars, "length", f"<= {max_chars} chars (progressive disclosure)", f"{n} chars"))
    if min_chars is not None:
        checks.append((n >= min_chars, "length", f">= {min_chars} chars", f"{n} chars"))

    machine_checks = [c_ for c_ in checks]
    has_machine = len(must_include) > 0 or len(spec.get("must_not_include", [])) > 0 or max_chars or min_chars
    failed = [c_ for c_ in machine_checks if not c_[0]]

    if not has_machine:
        verdict = "HUMAN-ONLY"
    elif failed:
        verdict = "FAIL"
    else:
        verdict = "PASS"

    return {
        "id": scenario_id,
        "verdict": verdict,
        "checks": machine_checks,
        "human": human,
        "n_chars": n,
    }


def main():
    ap = argparse.ArgumentParser(description="Grade golden test results against deterministic assertions.")
    ap.add_argument("--results", default="golden_test_results.json", help="Results JSON path (default: golden_test_results.json)")
    ap.add_argument("--ids", default=None, help="Comma-separated scenario ids to grade (default: all with results)")
    ap.add_argument("--quiet", action="store_true", help="Print only the summary line and any failures")
    args = ap.parse_args()

    results_path = Path(args.results) if Path(args.results).is_absolute() else (ROOT / args.results)
    if not results_path.exists():
        sys.stderr.write(f"ERROR: results file not found: {results_path}\n")
        sys.exit(2)

    results = {r["id"]: r for r in json.loads(results_path.read_text(encoding="utf-8"))}

    only = None
    if args.ids:
        only = {int(x) for x in args.ids.replace(" ", "").split(",") if x}

    ids = sorted(set(ASSERTIONS.keys()) | set(results.keys()))
    if only is not None:
        ids = [i for i in ids if i in only]

    n_pass = n_fail = n_human = n_notrun = 0
    fail_ids = []

    out = sys.stderr
    out.write(c(f"\nGrading {results_path.name}", BOLD) + f"  ({len([i for i in ids if i in results])} of {len(ids)} scenarios have responses)\n")
    out.write("=" * 72 + "\n")

    for sid in ids:
        rec = results.get(sid)
        if rec is None or rec.get("response") in (None, ""):
            n_notrun += 1
            if not args.quiet:
                out.write(f"  {c('• NOT RUN', YELLOW)}  Test {sid} — no response in results file\n")
            continue

        g = grade_one(sid, rec["response"])
        v = g["verdict"]
        if v == "PASS":
            n_pass += 1
            tag = c("✓ PASS", GREEN)
        elif v == "FAIL":
            n_fail += 1
            fail_ids.append(sid)
            tag = c("✗ FAIL", RED)
        else:
            n_human += 1
            tag = c("◦ HUMAN-ONLY", DIM)

        title = rec.get("title", "")
        if args.quiet and v != "FAIL":
            continue

        out.write(f"\n{tag}  Test {sid} — {title}  {DIM if _supports_color() else ''}({g['n_chars']} chars){RESET if _supports_color() else ''}\n")
        for ok, kind, desc, detail in g["checks"]:
            mark = c("  ✓", GREEN) if ok else c("  ✗", RED)
            kindlbl = {"include": "must-incl", "exclude": "must-not ", "length": "length   "}[kind]
            line = f"{mark} [{kindlbl}] {desc}"
            if not ok:
                line += c(f"   — {detail}", RED)
            elif not args.quiet:
                line += c(f"   ({detail})", DIM)
            out.write(line + "\n")
        if g["human"] and not args.quiet:
            out.write(c("    human-review (not auto-graded):\n", DIM))
            for h in g["human"]:
                out.write(c(f"      – {h}\n", DIM))

    out.write("\n" + "=" * 72 + "\n")
    summary = (
        f"{c(str(n_pass)+' PASS', GREEN)}   "
        f"{c(str(n_fail)+' FAIL', RED if n_fail else DIM)}   "
        f"{c(str(n_human)+' human-only', DIM)}   "
        f"{c(str(n_notrun)+' not-run', YELLOW if n_notrun else DIM)}"
    )
    out.write("Summary: " + summary + "\n")
    if fail_ids:
        out.write(c(f"Machine failures: {fail_ids}\n", RED))
    out.write("\n")

    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
