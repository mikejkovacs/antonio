#!/usr/bin/env python3
"""
apply_w0p2_york_tier2_edits.py — W0 Part 2 York TIER 2, the one edit the split requires.

Companion to scripts/add_w0p2_york_tier2_rows.py. Run the rows script FIRST: this edit
points at nine rows that script creates, and applying it alone would leave the data with a
row that references nine programmes nobody carries.

ONE EDIT, AND IT IS A DEMOTION, NOT AN APPEND.

  prog_york_windrow_snow_clearing shipped in tier 1 as ONE row carrying all nine of York's
  municipal snow services, their four service shapes and each town's own whole-household
  gate quoted. It shipped that way for a stated reason: the verifier's verdict was NINE rows
  ("one row would be wrong in seven of nine") but three towns had no URL that could be
  stored, and splitting then would have published two or three rows with empty or guessed
  doors. That block is now cleared — Richmond Hill's page was found (it had MOVED, not been
  discontinued), Newmarket's was loaded for the first time, and Vaughan's was read in a
  browser — so the nine rows exist and this row must stop being a second copy of them.

  What it becomes: the REGIONAL INDEX. It keeps the four shapes, the non-overlapping
  application sequence, the "no programme keyed to disability is not the same as no help"
  lesson, and the cross-town comparison of the household gates — the things that are true
  ACROSS the nine and belong nowhere else. It hands off each town's verbatim gate, fee, cap
  and URL to that town's own row. Nothing verified is lost; it stops being said twice.

  ⚠ THIS IS NOT A CONFIDENCE CHANGE. Every fact removed here is re-published, verbatim, on
  the town row named in the same sentence. The row stays high.

Idempotent: the edit checks for its own end state before writing.

Run from project root:  python3 scripts/apply_w0p2_york_tier2_edits.py
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"

NINE = (
    "prog_vaughan_windrow_clearing (universal, no application) - "
    "prog_richmondhill_windrow_clearing (universal by opt-out, November 15) - "
    "prog_newmarket_windrow_pilot (means-tested, ODSP route, capped at 100) - "
    "prog_aurora_windrow_removal ($200 fee) - prog_georgina_snow_clearing_assistance - "
    "prog_king_senior_snow_removal - prog_markham_windrow_assistance (age floor 60) - "
    "prog_ws_windrow_clearing - prog_eg_snow_removal_grant ($150 back, 75 grants)"
)


def edit_csv(path, key_col, edits):
    with path.open(encoding="utf-8", newline="") as f:
        rdr = csv.DictReader(f)
        fields = rdr.fieldnames
        rows = list(rdr)
    seen = set()
    changed = 0
    for r in rows:
        if r[key_col] in edits:
            seen.add(r[key_col])
            if edits[r[key_col]](r):
                changed += 1
    for missing in sorted(set(edits) - seen):
        sys.exit(f"ERROR: {path.name} has no row {missing!r} — refusing to write a partial edit")
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"  {path.name}: {changed} row(s) edited")


def windrow_index(r):
    """The nine towns now have their own rows. This row becomes the index across them."""
    if "prog_vaughan_windrow_clearing" in r["notes"]:
        return False

    r["name"] = (
        "Which York town clears your windrow, and which does not — the nine municipal snow "
        "services compared"
    )
    r["short_name"] = "York windrow — which town does what"
    r["plain_language_summary"] = (
        "Every one of York's nine towns and cities does something about the ridge of snow the "
        "plough leaves across your driveway, and they do four different things — so the answer "
        "depends entirely on where you live, and each town has its own entry in this data with "
        "its own rules. In Vaughan every driveway is cleared automatically and free, with nothing "
        "to apply for. In Richmond Hill it is automatic too unless you opt out by November 15. In "
        "Aurora, Georgina, King, Markham, Newmarket and Whitchurch-Stouffville you apply and "
        "qualify. In East Gwillimbury the town clears nothing at all — it gives you $150 back "
        "after you have hired and paid a contractor yourself. Two things catch families out "
        "everywhere. The gate is usually not about the disabled person: in several towns every "
        "adult in the household has to be unable to shovel, so a disabled parent living with a "
        "healthy teenager does not qualify. And the application windows are short, they do not "
        "overlap, and most of them open in late summer or early autumn — so this is a diary "
        "item, not something to sort out when it snows."
    )
    r["diagnosis_gate_notes"] = (
        "⚠ THE HOUSEHOLD GATES DIFFER TOWN BY TOWN AND EACH TOWN'S OWN SENTENCE IS ON ITS OWN "
        "ROW — paraphrase loses the answer, so read the town's row, not this one. What is true "
        "across them: the test is usually applied to EVERYONE in the household, not to the "
        "person with the disability, and the age at which another person in the house counts "
        "as able-bodied is different everywhere — Georgina 12, Aurora 16, Newmarket 18, Markham "
        "60. Markham's 60 is the only age-60 floor in York and its medical route covers ages 12 "
        "to 60, squarely in our population. East Gwillimbury's wording is the narrowest of the "
        "nine — 'a permanent physical disability' — and neither adjective may be softened. "
        "Newmarket is the only one that is means-tested as well, and its disability route runs "
        "on ODSP receipt rather than an income document."
    )
    r["typical_annual_value_notes"] = (
        "Free in every town that clears, with two exceptions that matter to a household budget: "
        "Aurora charges a $200 non-refundable fee per household, and East Gwillimbury pays a "
        "$150 grant instead of clearing, capped at 75 grants and paid only after the resident "
        "has hired and paid a contractor. Newmarket's service is free but capped at 100 "
        "approved applicants, first come first served."
    )
    r["overview_url"] = ""
    r["eligibility_url"] = ""
    r["alt_action_urls"] = ""
    r["last_verified_date"] = VERIFIED
    r["notes"] = (
        "⭐ THIS ROW IS THE INDEX ACROSS THE NINE, NOT A SUBSTITUTE FOR THEM. Each town now has "
        "its own row with its own verbatim gate, fee, cap, window and URL: " + NINE + ". "
        "THE FOUR SHAPES, and telling a family the wrong one is a failure moment: (1) UNIVERSAL, "
        "AUTOMATIC, NO APPLICATION — Vaughan. (2) UNIVERSAL BY OPT-OUT — Richmond Hill, cleared "
        "unless you decline by November 15. (3) APPLICATION-GATED — Aurora, Georgina, King, "
        "Markham, Newmarket, Whitchurch-Stouffville. (4) CASH REIMBURSEMENT, THE TOWN CLEARS "
        "NOTHING — East Gwillimbury. Saying 'your town will clear your windrow' is wrong in East "
        "Gwillimbury and misleading in the six application-gated towns; telling a Vaughan family "
        "to apply is wrong too, because there is nothing to apply for. ⭐ THE LESSON THIS SET "
        "TAUGHT, and it generalises: a sweep recorded Vaughan as a verified ABSENCE because no "
        "Vaughan programme is keyed to disability. That is literally true and produces the wrong "
        "caregiver answer, because every Vaughan driveway is already cleared. 'No programme "
        "keyed to disability' and 'no help available' are different findings, and only one of "
        "them is an answer. ⏰ THE WINDOWS DO NOT OVERLAP, and as of 2026-08-20 ZERO of the nine "
        "were open: King opens first, historically about August 25 and closing about October 24; "
        "then Newmarket, last published as September 1-30; then Aurora, October 2 to November 1; "
        "then Richmond Hill's opt-out deadline of November 15. Georgina and Whitchurch-Stouffville "
        "publish no date and say to check back in the fall; Markham publishes none on its winter "
        "page. Carry it as a diarisable sequence, never as 'the window is open'. ⚠ Richmond "
        "Hill's page MOVED within richmondhill.ca — the old windrow path 404s and the live one is "
        "on that town's row. A 404 on a municipal page is a move until proven otherwise. "
        "⚠ vaughan.ca is browser-lane-only: it returned HTTP 403 to every fetch lane on "
        "2026-08-20, sitemap included."
    )
    r["funding_period_rules"] = (
        "Annual, per municipality, and the windows do not overlap: King about August 25 to "
        "October 24 - Newmarket last published September 1-30 - Aurora October 2 to November 1 - "
        "Richmond Hill opt-out by November 15. Georgina requires re-application every year. Each "
        "town's own row carries its current status."
    )
    return True


if __name__ == "__main__":
    print("W0 Part 2 York (tier 2) — edits")
    edit_csv(ROOT / "data" / "programs.csv", "program_id",
             {"prog_york_windrow_snow_clearing": windrow_index})
