#!/usr/bin/env python3
"""
apply_w0p2_peel_edits.py — W0 Part 2's PEEL corrections and depth edits (one-shot, idempotent).

Companion to add_w0p2_peel_rows.py. Every edit is a fact verified live on 2026-08-20 against the
source named in it, applied to a row Layer 1 already carries. Both sides are quoted where a fact
moved. Idempotent: each edit checks for its own marker before writing.

These are PRIORITY 1 in the tiering: corrections ship before new rows, because a wrong fact inside
a served row costs a family more than a missing row does.

Refutations respected — these were checked and the row was already right, so NOTHING changes:
  · prog_peel_housing_stability already points at the live pages (the "stale route" claim is
    refuted); the rename is a searchability choice, not a correction.
  · prog_peel_housing_subsidy already carries the accessible/modified-unit stream in two fields —
    a page-level silence is not a data-level gap.
  · prog_peel_renovates already carries confidence:low, no apply_url, and a plain-language
    "confirm by phone" — the row's author did the right thing and said so.
  · prog_mississauga_activeassist / prog_brampton_activeassist already carry $275, the 1-year and
    2-year renewal split, the family-of-four $1,100 example and the LICO figure, several verbatim.
  · prog_peel_property_tax_rebate_pwd already routes families to their own municipality WITH the
    phone number, and Brampton's programme DELIVERS rather than REPLACES the regional one (one
    application at the lower tier, one rebate covering municipal + regional + school-board
    portions), so the proposed row-shape change is WITHDRAWN.

Run from project root:  python3 scripts/apply_w0p2_peel_edits.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"
MARK = "W0P2 PEEL (2026-08-20):"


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

def property_tax_rebate(r):
    if MARK in r["notes"]:
        return False
    r["typical_annual_value_low"] = "400"
    r["typical_annual_value_high"] = "1050"
    r["typical_annual_value_notes"] = (
        "THREE AMOUNTS, ONE PROGRAMME — you apply once, at your own municipality, and one rebate "
        "offsets the municipal, Regional and school-board portions of your bill. Caledon $1,050 · "
        "Brampton $590.00 for the 2026 tax year (indexed annually to the Toronto CPI since 2023) · "
        "Mississauga $400.00 base PLUS annual indexing to the Blended Tax Impact since 2018 "
        "(By-law 0056-2010; application form Rev. 2026-04). ⚠ Mississauga's amount is PUBLISHED AS A "
        "FORMULA, NOT A FIGURE, which is why searching for a number finds nothing — a Mississauga "
        "homeowner on ODSP is looking at roughly $400 indexed since 2018, not at an unknown. Only the "
        "current indexed dollar figure needs a phone call: 311 / 905-615-4311 / tax@mississauga.ca. "
        "Council sets the amounts annually, which is why they move — not a reason to publish none.")
    return _note(
        r,
        "Deadline in all three: December 31 of the year being applied for, every year, no "
        "retroactivity (Caledon encourages April 30 so the rebate lands before the final "
        "instalment). Disability route in all three is ODSP receipt with NO age floor, plus owning "
        "and living in the home for at least one year. ⚠ TWO PROPERTY TESTS that exclude the same "
        "family arrangement: Mississauga — 'If you co-own a property with someone other than your "
        "spouse, both and/or all of you must be receiving GIS or ODSP benefits'; Brampton — 'Every "
        "owner of the property is either an eligible owner or the spouse of an eligible owner.' "
        "⚠ A PAYMENT-ORDER RULE families will assume the opposite of, Region verbatim: 'You will "
        "receive your property tax bill as usual, and the property taxes must be paid in full.' "
        "⚠ PHONE CONFLICT: the Region's page gives Brampton as 905-874-2200; Brampton's own tax page "
        "gives 905-874-2000 — carry Brampton's own number. Mississauga 905-615-4311, Caledon "
        "905-584-2272. 'Replaces vs delivers' SETTLED: Brampton's 'This program replaces the "
        "previous programs offered by the City and the Region of Peel' records a 2010 consolidation "
        "of two rebate streams into one City-administered rebate — there is no second cheque "
        "anywhere in Peel and no application a resident can make to the Region. Row shape unchanged. "
        "PAIRED BENEFIT: approval in Mississauga automatically enrols you in the Stormwater Charge "
        "Subsidy (prog_mississauga_stormwater_subsidy) with no second application.")


def disability_additional_benefits(r):
    if MARK in r["notes"]:
        return False
    r["retroactive_window"] = (
        "Pre-approval is required and the Region says so explicitly: if you buy the item first you "
        "will NOT be reimbursed. Last resort after other coverage is exhausted.")
    r["plain_language_summary"] += (
        " ⚠ ONE INSTRUCTION ON THIS PAGE IS DEAD. It tells ODSP recipients to complete the housing "
        "support screening tool for moving expenses, first or last month's rent, or overdue rent — "
        "and the Region's own help-housing page says that tool 'is no longer available'. Call "
        "905-793-9200 (Brampton and Mississauga) or 1-800-327-5379 (Caledon) instead of following "
        "the link, and 905-453-1300 for the housing side.")
    return _note(
        r,
        "⚠ THE DEAD SCREENING TOOL IS BIGGER THAN ONE PAGE. Read live 2026-08-20: "
        "/housing-social-support/help-housing says 'The housing screening tool is no longer "
        "available. We're updating our online application process…', while THREE other Peel pages "
        "still instruct residents to use it — /keep-housing-avoid-eviction, the Canada-Ontario "
        "Housing Benefit page, and THIS disability-benefits page ('Complete the screening tool for "
        "housing support. Do not apply for additional disability benefits.'). Three-to-one, live, "
        "and the page pointing ODSP recipients at it is the disability one. Route by phone. "
        "THE APPLICATION FORM'S OWN FOUR-ITEM MENU is a different artefact from our verified "
        "covered-items list and is what a family actually fills in — ask for it by name. "
        "⚠ VISION ITEM SUB-POPULATION RESTRICTION: the gate for the programme is ODSP receipt with "
        "no diagnosis test, but the vision item carries a restriction for 'ODSP dependent adults' — "
        "a restriction inside an item is invisible at the row's gate level. "
        "⚠ WRONG-DOOR CORRECTION: dental, dentures and emergency eye care for people on ONTARIO "
        "WORKS run through Accerta, not through this programme. A family on OW asking about dental "
        "is in the wrong programme entirely. "
        "LAST-RESORT RULE, verbatim: 'All discretionary items requested by both Ontario Works and "
        "Ontario Disability Support Program clients are to be considered as a last resource when "
        "clients have exhausted other possible sources of coverage, such as ADP, March of Dimes, "
        "VON, CNIB.' Contacts live on the page today: Brampton and Mississauga 905-793-9200 · "
        "Caledon 1-800-327-5379 · housing 905-453-1300. The row's existing 'No dollar limits "
        "disclosed' is correct and stays.")


def housing_stability(r):
    return _note(
        r,
        "Peel's own name for this on its live page is 'Keep housing and avoid eviction' — worth "
        "knowing because that is what a family will find when they search. The row's URLs were "
        "re-checked and ALREADY point at the live pages, so the 'stale route' claim is refuted and "
        "nothing is repointed. Eligibility, verbatim: 'You may be eligible for one-time financial "
        "help if you're behind in your bills or facing eviction… Utility bills can include "
        "electricity and heating… You are not guaranteed a payment after filling out the "
        "application. Eligibility is determined based on need.' ⚠ THE ROUTE IS THE PHONE, "
        "905-453-1300, not the screening-tool link: this page tells residents 'Our housing screening "
        "tool can help us find the right services for you' while the Region's own help-housing page "
        "says the tool 'is no longer available' (both read 2026-08-20).")


def housing_subsidy(r):
    if MARK in r["notes"]:
        return False
    r["typical_annual_value_notes"] = (
        "Rent geared to income (typically ~30% of household income) instead of market rent; value "
        "varies by income and unit. Wait times often several years. ⚠ FIVE SUBSIDY TYPES, NOT ONE — "
        "and one of them is a PORTABLE subsidy that moves with the person rather than being attached "
        "to a unit. That is a materially different product: it changes what waiting means, what a "
        "move costs, and whether an accessible unit has to be found before help can start. Ask Peel "
        "Housing (905-453-1300) which subsidy types you are being considered for, not just 'am I on "
        "the list'. 2026 income limits are now published on the Region's page.")
    return _note(
        r,
        "⚠ REFUTATION RESPECTED — nothing removed: this row ALREADY carries the accessible/modified "
        "unit stream in both diagnosis_gate_notes ('Modified/accessible units exist for applicants "
        "who need them') and notes. A finder read one silent page and wrote a negative against a row "
        "that already carried the positive; a page-level absence is not a data-level gap. "
        "SCALE, from Peel Council reporting: the centralized waiting list stood at 32,329 households "
        "in 2024. ⚠ If you are referred for the Canada-Ontario Housing Benefit you must consent to "
        "being REMOVED from this waiting list — see prog_peel_cohb before accepting.")


def affordable_transit(r):
    if MARK in r["notes"]:
        return False
    r["typical_annual_value_notes"] = (
        "50% discount on conventional transit fares for 12 months, renewable. Dollar value depends "
        "on ridership; applied to PRESTO. ⚠ SINGLE FARES ARE NOW INCLUDED — extended from "
        "monthly-passes-only to single fares effective 2026-04-01, which is the change that makes it "
        "usable for someone who travels a few times a week rather than daily.")
    r["funding_period_rules"] = (
        "Decisions take up to 20 business days — the first thing anyone asks and the row was silent "
        "on it. Approval runs 12 months and is renewable.")
    return _note(
        r,
        "⚠ A SECOND BENEFIT YOU GET WITHOUT APPLYING: adult monthly-pass holders on this programme "
        "are AUTO-ENROLLED in the GO Transit affordability pilot. Nobody tells families this. "
        "⚠ AGE — the row's floor of 20 is correct for the adult stream (the income test counts "
        "household members aged 20-64), but there is a SEPARATE youth stream for 13-19 on a "
        "single-fare discount. A family reading age_min 20 concludes their 15-year-old is excluded; "
        "they are not, they are in a different stream. Already carried and confirmed: all three "
        "municipalities including Caledon transit, the OW/ODSP auto-qualification "
        "(int_peel_odsp_ow_affordable_transit) and PRESTO.")


def mississauga_activeassist(r):
    if MARK in r["notes"]:
        return False
    r["typical_annual_value_notes"] += (
        " Income thresholds carry an explicit 'Effective May 1, 2026' label on the City's page — so "
        "the annual re-verification trigger is May 1, not a calendar guess.")
    return _note(
        r,
        "Re-checked 2026-08-20: the $275 credit, the renewal interval, the family-of-four $1,100 "
        "example and the LICO thresholds are all CORRECT as carried, several verbatim. Flagged to "
        "check, confirmed right — recorded so it is not re-litigated. The ActiveAssist credit can "
        "also be applied to the City's adapted recreation programmes "
        "(prog_mississauga_adapted_programs).")


def brampton_activeassist(r):
    if MARK in r["notes"]:
        return False
    r["diagnosis_gate_notes"] += (
        " ⚠ THE DISABILITY ROUTE IN: Brampton accepts an ODSP DRUG BENEFIT CARD as SOLE PROOF OF "
        "INCOME. That removes the Notice-of-Assessment barrier entirely — it is the route for a "
        "family who has not filed, or whose income changed mid-year, and it turns a purely "
        "income-tested programme into one a disabled household can enter with a card they already "
        "carry in their wallet.")
    r["plain_language_summary"] += (
        " If someone in the household is on ODSP, bring the ODSP drug benefit card — Brampton "
        "accepts it on its own as proof of income, so you do not need a tax assessment.")
    return _note(
        r,
        "⚠ LIVE NOTICE 2026-08-20: the City is publishing an application backlog with longer than "
        "usual wait times — set that expectation rather than promising a quick decision. "
        "Re-checked and CORRECT as carried: $275, the renewal split, the family-of-four example and "
        "the LICO figure. Separate from the Accessibility Support Discount "
        "(prog_brampton_accessibility_support_discount), which is disability-tested with no income "
        "test; whether the two stack on one membership is unpublished — ask activeassist@brampton.ca.")


def caledon_support_inclusion(r):
    if MARK in r["notes"]:
        return False
    r["funding_period_rules"] = (
        "⚠ THREE DIFFERENT DEADLINES, AND MISSING ONE MEANS EXCLUSION, NOT DELAY: the Participant "
        "Profile and support request must be in 2 WEEKS before a course, 1 WEEK before a seasonal "
        "camp, and BY THE START OF JUNE for summer camps — late or incomplete means entry is denied. "
        "The June cut-off is the one a family misses in April without knowing it exists. Ongoing "
        "support is also RATIONED: 'inclusion support may be requested for one course per season "
        "(i.e., spring, summer, fall, winter), based on staff availability.' All subject to staff "
        "availability.")
    r["diagnosis_gate_notes"] += (
        " ⚠ NO INTERNAL SUPPORT FOR DROP-IN OR SINGLE-DAY PROGRAMMES, verbatim: 'We do not provide "
        "internal support for drop-in or single-day courses. Participants who need support for these "
        "programs must attend with their own external support worker.' The row's true positive — a "
        "support worker gets into drop-ins free — hides that adjacent negative: a family WITHOUT a "
        "worker has no drop-in option at all.")
    return _note(
        r,
        "Page title is 'Support and Inclusion' (the URL slug is stale). ⚠ ADAPTED AND INTEGRATED ARE "
        "TWO DIFFERENT PRODUCTS with different routes — adapted programmes are designed for "
        "disabled participants; integrated support is staffing inside an ordinary programme, booked "
        "as a SECOND registration (register for the programme, then book the matching 'Support and "
        "Inclusion (Sports, Creative and Learning) / (Skating) / (Swimming)' barcode at the "
        "registered location). ⚠ A CONTRADICTION ON THE TOWN'S OWN CAMPS PAGE, ten lines apart, and "
        "the family who reads only the first sentence turns up unregistered and is turned away: "
        "external support workers are 'admitted at no charge and are not required to register', but "
        "'If a participant will be attending a recreation program with an external support worker, "
        "you must register for the desired program and the Inclusion Support Request barcode and "
        "notify the Specialty Programs team at recreation.inclusion@caledon.ca as there is an "
        "additional registration for the External Support Worker.' ⚠ AND A SECOND ONE, on the "
        "external worker's age: the camps page says 'Must be at least 16 years of age and know the "
        "participant' while the same page says 'BCCL requires all external support workers to be 18 "
        "years of age'. Camp inclusion support covers ages 4 to 21 even though the camps themselves "
        "are 4 to 12. Confirmed CORRECT as carried: the no-medical/therapeutic/1:1 clause, the free "
        "external support worker, the two-week notice, and the no-fee-subsidy routing with its three "
        "named partners. Contact 905-584-2272 ext. 7327 · recreation.inclusion@caledon.ca. A single "
        "visit fee increase takes effect 2026-09-01; the Snoezelen Room at CCRW is $5.75 incl. HST "
        "per 30 minutes, booked by phone, support person required and a short orientation before the "
        "first visit.")


def transhelp(r):
    if MARK in r["notes"]:
        return False
    r["diagnosis_gate_notes"] += (
        " ⚠ THE SENTENCE THE ROW WAS MISSING, and it is the most important one on the page for a "
        "caregiver's expectations, verbatim: 'Having a disability doesn't automatically qualify you "
        "for TransHelp. We decide who's eligible for TransHelp on a case-by-case basis. This means "
        "we'll look at your disability plus other factors to see if you qualify. We do not base "
        "eligibility on: Your age. How much money you earn. How familiar you are with conventional "
        "transit. The availability of public transit where you live.'")
    return _note(
        r,
        "SUPPORT PERSON AND COMPANIONS, verbatim: 'A support person travels for free, so your "
        "account will not be charged' · 'A maximum combination of 2 people can travel with you' · "
        "'If you have a Mandatory Support Person designation on your file, you must always travel "
        "with a support person' (and if you are eligible to travel alone you can ask for that "
        "designation to be removed) · but 'If you are able to travel on your own, your account will "
        "be charged for each friend or family member travelling with you as a companion, up to 2.' "
        "⚠ THERE IS NO SUPPORT-PERSON CARD ANYWHERE IN PEEL AND NONE IS NEEDED — the entitlement is "
        "live on TransHelp, MiWay, Brampton Transit and Züm and is exercised by telling the driver. "
        "Toronto issues a card and Halton has two; do not tell a Peel family to apply for one. "
        "FARES: one-way $3.75 · return $7.50 · monthly $124 · $37.50 prepayment to open an account. "
        "CHILDREN'S FARES, verbatim: 'All children aged 0 to 12 years must be accompanied by a "
        "parent, guardian or support person' · 'Children 0 to 5 years of age ride free unless they "
        "are the registered passenger. The accompanying parent, guardian or support person must pay "
        "a fare' · 'Both the child and the accompanying parent or guardian of a child 6 to 12 years "
        "of age must pay a fare.' VISITORS QUALIFY: 'If you normally live outside of Peel, TransHelp "
        "may be available to you if: You are a person with a disability. You are temporarily staying "
        "in Brampton, Caledon, or Mississauga for no longer than 3 weeks. Call 905-791-1015.' "
        "⚠ DEMERIT LADDER: a late cancel (under 4 hours before the pick-up window) or a no-show both "
        "add demerit points AND deduct the full fare; 7 points brings a notification letter, 14 a "
        "second letter, 21 a 14-day suspension, on a rolling 4-month window. Appeal online or "
        "905-791-1015. AND THE TRAP: 'If you miss a trip, all trips booked for that day will be "
        "automatically cancelled.' TAXI VOUCHERS make same-day travel possible — see "
        "prog_peel_taxi_vouchers. SERVICE-DELIVERY REVIEW: a September 2025 staff report to Regional "
        "Council recommends Peel CONTINUE delivering TransHelp rather than transferring it to the "
        "municipalities (transferring was costed at $6.5M+ more annually), and an Accessible/"
        "Specialized Transit Master Plan is under way — no fare, eligibility or service change has "
        "been adopted. 65+ riders are 72% of ridership; approximately 25 percent of USERS (not of "
        "trips) take inter-municipal trips. Payment counters: Service Peel 10 Peel Centre Dr Suite B "
        "Brampton, Service Peel 7120 Hurontario St Mississauga, and PAMA 9 Wellington St E Brampton; "
        "TransHelp office 3190 Mavis Rd, Mississauga, 905-791-1015.")


def peel_renovates(r):
    return _note(
        r,
        "EVIDENCE, NOT A CORRECTION — the row is already written correctly and stays as it is "
        "(confidence low, no apply_url, 'confirm by phone'). What changed is that the uncertainty is "
        "now documented: four independent legs, all checked 2026-08-20 — the Wayback CDX record for "
        "the vanity URL shows a 301 redirect with NO 200 anywhere in the record; the programme is "
        "absent from a complete 3,349-URL sitemap and from the Region's A-Z; 'Ontario Renovates' "
        "returns ZERO site-wide hits; and the successor housing index enumerates no repair "
        "programme. That converts a cautious row into a documented one and gives the phone call a "
        "precise question: does Peel still run a home-repair or accessibility-modification grant at "
        "all, and if so under what name. 905-793-9200.")


# ── local_resources.csv ─────────────────────────────────────────────────────────────────

def findhelp_211(r):
    if MARK in r["notes"]:
        return False
    r["serves_municipalities"] = "Toronto|Mississauga|Brampton|Caledon"
    r["plain_language_summary"] = (
        "211 Central is the free, confidential information and referral line for Toronto AND for "
        "Peel — 24 hours a day, in more than 180 languages. Findhelp runs the contact centre: when "
        "you dial 2-1-1 from Mississauga, Brampton, Caledon or Toronto, this is who answers. Two "
        "things to know before you rely on it in Peel. Peel's own directory records its service here "
        "as 'Some services provided for residents of Peel', so its Peel coverage is not identical to "
        "its Toronto coverage — and for a DISABILITY question in Peel, Special Needs Information "
        "Peel (905-890-9432, snipeel.ca) is the deeper door. Its role as the dispatch line for the "
        "Toronto Community Crisis Service is TORONTO ONLY.")
    return _note(
        r,
        "CATCHMENT EXTENDED TO PEEL. The row wrote its own trigger — 'extend serves_municipalities "
        "when those areas' retro passes disposition their community_info_211 cells' — and Peel's "
        "pass has now met it. Two legs, both loaded 2026-08-20. Operator's own masthead, verbatim "
        "and unqualified: '211 Central — Serving Toronto and Durham, Peel and York Regions'. Peel's "
        "own directory record (peel.cioc.ca/record/CDR0286, last full update 2026-04-09), Areas "
        "Served verbatim: 'Durham Region ; Peel Region - Some services provided for residents of "
        "Peel ; Toronto (City of) ; York Region', and the partnership line 'In partnership with "
        "United Way Greater Toronto, Information Durham (United Way Durham Region), Peel Region and "
        "York Region'. ⚠ THE QUALIFIER SURVIVES VERBATIM — the operator says it serves Peel and the "
        "Peel directory says 'Some services provided for residents of Peel'; extending the catchment "
        "without the qualifier would overstate the source, and the qualifier is also the useful "
        "half, because it explains why 211 may not know a local Peel service. DURHAM AND YORK REMAIN "
        "PENDING their own areas' passes — do not extend them from here. ⚠ PHONE DISCREPANCY, "
        "unresolved and flagged rather than silently merged: this row carries toll-free "
        "1-800-836-3238; the Peel record publishes toll-free 1-877-330-3213 alongside 416-397-4636 "
        "and administration 416-392-4605. TTY 1-888-340-1001 agrees across both. Verify before "
        "quoting a toll-free number — a wrong number on an information-and-referral row is "
        "self-defeating. ⚠ THE EXTENSION IS NECESSARY BUT NOT SUFFICIENT: snipeel.ca carries 406 "
        "special-needs records for Peel and is one of four CDRCP directories; answering 'call 2-1-1' "
        "alone sends a Peel family to the shallower door. See loc_cdrcp and prog_snip_peel.")


def kerrys_place(r):
    if MARK in r["notes"]:
        return False
    r["serves_municipalities"] += "|Mississauga|Brampton|Caledon"
    return _note(
        r,
        "CATCHMENT EXTENDED TO PEEL, and the Peel programme layer opened. Brampton office: 178 John "
        "St, Suite 300, Brampton L6W 2A4, 905-457-8711; central line 1-833-77-KERRY / "
        "1-833-775-3779; info@kerrysplace.org. Route for everything: the Kerry's Place intake team "
        "first, then sessions through My Community Hub. ⚠ THE STRUCTURAL FACT A FAMILY NEEDS: "
        "Kerry's Place's own catalogue holds 98 programmes, 46 of them tagged for Peel, and 30 of "
        "the 46 CARRY A PUBLISHED PRICE. This is largely a PAID catalogue, not a free service layer. "
        "The eight free programmes are without exception the MCCSS/DSO-funded ones (SIL, SAIL, "
        "Foundations, Consultation Services, Living Life To The Full, Ready Willing and Able, "
        "Transitional Aged Youth, Community Training Initiative); the social, safety and relational "
        "groups run $60-$2,000. Passport funding is the bridge between those two facts. "
        "TEN PROGRAMMES ARE CARRIED AS ROWS. THE OTHER 36, enumerated live 2026-08-20 with their "
        "published price and length, so an answer can quote the catalogue without claiming a "
        "verified row: ABA Summer Camp (8-17, $3,300, 30h/wk) · Artfully Abstract (10-14, $220) · "
        "Camp (5-17, $200/wk) · Clinical Information Meeting ($125, 1h) · Community Training "
        "Initiative (professionals, free) · Consultation Services (caregivers, free in funded "
        "regions) · Creating Champions (14-17, $260) · Day Supports (18+, 'user fees may apply') · "
        "Dollars and Sense (12-17, $1,200) · Elliott Adult Respite House (18+, $75 up to 8h / $150 "
        "over) · Empower Her (13-17, $220) · F.I.T. Fostering Independent Teens (10-14, $220) · "
        "Foundations (18+, free) · Fun with Flavours (6-17, $220) · FUNdamentals (4-6, $220) · Games "
        "Night (18+, $60) · Getting Ready for Groups (3-17, $1,500) · Goal Getters (5-9, $220) · "
        "Going Places (18+, $60) · Home Share (18+, 24/7, call) · Individual Clinical Services "
        "(price based on clinical recommendation) · Keep Calm and Breathe On (7-17, $1,200) · Let's "
        "Connect (14-17, $220) · Living Life To The Full (caregivers and adults, free) · Making "
        "Connections (4-17, $1,200) · Out 'N About (5-9, $220) · Ready 2 Work (14-17, $1,200) · "
        "Ready, Willing and Able (18+, free) · Road to Robotics (13-17, $220) · Service Coordination "
        "/ CSP — which IS Kids Pathways Peel · Sports and Team Skills (5-9, $220) · Supported "
        "Independent Living (18+, ASD diagnosis and DSO eligible, free) · The Code (14-17, $260) · "
        "Trails with eMOTION (5-17, $220) · Transitional Aged Youth Individualized Support (14-18, "
        "free) · Unstuck and On Target (8-11, $1,350). Most 10-week groups are 2 hours a week. "
        "⚠ FOUR AXIS-3 PROGRAMMES ARE ONTARIO-WIDE, NOT PEEL-DELIVERED — Autism, Gender and "
        "Sexuality; Letting In: Supporting 2SLGBTQ+ Autistic Youth; Queerly Autistic; and Keeping "
        "Safe in a Digital World are all tagged Ontario-Wide in Kerry's Place's own taxonomy and are "
        "largely virtual. All four are FREE and a Peel family can access them — but they are not "
        "Brampton-office delivery, and they are not carried as rows. ⚠ AND THE SHARPER VERSION: "
        "filtering all 98 products on the Sexuality and 2SLGBTQ+ topics returns seven programmes, of "
        "which exactly ONE is Peel-tagged, and that one is a general individualized service. Kerry's "
        "Place has NO Peel-tagged programme dedicated to sexuality; what it supplies for Peel is "
        "relational-skills curricula (PEERS) and a personal-safety ladder, which are adjacent to "
        "that axis but are not sexuality education. ⚠ A published product record is not proof a "
        "cohort is running — route through intake rather than promising a session.")


def bccl(r):
    if MARK in r["notes"]:
        return False
    r["administers_programs"] = ("prog_bccl_mftd_respite|prog_bccl_teen_scene|prog_bccl_the_zone|"
                                 "prog_bccl_connections|prog_bccl_community_participation|"
                                 "prog_bccl_community_living_supports")
    return _note(
        r,
        "THREE SERVICE POINTS, none previously carried and none of them the head office: Brampton "
        "Connections, 61 George Street, Brampton L6Y 1P4 · 905.460.0319 — Fisherman, 13 Fisherman "
        "Drive, Brampton L7A 2X9 · 905.846.9700 — Caledon Connections, 12 Parr Blvd Unit #1, Bolton "
        "L7E 4H1 · 905.584.5519. Neither carried number (905-453-8841 head office, 905-857-9691 "
        "Caledon office) is a programme number. ⚠ WHY THIS WAS INVISIBLE: bramptoncaledonl.ca sits "
        "behind a Cloudflare JS challenge that curl reads as a 403 and r.jina.ai reads as a CAPTCHA. "
        "It is NOT a block — it clears by itself in about eight seconds in a real browser with no "
        "interaction. An anchor developmental-services provider for two of Peel's three "
        "municipalities was carried for months with a good provider row and ZERO programme rows "
        "because of an eight-second wait. ⚠ URL: the live path is /community-living-supports-a/; the "
        "/en/support-services/community-living-supports/ path is a 404 and the /en/ prefix does not "
        "exist on this site. TWO MORE SERVICES, carried here rather than as rows: Adult & Children "
        "Service Coordination, 'a short-term, goal-oriented service' that strengthens family "
        "capacity and gives 'Assistance with applications for CAMH and/or CWSDS'; and Early "
        "Childhood Education, delivered 'in partnership with Peel Inclusion Resource Services "
        "(PIRS)' — which is a direct corroboration of the PIRS relationship. BCCL is also a delivery "
        "partner in three programmes filed elsewhere: Kerry's Place SAIL supportive housing "
        "(prog_kerrys_sail), the PBS Foundations Day Support Program (prog_pbs_foundations) and "
        "Kerry's Place Life Skills with the Town of Caledon (prog_kerrys_life_skills), and it is one "
        "of the five Kids Pathways Peel partner agencies. ⚠ VERIFIED ABSENCE with an own-site leg: "
        "BCCL runs NOTHING on sexuality, healthy relationships, personal safety or abuse prevention "
        "— all eight service pages were fetched and grepped against 14 vocabularies on 2026-08-20 "
        "and the only two hits were noise ('kitchen safety and life skills' inside a day programme, "
        "'build friendships' in Connections prose). Its /reporton/ page is the provincial ReportON "
        "abuse-REPORTING duty page, not an education programme.")


def karis(r):
    return _note(
        r,
        "PEEL SERVICE CONFIRMED FROM KARIS'S OWN SURFACE (the catchment fix now has its own-site "
        "leg): Karis's city filter offers Peel as a selectable city and its contact block places "
        "Peel in the WEST DISTRICT — 'Halton-Peel, Hamilton-Niagara & Waterloo-Wellington'. "
        "⚠ THE 'KARIS IS CHRISTIAN HORIZONS' CLAIM IS NOW HARD-SOURCED, not inferred: Karis's own "
        "footer carries the charitable registration numbers — 'Karis Community Initiatives (formerly "
        "Christian Horizons (Canada)): 118856608 RR0002 · Karis Global Partnerships (formerly "
        "Christian Horizons Global): 133000117 RR0001'. Karis is also the DELIVERY SITE for two Peel "
        "Behavioural Services programmes — Take Charge Groups (prog_pbs_take_charge) run at the "
        "Karis location, and the Children's Therapeutic Respite Program "
        "(prog_pbs_childrens_therapeutic_respite) is a joint PBS/Karis service. Neither fact appears "
        "in any index. ⚠ VERIFIED ABSENCE with an own-site leg: Karis publishes NO relationships, "
        "sexuality, personal-safety or abuse-prevention offering — the rendered /our-services body "
        "and the HTML sitemap at /sitemap (43 pages; /sitemap.xml 404s) were grepped against 14 "
        "vocabularies on 2026-08-20 with zero hits. ⚠ CHECKED AND REJECTED ON THE RECORD so it is "
        "not re-found and mis-shipped: Karis does publish a course containing abuse content — "
        "'Respect, Disrespect & Abuse' at /media-resources/learning-and-equipping/ — but it is STAFF "
        "TRAINING, $35 per person by Zoom, framed as 'We welcome employees from agencies across "
        "Ontario and Saskatchewan'. Workforce development, not a benefit to a family. ⚠ OPEN AND "
        "NAMED, not an absence: Karis's Peel-specific course and activity catalogue lives on My "
        "Community Hub (v2.mycommunityhub.ca, agencyIds=37), which was not enumerable in this pass. "
        "CHANNEL: karis.org is a JS-rendered app — curl sees a two-link shell; it renders fully in a "
        "browser.")


def erinoakkids(r):
    if MARK in r["notes"]:
        return False
    r["administers_programs"] += ("|prog_erinoak_smartstart_hub|prog_erinoak_family_support_fund_peel"
                                  "|prog_erinoak_ssah_fund_management|prog_erinoak_independent_living"
                                  "|prog_erinoak_respite")
    return _note(
        r,
        "⚠ THE SITE SOFT-404s UNDER HTTP 200 — a 200 proves nothing here; verify the body or the "
        "<title>. Measured instances: /smartstarthubregistration (real path /smartstarthubrequest), "
        "/programs/summer-programs-2026, and /respite/overnight-respite (real path "
        "/respite/overnight) all return 200 with '<title>ErinoakKids - 404</title>'. "
        "LONGO FAMILY RESOURCE CENTRES are a FACILITY, not a programme — rooms at each of the three "
        "sites (Brampton, Mississauga, Oakville; NOT Orangeville) offering a family lounge, resource "
        "library, kitchenette, Wi-Fi and work stations free; a toy lending library restricted to "
        "'clients currently receiving therapy'; and therapeutic items (pencil grips, sensory toys, "
        "therapy putty, loop scissors) for purchase. Lending 8:30am-4:30pm Mon-Fri, cashiering "
        "9-12 and 1-4; extensions Brampton 2205 · Mississauga 2401 · Oakville 2480. "
        "THE REGIONAL RESPITE CENTRE, 10145 McVean Drive Brampton, is likewise a facility, not a "
        "programme: 26 beds, opened 2018, two wings, nurses on site, accessible pool and Snoezelen "
        "room — ErinoakKids calls it 'The largest and most specialized respite centre in the "
        "province of Ontario'. Two more services confirmed and carried here rather than as rows: "
        "Preschool Speech and Language ('Children with speech and/or language problems, aged six "
        "months until June 30 of the year they are eligible to enter junior kindergarten', re-refer "
        "up to April 1 of that year, 'Must live in Peel, Halton or Dufferin' — and a trap: 'A "
        "password is required to open the PDF referral form, which is identified on the Thank You "
        "page', so a family that closes the confirmation page cannot open its own form); and Ontario "
        "Autism Program delivery, whose published streams are CMEY (12 months to 4 years), Entry to "
        "School (3-6, entering school for the first time), Urgent Response Services (to 18), Autism "
        "(ABA) Services and Free Foundational Services — THREE OAP streams plus ABA and FFS, and "
        "'Core Clinical' returns zero on that page, so do not name it. ErinoakKids is one of the "
        "five Kids Pathways Peel partner agencies.")


def dsocwr(r):
    return _note(
        r,
        "⚠ LIVE HAZARD ON DSO CENTRAL WEST'S OWN PAGE: dsocwr.ca/community-resources still links "
        "respiteservices.com and describes it in the present tense as a live resource — 'Provides "
        "your caregiver(s) with a short break from caregiving so they can take some time off to "
        "recharge and reconnect' — 17 months after that site went dark (it ceased 2025-04-01). The "
        "same page mentions neither infopeel nor CDRCP (checked 2026-08-20). A Peel family following "
        "DSO's own resource list reaches a dead front door. Point them at infopeel.ca/respite, "
        "peelrespiteservices@cdrcp.com, 905-890-9432 (prog_peel_respite_services). Note also that "
        "the wind-down notice names CWSDS as HALTON's respite host and CDRCP as PEEL's — CWSDS "
        "serves both regions for Passport, but it is not Peel's respite host.")


def community_living_mississauga(r):
    return _note(
        r,
        "Community Living Mississauga is one of the two agencies whose day or work programmes are "
        "the gate to the PBS Foundations Day Support Program for 18-27s (prog_pbs_foundations) — the "
        "other is Brampton Caledon Community Living, which earlier records omitted. It is also one "
        "of the five Kids Pathways Peel partner agencies (prog_kids_pathways_peel, 905-890-9432).")


def peel_human_services(r):
    return _note(
        r,
        "IN-PERSON COUNTERS, confirmed on two independent first-party legs (the Region's 2026 "
        "TransHelp passenger guide and the Ontario social-assistance office locator): Brampton "
        "Office (OW/ODSP) — 10 Peel Centre Drive, Suite B, Brampton L6T 0E6, 905-793-9200 / "
        "1-800-327-5379, mailing address P.O. Box 3880 Stn Main, Markham L3R 6J7 · Mississauga "
        "Office — 7120 Hurontario Street, Streetsville, Mississauga L5M 0T3, same phones · and a "
        "THIRD counter that takes TransHelp payments, PAMA Museum and Art Gallery, 9 Wellington St "
        "E, Brampton. Counters open Mon-Fri 8:30-4:30. ODSP office emails: "
        "ODSP.Brampton@ontario.ca and ODSP.Mississauga@ontario.ca. ⚠ CALEDON ROUTES TO BRAMPTON for "
        "ODSP/OW — there is no Caledon office. ⚠ LABEL CORRECTION: 905-791-7800 (toll-free "
        "1-888-919-7800) is the REGION'S GENERAL LINE, not a Human Services line; the number is "
        "right and the label would mis-route a caller. Human Services numbers that are live today: "
        "OW and emergency assistance 905-793-9200 (Brampton and Mississauga) and 1-800-327-5379 "
        "(Caledon); housing 905-453-1300; Public Health 905-799-7700 / 1-888-919-7800. Also "
        "confirmed first-party and previously written off as blocked: the MCCSS Central West (ACSD) "
        "office at 6733 Mississauga Road, Suite 200, Mississauga L5N 6J5, 905-567-7177.")


def erinoak_family_support_fund_halton(r):
    """The HALTON filing of the same fund. Peel's verification produced the operational layer
    Halton's row lacks; leaving the two disagreeing would be worse than a small cross-area edit."""
    if MARK in r["notes"]:
        return False
    r["typical_annual_value_low"] = "1000"
    r["typical_annual_value_notes"] = (
        "Three bands, confirmed on the fund's own page 2026-08-20: up to $1,000 (prescribed "
        "medication, recreation, respite) · up to $2,000 (emergency) · up to $3,000 (equipment).")
    return _note(
        r,
        "Verified with the Peel filing of the same fund (prog_erinoak_family_support_fund_peel) — "
        "one fund, filed once per service area. Eligibility, verbatim: 'The need for financial "
        "assistance must result from extraordinary costs directly related to child's "
        "illness/disability'; ErinoakKids client 0-18 OR a client of the 18+ overnight respite "
        "program; 'Household annual income to be under $75,000'; 'Families must have exhausted other "
        "available financial resources'; 'Must not have received a grant from this fund in the "
        "preceding 12 months.' Staff-mediated — an ErinoakKids staff member submits with the family. "
        "respiteadmin@erinoakkids.ca · 905-855-2690. Application form on the live page dated "
        "2025-08-13.")


PROGRAM_EDITS = {
    "prog_erinoak_family_support_fund": erinoak_family_support_fund_halton,
    "prog_peel_property_tax_rebate_pwd": property_tax_rebate,
    "prog_peel_disability_additional_benefits": disability_additional_benefits,
    "prog_peel_housing_stability": housing_stability,
    "prog_peel_housing_subsidy": housing_subsidy,
    "prog_peel_affordable_transit": affordable_transit,
    "prog_mississauga_activeassist": mississauga_activeassist,
    "prog_brampton_activeassist": brampton_activeassist,
    "prog_caledon_support_inclusion": caledon_support_inclusion,
    "prog_peel_transhelp": transhelp,
    "prog_peel_renovates": peel_renovates,
}

RESOURCE_EDITS = {
    "loc_findhelp_211_central": findhelp_211,
    "loc_kerrys_place": kerrys_place,
    "loc_brampton_caledon_community_living": bccl,
    "loc_karis": karis,
    "loc_erinoakkids": erinoakkids,
    "loc_dsocwr": dsocwr,
    "loc_community_living_mississauga": community_living_mississauga,
    "loc_peel_human_services": peel_human_services,
}

if __name__ == "__main__":
    print("W0 Part 2 Peel — corrections and depth edits")
    edit_csv(ROOT / "data" / "programs.csv", "program_id", PROGRAM_EDITS)
    edit_csv(ROOT / "data" / "local_resources.csv", "resource_id", RESOURCE_EDITS)
