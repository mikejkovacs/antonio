#!/usr/bin/env python3
"""
apply_w0p2_peel_tier2_edits.py — PEEL TIER 2's corrections and cross-references (one-shot,
idempotent).

Companion to add_w0p2_peel_tier2_rows.py. Five edits, and every one exists because tier 2 turned
something that was PROSE ON ANOTHER ROW into a row of its own, or because a fact was re-verified
in this pass and moved. Both sides are quoted where a fact moved. Idempotent: each edit checks
for its own marker before writing.

Nothing here deletes carried prose. A tier-1 row that summarises a service now has a pointer to
the row that carries it in full; the summary stays, because an answer that reaches only the
tier-1 row should still be right.

Refutations respected — checked and NOT changed:
  · loc_oh_athome_hnhb keeps Burlington in serves_municipalities. It is RIGHT: all seven
    Burlington FSAs return "Hamilton Niagara Haldimand Brant" from Ontario Health atHome's own
    postal-code API, and the HNHB region page lists a Burlington office (440 Elizabeth Street,
    4th Floor, L7R 2M1). It is data/geography_crosswalk.csv that is wrong to file Burlington
    under Mississauga Halton. That crosswalk row is NOT touched here — it is a geography
    correction with its own blast radius, and it is written up in the build report with both
    quotes so the owner can decide.
  · loc_kerrys_place keeps an EMPTY administers_programs. Ten Kerry's Place programme rows
    already exist and tier 1 deliberately left that field empty rather than half-populate it;
    adding one id would make the field look complete when it is not.
  · prog_mississauga_adapted_programs keeps the Mississauga Snoezelen Pool Program. It is a
    Mississauga programme on a Mississauga row and it is correctly placed; only the BRAMPTON and
    CALEDON facilities graduate to rows of their own.

Run from project root:  python3 scripts/apply_w0p2_peel_tier2_edits.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"
MARK = "W0P2 PEEL TIER 2 (2026-08-20):"


def edit_csv(path, key_col, edits):
    with path.open(encoding="utf-8", newline="") as f:
        rdr = csv.DictReader(f)
        fields = rdr.fieldnames
        rows = list(rdr)
    seen, changed = set(), 0
    for r in rows:
        fn = edits.get(r[key_col])
        if fn:
            seen.add(r[key_col])
            if fn(r):
                changed += 1
    missing = set(edits) - seen
    if missing:
        raise SystemExit(f"ERROR: {path.name} has no row for {sorted(missing)}")
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"  {path.name}: {changed} row(s) edited")


def _note(r, text):
    if MARK in r["notes"]:
        return False
    r["notes"] += " " + MARK + " " + text
    r["last_verified_date"] = VERIFIED
    return True


# ── programs.csv ────────────────────────────────────────────────────────────────────────

def earlyon_resource_consultant(r):
    """The PIPP scope ruling, made explicit, plus the URL that moved under it.

    Tier 1 carried PIPP here as a routing fact and wrote '(Carried here as a routing fact; PIPP
    has no row yet.)' — which reads as a to-do. It is not a to-do; it is a scope decision, and
    saying so stops the next pass re-opening it."""
    if MARK in r["notes"]:
        return False
    return _note(
        r,
        "PIPP WAS RE-VERIFIED FIRST-PARTY IN THIS PASS AND STILL GETS NO ROW — the reason is the "
        "disability-relevance rule, not a gap in the evidence. wheretostart.ca's own PIPP page, "
        "read 2026-08-20, publishes the whole gate and it is caregiver distress plus an age: 'You "
        "may be eligible for PIPP if you have a child under 3 years of age and you're: Feeling sad, "
        "worried, or alone. Finding it hard to know what your child needs. Dealing with stressful "
        "life events.' There is no disability, developmental-delay or special-needs eligibility "
        "anywhere on it. It is real, free, live and worth telling a family about — a partnership of "
        "the Region of Peel, EarlyON and EveryMind delivered at 3 EarlyON locations in Brampton and "
        "Mississauga, with two parts ('eligible families attend an in-centre program and are also "
        "supported by a child and family clinician who provides confidential online, or in-home "
        "sessions'). It is routing knowledge, not a benefit row. ⚠ URL MOVED: the route tier 1 "
        "recorded, wheretostart.ca/infant-toddler-services, now 301s to "
        "wheretostart.ca/infant-toddler — both resolve today; store the destination. Provider "
        "referrals go to info@wheretostart.ca or fax 905-696-0352; Mirella DiSanto, Clinical "
        "Supervisor, mdisanto@everymind.ca / 647-209-9206. The intake number 905-451-4655 is "
        "unchanged and is now carried on loc_wheretostart. THE OTHER SERVICE ON THE SAME PAGE that "
        "a family with a young child needs is PIRS (prog_pirs) — free, no diagnosis required, but "
        "only for a child 12 and under WHO ATTENDS licensed child care in Peel; if the child is at "
        "home, the Region's own redirect is Infant and Child Development Services Peel "
        "(loc_icds_peel).")


def adapted_programs(r):
    """Two of the three municipal sensory facilities graduate to rows."""
    if MARK in r["notes"]:
        return False
    return _note(
        r,
        "THE OTHER TWO SENSORY FACILITIES NOW HAVE THEIR OWN ROWS and carry the full operational "
        "layer this row could only summarise: Brampton's Multi-sensory Room at Paul Palleschi "
        "Recreation Centre is prog_brampton_multisensory_room (two drop-in bands — 6 months to 4 "
        "years and 14+; drop-in and rental rates still unpublished), and Caledon's Snoezelen Room "
        "at CCRW is prog_caledon_snoezelen_room ($5.75 incl. HST per 30-minute block; the room is "
        "NOT staffed during use, a support person must stay and must complete an orientation before "
        "the first visit; no residency restriction published, so a Mississauga family can book it). "
        "Mississauga's own Snoezelen Pool Program stays HERE — it is a Mississauga programme on the "
        "Mississauga row. The summary above is deliberately not deleted: an answer that reaches "
        "only this row should still be right about all three. Also new alongside this row: "
        "prog_mississauga_therapeutic_recreation, the adult/chronic-condition parent stream, which "
        "also lists Snoezelen and Sensory Friendly Swim — those two are modelled HERE and must not "
        "be duplicated there.")


def miway_support_person_fare(r):
    if MARK in r["notes"]:
        return False
    return _note(
        r,
        "THE SUNFLOWER PROGRAM NOW HAS ITS OWN ROW: prog_miway_sunflower. It carries the pickup "
        "point (the Information Booth inside the City Centre Transit Terminal, or "
        "miwayhelps@mississauga.ca), the verbatim wording that names the carer, and the fact that "
        "there is no diagnosis test of any kind. It is the only Peel transit row that reaches the "
        "invisible-disability population without going through mobility framing. Brampton "
        "Transit's and TransHelp's analogue is prog_magnuscards_peel — and MiWay is still NOT a "
        "MagnusCards participant.")


def brampton_transit_support_person_fare(r):
    if MARK in r["notes"]:
        return False
    return _note(
        r,
        "MAGNUSCARDS NOW HAS ITS OWN ROW: prog_magnuscards_peel, carrying both agencies' deck "
        "lists verbatim — Brampton Transit's seven and TransHelp's six, including 'Buy and use taxi "
        "vouchers' (which matches the live prog_peel_taxi_vouchers programme) and 'Travel beyond "
        "Peel's borders'. Mississauga's analogue is prog_miway_sunflower, not MagnusCards.")


# ── local_resources.csv ─────────────────────────────────────────────────────────────────

def erinoakkids(r):
    """Four more ErinoakKids programme rows, so the provider's own index must name them."""
    if MARK in r["notes"]:
        return False
    r["administers_programs"] = (
        "prog_special_needs_resourcing|prog_erinoak_smartstart_hub|"
        "prog_erinoak_family_support_fund_peel|prog_erinoak_ssah_fund_management|"
        "prog_erinoak_independent_living|prog_erinoak_respite|prog_erinoak_adrs|"
        "prog_erinoak_transitions|prog_erinoak_preschool_speech_language|"
        "prog_erinoak_oap_delivery")
    return _note(
        r,
        "FOUR MORE PROGRAMME ROWS ADDED and indexed above: prog_erinoak_adrs (Assistive Device "
        "Resource Service), prog_erinoak_transitions, prog_erinoak_preschool_speech_language and "
        "prog_erinoak_oap_delivery. ⚠ TWO MORE SOFT-404 PATHS FOUND IN THIS PASS, on top of the "
        "three already recorded — a 200 from this host still proves nothing, verify the <title>: "
        "/all-services/services/transitions-services is a soft-404 (live path is "
        "/all-services/family-supports/TRANSITIONS-SERVICES) and "
        "/all-services/services/autism/service-offerings is a soft-404 (live path is "
        "/all-services/services/AUTISM-SERVICES/service-offerings). Both live paths confirmed by "
        "<title> 2026-08-20. ⚠ THE ORGANISATION SPELLS ITS DEVICE SERVICE SINGULAR: 'Assistive "
        "Device Resource Service', not 'Devices'. ⚠ THE CATCHMENT SENTENCE IS NOT ON THE AUTISM "
        "SERVICE-OFFERINGS PAGE — 'reside in', 'Dufferin' and 'Peel, Halton' all return zero there. "
        "The Peel/Halton/Dufferin catchment is real and belongs to THIS row and the organisation's "
        "service-area pages; never cite it to a programme page. ⭐ prog_erinoak_adrs PARTIALLY "
        "ANSWERS THE PROJECT'S STANDING 'no published ADP authorizer registry' ABSENCE — a named "
        "authorizer with published criteria, for children only and only for communication devices, "
        "writing aids and adapted access. Do not over-claim it. ⚠ PRESCHOOL SPEECH AND LANGUAGE: "
        "'lead agency' returns ZERO on that page — do not call ErinoakKids the lead agency for it.")


PROGRAM_EDITS = {
    "prog_peel_earlyon_resource_consultant": earlyon_resource_consultant,
    "prog_mississauga_adapted_programs": adapted_programs,
    "prog_miway_support_person_fare": miway_support_person_fare,
    "prog_brampton_transit_support_person_fare": brampton_transit_support_person_fare,
}

RESOURCE_EDITS = {
    "loc_erinoakkids": erinoakkids,
}

if __name__ == "__main__":
    print("W0 Part 2 Peel TIER 2 — corrections and cross-references")
    edit_csv(ROOT / "data" / "programs.csv", "program_id", PROGRAM_EDITS)
    edit_csv(ROOT / "data" / "local_resources.csv", "resource_id", RESOURCE_EDITS)
