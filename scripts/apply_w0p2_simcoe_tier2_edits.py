#!/usr/bin/env python3
"""
apply_w0p2_simcoe_tier2_edits.py — the two TIER-2 shelf items that land on rows we already
carry (idempotent).

Companion to add_w0p2_simcoe_tier2_rows.py. Source: notes/w0p2_pool/simcoe/tier2_shelf.md,
which quotes notes/w0p2_pool/simcoe/verify_simcoe_build.md, verified live 2026-08-20. Both edits
check for their own marker before appending, so the script can be re-run safely.

WHY ONLY TWO EDITS. The shelf's §0 carries three corrections and every one of them is either
already done or deliberately out of scope for a slice-sized batch:

  · THE EPILEPSY FALLBACK REPOINT — there is no target for it in data/. Layer 1 carries no
    epilepsy row for any of the six areas, so the finding stays a recorded absence with its grain
    named, not an invented row. If one is ever added it must be recorded as a FALLBACK TO A
    YORK-BASED AGENCY, not as local coverage, and the closed Barrie office said out loud.
  · int_healthy_smiles_excludes_cdcp_under_18 — ALREADY FIXED. It rode the w0p2c gate on
    2026-08-20 as the CDCP core fix; confirmed against data/program_interactions.csv before this
    script was written. Not re-opened.
  · prog_direct_funding's local application-support contact, and S086's Simcoe delivery agent for
    prog_special_needs_resourcing — BOTH DEFERRED FOR THE SAME ARCHITECTURAL REASON the shelf
    gives for the dental interaction: those two rows are PROVINCIAL (jurisdiction=provincial_on),
    so they render into the SHARED CORE, and editing them rewrites every user's cached prefix.
    That is a core gate, not a Simcoe slice change. Neither fact is lost: the Breaking Down
    Barriers row and the Simcoe County Resource Consultation Services row in the companion script
    carry them in Simcoe-scoped rows that land in the slice.

WHAT IS HERE.

  S062  Kerry's Place Autism Services — the carried loc_kerrys_place does not reach Simcoe. Its
        catchment is extended the same way York's was (runbook §2.11 reuse, recorded in the row's
        own notes), because Kerry's Place states in its own Regional Directory that Central Region
        includes Simcoe County. The depth note carries the three contact corrections.
  S259  LDAYS — the carried loc_ldays was written for York and does not reach Simcoe either, and
        its two biggest facts inverted on verification: LDAYS does NOT fund psychoeducational
        assessments (it requires one), and 'Fees: None' is rejected.

⛔ THE SIX DO-NOT-TOUCH CATCHMENT ROWS FROM TIER 1 STILL STAND. Adding Barrie or Orillia to
loc_class_south_simcoe, loc_clh_dss, loc_e3_community, loc_community_reach, prog_sgb_transitplus
or prog_simcoe_linx_plus is a regression, not a fix. This script touches none of them and
re-runs the tier-1 guard at the end.

Run from project root:  python3 scripts/apply_w0p2_simcoe_tier2_edits.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"
MARK = "W0P2 SIMCOE TIER 2 (2026-08-20):"

SIMCOE_16 = ("Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|"
             "Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|"
             "Oro-Medonte|Ramara|Severn")
SIMCOE_18 = ("Barrie|Orillia|" + SIMCOE_16).split("|")


def edit_csv(path, key_col, edits):
    with path.open(encoding="utf-8", newline="") as f:
        rdr = csv.DictReader(f)
        fields = rdr.fieldnames
        rows = list(rdr)
    seen, changed = set(), 0
    for r in rows:
        if r[key_col] in edits:
            seen.add(r[key_col])
            if edits[r[key_col]](r):
                changed += 1
    missing = set(edits) - seen
    if missing:
        raise SystemExit(f"ERROR: {path.name} has no row for {sorted(missing)}")
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"  {path.name}: {changed} row(s) edited")


def note(r, text):
    r["notes"] = (r["notes"].rstrip() + " " if r["notes"] else "") + MARK + " " + text
    r["last_verified_date"] = VERIFIED


def add_simcoe(r):
    """Append the Simcoe service area to serves_municipalities, preserving what is there."""
    parts = r["serves_municipalities"].split("|") if r["serves_municipalities"] else []
    added = [m for m in SIMCOE_18 if m not in parts]
    if not added:
        return False
    r["serves_municipalities"] = "|".join(parts + added)
    return True


# ══════════════════════════ local_resources.csv ══════════════════════════

def kerrys_place(r):
    """S062 — Kerry's Place Autism Services, Simcoe reach and three contact corrections."""
    if MARK in r["notes"]:
        return False
    add_simcoe(r)
    note(r, (
        "CATCHMENT EXTENDED TO THE SIMCOE SERVICE AREA, on the agency's own words. Kerry's Place "
        "Regional Directory, verbatim 2026-08-20: \"CENTRAL REGION CONSISTS OF SEVEN DIFFERENT "
        "GEOGRAPHICAL AREAS INCLUDING, DUFFERIN, HALTON, PEEL, SIMCOE COUNTY, WATERLOO, "
        "WELLINGTON, AND YORK REGION. 17345 Leslie Street, Suite 200, Newmarket, ON L3Y 0A4 · Toll "
        "Free: 1-833-77-KERRY (1-833-775-3779) · (905) 713-6808.\" Extended the same way the nine "
        "York municipalities were added for York onboarding (runbook §2.11 reuse), because the "
        "reach is stated by the operator rather than inferred from the area being onboarded. "
        "⚠ THREE CONTACT CORRECTIONS, AND THE THIRD IS THE ONE THAT MISROUTES A FAMILY. (a) KERRY'S "
        "PLACE DOES NOT PUBLISH A BARRIE OFFICE ON ITS OWN SITE — \"Barrie\" returns zero hits on "
        "the homepage, the About page and the Regional Directory as of 2026-08-20, and "
        "/locations/barrie/ and /about-us/service-regions/ both 404. The Barrie street address that "
        "circulates is 211-only. The address Kerry's Place publishes for Central Region is "
        "NEWMARKET. Tell a family it MAY be seen locally and to ask where; do not promise a Barrie "
        "office. (b) The Central Region direct number on the agency's own site is (905) 713-6808. "
        "(c) The County of Simcoe's Early Intervention contacts page publishes, today, \"Autism "
        "Consultation — Kerry's Place Autism Services — 705-713-6808 ext. 350\". SAME SEVEN DIGITS, "
        "905 VERSUS 705 — one of the two is a transposition and this pass could not settle which. "
        "CARRY THE TOLL-FREE 1-833-775-3779, which is published in both places, and treat the local "
        "number as unresolved (phone ledger). ELIGIBILITY GRAIN: the site's own framing is "
        "autism-gated throughout (\"Autism Services through the Ontario Autism Program\", "
        "\"Services and Supports for Autistic Adults\"); the crisper directory gate — \"Children, "
        "youth, adults, diagnosed Autism Spectrum Disorder and their families\" — is "
        "directory-sourced and should be attributed. CURRENCY: dated and third-party — the "
        "Children's Treatment Network events panel listed \"Kerry's Place — First Steps: A New "
        "Diagnosis of Autism — Online, August 25, 2026\" in the week of verification. URL note: "
        "/contact-kerrys-place/ 301s to /about-us/contact-kerrys-place/."))
    r["confidence"] = "high"
    return True


def ldays(r):
    """S259 — LDAYS: Simcoe reach, and the two facts that inverted on verification."""
    if MARK in r["notes"]:
        return False
    add_simcoe(r)
    r["short_name"] = "LDAYS"
    r["plain_language_summary"] = (
        "The learning-disabilities association for York Region and Simcoe County. Two things to be "
        "straight about: it does NOT fund psychoeducational assessments — it requires one — and its "
        "bursary gate is the sharpest here: ADHD alone does not qualify, nor does autism or mild "
        "intellectual disability. No Simcoe office; rotating venues. ⛔ Its site is ldays.org, never "
        "ldayr.org.")
    r["address"] = "9030 Leslie Street, Unit 216, Richmond Hill, ON L4B 1G2"
    r["phone"] = "905-884-7933"
    r["intake_url"] = "https://ldays.org/programs/"
    r["contact_url"] = "https://ldays.org/about-us/"
    note(r, (
        "CATCHMENT EXTENDED TO THE SIMCOE SERVICE AREA, with the grain named. ⚠ THE SENTENCE THAT "
        "CIRCULATES — that LDAYS \"expanded their geographical scope of services\" to Simcoe in "
        "2023 — IS A REGISTRY'S WORDS, NOT THE ASSOCIATION'S: it appears only on a self-updatable "
        "eMentalHealth listing and is on none of ldays.org's 55 pages (all crawled 2026-08-20). "
        "What DOES carry the catchment is the association's own hard rule, verbatim (sic): "
        "\"Candiates must reside in York Region or Simcoe County\", plus its own name and its stated "
        "aim of advocating \"across York-Simcoe\". And the strongest leg is dated DELIVERY inside "
        "Simcoe: the live events calendar listed \"August 20, 2026 9:00 am – 4:00 pm Summer Camp "
        "(Innisfil)\" — running on the day of verification, in Simcoe County — and the registered "
        "venue list includes \"Essa Public Library (Angus)\". ⚠ THERE IS NO SIMCOE OFFICE: delivery "
        "is from Richmond Hill plus rotating Simcoe and York venues. "
        "⚑ THE HOPED-FOR FIND INVERTED — LDAYS DOES NOT FUND PSYCHOEDUCATIONAL ASSESSMENTS, IT "
        "REQUIRES ONE. Stated twice on its own site, verbatim: \"there are no current subsidies "
        "available for this service.\" Assessments are delivered through a partnership with "
        "PSYCHOLOGY MATTERS, not by LDAYS; ASD testing is Barrie office only and carries an "
        "additional fee; pricing is unpublished and is the top assessment-wedge call on the phone "
        "ledger ((905) 884-7933 ext. 8, madison.alexandra@ldays.org). "
        "⚑ THE BURSARY DIAGNOSIS GATE IS THE SHARPEST EXCLUSION FOUND ANYWHERE IN THE SIMCOE SWEEP, "
        "verbatim and sic throughout: \"All candidates must have a primary diagnosis of a learning "
        "disability. LD combine with ADHD will also be accapeted… WE ARE NOT ABLE TO ACCEPT PRIMARY "
        "DIAGNOSES OF ASD, MID, OR OTHER. ADHD COMBINE ANY OTHER DIAGNOSIS OTHER THAN LD WILL ALSO "
        "NOT QUALIFY.\" In plain terms: ADHD alone does not qualify, autism does not qualify, mild "
        "intellectual disability does not qualify. Two bursaries of $1,000 with fully published "
        "mechanics sit behind that gate. "
        "⚠ \"FEES: NONE\" IS REJECTED — that claim came from the same self-updatable registry. LDAYS "
        "prices nearly everything and publishes subsidy language on eight programme pages, "
        "verbatim: \"LDAYS WILL NOT LET FEES ACT AS A BARRIER to anyone registering for our "
        "programs. Please contact our Program Coordinator to inquire about subsidized rates or to "
        "organize a payment plan\"; \"Subsidies and sliding scale rates may be available. Proof of "
        "income is required if applying for financial assistance\"; and specialized tutoring \"at a "
        "partially subsidized fee of $15 per session\" for children with an LD diagnosis. Say fees "
        "apply, with subsidies and payment plans on request; never say free. "
        "IN-POPULATION, verbatim: \"Learning Disabilities are specific impairments and thus are "
        "distinct from intellectual disabilities\", and the association serves \"all individuals "
        "with Learning Disabilities and/or ADHD as well as their families\". CONTACT CORRECTED to "
        "the association's own: 9030 Leslie Street, Unit 216, Richmond Hill L4B 1G2 · "
        "(905) 884-7933 · toll-free 1-866-705-3297 · info@ldays.org; assessments ext. 8, outreach "
        "ext. 5 (nina.shwaizer@ldays.org). The previously-carried 9040 Leslie Suite 208 came from a "
        "school-board family directory and is superseded. CURRENCY: a live 2026 event calendar, a "
        "50th-anniversary event dated August 26 2026, an August-2026 news archive and seven 2026 "
        "monthly archives — the \"© 2022\" page footers are a template artefact, not a currency "
        "signal. Confidence lifted medium → high on first-party evidence."))
    r["confidence"] = "high"
    return True


RESOURCE_EDITS = {
    "loc_kerrys_place": kerrys_place,
    "loc_ldays": ldays,
}


# ══════════════════════════ programs.csv — nothing to edit here, and why ══════════════════════════
# A validate_data.py dry-run against a scratch copy of data/ with this batch applied caught TWO
# defects in the companion add script. BOTH ARE FIXED AT SOURCE IN THAT SCRIPT, not repaired here,
# because a fresh run now writes the right values and an edit targeting rows that do not yet exist
# would crash edit_csv():
#
#   1. A DANGLING FOREIGN KEY. Catulpa's APSW programme and CLH's Supported Employment Program both
#      route in through Developmental Services Ontario, and the first draft wrote that as
#      gateway_program_id="prog_dso_confirmation". THERE IS NO SUCH ROW — the carried row is
#      `prog_dso`. Measured symptom: "programs.csv: gateway_program_id='prog_dso_confirmation' has
#      no matching gateway program row" ×2, a hard validation failure.
#   2. A SLICE-BUDGET OVERRUN, MEASURED NOT ESTIMATED. With the batch applied, slice simcoe came out
#      at 119,153 real tokens — 99% of the 120,000 fail trigger, 847 tokens of margin, on an area
#      three other sessions may still touch. `notes` is store-only (COMPACT_FIELDS excludes it) so
#      it costs nothing, but every URL field IS served, and on most rows overview_url,
#      eligibility_url, apply_url and contact_url were the same page. Four fields pointing at one
#      page is not information. Blanking the duplicates in the add script recovers 3,173 real tokens
#      and removes no fact — the model still has the URL once, and every row carries its eligibility
#      prose inline. Re-measured: 115,980 real tokens, 4,020 of margin.
#
# ⚠ IF A RUN OF THE ADD SCRIPT LANDED BEFORE EITHER FIX, append()'s skip-on-existing means data/
# still holds the bad values and neither will self-correct. Check with:
#     grep -c prog_dso_confirmation data/programs.csv     # must be 0
# and re-run validate_data.py for the slice number.


def guard_do_not_touch():
    """The six rows tier 1's §2.0 forbids. Fail loudly if this batch ever sweeps them."""
    forbidden_progs = {"prog_sgb_transitplus"}
    forbidden_locs = {"loc_class_south_simcoe", "loc_clh_dss", "loc_e3_community",
                      "loc_community_reach"}
    bad = []
    for r in csv.DictReader((ROOT / "data" / "programs.csv").open(encoding="utf-8")):
        if r["program_id"] in forbidden_progs:
            for c in ("Barrie", "Orillia"):
                if c in r["serves_municipalities"].split("|"):
                    bad.append(f"{r['program_id']} gained {c}")
        if r["program_id"] == "prog_simcoe_linx_plus" and r["serves_municipalities"] != SIMCOE_16:
            bad.append("prog_simcoe_linx_plus catchment changed — §2.3 forbids it")
    for r in csv.DictReader((ROOT / "data" / "local_resources.csv").open(encoding="utf-8")):
        if r["resource_id"] in forbidden_locs:
            for c in ("Barrie", "Orillia"):
                if c in r["serves_municipalities"].split("|"):
                    bad.append(f"{r['resource_id']} gained {c}")
    if bad:
        raise SystemExit("ERROR — do-not-touch rows were modified: " + "; ".join(bad))
    print("  do-not-touch guard: 6 rows unchanged ✓")


def guard_cdcp_fix_still_present():
    """§0 said the Healthy Smiles / CDCP contradiction was fixed on the w0p2c gate. Prove it is
    still fixed rather than trusting the claim, and fail loudly if it ever regresses."""
    for r in csv.DictReader((ROOT / "data" / "program_interactions.csv").open(encoding="utf-8")):
        if r["interaction_id"] == "int_healthy_smiles_excludes_cdcp_under_18":
            blob = (r["description"] + " " + r["consequence"] + " " + r["notes"]).lower()
            if "may apply for both" not in blob and "coordinated" not in blob:
                raise SystemExit(
                    "ERROR — int_healthy_smiles_excludes_cdcp_under_18 no longer carries SMDHU's "
                    "correction ('Families may apply for both … and benefits can be coordinated'). "
                    "The harmful direction is back. Re-open the core fix before shipping.")
            print("  CDCP/Healthy Smiles core fix: still present ✓")
            return
    print("  CDCP/Healthy Smiles: interaction row not found — nothing to check")


if __name__ == "__main__":
    print("W0 Part 2 Simcoe batch — TIER-2 depth edits")
    edit_csv(ROOT / "data" / "local_resources.csv", "resource_id", RESOURCE_EDITS)
    guard_do_not_touch()
    guard_cdcp_fix_still_present()
