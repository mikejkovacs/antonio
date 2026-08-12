#!/usr/bin/env python3
"""
diff_golden_arms.py — the two-arm sharding gate's mechanical half
(`notes/retrieval_design.md` §5).

Arm A is the control context; Arm B is the core plus each scenario's slice. Same model,
same scenarios, same assertions — the ONLY difference is which local rows the request could
see. The ship bar is zero content regressions, B vs A.

THE CONTROL ARM CHANGED SHAPE AT E0b (2026-08-12). It used to be `--context-mode full` —
the whole compact artifact — which does not survive to 47 service areas (risk R5). A wave's
control is now `--context-mode wave --wave-areas <this wave's slugs + the retro area>`:
core plus the areas under test, in one undivided block. The arm stamps its area set into
every record as `wave_areas`, and the check that matters is printed below: **a control that
does not hold every area the treatment attached is thinner than the treatment**, so any
"regression" is the control failing, backwards. That is a hard problem, not a warning.

WHY A PASS/FAIL DIFF IS NOT ENOUGH. The machine grade is a floor, and a floor can be met
by a thinner answer: B could stop naming a program A named, keep every assertion green,
and read as clean. So this also diffs the PROGRAM-MENTION SET per scenario — every Layer 1
program and local organisation named in the answer, matched by its own name and short_name
straight out of the CSVs.

THE NOISE FLOOR, MEASURED (2026-08-11 — read this before believing any number below).
The two arms are two SAMPLES, not one system observed twice. Re-sampling ARM A against
itself, same context, four days apart, over the 8 scenarios all three runs covered:

    A(banked) vs A(today)    12 mentions lost, 18 gained, 6/8 scenarios dropped something
    A(banked) vs B(sharded)  11 mentions lost, 16 gained, 5/8 scenarios dropped something

A against ITSELF churns MORE than A against B. The mention diff therefore cannot gate:
any threshold strict enough to catch a real drop also fails a run against its own re-run.
The same held for the machine grade — the A re-sample "regressed" 3 of those 8 scenarios,
a higher rate than B managed over all 49. So:

  - MACHINE REGRESSIONS are the hard bar, but a single sample does not attribute them.
    Pass --resample with an Arm-A re-run of the disputed scenarios and any regression the
    re-sample ALSO fails is reported as not attributable to the context change. That is the
    protocol the first sharding gate had to invent; it is wired in here so the next one
    doesn't have to.
  - MENTION CHURN is printed in both directions and is meant to be READ, never enforced.
    Losses from a slice B actually had attached are flagged, because that is the only shape
    a real recall regression can take — but even those need reading, since a row from an
    unattached slice going missing is the design working (test 47's Arm A named three other
    cities' transit programs to a family whose city it did not know; B structurally could not).
  - The question is never "did B name a different set", it is "is B's answer WORSE".

WHAT IT DOES NOT GRADE AT ALL: proactivity. Whether the answer surfaced the thing the
family did not ask about is a judgement, and the mention count can rise while the reasoning
that earned it is gone. Canaries #3/#7/#28 are re-read by hand in both arms; this script
prints their mention sets to read alongside, and nothing more.

BEFORE BLAMING THE SEAM for a content delta: the one thing sharding changes is which local
rows a request can see, and check_shard_reconstruction.py already proves no row is lost,
duplicated, or filed outside the area its own fields put it in. Re-run it (it costs
nothing), then check the scenario's `area`, then the two documented core overrides that
validate_data.py prints every run. The seam is the last suspect, not the first.

Usage:
  python3 scripts/diff_golden_arms.py --a golden_arm_full.json --b golden_arm_sharded.json
  python3 scripts/diff_golden_arms.py --a ... --b ... --resample golden_arm_full_resample.json
  python3 scripts/diff_golden_arms.py --a ... --b ... --quiet     # regressions only
Exit 0 = no ATTRIBUTABLE content regressions; 1 = a regression the re-sample doesn't explain
(or a config mismatch between the arms, which means nothing is attributable at all).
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
import shard_classify  # noqa: E402  (where each row actually lives: core, or which slice)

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


def row_homes() -> dict:
    """program_id / resource_id -> the SET of artifacts it renders into ('core' and/or slugs).
    Straight from shard_classify, so "was this row even in front of the model?" is answered by
    the same module that decided where it renders. A set because a regional body serving
    several covered areas renders into each of their slices (shard_classify's docstring)."""
    cls = shard_classify.classify_all()
    return {r[key]: dests
            for table, key in (("programs", "program_id"), ("local_resources", "resource_id"))
            for r, dests in cls[table]}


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
    ap.add_argument("--resample", default=None,
                    help="an ARM-A re-run of the disputed scenarios. A regression the re-sample "
                         "also fails is run-to-run variance, not the context change.")
    ap.add_argument("--b-resample", dest="b_resample", default=None,
                    help="an ARM-B re-run of the disputed scenarios. A regression B's own re-run "
                         "PASSES was never a stable regression either — the same attribution "
                         "logic, from the other side.")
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

    # DID THE ARMS ACTUALLY SEE DIFFERENT BYTES? The context MODE only ever approximated that
    # question, and it answers it wrongly in both directions: E0's two arms were both `sharded`
    # and differed by artifact (2026-08-11), while re-running one arm twice against unchanged
    # artifacts — a real accident — would also show two identical modes. `context_digest` is a
    # hash of the exact served bytes per call, so compare that when both arms carry it.
    dig = ({r.get("context_digest") for r in a_recs if r.get("context_digest")},
           {r.get("context_digest") for r in b_recs if r.get("context_digest")})
    if dig[0] and dig[1]:
        out.write(f"  context digests: A={len(dig[0])} distinct, B={len(dig[1])} distinct, "
                  f"{len(dig[0] & dig[1])} shared\n")
        if dig[0] == dig[1]:
            problems.append("BOTH ARMS SERVED IDENTICAL CONTEXT BYTES (same context_digest set) "
                            "— nothing was compared.")
    elif modes[0] == modes[1] and modes[0]:
        out.write(f"  ! both arms ran context-mode {sorted(modes[0])} and at least one predates "
                  f"context_digest stamping — confirm OUT OF BAND that the served artifacts "
                  f"differed, or the diff is not attributable.\n")

    # WAVE CONTROL ARM (E0b): the control is core + the areas under test, in one block. The
    # thing that can silently invert the gate is a control that is THINNER than the treatment
    # — if a scenario's sharded arm attaches an area the control never held, the control was
    # missing rows the treatment had, and any "regression" is the control failing, backwards.
    wave_a = {a for r in a_recs for a in (r.get("wave_areas") or ())}
    wave_b = {a for r in b_recs for a in (r.get("wave_areas") or ())}
    if wave_a or wave_b:
        control, treatment = ("A", "B") if wave_a else ("B", "A")
        held = wave_a or wave_b
        attached = {a for r in (b_recs if wave_a else a_recs) for a in (r.get("areas") or ())}
        out.write(f"  wave control: arm {control} held {sorted(held)}; "
                  f"arm {treatment} attached {sorted(attached) or ['core-only']}\n")
        thin = sorted(attached - held)
        if thin:
            problems.append(
                f"CONTROL ARM IS THINNER THAN THE TREATMENT — arm {treatment} attached "
                f"{thin}, which arm {control}'s wave context never held. The control cannot "
                f"be missing rows the treatment has; add those areas to --wave-areas and "
                f"re-run the control.")
        if wave_a and wave_b:
            problems.append("BOTH ARMS RAN AS WAVE CONTROLS — there is no sharded treatment "
                            "arm here, so nothing about slicing was measured.")

    missing = sorted(set(A) ^ set(B))
    if missing:
        problems.append(f"scenario ids present in only one arm: {missing}")

    vocab = program_vocabulary()
    homes = row_homes()
    out.write(f"  program vocabulary: {len(vocab)} programs + local organisations, derived from data/\n\n")

    # 2. Machine grade + program-mention set, scenario by scenario.
    regressions, improvements, drops, adds, in_context_losses = [], [], [], [], []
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
        # A loss only counts against the ship bar if the row was IN FRONT of B — core, or a
        # slice B actually attached. A row from an unattached slice is the design working.
        attached = set(B[sid].get("areas") or [])
        visible = {"core"} | attached
        in_context = [p for p in lost if homes.get(p, set()) & visible]
        if lost:
            drops.append((sid, lost))
        if in_context:
            in_context_losses.append((sid, in_context))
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
                labelled = [f"{p} [{'+'.join(sorted(homes.get(p, ['?'])))}"
                            f"{'' if homes.get(p, set()) & visible else ', NOT attached in B'}]"
                            for p in lost]
                out.write(c(f"      - only in A: {', '.join(labelled)}\n", RED))
            if gained:
                out.write(c(f"      + only in B: {', '.join(gained)}\n", GREEN))
            if sid in canaries:
                out.write(c(f"      A mentions ({len(ma)}): {', '.join(sorted(ma))}\n", DIM))
                out.write(c(f"      B mentions ({len(mb)}): {', '.join(sorted(mb))}\n", DIM))

    # 3. Latency, per arm. TOTAL GENERATION on a non-streaming call — it answers "does this
    #    breach the route's 60s ceiling", NOT "what does a user feel". Never quote it as TTFT.
    out.write("\n" + c("latency (total generation per call, non-streaming — NOT TTFT)\n", BOLD))
    def arm_label(letter, records):
        m = sorted({r.get("context_mode") for r in records if r.get("context_mode")}) or ["?"]
        return f"{letter} ({'/'.join(m)})".ljust(12)

    out.write(latency_block(arm_label("A", a_recs), a_recs) + "\n")
    out.write(latency_block(arm_label("B", b_recs), b_recs) + "\n")

    out.write("\n" + "=" * 78 + "\n")
    out.write(f"  machine: {len(regressions)} regression(s), {len(improvements)} improvement(s)\n")
    out.write(f"  mentions (DIAGNOSTIC, both directions — read, don't gate): "
              f"{len(drops)} scenario(s) dropped a program, {len(adds)} gained one\n")
    out.write(f"  mentions lost from rows B HAD IN CONTEXT (the gated subset): "
              f"{len(in_context_losses)} scenario(s)\n")
    # 2b. Attribution. A regression an Arm-A RE-SAMPLE also fails was never about the context.
    unattributed = list(regressions)
    if args.resample and regressions:
        R = {r["id"]: r for r in json.loads(Path(args.resample).read_text(encoding="utf-8"))}
        explained = [sid for sid in regressions
                     if sid in R and grade_record(sid, R[sid])["verdict"] == "FAIL"]
        untested = [sid for sid in regressions if sid not in R]
        unattributed = [sid for sid in regressions if sid not in explained]
        out.write(c("\nattribution (Arm A re-sampled on the same scenarios)\n", BOLD))
        out.write(f"  the A re-sample ALSO fails: {explained or 'none'} → run-to-run variance, not the context\n")
        out.write(f"  A re-sample passes, B fails: {[s for s in unattributed if s not in untested] or 'none'}\n")
        if untested:
            out.write(c(f"  not in the A re-sample, so not attributed either way: {untested}\n", YELLOW))

    if args.b_resample and unattributed:
        RB = {r["id"]: r for r in json.loads(Path(args.b_resample).read_text(encoding="utf-8"))}
        unstable = [sid for sid in unattributed
                    if sid in RB and grade_record(sid, RB[sid])["verdict"] == "PASS"]
        if unstable:
            out.write(f"  B's own re-run PASSES: {unstable} → not a stable regression\n")
        unattributed = [sid for sid in unattributed if sid not in unstable]

    if unattributed:
        problems.append(f"machine regressions B vs A not explained by an Arm-A re-sample: {unattributed}")
    elif regressions:
        out.write(c(f"\n  {len(regressions)} raw regression(s), all reproduced by the Arm-A re-sample.\n", DIM))
    if in_context_losses:
        # Advisory, NOT a gate — see the noise floor in the module docstring. Printed at the
        # end so it is the last thing read before a ship call, and read is all it is for.
        out.write(c("\nmentions lost from rows B HAD in context (advisory — read, don't gate)\n", YELLOW))
        for sid, lost in in_context_losses:
            out.write(f"  [{sid:>2}] {', '.join(lost)}\n")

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
