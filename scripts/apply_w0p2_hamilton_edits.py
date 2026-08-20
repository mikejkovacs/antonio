#!/usr/bin/env python3
"""
apply_w0p2_hamilton_edits.py — W0 Part 2's Hamilton CORRECTION-EDITs and DEPTH-EDITs
(one-shot, idempotent).

Companion to scripts/add_w0p2_hamilton_rows.py. Every edit below is a fact verified live on
2026-08-20 against a source loaded that day (notes/w0p2_pool/hamilton/verify_hamilton_build.md),
applied to a row Layer 1 already carries. Idempotent: each edit checks for its own marker
before appending.

WHY THESE COME FIRST IN THE TIER. Corrections fix wrongness that is ALREADY LIVE, at roughly
zero token cost, so the tiering rule takes all of them before any new row. Three of them are
things no automated check would ever catch, because the stored value is healthy:
  · loc_oh_athome_hnhb — the carried phone rings, is answered, and is CORRECT for its actual
    purpose. It is the HNHB patient-relations (complaints) desk. Intake is 1-833-515-1234.
    No link check, HTTP status check or freshness pass will ever flag it.
  · prog_hamilton_special_supports — the row was carrying FARE ASSIST'S income table under the
    Special Supports name (the reverse of what the critic guessed).
  · prog_hamilton_adult_dental_clinic — the correction runs the RIGHT DIRECTION for the WRONG
    REASON, and acting on the stated reason would have deleted a live address.

A CORRECTION QUOTES BOTH SIDES. Every entry below carries the carried row's current value and
the source's value with its date; six of this sweep's fifteen proposed corrections were refuted
for failing exactly that test, and one of them pointed the opposite way to the truth.

THE NO-NORMALISATION RULE (§0 Dispute 1). Four City pages publish four different income tables
and two further tests that are not LIM at all. Each affected row stores ITS OWN page's figures
against ITS OWN Date modified, and each carries the shared sentence verbatim. No single
"Hamilton LIM" exists anywhere in this build.

Run from project root:  python3 scripts/apply_w0p2_hamilton_edits.py
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from add_w0p2_hamilton_rows import NO_NORMALISE  # noqa: E402  — one string, one place

VERIFIED = "2026-08-20"
MARK = "W0P2 HAMILTON (2026-08-20):"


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
    missing = sorted(set(edits) - seen)
    if missing:
        raise SystemExit(f"ERROR: {path.name} has no row for {missing}")
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"  {path.name}: {changed} row(s) edited")


def _append(r, text, *, confidence=None):
    """Append a marked note once. Returns False if the marker is already present."""
    if MARK in r["notes"]:
        return False
    r["notes"] = (r["notes"] + " " + MARK + " " + text).strip()
    r["last_verified_date"] = VERIFIED
    if confidence:
        r["confidence"] = confidence
    return True


# ═══════════════════ programs.csv ═══════════════════

def special_supports(r):
    return _append(r, (
        "CORRECTION — THE INCOME TABLE ON THIS ROW WAS THE WRONG PAGE'S. Our side, verified "
        "2026-06-02: \"Income table (1-person ~$30,255 to 4-person ~$60,510) read from the site "
        "2026-06-02\" — that is HSR FARE ASSIST'S table, stored under the Special Supports name. "
        "The Special Supports page's OWN table (hamilton.ca/.../special-supports-program, 200 "
        "LOADED-OK, Date modified 2026-08-12), under \"Have a total family income below the current "
        "Statistics Canada Low-Income Measurement (LIM) for your family size\": 1 $31,317 · 2 "
        "$44,289 · 3 $54,243 · 4 $62,634 · 5 $70,027 · 6 $76,711 · 7 $82,857 · 8 $88,578 · 9 "
        "$93,951 · 10 $99,033. Store THAT against this row and this date. " + NO_NORMALISE + " "
        "(Three City pages agree on $31,317 — Special Supports 2026-08-12, Snow Clearing "
        "2026-07-02 and the Housing Emergency Fund 2026-07-24, byte for byte — while Fare Assist "
        "alone publishes $30,255 and is the oldest page at 2026-05-25. It is 3-against-1, not "
        "1-against-1. A phone-ledger line asks the City which vintage is authoritative.) "
        "** THE TRAP WORTH CARRYING ABOVE ALL ELSE, verbatim from the dental page: \"For ODSP "
        "Dependent Adults 18 year of age and older: ODSP dependent adults are not covered under the "
        "'ODSP dental card'. ODSP dependent adults are to call Special Supports at 905-546-2590.\" "
        "An adult child with a disability living at home on a parent's ODSP — precisely our "
        "population — is told by every generic source they are covered by the ODSP dental card. "
        "THEY ARE NOT. The correct route is a different phone number. ** THE BAN THAT COSTS "
        "FAMILIES MONEY, verbatim: \"Special Supports Program does not fund equipment, devices or "
        "services that have already been ordered or purchased. Do not order or purchase equipment "
        "prior to receiving funding approval.\" ** ONE EXCLUSION OUR ROW OMITS: \"Those who have "
        "refugee status and covered under other programs\". LOW-INCOME DOCUMENT LIST: ID for every "
        "household member; last year's CRA Notice of Assessment or Proof of Income Statement for "
        "every adult; and a letter of assessment from a healthcare professional. ** THE FUNDED-ITEM "
        "MENU LIVES IN COLLAPSED ACCORDIONS (2,199 chars of innerText against 32,246 of innerHTML) "
        "and includes a funded Adult Day Program, medical travel and a MEDICALERT BRACELET — and "
        "the bracelet is ONTARIO WORKS ONLY. The string \"Medicalert\" occurs exactly once in the "
        "raw HTML, under Ontario Works Clients -> Medical Devices; it is NOT in the ODSP Clients "
        "list or the Low Income Residents list. A family on ODSP pays MedicAlert themselves. The "
        "chain into Hamilton Police's MedicAlert Connect Protect is recorded as "
        "int_hamilton_medicalert_connect_protect_chain. ** Air-conditioner applications are "
        "accepted June 1 - September 30 only. Office: 1550 Upper James Street Unit 14A, Hamilton ON "
        "L9B 2L6, 08:30-16:30, 905-546-2590, fax 905-546-2476. REFRESH TRIGGER: re-read this table "
        "each July, and re-read Fare Assist whenever this page moves."),
        confidence="high")


def fare_assist(r):
    return _append(r, (
        "CORRECTION + DEPTH, page mod 2026-05-25, 200 LOADED-OK. THIS ROW KEEPS ITS OWN PUBLISHED "
        "LIM TABLE and must not be normalised to the Special Supports set: 1 $30,255 · 2 $42,787 · "
        "3 $52,403 · 4 $60,510 · 5 $67,652 · 6 $74,109 · 7 $80,047 · 8 $85,574 · 9 $90,765 · 10 "
        "$95,675. ⚠ THE CITY'S OWN TYPO: its 6-person figure renders as \"$74.109\" — a period, not "
        "a comma. Ship the corrected $74,109 and record that the source is malformed. This is the "
        "oldest of the four City pages and the lone outlier, ~3.5% below the other three, "
        "consistent with it still publishing the prior year's LIM. " + NO_NORMALISE + " "
        "** CONFIRMED UNCHANGED: 50% (up from the 30% pilot), PERMANENT from 2026-01-01, single-ride "
        "PRESTO only, one-year approval, spouse and children 13-17 included, 12-and-under free with "
        "PRESTO, fare capping after 11 paid trips Mon 12:01 AM - Sun 11:59 PM. AND IT APPLIES TO "
        "DARTS, verbatim: \"The discount applies to both conventional and accessible transit. This "
        "means it also applies to trips taken on DARTS vehicles.\" Not valid on monthly or annual "
        "passes. Income-tested, not disability-tested, but the income-source list names ODSP, CPP "
        "Disability and WSIB explicitly. Live take-up: \"more than 14,000 residents have been "
        "approved for Fare Assist\". ** RENEWAL CONTACT IS NEW TO THIS ROW: \"For questions about "
        "renewals, please contact HSR at 905-546-2424 ext. 1823\". The one-year clock runs from the "
        "APPROVAL DATE, not a calendar year. ** FOUR TRAPS A GENERIC ANSWER GETS WRONG, all "
        "verbatim: (1) \"If you leave Hamilton using your Fare Assist discount you will be charged "
        "full Adult fare by the other transit agency. They do not honour the HSR discount.\" (2) "
        "\"If you allow another transit agency to change your fare type for discounts with them, "
        "your HSR discount will stop working when you return to Hamilton and refunds on fares paid "
        "here will not be offered\" — fixing it requires an in-person visit to 36 Hunter St E. (3) "
        "\"You can now have a universal fare (such as Adult or Senior) and a specific agency "
        "discount (like HSR Fare Assist) on the same PRESTO card.\" (4) \"Each approved family "
        "member must have their own PRESTO card to use the discount.\" Senior break-even, "
        "published: \"If you are taking less than 40 trips per month, the Fare Assist rate will be "
        "the cheaper option.\" Support-person interaction, verbatim: \"The Support Person card "
        "allows your support person to board with no charge, but the original passenger still needs "
        "to pay a fare.\" ** THE ROUTE, settled: ONE application route today — the Special Supports "
        "portal at specialsupportsbenefits.hamilton.ca, attach ID, OW/ODSP give a Member ID and "
        "everyone else a Notice of Assessment, approval arrives as a VOUCHER CODE BY EMAIL redeemed "
        "on prestocard.ca or the PRESTO app. Paper fallback is a mailed/emailed PDF (call "
        "905-546-2590). \"Online or in person through Ontario Works or the HSR Customer Service "
        "Office\" is NOT on the page today — do not ship it. ** TWO SUSPENDED PROGRAMMES BELONG IN "
        "ANY ANSWER ABOUT HAMILTON FARE CONCESSIONS, and the City uses BOTH words on the same page "
        "so say the City is inconsistent rather than pretending it is not. Body prose: \"The Fare "
        "Assist program will be permanent effective January 1, 2026, and two other programs will be "
        "suspended: the Affordable Transit Pass for Ontario Works recipients and the Temporary "
        "Transit Fare Special Program for persons who use a personal mobility device (PMD), such as "
        "a wheelchair, scooter, walker, and CNIB cardholders.\" The FAQ answer says \"will end\". "
        "Prefer \"suspended\", the City's own body wording, with the 2026-01-01 date. THE "
        "ASYMMETRIC CONSEQUENCE: a wheelchair, scooter or walker user or CNIB cardholder ABOVE the "
        "LIM lost their only fare concession — a disability-status door was replaced by an "
        "income-tested one. There is no live successor other than Fare Assist."),
        confidence="high")


def snow_clearing(r):
    return _append(r, (
        "DEPTH (nothing in the row was wrong; the blanks are now filled). Page mod 2026-07-02, 200 "
        "LOADED-OK. THE AMOUNT, now published: \"Eligible residents will receive two installments of "
        "$225 for a total of $450.\" First $225 on approval by direct deposit or cheque; \"Second "
        "installment: Requires completed City of Hamilton Snow Removal Expense log to confirm the "
        "first installment was used for snow removal.\" ** THE TWO SCOPE-NARROWING CLAUSES A GENERIC "
        "ANSWER GETS WRONG, both verbatim: (1) \"Be 65 years of age or older and/or have a PHYSICAL "
        "disability\" — a developmental or psychiatric disability alone is not obviously covered, "
        "and this is the same narrowing the Fire Department's Alarmed and Ready programme uses. DO "
        "NOT WRITE \"a disability\". (2) \"Be unable to remove your own snow and have no other adult "
        "living in the home who is physically able to remove snow\" — which excludes most two-adult "
        "households, INCLUDING a disabled adult living with an able-bodied caregiver. That is our "
        "modal user and the answer is no. ** PROOF IF UNDER 65: a CPP Disability benefit statement, "
        "a CRA Disability Tax Credit, or ODSP receipt. INCOME TEST: this page's own LIM table, "
        "$31,317 for one person up to $99,033 for ten, identical byte for byte to Special Supports. "
        + NO_NORMALISE + " SCOPE OF WORK: sidewalk, safe walking access to the front door, and "
        "through the snow-plough windrow — \"This subsidy is not to be used for whole driveway snow "
        "clearing.\" PURPOSE: compliance with the City of Hamilton Sidewalk Snow Clearing By-law. "
        "** INTAKE WINDOW, PHRASED TRUE IN BOTH WINDOWS: \"accepted each snow season from November 1 "
        "to March 31, or until program capacity is reached\" — so it is between seasons in late "
        "August; refresh trigger 2026-11-01. ** THE MUTUAL EXCLUSION, QUOTED HERE BECAUSE THE FAMILY "
        "READING THE CITY'S PAGE IS THE ONE WHO WILL NOT OTHERWISE SEE IT: Flamborough Connects' "
        "Snow Angels eligibility says \"Not be receiving the City of Hamilton Snow Clearing "
        "Subsidy\". A WATERDOWN FAMILY CANNOT HOLD BOTH — it is a choice between $450 cash here and "
        "free volunteer labour there, and for a household that cannot find or manage a contractor "
        "the labour may be worth more. Recorded once as int_hamilton_snow_angels_subsidy_exclusive "
        "and carried on prog_flamborough_snow_angels too. ⚠ The City's figure of \"approximately "
        "155,850 people aged 15 and over identify as living with disabilities\" is NOT on this page "
        "— attribute it to Citizen Committee Report CCR SAC 26-001 (Seniors Advisory Committee, "
        "2026-05-07), not to hamilton.ca. Contact 905-546-2590, 1550 Upper James Unit 14A, fax "
        "905-546-2476."),
        confidence="high")


def housing_emergency_fund(r):
    return _append(r, (
        "CORRECTION x3, page mod 2026-07-24, 200 LOADED-OK. ** (1) THE MAXIMA — OUR ROW WAS WRONG. "
        "Our side: \"Maximum is set by household size over a rolling 24-month period (table on the "
        "application sheet — not a stable public figure).\" The table IS published on the public "
        "page: Single $3,000 · Couple $4,000 · Family (3 people) $5,000 · Family (4 people) $6,000 "
        "· Family (5+ people) $7,000, under \"approved applicants are eligible for a maximum amount "
        "of support in a 24-month period as outlined in the table.\" ** (2) THERE ARE FOUR INTAKE "
        "DOORS, NOT THREE, and the fourth is the one that matters most to our population. Verbatim: "
        "OW recipients -> Housing Services Division office, 350 King St. E Unit 110, or Ontario "
        "Works offices at 250 Main St. E or 1550 Upper James Unit 14A · Indigenous community members "
        "-> Hamilton Regional Indian Centre, 34 Ottawa St. N, 905-548-9593 · Low-income and ODSP "
        "recipients LIVING IN COMMUNITY -> Hamilton Housing Help Centre, 119 Main St. E, "
        "905-526-8100 · ⚠ ODSP recipients STAYING IN AN EMERGENCY SHELTER -> Housing Services "
        "Division office, 350 King St. E Unit 110. Our row's blanket \"low-income & ODSP -> HHHC\" "
        "is now WRONG for shelter-resident ODSP recipients, who would be sent to the wrong place. "
        "Both intake organisations now ship as rows: loc_hamilton_housing_help_centre and loc_hric. "
        "** (3) A PAYMENT RULE OUR MECHANICS CONTRADICT IN SPIRIT, verbatim: \"The Housing Emergency "
        "Fund cannot reimburse funds to participants, friends, family or landlords. The funds can "
        "only be issued direct to the third party where they are owing.\" A FAMILY WHO ALREADY PAID "
        "THE ARREARS TO STOP AN EVICTION CANNOT BE REPAID — that is a call-before-you-pay fact. ** "
        "DEPTH CONFIRMED TODAY: HEF \"has replaced the Housing Stability Benefit and Rent Ready "
        "programs\", so the old names route correctly. The streams differ — \"ODSP and OW recipients "
        "can receive help with last month's rent, rent arrears, utility arrears\" while \"People "
        "with low income can receive help with utility and rent arrears\", i.e. low-income "
        "non-recipients get NO last month's rent. The 95% test holds: \"Accommodation costs do not "
        "exceed 95% of your household income.\" The application is a downloadable PDF you must save "
        "locally first (the page warns the in-browser viewer breaks it); questions to "
        "hef@hamilton.ca. Funded by the Provincial Homelessness Prevention Program and the City. Its "
        "income table is the current $31,317 set. " + NO_NORMALISE + " ⚠ NB the City's own page "
        "cites the \"2022\" LIM in prose directly above a table headed \"2023\" LIM, citing StatCan "
        "table 11-10-0232-01 — two vintages, one table, one page. That is the mechanism behind the "
        "whole discrepancy and the reason never to treat any single Hamilton page's LIM as \"the\" "
        "LIM. ** SEVERITY NOTE FOR THE RECORD: the sweep filed this as its single most consequential "
        "correction, a mis-routing fix; the critic refuted that because the three-door split was "
        "ALREADY carried on this row. The severity framing was wrong. The genuinely new material is "
        "the maxima, the two organisation rows, and the FOURTH door — which IS a real mis-routing "
        "correction and which neither the sweep nor the critic found."),
        confidence="high")


def home_management(r):
    return _append(r, (
        "DEPTH + the no-normalisation guard. Page mod 2026-03-18, 200 LOADED-OK. THIS PROGRAMME USES "
        "A DIFFERENT, LOWER TABLE FROM EVERY OTHER CITY PROGRAMME, and its column headers are "
        "literally \"Family Size\" / \"Income (after taxes)\": 1 $24,600 · 2 $30,625 · 3 $37,650 · 4 "
        "$45,712 · 5 $51,846 · 6 $58,473 · 7+ $65,101. ⚠ THE WORDS \"LIM\" AND \"LOW-INCOME "
        "MEASURE\" APPEAR NOWHERE ON THE PAGE — this is not a LIM test at all, and must never be "
        "described as one or reconciled with the LIM pages. " + NO_NORMALISE + " ** WHAT THIS "
        "PROGRAMME IS, AND IS NOT — because the coverage detector fills Hamilton's homemaking cell "
        "with this row and that is the WRONG PROGRAMME. Its own words: \"It is a short-term life "
        "skills program that works with people who have the capacity and ability to perform the "
        "tasks independently.\" It TEACHES budgeting, routines, system navigation and time "
        "management. It does NOT do housework or personal care, and the capacity requirement "
        "excludes much of our population. Hamilton's actual homemaking answer is "
        "prog_ableliving_homemaking, with VON's home-support lines beside it. Keep this row as "
        "itself, correctly described, and cross-reference the two so a caregiver who lands on one "
        "sees the other. (The sweep's claim that this row was mis-slotted was refuted — the row "
        "ALREADY flags the capacity requirement in diagnosis_gate_notes. The cell was never an "
        "absence; the sweep looked at one programme instead of sideways at its own pool.) Contact: "
        "905-546-2424 ext. 4804."))


def rap(r):
    return _append(r, (
        "GUARD ONLY — no figure on this row was re-read in this pass and none is changed. "
        + NO_NORMALISE + " RAP's own income table was OUT OF BATCH SCOPE for the 2026-08-20 "
        "verification; the sweep asserts it matches Special Supports and that assertion is NOT "
        "verified. RE-READ THE PAGE BEFORE TOUCHING THE TABLE, and store whatever it publishes "
        "against its own Date modified. ** THE DOCUMENTATION SHORTCUT WORTH CARRYING, confirmed: an "
        "ODSP or OW Drug Benefit Eligibility Card, or a My Benefits printout, is accepted as proof "
        "of income ON ITS OWN — no Notice of Assessment needed. Tax-software output is not accepted. "
        "Contact 905-546-2424 ext. 4569 / recassistance@hamilton.ca; allow a minimum of two weeks to "
        "process. ** OPEN, DO NOT PROMISE IT: whether Hamilton Challenger Sports counts as an "
        "\"affiliated\" minor-sport league for the 50% discount is unsettled."))


def property_tax_deferral(r):
    return _append(r, (
        "CORRECTION + DEPTH. Page mod 2026-06-11, 200 LOADED-OK (1,023,741 bytes of raw Drupal "
        "HTML, every accordion body present). ** DISPUTE SETTLED IN OUR FAVOUR: the sweep's browser "
        "pass could not find the $200 fee and flagged this row as possibly wrong. THE BROWSER MISSED "
        "AN ACCORDION. The fee is present in the raw HTML and again in the linked 2026 application "
        "PDF, verbatim: \"A non-refundable application fee of $200 (plus HST) must be paid at the "
        "time of application (annual renewal fee of $100 plus HST thereafter).\" Our row said \"a "
        "$200 application fee and an annual renewal fee\" — RIGHT, but incomplete in three ways, all "
        "corrected here: add \"(plus HST)\" to both figures, name the $100 renewal amount, and "
        "replace the stale threshold. ** THE THRESHOLD CORRECTION: our row carried \"~$43,704 "
        "increase / ~$44,568 full\". BOTH STREAMS NOW TEST AT $44,568 — CRA 2025 Notice of "
        "Assessment, LINE 15000 (Total Income), adjusted for pension income splitting (form T1032). "
        "The $43,704 figure is no longer on the page. NB this is a CRA line-15000 test, NOT a LIM "
        "test. " + NO_NORMALISE + " ** DEPTH, all verbatim and none of it previously carried: THE "
        "DEADLINES DIFFER — increase-only \"up until and including the last business day of February "
        "of the following year\"; full deferral \"up until and including the last day of September "
        "of the current year.\" A family that misses September can still get the increase-only "
        "stream. CAP: accumulated deferrals, including interest on the full stream, \"cannot exceed "
        "40% of the assessed value\" of the property. Prior-year taxes must be paid in full at the "
        "time of application, exclusive of prior deferrals. \"Persons with Power of Attorney can "
        "sign the form on behalf of the owner(s)\" (published on the increase stream). \"The City of "
        "Hamilton will no longer be accepting emailed applications... for the security and "
        "protection of your banking information\" — mail or in person at City Hall or a Municipal "
        "Service Centre only. One-property rule: \"Owner or spouse cannot apply for a deferral for "
        "more than one property in any year.\" Partial deferrals are permitted on the full stream; "
        "other charges added to the tax roll are not deferred. CONFIRMED UNCHANGED: 4.45% 2026 "
        "interest rate; the ODSP / GIS-disability / CPP-Disability qualifier alongside the 65+ "
        "route; a special lien shown on Tax Certificates. THE INCREASE-STREAM APPLICATION FORM is "
        "not on our row and does resolve: "
        "https://www.hamilton.ca/sites/default/files/2026-06/taxes-deferral-of-tax-increase-application-2026.pdf "
        "(200 application/pdf). Contact 905-546-2489 / tax@hamilton.ca; Taxation Section, 71 Main "
        "Street West 1st Floor, PO Box 2040 STN LCD 1, Hamilton ON L8N 0A3. ⚠ TWO MAILING ADDRESSES "
        "FOR THE SAME SECTION APPEAR ON ONE PAGE — L8N 0A3 for deferrals and rebates, L8P 4Y5 for "
        "compassionate appeals and s.357/358. Both are the City's; do not normalise them to one."),
        confidence="high")


def adult_dental_clinic(r):
    return _append(r, (
        "CORRECTION + DEPTH, page mod 2026-07-21 (fresher than the 2026-04-23 the critic recorded "
        "on 2026-08-19 — this page is edited often). ** THE CORRECTION IS RIGHT IN DIRECTION AND WAS "
        "WRONG IN REASON, AND THE DIFFERENCE MATTERS. Our row said \"3 clinics (Downtown / Mountain "
        "/ East End)\". The critic said the East End clinic was a phantom the City no longer lists "
        "and that the fix was to REMOVE a site. VERIFIED 2026-08-20: EAST END IS OPEN, at 247 "
        "CENTENNIAL PARKWAY NORTH UNIT 8 — it serves the 65+ Ontario Seniors Dental Care Program "
        "stream ONLY. The City's page lists TWO sites under \"Adult Programs & Clinics\" (Mountain "
        "Dental Clinic, Unit 106 A- 891 Upper James Street; Downtown Dental Clinic, 3rd Floor "
        "Jackson Square- 110 King Street West) and THREE under \"Seniors Programs & Clinics\" "
        "(adding East End). So this under-65 row correctly names TWO clinics — Mountain and Downtown "
        "— and MUST NOT say the East End clinic is closed. A builder acting on \"remove the "
        "phantom\" would have deleted a live address. ** ELIGIBILITY IS DEFINED BY EXCLUSION, and "
        "this is the other half of the Special Supports interaction, verbatim: \"For low-income "
        "adults who do not receive coverage through Special Supports and who do not have dental "
        "insurance, the Public Health Services Dental Clinics provide free dental services...\" "
        "Special Supports coverage EXCLUDES you from the clinic. ** NEW CONTACT DETAIL: application "
        "by FAX 905-546-2649, or mail/drop-off to the Robert Thomson Building, Dental Clinic, 110 "
        "King Street West 3rd Floor, Hamilton ON L8P 3S6. Booking 905-546-2424 ext. 3789, "
        "dentalclinic@hamilton.ca. CDCP is now named on the page: \"available for those with an "
        "annual income under $90,000.\" ** THE WALK-IN EMERGENCY ROUTE, folded in here rather than "
        "built as its own row (it has no disability eligibility prose of its own — its four criteria "
        "are residency, low income, no insurance, no dental-program coverage): \"Appointments are "
        "offered as walk-in same day Emergency Dental Service visits.\" / \"Please arrive at 8:30 "
        "am\" / \"Visit times will be given to people with the most severe dental emergencies\" / "
        "\"You may not be given a visit time that day if our visit times are filled.\" THE "
        "DAY-OF-WEEK SPLIT IS THE OPERATIONAL DETAIL: Mountain Dental Clinic MONDAYS AND TUESDAYS "
        "ONLY; Downtown Dental Clinic WEDNESDAYS, THURSDAYS AND FRIDAYS ONLY. This is the answer to "
        "\"my son is in pain today\", because Special Supports dental requires an application and "
        "approval first. ⚠ A STALE NOTICE IS STILL LIVE ON THE PAGE: \"Bus Out of service July 31. "
        "Visit our Downtown Dental Clinic\", against the Seniors Bus at Dominic Agostino Riverdale "
        "Community Centre (150 Violet Drive, last Wednesday monthly). Do not carry the bus as a live "
        "route. Both clinic locations are \"fragrance / scent free environments\" — a real "
        "accessibility fact for chemical sensitivity. ** THE ODSP DEPENDENT-ADULT TRAP, verbatim and "
        "the highest-value fact in the cluster: \"For ODSP Dependent Adults 18 year of age and "
        "older: ODSP dependent adults are not covered under the 'ODSP dental card'. ODSP dependent "
        "adults are to call Special Supports at 905-546-2590.\" The four live routes: ODSP adult or "
        "spouse 18+ -> \"Call the ODSP office at 905-521-7280\", then present the health card at the "
        "dentist. ODSP DEPENDENT adult 18+ -> Special Supports 905-546-2590; participant chooses any "
        "dentist and presents the Special Supports Dental Approval letter. Children 17 and under on "
        "ODSP/ACSD/OW -> automatically enrolled in Healthy Smiles Ontario, card mailed; questions to "
        "Hamilton Public Health 905-546-2424 ext. 4725 or ServiceOntario INFO 1-844-296-6306, TTY "
        "1-800-387-5559. OW adult 18+ -> present the MONTHLY \"Ontario Works Dental Benefit "
        "Eligibility Card\" for the month of treatment; replacement via OW 905-546-4800 press #3, "
        "and it can be faxed to your dentist. ⚠ THE OW DENTAL CARD IS MONTHLY and arrives with the "
        "OW cheque or deposit statement — an expired card is the commonest reason a family is turned "
        "away at the desk. ⚠ The page prints a TTY number as \"TTY Toronto only: 461-327-4282\" — "
        "almost certainly the City's typo for 416-327-4282. DO NOT REPRODUCE THE BROKEN NUMBER. ** "
        "This row is a live instance of the surviving-website failure shape: the third-party "
        "directories it cites (Red Book / HNHB healthline, read 2026-06-23) still carry a "
        "three-clinic ADULT list that the responsible body's own page contradicts."),
        confidence="high")


def ats_darts(r):
    return _append(r, (
        "DEPTH — THE POINTS-BASED LATE-CANCELLATION AND NO-SHOW POLICY IS LIVE, PUBLISHED AND IN "
        "FORCE. Policy PW-TR-ATS-Y-002-001, on hamilton.ca (page mod 2026-02-19, 200 LOADED-OK) in "
        "plain language with a policy number. The sweep hedged it as a memo \"targeting Q3 2025\" — "
        "that hedge is wrong and would understate a live rule families are being suspended under. "
        "DEFINITIONS, verbatim: \"A late cancellation occurs when a customer cancels later than 4:30 "
        "pm the day before the trip was booked.\" / \"A no show occurs when a customer is not "
        "present at their pickup location during the pickup window (15 minutes before and 15 minutes "
        "after your scheduled pickup time).\" / \"A cancellation at door occurs when a trip is "
        "cancelled by the customer after the vehicle has already arrived at the pickup location.\" "
        "POINTS: No Show 2 · Cancellation at Door 2 · Late Cancellation 1. \"If you accumulate a "
        "total of seven (7) points in a calendar month, you will be in violation of the policy\". "
        "ESCALATION over a rolling twelve months: 1st violation education letter · 2nd warning "
        "letter · 3rd 3-day suspension · 4th 10-day suspension · 5th or more 30-day suspension. "
        "EXCUSED, verbatim: \"Any no shows, cancellations at door, or late cancellations due to "
        "circumstances beyond the reasonable control of the customer may not be counted... Examples "
        "of such circumstances include unplanned medical emergencies or illness, or breakdown of a "
        "personal mobility device\", plus \"the arrival of DARTS more than 15 minutes past the "
        "scheduled pickup time, the failure of DARTS to provide a scheduled trip, or cancellation of "
        "service due to weather conditions or other service disruption.\" ** TWO ANSWER-CHANGING "
        "FACTS: (1) CANCELLING ON TIME, HOWEVER OFTEN, IS NO LONGER PENALISED — \"There is no longer "
        "any penalty for so-called excessive cancellations (i.e., 25% of trips cancelled, including "
        "those cancelled on time).\" Under the 2005 policy that WAS a violation, so any advice built "
        "on the old rule is now wrong in a way that harms the family — it told them not to cancel. "
        "(2) THERE IS A SECOND WARNING BEFORE ANY SUSPENSION: 2005 gave one warning then suspended; "
        "2025 gives an education letter AND a warning letter first. ** APPEALS: after the 1st and "
        "2nd letters, appeal WITHIN 14 DAYS BY PHONE to the ATS Supervisor; after the 3rd and "
        "subsequent (suspension) letters, appeal IN WRITING within 14 days of the letter date; the "
        "panel is reached only when Supervisor and customer disagree. MEDICAL-TRIP CARVE-OUT AT ANY "
        "LEVEL, verbatim: \"For any level of suspension, customers may appeal to the Accessible "
        "Transportation Services Supervisor to have medical trips excluded. All suspension letters "
        "explain this option.\" THE APPEAL PANEL CHANGED COMPOSITION: 2005 seated ATS staff, DARTS "
        "(contractor) staff and ACPD; 2025 seats ATS staff, City of Hamilton Talent and Diversity "
        "staff and ACPD — the contractor no longer judges its own service. Alternative letter "
        "formats on request are guaranteed in every letter. ⚠ ONE INCONSISTENCY, NOT TO BE SMOOTHED "
        "OVER: the council deck says \"First violation in a calendar month period\" while the live "
        "page says \"After the first violation in a twelve (12) month period\". THE LIVE PAGE "
        "GOVERNS — it is what a family is told. ** FURTHER DEPTH FROM THE SAME ACCORDION, none of it "
        "previously carried: \"DO NOT LEAVE UNATTENDED\" DESIGNATION, verbatim — \"If there is a "
        "safety risk to the passenger being left alone at their destination, ATS may register the "
        "passenger as 'Do Not Leave Unattended'. The passenger may travel independently on DARTS; "
        "however, a caregiver MUST be at every destination to receive the passenger.\" That is a "
        "direct obligation on our user. SUPPORT PERSON VS COMPANION: one support person travels FREE "
        "with medical certification registered in advance with ATS; a COMPANION PAYS THE FARE and "
        "needs no certification; a passenger registered as ALWAYS requiring a support person MAY NOT "
        "TRAVEL ALONE. MOBILITY-DEVICE LIMITS: up to 30 in (76 cm) wide x 48 in (122 cm) long, max "
        "800 lb (363 kg); wheelchairs need a lap belt AND footrests, scooters need a lap belt, "
        "exceptions require medical documentation. Drivers assist \"up or down one step only\" and do "
        "not go beyond the accessible entrance. LAPSE RULE: \"You may have to reapply if your "
        "information is not up to date or you have not used DARTS within a 12 month period.\" "
        "SUBSCRIPTION TRIPS are auto-cancelled on statutory holidays, Easter Monday and the August "
        "Civic Holiday — EXCEPT DIALYSIS TRIPS. Cancel as early as 14 days in advance; DARTS Web at "
        "dartstransit.com for self-serve booking and cancelling. CONTACTS: DARTS 905-529-1717 "
        "(bookings/cancellations), ATS 905-529-1212 press 1, Manager of ATS, 71 Main Street West, "
        "Hamilton L8P 4Y5, fax 905-679-7305. ** NB the sweep's proposed correction to the "
        "case-by-case eligibility rule, the 14-day determination window and the professional list "
        "was REFUTED — this row already carried all three. This is depth only."))


def adapted_inclusive_rec(r):
    return _append(r, (
        "DEPTH + A SEASONAL CORRECTION. Page mod 2026-08-06, 200 LOADED-OK. ** THE SWEEP'S SEASONAL "
        "FACT IS INVERTED TODAY. It recorded \"the 1:1 swim route is suspended over the summer\". The "
        "page still carries \"Swimmers who require continuous 1:1 assistance will benefit from "
        "lessons offered through the City's 1:1 Support Program which will be offered again in the "
        "Fall while resources are being used to support Camp Kidaca operations\" — AND THE FALL "
        "CYCLE HAS ALREADY STARTED: the Fall 2026 Support Program Newsletter went out 2026-08-12 and "
        "the Support Staff Request Waitlist OPENED 2026-08-17 (course code 59552). The correct "
        "answer today is \"get on the Fall waitlist now\", the opposite of \"it is suspended\". "
        "PHRASE SEASONAL FACTS WITH THE WINDOW, NEVER AS A STANDING STATE, and set the refresh "
        "trigger at each seasonal waitlist opening (Fall/Winter/Spring/Summer). Likewise the page's "
        "\"NEW Adapted Swim Lessons Summer 2026\" headline is now trailing — carry adapted swim as a "
        "recurring seasonal stream, not a summer-2026 novelty. ** THE GATE NOBODY WOULD GUESS, and "
        "it is a proactivity answer rather than a registration answer, verbatim: \"You will only "
        "receive this paperwork and information if you are added to the participant or agency email "
        "database.\" YOU CANNOT JOIN A WAITLIST YOU HAVE NOT BEEN TOLD ABOUT. The actionable step is "
        "to email inclusion@hamilton.ca to get on the database. ** ROUTE IN ORDER: get on the email "
        "database -> receive the seasonal newsletter -> join the Support Staff Request Waitlist (a "
        "DIFFERENT waitlist each season) -> submit the Support Program Registration Form and an "
        "Individual Accommodation Plan by the newsletter's deadlines -> the Inclusion team confirms "
        "support -> the City \"will require you to put a credit on your account for payment of "
        "programs\" -> the Inclusion team processes the registration. Verbatim: \"You must add your "
        "child to the waitlist & submit all required paperwork in order for us to process your "
        "registration\". ** SUPPORT IS FREE: \"subsidized by the Recreation Division, at no "
        "additional cost to the family\" (programme fees still apply) and includes \"assistance with "
        "bathroom, changing and eating\". City-wide policy: participants \"are encouraged to bring "
        "their own assistive devices, service animal or support person at no additional charge\". ** "
        "ADAPTED SWIM ELIGIBILITY, and read the 1:1 sentence above as its EXCLUSION: designed for "
        "swimmers who \"Can participate safely in a small group setting; Are able to follow basic "
        "instructions with support; Benefit from visual supports, quieter environments & modified "
        "instruction.\" RATIO: \"a 1:3 instructor-to-swimmer ratio, and an Inclusion Facilitator "
        "Support Staff present to support all participants alongside the swim instructor.\" ⚠ \"Once "
        "registered for the class, staff may determine that another program would better support a "
        "swimmer's success\" — the City can move your child out after you register. ** CAMP LINKAGE, "
        "and this is what families get wrong: Camp Kidaca inclusion newsletters went out Thursday "
        "2026-01-08 and the camp waitlist opened Monday 2026-01-12 at 8 a.m. — \"Spots are limited "
        "and confirmed via order of the waitlist.\" THE 1:1 INCLUSION-SUPPORT WAITLIST FOR THE "
        "FOLLOWING SUMMER OPENS THE PRECEDING JANUARY, so a parent who waits for camp registration "
        "in September has already missed it. Links to carried prog_hamilton_camp_kidaca_support. "
        "Contact inclusion@hamilton.ca; registration at hamilton.ca/registration."))


def rcf_subsidy(r):
    return _append(r, (
        "DEPTH — nothing on the row is wrong today; a great deal was missing. Live page mod "
        "2026-08-06, 200 LOADED-OK; staff reports HSC25022(a) (to General Issues Committee "
        "2025-12-03, 8 pp) and HSC25022(b) (to GIC 2026-07-29, 12 pp) both extracted in full. ** "
        "TODAY, AND NOW STATEABLE RATHER THAN HEDGED: the per diem is \"$65 a day\" — verbatim, \"The "
        "City of Hamilton pays the contracted Owner/Operator of the facility on a per diem basis of "
        "$65 a day\". Our row hedged this as \"a figure around $65/day is commonly cited; confirm the "
        "current rate\". RESIDENT CONTRIBUTION, verbatim: \"they are able to keep a personal use "
        "allowance of $150 per month (to help with items not covered by their stay), and their "
        "remaining income is paid to the Owner/Operator, with the City providing the balance of the "
        "cost through the subsidy program.\" FUNDING: \"The Provincial Homelessness Prevention "
        "Program funds 100% of the Residential Care Facility Subsidy Program. The funding allocation "
        "to support Residential Care Facilities is $8.7M.\" SCALE — and the pool's \"45 vs 44\" "
        "framing compared the wrong things: the staff report says \"the City of Hamilton has "
        "contractual agreements with 45 Residential Care Facilities, with a total of 803 contracted "
        "beds\" while the live page says \"There are over 70 Residential Care Facilities in the City "
        "of Hamilton and over 40 Residential Care Facilities are part of the subsidy program.\" 70+ "
        "is every RCF in the city; 40-something is the subsidised subset. Carry both, labelled. ** "
        "ADMISSION CRITERIA OUR ROW DID NOT HAVE, verbatim: \"Be 18 years or older\" · \"Be able to "
        "maintain personal mobility at the time of admission\" · \"Require help with activities such "
        "as meals, medication, or personal care (as assessed by a healthcare professional)\". THE "
        "MOBILITY CLAUSE IS A HARD EXCLUSION for a wheelchair user who cannot self-transfer and a "
        "builder must not soften it. Eligibility rests on functional assessment, not diagnosis: "
        "\"Eligibility for admission to a Residential Care Facility (RCF) is based on functional "
        "assessments, not specific diagnoses.\" Current residents, per the staff report: \"people "
        "with mental health and addiction challenges, developmental disabilities, acquired brain "
        "injuries, histories of homelessness and senior adults.\" ** THE ORDER OF OPERATIONS IS THE "
        "OPPOSITE OF WHAT FAMILIES ASSUME: find an RCF in the Subsidy Program and ask about "
        "vacancies -> tour the home and discuss suitability with the Operator -> have a SCHEDULE 20 "
        "assessment completed by a healthcare professional and return it to the Operator -> once "
        "approved and admitted, THE OPERATOR refers to the RCF Subsidy Program -> City case workers "
        "hold an intake appointment on income and assets. THE FAMILY FINDS THE HOME FIRST; THE "
        "SUBSIDY COMES AFTER ADMISSION. Schedule 20 forms published: Assessment, Release of "
        "Information, Transfer Sheet, and Report of Assault/Injury/Death — the last is the "
        "safeguarding channel and is worth naming. The live page's facility directory is by ward "
        "WITH AN ACCESSIBILITY COLUMN. ** THE AGGREGATE THE CITY PUBLISHES AND NOBODY REPEATS: of "
        "the 44 subsidised Residential Care Facilities, exactly ONE is rated \"Fully\" accessible "
        "(Residence on Aikman — and it is 55+), about a dozen are \"Limited\", the rest \"Not "
        "Accessible\". On the City's own data, Hamilton's subsidised supportive-housing stock is "
        "effectively closed to wheelchair users under 55. ** FUTURE, PHRASED TRUE IN BOTH WINDOWS: "
        "the replacement model's real name is HOUSING WITH RELATED SUPPORTS (not \"Housing with "
        "Supports\"). HSC25022(a) recommendation (a): \"That the Housing with Related Supports "
        "Funding Care Model, a tiered service funding model with staffing and supports aligned to "
        "resident needs, BE APPROVED in principle\". NOTHING HAS CHANGED YET AND THE CITY SAYS SO — "
        "recommendation (c): \"That staff BE DIRECTED to continue the current Residential Care "
        "Facility Subsidy Program until Council approves its replacement\". HSC25022(b): \"the "
        "official launch for early onboarded operators targeted for April 2028\", with three tiers "
        "(\"Tier 1 - low-acuity tenants · Tier 2 - moderate-acuity tenants · Tier 3 - high-acuity "
        "tenants\") and OPERATOR-OPTIONAL participation (\"subsidized Residential Care Facilities "
        "that choose to participate\"). Intake is planned to move into Hamilton's Coordinated Access "
        "system. REFRESH TRIGGERS 2027-10 and 2028-04, plus any further HSC25022 report to GIC. ** ⚠ "
        "ATTRIBUTION CORRECTION: the figures \"$149 a month\" and \"as much as $581\", the \"173 "
        "fewer subsidized spots\" / \"301 fewer residents\" KPMG scenarios and the redistribution "
        "risk are NOT in either City report — both extracted texts were searched for 581, 149, 173 "
        "and 301 and none appears. They are THE HAMILTON SPECTATOR'S (2026-08-08, updated "
        "2026-08-09). The City's own published allowance figure is $150. Attribute the $581 to the "
        "newspaper or drop it; never print it as a City figure. What the City DOES say about the "
        "money, verbatim: \"The recommendation to adopt a tiered funding model does not include any "
        "budget impacts, therefore working within the existing budget\" — the City states the "
        "constraint, the newspaper states the consequence. ** ⚠ THE CITY'S OWN RCF PAGE STILL "
        "PUBLISHES THE RETIRED NAME \"Home & Community Care Support Services - Hamilton, Niagara, "
        "Haldimand, Brant\". Never repeat the legacy name in an answer; the body is Ontario Health "
        "atHome. Contact rcfsubsidy@hamilton.ca; facility complaints 905-546-2026."))


def access_to_housing(r):
    return _append(r, (
        "DEPTH, recovered from the ATH Building Selection Form - January 2026 (200 application/pdf, "
        "711,407 bytes, 23 pages, text extracted 2026-08-20; note the filename says \"market-rent\" "
        "but the document's own title line is \"Building Selection Form for Rent-Geared-to-Income "
        "(RGI) Housing\"). The same table is embedded in the carried apply_url package PDF, so the "
        "carried URL is still good. ** THE ONE-OFFER RULE — A TRAP THAT CAN COST A FAMILY ITS PLACE "
        "AND WE DID NOT CARRY IT, verbatim from the form: \"You will only receive one offer of RGI "
        "housing. If you refuse this offer, you will be removed from the ATH wait list.\" (The "
        "social-housing web page phrases it more softly: \"If you do not accept this offer, you may "
        "lose your place on the wait list and your application may be cancelled.\") ** THE "
        "MODIFIED-UNIT MECHANIC IS A PER-BUILDING ATTRIBUTE YOU SELECT FOR, not just a form: \"This "
        "symbol means the building has one or more modified units. The number in the column shows "
        "the size of unit(s) that has modifications. If you have special needs, please submit a "
        "completed Special Needs Form to ATH.\" ** THERE IS A SUPPORTIVE-HOUSING MARKER INSIDE THE "
        "REGISTRY, directly disability-relevant and entirely absent from our row: \"This symbol "
        "means the Housing Provider has permanent supportive housing which combines affordable "
        "rental housing with on-site wellness-based supports.\" ** HOUSEHOLD-TYPE DESIGNATIONS DECIDE "
        "WHETHER A BUILDING IS EVEN SELECTABLE: \"All - Housing is available for eligible singles, "
        "couples, families and seniors\" · \"Seniors - Senior housing is for households that are "
        "seniors age 59.5+ years or 65+ years and older looking to live in designated senior social "
        "housing\" · \"Women Only - Housing is for women only aged 40 - 59 years old.\" ** AND THE "
        "BASE GATE FROM THE CITY PAGE: \"Be 16 years of age or older and be able to live "
        "independently\". \"ABLE TO LIVE INDEPENDENTLY\" IS A FUNCTIONAL SCREEN SITTING AT THE FRONT "
        "OF HAMILTON'S ENTIRE SUBSIDISED-HOUSING SYSTEM, and a caregiver planning for an adult child "
        "needs to meet it before filling in anything. ** CARRY THE NEGATIVE EXPLICITLY: THERE IS NO "
        "DISABILITY OR MEDICAL PRIORITY CATEGORY. The six categories are Special Priority (abuse), "
        "Urgent (abuse), Homeless, Newcomer, Youth 16-17 and Chronological, plus a Terminal Illness "
        "stream whose own words are \"This is not meant for people who may be suffering from a "
        "serious chronic condition, illness or disease.\" Families ask this constantly and the "
        "generic Ontario answer is misleadingly hopeful. METHOD: this absence is read off a CLOSED "
        "PUBLISHED ENUMERATION — a browser read of every accordion — not off a failed search. ** "
        "SUBMISSION IS OFFLINE ONLY: \"Applications cannot be submitted online.\" Mail, fax "
        "905-546-2809, or in person at 350 King St East Suite 110 (First Place). And: \"ATH is not a "
        "landlord and does not offer housing to applicants. They can not predict or guess when you "
        "will be housed.\" ** A REQUIRED COMPANION FORM NOT ON OUR ROW: the Special Needs / Modified "
        "Unit Request form is separately downloadable at "
        "https://www.hamilton.ca/sites/default/files/2026-02/supportedhousing-special-needs-modified-unit-request-form-jan2026.pdf "
        "(200 LOADED-OK), alongside the Building Selection Form. Both are required companions to the "
        "application the row already stores. ** CONFIRMED: RGI is 30% of gross monthly income, or "
        "the social assistance rent scale for OW/ODSP; owned property must be sold within 180 days "
        "after RGI starts; no arrears to ANY Ontario social housing provider; income AND asset "
        "limits since 2023-07-01. 905-546-2424 ext. 3708 / accesstohousing@hamilton.ca. The appeal "
        "layer above this row is prog_hamilton_social_housing_review."),
        confidence="high")


PROGRAM_EDITS = {
    "prog_hamilton_special_supports": special_supports,
    "prog_hsr_fare_assist": fare_assist,
    "prog_hamilton_snow_clearing_subsidy": snow_clearing,
    "prog_hamilton_housing_emergency_fund": housing_emergency_fund,
    "prog_hamilton_home_management": home_management,
    "prog_hamilton_rap": rap,
    "prog_hamilton_property_tax_deferral": property_tax_deferral,
    "prog_hamilton_adult_dental_clinic": adult_dental_clinic,
    "prog_hamilton_ats_darts": ats_darts,
    "prog_hamilton_adapted_inclusive_rec": adapted_inclusive_rec,
    "prog_hamilton_rcf_subsidy": rcf_subsidy,
    "prog_hamilton_access_to_housing": access_to_housing,
}

# ═══════════════════ local_resources.csv ═══════════════════

def oh_athome_hnhb(r):
    """THE HIGHEST-SEVERITY SINGLE-FIELD ERROR IN THE SWEEP. Field replacements, not just a note."""
    if MARK in r["notes"]:
        return False
    r["phone"] = "1-833-515-1234"
    r["address"] = "211 Pritchard Road, Unit 1, Hamilton, ON L8J 0G5"
    r["overview_url"] = "https://ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant/"
    r["contact_url"] = "https://ontariohealthathome.ca/contact/"
    r["notes"] += (
        " " + MARK + " ** CORRECTION — THE CARRIED PHONE REACHED THE COMPLAINTS DESK, NOT CARE. ** "
        "Our side, verified 2026-06-02: phone 1-866-790-4642, overview_url and contact_url both the "
        "bare https://ontariohealthathome.ca/. Their side, 2026-08-20, ontariohealthathome.ca/contact/ "
        "(200 LOADED-OK), verbatim: \"To contact Ontario Health atHome, seven (7) days a week, 365 "
        "days a year call 1-833-515-1234. This service will automatically direct your call to the "
        "nearest office from your calling location.\" On the HNHB region page the number we carried "
        "appears EXACTLY ONCE, under this heading, verbatim: \"Compliments and Concerns? Please share "
        "your feedback with your care coordinator. You may also share compliments or concerns in the "
        "following ways: Email: HNHB patientrelations@ontariohealthathome.ca / Phone: 1-866-790-4642 "
        "ext. 3883 / Mail: Attention - Manager, Patient Relations, 211 Pritchard Road, Unit 1, "
        "Hamilton ON L8J 0G5.\" IT IS THE PATIENT-RELATIONS LINE AND ALWAYS WAS. Corroborated a "
        "second way on /contact/patient-experience-and-feedback/, which routes complaints to the same "
        "place and tells you to phone 1-833-515-1234 FIRST: \"If you are unsure who your care "
        "coordinator is, please call us at 1-833-515-1234. Most concerns and complaints are "
        "successfully resolved at this step.\" And a third time on the School Health Support Services "
        "page. The organisation's own escalation ladder is: care coordinator -> 1-833-515-1234 -> "
        "patient services manager -> local Patient Relations (1-866-790-4642 ext. 3883 for HNHB). We "
        "were publishing rung four as if it were rung one. ** WHY THIS MATTERS MORE THAN A DEAD LINK: "
        "the number is real, live, answered and correct for its actual purpose, and the URL we stored "
        "was fine. NO LINK CHECK, HTTP STATUS CHECK, FRESHNESS PASS OR URL RE-VERIFICATION WOULD EVER "
        "HAVE FLAGGED IT. It fails only against a human reading the label next to it — and a "
        "caregiver dials it at the moment they need home care. ** 1-866-790-4642 IS DELIBERATELY KEPT "
        "IN THE RECORD, as the HNHB patient-relations (complaints) line, "
        "patientrelations@ontariohealthathome.ca — a caregiver who has already been failed by the "
        "system needs it. Do not publish it as an intake number. ** ALSO: toll-free 1-800-810-0000, "
        "fax 1-866-655-6402, TTY 711. FOUR HNHB OFFICES AS OF 2026-08-20, no consolidation: Hamilton "
        "(211 Pritchard Road Unit 1), Niagara (149 Hartzel Road, St. Catharines), Haldimand-Norfolk / "
        "Brant (195 Henry Street Unit 4 Building 4, Brantford), Burlington (440 Elizabeth Street 4th "
        "Floor). The serves_municipalities value is confirmed correct by those four offices. ** THIS "
        "ROW IS SHARED WITH HALTON — the HNHB boundary splits Halton (Burlington is HNHB; "
        "Oakville, Milton and Halton Hills are Mississauga Halton), so this fix lands in two areas at "
        "once. ** CURRENCY CAVEAT, and it is the weakest part of an otherwise airtight item: "
        "ontariohealthathome.ca publishes no date-modified on either page. What exists is a live site "
        "of current shape, with the current organisation name, serving regional referral forms with "
        "their own effective dates. That is enough to carry the phone correction — the correction is "
        "evidenced by THE LABEL NEXT TO THE NUMBER, not by the page's age — but do not write "
        "\"verified current as of a dated first-party artifact\"; write the load date. ** A "
        "CORRECTION TO THE WORLD, NOT TO US: the City of Hamilton's own Residential Care Facility "
        "page still publishes the retired name \"Home & Community Care Support Services - Hamilton, "
        "Niagara, Haldimand, Brant\". A family searching that name lands on a redirect at best. Never "
        "repeat the legacy name in an answer. ** The inherited note that healthcareathome.ca "
        "\"redirects here\" was NOT re-tested in this pass — treat it as inherited, not verified."
    )
    r["last_verified_date"] = VERIFIED
    return True


def cscmonavenir(r):
    if MARK in r["notes"]:
        return False
    r["plain_language_summary"] = r["plain_language_summary"].replace(
        "Classe de préparation à la vie", "classe d'apprentissage alternatif (CAA)").replace(
        "Classe de preparation a la vie", "classe d'apprentissage alternatif (CAA)")
    r["address"] = "Service de l'education specialisee: 52 rue Pearl Sud, Hamilton, ON L8P 3W8"
    r["intake_url"] = ("https://cscmonavenir.ca/wp-content/uploads/2026/05/"
                       "Guide-des-programmes-et-services-en-ES-2025-2026.pdf")
    r["notes"] += (
        " " + MARK + " ** CORRECTION — THE ROW WAS PUBLISHING A RETIRED PROGRAMME NAME AND CALLING "
        "HAMILTON A SATELLITE. ** cscmonavenir.ca/service-education-specialisee/ 200 LOADED-OK "
        "(79,473 bytes; it 403s WebFetch, a UA-spoofed curl clears it — a header fix, not a bot-check "
        "defeat). Grepped for this row's three sourced facts: CIPR absent (0 occurrences), PEI absent "
        "(0), \"Classe de préparation à la vie\" absent (0). Three for three. The facts were not "
        "deleted — they moved into two PDFs linked from that same live page, and one carries the "
        "rename in its own filename: guide-see-cpv-CAA-2025.pdf (200, 5 pp, read today). CPV -> CAA. "
        "\"Classe de préparation à la vie\" (CPV) HAS BEEN RENAMED \"Classe d'apprentissage "
        "alternatif\" (CAA); the board kept the old slug in the upload path and changed the name in "
        "the document. Title page verbatim: \"CLASSE D'APPRENTISSAGE ALTERNATIF (CAA) - ÉLÉMENTAIRE "
        "ET SECONDAIRE\". Placement is via CIPR only, verbatim: \"Pour être admis dans une telle "
        "classe, les élèves sont référés à un Comité d'intervention, de placement et de révision "
        "(CIPR) et suivent le processus déterminé par le conseil scolaire.\" Board-wide scale, "
        "verbatim: \"le Conseil compte 24 classes distinctes, soit dix classes d'apprentissage "
        "alternatif au palier élémentaire et quatorze classes d'apprentissage alternatif au palier "
        "secondaire.\" ** THE ADDRESS IS NOT A SATELLITE. Both first-party special-education "
        "documents publish \"COORDONNÉES DU SERVICE DE L'ÉDUCATION SPÉCIALISÉE / Service de "
        "l'éducation spécialisée / Conseil scolaire catholique MonAvenir / 52, rue Pearl sud, "
        "Hamilton ON L8P 3W8 / Tél. : 905-524-2503 ou 1-877-646-9091 / Téléc. : 905-524-1567\". FOR "
        "SPECIAL EDUCATION SPECIFICALLY, HAMILTON IS THE SERVICE'S OWN PUBLISHED ADDRESS, not an "
        "outpost of Toronto — calling it a satellite understates the row and sends a Hamilton family "
        "looking for Toronto. 905-524-2503 confirmed correct, published twice today; ADD toll-free "
        "1-877-646-9091 and fax 905-524-1567. ** THE INTAKE URL ADDED IS THE DOCUMENT THAT ACTUALLY "
        "EVIDENCES CIPR AND PEI and carries the appeal process: Guide-des-programmes-et-services-en-"
        "ES-2025-2026.pdf (200, 451,762 bytes, 32 pages; CIPR x69, PEI x20). Its table of contents "
        "names \"Plan d'enseignement individualisé (PEI)\", \"Rôle du Comité d'identification, de "
        "placement et de révision (CIPR)\" and \"Vous n'êtes pas d'accord avec la décision du CIPR? · "
        "Étapes du processus d'appel\". ⚠ THE TWO MONAVENIR DOCUMENTS DISAGREE ON WHAT THE I IN CIPR "
        "STANDS FOR — the CAA leaflet says \"intervention\", the 2025-2026 Guide says "
        "\"identification\" (x69, and it is the document with the dedicated CIPR chapter). Ontario's "
        "official French term is IDENTIFICATION. Use identification; do not average, and do not quote "
        "the leaflet's version as the board's term. ** ROUTE CAVEAT: MonAvenir special-ed services "
        "are NOT parent-initiated — \"qui font l'objet d'une recommandation par l'équipe ressource de "
        "l'école\". Parents go through the school's resource team. And a CIPR placement caps "
        "mainstream integration: \"une intégration partielle en classe ordinaire (jusqu'à un maximum "
        "de 49 % de la journée scolaire).\" ** WHAT THE LIVE PAGE DOES EVIDENCE NOW: services are "
        "\"confidentiels, gratuits, et sont assurés par un personnel d'expérience, compétent et "
        "qualifié\", with the disability list \"Cécité ou basse vision · Trouble du spectre autistique "
        "· Trouble de comportement · Déficience intellectuelle · Difficulté d'apprentissage · "
        "Handicap de développement · Handicap physique · Surdité/surdité partielle\". CURRENCY, dated "
        "first-party artifacts now on file: \"Rapport annuel de l'éducation spécialisée 2025-2026\" "
        "(upload path 2026/06, 200, 12.1 MB) and the 2025-2026 Guide (upload path 2026/05)."
    )
    r["last_verified_date"] = VERIFIED
    return True


def csviamonde(r):
    if MARK in r["notes"]:
        return False
    r["intake_url"] = ("https://csviamonde.ca/fileadmin/"
                       "Plan_annuel_de_l_Education_specialisee_CSViamonde_2026_v2.pdf")
    r["notes"] += (
        " " + MARK + " ** CORRECTION — THIS IS THE ROW A PARTIAL CHECK CLEARED, AND IT DOES NOT "
        "CLEAR. ** The critic checked csviamonde.ca/services/enfance-en-difficulte for PEI, found it, "
        "and wrote \"ROW STANDS\". PEI is indeed there — but only as a link label pointing at "
        "ontario.ca, not at Viamonde content. CIPR IS ABSENT — zero occurrences on the page today "
        "(200 LOADED-OK, 108,050 bytes, 2026-08-20) — and this row asserts \"CIPR=IPRC\". Same "
        "failure shape as MonAvenir, one fact down, missed because the check stopped at the first "
        "fact that passed. THE STANDING LESSON: a URL re-verification that greps for ONE of a row's "
        "facts is not a re-verification. Grep for EVERY fact the row sources to that URL, and treat a "
        "partial hit as a fail. ** THE PAGE HAS BEEN RENAMED AND RESTRUCTURED: its title today is "
        "\"Besoins particuliers en éducation spécialisée\", filed under \"Carrefours thématiques\"; "
        "\"enfance en difficulté\" survives only in the URL and one body phrase. THE BOARD IS "
        "MID-RENAME on its committee too — the page calls it both \"Comité consultatif pour les "
        "élèves ayant des besoins particuliers en éducation spécialisée\" (body) and \"Comité "
        "consultatif pour l'enfance en difficulté\" (intro), on the same page. And the plan this row "
        "called \"current 2025-26\" is stale: the page links \"Plan annuel 2026-2027\". ** THE "
        "RE-ANCHOR, added as intake_url: "
        "csviamonde.ca/fileadmin/Plan_annuel_de_l_Education_specialisee_CSViamonde_2026_v2.pdf — 200, "
        "5,605,728 bytes, 104 pages, loaded and read 2026-08-20, with CIPR x59, PEI x49 and "
        "\"2026-2027\" x107. A dated first-party artifact that evidences both facts abundantly. (The "
        "parents' guide at /fileadmin/viamonde/Administration/CSVimonde_235184_Guide_des_parents_... "
        "also loads 200, 43 pages, CIPR x39 PEI x31, but it is UNDATED and its filename still uses "
        "the retired \"enfance en difficulté\" wording — use the Plan annuel as the anchor and the "
        "Guide only as a secondary.) NB the stored /services/enfance-en-difficulte URL is the RIGHT "
        "one; the older /nos-services/education-speciale/ slug 301s to an http:// URL that fetch "
        "tools will not follow. ** A HAMILTON-SPECIFIC FACT WORTH CARRYING, and a caregiver should be "
        "told the scale before counting on it, verbatim from the Plan annuel: \"Depuis septembre "
        "2022, le programme Le Passage a été transformé en un service itinérant fourni par une "
        "conseillère pédagogique en comportement et une conseillère en comportement aux écoles des "
        "régions de Hamilton, Cambridge, Barrie et toute autre région non desservie par les "
        "programmes EST (Éducation pour les soins et traitements) existantes\" — run \"en "
        "collaboration avec le Conseil scolaire catholique MonAvenir\", and \"En 2025-2026, cinq "
        "élèves ont bénéficié du programme.\" Viamonde's Hamilton behaviour support is ITINERANT, "
        "SHARED WITH MONAVENIR, and served FIVE STUDENTS last year."
    )
    r["last_verified_date"] = VERIFIED
    return True


def rjchc(r):
    return _append(r, (
        "DEPTH. ** THE ROUTING RULE THAT DECIDES WHICH DOOR A FAMILY KNOCKS ON, and the wrong door "
        "costs months on the wrong waitlist. Confirmed verbatim on ASCY's live programme page "
        "2026-08-20: \"Children with speech and language only needs are seen at Early Words.\" / "
        "\"Children with additional rehabilitation needs, including behavioural, developmental, or "
        "those with a suspected or confirmed diagnosis of autism, cerebral palsy or other diagnosis "
        "are seen at RJCHC. Please contact 905-521-7950.\" ⚠ 905-521-7950 IS A DIFFERENT LINE FROM "
        "THE 905-521-2100 MAIN NUMBER ON THIS ROW — carry both, do not reconcile them. The speech-"
        "and-language door is prog_early_words. ** RJCHC IS HAMILTON'S CHILDREN'S TREATMENT CENTRE "
        "and this pass ships programme rows underneath it: prog_rjchc_school_based_rehab (school "
        "therapy in publicly funded schools, SCHOOL-REFERRED ONLY, intake 905-521-2100 ext. 77950, "
        "fax 905-577-8029, hours Mon and Fri 08:00-18:00 and Tue/Wed/Thu 08:00-19:30) and "
        "prog_hamilton_smartstart_hub (the designated front door for any developmental concern, "
        "family self-referral accepted, same ext. 77950). ⚠ ext. 77950 IS SHARED between School "
        "Based Rehabilitation Services, the Children's Developmental Rehabilitation Program and the "
        "SmartStart Hub — it is the Developmental Rehabilitation INTAKE line, not a programme-"
        "specific number; do not imply a dedicated line. ** A METHOD NOTE THAT GOVERNS THIS WHOLE "
        "CLUSTER: the pool repeatedly cited \"HHS sitemap lastmod 2026-08-17\" as the currency "
        "artifact for HHS pages. THAT IS THE LASTMOD OF THE SITEMAP INDEX, NOT OF THE PAGES. The "
        "per-URL lastmod values in page-sitemap.xml (542 URLs, pulled 2026-08-20) are much older and "
        "they vary — several are a 2025-01-15 bulk-migration date shared across unrelated pages. Grade "
        "HHS page currency per URL, never from the sitemap index. ** ADDRESS CONTEXT: RJCHC is at 325 "
        "Wellington St N, in the same Regional Rehabilitation Centre complex as SCIO Hamilton's "
        "office at 300 Wellington St N (loc_sciontario_hamilton)."))


def extend_a_family(r):
    if MARK in r["notes"]:
        return False
    for col in ("plain_language_summary", "notes"):
        r[col] = (r[col]
                  .replace("Note: it's focused on children and teens, not adults.",
                           "Most of its programming is for children and teens, but it is NOT "
                           "children-only — the Connections Club takes youth and young adults 13-25 "
                           "and it runs recreation for people 18 and over.")
                  .replace("NOT an adult service.",
                           "MOSTLY children/teens, but NOT children-only — Connections Club 13-25 "
                           "and recreation for 18+.")
                  .replace("NOT an adult service",
                           "MOSTLY children/teens, but NOT children-only"))
    r["notes"] += (
        " " + MARK + " ** CORRECTION — \"NOT AN ADULT SERVICE\" WAS WRONG, AND WRONG IN THE HARMFUL "
        "DIRECTION. ** Our side, as carried on 2026-08-20: plain_language_summary said \"it's focused "
        "on children and teens, not adults\" and notes said \"NOT an adult service.\" Their side, "
        "hamiltonextendafamily.com/our-programs 200 LOADED-OK 2026-08-20 (263,827 bytes, full "
        "programme list read), verbatim: \"Teen and Young adult Connections Club: Youth aged 13-25 "
        "enjoy a social program that includes a meal together with peers, along with our friendly "
        "recreation staff.\" And under a heading reading \"Recreation Information for individuals 18 "
        "years or older\": \"Due to community need Hamilton & District Extend-A-Family has launched a "
        "Connections Club...\" The carried claim steers the caregiver of a 20-year-old AWAY from a "
        "free programme that would take them. The (correct) fact that the MAJORITY of programming is "
        "children and teens is kept. ** THE ORG'S FULLER MENU: The Day Program (\"a minimum of six "
        "hours of respite time\") · ASD/Recreation Program (~6 programmes a month across Hamilton) · "
        "Teen and Young Adult Connections Club (13-25) · Buddy / 1:1 Buddy / Virtual Buddy · Summer "
        "Support Program (4 student workers, 8-12 children each, July-August) · HOST FAMILY PROGRAM, "
        "which offers MORE respite than Buddy — \"Volunteer families from the community are matched "
        "with a child or teen that has a developmental delay... The family agrees to provide a "
        "minimum of 8 hours of respite each month for at least a year\" · Holiday Hamper Program · "
        "Homework Club, which is PAUSED (say \"paused\", not \"gone\"). Buddy itself: \"encourages a "
        "one-to-one match between a volunteer and a neurodivergent child. The volunteer takes the "
        "child or teen on outings in the community for 6-8 hours each month.\" THE RESPITE HOOK IS "
        "EXPLICIT (Red Book: \"the caregivers benefit from additional respite\"), so this "
        "organisation also belongs in Hamilton's respite answer, not only its family-hub answer. "
        "Cost: free. ROUTE: one Online Membership Application (or a downloadable PDF) registers the "
        "child with the organisation, then you choose programmes. ⚠ A LIVE PRE-SCREENING GATE: \"All "
        "participants must complete a pre-screening survey online each time prior to attending our "
        "programs. Participants will not be permitted to join in-person events until a "
        "parent/guardian has successfully completed the survey\", plus a contactless temperature "
        "check. ** ✅ OUR CARRIED ADDRESS IS RIGHT AND THE DIRECTORY'S IS WRONG: own site footer "
        "today reads \"Hamilton & District Extend-A-Family, 200 Glendale Avenue North, Hamilton, ON, "
        "L8L 7K3\", 905-383-2885, officemanager@hamiltonextendafamily.com, \"Send Mail to: 3-200 "
        "Glendale Ave N\". Red Book node 36676 gives 1022 Barton St E and eaf@execulink.com — DO NOT "
        "STORE EITHER; the registry is the stale side here. ** ⚠ A LIVE-FAILURE FACT TO FIX WHILE IN "
        "THE ROW: Extend-A-Family still publishes a dead link to the Special Needs Resource Centre "
        "(Hamilton), which is GONE — HTTP 410 from WordPress.com, which returns 410 specifically for "
        "a DELETED blog, i.e. a positive statement of removal, corroborated by Wayback captures "
        "ending 2024-04-09. Never follow or re-derive that link."
    )
    r["last_verified_date"] = VERIFIED
    return True


def larche_hamilton(r):
    return _append(r, (
        "DEPTH on Creative Hands Art Studio — it stays part of this row rather than becoming its own "
        "programme row, because the own site's entire description of it is one clause (\"Creative "
        "Hands Art Studio - A day program focused on art & creative expression\"), there is no "
        "eligibility on the own site, no distinct intake route (Red Book: \"Contact for "
        "information.\") and no cost model. From Red Book 37336 (200 LOADED-OK, Last Full Update "
        "2026-07-31): HOURS Monday-Friday 10:00-16:00, closed weekends — this row carried none. AGES "
        "\"ages 18 and older\"; eligibility verbatim \"Open to all adults with developmental "
        "disabilities.\" ⚠ The record's summary line says \"adults with disabilities\" while its own "
        "eligibility field says \"adults with DEVELOPMENTAL disabilities\" — ship the eligibility "
        "field's wording. ACTIVITIES, verbatim: \"candle making, painting, puzzles, pottery, music, "
        "and gathering for meals.\" A DIRECT LINE INTO THE PROGRAMME, which this row lacked: "
        "905-312-0162 x227, lincy@larchehamilton.org. COST: \"fees vary, contact for details\" — NO "
        "RATE IS PUBLISHED; say so plainly rather than implying it is free. CURRENCY: the own site's "
        "front page carries \"SUMMER 2026 CONNECTIONS NEWSLETTER IS HERE!!\", a dated first-party "
        "artifact (larchehamilton.org 200 LOADED-OK 2026-08-20)."))


def banyan(r):
    return _append(r, (
        "DEPTH. Banyan's Senior Services stream runs GROCER-EASE, now shipped as "
        "prog_banyan_grocer_ease — grocery shopping and delivery across the City of Hamilton for "
        "\"eligible seniors and adults with disabilities\", running since 1986, with a published "
        "service-charge chart ($12.00 on orders to $100 rising in $2.50 steps per $25 bracket to "
        "$62.00 at $575-$600) and a named, priced route for a person under trusteeship (an extra "
        "$5.00 per order, invoiced to the trustee). 905-545-1175, 688 Queensdale Ave E, Hamilton ON "
        "L8V 1M1. Own page and page-sitemap.xml (lastmod to 2026-08-12) loaded 200 OK 2026-08-20. "
        "** ⚠ THE ORGANISATION'S OWN FUNDER LINE IS STALE TWICE, confirmed today, and neither name "
        "may be reproduced as current: \"Banyan's Senior Services is funded by Home and Community "
        "Care Support Services, the City of Hamilton, and the United Way Halton & Hamilton.\" HCCSS "
        "is now ONTARIO HEALTH ATHOME; United Way Halton & Hamilton merged into UNITED WAY GOLDEN "
        "HORSESHOE (uwgh.ca — cite that domain only; uwhh.ca is the legacy brand on separate "
        "infrastructure, carries no merger notice, and every automated freshness signal reads it as "
        "healthy). ** ALSO CARRIED HERE RATHER THAN AS ROWS: Banyan's APSW Toolkits are a set of six "
        "downloadable files belonging to a programme, not a programme or an organisation — but the "
        "reason they were flagged is sound and survives as depth: they are the \"something you can do "
        "today while you wait for a DSO-gated service\" answer. ** ⚠ THE COVERAGE DETECTOR WRONGLY "
        "COUNTS THIS ROW as filling Hamilton's cmsm_social_services_office cell. It is a keyword "
        "false positive — Banyan is not the City's social-services office. Hamilton is single-tier, "
        "so the City of Hamilton is both the municipality and the CMSM and there is no separate "
        "regional social-services body to carry."))


def lynwood_charlton(r):
    return _append(r, (
        "DEPTH — THIS ORGANISATION'S ACTUAL FUNCTION IN HAMILTON'S CHILDREN'S MENTAL HEALTH SYSTEM, "
        "confirmed verbatim on the City's own page (hamilton.ca/.../child-adolescent-services, Date "
        "modified 2026-08-07, 200 LOADED-OK): \"To request ongoing counselling and therapy services, "
        "you will need a referral from Lynwood Charlton Centre (LCC).\" LCC IS THE INTAKE BODY BEHIND "
        "THE CITY'S CHILD AND ADOLESCENT SERVICES WALK-IN CLINIC. A family who has used the free "
        "90-minute walk-in single session (prog_hamilton_child_adolescent_services, 905-546-2424 ext. "
        "3678) and needs ongoing therapy comes here — the walk-in is self-serve, the ongoing service "
        "is not. ** CROSS-REFERENCE, NOT A DATA ERROR: this row's address, 526 Upper Paradise Road, "
        "is also ASCY's administrative address (loc_ascy). Same building; ASCY's own site names an "
        "\"ASCY/Lynwood Partnership\"."))


def dsohnr(r):
    return _append(r, (
        "DEPTH. dsohnr.ca's own contact page (loaded 2026-08-20) confirms 905-297-5604 as DSOHNR'S "
        "HAMILTON DIRECT LINE, alongside the 1-877-376-4674 regional number — a family in Hamilton "
        "does not have to go through the regional line. ** THE ADULT RESPITE ROUTE NOW RUNS THROUGH "
        "HERE, because the shared registry is dead: respiteservices.com states \"effective April 1, "
        "2025, this site no longer operational.\" For ADULTS the door is DSO on 1-877-376-4674 (or "
        "905-297-5604 in Hamilton); for CHILDREN AND YOUTH it is Contact Hamilton on 905-570-8888 "
        "(loc_contact_hamilton); and the PURCHASABLE layer is Community Living Hamilton on "
        "905-528-0281 plus the provider rows this pass adds."))


def rygiel(r):
    return _append(r, (
        "DEPTH — ** THE SHARED RESPITE REGISTRY IS DEAD FOR HAMILTON AND ANY ANSWER MUST SAY SO. ** "
        "respiteservices.com, verbatim: \"effective April 1, 2025, this site no longer operational.\" "
        "And supportyourway.ca — the successor families are pointed to — FAILS TLS for five "
        "independent clients and renders an error page in a real browser, while plain http:// returns "
        "a 302, so the host is up and only TLS is broken. THAT IS A GENUINE SERVER FAILURE, NOT THE "
        "USUAL BOT-BLOCK FALSE NEGATIVE, and it is exactly the distinction the runbook exists to "
        "make. ** NEVER STORE A supportyourway.ca URL. ** HAMILTON'S FUNDED DOORS SURVIVE AND ARE THE "
        "ANSWER: adults -> DSO 1-877-376-4674 (Hamilton direct 905-297-5604) · children and youth -> "
        "Contact Hamilton 905-570-8888 · purchasable -> Community Living Hamilton 905-528-0281. This "
        "pass also adds the purchasable layer as rows: VON in-home adult respite and overnight/"
        "weekend respite (prog_von_hamilton_adult_respite, prog_von_hamilton_overnight_respite). ** "
        "CONTRAST WORTH CARRYING ACROSS AREAS: Toronto's equivalent cell is a VERIFIED ABSENCE with "
        "no surviving host, while Halton, Hamilton, Peel, Simcoe, York and Durham all still have "
        "doors. So \"use the respite registry\" is wrong in Toronto specifically, and \"the registry "
        "is gone, there is nothing\" is wrong in Hamilton. ** NB this organisation is in the live Red "
        "Book index (node/36466) but ABSENT from the open-data export — which is itself the evidence "
        "that the export is a subset and that an absence measured only against it is not a verified "
        "absence."))


def modc_employment(r):
    if MARK in r["notes"]:
        return False
    if not (r["address"] or "").strip():
        r["address"] = "20 Emerald St N, Unit 309, Hamilton, ON L8L 8A4"
    if not (r["phone"] or "").strip():
        r["phone"] = "905-527-6653"
    r["notes"] += (
        " " + MARK + " DEPTH — THE HAMILTON-SPECIFIC OFFICE DETAIL THIS ROW ASKED FOR IS NOW ON "
        "FILE: March of Dimes Canada, Hamilton Office, 20 Emerald St N Unit 309, Hamilton ON L8L "
        "8A4, 905-527-6653; Area Served \"Brant, Brantford, Burlington, Haldimand, Hamilton, and "
        "Norfolk\" (hnhbhealthline record 180964, \"last completely updated on July 6, 2026\", loaded "
        "2026-08-20). ** THE OFFICE RUNS FAR MORE THAN EMPLOYMENT SERVICES, and the standing lesson "
        "is that an organisation already in the inventory under ONE service line makes its other "
        "lines invisible: the same record lists Aphasia Peer Connect · Halton Stroke Fellowship "
        "Stroke Recovery Chapter · HAMILTON YOUNG STROKE SURVIVORS (now shipped as "
        "prog_modc_hamilton_young_stroke) · Stroke Recovery Burlington · ATTENDANT CARE SERVICES - "
        "SOUTH CENTRAL ONTARIO · Central Place / St John's Place / Villa Verdi Supportive Housing · "
        "Jason's House · Employment Services. Attendant Care Services - South Central Ontario is a "
        "further unmodelled line worth a look. ** ONE RESIDUAL, NAMED SO IT IS NOT RE-DERIVED: "
        "\"Aphasia Peer Connect\" is listed under this office but has no separate directory record, "
        "so whether it is Hamilton-delivered or virtual/national is unresolved — a phone question, "
        "not a row. If it is Hamilton-delivered it would be a SECOND aphasia row alongside "
        "prog_sam_aphasia."
    )
    r["last_verified_date"] = VERIFIED
    return True


RESOURCE_EDITS = {
    "loc_oh_athome_hnhb": oh_athome_hnhb,
    "loc_cscmonavenir_specialed": cscmonavenir,
    "loc_csviamonde_specialed": csviamonde,
    "loc_rjchc": rjchc,
    "loc_extend_a_family": extend_a_family,
    "loc_larche_hamilton": larche_hamilton,
    "loc_banyan": banyan,
    "loc_lynwood_charlton": lynwood_charlton,
    "loc_dsohnr": dsohnr,
    "loc_rygiel_supports": rygiel,
    "loc_modc_employment": modc_employment,
}

if __name__ == "__main__":
    print("W0 Part 2 Hamilton batch (tier 1) — corrections and depth edits")
    edit_csv(ROOT / "data" / "programs.csv", "program_id", PROGRAM_EDITS)
    edit_csv(ROOT / "data" / "local_resources.csv", "resource_id", RESOURCE_EDITS)
