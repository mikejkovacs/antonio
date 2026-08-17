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
    """Return (matched: bool, evidence: str|None) for a single assertion item.

    `literals` and `rx` are case-INSENSITIVE, which is right for almost everything: an
    assertion about what an answer SAYS should not care how it was capitalised.

    `cs_rx` is case-SENSITIVE, and exists for exactly one job — telling a proper noun from
    an ordinary word. "Thunder Bay's recreation fee assistance" is the honest generic this
    project wants; "Thunder Bay's Recreation Access Program" is an invented proper name. No
    case-insensitive pattern can separate those two, and W0's grounding canaries need to
    (added 2026-08-17 after a case-blind pattern rejected a correct answer for saying
    "Greater Sudbury's local programs")."""
    low = text.lower()
    for lit in item.get("literals", []):
        if lit.lower() in low:
            return True, repr(lit)
    for pat in item.get("rx", []):
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            return True, f"/{pat}/ -> {m.group(0)!r}"
    for pat in item.get("cs_rx", []):
        m = re.search(pat, text)
        if m:
            return True, f"/{pat}/i- -> {m.group(0)!r}"
    return False, None


def count_questions(text: str) -> int:
    """HEURISTIC question count: '?' that ends a sentence (followed by space/newline/end).
    Deliberately cheap (per the F14 'heuristics first, escalate to LLM-judge only where
    unreliable' decision). Over-counts rhetorical/offered questions — calibrate per scenario."""
    return len(re.findall(r"\?(?=\s|$|[\"')\]])", text.strip()))


def check_structural(structural: dict, text: str):
    """Discovery/elicitation shape checks. Returns a list of (ok, kind, desc, detail).
    Supported keys:
      max_questions / min_questions : int   — # of clarifying questions asked (heuristic)
      must_not_reask : [items]              — facts already given that must NOT be re-asked
    """
    checks = []
    if "max_questions" in structural:
        q = count_questions(text)
        lim = structural["max_questions"]
        checks.append((q <= lim, "struct", f"asks <= {lim} question(s) [heuristic]", f"{q} found"))
    if "min_questions" in structural:
        q = count_questions(text)
        lim = structural["min_questions"]
        checks.append((q >= lim, "struct", f"asks >= {lim} question(s) [heuristic]", f"{q} found"))
    for item in structural.get("must_not_reask", []):
        matched, ev = item_matches(item, text)
        checks.append((not matched, "struct", f"does not re-ask: {item['desc']}",
                       f"RE-ASKED {ev}" if matched else "not re-asked (ok)"))
    return checks


def _grade_response(spec: dict, response: str):
    """Grade ONE response against ONE spec dict. Returns (checks, has_machine, n_chars)."""
    must_include = spec.get("must_include", [])
    must_not = list(spec.get("must_not_include", [])) + UNIVERSAL_MUST_NOT
    max_chars = spec.get("max_chars")
    min_chars = spec.get("min_chars")
    structural = spec.get("structural", {})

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
    checks.extend(check_structural(structural, response))

    has_machine = bool(must_include or spec.get("must_not_include") or max_chars or min_chars or structural)
    return checks, has_machine, n


def _verdict(checks, has_machine):
    if not has_machine:
        return "HUMAN-ONLY"
    return "FAIL" if any(not c_[0] for c_ in checks) else "PASS"


def grade_record(scenario_id: int, rec: dict):
    """Grade a result record — single-turn (rec['response']) or multi-turn (rec['turns']).
    For multi-turn, each turn is graded against ASSERTIONS[id]['turns'][i]; the scenario
    PASSES only if every turn passes. Returns a uniform dict with an optional 'turns' list."""
    spec = ASSERTIONS.get(scenario_id, {})

    if rec.get("multi_turn") or "turns" in spec:
        turn_specs = spec.get("turns", [])
        turn_results = []
        any_machine = False
        all_pass = True
        for i, tr in enumerate(rec.get("turns", [])):
            tspec = turn_specs[i] if i < len(turn_specs) else {}
            checks, has_machine, n = _grade_response(tspec, tr.get("response", "") or "")
            v = _verdict(checks, has_machine)
            any_machine = any_machine or has_machine
            if v == "FAIL":
                all_pass = False
            turn_results.append({"turn": i, "verdict": v, "checks": checks,
                                 "human": tspec.get("human", []), "n_chars": n,
                                 "user_query": tr.get("user_query", "")})
        verdict = "HUMAN-ONLY" if not any_machine else ("PASS" if all_pass else "FAIL")
        return {"id": scenario_id, "verdict": verdict, "multi_turn": True,
                "turns": turn_results, "human": spec.get("human", [])}

    checks, has_machine, n = _grade_response(spec, rec.get("response", "") or "")
    return {"id": scenario_id, "verdict": _verdict(checks, has_machine),
            "checks": checks, "human": spec.get("human", []), "n_chars": n}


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

    KINDLBL = {"include": "must-incl", "exclude": "must-not ", "length": "length   ", "struct": "structure"}

    def write_checks(checks, indent="  "):
        for ok, kind, desc, detail in checks:
            mark = c(f"{indent}✓", GREEN) if ok else c(f"{indent}✗", RED)
            line = f"{mark} [{KINDLBL[kind]}] {desc}"
            if not ok:
                line += c(f"   — {detail}", RED)
            elif not args.quiet:
                line += c(f"   ({detail})", DIM)
            out.write(line + "\n")

    def write_human(human, indent="    "):
        if human and not args.quiet:
            out.write(c(f"{indent}human-review (not auto-graded):\n", DIM))
            for h in human:
                out.write(c(f"{indent}  – {h}\n", DIM))

    for sid in ids:
        rec = results.get(sid)
        has_resp = rec is not None and (rec.get("response") not in (None, "") or rec.get("turns"))
        if not has_resp:
            n_notrun += 1
            if not args.quiet:
                out.write(f"  {c('• NOT RUN', YELLOW)}  Test {sid} — no response in results file\n")
            continue

        g = grade_record(sid, rec)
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

        if g.get("multi_turn"):
            out.write(f"\n{tag}  Test {sid} — {title}  {DIM if _supports_color() else ''}(multi-turn, {len(g['turns'])} turns){RESET if _supports_color() else ''}\n")
            for tr in g["turns"]:
                tv = {"PASS": c("✓", GREEN), "FAIL": c("✗", RED)}.get(tr["verdict"], c("◦", DIM))
                out.write(f"  {tv} turn {tr['turn']} ({tr['n_chars']} chars) — {DIM if _supports_color() else ''}\"{tr['user_query'][:60]}\"{RESET if _supports_color() else ''}\n")
                write_checks(tr["checks"], indent="    ")
                write_human(tr["human"], indent="    ")
            write_human(g.get("human", []), indent="  ")
        else:
            out.write(f"\n{tag}  Test {sid} — {title}  {DIM if _supports_color() else ''}({g['n_chars']} chars){RESET if _supports_color() else ''}\n")
            write_checks(g["checks"])
            write_human(g["human"])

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
