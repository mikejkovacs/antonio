#!/usr/bin/env python3
"""
w1_fix_south_simcoe_home_care.py — session W1, 2026-08-21. One-shot, idempotent.

THREE SIMCOE MUNICIPALITIES HAD NO HOME-CARE DOOR. Surfaced by the cross-surface check
built as W1 step 0, on its first run:

    cross-surface X3: 3 covered municipalities name a oh_athome_region but no
    oh_athome_region-tagged local_resources row serves them (Adjala-Tosorontio,
    Bradford West Gwillimbury, New Tecumseth).

`geography_crosswalk` says those three are `Central`. `loc_oh_athome_york` IS the Central
branch and lists York Region's nine municipalities and stops there. So a family in Bradford,
Alliston or Everett arranging care for someone who cannot manage at home reached no branch at
all — not a wrong branch, none.

WHY THIS IS THE FIX AND NOT A CROSSWALK CORRECTION. The row's own notes already carried the
answer and correctly refused to ship it: a third-party registry record reading "Residency
Requirements: York Region, South Simcoe County, and parts of North Toronto and Etobicoke",
rejected on 2026-08-20 as 11.5 months old and outside any trust window. **That is precisely
the currency evidence this pass supplies**, first-party and dated today.

EVIDENCE, queried directly 2026-08-21 against the operator's own postal router
(`hccss-prod-func.azurewebsites.net/api/FindMyRegion`), full six-character codes taken from
pages that were loaded — ⚠ a bare FSA 404s with an empty body, and a MADE-UP suffix on a real
FSA can return a confident wrong answer (measured in Durham):

    L3Z 2A7  BWG Town Hall, 100 Dissette St, Bradford        -> {"name":"Central"}
    L9R 1A1  New Tecumseth Town Hall, 10 Wellington St E     -> {"name":"Central"}
    L0M 1J0  Everett      (Adjala-Tosorontio)                -> {"name":"Central"}
    L0G 1W0  Colgan       (Adjala-Tosorontio)                -> {"name":"Central"}
    L0G 1L0  Loretto      (Adjala-Tosorontio)                -> {"name":"Central"}

Corroborated by the two region pages' own office lists, read 2026-08-21:
  · Central publishes THREE offices — Markham (corporate), Newmarket, North York. Newmarket
    is the nearest branch office of ANY region to all three municipalities.
  · North Simcoe Muskoka publishes exactly ONE — Barrie.
Neither page enumerates municipalities, so neither confirms nor denies on its own. Stated
here rather than smoothed over: the router is the positive evidence and the office geography
is what makes it coherent.

⚠ AND THE BOUNDARY IS NOT CLEAN, so the row does not claim it is. The router answers by
POSTAL CODE, not by municipality, and Adjala-Tosorontio's edges leave Central:
    L0N 1R0  Rosemont (Dufferin edge)  -> {"name":"Central West"}
    L0M 1M0  Lisle    (Clearview edge) -> {"name":"North Simcoe Muskoka"}
The row is written to the township's populated core and says the edges differ, because the
province does not have the clean boundary a tidier row would assert.

GATE CLASS: this is a RECLASSIFYING edit — `serves_municipalities` changes, so the row newly
renders into the `simcoe` slice as well as `york`. Full gate (runbook §4A). It rides W1's,
which is full anyway. Measured cost to the simcoe slice: ~1,337 chars ≈ 545 tokens against
~1,406 tokens of estimated headroom.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATH = ROOT / "data" / "local_resources.csv"
RID = "loc_oh_athome_york"
ADD = ["Bradford West Gwillimbury", "New Tecumseth", "Adjala-Tosorontio"]

NAME = "Ontario Health atHome — Central (the branch serving York Region and south Simcoe)"
SHORT = "OH atHome Central (York + south Simcoe)"

SUMMARY = (
    "Government-funded home care — nursing, personal support, therapy at home, and school "
    "health support services. One branch, Central, covers all of York Region AND the "
    "south-Simcoe municipalities of Bradford West Gwillimbury, New Tecumseth and "
    "Adjala-Tosorontio; its offices are in Markham, Newmarket and North York, and Newmarket "
    "is the closest one to the south-Simcoe towns. You never need to work out which office "
    "is yours; call 1-833-515-1234 and the line routes you to the nearest one. Anyone can "
    "make a referral with your consent, including you. This is also the body a francophone "
    "family can ask for French service from — it is designated under the French Language "
    "Services Act with no limit on which of its services that covers."
)

NOTE_ADD = (
    " ** W1 (2026-08-21) — SOUTH SIMCOE ADDED, and it closes a gap where three municipalities "
    "had NO home-care door at all. Surfaced by the cross-surface consistency check (X3) built "
    "as W1 step 0: geography_crosswalk said Bradford West Gwillimbury, New Tecumseth and "
    "Adjala-Tosorontio are `Central`, and no Central-tagged row served them. THE CURRENCY "
    "EVIDENCE THIS ROW SAID IT LACKED NOW EXISTS. The 2026-08-20 note rejected a third-party "
    "registry's 'York Region, South Simcoe County, and parts of North Toronto and Etobicoke' "
    "as 11.5 months old — correctly. Replaced with the operator's OWN postal router, queried "
    "2026-08-21, full six-character codes from loaded pages: L3Z 2A7 (BWG Town Hall) -> "
    "Central; L9R 1A1 (New Tecumseth Town Hall) -> Central; L0M 1J0 Everett, L0G 1W0 Colgan "
    "and L0G 1L0 Loretto (Adjala-Tosorontio) -> Central. Corroborated by office geography read "
    "the same day: Central publishes Markham, Newmarket and North York, and Newmarket is the "
    "nearest branch office of any region to all three; North Simcoe Muskoka publishes only "
    "Barrie. ⚠ NEITHER REGION PAGE ENUMERATES MUNICIPALITIES, so neither confirms nor denies "
    "— the router is the positive evidence and the office geography is what makes it coherent. "
    "⚠ THE BOUNDARY IS NOT CLEAN AND THIS ROW DOES NOT CLAIM IT IS: the router answers by "
    "POSTAL CODE, not by municipality, and Adjala-Tosorontio's edges leave Central — L0N 1R0 "
    "(Rosemont, Dufferin edge) returns Central West and L0M 1M0 (Lisle, Clearview edge) "
    "returns North Simcoe Muskoka. Written to the township's populated core. For a family at "
    "either edge the single safe instruction is the one the operator gives anyway: call "
    "1-833-515-1234 and let it route. ⚠ A MADE-UP SUFFIX ON A REAL FSA CAN RETURN A CONFIDENT "
    "WRONG ANSWER (measured in Durham, W1) and a bare FSA 404s with an empty body — every code "
    "above is a real address taken from a page that was loaded."
)


def main():
    rows = list(csv.DictReader(PATH.open(encoding="utf-8")))
    header = list(rows[0].keys())
    row = next((r for r in rows if r["resource_id"] == RID), None)
    if row is None:
        print(f"ERROR: {RID} not found", file=sys.stderr)
        return 1

    have = [m.strip() for m in row["serves_municipalities"].split("|") if m.strip()]
    missing = [m for m in ADD if m not in have]
    if not missing and row["name"] == NAME:
        print("already applied — nothing to do")
        return 0

    row["serves_municipalities"] = "|".join(have + missing)
    row["name"] = NAME
    row["short_name"] = SHORT
    row["plain_language_summary"] = SUMMARY
    row["service_system_region"] = "Central (York Region + south Simcoe)"
    if "W1 (2026-08-21) — SOUTH SIMCOE ADDED" not in row["notes"]:
        row["notes"] = row["notes"].rstrip() + NOTE_ADD
    row["last_verified_date"] = "2026-08-21"

    with PATH.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=header, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"extended {RID} with: {', '.join(missing)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
