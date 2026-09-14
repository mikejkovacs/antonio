#!/usr/bin/env python3
"""
test_cross_surface_negatives.py — session W1, step 0, 2026-08-21.

Paired negative probes for `validate_data.check_cross_surface_consistency`.

This project has measured, ten times, that a check which passes on clean data proves
nothing about whether it BITES ([[assertion-phrasing-vs-behaviour]]); and W0 measured an
assertion set that went silently empty and read exactly like one that passed. So every
probe here is a deliberately-corrupted copy of the live data that the check MUST reject,
and the test fails if any of them slips through.

Probe 1 is R1's actual Burlington/HNHB defect, reconstructed: the crosswalk value that was
live until 2026-08-20, against today's (correct) resource catchments. It is the reason this
check exists, so it is the probe that matters most.

Runs inside `scripts/regenerate_artifacts.sh`. No network, no repo mutation — every probe
works on an in-memory copy.
"""
import copy
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import validate_data as V  # noqa: E402


def load(name):
    return list(csv.DictReader((ROOT / "data" / f"{name}.csv").open(encoding="utf-8")))


def run(geo, local, programs):
    """Run the check against in-memory tables; return (errors, warnings)."""
    V.errors, V.warnings = [], []
    V.check_cross_surface_consistency(geo, local, programs)
    return list(V.errors), list(V.warnings)


def set_field(rows, key, keycol, col, value):
    for r in rows:
        if r[keycol] == key:
            r[col] = value
            return
    raise KeyError(f"{keycol}={key} not found")


PROBES = []
_TMP = []


def _corrupt_grid(mutate):
    """Point the check at a temp copy of the dispositions file with its FIRST `row`
    disposition mutated. The live file is never written."""
    import tempfile
    rows = list(csv.DictReader(V.GRID_DISPOSITIONS.open(encoding="utf-8")))
    for i, d in enumerate(rows):
        if (d.get("disposition") or "").strip() == "row":
            rows[i] = mutate(d)
            break
    else:
        raise AssertionError("no `row` disposition to corrupt — the probe cannot run")
    fh = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, newline="",
                                     encoding="utf-8")
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    fh.close()
    _TMP.append(Path(fh.name))
    V.GRID_DISPOSITIONS = Path(fh.name)


def probe(name, why):
    def deco(fn):
        PROBES.append((name, why, fn))
        return fn
    return deco


# ── Probe 1 — THE ONE THIS CHECK EXISTS FOR ───────────────────────────────────────────
@probe("burlington_hnhb",
       "R1's live defect: the crosswalk said Burlington's home care was Mississauga Halton "
       "while loc_oh_athome_hnhb already served Burlington. Two surfaces, one system, no "
       "join. X2 must reject it.")
def _p1(geo, local, programs):
    set_field(geo, "Burlington", "municipality", "oh_athome_region", "Mississauga Halton")
    return "X2"


# ── Probe 2 — the mirror: the BODY moves instead of the crosswalk ─────────────────────
@probe("resource_catchment_contradicts_crosswalk",
       "Same contradiction authored from the other side — a home-care branch claiming a "
       "municipality the crosswalk assigns to a different branch. Must reject regardless "
       "of which surface was edited.")
def _p2(geo, local, programs):
    row = next(r for r in local if r["resource_id"] == "loc_oh_athome_toronto")
    row["serves_municipalities"] = row["serves_municipalities"] + "|Oakville"
    return "X2"


# ── Probe 3 — a misspelt catchment name ───────────────────────────────────────────────
@probe("misspelt_catchment_municipality",
       "'St Catharines' for 'St. Catharines' is the W1-shaped typo: the row still "
       "classifies, and the family still never reaches it. X1 must reject it.")
def _p3(geo, local, programs):
    row = next(r for r in local if r["resource_id"] == "loc_dso_toronto")
    row["serves_municipalities"] = "Torono"
    return "X1"


# ── Probe 4 — a grid cell claiming a row that does not exist ──────────────────────────
@probe("grid_row_id_does_not_exist",
       "W0's nine green Halton cells: a disposition=row naming an id nothing shipped. The "
       "cell reads satisfied and serves the family nothing. X4 must reject it.")
def _p4(geo, local, programs):
    _corrupt_grid(lambda d: dict(d, row_ids="prog_this_was_never_built"))
    return "X4"


# ── Probe 5 — a grid cell whose row renders into a different area ─────────────────────
@probe("grid_row_id_wrong_area",
       "A row that exists but renders somewhere else — the disposition claims Halton is "
       "covered by a Toronto row. X4 must reject it.")
def _p5(geo, local, programs):
    _corrupt_grid(lambda d: dict(d, area="halton", row_ids="prog_ttc_fair_pass"))
    return "X4"


# ── Probe 6 — a role value outside the enum ───────────────────────────────────────────
@probe("unknown_service_system_role",
       "A tag that joins to no crosswalk column silently removes a body from X2/X3 "
       "instead of failing. Must reject.")
def _p6(geo, local, programs):
    set_field(local, "loc_dsohnr", "resource_id", "service_system_role", "not_a_real_role")
    return "role-enum"


# ── Probe 5 — SATISFIABILITY: the live data must PASS ─────────────────────────────────
# Without this, a check that rejects everything would score 4/4 above.
def satisfiability(geo, local, programs):
    errs, _ = run(geo, local, programs)
    return errs


def _x3(geo, local, programs, role="cmsm"):
    """X3's split for one role, read as DATA.

    ⚠ The first version of this read the WARNING TEXT. That text truncates to the first eight
    names, so a municipality could move correctly between branches and the probe would still
    report failure because the name sat past the ellipsis — a test measuring phrasing rather
    than behaviour, which is the exact defect class this file exists to guard against.
    """
    V.errors, V.warnings = [], []
    V.check_cross_surface_consistency(geo, local, programs)
    d = V.X3_SPLIT.get(role, {"asymmetry": [], "queue": []})
    return set(d["asymmetry"]), set(d["queue"])


def check_x3_split(geo0, local0, programs0):
    """X3 was ONE warning naming 37-38 municipalities, and it was unreadable — it mixed
    Hamilton (live since W0, 107 programs, served) with Niagara (no content at all, pre-W1). Those
    are opposite situations: one is an asymmetry to fix, the other is the work queue. Splitting them
    is only worth anything if a municipality actually MOVES between the two branches when its
    situation changes, so that is what this checks. Phrasing that sorts nothing would pass a check
    that merely looked for two output lines.

    EVERY STATE IS CONSTRUCTED (2026-09-14). This test has now broken twice on the data getting
    better: first it named Fort Erie as "not yet onboarded" and W1 onboarded Niagara; then it named
    Hamilton as "the live asymmetry" and the W1 close-out authored Hamilton's cmsm body. A guard
    that asserts a live defect exists is a guard that fails when the defect is fixed. So it now
    takes a municipality that HAS a cmsm-tagged body and builds the three states itself: remove
    the tagged body → asymmetry; also strip the content → queue; seed one row → asymmetry again.
    """
    ok = True

    def expect(label, cond):
        nonlocal ok
        print(("✓ " if cond else "✗ ") + f"X3 split — {label}")
        if not cond:
            ok = False

    asym0, queue0 = _x3(copy.deepcopy(geo0), copy.deepcopy(local0), copy.deepcopy(programs0))
    expect("live data: no covered municipality sits in the cmsm asymmetry branch "
           f"(every designation has a tagged body) — {sorted(asym0) or 'none'}", not asym0)

    # A municipality with content AND a cmsm-tagged body serving it — the state the split exists
    # to protect. Prefer Hamilton (the historical worked example); fall back to any.
    tagged = [r for r in local0 if (r.get("service_system_role") or "").strip() == "cmsm"]
    served = {m for r in tagged for m in V._pipe(r.get("serves_municipalities"))}
    content = set()
    for r in programs0:
        content |= set(V._pipe(r.get("serves_municipalities")))
    candidates = sorted(served & content)
    probe = "Hamilton" if "Hamilton" in candidates else (candidates[0] if candidates else None)
    expect("a municipality exists with shipped content AND a cmsm-tagged body (the probe)", bool(probe))
    if not probe:
        return ok

    def _without_body(rows, muni):
        return [r for r in copy.deepcopy(rows)
                if not ((r.get("service_system_role") or "").strip() == "cmsm"
                        and muni in V._pipe(r.get("serves_municipalities")))]

    def _without_content(rows, muni):
        return [r for r in copy.deepcopy(rows)
                if muni not in V._pipe(r.get("serves_municipalities"))]

    # 1. Remove the tagged body: content but no body → ASYMMETRY.
    local_a = _without_body(local0, probe)
    asym1, queue1 = _x3(copy.deepcopy(geo0), local_a, copy.deepcopy(programs0))
    expect(f"removing {probe}'s cmsm body puts it in the ASYMMETRY branch (content, no body)",
           probe in asym1 and probe not in queue1)

    # 2. Also strip its content: no content, no body → WORK QUEUE.
    programs_q = _without_content(programs0, probe)
    local_q = _without_content(local_a, probe)
    asym2, queue2 = _x3(copy.deepcopy(geo0), local_q, programs_q)
    expect(f"{probe} with NO shipped content is in the WORK QUEUE, not flagged as an asymmetry",
           probe in queue2 and probe not in asym2)

    # 3. Seed one shipped row: it must MOVE back to the asymmetry branch.
    seed = copy.deepcopy(programs0[0])
    seed["program_id"] = "prog_x3_probe_queue_municipality"
    seed["serves_municipalities"] = probe
    asym3, queue3 = _x3(copy.deepcopy(geo0), local_q, programs_q + [seed])
    expect(f"onboarding {probe} moves it from the work queue to the asymmetry branch",
           probe in asym3 and probe not in queue3)
    return ok


def main():
    geo0, local0, programs0 = load("geography_crosswalk"), load("local_resources"), load("programs")

    base_errs = satisfiability(copy.deepcopy(geo0), copy.deepcopy(local0), copy.deepcopy(programs0))
    ok = True
    if base_errs:
        ok = False
        print("✗ SATISFIABILITY: the live data does not pass the check — every probe below is "
              "meaningless until this is clean:", file=sys.stderr)
        for e in base_errs:
            print(f"    {e}", file=sys.stderr)
    else:
        print("✓ satisfiability — the live data passes")

    for name, why, fn in PROBES:
        geo, local, programs = (copy.deepcopy(geo0), copy.deepcopy(local0),
                                copy.deepcopy(programs0))
        live_grid = V.GRID_DISPOSITIONS
        try:
            which = fn(geo, local, programs)
            errs, _ = run(geo, local, programs)
        finally:
            V.GRID_DISPOSITIONS = live_grid
            for t in _TMP:
                t.unlink(missing_ok=True)
            _TMP.clear()
        if errs:
            print(f"✓ {name} — rejected by {which} ({len(errs)} error(s))")
        else:
            ok = False
            print(f"✗ {name} — SLIPPED THROUGH. {why}", file=sys.stderr)

    if not check_x3_split(geo0, local0, programs0):
        ok = False

    print(f"cross-surface negatives: {len(PROBES)} probe(s) + satisfiability + X3 split — "
          f"{'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
