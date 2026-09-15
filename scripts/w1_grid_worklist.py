#!/usr/bin/env python3
"""
w1_grid_worklist.py — 2026-08-25.

For each (W1 area x coverage-grid cell), reports which VERIFIED pool rows cover it — and, more
usefully, which cells nothing covers.

⚠ RUN THIS BEFORE AUTHORING, NOT AFTER. The grid is a completeness instrument: its job is to name
what is missing while there is still time to find it. Run after the rows are written, it can only
confirm what someone happened to write, and the plan already records a case where the answer sat
in `coverage_grid_dispositions.csv` for days with nobody reading it.

Output is a WORKLIST, not dispositions. `notes/coverage_grid_dispositions.csv` takes `row_ids`
that must resolve in `data/`; these are pool `cand_id`s, which do not exist there yet. The
dispositions get written when the rows are authored — this says what to author.

    python3 scripts/w1_grid_worklist.py
"""
import collections
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AREAS = ["ottawa", "durham", "waterloo", "london", "niagara"]
import sys as _sys
POOL = "w2_pool" if "--w2" in _sys.argv else "w1_pool"
if "--w2" in _sys.argv:
    AREAS = ["windsor"]
SHIP = {"SHIP", "SHIP-WITH-CORRECTION", "SHIP-THIN"}


def main():
    cells = json.loads((ROOT / "scripts" / "fixtures" / "coverage_grid.json")
                       .read_text(encoding="utf-8"))["cells"]
    # Cells closed by a targeted pass. These were written up in VERIFIER format — six tests and
    # a verdict — not in finder-block format, so the candidate extractor's field gate does not
    # fire on them and never will. That is correct rather than a defect: they are resolved
    # conclusions, not raw candidates, and forcing them through the register would launder a
    # verdict back into an unverified row. Recorded here and read by the worklist.
    res = {}
    rp = ROOT / "notes" / ("w2_grid_resolutions.csv" if POOL == "w2_pool" else "w1_grid_resolutions.csv")
    if rp.exists():
        for r in csv.DictReader(rp.open(encoding="utf-8")):
            res[(r["area"], r["cell"])] = r
    out, gaps = [], collections.defaultdict(list)
    for area in AREAS:
        rows = list(csv.DictReader(
            (ROOT / "notes" / POOL / area / f"{area}_pool_v2.csv").open(encoding="utf-8")))
        ship = [r for r in rows if (r.get("verdict") or "") in SHIP]
        # Absences are ANSWERS, not gaps — a confirmed "this does not exist here" fills a cell.
        absent = [r for r in rows if (r.get("verdict") or "") == "ABSENCE"]
        blob = [(r, " ".join([r["name"], r.get("rationale", ""), r.get("catchment", ""),
                              r.get("what_moved", "")]).lower()) for r in ship]
        ablob = [(r, (r["name"] + " " + r.get("rationale", "")).lower()) for r in absent]
        for c in cells:
            pat = re.compile("|".join(re.escape(t) for t in c["any_of"]), re.I)
            hit = [r["cand_id"] for r, b in blob if pat.search(b)]
            abs_hit = [r["cand_id"] for r, b in ablob if pat.search(b)]
            # A "gap" is three different things and only one of them is a hole. Collapsing them
            # into one number is what makes a grid look like a checkbox instead of a worklist.
            other = [(r["cand_id"], r.get("verdict") or "unverified") for r in rows
                     if r["cand_id"] not in hit and r["cand_id"] not in abs_hit
                     and pat.search((r["name"] + " " + r.get("rationale", "")).lower())]
            if (area, c["id"]) in res:
                r_ = res[(area, c["id"])]
                d = f"resolved:{r_['outcome']}"
                note = r_["source"]
            elif hit:
                d, note = "row", ""
            elif abs_hit:
                d, note = "verified-absence", ""
            elif any(v == "EDIT" for _, v in other):
                d = "edit-covers-it"          # folds into a carried row; the cell IS answered
                note = ";".join(f"{c_}[{v}]" for c_, v in other if v == "EDIT")
            elif any(v == "REJECT" for _, v in other):
                # ⚠ NOT the same as deferred. A REJECT was verified and did not survive — often
                # because the service ENDED, which makes the cell a verified-absence rather than
                # a thing to go and find. Lumping it in with never-verified rows sends someone
                # hunting for a programme a verifier has already established is gone.
                d = "rejected-verify-absence"
                note = ";".join(f"{c_}[{v}]" for c_, v in other if v == "REJECT")
                gaps[area].append((c["id"], d))
            elif other:
                d = "DEFERRED"                # found, never verified — cut from the subset
                note = ";".join(f"{c_}[{v}]" for c_, v in other[:4])
                gaps[area].append((c["id"], d))
            else:
                d, note = "GAP", ""           # nothing in the pool at any verdict level
                gaps[area].append((c["id"], d))
            out.append({"area": area, "cell": c["id"], "group": c["group"],
                        "proposed_disposition": d,
                        "pool_rows": ";".join(hit[:6]), "absence_rows": ";".join(abs_hit[:3]),
                        "other_rows": note})

    p = ROOT / "notes" / ("w2_grid_worklist.csv" if POOL == "w2_pool" else "w1_grid_worklist.csv")
    with p.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["area", "cell", "group", "proposed_disposition",
                                           "pool_rows", "absence_rows", "other_rows"], lineterminator="\n")
        w.writeheader(); w.writerows(out)

    print(f"{len(cells)} cells x {len(AREAS)} areas = {len(out)} — worklist at "
          f"{p.relative_to(ROOT)}\n")
    tally = collections.Counter(r["proposed_disposition"] for r in out)
    for k, n in tally.most_common():
        print(f"  {k:<18} {n:>4}")
    print("\nCells needing action, split by WHAT KIND of missing they are:")
    for area in AREAS:
        g = gaps[area]
        dfr = [c for c, k in g if k == "DEFERRED"]
        hol = [c for c, k in g if k == "GAP"]
        rej = [c for c, k in g if k == "rejected-verify-absence"]
        print(f"  {area:<9} deferred {len(dfr)}  ·  real gap {len(hol)}  ·  rejected {len(rej)}")
        if rej:
            print(f"      REJECTED (verified and did not survive — disposition as an ABSENCE, "
                  f"do not go hunting): {', '.join(rej)}")
        if dfr:
            print(f"      DEFERRED (found, cut from the subset — pull from the deferred pile): "
                  f"{', '.join(dfr)}")
        if hol:
            print(f"      REAL GAP (nothing in the pool at any verdict): {', '.join(hol)}")
    universal = [c["id"] for c in cells
                 if all(c["id"] in [x for x, _ in gaps[a]] for a in AREAS)]
    if universal:
        print(f"\n  ⚠ MISSING IN ALL FIVE AREAS ({len(universal)}) — a sweep-wide blind spot, "
              f"not an area problem:\n      " + "\n      ".join(universal))
    return 0


if __name__ == "__main__":
    sys.exit(main())
