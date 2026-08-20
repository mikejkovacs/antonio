#!/usr/bin/env python3
"""
r1_fix_autism_ontario_served_region.py — session R1, 2026-08-20. One-shot, idempotent.

THE DEFECT THIS FIXES IS A PROCESS ONE, AND IT IS THE ONE W0 NAMED.

The Hamilton tier-2 build produced a genuine correction: our `loc_autism_ontario` row asserts
"Hamilton is in the Central West Region", and Autism Ontario publishes five future-dated Hamilton
events under its own region–city naming as "South – Hamilton – …". The build wrote that
correction into the row's `notes`.

`notes` is NOT in `COMPACT_FIELDS["local_resources"]`. It is store-only and invisible at runtime.
`service_system_region` IS served. So the correction was recorded and the model went on reading
the disputed value — which is exactly the failure W0 Part 2 flagged as the worked example for the
refresh method: **"a note in a field nobody serves is not a plan."** Our own row predicted the TTC
Fair Pass change in a field nobody served, and nothing acted on it either.

WHAT THE SERVED FIELD SHOULD SAY — AND WHY IT IS NOT "SOUTH".

The obvious fix is to flip Central West → South. Checked directly 2026-08-20, that would be
trading one asserted answer for another, and the sources disagree:

  · FOR South: Autism Ontario's own event feed names five future-dated Hamilton events
    "South – Hamilton – …" (a Tiger-Cats experience, Kyoto Claw Arcade, Adventure Village,
    the Canadian Warplane Museum tour, chocolate truffle making). That is the organisation
    stating, in its own naming, which region Hamilton sits in — and future-dated events are
    also the currency leg.
  · AGAINST South: `autismontario.com/region/south` describes the South Region as
    "Niagara, Brant, Haldimand, Norfolk" and does NOT name Hamilton.
  · AND a legacy path `autismontario.com/hamilton-wentworth-chapter/central-west-region`
    still resolves, which is where our "Central West" came from in the first place.

So this is the PEAK situation, and the project already has a rule for it (York's tier-2 shelf,
the YRDSB PEAK row): when a body contradicts itself, **BOTH SIDES SHIP AND WE DO NOT PICK ONE.**
Picking here would be worse than usual: a family sent to the wrong regional coordinator's inbox
gets silence, not a redirect.

What actually serves the family is that the region label is not load-bearing for them — the
contact is. The served field now says what is true (the organisation's own materials disagree)
and stops asserting a side, and the row keeps the provincial front door. The phone question goes
to the ledger.

Run from project root:  python3 scripts/r1_fix_autism_ontario_served_region.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESOURCES = ROOT / "data" / "local_resources.csv"

OLD = "Ontario (Hamilton = Central West Region)"
NEW = ("Ontario — province-wide. ⚠ Autism Ontario's own materials DISAGREE about which region "
       "Hamilton belongs to: its event feed publishes Hamilton events as \"South – Hamilton – …\" "
       "while autismontario.com/region/south lists the South Region as Niagara, Brant, Haldimand "
       "and Norfolk without naming Hamilton, and a legacy hamilton-wentworth chapter path still "
       "says Central West. Do not assert a region to a Hamilton family — use the provincial front "
       "door. Checked 2026-08-20.")


def main() -> int:
    with RESOURCES.open(encoding="utf-8", newline="") as f:
        rdr = csv.DictReader(f)
        fields = rdr.fieldnames
        rows = list(rdr)

    changed = False
    for r in rows:
        if r["resource_id"] != "loc_autism_ontario":
            continue
        if r["service_system_region"] == NEW:
            print("no change — already applied")
            return 0
        if OLD not in r["service_system_region"]:
            raise SystemExit(
                f"REFUSING TO WRITE: loc_autism_ontario.service_system_region is "
                f"{r['service_system_region']!r}, not the expected {OLD!r}. Someone else has "
                f"edited this field; reconcile by hand rather than letting a replace no-op.")
        r["service_system_region"] = r["service_system_region"].replace(OLD, NEW)
        r["last_verified_date"] = "2026-08-20"
        changed = True

    if not changed:
        raise SystemExit("loc_autism_ontario not found")

    with RESOURCES.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print("loc_autism_ontario.service_system_region — the disputed region no longer asserted")
    print("Now run: sh scripts/regenerate_artifacts.sh")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
