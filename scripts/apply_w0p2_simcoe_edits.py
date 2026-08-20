#!/usr/bin/env python3
"""
apply_w0p2_simcoe_edits.py — W0 Part 2's Simcoe DEPTH EDITS and CATCHMENT FIX (idempotent).

Companion to add_w0p2_simcoe_rows.py. Source: notes/w0p2_pool/simcoe/verify_simcoe_build.md,
verified live 2026-08-20. Every edit below is applied to a row we already carry, and every one
checks for its own marker before appending, so the script can be re-run safely.

TWO CLASSES OF EDIT LIVE HERE.

1. THE CATCHMENT FIX (§2 of the verification). Fifteen served rows wrote their catchment from
   THE AREA BEING ONBOARDED rather than from THE BODY'S OWN PUBLISHED REACH, and so omitted
   Barrie and Orillia — the service area's two largest cities, and the two that reach the Simcoe
   slice today (areas_in_text("I live in Barrie") -> ['simcoe'], measured).

   The defect in one sentence: the County of Simcoe is composed of 16 member municipalities, and
   our field matched that member list character-for-character. It is not wrong as a MEMBER LIST.
   It is wrong as a SERVICE AREA, and we stored the one where the other was needed. The County
   says so itself on a page no finder had read — simcoe.ca/government/clk/municipal-partners/,
   200 LOADED-OK 2026-08-20: "The County of Simcoe is composed of 16 member municipalities and,
   as an upper tier municipality, provides a wide-range of crucial public services to County
   residents in addition to providing paramedic and SOCIAL AND COMMUNITY SERVICES TO THE
   SEPARATED CITIES OF BARRIE AND ORILLIA."

   ⛔ SIX ROWS ARE EXCLUDED AND ADDING Barrie OR Orillia TO ANY OF THEM IS A REGRESSION:
       loc_class_south_simcoe   — a SOUTH Simcoe association, not a county body
       loc_clh_dss              — the NORTH Simcoe association
       loc_e3_community         — the SOUTH GEORGIAN BAY association
       loc_community_reach      — a four-municipality North Simcoe transit operator
       prog_sgb_transitplus     — a three-municipality specialized service
       prog_simcoe_linx_plus    — REFUTED BY ITS OWN SOURCE. The County publishes, verbatim:
                                  "Note: Residents of the City of Barrie and City of Orillia are
                                  considered outside Simcoe County's service area, and must
                                  complete a cross-boundary application to use LINX Specialized
                                  Transit services." The 16-list is CORRECT. The suspicion was
                                  17 rows; verification made it 16, and a refuted suspicion is a
                                  result. LINX PLUS+ still takes a DEPTH edit — the cross-boundary
                                  route — because "outside the service area" is not "cannot use it".

2. DEPTH EDITS that correct a carried fact in the harmful direction — the ones where our data
   would currently send a family to the wrong door (S131's therapy carve-out, S140's self-referral
   reversal, the supportyourway.ca dead route).

Run from project root:  python3 scripts/apply_w0p2_simcoe_edits.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"
MARK = "W0P2 SIMCOE (2026-08-20):"

SIMCOE_16 = ("Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|"
             "Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|"
             "Oro-Medonte|Ramara|Severn")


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
    missing = set(edits) - seen
    if missing:
        raise SystemExit(f"ERROR: {path.name} has no row for {sorted(missing)}")
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"  {path.name}: {changed} row(s) edited")


def add_cities(r):
    """Prepend Barrie|Orillia to serves_municipalities. Returns True if it changed."""
    v = r["serves_municipalities"]
    parts = v.split("|") if v else []
    added = [c for c in ("Barrie", "Orillia") if c not in parts]
    if not added:
        return False
    r["serves_municipalities"] = "|".join(added + parts)
    return True


def note(r, text):
    r["notes"] = (r["notes"].rstrip() + " " if r["notes"] else "") + MARK + " " + text
    r["last_verified_date"] = VERIFIED


# ══════════════════════════ programs.csv ══════════════════════════

def simcoe_discretionary_benefits(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    note(r, (
        "CATCHMENT CORRECTED 16 -> 18. The County's Municipal Partners page states it delivers "
        "'social and community services to the separated cities of Barrie and Orillia', and this "
        "programme is corroborated three further ways: the OW Contact page lists County-OPERATED OW "
        "OFFICES INSIDE BOTH CITIES ('Barrie Ontario Works Office, 136 Bayfield Street, 4th Floor' "
        "and 'Orillia Ontario Works Office, 250 West Street N, Unit#6'), and the OW Programs page's "
        "table of crisis centres 'located within the County of Simcoe' lists shelters in Barrie "
        "(705-728-2544) and Orillia (705-325-0686). Strongest evidence in the set. "
        "HOUSING RETENTION FUND DEPTH — all verified on the County's own dedicated HRF page "
        "2026-08-20, and THE DISABILITY HOOK IS THE ODSP-ONLY STREAM, verbatim: \"First Month's Rent "
        "(FMR) - issued only to ODSP recipients receiving basic needs.\" Documentary prerequisites, "
        "verbatim: utility arrears need 'A disconnection notice in the applicant's name' AND 'An "
        "application to LEAP must be submitted'; rental arrears need 'An N4 notice'. Also: 'Funds are "
        "issued directly to third parties (e.g., landlord, moving company)'; 'Utilities/rental "
        "arrears assistance is only issued once per address'; 'HRF does not reimburse expenses "
        "already paid'; 'Total housing costs must be sustainable compared to monthly income'; and "
        "'For non-social assistance applications, additional information will be required after the "
        "phone application is completed.' Intake is PHONE-ONLY — 705-722-3132 ext. 1833, 'Call … to "
        "complete an application over the phone' — and a caseworker calls back to decide. There is no "
        "form and no same-day answer. ⚠ QUOTE BOTH WAYS: the County's OW Programs page describes the "
        "same fund WITHOUT the ODSP restriction ('First or Last Month's Rent, Moving Expenses, "
        "Rental/Utility Arrears'). The ODSP-only limit on First Month's Rent appears ONLY on the "
        "dedicated HRF page. Carry the HRF page's wording; do not present the OW page's looser "
        "wording as the rule. DOMICILIARY CARE ASSISTANCE, verbatim today: 'Domiciliary Care "
        "Facilities are privately owned residential facilities that provide shelter, food and "
        "supervision to vulnerable seniors and persons with special needs. The County of Simcoe funds "
        "beds in approved Domiciliary Care facilities within the County in order to cover the costs "
        "of shelter and personal needs for low-income individuals who cannot live on their own but do "
        "not qualify for long term care.' Catchment: 'Contracted domiciliary care providers are "
        "located throughout Simcoe County.' ⚠ NO PER-DIEM OR RATE IS PUBLISHED ON ANY COUNTY PAGE — "
        "method: OW Programs, OW Benefits, OW Financial Assistance and Coordinated Access all "
        "full-text searched 2026-08-20, zero hits. Write no dollar figure; the rate is on the phone "
        "ledger (705-722-3132)."))
    return True


def simcoe_subsidized_housing(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    note(r, (
        "CATCHMENT CORRECTED 16 -> 18, resolving a contradiction inside this row: its own "
        "plain_language_summary already said the County runs the RGI waiting list 'for all of Simcoe "
        "County plus Barrie and Orillia' while the structured field denied it. The prose was right "
        "and the field was wrong. Evidence is inherited from the County's Municipal Partners "
        "statement (housing sits inside Social & Community Services) and corroborated by the Access "
        "to Housing page's only geographic naming — the County-funded Housing Resource Centres, "
        "'Empower Simcoe (Barrie, Orillia, Collingwood, and Midland) (705) 739-0485' and 'CONTACT "
        "Community Services (Alliston, Bradford, and South Simcoe area)'. TIMESTAMPED NEGATIVE: the "
        "Access to Housing page publishes NO service-area statement at all (full-text search of the "
        "fetched body, 2026-08-20), and the social-housing waitlist application at "
        "service.simcoe.ca/communityhousing/s is a Salesforce SPA whose served HTML contains no "
        "service-area line (fetched 200, 405,432 bytes, grepped for Barrie/Orillia/Simcoe/'service "
        "area' → zero hits). BARRIER-FREE STREAM re-verified verbatim: 'The County of Simcoe offers "
        "modified or Barrier-Free (BF) units, which are identified on housing applications. All new "
        "County-owned affordable housing builds include barrier-free units. … If you or someone you "
        "are assisting requires a modified or barrier-free unit, please contact Simcoe County Housing "
        "Corporation at 705-725-7215, then press 3.' Carry the caregiver clause 'if you OR SOMEONE "
        "YOU ARE ASSISTING' verbatim — it is one of very few places a County page addresses the "
        "caregiver directly. Underlying RGI gate, verbatim: 'at least one member in your household "
        "must be 16 years or older … You may not have assets worth more than $50,000.' Current "
        "stock: 'currently owns and operates 1,292 RGI units, and 360 affordable units, countywide.' "
        "⚠ ONE CARRIED CLAIM COULD NOT BE VERIFIED TODAY: this row says the accessible stream "
        "'requires a physician's written verification of disability plus a Housing Preference "
        "Availability Form'. The Access to Housing page says no such thing as of 2026-08-20 (method: "
        "full-text search of the fetched body; zero hits for physician / verification / Housing "
        "Preference). It says only that BF units 'are identified on housing applications' and to call "
        "and press 3. RE-SOURCE THAT REQUIREMENT OR DROP IT at the next refresh — do not leave an "
        "unsourced documentary hurdle in a row a family plans around. No wait time is published."))
    return True


def simcoe_ontario_renovates(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    note(r, (
        "CATCHMENT 16 -> 18, AND THIS IS THE ONE ROW OF THE FOUR WITH NO QUOTE OF ITS OWN — the "
        "honest position, named rather than blurred. The only service-area line anywhere in the "
        "Ontario Renovates material is in the application package: 'Property must be your sole and "
        "principal residence and located in Simcoe County' — no grain break, no mention of the "
        "separated cities. The addition INHERITS the County's department-level Municipal Partners "
        "statement. Indirect but real corroboration: council report CCW 2026-182 spends the same "
        "OPHI/COCHI Service-Manager envelope on 'Blake St., Barrie Conversion for supportive housing' "
        "($891,527) and 'Lillian Crescent, Barrie, family rapid rehousing project' ($182,610); and "
        "the OAICD provincial directory's 'Includes:' field for the Simcoe County ICDP names Barrie "
        "and Orillia — an independent body using 'Simcoe County' in exactly the inclusive sense. "
        "⚑ THE CONFIRMING CALL IS MARKED AND OUTSTANDING: County of Simcoe Housing Programs, "
        "705-725-7215 ext. 1119 / iah@simcoe.ca — 'Does Ontario Renovates serve homeowners in the "
        "cities of Barrie and Orillia, or only the 16 member municipalities?' "
        "FUNDING CONFIRMED FOR 2026-2027. Council report CCW 2026-182, meeting date 2026-06-23, "
        "extracted 2026-08-20: 'In a letter dated May 25, 2026, the Province confirmed an allocation "
        "to the County of $6,578,600 under COCHI and $1,826,100 under OPHI for the fiscal year April "
        "1, 2026 to March 31, 2027', with an OPHI table row 'Ontario Renovates | Urgent "
        "homeowner/multi-unit repairs | $250,000'. ⚠ SET A RE-VERIFY TRIGGER FOR MID-2027: the report "
        "also says 'This year's allocation is the penultimate year of a nine-year cycle of funding.' "
        "INTAKE IS PROVEN OPEN and this is the row that stops us telling a Simcoe family the wrong "
        "thing — Toronto's equivalent is dead, Simcoe's is not. Verbatim: 'Application intake for "
        "urgent home repairs and accessibility modifications is year round; however, as funding is "
        "limited, applicants may be placed on a waitlist. Applications are reviewed in the order they "
        "are received.' SAY 'OPEN WITH A WAITLIST', NOT 'OPEN'. The decisive contrast is on the same "
        "page: the Affordable Homeownership Program above it carries a live closure notice ('we are "
        "not taking further applications at this time') and Rent Supplement says 'Applications are "
        "currently closed' — the County demonstrably publishes closure notices when a programme is "
        "closed, and Ontario Renovates carries none. ⚠ TWO PAPERWORK CAVEATS: the published "
        "application package is still the 2025-2026 edition and asks for a 2024 Notice of Assessment, "
        "and the linked fact sheet is the 2023-2024 one — so the money is confirmed for 2026-27 while "
        "the paperwork on the page is a year behind. Frame it as: intake is open year-round and the "
        "package on the page is the one to use; do not tell a family the form is out of date. ⚠ And "
        "'Ontario Renovates' is ABSENT from the County's A-Z Services index (200 LOADED-OK "
        "2026-08-20) — a family browsing the index will not find it; the simcoe.ca/ontariorenovates "
        "shortcut does work and is already the action URL. Frame the funding honestly: the council "
        "report never says 'accessibility' (its budget descriptor is 'Urgent homeowner/multi-unit "
        "repairs'), so the accessibility stream is open because the County's PAGE says so, not "
        "because council funded it by name."))
    return True


def simcoe_linx_support_person(r):
    if MARK in r["notes"]:
        return False
    note(r, (
        "⚠ CATCHMENT: THE 16-MUNICIPALITY LIST UNDERSTATES THIS CARD, and it is the opposite shape "
        "from its sibling prog_simcoe_linx_plus. TIMESTAMPED NEGATIVE: no geographic restriction on "
        "the LINX Support Person Card is published as of 2026-08-20 (method: full-body read of "
        "simcoe.ca/residents/linx-transit/accessible-transit/support-persons-linx/ and of the parent "
        "accessible-transit page). What the County does say, verbatim: 'The program allows a "
        "customer's support person to travel for free on Simcoe County LINX Transit conventional or "
        "specialized services' and 'The program is open to anyone who, due to a disability, cannot "
        "travel independently on conventional or specialized transit service.' A FUNCTIONAL test, no "
        "residency test. The card rides on LINX CONVENTIONAL, which plainly serves both separated "
        "cities: the County's own route index names them as endpoints ('Route 1 - "
        "Penetanguishene/Midland to Barrie · Route 2 - Wasaga Beach to Barrie · Route 3 - Orillia to "
        "Barrie · Route 6 - Midland to Orillia') and Route 3's live fare table treats them as fare "
        "zones ('Zone1 | Barrie', 'Zone2 | Orillia', stops 'RVH, Barrie - 106' and 'Memorial Avenue "
        "at OPP, Orillia - 380'). So a rider with a valid card travels with a free support person "
        "across both cities. ⚑ WHAT STAYS OPEN, and it is not resolved by inference: whether a Barrie "
        "or Orillia RESIDENT may HOLD a card, as opposed to benefiting from one on a LINX route, is "
        "NOT published as of 2026-08-20 (method: full-body reads of the support-person page, the "
        "accessible-transit page, the routes index and the Route 3 fare table). The County elsewhere "
        "calls those residents 'outside Simcoe County's service area' for the SPECIALIZED service. On "
        "the phone ledger: LINX 1-866-893-9300 ext. 1210. CONTACT MOVED: 1-866-893-9300 ext. 1210 · "
        "fax 705-726-9832 · transit@simcoe.ca (this row's notes previously said 'call 705-735-6901' "
        "and a sibling row said ext. 1353; the support-person page publishes ext. 1210 today)."))
    return True


def simcoe_linx_plus(r):
    if MARK in r["notes"]:
        return False
    note(r, (
        "⛔ CATCHMENT CONFIRMED CORRECT — DO NOT ADD BARRIE OR ORILLIA. The suspicion that this row "
        "under-claimed its catchment is REFUTED by the County's own words, under its own "
        "'CROSS-BOUNDARY TRAVEL' heading, 200 LOADED-OK 2026-08-20: 'Note: Residents of the City of "
        "Barrie and City of Orillia are considered outside Simcoe County's service area, and must "
        "complete a cross-boundary application to use LINX Specialized Transit services.' Scope rule, "
        "twice over: 'LINX PLUS+ service currently operates within 1 kilometer of our existing "
        "routes' and 'We provide door-to-door service only within 1 kilometre of our LINX "
        "Conventional Transit routes.' ⚠ BUT 'OUTSIDE THE SERVICE AREA' IS NOT 'CANNOT USE IT', and "
        "the difference is a route a Barrie or Orillia family can get nowhere else. Verbatim: 'If "
        "you're already registered with a specialized transit service in your home municipality, such "
        "as: Barrie (BACTS) · Orillia (OWLS) · TTC Wheel-Trans · YRT Mobility Plus · Peel TransHelp — "
        "You are automatically eligible for equivalent specialized transit services when visiting "
        "other regions in the Greater Toronto and Hamilton Area (GTHA)'; 'GTHA specialized transit "
        "providers have a mutual agreement to recognize each other's eligibility determinations. "
        "There is no need to reapply or undergo a separate assessment when travelling between service "
        "areas'; 'Contact your home transit agency (e.g., BACTS, OWLS). Request that a cross-boundary "
        "application be submitted to Simcoe County LINX Specialized Transit… Please allow at least "
        "one week's notice.' NAMED TRANSFER HUBS: Barrie — 'Royal Victoria Hospital - 201 Georgian "
        "Dr. (Main Entrance)', 'Allandale GO Station - 24 Essa Rd.'; Orillia — 'West Orillia Sports "
        "Complex (Rotary Place Arena) - 100 University Ave.', 'Georgian College - 825 Memorial Ave.', "
        "'Lakehead University - 500 University Ave.'; York — 'Bradford GO Station - 251 Holland St. "
        "E'. OPERATIONAL RULES not previously carried: no-show fee $5.00, late-cancellation $3.00, 'A "
        "LINX Smartcard cannot be used to pay the no show/late cancellation fee', 'A maximum of four "
        "No Shows and/or late cancellations in one calendar month… will result in a five-day "
        "suspension of service', ride time 'up to 80 minutes', ramp capacity 600 lbs, and the "
        "disqualifier 'LINX PLUS+ is not an attendant care service.' ⚠ DEVICE-LIMIT DIVERGENCE IS "
        "REAL AND MATERIAL: LINX PLUS+ 600 lbs vs Barrie Specialized Transit 800 lbs (both confirmed "
        "in live bodies 2026-08-20). A family whose combined passenger-plus-device weight falls "
        "between the two figures can use Barrie's service and not the County's. NOTE the County's own "
        "LINX fares URL (…/linx-transit/fares/) serves a 137 KB SOFT-404 — per-route fare tables are "
        "the real source."))
    return True


def innisfil_fair(r):
    if MARK in r["notes"]:
        return False
    new_url = ("https://www.innisfil.ca/community-recreation/recreation-wellness-programs/"
               "registered-programs/fee-assistance-program")
    for col in ("overview_url", "eligibility_url", "apply_url", "contact_url"):
        r[col] = new_url
    r["action_url"] = new_url
    note(r, (
        "⚠ URL REPOINTED ×4 (plus action_url). The carried .aspx path 301-redirects TWICE and lands "
        "on /resident-services/permits-applications-licences/recreation-fee-assistance-program, which "
        "is a STUB carrying only a title and a link onward — a user following our old link reached a "
        "page that answered nothing. The content page, with the 25%, the $200, the residency test, "
        "the deadline and the proof list, is the URL now stored. VALUES RE-VERIFIED AND CORRECT, "
        "verbatim 2026-08-20: 'Successful applicants may receive a discount of up to 25% toward Town "
        "program registration fees, with a total of $200 per year, per participant' and 'Applicants "
        "must be a resident of Innisfil to apply for the F.A.I.R. program. We strive to make our "
        "recreation programs accessible to all, and we do not turn down any applicants due to an "
        "inability to pay.' NEWLY AVAILABLE: 'Please ensure your application is submitted to the Town "
        "at least two weeks before the beginning of your activity or program' and 'our staff will "
        "contact you with a response within approximately 10 business days.' Nearest disability "
        "adjacency, in the accepted-proofs list: 'Letter from a supporting agency, such as a respite "
        "worker, social services, etc.' — an accepted PROOF, not an eligibility route; do not upgrade "
        "it into one. ⚑ AND THE NAME COLLISION HIDES A REAL LINK: approval for the Town's FAIR "
        "TRANSIT programme (prog_innisfil_fair_transit — a different department) AUTO-APPROVES "
        "F.A.I.R. by one tick-box on that form, with no second application. See "
        "int_innisfil_fair_transit_auto_approves_rec. Without it we would send a qualifying family "
        "through a form they do not need to file."))
    return True


def tiny_affordable_rec(r):
    if MARK in r["notes"]:
        return False
    for col in ("overview_url", "amount_url", "eligibility_url", "apply_url", "contact_url",
                "action_url"):
        if r[col]:
            r[col] = r[col].replace("/programs-registration/", "/programs-and-registration/")
    note(r, (
        "URL REPOINTED: the carried /recreation-community/programs-registration/… path "
        "301-redirects to /recreation-community/programs-AND-registration/…. Values re-verified "
        "verbatim 2026-08-20 and CORRECT — 'There is a maximum funding allocation of $500 per family "
        "per year', with the tier table 100% / 75% / 50% / 25% of the registration fee for the 1st / "
        "2nd / 3rd / 4th registrant, one activity each. GENUINELY NEW AND CAREGIVER-RELEVANT — THE "
        "FEE-DEFERRAL LIMB, which is operationally different from a discount because it lets a "
        "family hold a spot before the money is available: 'Through the Affordable Recreation "
        "Program, you can delay payment of registration fees until three weeks before your program "
        "starts. If financial assistance would help, apply for a subsidy anytime before the "
        "application deadline (at least 2 weeks before payments are due).' Also new: 'Application "
        "Deadline: Apply for funding at least 2 weeks before your program's start date to be "
        "eligible for funding' and 'Note: The credit must be used before December 31 of the current "
        "year.' Route: Play Portal account → register → complete the We Are The Villagers application "
        "from the confirmation email → the credit lands on the Play Portal account. No disability "
        "eligibility prose on the page."))
    return True


def collingwood_affordable_rec(r):
    if MARK in r["notes"]:
        return False
    new_url = "https://www.collingwood.ca/recreation"
    for col in ("overview_url", "eligibility_url", "apply_url", "contact_url"):
        r[col] = new_url
    r["typical_annual_value_high"] = "250"
    if r["confidence"] == "medium":
        r["confidence"] = "high"
    note(r, (
        "⚑ VALUE CORRECTED — THIS ROW CONFLATED TWO LIMBS INTO ONE AND WOULD HAVE BEEN WRONG ABOUT "
        "BOTH THE RATE AND THE PAYEE. The two policy PDFs were loaded and text-extracted for the "
        "first time on 2026-08-20 and they say, verbatim: '100% subsidization to a maximum of $150.00 "
        "per individual during a 12-month period for programs delivered by the Parks, Recreation & "
        "Culture Department (ex. swimming lesson, camps, skating) shared in the form of credits "
        "through our online registration platform, PerfectMind' AND, separately, '50% subsidy to a "
        "maximum of $100.00 per individual during a 12-month period to offset costs for registration "
        "fees for community recreation or minor sports that use Town of Collingwood Recreation "
        "facilities (ex. hockey, curling, baseball, soccer, swimming, rugby, tennis, pickle ball, "
        "lawn bowling) SHARED DIRECTLY WITH THE CLUB OR ORGANIZATION delivering the program.' MINOR "
        "SPORT IS NOT COVERED BY THE 100%/$150 CREDIT — it is a separate 50% limb capped at $100 and "
        "paid to the CLUB, not to the family. A family told '100% up to $150 covers hockey' is wrong "
        "twice over. True ceiling across both limbs: $250 per individual per 12 months, plus a '12 "
        "Month Pass to Centennial Aquatic Centre and/or Public Skating Pass' this row did not carry "
        "at all. typical_annual_value_high raised 150 -> 250. URL REPOINTED from the site root to "
        "collingwood.ca/recreation, which carries the programme block verbatim. NEWLY CAPTURED "
        "MECHANICS: 'Primary applicant must be at least 18 years'; decision 'within 7-10 days'; 'You "
        "must reapply every 12 months and can begin your application process 30 days prior to the end "
        "of the current enrolment period'; 'Each member of your family is allocated a specific amount "
        "which cannot be transferred to other family members'; and the sequencing rule a family will "
        "otherwise get wrong — 'Applications must be received and approved PRIOR TO program "
        "registration.' ⚠ DISABILITY HOOK SETTLED NEGATIVELY BUT USEFULLY: no disability eligibility "
        "prose exists in either PDF or on the web page (method: full text extraction of both PDFs, "
        "3pp + 2pp, and a full-body read of the page, 2026-08-20). The only disability-adjacent "
        "string is in the list of agencies that can verify financial need, which includes 'Breaking "
        "Down Barriers' (Collingwood's independent-living agency) and 'Children's Treatment Network' "
        "— that is a ROUTING fact (a family already connected there can have their form signed "
        "there), NOT an eligibility route. Do not promote it to a disability gate. Confidence lifted "
        "off medium: the URL is stable and the values are sourced."))
    return True


def oro_medonte_rec_assist(r):
    if MARK in r["notes"]:
        return False
    if r["confidence"] == "medium":
        r["confidence"] = "high"
    note(r, (
        "CONFIRMATION, NOT A CORRECTION — recorded because the feared failure moment does not exist "
        "in our data. The Township states the delivery-agent arrangement twice, verbatim 2026-08-20: "
        "'The Township of Oro-Medonte, in partnership with We Are The Villagers, is committed to "
        "making recreation accessible to all residents'; 'Program Overview: We Are The Villagers will "
        "manage and distribute the recreation fee assistance funds on behalf of the Township'; 'How "
        "to Apply — Residents can apply directly through the We Are The Villagers website.' This "
        "row's apply_url already points at We Are The Villagers and its mechanics already describe "
        "the partner-administered flow, so no family is being sent to the Township. Requirements "
        "confirmed verbatim: 'Proof of residency in Oro-Medonte · Identification for each household "
        "member applying · Documentation of household income or financial need'. Confidence lifted "
        "off medium on the strength of the twice-stated arrangement. ⚠ DOLLAR FIGURE STILL NOT "
        "PUBLISHED — timestamped negative: no subsidy amount, cap or percentage appears on the "
        "Township pages as of 2026-08-20 (method: full-body read of the fee-assistance page and the "
        "recreational-programs page). This row correctly carries no amount; KEEP IT THAT WAY. No "
        "disability eligibility prose on the page. Township admin 705-487-2171."))
    return True


PROGRAM_EDITS = {
    "prog_tiny_affordable_rec": tiny_affordable_rec,
    "prog_collingwood_affordable_rec": collingwood_affordable_rec,
    "prog_oro_medonte_rec_assist": oro_medonte_rec_assist,
    "prog_simcoe_discretionary_benefits": simcoe_discretionary_benefits,
    "prog_simcoe_subsidized_housing": simcoe_subsidized_housing,
    "prog_simcoe_ontario_renovates": simcoe_ontario_renovates,
    "prog_simcoe_linx_support_person": simcoe_linx_support_person,
    "prog_simcoe_linx_plus": simcoe_linx_plus,
    "prog_innisfil_fair": innisfil_fair,
}


# ══════════════════════════ local_resources.csv ══════════════════════════

def county_simcoe_social(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    for pid in ("prog_simcoe_extended_health_benefits",):
        if pid not in r["administers_programs"]:
            r["administers_programs"] += ("|" if r["administers_programs"] else "") + pid
    note(r, (
        "CATCHMENT CORRECTED 16 -> 18 — the strongest of the four County rows, and it resolves a "
        "contradiction inside this row: service_system_region already read 'County of Simcoe (incl. "
        "Barrie & Orillia for social services)' while serves_municipalities denied it. The County's "
        "own Municipal Partners page, 200 LOADED-OK 2026-08-20: 'The County of Simcoe is composed of "
        "16 member municipalities and, as an upper tier municipality, provides a wide-range of "
        "crucial public services to County residents in addition to providing paramedic and social "
        "and community services to the separated cities of Barrie and Orillia.' The County repeats it "
        "as standing boilerplate at the foot of its own news releases. THE DEFECT IN ONE SENTENCE: "
        "the field matched the 16-member list character-for-character, so it was not wrong as a "
        "MEMBER LIST — it was wrong as a SERVICE AREA, and we stored the one where the other was "
        "needed. County OW offices are physically inside both cities (Barrie 136 Bayfield Street 4th "
        "Floor; Orillia 250 West Street N Unit#6); further offices in Alliston, Bradford, "
        "Collingwood, Midland, and Angus by appointment. ⚠ TIMESTAMPED NEGATIVE: simcoe.ca publishes "
        "NO Housing Services Act 'Service Manager' designation statement that could be found (method: "
        "simcoe.ca/?s=\"Service Manager\" returns only asset-management and HIFIS documents, "
        "2026-08-20). The CHILD-CARE equivalent IS published — 'The County of Simcoe is the "
        "designated Child Care Service System Manager (CMSM) responsible for planning and managing "
        "the early years services at the local level' — but it states no geography. CHILD CARE FEE "
        "SUBSIDY, the disability door, verbatim from simcoe.ca/childcare/: parents/guardians qualify "
        "by 'working · attending school · fulfilling a participation agreement with Ontario Works or "
        "IN NEED OF DEVELOPMENTAL PROGRAMMING FOR A CHILD WITH SPECIAL NEEDS · in receipt of Ontario "
        "Works Temporary Care Assistance · Children's Aid Society Referrals', with a matching form "
        "'Recognized Need for Child Care Fee Subsidy - Early Intervention'. ⚠ INTAKE IS GATED RIGHT "
        "NOW and the row must stay true before and after it opens: 'Fee Subsidy Waitlist Opening "
        "Soon. The County of Simcoe will soon be opening a limited number of fee subsidy applications "
        "for families who meet specific eligibility criteria… a member of our team will be reaching "
        "out to applicants on the waiting list directly.' No date is published. Phrase it as: the "
        "County runs a waiting list, applications open in limited batches, and the County contacts "
        "people already on the list. Also: 'applicants… should have their childcare arrangement in "
        "place prior to scheduling an appointment', and priority ranking is by income level. "
        "Contact: Sharon Barnes, Program Supervisor, 705-722-3132 ext. 1144, sharon.barnes@simcoe.ca; "
        "general 705-722-3132 or 905-729-4514, press 2. ⚠ COHB IS UNSETTLED AND STAYS UNSETTLED: the "
        "County's Access to Housing page says the Canada-Ontario Housing Benefit is closed to new "
        "applications and describes 'Year 5' / October 2024, while council report CCW 2026-182 dated "
        "2026-06-23 records a Year-7 allocation of $1,345,000 for 160 households, a Take-Up Plan "
        "filed 2026-06-10, and 'over 823 households that are in receipt of the COHB benefit'. Both "
        "are true and neither is the whole answer. The phrasing that is true today and after the page "
        "is refreshed: the County does not run an open COHB application, but the money is not gone — "
        "it is directed to households experiencing or at risk of homelessness and other priority "
        "households identified through County housing and homelessness services, so the route in is a "
        "County worker, not a form. If you already receive COHB, the Ontario Ministry of Finance "
        "handles it: 1-888-544-5101, TTY 1-800-263-7776. NEVER answer 'closed' alone — that tells a "
        "family the door is bricked up when it is staffed. Settling call on the ledger: 705-725-7215."))
    return True


def oh_athome_nsm(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    note(r, (
        "CATCHMENT CORRECTED 13 -> 15. This row was headquartered in a city it did not claim to serve "
        "— its own address field is 15 Sperling Drive, Suite 100, BARRIE. The body's own postal-code "
        "region lookup (the API behind ontariohealthathome.ca/find-my-local-office/, which is JS-only "
        "on the page and was queried directly) returns NORTH SIMCOE MUSKOKA for the Barrie (L4M, L4N) "
        "and Orillia (L3V) forward sortation areas; 21 postal codes were tested. ⛔ DO NOT ADD "
        "Bradford West Gwillimbury, New Tecumseth or Adjala-Tosorontio — they are CENTRAL, not North "
        "Simcoe Muskoka, and that boundary is the reason this row exists. One noisy data point "
        "deliberately not written as a correction: L9R 1V1 (Alliston) returned Central West while "
        "four other L9R codes returned Central; one disagreeing LDU against four is a boundary "
        "artefact, and New Tecumseth stays Central. ⚠ ATTRIBUTION CORRECTED: the memorable 'north of "
        "Highway 89' phrasing is the CANADIAN RED CROSS's, from a 211 record, not Ontario Health "
        "atHome's. Zero hits for 'Highway 89' across five OH atHome / nsmhealthline sources "
        "(2026-08-20). The BOUNDARY stands on the body's own postal-code API; the PHRASING must be "
        "attributed to the Red Cross. ⚑ THE THERAPY CARVE-OUT — THE MOST CONSEQUENTIAL CORRECTION IN "
        "THIS AREA. This row's summary says it arranges 'therapies, school-based services'. Read by a "
        "parent asking who provides school OT, that sends them to the wrong door. Verbatim from the "
        "School Support Services page 2026-08-20: 'Please note: Therapy services are not offered "
        "through Ontario Health atHome. If you are looking for school-based therapy services in "
        "public schools, you can find the information through the provincial Children's Treatment "
        "Centres.' In PUBLIC schools the service list is only Nursing · Diet and nutrition counseling "
        "· Information and referral services · Coordination of services. OT, PT and SLP appear ONLY "
        "under Private School and Home Schooling. SO: Ontario Health atHome for school NURSING and "
        "COORDINATION in public schools; CTNSY / Children's Treatment Network (1-866-377-0286) for "
        "school-based THERAPY. Eligibility, identical across public and private, verbatim: 'Has a "
        "valid Ontario health card · Is registered as a student at a school as defined under the "
        "Education Act · Would experience a significant disruption in school attendance, instruction "
        "or participation without the support of this program.' Home schooling swaps the third for a "
        "'letter of satisfactory instruction'. Rationing rule: 'These supports are provided on a "
        "priority-needs basis and children with complex needs requiring assistance in order to safely "
        "attend school are the top priority.' ROUTE: 'A referral from the student's school principal "
        "or special education representative is required' for public and private school; HOME "
        "SCHOOLING SELF-REFERRAL 1-833-515-1234. Office: 705-721-8010, toll-free 1-888-721-2222, "
        "NSM.Patient.Relations@ontariohealthathome.ca. FRENCH-LANGUAGE RIGHT, and it is unqualified: "
        "Ontario Health atHome is designated under the French Language Services Act at O. Reg. 398/93 "
        "para. 158 — a BARE entry with no 'in respect of' limiter, unlike paras. 157 and 159 either "
        "side of it. You can request home and community care in French anywhere in Ontario. That is a "
        "service-language right, not an eligibility rule."))
    return True


def ctn_simcoe_york(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    for pid in ("prog_ctn_equipment_loan", "prog_ctn_family_fund"):
        if pid not in r["administers_programs"]:
            r["administers_programs"] += ("|" if r["administers_programs"] else "") + pid
    note(r, (
        "CATCHMENT +Barrie|Orillia — settled by named SITES, not by inference: 'Barrie Site - The "
        "Common Roof, 165 Ferris Lane, Barrie' and 'Orillia Site - The Common Roof, 169 Front Street "
        "South, Orillia', 2 of 10 sites. ⚑ AND CTN'S OWN CATCHMENT IS WIDER THAN WE CARRY: 'primarily "
        "in York Region and Simcoe County, as well as Central and West Toronto, Dufferin, Halton, "
        "Peel, Waterloo and Wellington'. FLAGGED, NOT SILENTLY WIDENED — that is a cross-area change "
        "and belongs to whichever session owns those areas. ⚑ S140 REVERSED: THE REGISTER HAD "
        "SELF-REFERRAL BACKWARDS. CTNSY's own Augmentative Communication Consultation Service page "
        "(recorded as unfetched, but 200 LOADED-OK 2026-08-20) says, verbatim: 'Kids and youth can be "
        "referred by the Child and Family Team SLP (preschool speech and language program SLP, a "
        "school board SLP or a private SLP). … IF THERE IS NO SLP INVOLVED WITH THE CHILD, FAMILIES "
        "CAN ACCESS ACCS BY CONTACTING CTN INTAKE SERVICES AT 1-866-377-0286.' The normal route is an "
        "SLP referral; a family with no SLP calls CTN Intake themselves. DO NOT tell them they need a "
        "professional first. ADP DESIGNATION, first-party: 'As an Assistive Devices Program (ADP) "
        "accredited General Level One AAC Clinic, CTN's ACCS prescribes high technology communication "
        "systems for eligible kids and youth, who are unable to communicate effectively through "
        "speech.' ⚠ NARROW THE CLAIM: the source proving this is an AAC-ONLY document, so CTNSY is "
        "the ADP-designated clinic in Simcoe for AAC — not 'any device class'. ACCS ELIGIBILITY, "
        "verbatim and far richer than previously carried: 'Are up to the age of 19 years · Live in "
        "Simcoe County or York Region · Have a primary need for use of an AAC system at home along "
        "with other settings such as preschool, school, and community · Are direct accessors (able to "
        "point directly to items) · Are intentional symbolic communicators (use symbols to represent "
        "people, places or things) with picture discrimination · Use both core and fringe vocabulary "
        "· Have more than one communication function beyond requesting · Have receptive language "
        "significantly better than expressive language.' ⚠ THE REFERRAL FORK CTNSY PUBLISHES ITSELF: "
        "'For kids and youth who use indirect or alternate access methods (unable to point directly "
        "to items), Holland Bloorview Kids Rehabilitation Hospital's Communication and Writing Aids "
        "Service (CWAS) provides specialty AAC consultation and support' — and CWAS lists Simcoe in "
        "its own area. TWO AAC DOORS FOR A SIMCOE FAMILY, split by how the child accesses the device. "
        "COST: attribute to ADP, not to the clinic — ADP pays 75% of the approved price, and OW, ODSP "
        "and ACSD recipients may receive up to 100% for some devices. Simcoe Resource Centre, 165 "
        "Ferris Lane, Barrie ON L4M 2Y1 · 1-877-719-4795 x2222 · fax 705-719-2405 · referrals via CTN "
        "Access 1-866-377-0286 · online referral form."))
    return True


def ysan(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    if not r["phone"]:
        r["phone"] = "1-866-377-0286"
    if not r["intake_url"]:
        r["intake_url"] = "https://ysanetwork.ca/contact-us/"
    note(r, (
        "REFRESH FLAG RESOLVED — YSAN is operating and it publishes a contact; the '© 2022' footer is "
        "a theme string, not a content date. Verbatim from ysanetwork.ca/contact-us/ 2026-08-20: "
        "'Looking to register for a program? Contact the intake team through email at "
        "OAPintake@ctnsy.ca, call us at 1-866-377-0286 ext. 200, or Fill out the form.' The PHONE "
        "FIELD WAS EMPTY and is now filled (extension 200). Catchment settled inclusively: 'Services "
        "through YSAN are available to families in York Region and Simcoe County who have a child "
        "with a diagnosis of Autism Spectrum Disorder (ASD) and are registered in the Ontario Autism "
        "Program (OAP).' ⚠ ONE CLAUSE PREVENTS A WASTED CALL, verbatim: 'Please note that the network "
        "connects families to services through our providers and does not deliver services "
        "directly.' ⚑ THE ENTRY TO SCHOOL GATE THAT DECIDES EVERYTHING, and ontario.ca omits it: "
        "'The ETS program is available at no cost to families registered in the Ontario Autism "
        "Program (OAP) AND WHO HAVE RECEIVED AN INVITATION FROM THE MINISTRY OF CHILDREN, COMMUNITY "
        "AND SOCIAL SERVICES TO PARTICIPATE. … If you have received your invitation to register … you "
        "can register by phone at 1-866-377-0286 ext. 200.' A FAMILY CANNOT APPLY FOR ENTRY TO "
        "SCHOOL; THEY MUST BE INVITED. Shipping the ministry's three criteria alone would tell a "
        "parent they qualify for something they cannot ask for. DELIVERY PARTNERS, named verbatim on "
        "the ministry's own ETS table: 'York Simcoe Autism Network (YSAN) · Partnered with: Kinark "
        "Child and Family Services, Children's Treatment Network, CLH Developmental Support Services, "
        "Empower Simcoe, Kerry's Place Autism Services, Mackenzie Health.' YSAN's caregiver-mediated "
        "streams are PRT and PLAY Project; On Solid Ground Inc. (89 Edgehill Drive, Barrie, "
        "705-984-4441, info@osgbehaviour.ca) delivers Project ImPACT for York and Simcoe — a mixed "
        "public/private clinic, so say clearly that the ministry-funded no-fee part is Project ImPACT "
        "under CMEY and access is via AccessOAP and the CMEY selection process, not by walking in."))
    return True


def empower_simcoe(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    for pid in ("prog_empower_family_relief", "prog_icdp"):
        if pid not in r["administers_programs"]:
            r["administers_programs"] += ("|" if r["administers_programs"] else "") + pid
    note(r, (
        "CATCHMENT +Barrie|Orillia at the ORGANISATION level, verbatim: 'Empower Simcoe has 2 day "
        "service sites, 40 Fraser Court in Barrie and [an Orillia site]', and 'Group Living and "
        "Supported Independent Living supports are located in both the cities of Orillia and Barrie "
        "as well as in surrounding areas.' ⚠ WIDENING THE ORG ROW MUST NOT IMPLY COUNTY-WIDE ACCESS "
        "TO ITS PROGRAMMES — three programmes, three different footprints, on one page: Family "
        "Support Program is 'Barrie, Bradford, Innisfil, Angus, and Base Borden' ONLY; Family Relief "
        "is a metes-and-bounds box (see prog_empower_family_relief); Family Home Program children "
        "must 'reside in Simcoe County'. ⚑ A LIVE PAGE ROUTING FAMILIES TO A DEAD DESTINATION. "
        "Empower's Family Services page still instructs, verbatim: 'Respite Information and Options: "
        "Visit supportyourway.ca to connect with a screened respite provider (Community Helper for "
        "Active Participation).' Measured 2026-08-20T12:57:33Z: https://supportyourway.ca FAILS THE "
        "TLS HANDSHAKE (so a family typing it as published gets an error page — every modern browser "
        "tries https first); http 302s to respiteservices.com, which says 'effective April 1, 2025, "
        "this site no longer operational. The Geneva Centre in Toronto, which has hosted the site "
        "since its launch, has made the difficult decision to end their role as owner and host of "
        "this site. Please contact your local host agency…' NEVER STORE supportyourway.ca AS A URL. "
        "⚠ AND THE SUCCESSOR PREMISE WAS HALF RIGHT: the closure notice's own host list names TWO "
        "Simcoe agencies, not one — 'Community Simcoe — Host Agency Empower Simcoe · Catulpa "
        "Community Support Services', with familyreliefadmin@empowersimcoe.ca and "
        "catulparespite@catulpa.on.ca. Empower holds the Barrie-Innisfil-Base Borden box; Catulpa "
        "holds Orillia, Midland, Collingwood and Alliston 'and surrounding areas'. They are "
        "complementary and NEITHER covers the whole county; if a family is near the edge, call either "
        "and ask. Do NOT claim a province-wide replacement exists — Catulpa's published position is "
        "that 'alternative solutions are being explored'. ADULT ACCESS IS VIA DEVELOPMENTAL SERVICES "
        "ONTARIO, 1-855-277-2121, not via Empower. Scale, verbatim: 'Empower Simcoe provides support "
        "to 165 adults across 36 locations in Barrie and Orillia, offering round-the-clock staff "
        "assistance' — the 2024 'closing group homes' headline describes two homes inside a housing "
        "strategy, not the end of a residential service. Five accommodation streams named: Supported "
        "Living · Supported Independent Living · Clinical Services (treatment homes for complex "
        "disabilities) · Retirement Living · RESIDENTIAL RESPITE (fee-for-service, fees due after "
        "booking and before the stay; Respite Coordinator 705-726-9082 ext. 2259; the rate is NOT "
        "published and is on the phone ledger). ICDP: the OAICD provincial directory names 'Sponsoring "
        "Agency: Empower Simcoe' for the Simcoe County Infant and Child Development Program — 39 "
        "Fraser Court, Barrie L4N 5J5, 705-726-9082 ext. 2281, Manager Michele Kapteyn ext. 2377, "
        "Supervisor Corrie Patton ext. 2292; in practice the front door is the SmartStart Hub, "
        "1-866-377-0286. The sentence that matters to a worried parent, from ontario.ca: 'No medical "
        "diagnosis is required.' PURCHASED SERVICES: 'people supported can access valuable learning "
        "and recreational opportunities with the direct funding they receive, which can include "
        "either the Ministry of Community and Social Services (Passport) or the Ministry of Child and "
        "Youth Services (Special Services At Home)' — that sentence is the answer to 'what can I "
        "spend Passport money on'. ⚠ PRICES ARE GONE from that catalogue (zero dollar amounts on the "
        "live page, 2026-08-20) — the previously-circulated figures were third-party and must not be "
        "carried. ⚠ ORILLIA STREET ADDRESS OMITTED: the same page gives '35 West Street' and '4 King "
        "Street' two paragraphs apart. Say there is an Orillia day site and give the phone, "
        "705-327-5391. Barrie 39/40 Fraser Court, 705-726-9082. Currency: posts to 2026-08-12; the "
        "site 403s every robot fetch behind Cloudflare — a block, not a death; r.jina.ai no longer "
        "clears the HTML page, only the WP REST API."))
    return True


def catulpa_passport(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    if "prog_catulpa_childrens_respite" not in r["administers_programs"]:
        r["administers_programs"] += "|prog_catulpa_childrens_respite"
    note(r, (
        "CATCHMENT +Barrie|Orillia FOR THE PASSPORT ROW ONLY. Verbatim: 'Passport Program support "
        "through Catulpa … is available to Simcoe County adults (18 years of age and older) who have "
        "been successfully referred through Developmental Services Ontario (DSO), Central East "
        "Region', and the office list 'Offices are located in Midland, Collingwood, Orillia, Barrie, "
        "and Alliston/Bradford.' ⚠ DO NOT PROPAGATE THIS WIDENING TO CATULPA'S RESPITE OR FAMILY "
        "RESOURCE PROGRAMMES — their service areas are narrower and name Orillia but NOT Barrie "
        "('families residing in Orillia, Midland, Collingwood, Alliston, and surrounding areas'). "
        "See prog_catulpa_childrens_respite. NEW OPERATIONAL DEADLINE on Catulpa's Passport page: "
        "'All claims up to and including March 31, 2026 must be submitted by March 31, 2027!' OTHER "
        "CATULPA STREAMS, all verified 2026-08-20 on pages republished 2026-08-19: FAMILY RESOURCE "
        "PROGRAM — 'The child/youth must have an intellectual disability … Eligibility is based on a "
        "psychological assessment with a full-scale IQ of 70 or below · Provides service from "
        "school-age children and youth (up to 18 years of age)', and it 'Administers enhanced respite "
        "funding for children/youth who qualify'. BRIEF RESOURCE SERVICE — 'BRS can support families "
        "who have one to two goals, and are short term … to access funding, camps, respite and other "
        "services … usually one to three sessions with a Family Resource Worker'; the right answer "
        "for a family stuck on one or two things rather than needing case management. ADULT "
        "PROTECTIVE SERVICE WORKER PROGRAM — 'Adults (18 years of age and older) who have a "
        "developmental disability, are living independently or have an immediate goal to live "
        "independently and have been deemed eligible by Developmental Services of Ontario may be "
        "referred'; free; referral via DSO 1-855-277-2121, and 'An individual, family, or support "
        "person working with the individual (with consent) may contact DSO'. APSW RESOURCE DAYS — "
        "once a month in Barrie, Alliston, Collingwood, Orillia and Midland, BY APPOINTMENT ONLY, and "
        "the unusual clause is real: open to people 'deemed eligible by Developmental Services "
        "Ontario OR HAVE FORMERLY RECEIVED SERVICE from the Adult Protective Service Worker Program', "
        "with 'Adults (18 years of age and older), family members, and allies … welcome to attend'. "
        "(705) 733-3227 · toll-free 1-877-803-3227 · 165 Ferris Lane, Barrie ON L4M 2Y1. Note "
        "catulpa.on.ca/contact-us is a 404."))
    return True


def simcoe_legal_clinic(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    note(r, (
        "CATCHMENT +Barrie|Orillia — THE STRONGEST OF THE TEN REGIONAL-BODY FIXES, because omitting "
        "Orillia excluded the city the clinic is HEADQUARTERED IN. Verbatim 2026-08-20: 'The Clinic "
        "has been proud to serve the counties of Simcoe and Haliburton and the City of Kawartha Lakes "
        "for over 43 years'; 'Main Office: 71 Colborne St. E., Orillia, ON L3V 6J6'; and 'BARRIE - "
        "Every Monday → Drop-in from 2pm to 4 pm, 80 Bradford Street, Suite WW18'. A named "
        "Barrie drop-in with published hours. © 2026 on the live site; /about-us/ 301s to "
        "/about-us/about-the-clinic/."))
    return True


def cnsc_central_east(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    note(r, (
        "CATCHMENT +Barrie|Orillia on inclusive language, verbatim: 'Central East Region covers the "
        "districts of Durham, Haliburton, Kawartha and Pine Ridge, Northumberland, Peterborough, "
        "Simcoe and York. Accountability Agency: CLH Developmental Support Services.' THE TWO FORMAL "
        "FUNCTIONS, verbatim, and being able to name the second one is high-stakes: (1) 'Complex "
        "Support Coordination and Health Care Facilitation: … direct case management support for "
        "adults with developmental disabilities who have high-support and complex care needs that "
        "exceed the available transitional supports and services, and/or require coordination with "
        "inter-ministry service providers / partners'; (2) 'Dual Diagnosis Justice Case Management: "
        "Cross-sector coordination support to DIVERT PEOPLE WITH A DEVELOPMENTAL DISABILITY OR DUAL "
        "DIAGNOSIS IN CONFLICT WITH THE LAW, where appropriate, through securing appropriate services "
        "or treatment IN PLACE OF the usual criminal justice proceedings of trial and/or "
        "incarceration.' Mandate gate: 'adults with developmental disabilities with high supports and "
        "complex care needs, or who require appropriate diversion from the Justice System.' ROUTE: "
        "'All our services are provided based on a referral from Developmental Services Ontario "
        "(DSO).' ⚠ CURRENCY IS WEAK AND IS RECORDED AS SUCH: no date appears anywhere on the mandate "
        "page and the newest dated artefact on the entire site is a nav item reading 'Annual Report "
        "2020-21' (full-text search 2026-08-20). The row's live anchor is the DSO referral route, "
        "which is independently current. RE-VERIFY AT THE NEXT REFRESH. /about-us/ 301s to "
        "/about-us-2/."))
    return True


def kinark_central_east(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    note(r, (
        "CATCHMENT +Barrie|Orillia on inclusive language, verbatim: \"Kinark's Crisis Services across "
        "Durham, Northumberland and Simcoe County\". AND A SIMCOE-SPECIFIC CRISIS LINE THIS ROW DID "
        "NOT CARRY, verbatim: 'Simcoe County Child and Youth Crisis Services at 1-844-417-1945' "
        "(Monday to Friday 9 a.m. - 9 p.m., Saturday and Sunday 9 a.m. - 5 p.m.). CYMH intake "
        "1-888-454-6275. Also runs a 'Simcoe/Muskoka Supervised Access' service. ⚠ The Barrie street "
        "address is STILL unpublished — kinark.on.ca/locations/ and /about-us/locations/ both 404 as "
        "of 2026-08-20; the existing flag on this row stands."))
    return True


def rvh_childrens(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    note(r, (
        "CATCHMENT +Barrie|Orillia — RVH IS IN BARRIE, and its satellites include 'Orillia - The "
        "Orillia Common Roof, 169 Front St. S., Orillia, ON, L3V 4S8', 'Midland - One Roof, 230 "
        "Aberdeen Blvd.' and 'Innisfil - Rizzardo Health & Wellness Centre, 7325 Yonge Street, Suite "
        "1600'. PROGRAMME LIST verbatim: 'Preschool Speech and Language · Occupational Therapy · "
        "Infant Hearing · Blind-Low Vision · Feeding Clinic · Neonatal Follow Up Clinic'. THE CLAUSE "
        "A WORRIED PARENT NEEDS, verbatim, and the operative words are 'or suspected of': 'Blind-Low "
        "Vision Program — This program supports infants and preschool children who are diagnosed "
        "with, OR SUSPECTED OF HAVING blindness or low vision.' A family need not wait for a "
        "confirmed diagnosis. COST verbatim, worth carrying with its funders because it explains why: "
        "'Our services are free and funded through the County of Simcoe, Ministry of Education, "
        "Children's Treatment Network, Ministry of Children and Youth Services, Ministry of Community "
        "and Social Services, Ministry of Health and Long-Term Care.' (Note that sentence names two "
        "ministries abolished in 2018-19 — it is the County's current publication but its text is "
        "old.) ⚠ OCCUPATIONAL THERAPY PUBLISHES NO ELIGIBILITY — leave it as a name with a phone "
        "number, not a gate. ⚠ INFANT HEARING'S CATCHMENT IS WIDER THAN THE COUNTY: the County names "
        "it the 'Simcoe Muskoka Parry Sound Infant Hearing Programs', so a Simcoe-scoped answer "
        "understates it. 705-739-5696 / 1-800-675-1979. FRENCH: the County's own French parent guide "
        "says of Simcoe early intervention 'Des services en français sont disponibles', with the "
        "honest limit 'Certains services peuvent être offerts en français' — which must NOT be read "
        "as a designation."))
    return True


def dso_central_east(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    note(r, (
        "CATCHMENT +Barrie|Orillia on the body's own inclusive list, verbatim 2026-08-20: 'We serve "
        "Port Severn · York · Kawartha Lakes · Simcoe · Peterborough · Northumberland · Haliburton · "
        "Durham.' OFFICE HOURS ADDED (the genuinely new fact): 'Monday - Friday 8:30 a.m. to 4:30 "
        "p.m.' — 240 Edward St., Unit 3, Aurora, ON L4G 3S9 · 1-855-277-2121 / 905-953-0796 · fax "
        "905-952-2077 · TTY 905-898-1609 (already carried; a claim that this row lacked the TTY "
        "number is refuted by the row itself)."))
    return True


def karis(r):
    if MARK in r["notes"]:
        return False
    add_cities(r)
    note(r, (
        "CATCHMENT +Barrie|Orillia. ⚠ AND THE CAVEAT MUST TRAVEL WITH THE WIDENING OR IT CREATES A "
        "NEW ERROR: Orillia is served by Karis's NORTH district, a different office and phone from "
        "the Central district that covers the rest of Simcoe. Verbatim from "
        "karis.org/find-services/community 2026-08-20 — Central District: 'Toronto, Simcoe & York' "
        "(Woodbridge office, 416-630-3646, cdo@karis.org); North District: 'Algoma & Sudbury, "
        "Nipissing, Almaguin, Muskoka, & Orillia' (North Bay office, 705-789-1725, ndo@karis.org). An "
        "Orillia family routed to the Central number is routed wrong."))
    return True


RESOURCE_EDITS = {
    "loc_county_simcoe_social": county_simcoe_social,
    "loc_oh_athome_nsm": oh_athome_nsm,
    "loc_ctn_simcoe_york": ctn_simcoe_york,
    "loc_ysan": ysan,
    "loc_empower_simcoe": empower_simcoe,
    "loc_catulpa_passport": catulpa_passport,
    "loc_simcoe_legal_clinic": simcoe_legal_clinic,
    "loc_cnsc_central_east": cnsc_central_east,
    "loc_kinark_central_east": kinark_central_east,
    "loc_rvh_childrens": rvh_childrens,
    "loc_dso_central_east": dso_central_east,
    "loc_karis": karis,
}


def guard_do_not_touch():
    """The six rows §2.0 forbids. Fail loudly if a later edit ever sweeps them."""
    forbidden_progs = {"prog_sgb_transitplus"}
    forbidden_locs = {"loc_class_south_simcoe", "loc_clh_dss", "loc_e3_community",
                      "loc_community_reach"}
    bad = []
    for r in csv.DictReader((ROOT / "data" / "programs.csv").open(encoding="utf-8")):
        if r["program_id"] in forbidden_progs:
            for c in ("Barrie", "Orillia"):
                if c in r["serves_municipalities"].split("|"):
                    bad.append(f"{r['program_id']} gained {c}")
    for r in csv.DictReader((ROOT / "data" / "local_resources.csv").open(encoding="utf-8")):
        if r["resource_id"] in forbidden_locs:
            for c in ("Barrie", "Orillia"):
                if c in r["serves_municipalities"].split("|"):
                    bad.append(f"{r['resource_id']} gained {c}")
    # prog_simcoe_linx_plus keeps its 16-list exactly.
    for r in csv.DictReader((ROOT / "data" / "programs.csv").open(encoding="utf-8")):
        if r["program_id"] == "prog_simcoe_linx_plus" and r["serves_municipalities"] != SIMCOE_16:
            bad.append("prog_simcoe_linx_plus catchment changed — §2.3 forbids it")
    if bad:
        raise SystemExit("ERROR — do-not-touch rows were modified: " + "; ".join(bad))
    print("  do-not-touch guard: 6 rows unchanged ✓")


if __name__ == "__main__":
    print("W0 Part 2 Simcoe batch — catchment fix + depth edits")
    edit_csv(ROOT / "data" / "programs.csv", "program_id", PROGRAM_EDITS)
    edit_csv(ROOT / "data" / "local_resources.csv", "resource_id", RESOURCE_EDITS)
    guard_do_not_touch()
