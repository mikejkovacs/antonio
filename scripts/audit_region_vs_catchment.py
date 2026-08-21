#!/usr/bin/env python3
"""
audit_region_vs_catchment.py — session W1, 2026-08-21.

FLAGS ROWS WHOSE OWN PROSE SAYS THEY SERVE AN AREA THEIR SERVED FILTER EXCLUDES.

`local_resources.service_system_region` is prose a human wrote about who the body serves.
`serves_municipalities` is the machine filter that decides whether a family ever sees the row.
When the first names an area the second omits, **the row already knows the answer and is not
acting on it** — and the family gets nothing.

Found independently by two Durham agents and again in Waterloo, five rows deep, before this
script existed. For `loc_employnext` the evidence was sitting **inside the row's own `notes`
field**. That is what makes this worth an instrument rather than a memory: nothing else reads
one field against the other, and the cross-surface X3 check only fires once an area is
`covered` — this fires while the area is still un-onboarded, which is when the fix is cheap.

⚠ **THIS IS A PROMPT, NOT A VERDICT — exactly like the coverage grid's detector.** Region prose
contains branch names, district names and street names that collide with area names:
"Mississauga Halton" is a home-care BRANCH, not a claim on Halton; "York Mills" is a Toronto
street; "Waterloo-Wellington" is a district inside a larger service map. Every flag is read by
a human, and the ones adjudicated as prose collisions are declared in NOT_A_CLAIM below with a
reason, so the next run is quieter and the reasoning is not lost.

    python3 scripts/audit_region_vs_catchment.py
    python3 scripts/audit_region_vs_catchment.py --strict     # exit 1 if any UNDECLARED flag
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import shard_classify as sc  # noqa: E402

# (resource_id, area_slug) -> why the prose is not a claim on that area.
NOT_A_CLAIM = {
    ("loc_karis", "waterloo"):
        "'West (Halton-Peel, Hamilton-Niagara & Waterloo-Wellington)' — DISTRICT names inside "
        "Karis's own service map, not a catchment. Its Waterloo-Wellington district is real but "
        "the row's Ontario scope is set by serves_municipalities.",
    ("loc_oh_athome_toronto", "halton"):
        "'Mississauga Halton' is the name of a home-care BRANCH that borders Toronto, listed to "
        "explain Toronto's own four-way split. Not a claim to serve Halton.",
    ("loc_willowdale_legal", "york"):
        "'north of York Mills' is a Toronto STREET. The clinic's catchment is North York.",
    ("loc_autism_ontario", "hamilton"):
        "The region field is a warning that Autism Ontario's OWN materials disagree about which "
        "region Hamilton belongs to. It is province-wide with no locale filter by design.",
    ("loc_autism_ontario", "niagara"):
        "Same field, same warning. Province-wide, no locale filter.",
}


def main():
    strict = "--strict" in sys.argv
    xw = {r["municipality"]: r for r in sc.load("geography_crosswalk")}
    areas = {}
    for g in sc.area_groups():
        areas[g["slug"]] = g["short"]

    rows = list(csv.DictReader((ROOT / "data" / "local_resources.csv").open(encoding="utf-8")))
    flags, declared = [], []
    for r in rows:
        region = r.get("service_system_region") or ""
        serves = {m.strip() for m in (r.get("serves_municipalities") or "").split("|") if m.strip()}
        served_areas = {sc.slug_of(xw[m]["service_area"]) for m in serves if m in xw}
        for slug, short in areas.items():
            # Word-boundary match on the AREA'S SHORT NAME, so 'York' does not fire on 'New York'
            # and 'Peel' does not fire inside another word.
            if not re.search(rf"\b{re.escape(short)}\b", region, re.I):
                continue
            if slug in served_areas:
                continue
            key = (r["resource_id"], slug)
            (declared if key in NOT_A_CLAIM else flags).append(
                (r["resource_id"], slug, region, sorted(served_areas)))

    print(f"REGION-vs-CATCHMENT AUDIT — {len(rows)} local resources")
    print(f"  {len(flags)} flag(s) to read · {len(declared)} declared prose collision(s)\n")
    for rid, slug, region, sa in flags:
        print(f"  ⚑ {rid}")
        print(f"      says it serves : {slug}")
        print(f"      region prose   : {region[:120]}")
        print(f"      actually serves: {sa or ['nothing — no covered area']}")
    if declared:
        print(f"\n  declared (not claims): "
              f"{', '.join(f'{rid}/{slug}' for rid, slug, _, _ in declared)}")
    print(f"\n{len(flags)} row(s) name an area their served filter omits. Each is a ROW to "
          f"extend, a CROSSWALK value to fix, or a prose collision to declare in "
          f"NOT_A_CLAIM — never a sweep. (Runbook v1.14: a catchment fix can over-claim "
          f"exactly as the original under-claimed.)")
    return 1 if (strict and flags) else 0


if __name__ == "__main__":
    sys.exit(main())
