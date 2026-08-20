#!/usr/bin/env python3
"""
add_w0p2_york_tier2_rows.py — W0 Part 2's York Region batch, TIER 2 (one-shot, idempotent).

Companion to scripts/add_w0p2_york_rows.py (tier 1) and scripts/apply_w0p2_york_tier2_edits.py.
Source of truth: notes/w0p2_pool/york/tier2_shelf.md and the four cluster files
(_verify_york_part_V1..V4.md), all verified live 2026-08-20. Build report:
notes/w0p2_pool/york/tier2_build_report.md.

WHY THERE IS A TIER 2. The tier-1 build was bounded at <=72,000 real tokens for the York
slice and shelved ~14 of ~82 verified items, WITH their reasons. Session R1 raised the
budgets as a declared change (slice warn 90K / fail 120K). This batch takes the shelf's
§A (BUDGET — verified, ships as-is) and the §B items whose single failing test one
page-load closed. It does NOT take §C, which was never verified by anyone.

⚠ YORK'S LABEL IS "SWEPT, NOT CONVERGED" AND THIS BATCH INHERITS IT. Nothing here makes
York complete. §C's ten registry-currency rows, eighteen undriven provider rows, the
Mackenzie Health OAP streams and the Employment Ontario roster are all still unverified,
and the 20-item phone ledger is still 20 items.

CANDIDATE ID → ITEM NAME (frozen; prose cites by name, never by id):
  Y014 Whitchurch-Stouffville assistive devices at Town facilities
  Y016 Georgina B.A.S.E. Camp
  Y017 Georgina inclusion supports (free companion · Adaptics · Adapted Membership)
  Y018 King Inclusion Membership
  Y019 King adaptive equipment loans (Hippocampe at Cold Creek)
  Y021 Aurora Mediator Passes
  Y022 Aurora Inclusion Services
  Y077 the nine municipal windrow / snow-clearing services (split, per the verifier)
  Y143 York Region Child Care Fee Subsidy — special-needs / exceptional-circumstance stream
  Y151 Housing York Inc. Social Work Program (three names)
  Y152 Community Housing Family Support Worker Program
  Y153 Client Intervention and Support Services (CISS)
  Y226 Circle of Care Meals on Wheels
  Y244 YRDSB Preschool Home Visiting Program (Deaf / Hard of Hearing)
  Y245 YRDSB Care and Treatment Education Programs (CTEP / day treatment)
  Y255 YCDSB Special Education Advisory Committee and its member associations
  Y258 YCDSB Early Facilitation Process
  Y259 Kerry's Place York ASD School Support Program (in YCDSB schools)
  Y261 YCDSB Home Instruction — Special Education
  Y263 YCDSB Deaf/Hard-of-Hearing and Blind/Low-Vision identification thresholds
  Y296/Y297/Y305 Special Olympics Ontario — York South and York North, and the Vaughan gap
  Y299 Islanders Sledge Hockey Club
  Y309 Hospice Georgina        Y310 Cortellucci Hospice Vaughan
  Y312 Hill House Hospice      Y313 Evergreen Hospice (Markham)
  Y314 Hope House Community Hospice (Aurora)   Y315 Margaret Bahen Hospice
  Y316 Bereaved Families of Ontario — York Region
  Y321 Aurora Assisted Recycling and Garbage
  Y320 Vaughan Medical Waste Exemption Program
  Y330 East Gwillimbury Accessible Parking Exemption
  Y344 Aurora PL · Y345 King TPL · Y346 East Gwillimbury PL · Y347 Georgina PL ·
  Y348 Whitchurch-Stouffville PL · Y400 Newmarket PL
  Y368 YRDSB PEAK · Y369 YRDSB Work Experience Program · Y370 YRDSB Transitions Hub
  Y371 YCDSB "Life After High School" symposium
  C-12-4 East Gwillimbury water/wastewater deferral
  (Kayla's Children Centre carries no pool id in the verification files; cited by name.)

WHAT IS ON THE SHELF AND STILL DOES NOT SHIP, and why (short form; report has the rest):
  · ADAPT (transportation) — no operator, catchment, gate, contact or URL exists anywhere.
    A name is not a row.
  · Y404 Vaughan accessible taxis at meter rate — NV-HOLD + PHONE. The sentence is
    historical and there is nothing to call.
  · Y407 "no sensory kit in eight of nine libraries" — ⛔ REFUTED at any count. Two false
    absences measured. Needs a Lendery-scoped re-sweep, out of scope here.
  · Y080 Kinark's York sites — the rebuild (drop Thornhill, drop the clinician count, drop
    SLP/OT/Psychological Assessment, re-verify four sites) was not done, so no row.
  · Y398 Vaughan Public Libraries' four collections — the verifier upheld LOW on currency
    and low does not ship. Content stays on the shelf as depth.
  · Y322 Markham's no-bag-limit — REJECT as a row (no application, no gate, no decision) and
    MUST-CARRY as prose. It ships inside prog_vaughan_medical_waste_exemption's notes.
  · The Extended Health Benefit, the LTC Rate Reduction and the CWELCC camp mechanic are
    PROVINCIAL / cross-area: they render into the shared core and belong to a core batch.
  · §C in full (ten registry-currency rows, eighteen undriven providers, Mackenzie Health's
    OAP streams, YSAN's membership count, Shadow Lake, Georgina Island, March of Dimes,
    the Employment Ontario roster, Catulpa, Mary Centre, VLRC Newmarket) — UNVERIFIED, and
    shelved as unverified. Not promoted on the register's disposition.

Run from project root:  python3 scripts/add_w0p2_york_tier2_rows.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"
YORK9 = ("Vaughan|Markham|Richmond Hill|Newmarket|Aurora|King|East Gwillimbury|"
         "Georgina|Whitchurch-Stouffville")

NEW_PROGRAMS = []
NEW_RESOURCES = []

# ═══════════════════════════════════════════════════════════════════════════════════════
# §A1 — THE NINE MUNICIPAL WINDROW / SNOW ROWS (Y077)
#
# The verifier's verdict was nine rows, not the one combined row that shipped in tier 1:
# "One row would be wrong in seven of nine." The split was blocked on evidence, not on
# budget — three towns had no URL that could be stored. All three were loaded for this
# build and all three closed:
#   · Richmond Hill — the old /en/find-or-learn-about/Windrow-Clearing-Program.aspx 404
#     was a MOVE, not a discontinuation. The page is live at
#     /en/living-here/windrow-clearing-program.aspx and is in richmondhill.ca's own sitemap.
#   · Newmarket — never loaded by anyone. The windrow content is a section of the Town's
#     snow-removal page plus a full programme page on the Town's engagement site.
#   · Vaughan — vaughan.ca is browser-lane-only (403 to curl on every path, 2026-08-20).
#     Loaded in Chrome; the City's own page is stored, and the third-party directory record
#     with the wrong city on the address is not.
# The four shapes are not interchangeable and the difference is the whole answer: telling a
# York family "your town will clear your windrow" is wrong in East Gwillimbury and
# misleading in the six application-gated towns.
# ═══════════════════════════════════════════════════════════════════════════════════════

NEW_PROGRAMS += [
    {
        "program_id": "prog_vaughan_windrow_clearing",
        "name": "Windrow Clearing (City of Vaughan)",
        "short_name": "Vaughan windrow clearing",
        "plain_language_summary": (
            "In Vaughan there is nothing to apply for. The City clears the ridge of snow the "
            "plough leaves across every driveway in the city, free, automatically, whether or not "
            "anyone in the house has a disability. The machines open enough of the driveway "
            "entrance for a car to get through — not the whole driveway, and not the smaller ridge "
            "left by the sidewalk plough, which is yours to clear. Clearing follows the ploughs and "
            "is finished up to four hours after a plough has passed your street. If someone told "
            "you Vaughan has no snow help for people with disabilities, they were reading the "
            "question too narrowly: Vaughan has no programme keyed to disability because every "
            "driveway is already done."),
        "jurisdiction": "local_on", "serves_municipalities": "Vaughan",
        "administering_tier": "city",
        "administering_body": "City of Vaughan — Transportation and Fleet Management Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No gate of any kind — no diagnosis, no age, no income, no application. Verbatim from "
            "the City's own page, loaded in a browser 2026-08-20: 'As part of our winter "
            "maintenance efforts, the City offers a windrow-clearing service to all homes in "
            "Vaughan.' ⚠ A sweep recorded Vaughan as a VERIFIED ABSENCE because no programme is "
            "keyed to disability. That is literally true and it is the wrong caregiver answer. "
            "'No programme keyed to disability' and 'no help available' are different findings and "
            "only one of them is an answer."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free. No fee and no application.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.vaughan.ca/residential/roads-and-traffic/roads/winter-maintenance/windrow-clearing",
        "amount_url": "", "eligibility_url": "https://www.vaughan.ca/residential/roads-and-traffic/roads/winter-maintenance/windrow-clearing",
        "apply_url": "", "contact_url": "https://www.vaughan.ca/residential/roads-and-traffic/roads/winter-maintenance/windrow-clearing",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Service Vaughan 905-832-2281, service@vaughan.ca, 2141 Major Mackenzie Dr, Vaughan ON "
            "L6A 1T1. WHAT THE CITY ACTUALLY PROMISES, verbatim: the machines 'can only clear a "
            "portion of the driveway entrance - residual amounts of snow may be left behind'; the "
            "service 'does not clear windrows left by sidewalk plows or hardened snow, ice or the "
            "entire driveway' and 'It is your responsibility to clear the small windrow across a "
            "driveway created by sidewalk plows'; it 'is completed up to four hours after a "
            "snowplow has passed'. Delays are published for heavy snowfalls of 10 cm or more and "
            "for cars parked on the street or overhanging the curb. ⚠ A regional directory record "
            "for this service publishes 'clear about 80 per cent' — THAT FIGURE IS NOT ON THE "
            "CITY'S OWN PAGE and is not carried here. The same record publishes 'Vaughan City Hall, "
            "2141 Major Mackenzie Dr Newmarket, ON L6A 1T1' — right street, wrong city; the postal "
            "code adjudicates it (L6A is Vaughan/Maple, Newmarket is L3X/L3Y). Do not propagate "
            "either. ⚠ vaughan.ca answers only in a real browser; it returned HTTP 403 to every "
            "fetch lane on 2026-08-20, sitemap included. The URL above was read in Chrome."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_richmondhill_windrow_clearing",
        "name": "Windrow Clearing Program (City of Richmond Hill)",
        "short_name": "Richmond Hill windrow clearing",
        "plain_language_summary": (
            "Richmond Hill clears the plough ridge at the end of more than 50,000 residential "
            "driveways automatically and free — you get it unless you deliberately opt out, and "
            "the deadline to opt out is November 15 each year. There is no disability test and "
            "nothing to apply for. The City aims to clear at least one car width at the curb, "
            "starting two hours after the ploughs begin and taking up to 13 hours after the snow "
            "stops. Three things can cost you the service on the day: parking on the street, "
            "leaving waste bins at the curb on collection day, and anything left at the bottom of "
            "the driveway — a vehicle, landscaping, a basketball net, decorative stones — which "
            "means the windrow will not be cleared at all."),
        "jurisdiction": "local_on", "serves_municipalities": "Richmond Hill",
        "administering_tier": "city",
        "administering_body": "City of Richmond Hill — winter maintenance",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No gate. Universal by OPT-OUT: 'The City provides snow windrow clearing service for "
            "50,000+ local, residential driveways.' Like Vaughan, Richmond Hill has no "
            "disability-keyed programme because it does not need one."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free. Nothing to apply for; opting out is the only action.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.richmondhill.ca/en/living-here/windrow-clearing-program.aspx",
        "amount_url": "", "eligibility_url": "https://www.richmondhill.ca/en/living-here/windrow-clearing-program.aspx",
        "apply_url": "", "contact_url": "https://www.richmondhill.ca/en/living-here/windrow-clearing-program.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Access Richmond Hill 905-771-8800, access@richmondhill.ca. ⚠ THE URL MOVED AND THE "
            "OLD ONE 404s: /en/find-or-learn-about/Windrow-Clearing-Program.aspx is dead; the live "
            "page is /en/living-here/windrow-clearing-program.aspx and is in richmondhill.ca's own "
            "sitemap.xml (verified 2026-08-20). A 404 on a municipal page is a move until proven "
            "otherwise — the programme was never discontinued. OPT-OUT MECHANICS, verbatim: 'The "
            "annual deadline is November 15'; staff place 'a Richmond Hill branded reflective "
            "marker at the end of your driveway within two weeks'; 'Once you have opted out for "
            "the season, you cannot opt back in if you change your mind'; a shared driveway can be "
            "opted out by one neighbour and not the other. The City's page states that the "
            "deadline for winter 2025/26 has passed and that a request must be submitted 'every "
            "year before the start of the winter season' — so as of 2026-08-20 no 2026/27 window "
            "is published, and the November 15 date is the standing annual deadline, not a live "
            "open window. SERVICE LEVEL, verbatim: 'a minimum of one car width of the driveway at "
            "the curb'; 'we do not clear to bare pavement'; sidewalk-plough windrows 'are not part "
            "of the windrow clearing program'. Regional roads (Yonge, Bayview, 16th Ave) get no "
            "windrow service from either the City or the Region."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Opt-out only, by November 15 each year, and it must be renewed annually.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_newmarket_windrow_pilot",
        "name": "Residential Windrow Opening Pilot Program (Town of Newmarket)",
        "short_name": "Newmarket windrow pilot",
        "plain_language_summary": (
            "Newmarket is the one York town where the snow programme is means-tested as well as "
            "disability-gated, and the one with a hard cap: the first 100 eligible applicants get "
            "it and nobody else does. You qualify either as a senior 65 or over with income at or "
            "below $23,000 single or $40,000 for a household of two or more, OR as a person with a "
            "disability who receives ODSP or a disability amount under the Social Assistance "
            "Reform Act. Either way every adult 18 or over in the home must be unable to clear "
            "snow. The window is short — the last published one ran September 1 to 30 for the "
            "winter that followed — so this is a diary item, not something to look at when it "
            "snows. Apply online at heynewmarket.ca/Windrows or on paper at 395 Mulock Drive."),
        "jurisdiction": "local_on", "serves_municipalities": "Newmarket",
        "administering_tier": "city",
        "administering_body": "Town of Newmarket — Public Works Services",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "low_income_or_senior_or_physical_disability",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "TWO ROUTES, verbatim from the Town's programme page, loaded 2026-08-20: 'Seniors (65 "
            "years or older) who demonstrate a financial limitation' — proof of age plus an Income "
            "Tax Assessment Notice showing 'income of $23,000 or less' for one person or '$40,000 "
            "or less' for a family of two or more; and 'Person with a disability that demonstrates "
            "a financial limitation. Must provide one of the following information: Ontario "
            "Disability Support Program (ODSP) Or in receipt of disability amounts under the "
            "Social Assistance Reform Act'. ⭐ The disability route needs NO income document — ODSP "
            "receipt IS the financial test. ⚠ THE WHOLE-HOUSEHOLD GATE, verbatim: 'All applicants "
            "must confirm there are no able-bodied persons aged 18 or older in the dwelling capable "
            "of clearing snow.' A disabled parent living with a healthy 18-year-old does not "
            "qualify."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Free to the approved applicant, but rationed: 'a maximum of 100 approved applications "
            "on a first come, first serve basis'. Service level is about 75% of each residential "
            "driveway, with residual snow left on the apron and boulevard."),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.heynewmarket.ca/Windrows",
        "amount_url": "", "eligibility_url": "https://www.heynewmarket.ca/Windrows",
        "apply_url": "https://www.heynewmarket.ca/Windrows",
        "contact_url": "https://www.newmarket.ca/roads-transportation/roads-sidewalks/snow-removal",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Customer Service 905-895-5193, info@newmarket.ca, Municipal Offices 395 Mulock Drive "
            "(Mon-Thu 8:30-4:30, Fri 8:30-4). ⏰ TENSE, STATED HONESTLY: the only window Newmarket "
            "has published is 'Applications will be accepted from September 1 to September 30, "
            "2025' for a pilot running 'from November 15, 2025, to March 31, 2026'. As of "
            "2026-08-20 the Town has not published a 2026/27 window or said whether the pilot "
            "continues. Treat September as the month to check and call before relying on it — do "
            "not tell a family the window is open. EXCLUSIONS, verbatim: sidewalk windrows are not "
            "included; 'Properties with curb-faced sidewalks or over-curb parking (e.g., Bondi "
            "Ave.) may not be serviced'; no driveways on regional roads or commercial, industrial, "
            "institutional, high-rise, multi-residential, private roads, rear lanes or roads under "
            "development. Service runs only when ploughing starts (over 6 cm) and may take up to "
            "24 hours after ploughing finishes; a declared significant weather event delays it. "
            "⚠ A TENANT NEEDS THEIR LANDLORD: 'if you are a tenant, you will be required to submit "
            "a legal waiver signed by you and your landlord'. Applicants also sign a waiver of "
            "claims for property damage. ⭐ Newmarket's $23,000/$40,000 thresholds are the same "
            "pair used by York Region's Low-Income Seniors and Persons with Disabilities tax "
            "relief programme (prog_york_property_tax_deferral_pwd) — a family that has one "
            "document ready has the other."),
        "action_url": "https://www.heynewmarket.ca/Windrows", "appeal_window": "",
        "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": (
            "Annual application window; last published September 1-30 for the following winter. "
            "Capped at 100 approved applicants, first come first served."),
        "program_mechanics": "",
    },
]

NEW_PROGRAMS += [
    {
        "program_id": "prog_aurora_windrow_removal",
        "name": "Windrow Removal Program (Town of Aurora)",
        "short_name": "Aurora windrow removal",
        "plain_language_summary": (
            "Aurora will clear the plough ridge at the end of your driveway if you apply and "
            "qualify — and it is the only town in York that charges for it: $200 per household, "
            "non-refundable. You qualify if you are 65 or over, or if you are under 65 and every "
            "single person at the address over 16 is unable to remove snow. Proof is either a "
            "provincial disability permit or a note on a doctor's letterhead. The application "
            "window is roughly the start of October to the start of November, so it is a diary "
            "item. Call Access Aurora at 905-727-1375."),
        "jurisdiction": "local_on", "serves_municipalities": "Aurora",
        "administering_tier": "city", "administering_body": "Town of Aurora — Operational Services",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|any",
        "diagnosis_gate_notes": (
            "⚠ WHOLE-HOUSEHOLD GATE, verbatim from the Town's page: 'If you are under 65 years of "
            "age and all occupants of the address over the age of 16 are unable to remove snow.' "
            "Aurora's household floor is 16 — lower than Georgina's 12-and-over rule reads and "
            "lower than Newmarket's 18 — so a disabled parent living with a healthy 16-year-old is "
            "ineligible. Proof, verbatim: 'The applicant must provide a provincial disability "
            "permit or a note from a doctor (on doctors letterhead).'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "⚠ NOT FREE: '$200 non-refundable fee per household' — the only York windrow service "
            "with a charge. Eight of the nine towns charge nothing."),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.aurora.ca/town-services/roads-and-traffic/winter-maintenance/windrow-removal-pilot-program/",
        "amount_url": "", "eligibility_url": "https://www.aurora.ca/town-services/roads-and-traffic/winter-maintenance/windrow-removal-pilot-program/",
        "apply_url": "https://www.aurora.ca/town-services/roads-and-traffic/winter-maintenance/windrow-removal-pilot-program/",
        "contact_url": "https://www.aurora.ca/town-services/roads-and-traffic/winter-maintenance/windrow-removal-pilot-program/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Access Aurora 905-727-1375, 100 John West Way. ⏰ The published window is Oct 2 to "
            "Nov 1; as of 2026-08-20 it is not open. It is the third of the four York windows to "
            "open, after King and Newmarket, and the windows do not overlap. ⚠ The Town's own page "
            "still calls it a pilot programme, so its continuation is a year-to-year decision — "
            "confirm before counting on it. Aurora also runs the assisted waste collection service "
            "(prog_aurora_assisted_collection) and Inclusion Services "
            "(prog_aurora_inclusion_services); one call to Access Aurora reaches all three."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Annual application window, published as October 2 to November 1.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_georgina_snow_clearing_assistance",
        "name": "Snow Clearing Assistance Program (Town of Georgina)",
        "short_name": "Georgina snow clearing assistance",
        "plain_language_summary": (
            "Georgina will clear your windrow free if the whole household qualifies, and you have "
            "to apply again every single year — an approval does not carry over. The test is "
            "applied to everyone in the house over 12: each of them must be either 65 or over, or "
            "under 65 with a doctor's note or a Functional Abilities Form saying they cannot "
            "shovel. That means one healthy teenager in the home ends the application. Georgina "
            "does not publish a deadline the way most York towns do; its page says to check back "
            "in the fall. Call 905-476-4301."),
        "jurisdiction": "local_on", "serves_municipalities": "Georgina",
        "administering_tier": "city", "administering_body": "Town of Georgina — Operations Division",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|any",
        "diagnosis_gate_notes": (
            "⚠ WHOLE-HOUSEHOLD GATE, verbatim and unparaphrased because paraphrase loses the "
            "answer: 'Households are eligible if each person over the age of 12 meets one of the "
            "following requirements: 65 years of age or older, or Under 65 years of age and have a "
            "formal doctor's note or Functional Abilities Form (FAF) identifying they are unable "
            "to shovel snow. Applicants must reapply every year to receive the service.' The "
            "household floor of 12 is the lowest in York."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.georgina.ca/living-here/roads-and-sidewalks/winter-maintenance-and-snow-removal",
        "amount_url": "", "eligibility_url": "https://www.georgina.ca/living-here/roads-and-sidewalks/winter-maintenance-and-snow-removal",
        "apply_url": "https://www.georgina.ca/living-here/roads-and-sidewalks/winter-maintenance-and-snow-removal",
        "contact_url": "https://www.georgina.ca/living-here/roads-and-sidewalks/winter-maintenance-and-snow-removal",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Town of Georgina 905-476-4301, 26557 Civic Centre Road, Keswick L4P 3G1. ⏰ NO "
            "PUBLISHED DEADLINE. Georgina's page says to check back in the fall and names no date "
            "— and a deadline must not be inferred from its neighbours, eight of which publish "
            "September 30 for the separate tax-deferral programme. The re-apply-every-year rule is "
            "published; the date you must do it by is not. ⚠ The Functional Abilities Form is the "
            "same instrument used for return-to-work assessments; a family doctor will know it, "
            "and Georgina accepts a plain doctor's note instead."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Re-application required every year. No deadline is published on the Town's page.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_king_senior_snow_removal",
        "name": "Senior Snow Removal Assistance Program (Township of King)",
        "short_name": "King snow removal assistance",
        "plain_language_summary": (
            "King's own page will tell you twice that there is no help, and then tell you there "
            "is. The sentence 'The Township does not have a windrow clearing program' sits above "
            "the one that matters: the Township can provide snow removal services to senior "
            "citizens and to people with disabilities. It is not a windrow service — it is "
            "assisted snow removal, and you apply. King's window opens earliest in York, "
            "historically late August, and runs to late October, so it is the first of the nine to "
            "diarise. Call ServiceKING at 905-833-5321."),
        "jurisdiction": "local_on", "serves_municipalities": "King",
        "administering_tier": "city", "administering_body": "Township of King — Public Works",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Both sentences are on king.ca/SnowRemoval today and the order on the page is the trap: "
            "'The Township does not have a windrow clearing program' comes first and is about the "
            "general population; 'How do I sign up for the Senior Snow Removal Assistance Program? "
            "The Township of King can assist by providing services to senior citizens and persons "
            "with disabilities' comes after. A caregiver reading top-down concludes no help exists "
            "and stops. Lead with the second sentence and explain the first."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No fee is published on the Township's page.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.king.ca/SnowRemoval", "amount_url": "",
        "eligibility_url": "https://www.king.ca/SnowRemoval",
        "apply_url": "https://www.king.ca/SnowRemoval",
        "contact_url": "https://www.king.ca/SnowRemoval",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "ServiceKING 905-833-5321, 2585 King Road, King City L7B 1A1. ⏰ WINDOW, and it is the "
            "one to diarise first: King's published window runs from about August 25 to October 24. "
            "Its page said on 2026-08-20 that the 'application period for the 2025-2026 Senior Snow "
            "Removal Program is now closed' and announced no 2026-2027 window — so as of that date "
            "ZERO of York's nine windows were open, and King's is the first to open. ⚠ The "
            "eligibility detail beyond 'senior citizens and persons with disabilities' is not "
            "published; ask ServiceKING what proof is needed when the window opens. King also runs "
            "the Inclusion Membership (prog_king_inclusion_membership), which is a separate "
            "programme with its own annual form."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Annual window, historically opening about August 25 and closing about October 24.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_markham_windrow_assistance",
        "name": "Snow Windrow Removal Assistance Program (City of Markham)",
        "short_name": "Markham windrow assistance",
        "plain_language_summary": (
            "Markham is the only York municipality that sets its age floor at 60 rather than 65, "
            "and that matters: the whole household has to be 60 or over, OR anyone in the house "
            "between 12 and 60 has to produce a current doctor's certificate saying they are "
            "physically unable to clear snow. So the disability route in Markham covers ages 12 to "
            "60 — squarely the ages most other towns leave out. The City describes the programme "
            "as being for disabled and older adults maintaining road access from their driveways. "
            "Call 905-477-7000."),
        "jurisdiction": "local_on", "serves_municipalities": "Markham",
        "administering_tier": "city", "administering_body": "City of Markham — Operations",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|any",
        "diagnosis_gate_notes": (
            "⚠ WHOLE-HOUSEHOLD GATE with York's only age-60 floor, verbatim: 'To qualify for this "
            "program, all individual(s) residing in the household must be 60 years or older (proof "
            "of age is required)' and 'If any members of the household are between the ages of 12 "
            "years and 60 years, a current and valid doctor's certificate confirming they are "
            "physically unable to clear snow must be provided.' Purpose, verbatim: 'The City of "
            "Markham's Snow Windrow Removal Assistance Program is designed to help disabled and "
            "older adults (60 years or older) maintain road access from their driveways during the "
            "winter season.' Note 'physically unable' — the certificate is about physical capacity."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No fee is published on the City's page.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.markham.ca/neighbourhood-services/roads-sidewalks/winter-road-services",
        "amount_url": "", "eligibility_url": "https://www.markham.ca/neighbourhood-services/roads-sidewalks/winter-road-services",
        "apply_url": "https://www.markham.ca/neighbourhood-services/roads-sidewalks/winter-road-services",
        "contact_url": "https://www.markham.ca/neighbourhood-services/roads-sidewalks/winter-road-services",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Markham Contact Centre 905-477-7000, 101 Town Centre Boulevard. ⏰ Markham publishes "
            "no application window on this page and none of the four dated York windows is "
            "Markham's — ask when you call. ⭐ MARKHAM'S 60 FLOOR IS THE FIND: every other York "
            "town that gates by age uses 65 (or 16/18 for the able-bodied-occupant test). A "
            "58-year-old with a disability and a 62-year-old spouse can qualify in Markham on the "
            "medical route where the same household would be refused elsewhere. ⚠ Markham also has "
            "no bag limit on garbage at all — see prog_vaughan_medical_waste_exemption's notes "
            "before telling a Markham family they have no medical-waste exemption."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Annual; the City publishes no application window on the winter road services page.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_ws_windrow_clearing",
        "name": "Windrow Clearing Service (Town of Whitchurch-Stouffville)",
        "short_name": "Whitchurch-Stouffville windrow clearing",
        "plain_language_summary": (
            "Whitchurch-Stouffville clears windrows free for seniors and for physically challenged "
            "residents — but only where there is no able-bodied person living in the household. "
            "That single clause is the one that decides most applications, and the Town states it "
            "plainly. The Town's page says to check back in the fall for the application, so this "
            "is a late-summer diary item. Call (905) 640-1900 or email "
            "customer.service@townofws.ca."),
        "jurisdiction": "local_on", "serves_municipalities": "Whitchurch-Stouffville",
        "administering_tier": "city",
        "administering_body": "Town of Whitchurch-Stouffville — Public Works",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|any",
        "diagnosis_gate_notes": (
            "⚠ WHOLE-HOUSEHOLD GATE, verbatim: 'The Town provides a windrow snow clearing service "
            "to seniors and physically challenged residents where there is no able-bodied person "
            "living in the household at no cost.' The Town sets no age for 'able-bodied' — unlike "
            "Georgina (12), Aurora (16), Newmarket (18) and Markham (60) — so ask what it means in "
            "your household rather than assuming. 'Physically challenged' is the Town's own wording "
            "and it points at physical capacity, not at a diagnosis category."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free — 'at no cost' in the Town's own sentence.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.townofws.ca/live/roads-parking-and-traffic/winter-roads/windrow-clearing/",
        "amount_url": "", "eligibility_url": "https://www.townofws.ca/live/roads-parking-and-traffic/winter-roads/windrow-clearing/",
        "apply_url": "https://www.townofws.ca/live/roads-parking-and-traffic/winter-roads/windrow-clearing/",
        "contact_url": "https://www.townofws.ca/live/roads-parking-and-traffic/winter-roads/windrow-clearing/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Town of Whitchurch-Stouffville (905) 640-1900, customer.service@townofws.ca, 111 "
            "Sandiford Drive, Stouffville L4A 0Z8. ⏰ The Town publishes no dated window and says "
            "to check back in the fall. ⚠ CURRENCY IS THE WEAK LEG ON townofws.ca GENERALLY: the "
            "only site-level signal is a footer copyright, so treat dated details as needing a "
            "call. The Town also keeps assistive devices at its facilities "
            "(prog_ws_assistive_devices) and its library runs accessibility services but no home "
            "delivery (prog_ws_library_accessibility)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Annual; no dated window is published, the Town says to check back in the fall.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_eg_snow_removal_grant",
        "name": "Snow Removal Financial Assistance Program (Town of East Gwillimbury)",
        "short_name": "East Gwillimbury snow removal grant",
        "plain_language_summary": (
            "East Gwillimbury is the one York town that clears nothing. It gives you $150 back "
            "after you have hired and paid a contractor yourself — so you need the money up front "
            "and a contractor you can find. There are only 75 grants. You qualify at 65 or over at "
            "the date of application, or as an applicant with a permanent physical disability. "
            "Read that wording carefully: it says permanent and it says physical, so a "
            "developmental disability or a serious mental illness does not obviously qualify. Call "
            "905-478-4282."),
        "jurisdiction": "local_on", "serves_municipalities": "East Gwillimbury",
        "administering_tier": "city",
        "administering_body": "Town of East Gwillimbury",
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "⚠ NARROWER THAN 'DISABILITY', verbatim from the Town's page: 'Be 65 years of age or "
            "older at the date of application or be an applicant with a permanent physical "
            "disability.' Both adjectives are load-bearing and neither may be softened: permanent "
            "excludes a temporary injury, physical excludes a developmental or mental-health-only "
            "case. This is the narrowest disability wording of the nine York snow programmes."),
        "typical_annual_value_low": "150", "typical_annual_value_high": "150",
        "typical_annual_value_notes": (
            "'$150 financial grant', and '75 grants are available' — the Town's own page, "
            "2026-08-20. ⚠ A third-party directory record says 150 grants; that figure is stale, "
            "take 75. Registries are good evidence of existence and catchment and weak evidence of "
            "currency. ⚠ It is a REIMBURSEMENT: the household pays a contractor first and claims "
            "afterwards, so a family with no cash to lay out cannot use it."),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.eastgwillimbury.ca/en/municipal-services/snow-removal-financial-assistance-program.aspx",
        "amount_url": "https://www.eastgwillimbury.ca/en/municipal-services/snow-removal-financial-assistance-program.aspx",
        "eligibility_url": "https://www.eastgwillimbury.ca/en/municipal-services/snow-removal-financial-assistance-program.aspx",
        "apply_url": "https://www.eastgwillimbury.ca/en/municipal-services/snow-removal-financial-assistance-program.aspx",
        "contact_url": "https://www.eastgwillimbury.ca/en/municipal-services/snow-removal-financial-assistance-program.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Town of East Gwillimbury 905-478-4282, Civic Centre, 19000 Leslie Street, Sharon L9N "
            "0H9. ⭐ THIS IS WHY THE NINE TOWNS ARE NINE ROWS: an answer that says 'your town will "
            "clear your windrow' is simply false here, and a family that waits for a truck gets "
            "nothing. The Town's page calls it a pilot. 75 grants against nine towns' worth of "
            "demand makes early application the whole strategy. East Gwillimbury also runs the "
            "accessible parking exemption (prog_eg_accessible_parking_exemption) and a "
            "water/wastewater bill deferral (prog_eg_water_wastewater_deferral)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Annual; capped at 75 grants of $150, paid after the resident pays a contractor.",
        "program_mechanics": "",
    },
]

# ═══════════════════════════════════════════════════════════════════════════════════════
# §A2 — THE REGION'S OWN SOCIAL-WORK AND CHILD-CARE LAYER
# Y143 was shelved as EVIDENCE, not budget: nobody had loaded the york.ca page it lives on.
# That page was loaded for this build (HTTP 200, 27,266 chars of body) and every quoted
# sentence below was matched against today's body. Y151/Y152/Y153 were verified to the bar
# on 2026-08-20 and shelved for room only.
# ═══════════════════════════════════════════════════════════════════════════════════════

NEW_PROGRAMS += [
    {
        "program_id": "prog_york_child_care_fee_subsidy",
        "name": "Child Care Fee Subsidy — including the exceptional-circumstance (special needs) route (York Region)",
        "short_name": "York Child Care Fee Subsidy",
        "plain_language_summary": (
            "Most child-care subsidies require the parent to be working or studying. York's does "
            "not have to be. The Region accepts a third reason for needing care: an exceptional "
            "circumstance in the child or in the parent — a physical or social/emotional need that "
            "requires the child to be in child care. So a parent who is not working because they "
            "are caring for a disabled child, or who cannot work because of their own disability, "
            "can qualify on that basis alone. Two clocks decide whether you keep it: you have 60 "
            "days from applying to upload your Notice of Assessment or Canada Child Benefit "
            "notice or the application is declined, and 15 business days to appeal any decision. "
            "It is for children under 13 and there is a waitlist. Apply through the Children's "
            "Services Portal or call the KIDS Line at 1-888-703-KIDS (5437)."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services (Children's Services)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "12", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "household_income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "⭐ THE DISABILITY DOOR INVERTS THE USUAL RULE, verbatim from york.ca, read 2026-08-20: "
            "'Parents/caregivers must have a need during child care hours due to: Being employed "
            "Attending an educational or training program Having an exceptional circumstance (in "
            "child or parent) such as a physical or social/emotional need that requires the child "
            "to be in child care.' Everywhere else the family needs a job to get child care; here "
            "the need can be the disability itself, in EITHER the child or the parent. The Region "
            "publishes a matching form on the same page — 'Form CCS 6: Verification for Need for "
            "Child Care - Special Needs, Significant Risk or Exceptional Circumstances' "
            "(york.ca/media/100431/download). Base eligibility, verbatim: 'Live in York Region Have "
            "children younger than 13 years of age File their income tax return every year Meet "
            "financial eligibility requirements of the provincial income test.' Not eligible: "
            "temporary residents with no requirement to file taxes in Canada; tourists, visitors "
            "and people under an active deportation or exclusion order or arrest warrant."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Income limits published on the page, 2026-08-20: 2 persons $43,000 - 3 $53,000 - 4 "
            "$61,000 - 5 $68,000 - 6 $74,500 - 7 $80,500. The daily parent fee comes off the "
            "provincial income test and the Region publishes a calculator. Full-day care is "
            "subsidised for infants, toddlers and preschoolers; families with school-age children "
            "(ages 3.8 to 12) get before/after school care on instructional days plus full days on "
            "PA days and school breaks where the child is enrolled year-round."),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "Child Care and Early Years Act, 2014",
        "overview_url": "https://www.york.ca/support/financial-assistance/child-care-fee-subsidy",
        "amount_url": "https://www.york.ca/support/financial-assistance/child-care-fee-subsidy",
        "eligibility_url": "https://www.york.ca/support/financial-assistance/child-care-fee-subsidy",
        "apply_url": "https://www.york.ca/support/financial-assistance/child-care-fee-subsidy",
        "contact_url": "https://www.york.ca/support/financial-assistance/child-care-fee-subsidy",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "KIDS Line 1-888-703-KIDS (5437), Mon-Fri 8:30-4:30; Ontario Works recipients go "
            "through their caseworker or Access York 1-877-464-9675. ⏰ TWO CLOCKS, both verbatim "
            "and both able to end the claim: 'upload your most recent Notice of Assessment or "
            "Canada Child Benefit Notice to the portal within 60 days or the application will be "
            "declined'; and 'You have the right to appeal decisions related to Child Care Fee "
            "Subsidy Submit the review appeal request form within 15 business days of receiving "
            "the decision' (Form CCS 24, york.ca/media/73621/download). PRIORITY, verbatim: "
            "'Priority is given to: Families who meet priority consideration criteria such as when "
            "the health and well-being of a child is at risk' — a disabled child at risk is a "
            "priority case, not just an eligible one, and that is worth saying out loud when "
            "applying. WAITLIST IS REAL: once the application and documents are in, 'you will be "
            "placed on a fee subsidy waitlist'. Apply through the Children's Services Portal "
            "(account required; existing clients reapply through Access York). ⚠ WHY THIS ROW "
            "EXISTS SEPARATELY FROM THE REGION'S CHILDREN'S DISABILITY SERVICES: York Region Early "
            "Intervention Services (loc_york_eis) delivers the therapy side; this is the money "
            "side, on a different page, in a different department, with different forms. A family "
            "routed to one is not told about the other."),
        "action_url": "https://www.york.ca/support/financial-assistance/child-care-fee-subsidy",
        "appeal_window": "15 business days from receiving the decision, using Form CCS 24 (review appeal request).",
        "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": (
            "Annual eligibility review; income tax return must be filed on time every year. "
            "Documents due within 60 days of application or it is declined."),
        "program_mechanics": "",
    },
    {
        "program_id": "prog_york_housing_social_work",
        "name": "Housing York Inc. Social Work Program (also called the Social Work Program for Housing York Inc. Residents, and York Region's Community Housing Social Worker Program)",
        "short_name": "Housing York social work",
        "plain_language_summary": (
            "If you live in a Housing York Inc. building, the Region has social workers for you — "
            "at no cost, with no age limit, and a caregiver can make the referral. They do the "
            "work that keeps a tenancy from collapsing: psycho-social assessment, case management, "
            "counselling, referrals, and advocating for your physical and mental health needs. "
            "They also help with hoarding and clutter, which almost nothing else will touch, and "
            "with preventing eviction. One honest boundary, in the Region's own words: someone "
            "whose main diagnosis is a severe mental illness may be better served by a mental "
            "health case manager. Call 1-877-464-9675 ext. 73433 or email CISS.Intake@york.ca."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services (Housing Services)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Eligibility, verbatim from the Region's own intake form (form 23-2056): 'Households "
            "must: Reside in a Housing York Inc. building; Consent to service and participate in "
            "service plans.' NO age limit and NO income test — the tenancy is the gate. Disability "
            "hook, verbatim: supports offered 'when managing situations, such as: Mental health "
            "concerns; Complex family dynamics; Tenant conflict; System navigation; Eviction "
            "prevention; Hoarding, clutter, housekeeping', and from the brochure 'Advocating for "
            "client needs, including for physical and mental health supports'. ⚠ THE REGION'S OWN "
            "BOUNDARY, verbatim, and it stops a wrong referral: 'People with severe primary mental "
            "health diagnosis may be better served by a mental health case manager or healthcare "
            "provider.' That route is YSSN Streamlined Access."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "Housing Services Act, 2011",
        "overview_url": "https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents",
        "amount_url": "", "eligibility_url": "https://www.york.ca/media/121771/download?attachment",
        "apply_url": "https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents",
        "contact_url": "https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Intake Representative 1-877-464-9675 ext. 73433, CISS.Intake@york.ca, fax "
            "905-830-5023. ⚠ THREE NAMES FOR ONE PROGRAMME and all three are live today, so all "
            "three are in this row's name field: the Region's page heading is 'Housing York Inc. "
            "Social Work Program', the brochure's heading is 'Social Work Program for Housing York "
            "Inc. Residents', and the brochure PDF's own /Title is 'York Region's Community "
            "Housing Social Worker Program'. ⛔ NEVER SHIP 'Housing Support Services (HSS)' — an "
            "earlier sweep recorded that name and it appears on NEITHER source today. ⭐ A "
            "CAREGIVER CAN REFER DIRECTLY: the intake form's own list of accepted referral sources "
            "is 'Self - Family Member - Caregiver - Housing York Inc. - Housing Access Unit - Rent "
            "Supplement Program - Agency/Other'. One form (23-2056, york.ca/media/101391/download) "
            "covers this programme, the Community Housing Family Support Worker Program and CISS — "
            "tick the right box. CRISIS BOUNDARY, published: 'Anyone experiencing a mental health "
            "crisis should call 1-855-310-COPE (2673).' CURRENCY: first-party and dated — the "
            "brochure at york.ca/media/121771/download?attachment carries /CreationDate and "
            "/ModDate 2025-03-03 and doc code 24-HS4-243. ⚠ york.ca HTML pages return a "
            "Last-Modified of the moment they are fetched, so York currency comes from the /media/ "
            "PDFs, never from the page."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_york_community_housing_fsw",
        "name": "Community Housing Family Support Worker Program (York Region)",
        "short_name": "York Community Housing FSW",
        "plain_language_summary": (
            "This is a free benefits-navigator, run by York Region, for households in community "
            "housing — and almost nobody knows it exists. The worker helps you apply for tax "
            "credits, file taxes, apply for income supports, and get your household expenses down: "
            "phone, cable, utilities. They also work on keeping you housed. There is no age limit "
            "and no disability requirement. One condition catches people out: the Region's own "
            "intake form says the household must NOT be receiving Ontario Works. Call "
            "1-877-464-9675 ext. 73433 or email CISS.Intake@york.ca."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services (Housing Services)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "⚠ NO DISABILITY GATE AND NO DISABILITY PROSE — this row is carried because the "
            "SERVICE is benefits navigation for households that overwhelmingly include disabled "
            "members, not because the programme names disability. Eligibility, verbatim from the "
            "Region's intake form (23-2056): 'Households must: Live in York Region; Not receive "
            "Ontario Works; Have financial or program navigation concerns; Consent to service.' "
            "⚠ THE CATCHMENT CONTRADICTS ITSELF ACROSS THE REGION'S OWN TWO SOURCES AND IT IS NOT "
            "RESOLVED: the web page says the service is for 'individuals and families who live in "
            "community housing across York Region'; the intake form says only 'Live in York "
            "Region', with no housing condition. That difference decides whether a private-market "
            "York family with a disabled member can use it. Ask on the phone; do not assume "
            "either."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "Housing Services Act, 2011",
        "overview_url": "https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents",
        "amount_url": "", "eligibility_url": "https://www.york.ca/media/121776/download?attachment",
        "apply_url": "https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents",
        "contact_url": "https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Intake 1-877-464-9675 ext. 73433, CISS.Intake@york.ca, fax 905-830-5023; same form "
            "23-2056 as the Housing York social work programme and CISS. WHAT IT ACTUALLY DOES, "
            "verbatim: 'system navigation, financial education training, income benefits education "
            "and financial assessments to individuals and families who live in community housing'; "
            "'Applying for tax credits, filing taxes and applying for income supports, such as "
            "Canada Pension Plan (CPP), Old Age Security (OAS) and Guaranteed Income Supplement "
            "(GIS)'; 'Advocating to lower household expenses, such as phone, cable or utilities'; "
            "'Keeping individuals and families in their homes and eviction prevention'. ⚠ NOTE "
            "WHAT IS NOT ON THAT LIST: ODSP and the Disability Tax Credit are not named. The "
            "income supports the Region's own benefits navigator advertises are the seniors' set. "
            "A family whose adult child is on ODSP should say so explicitly rather than assume the "
            "worker will raise it. CONFIDENCE IS MEDIUM DELIBERATELY: the programme is real and "
            "first-party dated (brochure york.ca/media/121776/download?attachment, last modified "
            "2024-10-18), but the catchment contradiction above is unresolved and there is no "
            "disability prose. ⚠ 'Not receive Ontario Works' is an unusual exclusion — a household "
            "on OW gets navigation from its OW caseworker instead."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_york_ciss",
        "name": "Client Intervention and Support Services (CISS) — York Region",
        "short_name": "York CISS",
        "plain_language_summary": (
            "CISS is for people 60 and over, so for most families reading this it will not apply "
            "yet — say that first, because the programme's own materials bury the age. For someone "
            "who is 60 to 65, it is free in-home help from York Region aimed at delaying or "
            "avoiding a move into long-term care: in-home assessment, case management, "
            "counselling, referrals, and advocating on the person's behalf. It also names support "
            "for family members and caregivers. You must live in York Region and not already be in "
            "long-term care. Call 1-877-464-9675 ext. 73433 or email CISS.Intake@york.ca."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "60", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "⚠ THE AGE GATE IS THE FIRST FACT, not a footnote, verbatim: 'These services are "
            "available to seniors 60 years of age or older who live in York Region.' Against V1's "
            "population that leaves a 60-65 sliver in frame and the 0-59 majority out — a row that "
            "buries the gate over-promises to almost everyone who reads it. Full eligibility, "
            "verbatim from the intake form: 'Households must: Live in York Region; Not live in "
            "long-term care; Be 60 years of age or over; Consent to service.' No diagnosis gate."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents",
        "amount_url": "", "eligibility_url": "https://www.york.ca/media/104416/download?attachment",
        "apply_url": "https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents",
        "contact_url": "https://www.york.ca/health/seniors-services/support-services-seniors-and-housing-residents",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Intake 1-877-464-9675 ext. 73433, CISS.Intake@york.ca, fax 905-830-5023, form "
            "23-2056. PURPOSE, verbatim: it 'can help older adults delay or avoid placement in "
            "long-term care by providing in-home assessments, case management, counselling, "
            "referrals, psychoeducation, and support advocating for a client's needs'. The "
            "brochure names 'Support for family members/caregivers' among its areas of assistance. "
            "⭐ ITS INTAKE ASSESSMENT IS A DISABILITY ASSESSMENT IN ALL BUT NAME — the form asks "
            "about bathing, dressing, eating, toileting, foot care and mobility with 'If yes, list "
            "the aids used'; about managing money and medication; about memory problems, "
            "Parkinson's, stroke and mental health; and asks directly 'Does the client have any of "
            "the following impairments?: Visual - Hearing - Speech'. For a 60-to-65-year-old with "
            "a disability, this is a disability service that happens to be filed under seniors. "
            "CURRENCY: first-party and dated — brochure /CreationDate and /ModDate 2025-01-07. "
            "SHIPPED THIN ON PURPOSE: the depth is real but the population overlap is a five-year "
            "band, so this row leads with the gate and stops."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

# ═══════════════════════════════════════════════════════════════════════════════════════
# §A3 — THE SCHOOL BOARDS AND THE TRANSITION LADDER (YRDSB / YCDSB)
# All verified 2026-08-20; only Project SEARCH shipped in tier 1. The ladder's entry rung is
# the Work Experience Program (15-21), then PEAK, then Project SEARCH — ship them in that
# order because that is the order a family climbs them.
# ⚠ YRDSB CONTRADICTS ITSELF ON PEAK'S ELIGIBILITY AND BOTH SIDES SHIP. Do not pick a side.
# ═══════════════════════════════════════════════════════════════════════════════════════

NEW_PROGRAMS += [
    {
        "program_id": "prog_yrdsb_work_experience",
        "name": "Work Experience Program (York Region District School Board)",
        "short_name": "YRDSB Work Experience Program",
        "plain_language_summary": (
            "This is the first rung of YRDSB's work ladder and the only one with a published age "
            "band: 15 to 21. It is for students in Special Education programs in a non-credit "
            "Secondary School Community Class, and it gives them hands-on experience in the "
            "community with job coaching from school support staff, building communication, "
            "independence and work skills. There is no form for a parent to fill in and no "
            "central office to phone. The board's own instruction is to speak to the Special "
            "Education Department at your local secondary school."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region District School Board — Special Education",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "15", "age_max": "21", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim from the board's page, © 2026: 'The Work Experience Program provides: an "
            "opportunity for students in Special Education Programs to develop communication, "
            "independence and work skills in the community - hands-on experience for students (15 "
            "to 21 years of age) in non-credit earning Secondary School Community Class - job "
            "coaching, by school support staff'. No diagnosis list; the gate is placement in a "
            "Special Education program and a non-credit Community Class, which is itself decided "
            "by the board's identification process."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No fee — it is part of the student's school program.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "Education Act, R.S.O. 1990, c. E.2",
        "overview_url": "https://www2.yrdsb.ca/student-support/special-education/work-experience-program",
        "amount_url": "", "eligibility_url": "https://www2.yrdsb.ca/student-support/special-education/work-experience-program",
        "apply_url": "https://www2.yrdsb.ca/student-support/special-education/work-experience-program",
        "contact_url": "https://www2.yrdsb.ca/student-support/special-education/work-experience-program",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Route, verbatim: 'For more information on the Work Experience Program speak to "
            "Special Education Department at your local secondary school.' Board line 905-727-0022; "
            "Special.Ed@yrdsb.ca. ⭐ ORDER MATTERS: this is the ENTRY rung. PEAK "
            "(prog_yrdsb_peak) sits above it with a November 15 referral deadline and an "
            "independence screen, and Project SEARCH (prog_york_project_search) sits above that "
            "with a single York host site. A family told about Project SEARCH first often does not "
            "qualify for it yet. ⚠ The board's page chrome carries a link to yorkworks.ca, which "
            "is a dead service on a live domain — do not follow or store it."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_yrdsb_peak",
        "name": "PEAK — Practical Employment and Academic Knowledge (York Region District School Board)",
        "short_name": "YRDSB PEAK",
        "plain_language_summary": (
            "PEAK is YRDSB's work-placement program for students in their last two years of "
            "secondary school: a quarter of the time in class and three quarters on a community "
            "work placement, at one of three sites — Thornhill Secondary School, Richmond Green "
            "Secondary School and Huron Heights Secondary School. Two things decide whether your "
            "child can get in, and neither is obvious. First, families cannot refer: a classroom "
            "teacher and the Work Experience Transition Coordinator do it, and the profile has to "
            "reach the Student Services Coordinator no later than November 15 for the following "
            "school year. Second, the board asks that the student be able to work and travel on "
            "transit independently — which rules out a student who needs a support person or "
            "door-to-door transport. And the board's two pages do not agree on who qualifies, so "
            "ask the school directly rather than reading either one."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region District School Board — Special Education",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "", "age_max": "21", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "intellectual_disability|developmental_disability|autism",
        "diagnosis_gate_notes": (
            "⚠⚠ THE BOARD CONTRADICTS ITSELF AND BOTH SIDES ARE CARRIED HERE. Its web page says a "
            "candidate has 'an identification of a Mild Intellectual Disability or Developmental "
            "Disability or Autism'. Its own PEAK brochure PDF says 'Identified with an "
            "Intellectual Disability or Autism'. 'Developmental Disability' is on the page and not "
            "in the brochure, so a student identified with a Developmental Disability but not an "
            "Intellectual Disability qualifies on one board source and not the other. DO NOT PICK "
            "A SIDE — name the conflict and send the family to the school to settle it. ⚠ THE "
            "FUNCTIONAL SCREEN TRAVELS WITH THE ELIGIBILITY, verbatim from the brochure: 'Entering "
            "the last two years of secondary school, able to work and transit independently.' A "
            "student who needs a support person or door-to-door transit is excluded by that "
            "sentence, whatever their identification says. ⚠ The two sources also differ on hours: "
            "the page says '4-5 hours per day 5 days per week', the brochure says 'four hours per "
            "day and four or five days a week'."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No fee — it is part of the student's school program.",
        "application_lifecycle": "annual", "renewal_interval_years": "",
        "legislation_reference": "Education Act, R.S.O. 1990, c. E.2",
        "overview_url": "https://www2.yrdsb.ca/student-support/special-education/work-experience-program",
        "amount_url": "", "eligibility_url": "https://www2.yrdsb.ca/sites/default/files/2025-01/PEAK%20Brochure.pdf",
        "apply_url": "", "contact_url": "https://www2.yrdsb.ca/student-support/special-education/work-experience-program",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⏰ THE DEADLINE, verified in the brochure PDF itself and not in a summary of it: "
            "'A student profile must be completed by the teacher and forwarded to the Student "
            "Services Coordinator no later than November 15 for the following school year. "
            "Selected students and their parents/caregivers may be offered an interview. "
            "Successful candidates will be notified prior to the student's IPRC.' ⚠ FAMILIES "
            "CANNOT SELF-REFER, confirmed on both sources: 'Students are referred by classroom "
            "teachers in conjunction with the Work Experience Transition Coordinator. "
            "Acceptance/admission to PEAK is via application/interview process.' What a parent can "
            "actually do is ask the teacher to start the profile before November 15 — that is the "
            "action, and it is a diary item a year ahead of the placement. THREE SITES, verbatim: "
            "'PEAK West - Thornhill Secondary School - PEAK Central - Richmond Green Secondary "
            "School - PEAK North - Huron Heights Secondary School'. STRUCTURE, verbatim: 'The "
            "program consists of a 25% in-class component and a 75% community work placement.' "
            "Board line 905-727-0022, Special.Ed@yrdsb.ca. Entry rung below this: "
            "prog_yrdsb_work_experience."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Referral profile due to the Student Services Coordinator by November 15 for the following school year.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_yrdsb_ctep",
        "name": "Care and Treatment Education Programs (day treatment) — York Region District School Board",
        "short_name": "YRDSB CTEP / day treatment",
        "plain_language_summary": (
            "When a child cannot attend school because their main need is care, treatment or "
            "rehabilitation, YRDSB runs classes inside partner agencies and hospitals instead — 28 "
            "classrooms at 9 locations, run with 6 agencies, class sizes of 4 to 8, from early "
            "primary through grade 12. The board provides transportation and some programs run in "
            "the summer. How a child gets in is the part families get wrong. The usual route "
            "starts with an In-School Team Meeting and runs through the Principal of Care and "
            "Treatment Education Programs on a referral form only staff can reach. Some agencies "
            "will also take a referral straight from a parent, but the board does not say which "
            "ones. And whichever way the referral goes, admission is the agency's decision, not "
            "the board's. Ask through the school, and ask the agency too."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region District School Board with 6 government-approved partner agencies (Section 23)",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "4", "age_max": "21", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health|any",
        "diagnosis_gate_notes": (
            "Verbatim: CTEPs 'are designed to provide critical support to meet the needs of "
            "children and youth who cannot attend school due to their primary need for care, "
            "treatment and/or rehabilitation'; the placement trigger is 'a student with complex "
            "social, emotional and/or medical needs requires the programs and services of "
            "accredited government approved Care and Treatment Education Programs'. Ages 'early "
            "primary through to grade 12'. No diagnosis list is published — the gate is functional "
            "and it is the agency that applies it."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "No fee. Verbatim and worth knowing before you worry about it: 'Transportation "
            "Transportation to CTEPs is provided by the Board.' Some programs offer summer "
            "programming."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "Education Act, R.S.O. 1990, c. E.2, s. 23 (Care and Treatment)",
        "overview_url": "https://www2.yrdsb.ca/student-support/special-education/special-education-plan/4-0-Coordination-of-Services",
        "amount_url": "", "eligibility_url": "https://www2.yrdsb.ca/student-support/special-education/special-education-plan/2-8-Special-Education-Placements",
        "apply_url": "", "contact_url": "https://www2.yrdsb.ca/student-support/special-education/special-education-plan/4-0-Coordination-of-Services",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Principal of Care and Treatment Education Programs, via Special.Ed@yrdsb.ca / "
            "905-727-0022 ext. 3235 — the Principal has no published direct line, so the family's "
            "real door is the school. ⚠ 'YORK ACADEMY' IS A REGISTER, NOT A PLACE. The board's "
            "only sentence about it: 'Once admitted into the day treatment program, the student is "
            "placed on the York Academy school register.' Writing 'the York Academy classes' sends "
            "a family looking for a school that does not exist. ⚠ THE REFERRAL ROUTE IS THREE "
            "CLAUSES AND NONE MAY SHIP ALONE, verbatim and in the board's own order: 'School "
            "teams, along with families/guardians collaborate to make referrals to the York Region "
            "Central Intake committee or the individual partner agency through the Principal of "
            "Care and Treatment Education Programs. YRDSB staff can access referral forms through "
            "the internal Student Services Network system'; 'Some agencies also accept referrals "
            "directly from the parent/guardian and/or community based professionals'; and 'A "
            "student is admitted to a day treatment program through the agency's admissions "
            "process.' So: the default is school-mediated on a form a parent cannot reach; some "
            "agencies take a direct parent referral and the board does not say which; and "
            "admission is always the agency's call. SCALE, verbatim: 'YRDSB has Memorandums of "
            "Understanding with 6 agencies to offer 28 classrooms across 9 program locations' and "
            "'In most cases, class sizes range from 4-8 students per class'; the MOUs are "
            "'negotiated on an annual basis'. ⛔ VERIFIED ABSENCE, with its method: the six "
            "agencies and nine locations are named NOWHERE on either plan page (full body text "
            "searched, 28,174 and 20,824 characters). The page names Kinark, Kerry's Place, "
            "Bloorview and the Children's Treatment Network in a DIFFERENT context — a Community "
            "Class transition — and they must not be written as the CTEP partners. Which six "
            "agencies, at which nine locations, and which take a parent referral, is a PHONE "
            "question. CONFIDENCE MEDIUM ON CURRENCY: neither plan page carries a date stamp; the "
            "annual-MOU clause and the board's dated SEAC roster are the only signals."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Partner MOUs are renegotiated annually.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_yrdsb_preschool_home_visiting_dhh",
        "name": "Preschool Home Visiting Program, Deaf and Hard of Hearing (York Region District School Board)",
        "short_name": "YRDSB preschool DHH home visiting",
        "plain_language_summary": (
            "A school board service for children who are years away from school: from the year "
            "your child turns two until they start Year 1 Kindergarten in the year they turn four, "
            "a Teacher of the Deaf and Hard of Hearing comes to your home, or to the daycare, and "
            "works with you and your child. Very little else in York is delivered at home to a "
            "two-year-old. One honest gap: the board does not publish how to get a referral, so "
            "you will have to phone and ask — 905-727-0022, or Special.Ed@yrdsb.ca."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region District School Board — Teachers of the Deaf and Hard of Hearing",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "2", "age_max": "4", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory",
        "diagnosis_gate_notes": (
            "Age window, verbatim and precise: 'from the year in which a child turns two until "
            "Year 1 Kindergarten entry in the year in which a child turns four'. Delivered 'in the "
            "home and/or daycare setting' by Teachers of the Deaf and Hard of Hearing. The gate is "
            "a hearing loss; the board does not publish an audiological threshold for this "
            "preschool service (its identification thresholds apply to school-age placement, not "
            "to home visiting)."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No fee.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "Education Act, R.S.O. 1990, c. E.2",
        "overview_url": "https://www2.yrdsb.ca/student-support/special-education",
        "amount_url": "", "eligibility_url": "https://www2.yrdsb.ca/student-support/special-education",
        "apply_url": "", "contact_url": "https://www2.yrdsb.ca/student-support/special-education",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Special.Ed@yrdsb.ca, 905-727-0022. ⚠ THE INTAKE DOOR IS GENUINELY UNPUBLISHED — that "
            "was confirmed against the full page text, not assumed from a failed search. Who "
            "refers, and whether a parent can, is a PHONE question and it is the first thing to "
            "ask. ⭐ A 2-to-4 DISABILITY SERVICE DELIVERED BY A SCHOOL BOARD is an unusual shape "
            "and families do not think to ask a board about a toddler. The related preschool "
            "routes are external: the Tri-Regional Infant Hearing Program and, for deaf preschool "
            "programming, the E.C. Drury Preschool Program. York Region Early Intervention "
            "Services (loc_york_eis) is the Region's own parallel infant and child development "
            "service and takes parent calls directly on the KIDS Line."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

NEW_PROGRAMS += [
    {
        "program_id": "prog_ycdsb_early_facilitation",
        "name": "Early Facilitation Process — entry to school for preschool children with needs (York Catholic District School Board)",
        "short_name": "YCDSB Early Facilitation",
        "plain_language_summary": (
            "If your child has support needs and is starting school for the first time in a York "
            "Catholic school, there is a short, specialised transition process for exactly that "
            "moment — and there are two ways into it. If an agency is already involved, York "
            "Region Early Intervention Services sends a notification form to the board's "
            "Coordinator of Special Programs. If no agency is involved, you register at your home "
            "school and tick SPECIAL NEEDS on the registration package. Either way you still have "
            "to register at the home school yourself. What follows is a consent form, an "
            "observation at the Welcome to Kindergarten session, and a Transition to School Action "
            "Plan. Interpretation and translation can be arranged at any point."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Catholic District School Board — Student Services",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "3", "age_max": "6", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim from the board: 'The York Catholic District School Board, in partnership "
            "with key community resources such as Early Intervention Services, has established an "
            "Early Facilitation Process. This is a short-term, specialized transition process "
            "specifically designed for high-needs preschool children who are enrolling in an "
            "elementary school for the first time.' No diagnosis list. Where educational-assistant "
            "support is at issue the board applies its own criteria — 'as per board Policy 229, "
            "Accommodations for Students with Moderate to Severe Needs' — and an SE5 and IEP are "
            "generated."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No fee.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "Education Act, R.S.O. 1990, c. E.2",
        "overview_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "amount_url": "", "eligibility_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "apply_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "contact_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "YCDSB 905-713-1211 / 416-221-5051, 320 Bloomington Road West, Aurora ON L4G 0M1. "
            "⭐ TWO PATHWAYS, verbatim, and the second is the one families miss: 'PATHWAY ONE: "
            "Community Agency Involvement ... York Region Early Intervention Services (YREIS) "
            "sends Notification of Support Needs for a Child Transitioning to School Form to "
            "Coordinator of Special Programs. Parent(s)/guardian(s) must still register at home "
            "school.' 'PATHWAY TWO: Non-Community Agency Involvement ... Parent(s)/guardian(s) "
            "registers their child at home school and indicates on the Registration Package that "
            "their child has SPECIAL NEEDS.' A family with no agency involved is not shut out — "
            "they self-declare at registration. THE COORDINATING AGENCIES the board names for this "
            "process, verbatim as a list: E.C. Drury Preschool Program for Deaf Students - Kinark "
            "Child and Family Services - Kerry's Place Autism Services - Tri Regional Blind Low "
            "Vision Program - Tri Regional Infant Hearing Program - York Region Early Intervention "
            "Services - York Region Preschool Speech and Language Program - Children's Treatment "
            "Network of York and Simcoe. ⚠ Kinark appears on that list as a TRANSITION "
            "COLLABORATOR; it is not an assessment referral route and this row must not read as "
            "one. Also published: 'At any time throughout this process, Multilingual Services may "
            "be accessed for Interpretation/Translation support.' CONFIDENCE MEDIUM: the "
            "verbatim text comes from the board's 120-page Special Education Plan, transcribed by "
            "a sub-agent and not re-driven page by page in the verification pass."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_kerrys_place_asd_school_support_ycdsb",
        "name": "Kerry's Place York ASD School Support Program (in York Catholic schools)",
        "short_name": "Kerry's Place ASD school support (YCDSB)",
        "plain_language_summary": (
            "Any student in a York Catholic school with a confirmed autism diagnosis is eligible "
            "for this program — but it is very small, supporting roughly 5 to 7 students at any "
            "one time across the whole board, so eligibility and availability are different "
            "things. The board's own rule is that a referral should be made once the resources at "
            "the school have been used up, or where school and home need to work together on "
            "carrying skills across. Ask the school's Student Services team to make the referral."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "Kerry's Place Autism Services, delivered inside York Catholic District School Board schools",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "4", "age_max": "21", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "Verbatim: 'Any student of the YCDSB with a confirmed diagnosis of ASD is eligible to "
            "participate in the program. A referral should be made once resources at the school "
            "have been accessed / exhausted and/or a need for school-home collaboration or "
            "generalization is required.' A confirmed diagnosis is required; a suspicion is not "
            "enough."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "No fee. ⚠ THE CAPACITY IS THE REASON THIS ROW EXISTS, verbatim: the program 'will "
            "support approximately 5-7 students at any given time'. Board-wide. Eligibility is "
            "broad and access is rationed, and a family should be told both in the same breath."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "amount_url": "", "eligibility_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "apply_url": "", "contact_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Referral through the school's Student Services team; YCDSB 905-713-1211, 320 "
            "Bloomington Road West, Aurora L4G 0M1. The board's plan also names its Ontario Autism "
            "Program interfaces, which are separate doors and worth knowing by name: OAP Entry to "
            "School, for children 'between the ages of three and six years old' entering "
            "kindergarten or grade one, a six-month group program then six months of consultation; "
            "Connections for Students, for children moving from the Central East Autism Program "
            "into full-time publicly funded school; and the Urgent Response Service, 'a "
            "time-limited (up to 12 weeks), rapid response service ... available to any child or "
            "youth registered in the OAP', which includes respite and service navigation outside "
            "the OAP. CONFIDENCE MEDIUM: same provenance caveat as the Early Facilitation row — "
            "transcribed from the board's Special Education Plan, not re-driven page by page."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_ycdsb_home_instruction",
        "name": "Home Instruction — Special Education (York Catholic District School Board)",
        "short_name": "YCDSB home instruction",
        "plain_language_summary": (
            "When a student's medical, mental health or special education needs are too intensive "
            "for a full school day, YCDSB can shorten the day or send a qualified teacher to teach "
            "the student at home or in the community for up to 10 hours a week. Be clear about "
            "what this is: it is discretionary and it is meant to be temporary. The Superintendent "
            "decides, the board reviews it with the student and family on an ongoing basis to work "
            "out next steps, and where needs cannot be met in the board the student may be "
            "referred to a day treatment program instead. It is not an entitlement you can claim "
            "and it is not a long-term substitute for school."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Catholic District School Board — Superintendent of Education: Exceptional Learners",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "4", "age_max": "21", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health|any",
        "diagnosis_gate_notes": (
            "Verbatim, and every hedge in it is the board's own: 'The Superintendent of Education: "
            "Exceptional Learners may reduce the length of the school day and/or provide home "
            "instruction as an interim service for students with intensive needs (i.e., medical, "
            "mental health, Special Education) when it is in the student's best interest. The "
            "student would receive home instruction for up to 10 hours a week in their "
            "home/community setting supported by a qualified teacher. Ongoing check ins/meetings "
            "with the student and parent(s)/guardian(s) are required to monitor status and "
            "determine next steps.' Note 'may', 'interim' and 'up to' — write it as discretionary "
            "and temporary, never as an entitlement."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No fee. Up to 10 hours a week of teaching, not a full school week.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "Education Act, R.S.O. 1990, c. E.2",
        "overview_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "amount_url": "", "eligibility_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "apply_url": "", "contact_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Route: the school's Student Services team to the Superintendent of Education: "
            "Exceptional Learners; YCDSB 905-713-1211, 320 Bloomington Road West, Aurora L4G 0M1. "
            "The board's own alternative where needs exceed the board's capacity is a day "
            "treatment program — YCDSB's Section 23 partners are Aptus (developmental and "
            "pervasive developmental disabilities), Rose of Sharon (pregnant and parenting "
            "students 14-21), York Hills, Lumenus (youth 12-18 with a dual diagnosis, ASD or "
            "mental health and behavioural needs), Kinark, Southlake (a day hospital for York "
            "youth 13-18 with severe psychiatric disorders) and the Atlas Day Program at Markham "
            "Hospital. YRDSB's equivalent is prog_yrdsb_ctep. CONFIDENCE MEDIUM: same provenance "
            "caveat — transcribed from the board's Special Education Plan."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Interim by design; reviewed on an ongoing basis with the student and family.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_ycdsb_dhh_blv_identification",
        "name": "Deaf/Hard of Hearing and Blind/Low Vision identification thresholds (York Catholic District School Board)",
        "short_name": "YCDSB DHH / BLV thresholds",
        "plain_language_summary": (
            "Most eligibility rules are vague. These are numbers, and you can check them against "
            "your child's own reports before any meeting. For Deaf and Hard of Hearing, the board "
            "wants a permanent hearing loss in one or both ears, mild to profound, confirmed by a "
            "clinical audiologist with a recent audiological assessment, plus a CELF-5 Language "
            "Battery with the Core Language, Receptive or Expressive Language Index at 70 or below "
            "within a 90% confidence level. For Blind and Low Vision, an eye report from an "
            "ophthalmologist or optometrist showing visual acuity of 20/70 or less in the better "
            "eye after correction, or a visual field of 20 degrees or less, or a progressive eye "
            "disease, or Cortical Visual Impairment. If your reports say those things, bring them."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Catholic District School Board — Student Services (Hearing Program and Services; Vision Programs and Services)",
        "program_type": "service_eligibility_gateway", "acquisition_model": "gateway",
        "age_min": "4", "age_max": "21", "gateway_program_id": "", "is_gateway": "true",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory",
        "diagnosis_gate_notes": (
            "DEAF AND HARD OF HEARING, verbatim: 'Diagnosis of permanent hearing loss in one or "
            "both ears ranging from mild to profound, confirmed by a qualified clinical "
            "audiologist with a recent supporting audiological assessment; The CELF-5 Language "
            "Battery has been administered ... with the Core Language, Receptive Language Index, "
            "and/or Expressive Language Index at 70 or below within a 90% confidence level.' "
            "BLIND AND LOW VISION, verbatim: 'An eye report completed by an ophthalmologist or an "
            "optometrist which indicates: a visual acuity of 20/70 or less in the better eye after "
            "correction; a visual field of 20 degrees or less; any progressive eye disease; "
            "Cortical Visual Impairment (CVI) ... requires alternative format(s), rather than "
            "conventional print, to access the curriculum ... large print, e-text, braille.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "No dollar value — this is the gate to in-board Hearing Program and Services and "
            "Vision Programs and Services, to Specialist Blind/Low Vision Teachers and Deaf/Hard "
            "of Hearing Consultants, and to Specialized Equipment Allocation claims for "
            "amplification and FM systems, electronic magnifiers and communication aids."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "Education Act, R.S.O. 1990, c. E.2",
        "overview_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "amount_url": "", "eligibility_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "apply_url": "", "contact_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "YCDSB 905-713-1211, 320 Bloomington Road West, Aurora L4G 0M1. ⭐ A CHECKABLE NUMERIC "
            "GATE IS THE MOST USEFUL SHAPE OF ELIGIBILITY FACT THERE IS — a parent holding an "
            "audiology report or an eye report can tell before the meeting whether their child "
            "meets the board's own threshold, which is not true of almost any other special "
            "education criterion. ⚠ These thresholds are for SCHOOL-AGE identification. The "
            "preschool routes are external: the Tri-Regional Infant Hearing Program, the "
            "Tri-Regional Blind Low Vision Program and the E.C. Drury Preschool Program for Deaf "
            "Students. YRDSB's preschool equivalent is "
            "prog_yrdsb_preschool_home_visiting_dhh. CONFIDENCE MEDIUM: same provenance caveat — "
            "transcribed from the board's Special Education Plan, not re-driven page by page."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_ycdsb_pep",
        "name": "Pathways to EmployABILITY Program (PEP) — York Catholic District School Board",
        "short_name": "YCDSB PEP",
        "plain_language_summary": (
            "PEP is the York Catholic board's work-experience program for students who need "
            "accommodations to get work experience at all. The candidate the board describes is at "
            "least 16, usually in non-credit programs, identified with a Mild Intellectual "
            "Disability, a Developmental Disability or Autism Spectrum Disorder, interested in "
            "work or volunteering as set out in the transition goals in their IEP, and willing to "
            "do job readiness and transit training. Two things are worth knowing: the board funds "
            "transit to placements and provides pedestrian or transit training so the student can "
            "travel safely — so unlike YRDSB's PEAK, independent travel is something PEP teaches "
            "rather than requires. Admission is by application through the Itinerant Work "
            "Experience Teacher and the Special Education teacher at the school."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Catholic District School Board — Student Services",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "16", "age_max": "21", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "intellectual_disability|developmental_disability|autism",
        "diagnosis_gate_notes": (
            "Verbatim from the board's own PEP flyer: 'Ideal student candidates for the PEP are: "
            "at least 16 years old; typically participating in non-credit programs; identified "
            "with a Mild Intellectual Disability (MID), Developmental Disability (DD) or Autism "
            "Spectrum Disorder (ASD); interested in full or part time work, and/or volunteer work, "
            "as noted in their Transition Goals in the IEP; and willing to learn job readiness "
            "skills and participate in transit training.' Note 'ideal candidates', not a closed "
            "list. Purpose, verbatim: 'PEP is an experiential learning program intended for "
            "students with special needs who require accommodations to overcome barriers in "
            "accessing work experience opportunities.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "No fee, and the board names two things it pays for or provides, verbatim: "
            "'Facilitating transportation arrangements to and from the workplace by providing "
            "transit and/or pedestrian training to ensure student is able to travel safely' and "
            "'Providing funding for transit as a means to travel to and from the workplace.'"),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "Education Act, R.S.O. 1990, c. E.2",
        "overview_url": "https://www.ycdsb.ca/programs-services/special-education/secondary-transition/",
        "amount_url": "", "eligibility_url": "https://www.ycdsb.ca/programs-services/special-education/secondary-transition/",
        "apply_url": "", "contact_url": "https://www.ycdsb.ca/programs-services/special-education/secondary-transition/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "ROUTE, verbatim: 'Admission into this program is via application in consultation with "
            "the Itinerant Work Experience Teacher and Special Education teacher.' Board line "
            "905-713-1211 / 416-221-5051, 320 Bloomington Road West, Aurora L4G 0M1. "
            "⛔ pep@ycdsb.ca IS NOT SHIPPED AND SHOULD NOT BE. An earlier sweep attributed that "
            "address to PEP; it has ZERO occurrences on the board's secondary-transition page, on "
            "the board's search results for the programme, and in the extractable text of the "
            "board's own PEP flyer. Route through the school. ⚠ CURRENCY IS THE WEAK LEG, stated "
            "honestly: the board's PEP flyer is linked live from the current secondary-transition "
            "page but its own footer reads 'Revised Jan 2022'. The independent live signal is the "
            "board's own dated news post of May 15, 2025 describing 'the YCDSB Pathways to "
            "EmployABILITY Program (PEP)' running an art contest for students in the Special "
            "Education Program. A first-party document being first-party does not make it current "
            "— hence medium. ⚠ THE DIFFERENCE FROM YRDSB's PEAK MATTERS: PEAK asks that a student "
            "be 'able to work and transit independently'; PEP treats transit as something it "
            "trains and funds. For a student who cannot travel alone, the Catholic board's program "
            "is the one that fits."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_ycdsb_life_after_high_school",
        "name": "Life After High School: Transition Planning Symposium (York Catholic District School Board)",
        "short_name": "YCDSB Life After High School symposium",
        "plain_language_summary": (
            "Once a year, in the spring, the York Catholic board runs an evening for "
            "parents and guardians of students with developmental or intellectual disabilities "
            "about what happens after high school: post-secondary pathways, community supports, "
            "employability skills and future planning. The 2026 edition ran on May 7 from 6 to 9 "
            "p.m., so it has already happened this year — watch the board's news page around March "
            "for the 2027 date, which is when the announcement went up last time."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Catholic District School Board — Student Services",
        "program_type": "education", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "intellectual_disability|developmental_disability",
        "diagnosis_gate_notes": (
            "Verbatim from the board's own post: the symposium 'is designed for parents/guardians "
            "of students with developmental or intellectual disabilities and will provide valuable "
            "information on post-secondary pathways, community supports, employability skills, and "
            "future planning.' It is for the parents, not the student, and there is no eligibility "
            "test to attend."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No fee published.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.ycdsb.ca/programs-services/special-education/secondary-transition/",
        "amount_url": "", "eligibility_url": "",
        "apply_url": "", "contact_url": "https://www.ycdsb.ca/programs-services/special-education/secondary-transition/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⏰ WRITTEN TO BE TRUE IN BOTH WINDOWS. The board's post, verbatim: 'Life After High "
            "School: Transition Planning Symposium - Posted on March 23, 2026 - Join us for an "
            "informative evening ... Thursday, May 7, 2026 6:00 PM - 9:00 PM'. As of 2026-08-20 "
            "that date is three and a half months in the past, so it is carried as an ANNUAL "
            "SPRING EVENT with the 2026 date as the last known edition and March as the month the "
            "2027 announcement should appear. ⛔ A row that renders a past date as an actionable "
            "one is a failure moment — never present May 7 as a thing to register for. Re-check "
            "each March. Board line 905-713-1211, 320 Bloomington Road West, Aurora L4G 0M1. The "
            "board's secondary-transition page carries the standing resource set that outlives any "
            "one symposium: a Transition Meeting Guide, 'Pathways for Students Who Earn an Ontario "
            "Secondary Certificate or Certificate of Accomplishment', a Transition to Adulthood "
            "Checklist, and named partners including Connectability, Holland Bloorview, YSSN's Day "
            "Program Checklist for Parents/Guardians, Easter Seals' Access2 Card, Special Olympics "
            "and the Ontario Photo ID Card, anchored on Regulation 181/98."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Held annually in the spring; the 2026 edition was May 7 and the announcement went up March 23.",
        "program_mechanics": "",
    },
]

# ═══════════════════════════════════════════════════════════════════════════════════════
# §A5 — THE MUNICIPAL INCLUSION, WASTE AND PARKING LAYER
# ⭐ THE HIGHEST-LEVERAGE INSTRUCTION ON THE SHELF, applied in every row below: the free
# companion benefit exists in at least five York towns under five different names — Aurora
# "Mediator", Vaughan "Support Person Access", Markham and King "external support person",
# Georgina "caregiver or volunteer". No caregiver searching "support person" finds the word
# "Mediator". Every row carries the local name AND a plain-language alias.
# King's Inclusion Membership and its adaptive equipment loans ship as one King row; Aurora's
# Mediator Passes and Inclusion Services ship as one Aurora row — same page, same intake form,
# same phone call.
# ═══════════════════════════════════════════════════════════════════════════════════════

NEW_PROGRAMS += [
    {
        "program_id": "prog_ws_assistive_devices",
        "name": "Assistive devices at Town facilities (Town of Whitchurch-Stouffville)",
        "short_name": "Whitchurch-Stouffville assistive devices",
        "plain_language_summary": (
            "Whitchurch-Stouffville keeps assistive equipment at its own buildings, and for some "
            "families it is the difference between using a public facility and staying home: aqua "
            "wheelchairs and Hoyer lifts at the Leisure Centre, accessible computer stations with "
            "scanners, ZoomText and voice assistive technology plus large print, audiobooks and "
            "e-books at the library, magnification sheets at the museum, and assistive hearing "
            "devices and large-format documents at the Town offices. There is no central booking "
            "line — the Town's instruction is to contact each facility directly. Service animals "
            "are welcome in all Town facilities except where the law excludes them, and where they "
            "are excluded the Town says it will make other arrangements so you can still take part."),
        "jurisdiction": "local_on", "serves_municipalities": "Whitchurch-Stouffville",
        "administering_tier": "city", "administering_body": "Town of Whitchurch-Stouffville",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No gate and no application. Verbatim: 'We also have several assistive devices "
            "available at our facilities to help remove barriers for people with disabilities.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "Accessibility for Ontarians with Disabilities Act, 2005",
        "overview_url": "https://www.townofws.ca/town-hall/accessibility/assistive-devices/",
        "amount_url": "", "eligibility_url": "https://www.townofws.ca/town-hall/accessibility/assistive-devices/",
        "apply_url": "", "contact_url": "https://www.townofws.ca/town-hall/accessibility/assistive-devices/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "(905) 640-1900, customer.service@townofws.ca, 111 Sandiford Drive. THE INVENTORY, "
            "verbatim: 'Leisure Centre - for access to aqua wheelchairs and Hoyer lifts - Library "
            "- for access to accessible computer stations with scanners, zoom text and voice "
            "assistive technology. We also offer large print books, audiobooks and e-books - "
            "Museum - for magnification sheets - Town offices - vote tabulators and assistive "
            "hearing devices during elections or for interpretive service, large format print "
            "items and other alternative formats of documents and forms.' SERVICE ANIMALS, "
            "verbatim: 'Guide dogs and other service animals are welcome in all Town facilities "
            "except where excluded by law' and 'In places where service animals aren't allowed by "
            "law, we will take other measures to make sure everyone can still access our programs "
            "and services.' ROUTE, verbatim: 'please contact each facility directly' — there is no "
            "central intake, so ring the Leisure Centre before a swim rather than the Town line. "
            "CONFIDENCE MEDIUM ON CURRENCY, HIGH ON CONTENT: the only currency signal on the page "
            "is a footer copyright."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_georgina_base_camp",
        "name": "B.A.S.E. Camp — summer camp for children with disabilities (Town of Georgina)",
        "short_name": "Georgina B.A.S.E. Camp",
        "plain_language_summary": (
            "Georgina runs a specialised summer camp for children 6 to 13 with special needs and "
            "disabilities, funded by Canadian Tire Jumpstart. Before you plan around it, read the "
            "line the Town publishes about what staff cannot do: they are unable to assist with "
            "toileting, medication administration or feeding. For many families that ends it, and "
            "it is better to know in May than in July. The other trap is the application window — "
            "it is about five days long, opening in late May, and it is not a rolling intake. "
            "Sessions have been priced at $125 for a two-day session and $250 for a four-day "
            "session. Email inclusion@georgina.ca or call 905-476-4301."),
        "jurisdiction": "local_on", "serves_municipalities": "Georgina",
        "administering_tier": "city",
        "administering_body": "Town of Georgina — Recreation, with funding from Canadian Tire Jumpstart Charities",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "6", "age_max": "13", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: a 'specialized summer camp program for children with special needs and "
            "disabilities, made possible through funding support from Canadian Tire Jumpstart "
            "Charities.' Ages 6-13. ⚠⚠ THE NAMED EXCLUSIONS ARE THE WHOLE ANSWER FOR MANY "
            "FAMILIES, verbatim: 'staff are unable to assist with toileting, medication "
            "administration or feeding.' A camp described as being for children with disabilities "
            "that cannot serve a child needing personal care — say it plainly and early."),
        "typical_annual_value_low": "125", "typical_annual_value_high": "250",
        "typical_annual_value_notes": (
            "Fees as published for the last season: 'Two-day session ... $125 per child - "
            "Four-day session - June 29 to July 3 (excluding July 1) | $250 per child'. Confirm "
            "the current year's fees when the window opens."),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.georgina.ca/inclusion", "amount_url": "",
        "eligibility_url": "https://www.georgina.ca/inclusion",
        "apply_url": "https://www.georgina.ca/inclusion",
        "contact_url": "https://www.georgina.ca/inclusion",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "inclusion@georgina.ca, 905-476-4301. ⏰ THE FIVE-DAY WINDOW IS THE OPERATIONAL FACT "
            "AND IT DECIDES WHETHER A FAMILY GETS A SUMMER: the last published window opened "
            "'Wednesday, May 27 at 8:30 a.m.' and ran about five days. Diarise late May; do not "
            "wait for a reminder. As of 2026-08-20 the next window is not published. ⚠ Georgina's "
            "separate inclusion supports (prog_georgina_inclusion_supports) include a free "
            "companion place in recreation programs and a request deadline of May 1 for support — "
            "which is BEFORE the camp application opens, so the support request comes first."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Annual, with an application window of about five days opening in late May.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_georgina_inclusion_supports",
        "name": "Inclusion supports in recreation — free companion admission, Adaptics and adapted swim (Town of Georgina)",
        "short_name": "Georgina inclusion supports",
        "plain_language_summary": (
            "If someone needs support to take part in a Georgina recreation program, the person "
            "supporting them gets in free — the Town calls them a caregiver or volunteer, which is "
            "the same thing other towns call a support person, an external support person or, in "
            "Aurora, a Mediator. Georgina also runs Adaptics, a sensory drop-in for school-aged "
            "children 4 to 14 with no music and minimal noise. One gate nowhere else in York has: "
            "adapted swim requires a separate paid Adapted Membership, which you arrange by "
            "calling the pool at 905-722-1429. And support cannot be guaranteed unless you ask by "
            "May 1 — email inclusion@georgina.ca."),
        "jurisdiction": "local_on", "serves_municipalities": "Georgina",
        "administering_tier": "city", "administering_body": "Town of Georgina — Recreation",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Free companion, verbatim: 'Inclusion support: If an individual requires support to "
            "participate in recreation activities, a caregiver or volunteer is admitted to the "
            "program at no charge.' The test is needing support, not a diagnosis. Adaptics, "
            "verbatim: 'Adaptics is a sensory drop-in program for school-aged children (4 - 14yrs) "
            "- no music and minimal noise levels.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "The companion place is free. ⚠ BUT ADAPTED SWIM IS NOT: 'An Adapted Membership is "
            "required. Please contact the pool 905-722-1429 for an application.' A separate paid "
            "membership gate for adapted swimming appears nowhere else in York and no caregiver "
            "would guess it."),
        "application_lifecycle": "annual", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.georgina.ca/inclusion", "amount_url": "",
        "eligibility_url": "https://www.georgina.ca/inclusion",
        "apply_url": "https://www.georgina.ca/inclusion",
        "contact_url": "https://www.georgina.ca/inclusion",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "inclusion@georgina.ca, 905-476-4301; pool 905-722-1429 for the Adapted Membership. "
            "⏰ NOTICE PERIOD, verbatim: 'support cannot be guaranteed; we ask that you submit "
            "your request no later than May 1 to inclusion@georgina[.ca]'. ⭐ NAME THE BENEFIT "
            "TWICE. Georgina's phrase is 'caregiver or volunteer'; Aurora's is 'Mediator'; "
            "Vaughan's is 'Support Person Access'; Markham's and King's is 'external support "
            "person'. The same benefit, five names, and the name is the only thing a family "
            "searches on — so any answer should give the local word and a plain one. Georgina's "
            "camp for children with disabilities is prog_georgina_base_camp and its own "
            "application window opens after this May 1 deadline."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Support requests due by May 1 for the season.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_king_inclusion_membership",
        "name": "Inclusion Membership and adaptive equipment (Township of King)",
        "short_name": "King Inclusion Membership",
        "plain_language_summary": (
            "King's Inclusion Membership is free, it is open to non-residents as well as "
            "residents, and since January 2026 you cannot sign up for one-to-one support in a "
            "Township program without it. Get the order right or it costs you money: the "
            "Township's own instruction is not to register for the camp you asked support for "
            "until the Township has confirmed the support. Families who book first can lose the "
            "fee. The Participant Intake Form is renewed every year. King also lends adaptive "
            "equipment — a Hippocampe all-terrain wheelchair for the trails at Cold Creek "
            "Conservation Area, free to registered participants, booked ahead through "
            "coldcreek@king.ca. Email inclusion@king.ca or call ServiceKING at 905-833-5321."),
        "jurisdiction": "local_on", "serves_municipalities": "King",
        "administering_tier": "city", "administering_body": "Township of King — Recreation",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "true",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Introducing King Township's Inclusion Membership - a free membership that "
            "makes it easier for families and individuals with a disability to access the "
            "one-on-one support they need', 'available starting January 5, 2026', and 'The "
            "membership is now required for signing up for one-to-one support in a Township "
            "program.' It is a gateway: no membership, no one-to-one support. Free to residents "
            "AND non-residents, which is rare in York."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "The membership is free and King does not charge the family for one-to-one support. "
            "The Hippocampe all-terrain wheelchair is free to registered participants."),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.king.ca/Inclusion", "amount_url": "",
        "eligibility_url": "https://www.king.ca/Inclusion",
        "apply_url": "https://www.king.ca/Inclusion",
        "contact_url": "https://www.king.ca/Inclusion",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "inclusion@king.ca, ServiceKING 905-833-5321, 2585 King Road, King City L7B 1A1. "
            "⭐ THE ORDERING TRAP, verbatim, and it belongs in the answer not the footnotes: 'Do "
            "not register for the camp that you requested support for until support has been "
            "confirmed by the Township.' A family that books first can lose a non-refundable camp "
            "fee. RENEWAL: the Participant Intake Form is renewed annually — Aurora's equivalent "
            "is biennial, so a family using both towns has two different clocks. ADAPTIVE "
            "EQUIPMENT, verbatim: 'Hippocampe-All-terrain Wheelchair is available for use on the "
            "trails at Cold Creek Conservation Area', booked ahead via coldcreek@king.ca. ⚠ DO NOT "
            "PROMISE WHEELCHAIR BASKETBALL OR THE SNOEZELEN ROOM — King's page labels both 'Coming "
            "Soon', which means announced, not available; a future-dated fact has to be true in "
            "both windows. ⭐ King calls the free companion an 'external support person'. Aurora "
            "calls it a 'Mediator', Georgina a 'caregiver or volunteer', Vaughan 'Support Person "
            "Access'. Give the local word and a plain one. King's snow programme is "
            "prog_king_senior_snow_removal and its window opens earliest in York."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Participant Intake Form renewed annually; membership required before requesting one-to-one support.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_aurora_inclusion_services",
        "name": "Inclusion Services and Mediator Passes (Town of Aurora)",
        "short_name": "Aurora Inclusion Services / Mediator Passes",
        "plain_language_summary": (
            "Aurora calls the person who supports you a Mediator, and a Mediator Pass lets them "
            "come with you into aquatics, fitness and gymnasium drop-in programs and pay-as-you-go "
            "activities at no cost to them. Nobody searching for 'support person' or 'attendant' "
            "or 'companion' will find that word, which is why it is worth knowing. Two more "
            "things: Aurora's virtual programs are open regardless of whether you have a formal "
            "disability, and the Town asks for at least two weeks' notice before a program starts "
            "so it can confirm a staff member. The Participant Intake Form is redone at least "
            "every two years. An external support person needs a Police Vulnerable Sector "
            "Screening. Call Access Aurora at 905-727-1375."),
        "jurisdiction": "local_on", "serves_municipalities": "Aurora",
        "administering_tier": "city", "administering_body": "Town of Aurora — Community Services",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Mediator Passes, verbatim: 'Mediator Passes are available to allow the individual "
            "requiring support to be accompanied by a Mediator into our Aquatics, Fitness, "
            "Gymnasium drop-in programs and pay as you go activities without additional cost to "
            "the Mediator.' ⭐ NO DIAGNOSIS REQUIRED FOR THE VIRTUAL PROGRAMS, verbatim: they are "
            "open 'regardless of formal disability or not.' The gate for in-person support is "
            "needing support, plus the intake form."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "The Mediator's admission is free; the participant pays their own way.",
        "application_lifecycle": "periodic", "renewal_interval_years": "2",
        "legislation_reference": "",
        "overview_url": "https://www.aurora.ca/town-services/recreation/inclusion-services/",
        "amount_url": "", "eligibility_url": "https://www.aurora.ca/town-services/recreation/inclusion-services/",
        "apply_url": "https://www.aurora.ca/town-services/recreation/inclusion-services/",
        "contact_url": "https://www.aurora.ca/town-services/recreation/inclusion-services/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Access Aurora 905-727-1375, 100 John West Way. ⏰ NOTICE, verbatim: 'at least two "
            "weeks notice prior to the start of a program to allow for adequate time to confirm a "
            "staff member.' INTAKE: the Participant Intake Form 'should be completed at minimum "
            "every 2 years' — biennial, where King's is annual. External support persons need a "
            "Police Vulnerable Sector Screening. ⚠ DATED NEGATIVE, PHRASED FOR BOTH WINDOWS: "
            "Aurora's Inclusion March Break Camps page reads 'March 2027 - see you then!', so "
            "state them as NEXT SCHEDULED FOR MARCH 2027, not as a programme running now. "
            "⭐ 'MEDIATOR' IS THE FINDING. The same benefit is 'caregiver or volunteer' in "
            "Georgina, 'external support person' in Markham and King, 'Support Person Access' in "
            "Vaughan. Carry Aurora's word and a plain-language alias — free companion or support "
            "person admission — or a family will never find it. Aurora's other two disability "
            "doors both run through the same phone number: assisted waste collection "
            "(prog_aurora_assisted_collection) and windrow removal "
            "(prog_aurora_windrow_removal)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Participant Intake Form completed at minimum every two years; two weeks' notice before each program.",
        "program_mechanics": "",
    },
]

NEW_PROGRAMS += [
    {
        "program_id": "prog_vaughan_medical_waste_exemption",
        "name": "Medical Waste Exemption Program (City of Vaughan)",
        "short_name": "Vaughan medical waste exemption",
        "plain_language_summary": (
            "If someone in your household has a medical condition that produces extra waste that "
            "cannot be recycled — incontinence products, dialysis supplies, ostomy or wound care — "
            "Vaughan gives you tags for 20 extra bags or bins a year at no cost. A medical "
            "professional signs the form. Two things set it apart from every other programme of "
            "its kind in York: applications are accepted all year round, with no window to miss, "
            "and the tags are standard City of Vaughan garbage tags, deliberately, so that nothing "
            "at your curb tells the street about your family's health. Personal protective "
            "equipment is not covered. Call Service Vaughan at 905-832-2281."),
        "jurisdiction": "local_on", "serves_municipalities": "Vaughan",
        "administering_tier": "city",
        "administering_body": "City of Vaughan — Environmental Services",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim from the City's page, loaded in a browser 2026-08-20: 'Does someone in your "
            "household have a medical condition that results in additional waste that cannot be "
            "recycled?' and 'The form must be signed by a medical professional before it is "
            "returned to the City as outlined in the application.' No diagnosis list — the "
            "medical professional's signature is the gate. EXCLUSION, verbatim: 'This program "
            "excludes personal protective equipment (PPE).'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "'The program provides garbage tags for 20 additional bags/bins per year at no cost.' "
            "Free."),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.vaughan.ca/residential/garbage-and-recycling/medical-waste-exemption-program",
        "amount_url": "", "eligibility_url": "https://www.vaughan.ca/residential/garbage-and-recycling/medical-waste-exemption-program",
        "apply_url": "https://www.vaughan.ca/residential/garbage-and-recycling/medical-waste-exemption-program",
        "contact_url": "https://www.vaughan.ca/residential/garbage-and-recycling/medical-waste-exemption-program",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Service Vaughan 905-832-2281, service@vaughan.ca, 2141 Major Mackenzie Dr, Vaughan ON "
            "L6A 1T1. ⏰ NO WINDOW, verbatim: 'Applications are accepted throughout the year and "
            "can be renewed annually.' It is the only programme of its class in York with no "
            "application window at all — every comparable municipal benefit here has a deadline. "
            "⭐ THE DIGNITY PROVISION, verbatim and worth quoting to a family: 'To protect your "
            "privacy, all tags provided are standard City of Vaughan garbage tags.' The City has "
            "deliberately chosen not to mark the household. ⚠ MARKHAM IS THE OTHER ANSWER AND A "
            "'NO' WOULD BE MISLEADING: Markham runs no medical-waste exemption because it has no "
            "bag limit to be exempted from — 'Use regular size clear garbage bag, keep under 18 "
            "kilograms. There is no bag limit', plus 'Small privacy bags for personal garbage "
            "items, 4 bags per collection'. So the correct answer to a Markham caregiver asking "
            "about incontinence or dialysis volume is that there is no limit, and opaque privacy "
            "bags are allowed inside the mandatory clear bag. Saying 'Markham has no exemption' "
            "would be true and useless. ⭐ REGION-WIDE, AND IT REMOVES VOLUME FROM ANY CAPPED BAG "
            "LIMIT: York Region's own waste lookup says 'Adult Incontinence Products - Please "
            "place this item in the green bin.' Aurora's equivalent is "
            "prog_aurora_assisted_collection and it is dialysis-only on the volume side. "
            "⚠ vaughan.ca returned HTTP 403 to every fetch lane on 2026-08-20; this URL was read "
            "in Chrome."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Applications accepted year-round; renewed annually.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_aurora_assisted_collection",
        "name": "Assisted Recycling and Garbage Collection (Town of Aurora)",
        "short_name": "Aurora assisted collection",
        "plain_language_summary": (
            "Aurora will collect your garbage and recycling from where you can manage it rather "
            "than from the curb if you cannot get material out there, and it allows extra "
            "collection for dialysis waste. It is free and a physician certifies it, with an "
            "annual review. The reason most people never find it is not that it is hidden by "
            "accident: it lives on the Town's accessibility page, inside a collapsed section, and "
            "not on any garbage or recycling page at all. Searching Aurora's waste section will "
            "not turn it up. Call Access Aurora at 905-727-1375."),
        "jurisdiction": "local_on", "serves_municipalities": "Aurora",
        "administering_tier": "city", "administering_body": "Town of Aurora",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'If you are unable to place your recycling or garbage material at the curb, "
            "or require additional collection for dialysis waste you may qualify for the Town of "
            "Aurora's assisted collection service.' Two limbs, and they are different: an access "
            "limb (you cannot get it to the curb) and a volume limb (dialysis). Physician "
            "certification required; annual review. ⚠ THE VOLUME LIMB IS DIALYSIS-ONLY — Aurora "
            "has no general medical-waste allowance, unlike Vaughan's 20-bag exemption."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.aurora.ca/town-services/accessibility/", "amount_url": "",
        "eligibility_url": "https://www.aurora.ca/town-services/accessibility/",
        "apply_url": "https://www.aurora.ca/town-services/accessibility/",
        "contact_url": "https://www.aurora.ca/town-services/accessibility/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Access Aurora 905-727-1375, 100 John West Way. ⚠⚠ A DISCOVERABILITY FAILURE THAT IS A "
            "FACT ABOUT THE SERVICE, NOT ABOUT OUR CRAWL: this programme is published on Aurora's "
            "ACCESSIBILITY page, inside a collapsed accordion, and appears on no waste or "
            "recycling page. A caregiver searching the Town's waste section will conclude Aurora "
            "offers nothing. That belongs in the answer — tell them where it lives. It is the same "
            "miss shape as Markham Public Library's Work Experience Program and as York's library "
            "sensory collections, which live in the catalogue rather than on accessibility pages. "
            "⭐ REGION-WIDE: York Region's own waste lookup directs adult incontinence products to "
            "the green bin, which takes volume out of any bag limit. Vaughan's 20-bag medical "
            "exemption is prog_vaughan_medical_waste_exemption. Aurora's other disability doors — "
            "Inclusion Services and windrow removal — run through the same phone number."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Annual review with physician certification.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_eg_accessible_parking_exemption",
        "name": "Accessible Parking Exemption (Town of East Gwillimbury)",
        "short_name": "East Gwillimbury accessible parking exemption",
        "plain_language_summary": (
            "In East Gwillimbury a valid Accessible Parking Permit lets you park in some no-parking "
            "areas — and the Town says explicitly that this covers residents OR visitors, which "
            "matters if you are driving in for an appointment. Two things it does not do, and both "
            "get people ticketed. It does not beat the overnight ban: you still cannot leave a "
            "vehicle on the road between 2 and 6 a.m. without an on-street overnight parking "
            "permit. And permits are not valid during snow events. The exemption sits inside a "
            "one-year parking pilot that began May 1, 2026, so check it again around May 2027. "
            "Call 905-478-4282."),
        "jurisdiction": "local_on", "serves_municipalities": "East Gwillimbury",
        "administering_tier": "city",
        "administering_body": "Town of East Gwillimbury — By-law Services",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "The gate is the provincial Accessible Parking Permit, not a Town assessment. "
            "Verbatim: 'Accessible Parking Exemption - Residents or visitors with a valid "
            "Accessible Parking Permit may park in some no-parking areas.' ⭐ Explicitly NOT "
            "resident-gated."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No fee — the exemption follows the provincial permit.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "Highway Traffic Act, R.S.O. 1990, c. H.8",
        "overview_url": "https://www.eastgwillimbury.ca/en/government/parking-and-idling-control.aspx",
        "amount_url": "", "eligibility_url": "https://www.eastgwillimbury.ca/en/government/parking-and-idling-control.aspx",
        "apply_url": "", "contact_url": "https://www.eastgwillimbury.ca/en/government/parking-and-idling-control.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Town of East Gwillimbury 905-478-4282, Civic Centre, 19000 Leslie Street, Sharon L9N "
            "0H9. ⚠ THE OPERATIONAL TRAP, verbatim: 'You do not leave your parked vehicle on the "
            "road between 2 and 6 a.m., unless you have an on-street overnight parking permit.' An "
            "Accessible Parking Permit does NOT beat East Gwillimbury's overnight ban, and permits "
            "are not valid during snow events. A family with a permit and an accessible van "
            "parked overnight will still be ticketed. ⏰ REFRESH TRIGGER, SET IT: the exemption "
            "sits inside a one-year parking pilot that began 2026-05-01 ('Learn more about EG's "
            "Parking Pilot Program'), so it is reviewable around May 2027 and should be re-checked "
            "then. East Gwillimbury's other two doors are the snow-removal grant "
            "(prog_eg_snow_removal_grant) and the water/wastewater bill deferral "
            "(prog_eg_water_wastewater_deferral)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Inside a one-year parking pilot begun 2026-05-01; re-check around May 2027.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_eg_water_wastewater_deferral",
        "name": "Water and wastewater bill deferral for seniors and low-income households (Town of East Gwillimbury)",
        "short_name": "East Gwillimbury water bill deferral",
        "plain_language_summary": (
            "East Gwillimbury runs a second deferral that almost nobody knows about. Everyone "
            "hears about deferring property tax; the Town also lets eligible households defer the "
            "water and wastewater bill. We can tell you it exists, because the Town says so on its "
            "own page, and we can tell you where the form is — but we have not read the form's "
            "eligibility rules, so do not assume they are the same as the tax deferral's. Ask "
            "before you apply. Call 905-478-4282 and ask for the Seniors and Low Income Deferral "
            "for water."),
        "jurisdiction": "local_on", "serves_municipalities": "East Gwillimbury",
        "administering_tier": "city",
        "administering_body": "Town of East Gwillimbury — Revenue Services",
        "program_type": "income_support", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "low_income_or_senior_or_physical_disability",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "⚠ THE ELIGIBILITY PROSE IS UNREAD AND MUST NOT BE INFERRED. All that is verified is "
            "the Town's own sentence: 'The Town also has a similar deferral option for "
            "water/wastewater.' The form sits at "
            "forms.eastgwillimbury.ca/Taxes_Water_Sewer/Seniors-Low-Income-Deferral-Water-Application "
            "and its criteria have not been read by anyone. ⛔ DO NOT COPY THE PROPERTY-TAX "
            "DEFERRAL'S RULES ACROSS — that is exactly the mistake the York tax-deferral "
            "correction exists to fix, and the tax programme's thresholds, deadline and by-law "
            "are its own."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Not published; a deferral postpones the bill, it does not cancel it.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "Municipal Act, 2001",
        "overview_url": "https://www.eastgwillimbury.ca/en/municipal-services/taxes.aspx",
        "amount_url": "", "eligibility_url": "",
        "apply_url": "https://forms.eastgwillimbury.ca/Taxes_Water_Sewer/Seniors-Low-Income-Deferral-Water-Application",
        "contact_url": "https://www.eastgwillimbury.ca/en/municipal-services/taxes.aspx",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Town of East Gwillimbury 905-478-4282, 19000 Leslie Street, Sharon L9N 0H9. "
            "CONFIDENCE MEDIUM AND THE REASON IS THE SIX-TEST BAR: the offer is first-party stated "
            "and there is a named door, but the form's own eligibility prose is unread, so this is "
            "a lead with a door rather than a fully evidenced row. It is carried because a SECOND "
            "deferral, on a bill that arrives every couple of months, is worth a family knowing "
            "about even in this state — and because Layer 1 carried nothing about it at all. "
            "⚠ RELATED BUT NOT THE SAME: York Region's Low-Income Seniors and Persons with "
            "Disabilities tax relief programme (prog_york_property_tax_deferral_pwd) is regional, "
            "administered at the town tax office, and eight of York's nine towns publish a "
            "September 30 deadline for it. Georgina publishes none, and a deadline cannot be "
            "inferred from its neighbours."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

# ═══════════════════════════════════════════════════════════════════════════════════════
# §A5 (continued) — THE LIBRARY LAYER
# ⭐ THE CROSS-TOWN SHAPE THE BUILD MUST PRESERVE: two of York's nine library systems offer
# NO home delivery at all — King and Whitchurch-Stouffville — and in both cases CELA is the
# only substitute, which covers a print disability but NOT a mobility-only case. Each row
# below carries its own half of that shape.
# ⛔ Vaughan Public Libraries' four collections do NOT ship: the verifier upheld LOW on
# currency and low does not ship. ⛔ "No sensory kit in eight of nine systems" is REFUTED at
# any count and is not encoded anywhere in these rows.
# ═══════════════════════════════════════════════════════════════════════════════════════

NEW_PROGRAMS += [
    {
        "program_id": "prog_aurora_pl_accessibility",
        "name": "Visiting Library Service and CELA registration (Aurora Public Library)",
        "short_name": "Aurora PL home delivery / CELA",
        "plain_language_summary": (
            "Aurora Public Library brings materials to people who are homebound and have no other "
            "way of getting them, and it registers people for CELA, the national accessible-format "
            "library, which mails audio and braille to your door. One honest caveat about the "
            "home-delivery side: it runs on volunteers and the library says so, so it is limited "
            "by how many are available rather than guaranteed. CELA registration works on "
            "self-identification — if you say you need it, you are eligible. Call 905-727-9494, "
            "extension 275 for CELA."),
        "jurisdiction": "local_on", "serves_municipalities": "Aurora",
        "administering_tier": "city", "administering_body": "Aurora Public Library",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory|physical_disability|any",
        "diagnosis_gate_notes": (
            "Home delivery gate, verbatim: 'homebound and have no alternative means of obtaining "
            "library materials'. CELA gate, verbatim, and it is unusually low: '...self-identify "
            "as requiring this service, then you are eligible for CELA registration' — no medical "
            "documentation."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Free. ⚠ RATIONED, NOT GUARANTEED: the library states the Visiting Library Service "
            "depends on 'availability of volunteers'. It is not a benefit you can insist on."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.aurorapl.ca/accessibility/", "amount_url": "",
        "eligibility_url": "https://www.aurorapl.ca/accessibility/",
        "apply_url": "https://www.aurorapl.ca/accessibility/",
        "contact_url": "https://www.aurorapl.ca/accessibility/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-727-9494; extension 275 for CELA. ⭐ CELA vs HOME DELIVERY IS THE DISTINCTION "
            "THAT DECIDES THE ANSWER: CELA mails accessible formats and covers a PRINT disability; "
            "home delivery covers a MOBILITY problem. A person who cannot get to the library but "
            "reads ordinary print needs the second, and CELA is no substitute. Across York, King "
            "and Whitchurch-Stouffville offer CELA and no home delivery at all."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_king_library_cela",
        "name": "CELA accessible-format library service (King Township Public Library)",
        "short_name": "King Township PL CELA",
        "plain_language_summary": (
            "King Township Public Library registers residents for CELA, which mails accessible "
            "formats — audio, braille, e-text — to your home, and you qualify by saying you need "
            "it rather than by proving anything. Be clear about the limit, because it is the "
            "whole answer for some families: King does not run a home delivery service. If the "
            "problem is a print disability, CELA solves it. If the problem is that you cannot get "
            "to the library but read ordinary print, King has nothing for that and the honest "
            "answer is to look at a neighbouring system or ask the branch directly."),
        "jurisdiction": "local_on", "serves_municipalities": "King",
        "administering_tier": "city", "administering_body": "King Township Public Library",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory",
        "diagnosis_gate_notes": (
            "CELA's self-identification clause, confirmed on King's page: a person who "
            "self-identifies as requiring the service is eligible to register. No medical "
            "documentation."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.kinglibrary.ca/accessibility", "amount_url": "",
        "eligibility_url": "https://www.kinglibrary.ca/accessibility",
        "apply_url": "https://www.kinglibrary.ca/accessibility",
        "contact_url": "https://www.kinglibrary.ca/accessibility",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⛔ HOME DELIVERY IS A VERIFIED ABSENCE HERE, and it is one half of a cross-town "
            "shape: two of York's nine library systems offer no home delivery at all — King and "
            "Whitchurch-Stouffville — and in both cases CELA is the only substitute. CELA covers a "
            "print disability and does NOT cover a mobility-only case, so do not present it as "
            "equivalent. East Gwillimbury Public Library, by contrast, delivers to anyone who "
            "struggles to get in and does not require a disability at all "
            "(prog_eg_library_home_service)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_eg_library_home_service",
        "name": "Home Library Service (East Gwillimbury Public Library)",
        "short_name": "East Gwillimbury PL home library service",
        "plain_language_summary": (
            "East Gwillimbury's home delivery is the most open door of its kind in York and the "
            "row must not narrow it: the library asks whether you struggle to get to the library "
            "due to any sort of limitation, and names busy families and shift workers alongside "
            "anyone who has difficulty making the trip. You do not have to prove a disability, "
            "because East Gwillimbury deliberately does not require one. Most York library "
            "delivery services gate on disability or being homebound, so a caregiver who assumes "
            "they must qualify for something will never ask. Call the Holland Landing Branch at "
            "905-836-6492."),
        "jurisdiction": "local_on", "serves_municipalities": "East Gwillimbury",
        "administering_tier": "city", "administering_body": "East Gwillimbury Public Library",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "⭐ THE GATE IS DELIBERATELY BROAD AND MUST NOT BE NARROWED IN THE ANSWER, verbatim: "
            "'Do you struggle to get to the library due to any sort of limitation?' and 'a "
            "convenient solution for busy families, shift workers, or anyone who may have "
            "difficulty making a trip to the Library.' No disability, no homebound status, no "
            "documentation."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.egpl.ca/services/home-library-service", "amount_url": "",
        "eligibility_url": "https://www.egpl.ca/services/home-library-service",
        "apply_url": "https://www.egpl.ca/services/home-library-service",
        "contact_url": "https://www.egpl.ca/services/home-library-service",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Holland Landing Branch 905-836-6492. ⭐ WHY THE BREADTH IS THE FIND: a caregiver who "
            "has been refused or deterred by a disability test elsewhere in York will not think to "
            "ask here, and the phrase they need to hear is that no proof is required. Compare "
            "Aurora ('homebound and have no alternative means'), Georgina ('unable to visit the "
            "library in person for an extended period due to disability, illness, or surgery') and "
            "King and Whitchurch-Stouffville, which have no home delivery at all."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_georgina_library_vls",
        "name": "Visiting Library Service (Georgina Public Library)",
        "short_name": "Georgina PL visiting library service",
        "plain_language_summary": (
            "Georgina Public Library delivers to people who cannot visit in person for an extended "
            "period because of disability, illness or surgery — note that it is not gated on age, "
            "so a 30-year-old recovering from surgery qualifies as much as an older neighbour. "
            "There are no fines on the service. One limit worth knowing before you ask: the "
            "volunteers are not authorised to drive you to a branch, so this is delivery of "
            "materials, not a ride. Call 905-476-5762."),
        "jurisdiction": "local_on", "serves_municipalities": "Georgina",
        "administering_tier": "city", "administering_body": "Georgina Public Library",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'unable to visit the library in person for an extended period due to "
            "disability, illness, or surgery'. Age-open — not a seniors' service, which is how "
            "most families read a home-delivery offer."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free, and the library publishes that there are 'no fines charged'.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.georginalibrary.ca/services/visiting-library-service/",
        "amount_url": "", "eligibility_url": "https://www.georginalibrary.ca/services/visiting-library-service/",
        "apply_url": "https://www.georginalibrary.ca/services/visiting-library-service/",
        "contact_url": "https://www.georginalibrary.ca/services/visiting-library-service/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-476-5762. ⚠ THE LIMIT, verbatim: 'VLS volunteers are not authorized to transport "
            "VLS patrons to our branches.' It is materials delivery, not transportation, and a "
            "family hoping for a lift should be told before they ask. Georgina also lends C-Pen "
            "reading devices, framed by the library for 'dyslexia, vision impairments, or other "
            "reading challenges' — that collection lives in the catalogue, not on the "
            "accessibility page, which is where most sweeps look and miss it."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_ws_library_accessibility",
        "name": "Accessible formats and communication supports (Whitchurch-Stouffville Public Library)",
        "short_name": "Whitchurch-Stouffville PL accessibility",
        "plain_language_summary": (
            "Whitchurch-Stouffville Public Library serves people who are visually impaired or who "
            "struggle with reading or language, and it commits to providing accessible formats and "
            "communication supports for all library-created documents on request — a broad "
            "commitment, and one you can hold them to. What it does not have is home delivery: "
            "there is none here. If getting to the branch is the problem rather than reading print, "
            "the honest answer is that CELA registration is the only substitute and it does not "
            "cover a mobility-only case. Email explore@wsplibrary.ca or call 905-642-7323."),
        "jurisdiction": "local_on", "serves_municipalities": "Whitchurch-Stouffville",
        "administering_tier": "city",
        "administering_body": "Whitchurch-Stouffville Public Library",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory|any",
        "diagnosis_gate_notes": (
            "Verbatim: services for people who are 'visually impaired, or struggle with reading or "
            "language', and 'accessible formats and communication supports for all Library-created "
            "documents upon request'. The second clause has no eligibility test at all — it is on "
            "request."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "Accessibility for Ontarians with Disabilities Act, 2005",
        "overview_url": "https://www.wsplibrary.ca/accessibility/", "amount_url": "",
        "eligibility_url": "https://www.wsplibrary.ca/accessibility/",
        "apply_url": "", "contact_url": "https://www.wsplibrary.ca/accessibility/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "explore@wsplibrary.ca, 905-642-7323. ⛔ HOME DELIVERY IS A VERIFIED ABSENCE — the "
            "other half of the King/Whitchurch-Stouffville pair, the two of York's nine systems "
            "with no delivery at all. ⭐ The library DOES publish a catalogue collection named "
            "'Sensory Kit'. That matters because a sweep once concluded that eight of York's nine "
            "systems had no borrowable sensory or disability collection; that finding is REFUTED "
            "and must not be repeated at any count. In York libraries this kind of lending lives "
            "in the catalogue, and accessibility pages describe in-branch technology instead — an "
            "absence found in one place is not an absence."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_newmarket_pl_accessibility",
        "name": "Support-person admission and Visiting Library Service (Newmarket Public Library)",
        "short_name": "Newmarket PL support person / home delivery",
        "plain_language_summary": (
            "Two things at Newmarket Public Library are worth knowing. If you have a support "
            "person, they can attend a library program with you at no extra charge — the same "
            "benefit Aurora calls a Mediator Pass and Georgina calls free caregiver admission. And "
            "if you cannot come in person, the library will deliver books to your home. Call "
            "905-953-5110 extension 4880."),
        "jurisdiction": "local_on", "serves_municipalities": "Newmarket",
        "administering_tier": "city", "administering_body": "Newmarket Public Library",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim, both limbs: 'If you have a support person, that person may attend a program "
            "with you at no extra charge.' and 'Visiting Library Service - If you are unable to "
            "come to the library in person, we can provide delivery of books to your home.' "
            "Neither limb states a diagnosis test."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free; the support person's admission costs nothing.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.newmarketpl.ca/services/accessibility", "amount_url": "",
        "eligibility_url": "https://www.newmarketpl.ca/services/accessibility",
        "apply_url": "", "contact_url": "https://www.newmarketpl.ca/services/accessibility",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "905-953-5110 x4880. ⚠ SHIPPED AT MEDIUM ON PURPOSE, AND THE REASON IS A METHOD "
            "POINT WORTH KEEPING: an earlier read called this page 'first-party dated' because it "
            "carries an alert banner stamped 'Updated: August 12, 2026'. That banner is a "
            "site-wide notice about painting a staircase — 'from August 16 - 23, 2026, the front "
            "staircase outside the library will be closed for painting ... You can still enter the "
            "library using the accessible ramp.' A dated artifact ON a page is not a dated signal "
            "FOR the page's content. The support-person rule has no date on it, so currency is "
            "medium. ⭐ Newmarket is one of at least five York municipalities where free companion "
            "or support-person admission exists under a different local name — Aurora 'Mediator', "
            "Vaughan 'Support Person Access', Markham and King 'external support person', Georgina "
            "'caregiver or volunteer'. Nobody searching 'support person' finds 'Mediator'."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

# ═══════════════════════════════════════════════════════════════════════════════════════
# §A4 — THE COMMUNITY ANNEX: meals, hospice, bereavement, adapted sport
# ⚠ The hospice axis was explicitly NOT CLOSED by the verification pass — its absences stay
# open and none of them is written here as a verified absence.
# ═══════════════════════════════════════════════════════════════════════════════════════

NEW_PROGRAMS += [
    {
        "program_id": "prog_circle_of_care_mow_york",
        "name": "Meals on Wheels (Circle of Care) — five York municipalities",
        "short_name": "Circle of Care Meals on Wheels (York)",
        "plain_language_summary": (
            "Circle of Care delivers meals in King City, Aurora, Newmarket, Richmond Hill and "
            "Vaughan — and only those five, so Markham, Georgina, East Gwillimbury and "
            "Whitchurch-Stouffville are not covered. The eligibility is all three things at once, "
            "not any one of them: 55 or older with nutritional concerns, AND a physical, "
            "emotional, cognitive or developmental disability, AND difficulty shopping or cooking. "
            "The age floor is real — this is not a service for a 40-year-old with a disability, "
            "and being told otherwise wastes a phone call. Prices are not published; call "
            "416-635-2860 and ask."),
        "jurisdiction": "local_on",
        "serves_municipalities": "King|Aurora|Newmarket|Richmond Hill|Vaughan",
        "administering_tier": "region", "administering_body": "Circle of Care (Sinai Health)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "55", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|mental_health|intellectual_disability|developmental_disability",
        "diagnosis_gate_notes": (
            "⚠⚠ THE GATE IS CONJUNCTIVE AND THE 55 FLOOR MUST NEVER BE FLATTENED, verbatim: 'BE 55 "
            "OR OLDER with nutritional concerns; HAVE A PHYSICAL, EMOTIONAL, COGNITIVE, OR "
            "DEVELOPMENTAL DISABILITY; have difficulty shopping/cooking'. All three, not any. "
            "Against V1's population that leaves a 55-to-65 window and nothing below it. A row "
            "that drops the floor sends a 40-year-old to a door that will refuse them. ⭐ It "
            "passes the disability test because disability is REQUIRED here, not merely tolerated "
            "— unlike most meal services, where it appears only in a funder's registry record."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "⚠ NOT PUBLISHED — the organisation's own instruction is 'Call Circle of Care for list "
            "of pricing'. Cost is a phone question and this row does not guess at it."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.circleofcare.com/meals-on-wheels/", "amount_url": "",
        "eligibility_url": "https://www.circleofcare.com/meals-on-wheels/",
        "apply_url": "https://www.circleofcare.com/meals-on-wheels/",
        "contact_url": "https://www.circleofcare.com/meals-on-wheels/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "416-635-2860; head office postal M2P 2A9 (Toronto — the organisation is Toronto-based "
            "and delivers into five York municipalities, which is not the same as having a York "
            "office). CURRENCY: first-party and dated — circleofcare.com/news/ carries bylined "
            "posts including August 17, 2026, three days before verification, plus July 2026 posts "
            "and 'Celebrating Our 2025-2026 Champions of Care Winners - June 18, 2026'. The "
            "organisation is unambiguously operating. ⚠ CATCHMENT IS FIVE OF NINE and that is the "
            "first thing to check before recommending it. ⚠ DO NOT SUBSTITUTE CHATS' Meals on "
            "Wheels for the other four towns: CHATS publishes no eligibility section at all on its "
            "own site, its own mission speaks of 'older adults and their caregivers', and its "
            "contact address is seniorshelp@chats.on.ca — the disability limb exists only in a "
            "funder's registry record, so whether it serves a 44-year-old is an open phone "
            "question. A registry sentence is strong for existence and weak for a gate."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

NEW_RESOURCES += [
    {
        "resource_id": "loc_yrdsb_transitions_hub",
        "name": "YRDSB Transitions Hub and Transition Navigators",
        "short_name": "YRDSB Transitions Hub",
        "plain_language_summary": (
            "York Region District School Board keeps one place for everything about transitions — "
            "starting Kindergarten, moving between schools, the daily transitions inside a school "
            "day, and the big one, adulthood — with staff it calls Transition Navigators. The "
            "reason to know it exists is the email address: transition.strategy@yrdsb.ca reaches "
            "the people who do this work, where every other board channel routes you to a general "
            "line. It is a navigation surface, not a benefit — there is nothing to apply for."),
        "resource_type": "intake_routing", "jurisdiction": "local_on",
        "geography_type": "school_board", "serves_municipalities": YORK9,
        "service_system_region": "York Region", "administers_programs": "",
        "parent_org": "York Region District School Board",
        "address": "60 Wellington Street West, Aurora, ON L4G 3H2",
        "phone": "905-727-0022",
        "overview_url": "https://www2.yrdsb.ca/student-support/special-education/transitions-hub",
        "intake_url": "https://www2.yrdsb.ca/student-support/special-education/transitions-hub",
        "contact_url": "https://www2.yrdsb.ca/student-support/special-education/transitions-hub",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "⭐ THE NAMED MAILBOX IS THE VALUE, published verbatim on the page: 'Email "
            "transition.strategy@yrdsb.ca'. 'Transition Navigators' is the board's own term, used "
            "on the page. The hub's own sub-pages, from its nav: Kindergarten - Elementary - "
            "Secondary - Adulthood - Accommodations - Advocacy - Core Skills - Daily Transitions - "
            "Transitioning to a New School - Skill Development for Day Program Pathway - Who is "
            "Who. It also publishes 'YRDSB Transition Strategy: Toward Disability Justice' as a "
            "PDF. ⚠ NO ELIGIBILITY PROSE AND NOTHING TO APPLY FOR — it is routing, not a "
            "programme, and should never be offered as a service a family can be referred into. "
            "CURRENCY: a live, maintained page carrying a 2026 copyright, but the copyright is "
            "site-wide and is not a stamp on the content — hence medium. ⚠ The page's chrome "
            "carries a link to yorkworks.ca, a dead service on a live domain; do not follow or "
            "store it. The board's actual programmes are prog_yrdsb_work_experience (the entry "
            "rung, 15-21), prog_yrdsb_peak (November 15 referral deadline) and "
            "prog_york_project_search."),
    },
    {
        "resource_id": "loc_ycdsb_seac",
        "name": "YCDSB Special Education Advisory Committee and its York member associations",
        "short_name": "YCDSB SEAC",
        "plain_language_summary": (
            "The York Catholic board's Special Education Advisory Committee is made up of parent "
            "and community associations, and its own page says members are there as a resource "
            "for students with exceptional needs, their parents and guardians, schools, educators "
            "and the community. That makes the member list a short, board-vetted directory of "
            "places to call. Five of the bodies on it are York-based disability organisations: "
            "Autism Ontario's York representation, Community Living York South, the Down Syndrome "
            "Association of York Region, the Learning Disabilities Association of York-Simcoe, and "
            "York Hills Centre for Children, Youth and Families. A sixth entry is York Region's "
            "own Early Intervention Services, which is the Region, not an association. Email "
            "SEACinfo@ycdsb.ca."),
        "resource_type": "advocacy_legal", "jurisdiction": "local_on",
        "geography_type": "school_board", "serves_municipalities": YORK9,
        "service_system_region": "York Region", "administers_programs": "",
        "parent_org": "York Catholic District School Board",
        "address": "320 Bloomington Road West, Aurora, ON L4G 0M1",
        "phone": "905-713-1211",
        "overview_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "intake_url": "", "contact_url": "https://www.ycdsb.ca/programs-services/special-education/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "SEACinfo@ycdsb.ca; board line 905-713-1211 / 416-221-5051. The committee's own "
            "sentence, verbatim: 'SEAC members are available as a resource for students with "
            "exceptional needs, parents/guardians of such students, schools, educators, trustees "
            "and the community.' Composition is set by Regulation 464/97 and the committee meets "
            "at least ten times a year. ⚠ WRITE IT AS FIVE YORK BODIES PLUS A POINTER TO THE "
            "REGION, NOT AS 'EIGHT DISABILITY ASSOCIATIONS'. The live list names nine "
            "organisations and four of them do not belong in an answer to a York family: ABC "
            "Ontario is the Association for Bright Children, a GIFTEDNESS body with no York "
            "chapter — giftedness is an Education Act exceptionality, not a disability, so it is a "
            "reject under the disability-relevance rule; Easter Seals Ontario (M3C 3N6) and "
            "Inclusion Action in Ontario (N3Y 4M7, Norfolk County) are out-of-region "
            "headquarters; and 'Early Intervention Services, York Region' IS York Region itself "
            "(loc_york_eis) and must not be double-carried as an independent association. "
            "⛔ NEVER COPY THE BOARD'S LINK FOR THE LEARNING DISABILITIES ASSOCIATION. YCDSB's own "
            "current page publishes ldayr.org, which today resolves to a Turkish online casino. "
            "The organisation's real domain is ldays.org (carried as loc_ldays; LDAYR is an alias "
            "only). The board fixed two other stale links on the same list and missed this one — "
            "which is exactly why an aggregator's link is not evidence. ⚠ AUTISM ONTARIO'S CHAPTER "
            "STRUCTURE IS GONE: autismontario.com/york 404s, as do /chapters and every york-region "
            "variant. The site now organises by region and /region/central-east is live with a "
            "named coordinator — but that page never says 'York', so Central-East-covers-York is a "
            "lead, not a verified catchment, and the 2023 flyer's autismyork@aol.com address and "
            "Richmond Hill address are legacy. Confirming York's current Autism Ontario route is a "
            "phone item."),
    },
    {
        "resource_id": "loc_kaylas_childrens_centre",
        "name": "Kayla's Children Centre (Thornhill, Vaughan)",
        "short_name": "Kayla's Children Centre",
        "plain_language_summary": (
            "Kayla's Children Centre in Thornhill is one organisation doing what usually takes "
            "five, for children with disabilities and complex medical needs from six weeks old to "
            "21: a licensed daycare and specialised school, an accredited high school, an on-site "
            "therapy clinic with physiotherapy, occupational therapy, speech-language pathology "
            "and music therapy, early intervention for infants, overnight and weekend respite, "
            "adapted sports, life skills programs for teens, day and overnight camps, and a "
            "hydrotherapy pool — the only fully accessible therapy pool in York Region. It is at "
            "36 Atkinson Avenue, Thornhill L4J 8C9. Call (905) 738-5542 or email office@kaylas.org."),
        "resource_type": "service_provider", "jurisdiction": "local_on",
        "geography_type": "municipal", "serves_municipalities": "Vaughan|Markham|Richmond Hill",
        "service_system_region": "York Region", "administers_programs": "",
        "parent_org": "",
        "address": "36 Atkinson Avenue, Thornhill, ON L4J 8C9",
        "phone": "905-738-5542",
        "overview_url": "https://kaylaschildrencentre.org/about/",
        "intake_url": "https://kaylaschildrencentre.org/therapy-clinic/",
        "contact_url": "https://kaylaschildrencentre.org/contact/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "(905) 738-5542, office@kaylas.org or office@kaylaschildrencentre.org, 36 Atkinson "
            "Avenue, Thornhill ON L4J 8C9 (L4J is the Vaughan side of Thornhill), Charitable Reg. "
            "No. 12646 2332 RR0001. ⚠ THIS ROW EXISTS BECAUSE ONE PAGE-LOAD CLOSED IT. It was "
            "shelved with all its service facts verified and NO domain, phone or address recorded "
            "anywhere in the verification files — and a row with no door is not a row. The domain "
            "is kaylaschildrencentre.org, with an S on 'children' and no S on the second word; the "
            "obvious variant does not resolve, which is exactly the false-absence trap a TLD or "
            "spelling guess produces. WHAT IT IS, verbatim from its own /about/ page: 'Kayla's "
            "Children Centre is a school, therapy clinic, recreation and respite centre, and camp "
            "for children with disabilities and complex medical needs. Our centre supports "
            "children aged 6 weeks to 21 years'; the programme list names 'a licensed daycare and "
            "specialized school; an accredited high school; an on-site therapy clinic; early "
            "intervention for infants; overnight and weekend respite; adapted sports; life skills "
            "programs for teens; a state-of-the-art hydrotherapy pool; and day and overnight "
            "camps'. The pool, verbatim: 'the only fully accessible therapy pool in York Region'. "
            "⭐ THE LICENSED DAYCARE IS THE OPERATIONALLY INTERESTING PART: a disability camp or "
            "programme run by a CWELCC-enrolled licensed child-care operator carries the capped "
            "provincial rate for ages 2-5, which can change the price of a summer by thousands. "
            "Ask about it by name. That is a MECHANISM, not a programme, and it is a cross-area "
            "question for a core batch rather than something to encode here. CURRENCY: first-party "
            "and dated — the /about/ page's own stamp is 2026-05-28 and the footer reads © 2026. "
            "⚠ TWO FACTS FROM AN EARLIER SWEEP ARE NOT CARRIED because they did not appear on the "
            "pages loaded 2026-08-20: a $50-a-night respite apartment rate, and a 'no diagnosis or "
            "disability necessary' clause on the therapy clinic. Ask about both rather than "
            "quoting them."),
    },
]

NEW_RESOURCES += [
    {
        "resource_id": "loc_hope_house_hospice",
        "name": "Hope House Community Hospice (Aurora)",
        "short_name": "Hope House Community Hospice",
        "plain_language_summary": (
            "Hope House is worth knowing about long before anyone is dying. Its caregiver support "
            "and bereavement programs are free, you refer yourself, and you do not have to be a "
            "client of the hospice to use them. It supports caregivers of all ages, runs a "
            "children's grief program called HUUG, and has a service for young caregivers — a "
            "group nothing else in this data covers. Its catchment is King Township, south Aurora "
            "and Richmond Hill, but the clause that matters is the next one: people from other "
            "parts of York Region are welcome if the programs are not available at their local "
            "hospice. So ask, wherever you live. 15105 Yonge Street Unit 105, Aurora L4G 1M3, "
            "905-727-6815."),
        "resource_type": "service_provider", "jurisdiction": "local_on",
        "geography_type": "municipal", "serves_municipalities": "King|Aurora|Richmond Hill",
        "service_system_region": "York Region", "administers_programs": "",
        "parent_org": "", "address": "15105 Yonge Street, Unit 105, Aurora, ON L4G 1M3",
        "phone": "905-727-6815",
        "overview_url": "https://hopehousehospice.com/how-we-help",
        "intake_url": "https://hopehousehospice.com/how-we-help",
        "contact_url": "https://hopehousehospice.com/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-727-6815, fax 905-727-1134, info@ / admin@ / programs@hopehousehospice.com, "
            "Mon-Fri 9:00-4:00; the administrative office is in Suite 202A. CATCHMENT AND ITS "
            "OVERFLOW CLAUSE MUST TRAVEL TOGETHER, verbatim: 'KING TOWNSHIP, SOUTH AURORA & "
            "RICHMOND HILL. Individuals from other areas of York Region are welcome to attend if "
            "programs are not available at their local hospice.' Quoting the catchment without the "
            "overflow turns a region-wide service into a three-town one. ⭐ THE REASON TO SHIP IT "
            "IS THE CAREGIVER AND BEREAVEMENT SIDE, NOT A BED: free, self-referral, open to "
            "non-clients, caregivers of all ages, a children's stream (HUUG) and a young-caregiver "
            "service — a category with no coverage anywhere else in Layer 1. ⛔ DO NOT STORE A "
            "RICHMOND HILL OFFICE AT 10909 YONGE ST, SUITE 212. A critic added it; the "
            "organisation's own contact page publishes ONE location, the Aurora address above, "
            "with zero occurrences of 'Richmond Hill'. A critic's added depth is subject to the "
            "same bar as a finder's. Whether a Richmond Hill site exists is a phone question. "
            "CURRENCY: first-party — hopehousehospice.com/how-we-help carries dated programming "
            "into October 2026 and the footer reads '© Copyright 2026 Hope House Community "
            "Hospice'. ⭐ FOR A BEREAVED CHILD IN YORK the routes are Hope House's HUUG or Hospice "
            "Georgina — Bereaved Families of Ontario York Region has no under-17 stream."),
    },
    {
        "resource_id": "loc_margaret_bahen_hospice",
        "name": "Margaret Bahen Hospice (Newmarket)",
        "short_name": "Margaret Bahen Hospice",
        "plain_language_summary": (
            "Margaret Bahen is a residential hospice in Newmarket that also runs visiting hospice "
            "services across the area and partners with five community hospice organisations to "
            "deliver palliative care and support groups throughout York Region. If you are "
            "comparing residences, one number decides a lot: Margaret Bahen works to roughly a "
            "three-month prognosis where Hill House works to one month, so they are not "
            "interchangeable and the right door depends on where things stand. Call 905-967-1500 "
            "or email info@myhospice.ca."),
        "resource_type": "service_provider", "jurisdiction": "local_on",
        "geography_type": "region", "serves_municipalities": YORK9,
        "service_system_region": "York Region", "administers_programs": "",
        "parent_org": "", "address": "Newmarket, ON", "phone": "905-967-1500",
        "overview_url": "https://myhospice.ca/", "intake_url": "https://myhospice.ca/community-hospice/",
        "contact_url": "https://myhospice.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "T. 905.967.1500, F. 905.967.1515, info@myhospice.ca. ⚠ THE DOMAIN WAS WRONG IN THE "
            "REGISTER AND THAT IS WHY THIS ROW LOOKED GATED: betterlivinghealth.ca returns 200 but "
            "redirects to /password, which reads like a gated operator. The operator's live site "
            "is myhospice.ca — footer '© 2026, Margaret Bahen Hospice', with 2026-dated events "
            "(Hike for Hospice 2026, Tee Off for Hospice 2026). Currency and contact both close "
            "first-party. ⭐ A STRUCTURAL FACT WORTH CHASING, verbatim: 'In addition to our "
            "residential hospice, we provide visiting hospice services across the Central Local "
            "Health Integration Network (CLHIN). We partner with 5 community hospice organizations "
            "to deliver palliative care and support group services throughout the York region.' "
            "The five are JS-rendered and unnamed in extractable text — naming them would be a "
            "hospice's own enumeration of York's community-hospice set and is the highest-value "
            "open thread on this axis. ⚠ KEEP THE DECISION-CHANGING CONTRAST: Margaret Bahen works "
            "to about a three-month prognosis, Hill House (loc_hill_house_hospice) to one month. "
            "⚠ Doane House Hospice in Newmarket routes to the same info@myhospice.ca address but "
            "has no first-party dated artifact of its own — its newest site signal is a sitemap "
            "generated in 2012 — so it is not carried as a row."),
    },
    {
        "resource_id": "loc_hill_house_hospice",
        "name": "Hill House Hospice (Richmond Hill)",
        "short_name": "Hill House Hospice",
        "plain_language_summary": (
            "Hill House is a residential hospice for adults, and the number that separates it from "
            "the other York residence is the prognosis it works to: about one month, where "
            "Margaret Bahen works to about three. Neither website spells that out, so a family "
            "comparing the two from their web pages alone would get it wrong. Call 905-737-9308. "
            "One note on the address on the internet: the .ca version of its domain does not "
            "exist, and searching it makes the organisation look closed — the live site is "
            "hillhousehospice.com."),
        "resource_type": "service_provider", "jurisdiction": "local_on",
        "geography_type": "municipal", "serves_municipalities": "Richmond Hill|Markham|Vaughan|Aurora|King",
        "service_system_region": "York Region", "administers_programs": "",
        "parent_org": "", "address": "Richmond Hill, ON", "phone": "905-737-9308",
        "overview_url": "https://hillhousehospice.com/",
        "intake_url": "https://hillhousehospice.com/",
        "contact_url": "https://hillhousehospice.com/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "905-737-9308; Charitable Business No. 869834648 RR0001. ⚠ A DOMAIN ERROR HID A LIVE "
            "ORGANISATION: hillhousehospice.CA is DNS NXDOMAIN and an earlier record stopped "
            "there. hillhousehospice.COM is live, 221,536 bytes, titled 'Hospice Care Services - "
            "Hill House Hospice'. The organisation was one character away from being recorded as "
            "gone. A TLD guess produces false absences in both directions. ⚠ CURRENCY IS THE "
            "REASON THIS IS MEDIUM AND NOT HIGH, stated plainly: its own newest dated publication "
            "is a 'Fall 2025 Newsletter' (about ten months old at verification) and the site "
            "footer reads 'Copyright © 2023'. First-party is not the same as current. Re-verify on "
            "the next refresh. ⚠ TWO FACTS THE ORGANISATION'S OWN ADMISSION PAGE OMITS and a "
            "registry supplies — that it serves ADULTS, and the one-month prognosis — are carried "
            "here labelled as registry-sourced, because a family comparing York's two residences "
            "would get this wrong from the websites alone. Registries are good evidence of "
            "existence and catchment and weak evidence of currency; here they are the only source "
            "for the gate itself, so confirm on the phone before anyone plans around it."),
    },
    {
        "resource_id": "loc_hospice_georgina",
        "name": "Hospice Georgina (Sutton West)",
        "short_name": "Hospice Georgina",
        "plain_language_summary": (
            "Hospice Georgina serves the north end of York Region from Sutton West, and it "
            "publishes one sentence that nothing else in this data says: there is no fee for "
            "services and you do not need an OHIP card. For a family without status, without "
            "coverage, or in the gap between coverages, that removes the question that stops most "
            "people from calling. It also supports bereaved children, which is rare in York. Unit "
            "C, PO Box 721, Sutton West L0E 1R0, (905) 722-9333."),
        "resource_type": "service_provider", "jurisdiction": "local_on",
        "geography_type": "municipal", "serves_municipalities": "Georgina|East Gwillimbury",
        "service_system_region": "York Region", "administers_programs": "",
        "parent_org": "", "address": "Unit C, PO Box 721, Sutton West, ON L0E 1R0",
        "phone": "905-722-9333",
        "overview_url": "https://hospicegeorgina.com/", "intake_url": "https://hospicegeorgina.com/",
        "contact_url": "https://hospicegeorgina.com/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Tel/fax (905) 722-9333; Charitable Registration 870166436RR0001; footer '© 2025 "
            "Hospice Georgina'. ⭐ KEEP THE CLAUSE VERBATIM: 'There is no fee for services and you "
            "do not need an OHIP card' — the only service in this register that explicitly waives "
            "the health-card requirement, and for some families it is the whole reason they will "
            "make the call. ⚠ Do not store hospicegeorgina.ca; it is NXDOMAIN. The .com is the "
            "live site. L0E is Sutton West, inside Georgina and inside York Region. ⭐ FOR A "
            "BEREAVED CHILD in York the two routes are Hope House's HUUG and this organisation — "
            "Bereaved Families of Ontario York Region starts at 17."),
    },
    {
        "resource_id": "loc_hospice_vaughan",
        "name": "Cortellucci Hospice Vaughan",
        "short_name": "Cortellucci Hospice Vaughan",
        "plain_language_summary": (
            "Cortellucci Hospice Vaughan fills a gap in York's largest city, which had no hospice "
            "at all in earlier sweeps of this landscape. It runs a 12-bed residence and a set of "
            "community services that start from diagnosis rather than from the last weeks: a "
            "personalised care plan, psychosocial and emotional support, in-home social visits, "
            "workshops, and wellness activities including yoga, meditation and reiki, plus grief "
            "and bereavement support through individual counselling, support groups and memorial "
            "opportunities. The organisation's own words are that programs and services are "
            "provided to people of all ages, free of charge. 9383 Islington Avenue, Vaughan L4H "
            "3G7, 905-850-6266."),
        "resource_type": "service_provider", "jurisdiction": "local_on",
        "geography_type": "municipal", "serves_municipalities": "Vaughan|King",
        "service_system_region": "York Region", "administers_programs": "",
        "parent_org": "", "address": "9383 Islington Avenue, Vaughan, ON L4H 3G7",
        "phone": "905-850-6266",
        "overview_url": "https://hospicevaughan.com/",
        "intake_url": "https://hospicevaughan.com/community-services/",
        "contact_url": "https://hospicevaughan.com/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Phone 1-905-850-6266; Community Services referral fax 1-905-850-7987; Residence "
            "referral fax 1-289-256-2084; 9383 Islington Avenue, Vaughan ON L4H 3G7 "
            "(Vaughan/Woodbridge); charitable Reg# 88880-0547-RR0001. ⚠ THE ELIGIBILITY SENTENCE "
            "WAS RE-QUOTED FIRST-PARTY BEFORE THIS ROW SHIPPED, because the version in circulation "
            "was inherited rather than read: the organisation's own home page says 'Our programs "
            "and services are provided to people of all ages, free of charge.' Age-open and free, "
            "in its own words. A child-and-youth stream described elsewhere as '18 years or "
            "younger' did NOT appear on the pages loaded 2026-08-20 and is not carried. THE "
            "COMMUNITY SIDE, verbatim: care 'From diagnosis forward', a personalised care plan "
            "that 'evolves with their changing needs', 'psychosocial and emotional support, "
            "in-home social visits, and the opportunity to participate in educational workshops "
            "and wellness activities such as yoga, meditation, and reiki', plus grief and "
            "bereavement support. Twelve-bed residence with a published admission route. CURRENCY: "
            "first-party — the site publishes a '2025-2026 Annual Report' and '2024-2025 Financial "
            "Statements'; the footer copyright reads 2025."),
    },
    {
        "resource_id": "loc_evergreen_hospice_markham",
        "name": "Evergreen Hospice (Markham)",
        "short_name": "Evergreen Hospice",
        "plain_language_summary": (
            "Evergreen Hospice serves Markham and the surrounding area from 5762 Highway 7. Its "
            "illness-support programs are open to people of all ages; its bereavement groups are "
            "for adults only, which is a real limit for a family with a grieving child. Evergreen "
            "also publishes something useful about the wider picture: there are no hospice "
            "residences currently operating in Markham, Stouffville or Thornhill — so if a "
            "residence is what you need, you will be travelling. Call 905-472-4128."),
        "resource_type": "service_provider", "jurisdiction": "local_on",
        "geography_type": "municipal",
        "serves_municipalities": "Markham|Whitchurch-Stouffville|Richmond Hill",
        "service_system_region": "York Region", "administers_programs": "",
        "parent_org": "", "address": "5762 Highway 7, Markham, ON L3P 1A8",
        "phone": "905-472-4128",
        "overview_url": "https://evgcares.org/", "intake_url": "https://evgcares.org/",
        "contact_url": "https://evgcares.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-472-4128 and 416-499-2185; 5762 Highway 7, Markham ON L3P 1A8. The address and "
            "phones are published in the site's own title and pages — an earlier record said "
            "'contact: not published', which was wrong. ⚠ STORE ONLY evgcares.org: "
            "evergreenhospice.ca times out and evergreenhospice.com is a parking lander. Neither "
            "failure means anything about the organisation. ⚠ KEEP THE SPLIT ELIGIBILITY: illness "
            "support is for 'people of all ages'; bereavement groups are adults-only. For a "
            "grieving child in York the routes are Hope House's HUUG and Hospice Georgina. "
            "⭐ A SOURCE-STATED ABSENCE WORTH CARRYING, because it is a hospice enumerating York's "
            "own residential set: 'there are no hospice residences currently operating in Markham, "
            "Stouffville or Thornhill.' The York residences that do operate are Margaret Bahen "
            "(Newmarket), Hill House (Richmond Hill) and Cortellucci (Vaughan). Site carries "
            "2026-dated content."),
    },
    {
        "resource_id": "loc_bfo_york_region",
        "name": "Bereaved Families of Ontario — York Region",
        "short_name": "BFO York Region",
        "plain_language_summary": (
            "Bereaved Families of Ontario York Region runs individual and group grief support for "
            "adults 18 and over, a separate stream for youth 17 to 24, and groups for people 55 "
            "and over. Know the gap before you call: there is no children's stream under 17. For a "
            "bereaved child in York the routes are Hope House's HUUG program in Aurora or Hospice "
            "Georgina, not this organisation. The crisis line is 1-855-310-2673."),
        "resource_type": "service_provider", "jurisdiction": "local_on",
        "geography_type": "region", "serves_municipalities": YORK9,
        "service_system_region": "York Region", "administers_programs": "",
        "parent_org": "Bereaved Families of Ontario", "address": "York Region, ON",
        "phone": "1-855-310-2673",
        "overview_url": "https://bfoyr.com/", "intake_url": "https://bfoyr.com/",
        "contact_url": "https://bfoyr.com/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Crisis line 1-855-310-2673; Charity Registration Number 865703318RR0001. "
            "⚠⚠ THE AGE GAP MUST SHIP WITH THE ROW: individual and group support 18+, a youth "
            "stream 17-24, seniors 55+, and NO under-17 children's stream. Sending a bereaved "
            "10-year-old's family here is a failure moment; the York routes for a child are Hope "
            "House (HUUG) and Hospice Georgina. ⚠ CURRENCY IS WHY THIS IS MEDIUM: the "
            "organisation's own site is staler than its registry record — the newest years found "
            "on the homepage were 2022 and 2024 — so the programme detail rests on the registry "
            "and the charity number and crisis line rest on the site. First-party is not the same "
            "as current, and here the registry is the fresher source. ⭐ CROSS-LINK ALREADY IN "
            "OUR DATA: 1-855-310-COPE is York's 310-COPE crisis line, carried as loc_yssn_crisis. "
            "The same number reaches both."),
    },
    {
        "resource_id": "loc_special_olympics_york",
        "name": "Special Olympics Ontario in York Region — York South and Newmarket & Area (York North)",
        "short_name": "Special Olympics York",
        "plain_language_summary": (
            "Special Olympics Ontario runs through local communities, and York has two: York "
            "South, coordinated by Margaret French, and Newmarket & Area, also called York North, "
            "coordinated by Leanne Harding. York South's published catchment names Richmond Hill, "
            "Markham, Thornhill, King City and Whitchurch-Stouffville — it does not name Vaughan, "
            "and yet York South runs bocce at Maple Community Centre in Vaughan. So if you live in "
            "Vaughan, do not read the catchment sentence and conclude you are not covered; ask. "
            "York South publishes per-sport fees between $15 and $110; York North does not publish "
            "its costs. Register through the provincial Athlete Intake Form."),
        "resource_type": "service_provider", "jurisdiction": "local_on",
        "geography_type": "region", "serves_municipalities": YORK9,
        "service_system_region": "York Region",
        "administers_programs": "", "parent_org": "Special Olympics Ontario",
        "address": "York Region, ON", "phone": "905-898-1676",
        "overview_url": "https://www1.specialolympicsontario.com/districts/greater-toronto-area/",
        "intake_url": "https://www1.specialolympicsontario.com/districts/greater-toronto-area/",
        "contact_url": "https://www1.specialolympicsontario.com/districts/greater-toronto-area/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "York South: Margaret French, mfrench195@gmail.com, 905-898-1676; over 200 registered "
            "athletes, 60+ volunteers and coaches; published per-sport fees $15-$110. York North / "
            "Newmarket & Area: Leanne Harding, Community Coordinator; cost unpublished, which is a "
            "phone question. ⚠ DO NOT USE THE LOCAL SITE'S REGISTRATION LINK — York South's "
            "athlete-registration URL 404s; use the provincial Athlete Intake Form. ⭐ THE VAUGHAN "
            "GAP IS REAL AND NEEDS ITS QUALIFIER. The GTA district page lists three York "
            "communities (Aurora, Newmarket & Area / York North, York South) with zero occurrences "
            "of 'Vaughan', and York South's own catchment sentence is 'The York South Community of "
            "Special Olympics Ontario is comprised of Richmond Hill, Markham, Thornhill, King City "
            "and Whitchurch-Stouffville', again with zero occurrences of 'Vaughan'. But York South "
            "demonstrably delivers there: 'Vaughan Bocce Head Coach- Alex Weick ... Location- "
            "Maple Community Centre 10190 Keele St, Vaughan Registration- $50.00'. ⚠ SHIP THE "
            "QUALIFIER OR NOT AT ALL: that same entry ends 'Program runs starting Thursday "
            "September 12, 2024', so the catchment-prose gap is verified today and the Vaughan "
            "programme's CURRENT operation is not. Say 'listed, schedule last published 2024 — "
            "confirm before travelling.' ⚠ York North's own site is a Google Sites page that "
            "extracts to navigation only; an athlete-count sentence attributed to it could not be "
            "reproduced, and that is a blocked read, not an absence. Its nav does carry a '2026 "
            "SOYN Basketball Tournament', the strongest local currency signal of the York "
            "communities. Its catchment was inferred from venue addresses, not from a published "
            "municipality list — hence medium."),
    },
    {
        "resource_id": "loc_islanders_sledge_hockey",
        "name": "Islanders Sledge Hockey Club (Markham / Thornhill)",
        "short_name": "Islanders Sledge Hockey",
        "plain_language_summary": (
            "The Islanders Sledge Hockey Club has been running since 1986 out of the R. J. "
            "Clatworthy Arena in Markham, and in its own words it is open to players of all ages, "
            "genders and abilities — one of very few adapted sport options in York with no age "
            "ceiling. One thing to expect: there is no club phone number. The only way in is a web "
            "form, and the club says it will call you back within two business days. Cost is not "
            "published, so ask when they call."),
        "resource_type": "service_provider", "jurisdiction": "local_on",
        "geography_type": "municipal", "serves_municipalities": "Markham|Richmond Hill|Vaughan",
        "service_system_region": "York Region", "administers_programs": "",
        "parent_org": "", "address": "R. J. Clatworthy Arena, Markham, ON", "phone": "",
        "overview_url": "https://islanderssledgehockey.ca/",
        "intake_url": "https://islanderssledgehockey.ca/",
        "contact_url": "https://islanderssledgehockey.ca/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "⚠ NO CLUB PHONE EXISTS — say so plainly rather than letting a family hunt for one. "
            "The only route in is a web form with a stated two-business-day callback, so a family "
            "in a hurry should submit it and expect a wait. Cost is unpublished: a phone question, "
            "once they call. ELIGIBILITY, verbatim: 'Established in 1986, the Islanders Sledge "
            "Hockey Club is open to players of all ages, genders, and abilities!' ⚠ CURRENCY IS "
            "MEDIUM AND THE REASON IS A METHOD POINT: the club's own newest dated content is 2025 "
            "('HOME OF THE 2025 CRUISERS CUP INTERMEDIATE C DIVISION CHAMPIONS'), with zero "
            "occurrences of 2026 on its homepage. The 2026 dates that circulate belong to the OSHA "
            "LEAGUE calendar, not to this club — a league date must not stand in for a club date, "
            "because it says the league is running, not that this team is. ⚠ parasportontario.ca "
            "returns HTTP 406 with a full body; a status-code-only check would discard a good page."),
    },
]


def append(path: Path, rows: list):
    with path.open(encoding="utf-8", newline="") as f:
        fieldnames = csv.DictReader(f).fieldnames
    existing = {r[fieldnames[0]] for r in csv.DictReader(path.open(encoding="utf-8"))}
    fresh = [r for r in rows if r[fieldnames[0]] not in existing]
    if not fresh:
        print(f"  {path.name}: nothing new")
        return
    missing = {k for r in fresh for k in r} - set(fieldnames)
    if missing:
        raise SystemExit(f"ERROR: unknown columns for {path.name}: {sorted(missing)}")
    with path.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        for r in fresh:
            w.writerow({k: r.get(k, "") for k in fieldnames})
    print(f"  {path.name}: +{len(fresh)} rows")


if __name__ == "__main__":
    print("W0 Part 2 York batch (tier 2) — new rows")
    append(ROOT / "data" / "programs.csv", NEW_PROGRAMS)
    append(ROOT / "data" / "local_resources.csv", NEW_RESOURCES)
