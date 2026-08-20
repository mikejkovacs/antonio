#!/usr/bin/env python3
"""
r1_fix_home_care_boundaries.py — session R1, 2026-08-20. One-shot, idempotent.

TWO LIVE-WRONGNESS CORRECTIONS to `data/geography_crosswalk.csv`, both surfaced by the Peel
tier-2 build and both re-verified independently before being written here.

They are corrections to EXISTING rows that fix live wrongness in a served field, which is the
class the ratified corrections-pass rule covers (owner, on review, 2026-08-19). Both land in
slices only — `oh_athome_region` and `notes` render into the area slice, not into core.

────────────────────────────────────────────────────────────────────────────────────────────
1. BURLINGTON — `oh_athome_region` is WRONG, and it is wrong in the direction that hurts.
────────────────────────────────────────────────────────────────────────────────────────────
The row says `Mississauga Halton`, and its note says "Home care for all of Halton is Ontario
Health atHome Mississauga Halton (no per-city split)". There IS a per-city split.

  · Ontario Health atHome's own HNHB region page, under "Hamilton Niagara Haldimand Brant Area
    Local Offices", read 2026-08-20: "Burlington — 440 Elizabeth Street, 4th Floor, Burlington,
    ON, L7R 2M1". The Mississauga Halton region page lists Mississauga, Etobicoke and Milton
    and NO Burlington office.
  · Its own routing API, queried directly 2026-08-20
    (`hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=`): L7R and L7L both return
    `{"name":"Hamilton Niagara Haldimand Brant"}`, while Oakville (L6H) and Milton (L9T) return
    `{"name":"Mississauga Halton"}`.

**Our own repo already knew.** `notes/coverage_grid_dispositions.csv` line 22 (2026-08-12)
reads "THE BOUNDARY SPLITS HALTON. Burlington -> HNHB (440 Elizabeth St, 905-639-5228);
Oakville/Milton/Halton Hills -> Mississauga Halton… Confirmed three independent ways", and
`loc_oh_athome_hnhb` carries Burlington in `serves_municipalities`. The crosswalk was the ONLY
surface carrying the wrong value — which is the interesting part: two sources inside one system
disagreeing is invisible to every freshness check we run, because both URLs are live and both
rows look verified. Nothing flags a contradiction; only a reader does.

**Why it hurts.** A Burlington family is told to arrange home care through a branch that has no
office for them and whose page does not list their city — at the point of arranging care for
someone who cannot manage at home.

────────────────────────────────────────────────────────────────────────────────────────────
2. MISSISSAUGA — the note hedges a fact we can now state.
────────────────────────────────────────────────────────────────────────────────────────────
It reads "(note NE-Mississauga/Malton historically sits in Central West)". "Historically" is
doing the work of an unverified claim. Measured against the same API 2026-08-20: **L4T, L4V,
L5S and L5T return Central West; L5B and L5M return Mississauga Halton.** So it is current, not
historical, and it is four forward sortation areas rather than a vague north-east.

`oh_athome_region` stays `Mississauga Halton` — it is a single-value field and that is the
answer for most of the city. The exception belongs in the note, stated precisely enough that a
Malton family is not sent to the wrong branch.

Run from project root:  python3 scripts/r1_fix_home_care_boundaries.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CROSSWALK = ROOT / "data" / "geography_crosswalk.csv"

OLD_BURLINGTON = "Home care for all of Halton is Ontario Health atHome Mississauga Halton (no per-city split)."
NEW_BURLINGTON = (
    "Home care for Burlington is Ontario Health atHome HAMILTON NIAGARA HALDIMAND BRANT (HNHB), "
    "not Mississauga Halton — THE HOME-CARE BOUNDARY SPLITS HALTON and Burlington is the "
    "exception. HNHB's own region page lists a Burlington office at 440 Elizabeth Street, 4th "
    "Floor, L7R 2M1 (read 2026-08-20); the Mississauga Halton page lists no Burlington office at "
    "all; and Ontario Health atHome's own postal routing returns HNHB for every Burlington "
    "forward sortation area. Oakville, Milton and Halton Hills ARE Mississauga Halton. Intake for "
    "either is the same number, 1-833-515-1234, which auto-routes — so a family is not stranded "
    "by this, but naming the wrong branch sends them to a page that does not list their city."
)

# NB: assembled from the row itself, not retyped. The first draft of this constant retyped the
# sentence and the replace() silently no-opped; the assertions below are what caught it, which is
# the same failure the Burlington correction is about — a wrong value that nothing flags.
OLD_MISSISSAUGA = (
    "Home care for Mississauga is Ontario Health atHome Mississauga Halton (Brampton and Caledon"
    " fall under Central West instead \u2014 the home-care boundary splits Peel; note"
    " NE-Mississauga/Malton historically sits in Central West)."
)
NEW_MISSISSAUGA = (
    "Home care for Mississauga is Ontario Health atHome Mississauga Halton for most of the city, "
    "but the home-care boundary splits Peel TWICE. Brampton and Caledon fall under Central West. "
    "And so does the Malton / airport belt: measured against Ontario Health atHome's own postal "
    "routing on 2026-08-20, the forward sortation areas L4T, L4V, L5S and L5T return CENTRAL "
    "WEST, while L5B and L5M return Mississauga Halton. This was previously carried as "
    "\"NE-Mississauga/Malton historically sits in Central West\" — it is current, not historical, "
    "and it is those four FSAs. Intake for either branch is 1-833-515-1234 and auto-routes."
)


def main() -> int:
    with CROSSWALK.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)

    changed = []
    for r in rows:
        # Guard on the service area as well as the name: since S1 the spine carries every Ontario
        # municipality and a bare name match is how the City of Hamilton was handed the Township
        # of Hamilton's designation.
        if r["municipality"] == "Burlington" and r["service_area"] == "Region of Halton":
            if r["oh_athome_region"] != "Hamilton Niagara Haldimand Brant (HNHB)":
                r["oh_athome_region"] = "Hamilton Niagara Haldimand Brant (HNHB)"
                r["notes"] = r["notes"].replace(OLD_BURLINGTON, NEW_BURLINGTON)
                r["last_verified_date"] = "2026-08-20"
                changed.append("Burlington (oh_athome_region + notes)")
        if r["municipality"] == "Mississauga" and r["service_area"] == "Region of Peel":
            if OLD_MISSISSAUGA in r["notes"]:
                r["notes"] = r["notes"].replace(OLD_MISSISSAUGA, NEW_MISSISSAUGA)
                r["last_verified_date"] = "2026-08-20"
                changed.append("Mississauga (notes — the Malton FSAs)")

    if not changed:
        print("no change — both corrections are already applied")
        return 0

    # Fail loudly rather than write a half-applied fix: if a target string has drifted, the
    # replace() above silently no-ops and the row keeps its wrong value while this script
    # reports success. That is the shape of the bug it is fixing.
    for r in rows:
        if r["municipality"] == "Burlington" and r["service_area"] == "Region of Halton":
            assert "no per-city split" not in r["notes"], \
                "Burlington's note still claims no per-city split — the replace target drifted"
            assert r["oh_athome_region"].startswith("Hamilton Niagara"), \
                "Burlington's oh_athome_region did not take"
        if r["municipality"] == "Mississauga" and r["service_area"] == "Region of Peel":
            # Check the TARGET is gone, not that a phrase is absent: the new note deliberately
            # quotes the old wording ("previously carried as ..."), so a phrase-absence assertion
            # fires on its own replacement text. It did, on the first run.
            assert OLD_MISSISSAUGA not in r["notes"], \
                "Mississauga's note still hedges — the replace target drifted"

    with CROSSWALK.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print("corrected: " + " · ".join(changed))
    print("Now run: sh scripts/regenerate_artifacts.sh")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
