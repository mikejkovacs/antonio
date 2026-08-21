#!/usr/bin/env python3
"""
w1_grid_skeleton.py — session W1, 2026-08-21.

Emits the coverage-grid disposition SKELETON for the new areas: one row per (area, cell),
pre-filled with everything derivable and blank exactly where a human decision is required.

WHY. `audit_coverage_symmetry.py` says 126 cells need a disposition across the five new areas.
That number overstates the lookups and understates the work: **nine of the 28 cells are
`municipal`- or `either`-tier, so their NOTE has to answer once per lower-tier municipality** —
37 municipalities × 9, against 25 area-level answers. Niagara alone has three recreation
programmes across twelve towns and four snow programmes that clear four different things.

The convention the covered six established, and this reproduces: **ONE CSV row per (area, cell)**,
with `row_ids` naming every backing row and the `note` enumerating the per-municipality answers.

WHAT IT DOES NOT DO. It does not decide anything. `disposition`, `row_ids`, `source` and `note`
come out blank or as a checklist, because a grid cell is a claim about the world and this script
knows nothing about the world. Its whole job is to make sure **no cell is forgotten and every
municipal-tier cell arrives with its municipalities already listed**, so a note cannot silently
answer for a region when the question was about a town — which is the defect that would have
hidden three of Halton's four towns.

    python3 scripts/w1_grid_skeleton.py                     # all five new areas
    python3 scripts/w1_grid_skeleton.py --area ottawa       # one
    python3 scripts/w1_grid_skeleton.py --area niagara --csv >> notes/coverage_grid_dispositions.csv
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import shard_classify as sc  # noqa: E402

NEW_AREAS = ["ottawa", "durham", "waterloo", "london", "niagara"]
GRID = ROOT / "scripts" / "fixtures" / "coverage_grid.json"
DISPOSITIONS = ROOT / "notes" / "coverage_grid_dispositions.csv"


def main():
    argv = sys.argv[1:]
    as_csv = "--csv" in argv
    only = None
    for i, a in enumerate(argv):
        if a == "--area" and i + 1 < len(argv):
            only = argv[i + 1]

    cells = json.loads(GRID.read_text(encoding="utf-8"))["cells"]
    groups = {g["slug"]: g for g in sc.area_groups()}
    have = {(r["area"], r["cell"])
            for r in csv.DictReader(DISPOSITIONS.open(encoding="utf-8"))}

    areas = [only] if only else NEW_AREAS
    out = []
    for slug in areas:
        g = groups.get(slug)
        if g is None:
            print(f"ERROR: {slug!r} is not a covered service area", file=sys.stderr)
            return 1
        munis = g["municipalities"] + g["separated"] or [g["short"]]
        for c in cells:
            if (slug, c["id"]) in have:
                continue
            per_muni = c["expected_tier"] in ("municipal", "either")
            if per_muni and len(munis) > 1:
                note = ("PER-MUNICIPALITY — every one of these must be answered, and a regional "
                        "page is never evidence for a town: "
                        + " · ".join(f"{m}: ?" for m in munis))
            else:
                note = ""
            out.append({"area": slug, "cell": c["id"], "disposition": "", "row_ids": "",
                        "source": "", "date": "2026-08-21", "note": note})

    if as_csv:
        w = csv.DictWriter(sys.stdout,
                           fieldnames=["area", "cell", "disposition", "row_ids", "source",
                                       "date", "note"], lineterminator="\n")
        for r in out:
            w.writerow(r)
        return 0

    by_area = {}
    for r in out:
        by_area.setdefault(r["area"], []).append(r)
    tiers = {c["id"]: c["expected_tier"] for c in cells}
    print(f"COVERAGE-GRID SKELETON — {len(out)} cell(s) still undispositioned\n")
    for slug in areas:
        rows = by_area.get(slug, [])
        g = groups[slug]
        n_muni = len(g["municipalities"] + g["separated"]) or 1
        per = sum(1 for r in rows if tiers[r["cell"]] in ("municipal", "either"))
        print(f"  {slug:9s} {len(rows):>3d} cells · {n_muni:>2d} municipalit{'y' if n_muni==1 else 'ies'}"
              f" · {per} of them need an answer PER MUNICIPALITY"
              f" = {per * n_muni} town-level answers")
    tot = sum((sum(1 for r in by_area.get(s, []) if tiers[r["cell"]] in ("municipal", "either"))
               * (len(groups[s]["municipalities"] + groups[s]["separated"]) or 1))
              for s in areas)
    print(f"\n  town-level answers across these areas: {tot}")
    print(f"  area-level answers: {len(out) - sum(1 for r in out if tiers[r['cell']] in ('municipal','either'))}")
    print("\n  --csv emits the skeleton rows for appending to "
          "notes/coverage_grid_dispositions.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
