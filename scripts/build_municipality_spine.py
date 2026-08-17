#!/usr/bin/env python3
"""
build_municipality_spine.py — extend `data/geography_crosswalk.csv` to EVERY Ontario
municipality (session S1, `notes/ontario_expansion_plan.md`).

WHAT THE SPINE IS FOR. Two different jobs were tangled under the word "geography" for three
sessions, and the 2026-08-14 owner decisions split them apart:

  Job 1 — figure out WHERE the person is. They type or say a place name; the system maps it
          to a municipality. A place-name list. Mechanical. THIS FILE.
  Job 2 — know WHICH BODIES serve that municipality (DSO region, Passport agency, home-care
          branch, CTC, school boards). Agency catchments. Genuine research, done per area at
          onboarding. NOT this file — those columns stay empty on an uncovered row.

So every Ontario municipality gets a row, and a `covered` flag says whether we have a local
tier for it. An uncovered row exists so the system RECOGNISES the name — so it can say
plainly "we don't have local specifics for Kenora yet" instead of treating the word as if
the family had said nothing at all, and so `npm run gaps:areas` can measure real demand.

WHY THIS IS A GENERATOR AND NOT A HAND EDIT. E0d measured a blind re-derivation of Halton's
place names recovering 11 of 28. The fix is not a better prompt: municipality names are a
PUBLISHED FACT, so they are read from the committed MMAH snapshot
(`scripts/fixtures/projected_ontario_crosswalk.csv`, built by
`build_projected_ontario_names.py`) and never typed. `validate_data.py` then holds every row
in `data/` to that same snapshot on every commit — name, designation, tier, upper tier, and
(for covered rows) service-area assignment.

WHAT IT WILL NOT TOUCH. Covered rows are rewritten only in the columns this script owns
(`covered`); their Job 2 columns, notes and `former_municipalities` are left exactly as
committed. Onboarding an area (W0/W1/W2) is what flips `covered` to true and fills the rest.

Usage:
  python3 scripts/build_municipality_spine.py            # write the spine rows
  python3 scripts/build_municipality_spine.py --check    # exit 1 if data/ is out of sync
"""
import argparse
import csv
import sys
import unicodedata
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CROSSWALK = ROOT / "data" / "geography_crosswalk.csv"
AUTHORITY = ROOT / "scripts" / "fixtures" / "projected_ontario_crosswalk.csv"

# The date the MMAH snapshot behind AUTHORITY was fetched (see notes/ontario_wave_manifest.md).
# It is the row's last_verified_date because it is literally what the row was verified against.
SNAPSHOT_DATE = "2026-08-12"

SPINE_NOTE = ("Spine row (session S1): carried so the system recognises the place name. "
              "No local tier yet — service_area and the regional-body columns (cmsm, "
              "dso_region, oh_athome_region, ctc_name, school_boards) are filled when the "
              "area is onboarded, which is also when `covered` flips to true.")

STATUS_TO_TYPE = {"Single Tier": "single_tier", "Lower Tier": "lower_tier"}

# Prefixes an upper-tier name can carry. Stripping them leaves the geographic area MMAH
# names the municipality under, which is the form both spellings of an upper tier share.
UPPER_TIER_PREFIXES = ("Regional Municipality of ", "Region of ", "United Counties of ",
                       "County of ", "District Municipality of ", "District of ")


def short(upper_tier: str) -> str:
    for pre in UPPER_TIER_PREFIXES:
        if upper_tier.startswith(pre):
            return upper_tier[len(pre):].strip()
    return upper_tier.strip()


def fold(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("’", "'").replace("&", "and")
    s = re.sub(r"[‐-―\-/]+", " ", s)
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", "", s.lower())).strip()


def load_authority() -> list:
    """Every Ontario municipality a family can live in — the 444 minus the 30 upper-tier
    containers, which are not places anybody lives in and reach the matcher as AREA names
    instead (`build_locale_matcher.area_forms`)."""
    with AUTHORITY.open(encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if r["municipal_status"] != "Upper Tier"]


def build() -> tuple:
    with CROSSWALK.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        existing = list(reader)
        fields = list(reader.fieldnames)

    if "covered" not in fields:
        fields.append("covered")

    # Key every row by (name, tier, upper tier). The name alone is not a key — the City of
    # Hamilton and the Township of Hamilton in Northumberland are two municipalities — and the
    # upper tier alone is not either, since a single-tier municipality has none. The upper tier
    # is compared by its GEOGRAPHIC AREA rather than its full legal name, because four covered
    # rows predate the snapshot and write it the everyday way ("Region of Peel") rather than
    # the legal way ("Regional Municipality of Peel"). Those strings are SERVED bytes;
    # rewriting them to satisfy a join would move the prompt for every Peel and Halton family
    # and change nothing a family reads.
    authority = load_authority()
    have = {(fold(r["municipality"]), r["municipality_type"], fold(short(r.get("upper_tier", ""))))
            for r in existing}

    for r in existing:
        r["covered"] = "true"

    added = []
    for a in authority:
        tier = STATUS_TO_TYPE[a["municipal_status"]]
        key = (fold(a["municipality"]), tier,
               fold(a["geographic_area"]) if tier == "lower_tier" else "")
        if key in have:
            continue
        added.append({
            "municipality": a["municipality"],
            "municipality_type": STATUS_TO_TYPE[a["municipal_status"]],
            "designation": a["designation"],
            "upper_tier": a["upper_tier"],
            "service_area": "",
            "former_municipalities": a["former_municipalities_mmah"],
            "cmsm": "", "dso_region": "", "oh_athome_region": "",
            "ctc_name": "", "school_boards": "",
            "last_verified_date": SNAPSHOT_DATE,
            "confidence": "high",
            "notes": SPINE_NOTE,
            "covered": "false",
        })

    # Covered rows keep their committed file order — the renderer walks the CSV in order and
    # a reshuffle would move served bytes for no reason. Spine rows go after, alphabetically.
    added.sort(key=lambda r: (r["municipality"], r["upper_tier"]))
    return fields, existing + added, len(added)


def write(fields, rows):
    with CROSSWALK.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fields})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if data/geography_crosswalk.csv is missing spine rows (CI)")
    args = ap.parse_args()

    fields, rows, added = build()
    if args.check:
        if added:
            sys.stderr.write(
                f"STALE: {CROSSWALK.relative_to(ROOT)} is missing {added} municipalities that "
                f"exist in {AUTHORITY.name}. Run scripts/build_municipality_spine.py\n")
            sys.exit(1)
        sys.stderr.write("municipality spine complete\n")
        return

    write(fields, rows)
    covered = sum(1 for r in rows if r["covered"] == "true")
    sys.stderr.write(
        f"  MUNICIPALITY SPINE — {len(rows)} municipalities ({covered} covered, "
        f"{len(rows) - covered} recognised-only); {added} added this run\n")


if __name__ == "__main__":
    main()
