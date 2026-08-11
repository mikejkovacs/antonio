#!/usr/bin/env python3
"""
diff_golden_arms.py — the two-arm sharding gate's mechanical half
(`notes/retrieval_design.md` §5).

Arm A is the full compact context; Arm B is the core plus each scenario's slice. Same
model, same scenarios, same assertions — the ONLY difference is which local rows the
request could see. The ship bar is zero content regressions, B vs A.

WHY A PASS/FAIL DIFF IS NOT ENOUGH. The machine grade is a floor, and a floor can be met
by a thinner answer: B could stop naming a program A named, keep every assertion green,
and read as clean. So this also diffs the PROGRAM-MENTION SET per scenario — every Layer 1
program and local organisation named in the answer, matched by its own name and short_name
straight out of the CSVs. A program A surfaced and B did not is the exact shape a recall
regression takes, whether or not an assertion noticed.

WHAT IT DOES NOT GRADE: proactivity. Whether the answer surfaced the thing the family did
not ask about is a judgement, and the mention-set count can rise while the reasoning that
earned it is gone. Canaries #3/#7/#28 are re-read by hand in both arms; this script prints
their mention sets to read alongside, and nothing more.

BEFORE BLAMING THE SEAM for a content delta: the one thing sharding changes is which local
rows a request can see, and check_shard_reconstruction.py already proves no row is lost,
duplicated, or filed outside the area its own fields put it in. Re-run it (it costs
nothing), then check the scenario's `area`, then the two documented core overrides that
validate_data.py prints every run. The seam is the last suspect, not the first.

Usage:
  python3 scripts/diff_golden_arms.py --a golden_arm_full.json --b golden_arm_sharded.json
  python3 scripts/diff_golden_arms.py --a ... --b ... --quiet     # regressions only
Exit 0 = no content regressions; 1 = a regression (or a config mismatch between the arms).
"""
import argparse
import csv
import json
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from grade_golden_tests import grade_record  # noqa: E402

GREEN, RED, YELLOW, DIM, BOLD, RESET = (
    "\033[32m", "\033[31m", "\033[33m", "\033[2m", "\033[1m", "\033[0m")


def c(text, color):
    return f"{color}{text}{RESET}" if sys.stderr.isatty() else text


# ───────────────────────── program vocabulary ─────────────────────────

def program_vocabulary() -> dict:
    """label -> regex, for every Layer 1 program and local organisation.

    Derived from the CSVs so it cannot drift behind the data — a newly onboarded program
    is in the diff the day it lands. Names shorter than 4 characters are dropped: they are
    initialisms that collide with ordinary prose, and a false mention is worse than a
    missing one here (it hides a real drop by keeping the counts level)."""
    vocab = {}

    def add(label, *forms):
        pats = [re.escape(f.strip()) for f in forms if f and len(f.strip()) >= 4]
        if pats:
            vocab[label] = re.compile(r"\b(?:" + "|".join(sorted(set(pats), key=len, reverse=True)) + r")\b",
                                      re.IGNORECASE)

    with (ROOT / "data" / "programs.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            add(r["program_id"], r.get("name"), r.get("short_name"))
    with (ROOT / "data" / "local_resources.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            add(r["resource_id"], r.get("name"), r.get("short_name"))
    return vocab


def full_text(rec: dict) -> str:
    if rec.get("multi_turn"):
        return "\n\n".join(t.get("response") or "" for t in rec.get("turns", []))
    return rec.get("response") or ""


def mentions(text: str, vocab: dict) -> set:
    return {label for label, rx in vocab.items() if rx.search(text)}


def durations(rec: dict) -> list:
    if rec.get("multi_turn"):
        return [t["duration_seconds"] for t in rec.get("turns", []) if t.get("duration_seconds")]
    return [rec["duration_seconds"]] if rec.get("duration_seconds") else []


def config_of(records: list) -> set:
    """The stamped config INSIDE the results file — the clean-eval check that actually
    holds, as opposed to the command line someone believes they typed."""
    return {(r.get("model"), r.get("thinking"), r.get("max_tokens")) for r in records
            if r.get("model")}


def pct(values, q):
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = min(len(ordered) - 1, int(round(q * (len(ordered) - 1))))
    return ordered[idx]


def latency_block(name, records):
    calls = [d for r in records for d in durations(r)]
    if not calls:
        return f"  {name}: no timings"
    over = [d for d in calls if d > 60]
    line = (f"  {name}: {len(calls)} calls · median {statistics.median(calls):.1f}s · "
            f"p90 {pct(calls, 0.9):.1f}s · max {max(calls):.1f}s")
    if over:
        line += c(f"  ⚠ {len(over)} call(s) over the 60s route ceiling: "
                  f"{', '.join(f'{d:.1f}s' for d in over)}", RED)
    return line


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True, help="Arm A results (full context — the control)")
    ap.add_argument("--b", required=True, help="Arm B results (sharded)")
    ap.add_argument("--quiet", action="store_true", help="print regressions and summary only")
    ap.add_argument("--canaries", default="3,7,28",
                    help="scenario ids whose mention sets are printed in full for the hand-read")
    args = ap.parse_args()

    a_recs = json.loads(Path(args.a).read_text(encoding="utf-8"))
    b_recs = json.loads(Path(args.b).read_text(encoding="utf-8"))
    A = {r["id"]: r for r in a_recs}
    B = {r["id"]: r for r in b_recs}
    canaries = {int(x) for x in args.canaries.replace(" ", "").split(",") if x}

    out = sys.stderr
    out.write(c(f"\nTWO-ARM DIFF  A={Path(args.a).name}  B={Path(args.b).name}\n", BOLD))
    out.write("=" * 78 + "\n")

    problems = []

    # 1. The arms must differ in nothing but the context.
    ca, cb = config_of(a_recs), config_of(b_recs)
    if ca != cb:
        problems.append(f"CONFIG MISMATCH — A ran {ca}, B ran {cb}. The diff is not attributable.")
    modes = ({r.get("context_mode") for r in a_recs if r.get("context_mode")},
             {r.get("context_mode") for r in b_recs if r.get("context_mode")})
    out.write(f"  config: {sorted(ca)}   context modes: A={sorted(modes[0]) or ['?']} B={sorted(modes[1]) or ['?']}\n")
    if modes[0] == modes[1] and modes[0]:
        problems.append(f"BOTH ARMS RAN THE SAME CONTEXT MODE ({sorted(modes[0])}) — nothing was compared.")

    missing = sorted(set(A) ^ set(B))
    if missing:
        problems.append(f"scenario ids present in only one arm: {missing}")

    vocab = program_vocabulary()
    out.write(f"  program vocabulary: {len(vocab)} programs + local organisations, derived from data/\n\n")

    # 2. Machine grade + program-mention set, scenario by scenario.
    regressions, improvements, drops, adds = [], [], [], []
    for sid in sorted(set(A) & set(B)):
        ga = grade_record(sid, A[sid])["verdict"]
        gb = grade_record(sid, B[sid])["verdict"]
        ma = mentions(full_text(A[sid]), vocab)
        mb = mentions(full_text(B[sid]), vocab)
        lost, gained = sorted(ma - mb), sorted(mb - ma)

        if ga == "PASS" and gb == "FAIL":
            regressions.append(sid)
        elif ga == "FAIL" and gb == "PASS":
            improvements.append(sid)
        if lost:
            drops.append((sid, lost))
        if gained:
            adds.append((sid, gained))

        interesting = (ga != gb) or lost or gained or sid in canaries
        if interesting and not args.quiet:
            mark = (c("REGRESSION", RED) if ga == "PASS" and gb == "FAIL" else
                    c("improved", GREEN) if ga == "FAIL" and gb == "PASS" else
                    c("canary", YELLOW) if sid in canaries else "mentions differ")
            out.write(f"[{sid:>2}] A={ga:<10} B={gb:<10} {mark}  "
                      f"areas(B)={B[sid].get('areas') or 'core-only'}\n")
            if lost:
                out.write(c(f"      - only in A: {', '.join(lost)}\n", RED))
            if gained:
                out.write(c(f"      + only in B: {', '.join(gained)}\n", GREEN))
            if sid in canaries:
                out.write(c(f"      A mentions ({len(ma)}): {', '.join(sorted(ma))}\n", DIM))
                out.write(c(f"      B mentions ({len(mb)}): {', '.join(sorted(mb))}\n", DIM))

    # 3. Latency, per arm. TOTAL GENERATION on a non-streaming call — it answers "does this
    #    breach the route's 60s ceiling", NOT "what does a user feel". Never quote it as TTFT.
    out.write("\n" + c("latency (total generation per call, non-streaming — NOT TTFT)\n", BOLD))
    out.write(latency_block("A (full)   ", a_recs) + "\n")
    out.write(latency_block("B (sharded)", b_recs) + "\n")

    out.write("\n" + "=" * 78 + "\n")
    out.write(f"  machine: {len(regressions)} regression(s), {len(improvements)} improvement(s)\n")
    out.write(f"  mentions: {len(drops)} scenario(s) dropped a program, {len(adds)} gained one\n")
    if regressions:
        problems.append(f"machine regressions B vs A: {regressions}")
    if drops:
        problems.append("program mentions dropped in B: "
                        + "; ".join(f"[{sid}] {', '.join(lost)}" for sid, lost in drops))

    if problems:
        out.write(c("\nSHIP BAR NOT MET\n", RED))
        for p in problems:
            out.write("  - " + p + "\n")
        out.write(c("\n  Before treating any of this as a sharding bug: re-run "
                    "check_shard_reconstruction.py, then check the scenario's `area`, then the "
                    "core overrides validate_data.py prints. It costs nothing and it is usually "
                    "one of those three.\n", DIM))
        sys.exit(1)

    out.write(c("\nSHIP BAR MET — no content regressions B vs A.\n", GREEN))
    out.write(c("  Still owed by hand: the proactivity read on the canaries. The machine "
                "cannot grade whether the answer surfaced what the family did not ask.\n", DIM))


if __name__ == "__main__":
    main()
