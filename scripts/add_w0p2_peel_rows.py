#!/usr/bin/env python3
"""
add_w0p2_peel_rows.py — W0 Part 2's REGION OF PEEL batch, TIER 1 (one-shot, idempotent).

Source of truth: notes/w0p2_pool/peel/verify_peel_build.md (the assembled build verification,
verified live 2026-08-20) and its four cluster files under notes/w0p2_pool/peel/_verify/.
Every row below was verified to the six-test bar on 2026-08-20; where the sweep and the source
disagreed, the SOURCE is what ships and the correction is named on the row.

TIERING (owner decision "A", 2026-08-20). The Peel slice must land at or under 72,000 real
tokens. The full verified batch (~61 programs + ~35 providers + 21 edits) exceeds that, so this
script ships TIER 1 in the coordinator's priority order:
  (1) corrections / depth edits          -> scripts/apply_w0p2_peel_edits.py (companion)
  (2) grid-cell closers                  -> here + notes/coverage_grid_dispositions.csv
  (3) unique-category rows               -> here
  (4) money rows                         -> here
  (5) prerequisite providers only        -> here (7 rows, not the full 35)
Everything else is shelved with its evidence in notes/w0p2_pool/peel/tier2_shelf.md.

Deliberately NOT shipped here, and why:
  · P070 Caledon Disabled Road Sign — DOWNGRADE. Its currency evidence is a 2018-2022
    RETROSPECTIVE misread as a 2023-2027 commitment; 0 mentions in the 2024 status report,
    0 sitemap URLs, no published intake route. Blocked on phone ledger #3.
  · P136 Rosa's Centre — PHONE. Own site last modified 2022-02-26; the $80-$100/day price and
    the 21+ gate are index-only and its own site contradicts the index on catchment.
  · P037/P273 VON, P135 Luso, P279 Brampton Meals on Wheels, P281 Good Neighbour, P089 LDA Peel,
    P095 Cruisers, P150 March of Dimes, P155 H-PCAP, P145 Mississauga ACT — PHONE/DOWNGRADE.
  · P002/P014/P044/P045/P093/P129/P170/P231 — REJECT (duplicates).
  · P175 Peel Public Health dental screening — REJECT, no disability hook (inclusion rule).
  · P271 Barrier-Free Benefits — REJECT, national, no Peel delivery agent.
  · Kerry's Place's four Ontario-Wide axis-3 workshops (P038, L09, L11, L12) — real and free,
    but their own `location` taxonomy says Ontario-Wide, not Peel; a local_on row spanning every
    area fails shard classification and a core row rewrites every user's prefix. Tier 2.
  · The 36-programme Kerry's Place tail — ONE depth record on the provider row, not 36 rows.
  · Brampton accessible-parking ISSUANCE — the City's own words: it does not issue permits.

Run from project root:  python3 scripts/add_w0p2_peel_rows.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"

NEW_PROGRAMS = [
    # ───────────────── THE REGION'S OWN LAYER ─────────────────
    {
        "program_id": "prog_peel_housing_with_supports",
        "name": "Housing With Supports — Oliver House (Region of Peel)",
        "short_name": "Peel Housing With Supports (Oliver House)",
        "plain_language_summary": (
            "Oliver House is a supportive home in rural north-west Caledon for adults with serious "
            "mental illness who need supervision, help with daily living and 24-hour support, and who "
            "do not qualify for long-term care. It has two intake streams in the same building and "
            "USING THE WRONG ONE IS A DEAD END: for the Region's Housing With Supports beds you email "
            "or fax the home directly (oliverhousecorbett@gmail.com / fax 519-927-5677, help completing "
            "the form at 519-927-5285). For the larger Community Homes for Opportunity stream you must "
            "apply through SHIP's central intake and choose 'Oliver House' under housing preferences — "
            "the home has no access to those waitlists at all. Before you apply, know two things: the "
            "home is recorded as NOT wheelchair accessible, and what a resident pays is not published "
            "anywhere, so ask on the call."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Region of Peel — Housing Support Services, with SHIP (Services and Housing In the Province) as the CHO-stream operator",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "70", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "income",
        "eligible_diagnosis_categories": "mental_health|physical_disability",
        "diagnosis_gate_notes": (
            "Region of Peel, verbatim: 'Offers permanent housing, room and board, personal support, and "
            "assistance with activities of daily living for vulnerable adults with limited financial "
            "resources' and 'Specifically designed for those who do not qualify for long-term care… "
            "individuals with serious mental illness… those in need of 24-hour supportive care'. The two "
            "streams' own target sentences (healthline record 60280): HWS 'is for adults who need "
            "supportive housing with daily living assistance in a home-like setting'; CHO 'is for adults "
            "living with mental health challenges who want stable, safe, and affordable housing with "
            "person-centred, goal-focused supports in their own community'. Index age band 18-70. "
            "⚠ ACCESSIBILITY: the healthline records 'Not Wheelchair Accessible' and peel.cioc.ca "
            "CAL1229 records 'Not Accessible' — a supportive home for people needing help with daily "
            "living that cannot house a wheelchair user. Say this before anyone applies."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "PHONE — the resident charge is NOT PUBLISHED anywhere. All five surfaces searched "
            "2026-08-20 (Region page, healthline, shipshey.ca, peel.cioc.ca, centralwesthealthline): "
            "'per diem' returns zero. The only fee statement is 'Fees: Rent-geared-to-income', and "
            "cioc adds a rule with no number — 'The tenants in the program pay their rent based on "
            "their income. The homeowner provides meals, snacks, and boarding… Fee assistance "
            "available.' Ask Oliver House 519-927-5285 (Mon-Fri 8:30-4:30): what does an HWS resident "
            "pay per month, is it a per-diem or a share of income, is there a maximum, what happens on "
            "ODSP (is it taken from the board-and-lodge rate, does the resident keep a comfort "
            "allowance), and what is the current HWS wait?"),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelregion.ca/housing-social-support/homeless-support/transitional-housing",
        "amount_url": "",
        "eligibility_url": "https://www.peelregion.ca/housing-social-support/homeless-support/transitional-housing",
        "apply_url": "https://www.peelregion.ca/housing-social-support/homeless-support/transitional-housing",
        "contact_url": "https://www.peelregion.ca/housing-social-support/homeless-support/transitional-housing",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "18186 Heart Lake Rd, Caledon ON L7K 1Z6 (Heart Lake Rd at Charleston Side Rd). "
            "oliverhousecorbett@gmail.com · 519-927-5285 · fax 519-927-5677 · admin Mon-Fri 8:30-4:30. "
            "⚠ DO NOT 'correct' the 519 numbers to 905 — the home is in rural north-west Caledon, which "
            "is the 519-927 (Caledon/Belfountain) exchange. Both numbers are right. "
            "⚠ THE REGION'S PAGE TRUNCATES THE EMAIL to 'oliverhousecorbett@gmail', dropping the .com; "
            "if a family already tried that address and it bounced, that is why. "
            "TWO GATEKEEPERS, verbatim: CHO — 'All CHO applications must go through SHIP's central "
            "intake. Oliver House does not have access to CHO wait-lists, timelines, or application "
            "files. Please do not send CHO applications directly to the home.' HWS — 'Submit the "
            "application: Email to oliverhousecorbett@gmail.com, or Fax to 519-927-5677… All HWS "
            "referrals are assessed internally by Oliver House.' If the home is full, eligible "
            "referrals go on a waiting list; ineligible ones are not added. "
            "CAPACITY — carried as ABOUT 50 BEDS ACROSS TWO STREAMS and no more. The healthline says "
            "'Total capacity is 52 residents… CHO 47 beds… HWS 7 beds' — 47+7=54, so the source "
            "contradicts itself and neither number is safe to publish. "
            "EVIDENCE SHAPE, stated because it governs the confidence: the Region's own page proves "
            "Oliver House is live and gives the eligibility and the referral route (200 LOADED-OK "
            "2026-08-20). The 'Housing With Supports' naming, the two-stream split and the bed counts "
            "come from INDEX records only (mississaugahaltonhealthline id=60280, last completely "
            "updated 2026-02-25; centralwesthealthline; peel.cioc.ca/record/CAL1229, last full update "
            "2025-07-23). SHIP's own site — shipshey.ca/housing/ and /housing/community-homes-for-"
            "opportunity-cho/, both 200 LOADED-OK 2026-08-20 — contains the string 'Oliver House' "
            "nowhere, contains 'Housing With Supports' nowhere, and publishes no bed count; its CHO "
            "page is written in the FUTURE tense ('The CHO program will be available to…'). Registries "
            "are not currency: high confidence on eligibility, route and contact; medium on the bed "
            "split. Area served: 'Peel Region' (healthline) and 'Orangeville ; Peel Region' (cioc). "
            "Lineage worth carrying: 'previously connected to the Homes for Special Care Program' — the "
            "domiciliary-hostel ancestry, and the reason Peel's residential_care_subsidy cell is "
            "PRESENT even though Peel never uses the words ('domiciliary' -> 2 by-laws; "
            "'residential care' -> 0 site-wide)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Permanent housing, not time-limited. Waitlist when full.",
        "program_mechanics": (
            "Same building, two application systems. HWS (Region stream): application by email or fax "
            "to the home -> initial screening against programme criteria -> intake assessment -> tour "
            "-> waitlist if full. CHO (SHIP stream): SHIP's website, orange 'Apply' button, housing "
            "application form, select 'Oliver House' under Housing Preferences. A family that emails "
            "the home for a CHO bed never reaches the waitlist; a family that goes through SHIP for an "
            "HWS bed is in the wrong queue."),
    },
    {
        "program_id": "prog_peel_respite_care_overnight",
        "name": "Respite care (overnight) — Region of Peel Long Term Care",
        "short_name": "Peel overnight respite beds",
        "plain_language_summary": (
            "The Region of Peel keeps nine overnight respite beds so a caregiver can get a break — "
            "eight at the Seniors Health and Wellness Village at Peel Manor in Brampton and one at the "
            "Vera M. Davis Centre in Caledon. It is not a seniors-only programme: the eligibility "
            "sentence names disability directly, the floor is 18 and there is no upper age limit. Two "
            "things decide whether it is usable for you: the Caledon bed is reserved for people already "
            "in the Region's in-person Adult Day Services with a 13-night minimum stay, so Peel Manor "
            "is the only door open to the wider community; and it is designed to prevent a crisis, not "
            "to answer one — book six to eight weeks ahead where you can. $82.04 a day."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Region of Peel — Long Term Care",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Respite care is appropriate for adults who are frail, living with dementia, a "
            "disability, chronic illness, or other conditions. They are required to be 18 years or "
            "older and have a valid Ontario health card.' A seniors-NAMED programme with a functional "
            "gate — the disability hook is on the page, and there is no upper age bound."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "$82.04 per day (Region's published rate, live 2026-08-20; 'Fees are reviewed and updated annually').",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelregion.ca/services/respite-care",
        "amount_url": "https://www.peelregion.ca/services/respite-care",
        "eligibility_url": "https://www.peelregion.ca/services/respite-care",
        "apply_url": "https://www.peelregion.ca/services/respite-care",
        "contact_url": "https://www.peelregion.ca/services/respite-care",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Integrated Care Coordinator 905-791-6905 ext. 7663. NINE BEDS, NOT INTERCHANGEABLE — the "
            "routing fact: Vera M. Davis Centre, Caledon, verbatim 'A single respite care bed is "
            "offered… The respite bed is reserved for clients who attend our in-person Adult Day "
            "Services program. There is a minimum 13-night stay per booking.' Peel Manor, Brampton (8 "
            "beds) is 'designed to support our Adult Day Services clients AND eligible members in the "
            "community' — the only community-accessible door. A Caledon family told 'Peel has 9 respite "
            "beds' would be wrong about the one nearest them. Peel Manor: minimum 7-day / maximum "
            "2-week stay, and 'For new clients, the first respite stay at the Seniors Health and "
            "Wellness Village at Peel Manor is limited to 2 nights.' Booking: short notice (10 days or "
            "less) is possible but 6 to 8 weeks is recommended. The Region's own framing, verbatim and "
            "worth repeating to a caregiver: 'It is designed to prevent crisis, not respond to one.' "
            "⚠ This row sits inside the Region's LONG TERM CARE section, which reads as a seniors "
            "service; the disability hook is quoted above and is what qualifies it."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Peel Manor 7 nights min / 2 weeks max, first stay 2 nights; Vera M. Davis 13 nights min and Adult Day Services clients only.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_peel_bathing_assistance",
        "name": "Bathing assistance program — Region of Peel",
        "short_name": "Peel bathing assistance (Sheridan Villa)",
        "plain_language_summary": (
            "If bathing at home has become unsafe or impossible — because of the bathroom, because of "
            "the person's limitations, or because the caregiver physically cannot do it any more — the "
            "Region runs supervised bathing appointments at Sheridan Villa in Mississauga for $10.56 "
            "an hour. Hair washing, basic nail care, shaving and dressing changes on minor wounds come "
            "with it. The catch is transport: you arrange your own way there, so in practice this is a "
            "Mississauga-side service even though anyone in Peel is eligible."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Region of Peel — Long Term Care (Sheridan Villa)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Adults who are having trouble with at-home facilities are eligible. This could "
            "include seniors, people with disabilities or individuals recovering from an illness, "
            "accident, or surgical procedure.' And the caregiver-facing sentence that justifies the "
            "row: 'The program also supports caregivers who can't help their loved ones to bathe at "
            "home because of their own physical or health limitations, their loved ones physical "
            "limitations, or inadequate bathroom facilities in their home.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "$10.56 per one-hour appointment; 'Fees are reviewed annually.'",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelregion.ca/services/bathing-assistance-program",
        "amount_url": "https://www.peelregion.ca/services/bathing-assistance-program",
        "eligibility_url": "https://www.peelregion.ca/services/bathing-assistance-program",
        "apply_url": "https://www.peelregion.ca/services/bathing-assistance-program",
        "contact_url": "https://www.peelregion.ca/services/bathing-assistance-program",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Kelsey Schiller, 437-224-8932. 'Appointments need to be made at least 24-hours in "
            "advance.' Single site: Sheridan Villa, 2460 Truscott Dr., Mississauga. THE BINDING "
            "CONSTRAINT, verbatim: 'You will need to arrange your own transportation to Sheridan "
            "Villa' — region-wide eligibility, one location, so the practical catchment is much smaller "
            "than 'Peel'. Also on offer: hair washing, basic nail care, shaving, changing dressings on "
            "minor wounds, weight monitoring, referral to community resources. THIS IS PEEL'S ANSWER "
            "TO THE HOMEMAKING GAP — the Region runs no homemaking programme, and this covers part of "
            "the personal-care half of that function."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_peel_cohb",
        "name": "Canada-Ontario Housing Benefit — Peel local administration",
        "short_name": "Peel COHB",
        "plain_language_summary": (
            "The Canada-Ontario Housing Benefit is a portable rent subsidy, but in Peel you cannot "
            "apply for it. The Region selects who gets referred, and if you are eligible they contact "
            "you. That is worth knowing before you spend an afternoon hunting for a form. It is also "
            "worth knowing the scale: in 2024 COHB reached 31 households in Peel, against a "
            "centralized housing waiting list of 32,329. Three conditions can disqualify you and they "
            "are easy to miss — you have to give up any other housing subsidy, you have to consent to "
            "coming OFF Peel's centralized waiting list, and if you live in a home owned by a household "
            "member you must move out within 90 days of being found eligible."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Region of Peel — Housing Services (eligibility determined by the Ontario Ministry of Finance)",
        "program_type": "income_support", "acquisition_model": "discretionary_allocation",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "household_income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No disability stream — re-checked on the Region's page 2026-08-20 and there is none. The "
            "row exists because a caregiver told to 'apply for COHB' needs to know there is nothing to "
            "apply for in Peel, not because the benefit has a disability hook."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "No dollar figures published by the Region. THE VOLUME FACT, from Peel Council reporting: "
            "COHB reached 31 households in 2024 against a centralized waiting list of 32,329. Two "
            "Council PDFs from the 2025-11-13 meeting disagree on other subsidy counts (88/174 vs "
            "92/170) but COHB = 31 and CASP = 260 are identical in both. A benefit that exists and "
            "effectively never arrives is a different answer from a benefit that exists."),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.peelregion.ca/housing-social-support/financial-social-support/canada-ontario-housing-benefit",
        "amount_url": "",
        "eligibility_url": "https://www.peelregion.ca/housing-social-support/financial-social-support/canada-ontario-housing-benefit",
        "apply_url": "",
        "contact_url": "https://www.peelregion.ca/housing-social-support/financial-social-support/canada-ontario-housing-benefit",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Housing 905-453-1300. REFERRAL-ONLY, verbatim under the page's own '2025-2026 update' "
            "heading: 'Residents cannot apply for this housing benefit directly . We're currently in "
            "the process of determining which clients will be referred for the benefit with a fair and "
            "unbiased process. If you are eligible for the benefit, we will contact you.' (the space "
            "before the period is the page's own). THREE DISQUALIFYING CLAUSES, verbatim: 'Not be "
            "receiving a housing subsidy, or any other government-funded housing benefit other than "
            "social assistance shelter payments. If so, then agree to give up the housing allowance or "
            "subsidy.' · 'Consent to being removed from the centralized wait list in Peel.' · 'Not own "
            "or live in a home owned by a member of your household, if so, then when approved… you "
            "must move out of the home within 90 days of being determined eligible.' Plus 'Eligibility "
            "is determined by the Ontario Ministry of Finance' and an Annual Renewal Application every "
            "year. ⚠ THE DEAD SCREENING TOOL: this page tells residents to 'Complete our housing "
            "services screening tool' while the Region's own /housing-social-support/help-housing page "
            "says 'The housing screening tool is no longer available.' Three of Peel's pages point at "
            "the tool and one says it is withdrawn (all four read 2026-08-20). Route by phone, "
            "905-453-1300, not by either link. ⚠ CURRENCY HAZARD: the '2025-2026 update' heading is "
            "the page's only date stamp and will read as stale after 2026-12-31 — re-check then."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Annual renewal application required to continue.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_peel_taxi_vouchers",
        "name": "TransHelp Taxi Voucher Program (Region of Peel)",
        "short_name": "TransHelp taxi vouchers",
        "plain_language_summary": (
            "If you are already a TransHelp passenger, you can buy a $40 book of taxi vouchers for $25 "
            "— up to five books a month, so up to $200 of taxi travel for $125. It is the fastest way "
            "to turn a booked-in-advance service into something you can use on the day. Two things to "
            "plan around: participating taxi companies are in Mississauga and Brampton only, none is "
            "listed in Caledon; and while a participating vendor will take you out of Peel, you cannot "
            "PAY with vouchers outside Peel, so budget cash for the return."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Region of Peel — TransHelp",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "prog_peel_transhelp", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Inherited from TransHelp, verbatim: 'only TransHelp passengers can use taxi vouchers. Your "
            "TransHelp account must be in good standing.' No separate medical test."),
        "typical_annual_value_low": "180", "typical_annual_value_high": "900",
        "typical_annual_value_notes": (
            "Verbatim: 'You purchase a $40 book of taxi vouchers for only $25' and 'You may buy a "
            "maximum of 5 books per month' — a 37.5% discount, up to $200 of travel for $125 a month, "
            "so $900/yr of subsidy at the cap. Denominations $1/$2/$5, combinable with cash; NO CHANGE "
            "IS GIVEN if you pay in vouchers only."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelregion.ca/transhelp/fares-payments/taxi-vouchers",
        "amount_url": "https://www.peelregion.ca/transhelp/fares-payments/taxi-vouchers",
        "eligibility_url": "https://www.peelregion.ca/transhelp/fares-payments/taxi-vouchers",
        "apply_url": "https://www.peelregion.ca/transhelp/fares-payments/taxi-vouchers",
        "contact_url": "https://www.peelregion.ca/transhelp/fares-payments",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "TransHelp 905-791-1015. In-person purchase at three counters (Service Peel 10 Peel Centre "
            "Dr Suite B Brampton; Service Peel 7120 Hurontario St Mississauga; PAMA, 9 Wellington St E "
            "Brampton). ID: Taxi Voucher ID PLUS government photo ID every time — and the accepted "
            "list includes an OHIP card, which is the piece most of our families actually hold. "
            "⚠ VENDOR COVERAGE, enumerated 2026-08-20: Mississauga — A Black Cab 905-822-4000, All Star "
            "Taxi 905-602-0000, Blue and White Taxi 905-274-4444. Brampton — A1 Taxi 905-453-6666, "
            "A Seven Eleven Taxi 905-454-9999, Bram City Taxi 905-455-1000, Brampton Bramalea Kwik Kab "
            "905-450-1111. NO CALEDON VENDOR IS LISTED. Flag that; do not assert the programme is "
            "unusable in Caledon. ⚠ Out-of-Peel, verbatim: 'Participating taxi vendors will take you "
            "out of Peel… but not all vendors offer return trips' and 'You cannot use taxi vouchers "
            "outside of Peel or with non-participating taxi vendors.' A braille version of the "
            "voucher information is newly offered. Corroborated independently by the TransHelp "
            "MagnusCards deck list, which includes 'Buy and use taxi vouchers'."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Maximum 5 books per calendar month.",
        "program_mechanics": "",
    },
    # ───────── THE VULNERABLE-PERSONS REGISTRY LAYER — a police registry with a hole in it,
    # ───────── two fire registries that differ, and a charity filling the Caledon gap.
    {
        "program_id": "prog_mississauga_vulnerable_person_registry",
        "name": "Vulnerable Person Registry — Mississauga Fire and Emergency Services",
        "short_name": "Mississauga Fire VPR",
        "plain_language_summary": (
            "You can tell Mississauga's firefighters, in advance and for free, that someone in your "
            "home will need special help in an emergency — mobility limitations, vision or hearing "
            "loss, oxygen in use. No age limit, so children are in. Two things the form does not say "
            "loudly enough: the registration silently expires after a year and the City will not "
            "remind you, and you CANNOT change your information mid-year — if your child's needs "
            "change in March, the record firefighters see stays wrong until you re-register. "
            "Registering here does not register you with Peel Regional Police, which runs a separate "
            "registry."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga",
        "administering_tier": "city",
        "administering_body": "City of Mississauga — Mississauga Fire and Emergency Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|sensory",
        "diagnosis_gate_notes": (
            "Verbatim: 'A person registered to the Vulnerable Person Registry can receive special "
            "assistance from Mississauga Fire and Emergency Services (MFES) firefighters during an "
            "emergency. You can register if you have: Mobility limitations · Visual and hearing "
            "impairment · Oxygen use or other requirements'. ⚠ AUTISM AND DEMENTIA ARE NOT NAMED on "
            "Mississauga's list — they ARE named on Brampton's and on the Peel Regional Police "
            "registry. 'Other requirements' is the only door for them here. No age gate published."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.mississauga.ca/services-and-programs/fire-and-emergency/register-as-a-vulnerable-person/",
        "amount_url": "",
        "eligibility_url": "https://www.mississauga.ca/services-and-programs/fire-and-emergency/register-as-a-vulnerable-person/",
        "apply_url": "https://www.mississauga.ca/services-and-programs/fire-and-emergency/register-as-a-vulnerable-person/vulnerable-person-registry-form/",
        "contact_url": "https://www.mississauga.ca/services-and-programs/fire-and-emergency/register-as-a-vulnerable-person/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "311 · 905-615-4311 from outside the City · firesafety@mississauga.ca. Live form, "
            "accepting enrolments 2026-08-20. TWO EXPIRY RULES, both verbatim, and the second is the "
            "one nobody carries: 'The City will not notify you when the information you submit "
            "expires. We recommend you to keep track of your submission date and re-register without "
            "delay' AND 'It is not possible to make updates to your information mid-year. Changes can "
            "be made upon reregistration one year following your submission date.' Together those mean "
            "a family whose needs change mid-year cannot correct what firefighters will see. "
            "⚠ CURRENCY: the page is live but its own DC.Date.Modified stamp is 2022-10-19 — live, "
            "not fresh. The 'Register online' button's href is a WordPress preview URL but resolves "
            "200 to the real form."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Registration lapses 12 months after submission; no reminder is sent; no mid-year edits.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_brampton_vulnerable_persons_registry",
        "name": "Vulnerable Persons Registry — Brampton Fire and Emergency Services",
        "short_name": "Brampton Fire VPR",
        "plain_language_summary": (
            "Brampton's fire registry is free and its condition list is the widest of Peel's three: "
            "autism (verbal and non-verbal), three kinds of dementia, hearing and visual impairment, "
            "mobility, oxygen, wheelchair use, heart problems, and 'other'. Up to three people per "
            "form, all ages including under-12. Unlike Mississauga's, it accepts updates — the form "
            "has a New Form / Updated Form toggle — but it also expires after one year. Read one "
            "sentence carefully before you assume you are covered: 'This information is provided only "
            "to Brampton Fire and Emergency Services.' Peel Regional Police runs its own separate "
            "registry, and if you live in a high-rise you should tell building management too."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton",
        "administering_tier": "city",
        "administering_body": "City of Brampton — Brampton Fire and Emergency Services, Communications Division",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Framing sentence, verbatim: 'Vulnerable Persons Registry List that offers specialized "
            "assistance to residents who have disabilities, during an emergency.' The form's own "
            "condition list, verbatim and complete: 'Autism: Non-Verbal · Autism: Verbal · Dementia: "
            "Alzheimer disease · Dementia: Frontal temporal lobe · Dementia: Vascular · Hearing "
            "Impaired · Heart Problems · Mobility Limitations · Oxygen in use · Require wheelchair · "
            "Visual impairment · Other'. Age ranges collected per occupant: 'Under 12, 12-17, 18-24, "
            "25-34, 35-44, 45-64, 65+' — children explicitly in scope. Up to three occupants per form."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.brampton.ca/EN/residents/Fire-Emergency-Services/Pages/special-care-form.aspx",
        "amount_url": "",
        "eligibility_url": "https://www.brampton.ca/EN/residents/Fire-Emergency-Services/Pages/special-care-form.aspx",
        "apply_url": "https://www.brampton.ca/EN/residents/Fire-Emergency-Services/Pages/special-care-form.aspx",
        "contact_url": "https://www.brampton.ca/EN/residents/Fire-Emergency-Services/Pages/special-care-form.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "311 within Brampton · 905.874.2000 from outside · mail to 'Brampton Fire and Emergency "
            "Services, Communications Division, 425 Chrysler Drive, Brampton, Ontario L6S 6G3' · fax "
            "905.456.5710 (the site footer's 905.874.2727 is a different, general fax — do not swap "
            "them). Live rendered form with CAPTCHA, accepting enrolments 2026-08-20. THREE FIRST-PARTY "
            "FACTS, verbatim: 'Your form will be retained for a period of one (1) year from the date "
            "received.' · 'Note: This information is provided only to Brampton Fire and Emergency "
            "Services.' — i.e. it does NOT register you with Peel Regional Police, which is the single "
            "most useful sentence on the page · 'If you live in a high-rise building, notify your "
            "building's management office as well so that they can add you to the building's list of "
            "occupants who require special assistance.' Unlike Mississauga, Brampton DOES accept "
            "mid-year updates (New Form / Updated Form toggle). ⚠ FINDABILITY: the page title is "
            "'Vulnerable Persons Registry Form' but the URL slug is 'special-care-form' — searching "
            "the City site for the registry by name may not surface it."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Form retained 12 months; updates accepted mid-year via the Updated Form toggle.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_peel_police_vpr",
        "name": "Vulnerable Persons Registry — Peel Regional Police",
        "short_name": "Peel Police VPR",
        "plain_language_summary": (
            "Peel Regional Police keep a free registry so that if someone autistic, or living with "
            "dementia, wanders or gets lost, officers already have their photo, their communication "
            "needs and where they are likely to go. A parent, guardian, caregiver or attorney can "
            "register them. Its catchment is wider in kind than the fire registries: you qualify if "
            "you LIVE IN, attend school or daycare, work in, or often visit Brampton or Mississauga — "
            "so a Caledon child who goes to school in Brampton is eligible here even though the "
            "Brampton fire registry (residents only) would turn them away. The gap it leaves is the "
            "important part: Caledon is policed by the OPP, not Peel Regional Police, so a Caledon "
            "family has no police registry at all — which is exactly why Project Lifesaver exists "
            "there."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton",
        "administering_tier": "region",
        "administering_body": "Peel Regional Police",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism|intellectual_disability|any",
        "diagnosis_gate_notes": (
            "Verbatim: 'A person can be registered by a parent, guardian, caregiver or someone with "
            "Power of Attorney (or similar authority). Individuals eligible for the VPR include, but "
            "are not limited to those who: Live in, attend school/daycare/work or often visit Brampton "
            "or Mississauga · Are Autistic, on the Autism Spectrum, living with Dementia/Alzheimer's "
            "Disease or other related disorders · Wander or get lost and cannot communicate or return "
            "to safety on their own'. 'Include, but are not limited to' — the list is illustrative, "
            "not exhaustive."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelpolice.ca/reporting-records/vulnerable-persons-registry/",
        "amount_url": "",
        "eligibility_url": "https://www.peelpolice.ca/reporting-records/vulnerable-persons-registry/",
        "apply_url": "https://www.peelpolice.ca/reporting-records/vulnerable-persons-registry/",
        "contact_url": "https://www.peelpolice.ca/reporting-records/vulnerable-persons-registry/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "VPR@peelpolice.ca · 905-453-2121 ext 3677. ⚠ THE CALEDON HOLE — VERIFIED ABSENCE, NOT AN "
            "OVERSIGHT: Peel Regional Police polices Brampton and Mississauga only; Caledon is OPP "
            "territory. A Caledon family has no police registry to join. The substitute is Project "
            "Lifesaver Caledon (prog_project_lifesaver_caledon), run by Caledon Meals on Wheels in "
            "partnership with Caledon and Dufferin OPP — and it is the only PAID entry on this axis. "
            "So Peel is not one registry, and not five equivalent ones: it is a police registry with a "
            "hole in it, two municipal fire registries with different condition lists and different "
            "update rules, and a charity filling the Caledon gap for $400 plus $10 a month. "
            "⚠ THE ASYMMETRY NO INDEX STATES, and it only appears by reading the pages side by side: "
            "the police catchment covers people who merely attend school, daycare or work in, or often "
            "visit, the city; both fire registries are residents-only. Registering with one does not "
            "register you with the others. ALSO ON THIS PAGE and absent from the whole 348-candidate "
            "Peel pool — Project Lantern (Peel Regional Police with the Alzheimer Society of Peel, "
            "launched July 2024, 'the first program of its kind in Canada') and the First Link referral "
            "to the Alzheimer Society of Peel. Flagged for a future pass, not claimed here."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_project_lifesaver_caledon",
        "name": "Project Lifesaver Caledon and Dufferin — Caledon Meals on Wheels",
        "short_name": "Project Lifesaver Caledon",
        "plain_language_summary": (
            "Project Lifesaver is a wrist or ankle transmitter that lets police find someone quickly "
            "if they wander — for people living with Alzheimer's, autism, Down syndrome, acquired "
            "brain injury or another cognitive disability. It is run by Caledon Meals on Wheels with "
            "Caledon and Dufferin OPP, and it is the reason Caledon families are not left without "
            "anything when Peel Regional Police's registry stops at the Brampton and Mississauga "
            "lines. ⚠ IT IS THE ONE PAID PROGRAMME ON THIS AXIS: $400 to PURCHASE the transmitter plus "
            "about $10 a month for batteries. A subsidy 'may be available for low income participants' "
            "but the amount is not published — ask when you call. One easier-than-expected detail: you "
            "do not need a doctor. A history of wandering works, or an assessment by any health care "
            "provider."),
        "jurisdiction": "local_on", "serves_municipalities": "Caledon",
        "administering_tier": "city",
        "administering_body": "Caledon Meals on Wheels, in partnership with Caledon and Dufferin OPP",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "intellectual_disability|autism|any",
        "diagnosis_gate_notes": (
            "Operator's own site, verbatim: 'Project Lifesaver Caledon and Dufferin County helps "
            "families to locate individuals who may wander as a result of a cognitive impairment. This "
            "service is suitable for individuals living with Alzheimer's disease, Autism, Down "
            "Syndrome, acquired brain injury or other kinds of cognitive disability.' And the route "
            "in, verbatim: 'This program applies to people with a history of wandering or who have "
            "been deemed by a health care provider as someone that may wander due to cognitive "
            "disability or impairment.' ⚠ CORRECTION: the healthline record says 'physician'; the "
            "operator says HEALTH CARE PROVIDER — an NP, OT or nurse counts, which is the difference "
            "between a six-week wait for a doctor's appointment and a same-week letter. "
            "CATCHMENT, settled first-party and it is an OR: 'Participants must live in Caledon or "
            "Dufferin County. Participants who move from this area will have to withdraw from the "
            "program.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "⚠ COSTS THE FAMILY MONEY. $400 initial charge to PURCHASE the transmitter (the healthline "
            "says 'to lease' — the operator's own page says purchase, and that changes whether it is "
            "recoverable, whether a funder could cover it as a capital cost, and what happens if you "
            "withdraw), plus roughly $10 a month for batteries. 'A subsidy may be available for low "
            "income participants' — unquantified on the operator's own page. PHONE 905-857-7651 and "
            "ask what the subsidy actually is before assuming the $400 is a barrier."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://cmow.org/project-lifesaver/",
        "amount_url": "https://cmow.org/project-lifesaver/",
        "eligibility_url": "https://cmow.org/project-lifesaver/",
        "apply_url": "https://cmow.org/project-lifesaver/",
        "contact_url": "https://cmow.org/project-lifesaver/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Verbatim route: 'Please contact the office at 905-857-7651 or email: info@cmow.org'. "
            "⚠ The operator's own page publishes NO EXTENSION; the healthline's 'ext 122 / Roxanne "
            "Dinova, Project Lifesaver Coordinator' is index-only — usable, but say so. Screening, "
            "verbatim: 'Applicants are screened to confirm they meet Project Lifesaver criteria. "
            "Information is provided to applicants about the program and the equipment. Applicants are "
            "registered into the program.' Accepting enrolments 2026-08-20 (site © 2026, live "
            "fundraising event dated to September 13). PARTNERSHIP, verbatim: 'Project Lifesaver is a "
            "partnership between Caledon Meals on Wheels and Caledon and Dufferin OPP.' The sweep "
            "recorded the operator's own page as unloadable and built the record from the healthline; "
            "it was loaded 2026-08-20 and contradicts the index on four points — catchment (Caledon OR "
            "Dufferin, not Caledon alone), purchase vs lease, health care provider vs physician, and "
            "the OPP partnership."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ───────── PEEL'S DISABILITY-SPECIFIC INFORMATION AND COORDINATION LAYER ─────────
    # One address and one phone number — 75 Watline Ave, 905-890-9432 — is the front door to
    # Peel's children's disability system, because SNIP, Kids Pathways Peel and Peel Respite
    # Services are all CDRCP's. That is also why InfoPeel and CIPP are NOT separate rows.
    {
        "program_id": "prog_snip_peel",
        "name": "Special Needs Information Peel (SNIP)",
        "short_name": "SNIP",
        "plain_language_summary": (
            "SNIP is Peel's own special-needs information line, and it is a better first call than "
            "2-1-1 for a disability question here. A real person answers, it is free, there is no "
            "eligibility test, and it covers children, youth AND adults — autism, dual diagnosis, "
            "mental health, respite, child protection, behaviour, infant development. They will tell "
            "you what a service costs, who it serves and whether you qualify before you apply. "
            "905-890-9432, Monday to Friday 9-5 and late on Tuesdays and Thursdays until 7:30pm, which "
            "is what a working caregiver actually needs. From Caledon call 1-888-836-5550 free. TTY "
            "905-890-8089. Interpretation is available, and staff work in English, French, Arabic, "
            "Hindi, Polish, Punjabi, Spanish and Urdu."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Child Development Resource Connection Peel (CDRCP)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Eligibility-free by design. Scope sentence, verbatim: 'Special Needs Information Peel is a "
            "free information service in Peel Region with information on services related to Autism, "
            "Dual Diagnosis, Mental Health, Respite, Child Protection, Behavior Management, Infant "
            "Development and Special Needs for children, youth and adults. Types of information "
            "available include types of service, eligibility criteria, locations of agencies, areas "
            "served, hours of service and program costs. Interpretive services are available.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free. 'Fees: None.'",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.snipeel.ca/",
        "amount_url": "", "eligibility_url": "https://www.snipeel.ca/",
        "apply_url": "https://www.snipeel.ca/",
        "contact_url": "https://www.snipeel.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-890-9432 · Caledon toll-free 1-888-836-5550 · TTY 905-890-8089 · fax 905-890-8325 · "
            "75 Watline Ave Suite 103, Mississauga L4Z 3E5 · Fully Accessible · Adam Ducker ext 313, "
            "adam@cdrcp.com · Sara Ammar, Executive Director, ext 301. THREE CORRECTIONS to the index "
            "record (peel.cioc.ca/record/CDR0003, last full update 2026-03-11), all from snipeel.ca "
            "itself on 2026-08-20: (a) TTY — the CIOC record gives 905-890-9432 as the TTY, identical "
            "to the voice line, which is a data-entry error; the real TTY is 905-890-8089, corroborated "
            "on CDRCP's two other CIOC records. (b) HOURS — CIOC says 'Mon-Fri 9am-5pm'; the service's "
            "own site says 'Mon-Fri 9am-5pm, with extended hours Tuesdays and Thursdays until 7:30pm'. "
            "(c) CALEDON TOLL-FREE 1-888-836-5550 is absent from CDR0003 — without it a Caledon family "
            "pays long distance to reach Peel's own special-needs line. "
            "⚠ WHY THIS MATTERS AGAINST 211: the snipeel.ca directory carries 406 special-needs records "
            "for Peel. Answering 'call 2-1-1' alone sends a Peel family to the shallower of the two "
            "doors for a disability question. 211 Central does serve Peel — but the Peel directory's "
            "own record of it says 'Some services provided for residents of Peel'. "
            "⚠ HOST: use www.snipeel.ca. The apex snipeel.ca fails TLS (certificate has no matching "
            "SAN); http redirects to the www host, which is 200."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_kids_pathways_peel",
        "name": "Kids Pathways Peel — service coordination for children and youth with special needs",
        "short_name": "Kids Pathways Peel",
        "plain_language_summary": (
            "If your child has more than one service and nobody is joining them up, Kids Pathways Peel "
            "assigns a coordinator to do it. It is free, covers Brampton, Caledon and Mississauga, and "
            "runs from birth to 18 — with an extension to 21 if your young person is still in full-time "
            "education, which is the part that matters most at the transition cliff. It is not one "
            "agency: five work it together — Brampton Caledon Community Living, CDRCP, Community Living "
            "Mississauga, ErinoakKids and Kerry's Place Autism Services. You refer with a Community "
            "Referral Form; families can refer themselves. 905-890-9432."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "A five-agency partnership hosted by Child Development Resource Connection Peel (CDRCP)",
        "program_type": "service_eligibility_gateway", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "21", "gateway_program_id": "", "is_gateway": "true",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Kids Pathways Peel provides resource coordination for children and youth from "
            "0-18 with special needs, living in Brampton, Caledon, and Mississauga.' Eligibility field, "
            "verbatim: 'Ages: 18 year(s) and under. 18-21 Supports provided to children still attending "
            "full time education.' No diagnosis is required — 'special needs' is the gate."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free. 'Fees: None.'",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://infopeel.ca/kpp/",
        "amount_url": "", "eligibility_url": "https://infopeel.ca/kpp/",
        "apply_url": "https://infopeel.ca/kppref/",
        "contact_url": "https://infopeel.ca/kppcontact/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-890-9432 · toll free 1-888-836-5550 · TTY 905-890-8089 · info@kidspathwayspeel.com · "
            "75 Watline Ave Unit 103, Mississauga L4Z 3E5 · Fully Accessible · Mon-Fri 8:40am-5pm, "
            "closed statutory holidays. Primary contact Adam Mulqueen-Ducker, Manager, Information and "
            "Service Pathways, ext 325. ⚠ kidspathwayspeel.com 301-REDIRECTS to infopeel.ca/kpp/ — it "
            "has no independent website; store the infopeel paths. Partner list, verbatim from "
            "peel.cioc.ca/record/CDR0842: 'a network of partners providing service coordination in Peel "
            "through the following community agencies including Brampton Caledon Community Living, "
            "Child Development Resource Connection Peel, Community Living Mississauga, ErinoakKids and "
            "Kerry's Place Autism Services.' Independently corroborated from a PARTNER's own site — "
            "Kerry's Place publishes 'Get system navigation help with Kids Pathways Peel Service "
            "Coordination… available to families of children and youth 18 years and younger with "
            "special needs… Contact Us 905-890-9432 or www.infopeel.ca/kpp'. Currency: the referral "
            "page was modified 2026-07-10 and the consent-flow pages 2026-02 to 2026-04 — live intake "
            "machinery, not a parked page. This is Peel's equivalent of Coordinated Service Planning."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_peel_respite_services",
        "name": "Peel Respite Services — the respite-worker registry (CDRCP)",
        "short_name": "Peel Respite Services registry",
        "plain_language_summary": (
            "Peel still has a respite-worker registry, and it is free to use. CDRCP keeps a database of "
            "respite providers you can search and contact, for children and adults with a disability, "
            "plus classified ads and a facilitator who will help you work out what you need. Be clear "
            "about what it is: a hiring tool, not a service. The workers are not CDRCP employees — you "
            "contract them directly, they are not trained therapists, and although each has a police "
            "reference check and an information session, CDRCP says plainly that you should do your own "
            "screening and that they cannot guarantee you will find someone. 905-890-9432 · "
            "peelrespiteservices@cdrcp.com."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Child Development Resource Connection Peel (CDRCP)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Respite care is a family support service that promotes active living and "
            "provides temporary relief from the physical and emotional demands involved in caring for a "
            "family member who has a disability' and 'To develop and maintain a coherent access process "
            "for families of children and adults requiring respite options.' No age gate, no diagnosis "
            "gate, no eligibility test to use the database."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "The database is free — verbatim, 'There is no charge for the use of the database.' What "
            "you pay the worker is between you and them. The funding sources CDRCP itself names on the "
            "page are the ones to pair it with: ACSD, SSAH (up to age 18), Passport, ODSP, the "
            "Incontinence Supplies Grant, RDSP, OHIP and the CCB."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://infopeel.ca/respite/",
        "amount_url": "", "eligibility_url": "https://infopeel.ca/respite/",
        "apply_url": "https://infopeel.ca/respite/",
        "contact_url": "https://infopeel.ca/respite/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-890-9432 · peelrespiteservices@cdrcp.com · 75 Watline Ave Unit 103, Mississauga. Live "
            "Family and Provider registration, live classified ads, live facilitator function "
            "(2026-08-20). ⚠ THIS INVERTS TORONTO'S VERIFIED ABSENCE. respiteservices.com — the "
            "province-wide matching registry — ceased 2025-04-01 when the Geneva Centre ended its host "
            "role, and Toronto has no successor. Its own wind-down notice names Peel's host verbatim: "
            "'Community: Peel — Host Agency: Child Development Resource Connection Peel — Contact: Peel "
            "Respite Services at Child Development Resource Connection Peel, Email: "
            "peelrespiteservices@cdrcp.com, Website: https://infopeel.ca/respite'. So 'the respite "
            "registry is gone' is TRUE IN TORONTO AND FALSE IN PEEL. (The same notice names CWSDS as "
            "HALTON's host, not Peel's — a useful qualification to the standing 'CWSDS serves both' "
            "fact.) ⚠ LIVE HAZARD: DSO Central West's own resource page (dsocwr.ca/community-resources) "
            "still links respiteservices.com in the present tense and mentions neither infopeel nor "
            "CDRCP (checked 2026-08-20) — a body we carry is advertising a dead front door. Point "
            "families at infopeel.ca/respite. ⚠ Peel's own page also still describes respiteservices.com "
            "in the present tense; noted, not fixed. THE CAVEATS, verbatim, because they change who "
            "carries the risk: 'Respite providers are not employees of CDRCP - families accessing the "
            "database contract respite providers directly.' · 'Each worker also has a Police Reference "
            "Check conducted, and has attended an information session; however, it is an expectation "
            "that each family does their own screening.' · 'We cannot guarantee that families will "
            "always find the support they require.' · 'Respite providers vary in experience, skill "
            "sets, and availability, and should not be considered trained therapists.'"),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_peel_earlyon_resource_consultant",
        "name": "EarlyON Resource Consultant (Region of Peel)",
        "short_name": "Peel EarlyON Resource Consultant",
        "plain_language_summary": (
            "Peel has no 'family hub' by that name — the service other regions call that is EarlyON, "
            "and the part of it that matters when you are worried about your child's development is "
            "the Resource Consultant. You can speak to one privately about what you are seeing and be "
            "referred on. There is no diagnosis test and no waiting for one: the gate is simply having "
            "questions about your child's development. Free, for children 6 and under. Call "
            "905-795-3527 extension 3550."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Region of Peel — Early Years and Child Care Services",
        "program_type": "service_eligibility_gateway", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "6", "gateway_program_id": "", "is_gateway": "true",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No disability test. Verbatim, under the Region's own heading 'Supporting child "
            "development': 'If you have questions about your child's development, you can connect "
            "privately with an EarlyON Resource Consultant to discuss your child's needs and be "
            "referred to needed resources. Connect with an EarlyON Resource Consultant at 905-795-3527, "
            "extension 3550.' Ages: children 6 years and younger. ⚠ The sweep attributed the sentence "
            "'Developmental support through EarlyON Resource Consultants' to this page; that sentence "
            "is not on it (full text pulled 2026-08-20). The phone number and extension ARE exact."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free — 'Free, high-quality registered programs.'",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelregion.ca/children-parenting/earlyon-child-family-centres",
        "amount_url": "", "eligibility_url": "https://www.peelregion.ca/children-parenting/earlyon-child-family-centres",
        "apply_url": "https://www.peelregion.ca/children-parenting/earlyon-child-family-centres",
        "contact_url": "https://www.peelregion.ca/children-parenting/earlyon-child-family-centres",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-795-3527 ext 3550. Ship the RESOURCE CONSULTANT stream, not EarlyON as a whole — "
            "EarlyON generally is a universal early-years service with no disability gate, and only "
            "this stream is separately routed with its own extension. ⚠ A GRID CELL NAMED AFTER "
            "ANOTHER AREA'S VOCABULARY READS AS AN ABSENCE: 'family hub' returns 0 site-wide on "
            "peelregion.ca. The function exists; the label does not. Search the function, not the "
            "label. ALSO ON THE SAME PAGE, and worth a caregiver knowing — the Peel Infant-Parent "
            "Program (PIPP), a partnership of the Region, EarlyON and EveryMind for children under 3: "
            "'You may be eligible for PIPP if you have a child under 3 years of age and you're: "
            "Feeling sad, worried, or alone. Finding it hard to know what your child needs. Dealing "
            "with stressful life events.' Route: wheretostart.ca/infant-toddler-services or "
            "905-451-4655. (Carried here as a routing fact; PIPP has no row yet.) The registration "
            "platform childcare.earlyyears.peelregion.ca is JS-only and not loadable headless."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ───────── PEEL BEHAVIOURAL SERVICES — five core programmes + two workshop groups.
    # THE PAUSE IS A CURRENT STATE, NOT A CLOSURE: written as of 2026-08-20, with the provider's
    # own refresh promise quoted and a re-check trigger on every affected row. It names FOUR
    # streams; three others are open, and answering "PBS is paused" costs a family a real service.
    {
        "program_id": "prog_pbs_core",
        "name": "Core Program (behavioural services) — Peel Behavioural Services",
        "short_name": "PBS Core Program",
        "plain_language_summary": (
            "Peel Behavioural Services is the region's specialist behaviour service for people with a "
            "developmental disability or autism who are having behavioural difficulties — preschool "
            "(2-6), children (7-17) and adults (18+). Two gates decide whether the door is open to you, "
            "and neither is obvious. For a child under 18 the developmental-disability route needs a "
            "psychological assessment showing an IQ of 70 or lower (autism qualifies without it). For "
            "an adult you must already have been found eligible by Developmental Services Ontario, and "
            "DSO makes the referral. ⚠ AS OF 20 AUGUST 2026 NEW REFERRALS TO THIS PROGRAMME ARE PAUSED "
            "— PBS is at capacity and says so on its own site. It also says it will update the site "
            "when services reopen, so this is a state to re-check, not a permanent closure."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Peel Behavioural Services (a service of Trillium Health Partners)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "2", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|autism|intellectual_disability",
        "diagnosis_gate_notes": (
            "Verbatim: 'Our clients are individuals with developmental disabilities (including Autism "
            "Spectrum Disorder and individuals with a Dual Diagnosis) experiencing behavioural "
            "difficulties. They must be over the age of two and live in the Region of Peel.' "
            "⚠ THE NUMERIC GATE, verbatim: 'Children under the age of 18 years of age must have either "
            "a developmental disability (IQ of 70 or lower based on psychological assessment) or an "
            "autism spectrum disorder with or without a developmental disability.' "
            "⚠ ADULTS, verbatim: '18 years & older and must be eligible by the Developmental Services "
            "Ontario (DSO). Referrals must come in through the DSO' and 'All of our adult clients must "
            "be 18 or over and reside within the Region of Peel.' "
            "⚠ A CLOSED DOOR NOBODY CARRIED, verbatim from /about-us: 'Individuals living in Supported "
            "Living environments are not eligible for services through PBS.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free — 'Fees: None' (peel.cioc.ca CDR0049, last full update 2026-06-10).",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelbehaviouralservices.ca/services",
        "amount_url": "", "eligibility_url": "https://www.peelbehaviouralservices.ca/services",
        "apply_url": "https://www.peelbehaviouralservices.ca/referrals",
        "contact_url": "https://www.peelbehaviouralservices.ca/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-712-4124 · referral by phone ext. 2202 · FAX 905-712-4128 (the fax is the actual "
            "referral channel) · French-language line ext. 2201 · 5770 Hurontario St, Suite 101, "
            "Mississauga L5R 3G5. Service duration, verbatim: 'Typically services areas provided for "
            "three to six months.' ⚠ PAUSE, VERBATIM AND DATED — read live 2026-08-20 on the home page, "
            "/services and /referrals: '*** Temporary Pause on New Referrals *** Due to high demand for "
            "our services in the community, we have reached full capacity… we are temporarily pausing "
            "new referrals for the preschool, children, and adult core services along with adult "
            "preventative sexual health education program… We encourage you to reach out to other "
            "providers who may be able to support your needs sooner. We will update our website once "
            "these services are available again at Peel Behavioural Services.' REFRESH TRIGGER: "
            "re-check peelbehaviouralservices.ca before telling any Peel family the Core Program is "
            "shut — the provider has committed in writing to updating the page. Also standing: "
            "'in-person appointments will be held by appointment only.'"),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Typically 3-6 months of service. New referrals paused as of 2026-08-20.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_pbs_sexual_health_education",
        "name": "Preventative Sexual Health Education Program — Peel Behavioural Services",
        "short_name": "PBS Preventative Sexual Health Education",
        "plain_language_summary": (
            "This is the only sexual-health education programme in Peel built for adults with a "
            "developmental disability — internet and social-media safety, boundaries and "
            "relationships, anatomy, puberty and hygiene, consent, abuse prevention, contraception and "
            "STIs, healthy sexual expression, gender identity and self-regulation. You cannot refer "
            "yourself: you must first be found eligible by Developmental Services Ontario, and DSO "
            "makes the referral. There is also a written exclusion list you should know about before "
            "you raise hopes — this is preventative education, not treatment for anyone whose concerns "
            "involve offending, and seven categories of person are refused outright. ⚠ AS OF 20 AUGUST "
            "2026 THIS PROGRAMME IS NAMED IN PBS'S REFERRAL PAUSE. The cost is also unpublished — ask "
            "at 905-712-4124 ext 2201 whether DSO can still submit a referral to hold a place."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Peel Behavioural Services (a service of Trillium Health Partners)",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "prog_dso", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability|autism",
        "diagnosis_gate_notes": (
            "Verbatim: 'All adult clients must reside in the Peel region and been deemed eligible for "
            "services through Developmental Services Ontario (DSO).' · 'Our clients are adults 18 years "
            "of age and up who would benefit from learning preventative sexual health education.' · "
            "'Referral for this program must be completed by DSO directly.' A family cannot self-refer: "
            "DSO Central West eligibility first, then a DSO referral. "
            "⚠ THE SEVEN-CATEGORY EXCLUSION LIST, verbatim, and it is a routing fact of the first order "
            "because it is invisible in every index: the programme 'does not provide services to "
            "individuals that are engaging in or have been diagnosed as having the following concerns: "
            "• People who are currently supervised by probation or parole for a sexual offence • Have "
            "pending charges or are awaiting sentencing for a sexual/sexually motivated offence • "
            "People concerned about a sexual interest or behaviour that could result in legal "
            "action/consequences • Are appealing a sexual/sexually motivated offence • Are seeking a "
            "risk assessment • Are experiencing hypersexuality or \"sex addiction\" • People who are "
            "concerned about any of the following sexual interests: Pedophilia, Bestiality, "
            "Exhibitionism, Voyeurism, Frotteurism, Coercive /violence'. This intersects directly with "
            "the mental-health-and-justice layer: a DD adult in Peel with a sexual-offence history is "
            "excluded from the one DD-specific sexual-health programme in the region."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "PHONE — cost is NOT PUBLISHED anywhere on the provider's site. Do NOT infer it is free "
            "even though the agency's cioc record says 'Fees: None' at organisation level. Ask "
            "905-712-4124 ext 2201: is there any cost to the family or against Passport/OAP funding; "
            "with referrals paused, can DSO still submit to hold a wait-list place; and is it delivered "
            "one-to-one or in a group."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelbehaviouralservices.ca/services",
        "amount_url": "", "eligibility_url": "https://www.peelbehaviouralservices.ca/services",
        "apply_url": "https://www.peelbehaviouralservices.ca/referrals",
        "contact_url": "https://www.peelbehaviouralservices.ca/contact-us",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "905-712-4124 ext 2201. Curriculum, verbatim: 'Social Media/Internet Safety, "
            "Boundaries/Relationships/Social Skills, Anatomy, Puberty and Hygiene, Consent/Assent, "
            "Abuse Prevention, Pregnancy/Birth Control/STIs, Healthy Sexual Expression, Gender "
            "Identity, Self Regulation, and Delayed Gratification.' ⚠ PAUSED as of 2026-08-20 — the "
            "banner names 'adult preventative sexual health education program' explicitly, and PBS has "
            "committed to updating its site when services reopen. Re-check before answering. "
            "⚠ UNRESOLVED, held rather than shipped: the register calls this a GROUP programme, the "
            "axis-3 file calls it INDIVIDUALIZED, and the sweep's claim that it is delivered at a "
            "Christian Horizons / Karis location did not reproduce on the page on 2026-08-20. On the "
            "call. ⚠ INVISIBLE TO EVERY INDEX PEEL HAS: absent from 563 healthline records across both "
            "healthlines and from peel.cioc.ca's own 'Sex education' and 'Sexuality' subject nodes. "
            "Index silence is not evidence of absence here — this was found by reading the provider's "
            "own site. CHANNEL: peelbehaviouralservices.ca 403s to curl and to r.jina.ai; WebFetch "
            "serves it, and in a browser a same-origin fetch works where top-level navigation 403s."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "New referrals paused as of 2026-08-20; refresh trigger on the provider's own reopening notice.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_pbs_take_charge",
        "name": "Take Charge Groups — Peel Behavioural Services with Karis Disability Services",
        "short_name": "PBS Take Charge Groups",
        "plain_language_summary": (
            "Take Charge is a group for autistic young people aged 10 to 17 — getting along with "
            "others, making friends, relationships and boundaries — run by Peel Behavioural Services at "
            "Karis Disability Services' site. It is explicitly a respite product as well as a skills "
            "one: PBS says the objective is 'to provide respite for family members and skill "
            "development for individuals with ASD'. ⚠ AND IT IS OPEN. PBS paused new referrals in "
            "2026 for its core services and its adult sexual-health programme, and its own referrals "
            "page says in the same breath: 'Referrals continue to be accepted for Take Charge Groups.' "
            "Anyone who tells a Peel family with a 10-to-17-year-old that PBS is closed is costing them "
            "a service that is running."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Peel Behavioural Services, in partnership with Karis Disability Services",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "10", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "Verbatim: 'TAKE CHARGE GROUPS (Ages 10 to 17) … The Take Charge program is a partnership "
            "with Karis Disability Services (Karis) as well. Clients must have a diagnosis of ASD and "
            "be between the ages of 10 and 17. Services are delivered in a group format at the Karis "
            "location. The objective of the group is to provide respite for family members and skill "
            "development for individuals with ASD.' ⚠ The register carried the ASD gate but NO AGE "
            "BAND; 10-17 is on the page. Focus topics: 'Getting Along with Others, Making Friends, "
            "Relationships & Boundaries.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "PHONE — cost is not published, and neither is the referral route for this programme "
            "specifically (unlike the sexual-health programme, which names DSO). Ask 905-712-4124 ext "
            "2201 what it costs and who submits the referral."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelbehaviouralservices.ca/services",
        "amount_url": "", "eligibility_url": "https://www.peelbehaviouralservices.ca/services",
        "apply_url": "https://www.peelbehaviouralservices.ca/referrals",
        "contact_url": "https://www.peelbehaviouralservices.ca/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-712-4124 ext 2201; delivered at Karis Disability Services' site. ⚠ THE CORRECTION THAT "
            "MATTERS MOST: the sweep recorded 'Same capacity pause applies org-wide.' The banner does "
            "not say org-wide — it enumerates 'the preschool, children, and adult core services along "
            "with adult preventative sexual health education program', and /referrals adds 'Referrals "
            "to Take Charge Groups. Referrals continue to be accepted for Take Charge Groups and will "
            "be assessed according to group fit and eligibility.' Two independent verifiers reached "
            "this on 2026-08-20 through different channels. Currency: a live 'Take Charge Social Skills "
            "2026 Schedule and Registration Process' link is published, which is affirmative evidence "
            "the programme is running. Because it is delivered at Karis, this is also a dual-provider "
            "fact — see loc_karis."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Runs as scheduled cohorts; the 2026 schedule is published.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_pbs_childrens_therapeutic_respite",
        "name": "Children's Therapeutic Respite Program — Peel Behavioural Services with Karis",
        "short_name": "PBS Children's Therapeutic Respite",
        "plain_language_summary": (
            "Therapeutic respite for children aged 2 to 17 with a diagnosed developmental disability, "
            "run by Peel Behavioural Services with Karis Disability Services. It is not in PBS's 2026 "
            "referral pause, so the door is open — but read the capacity wording before you count on "
            "it: the programme serves 'a limited number of identified children', which means it is not "
            "an open-referral service. Call 905-712-4124 ext 2201."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Peel Behavioural Services, in partnership with Karis Disability Services",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "2", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability",
        "diagnosis_gate_notes": (
            "Verbatim: 'Peel Behavioural Services and Karis Disability Services work in partnership in "
            "providing therapeutic respite services to a limited number of identified children. All "
            "clients have a diagnosed developmental disability and are between the ages of 2 and 17 "
            "years.' The 'limited number of identified children' clause is the capacity caveat and it "
            "is on the page — this is an allocated service, not an open one."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Not published; the agency's cioc record gives 'Fees: None' at organisation level. Confirm on the referral call.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelbehaviouralservices.ca/services",
        "amount_url": "", "eligibility_url": "https://www.peelbehaviouralservices.ca/services",
        "apply_url": "https://www.peelbehaviouralservices.ca/referrals",
        "contact_url": "https://www.peelbehaviouralservices.ca/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-712-4124 ext 2201 · referral fax 905-712-4128. NOT named in the 2026 referral pause — "
            "one of the three PBS streams that stayed open while the core closed. Pair with the "
            "Region's overnight respite beds (prog_peel_respite_care_overnight, 18+), ErinoakKids "
            "respite (prog_erinoak_respite, complex medical/behavioural to 25) and the Peel Respite "
            "Services registry (prog_peel_respite_services) — Peel's respite layer is four different "
            "products with four different gates."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_pbs_foundations",
        "name": "Foundations Day Support Program — Peel Behavioural Services",
        "short_name": "PBS Foundations Program",
        "plain_language_summary": (
            "Foundations is behavioural support for young adults aged 18 to 27 who are already in a "
            "day or work programme — and the door is wider than it has been recorded. You qualify if "
            "you take part at Community Living Mississauga OR at Brampton Caledon Community Living, so "
            "families in Brampton and Caledon are in, not just Mississauga. It is not in PBS's 2026 "
            "referral pause. What it is not is a walk-in service: if you are not in one of those two "
            "agencies' day or work programmes, this is closed to you."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Peel Behavioural Services, with Community Living Mississauga and Brampton Caledon Community Living",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "27", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Verbatim, 2026-08-20: 'Clients must be between the ages of 18-27. Clients must be "
            "participating in day or work programs within Community Living Mississauga and "
            "Brampton-Caledon Community Living.' ⚠ CORRECTION, both sides: the critic and the register "
            "recorded this as 'within Community Living Mississauga' alone and called it the row's "
            "load-bearing sentence — 'a closed door for non-CLM families'. The door is half again as "
            "wide: BCCL day-programme participants in Brampton or Caledon also qualify. Two verifiers "
            "reached the correction independently on the same day."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Not published; organisation-level cioc record gives 'Fees: None'.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelbehaviouralservices.ca/services",
        "amount_url": "", "eligibility_url": "https://www.peelbehaviouralservices.ca/services",
        "apply_url": "https://www.peelbehaviouralservices.ca/referrals",
        "contact_url": "https://www.peelbehaviouralservices.ca/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-712-4124 ext 2201. Programme name on the page is 'Foundations Day Support Program'. "
            "Not named in the 2026 referral pause. The agency-participation gate makes this a "
            "two-agency product — see loc_community_living_mississauga and "
            "loc_brampton_caledon_community_living."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_pbs_social_skills_group",
        "name": "Social Skills Group — Peel Behavioural Services",
        "short_name": "PBS Social Skills Group",
        "plain_language_summary": (
            "A group workshop for people with a developmental disability covering feelings, "
            "relationships, hygiene, private versus public, getting to know others, free time and tips "
            "for the job. It is the only group-delivered programme in Peel that teaches relationships "
            "and private-versus-public boundaries without a DSO gate — the adult sexual-health "
            "programme needs a DSO referral and is currently paused; this one is not named in the "
            "pause. Whether a group is running depends on enrolment and staffing, and neither the "
            "dates nor the cost are published, so call 905-712-4124 ext 2201."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Peel Behavioural Services (a service of Trillium Health Partners)",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "2", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Verbatim: 'The focus of this workshop is to provide guidance to individuals with a "
            "developmental disability on social issues. Topics may include: Feelings, Relationships, "
            "Hygiene, Private vs. Public, Getting to Know Others, Enjoying Free Time and Tips for on "
            "the Job.' Age band is not published for the group; the workshops page says only 'The age "
            "and composition of the client group is determined by enrollment.' The agency-level gate "
            "applies: developmental disability (including ASD and dual diagnosis), over 2, resident of "
            "the Region of Peel."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "PHONE — neither cost nor session dates are published. 905-712-4124 ext 2201.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelbehaviouralservices.ca/9-workshops/15-clientgroup-sessions",
        "amount_url": "", "eligibility_url": "https://www.peelbehaviouralservices.ca/9-workshops/15-clientgroup-sessions",
        "apply_url": "https://www.peelbehaviouralservices.ca/referrals",
        "contact_url": "https://www.peelbehaviouralservices.ca/contact-us",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "905-712-4124 ext 2201. Availability, verbatim: 'The availability of the following groups "
            "depends on sufficient enrolment and staff availability.' Found by loading a page no index "
            "reaches, in a browser, on 2026-08-20. It is genuinely distinct from the Preventative "
            "Sexual Health Education Program: group rather than individual, no DSO gate stated, and NOT "
            "named in the referral pause. ⚠ Do not over-claim it as sexuality education — 'Relationships, "
            "Hygiene, Private vs. Public' is adjacent content inside a social-skills workshop."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Runs only when enrolment and staffing allow.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_pbs_anger_management_group",
        "name": "Anger Management Group — Peel Behavioural Services",
        "short_name": "PBS Anger Management Group",
        "plain_language_summary": (
            "A group workshop for people with a developmental disability on staying calm and responding "
            "constructively in stressful situations. The group's age range is set by whoever enrols, so "
            "there is no published band. It is not named in PBS's 2026 referral pause, but whether a "
            "group runs depends on enrolment and staffing and no dates or costs are published — call "
            "905-712-4124 ext 2201."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Peel Behavioural Services (a service of Trillium Health Partners)",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "2", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Verbatim: 'This workshop is designed for individuals with a developmental disability who "
            "could benefit from learning and practicing how to stay calm and how to respond "
            "constructively in stressful situations. The age and composition of the client group is "
            "determined by enrollment.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "PHONE — neither cost nor session dates are published. 905-712-4124 ext 2201.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelbehaviouralservices.ca/9-workshops/15-clientgroup-sessions",
        "amount_url": "", "eligibility_url": "https://www.peelbehaviouralservices.ca/9-workshops/15-clientgroup-sessions",
        "apply_url": "https://www.peelbehaviouralservices.ca/referrals",
        "contact_url": "https://www.peelbehaviouralservices.ca/contact-us",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "905-712-4124 ext 2201. Same availability caveat as the Social Skills Group: 'The "
            "availability of the following groups depends on sufficient enrolment and staff "
            "availability.' Not named in the 2026 referral pause."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Runs only when enrolment and staffing allow.",
        "program_mechanics": "",
    },
    # ───────── THE ERINOAKKIDS STACK — the children's-treatment cell is "present" at
    # organisation level and was thin at programme level. Seven programmes, all verified by BODY
    # (this site soft-404s under HTTP 200 — a 200 proves nothing here).
    # serves_municipalities is Peel-only so the row files into Peel's slice; ErinoakKids in fact
    # serves Peel, Halton and Dufferin, which is stated in each row's notes.
    {
        "program_id": "prog_erinoak_smartstart_hub",
        "name": "SmartStart Hub — ErinoakKids",
        "short_name": "ErinoakKids SmartStart Hub",
        "plain_language_summary": (
            "If you are worried about your child's development and have no idea where to start, the "
            "SmartStart Hub is a free phone conversation with a Service Navigator who works out what "
            "your child might need and who provides it in Peel, Halton or Dufferin. No diagnosis and "
            "no referral needed. Submit the request form and they call back within two business days. "
            "One honest caveat: free describes the CALL — some of what it routes you to is "
            "fee-for-service."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "ErinoakKids Centre for Treatment and Development (designated SmartStart Hub)",
        "program_type": "service_eligibility_gateway", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "true",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No diagnosis gate. Verbatim: 'The SmartStart Hub at ErinoakKids is for those not sure what "
            "their child's needs may be, or what services are available, but it is not the only way to "
            "access children's services. Families do not have to go through the Hub to access "
            "ErinoakKids/community programs.' ⚠ The usual 'birth to 19, or 21 if in school' sentence is "
            "NOT on this page (searched 2026-08-20) — that is the standard provincial band but do not "
            "attribute it to this source."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Verbatim, with the qualifier the sweep dropped: 'There is no fee to connect with the "
            "SmartStart Hub at ErinoakKids. The initial, exploratory conversation will help determine "
            "appropriate and relevant services for your individual situation, which may include fee for "
            "service supports.'"),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.erinoakkids.ca/all-services/accessing-services/smartstart-hub",
        "amount_url": "", "eligibility_url": "https://www.erinoakkids.ca/all-services/accessing-services/smartstart-hub",
        "apply_url": "https://www.erinoakkids.ca/smartstarthubrequest",
        "contact_url": "https://www.erinoakkids.ca/about-us/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-855-2690 / 1-877-374-6625, PRESS 9. Callback SLA, verbatim: 'Our Service Navigators "
            "will telephone the contact listed on the form between 8:00 a.m. and 4:00 p.m., within two "
            "business days.' Catchment, verbatim: 'the services and supports available in Peel, Halton "
            "and Dufferin regions.' ⚠ URL FIX: /smartstarthubregistration is a SOFT-404 (HTTP 200 with "
            "'<title>ErinoakKids - 404</title>'); the live path is /smartstarthubrequest."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        # ⚠ ID NOTE: `prog_erinoak_family_support_fund` already exists as the HALTON row (W0,
        # 2026-08-17). It is ONE fund; a program row may classify to exactly one service area, so
        # the same fund is filed once per area. This is the Peel filing, verified to the six-test
        # bar 2026-08-20, and the companion edits script deepens the Halton row to match rather
        # than leaving the two disagreeing.
        "program_id": "prog_erinoak_family_support_fund_peel",
        "name": "Family Support Fund — ErinoakKids (Peel)",
        "short_name": "ErinoakKids Family Support Fund",
        "plain_language_summary": (
            "A grant for ErinoakKids families facing extraordinary costs because of a child's "
            "disability: up to $1,000 for prescribed medication, recreation or respite, up to $2,000 in "
            "an emergency, and up to $3,000 for equipment. Household income must be under $75,000, you "
            "must have exhausted other funding first, and you can only receive one grant in any "
            "12 months. You do not apply cold — an ErinoakKids staff member puts it forward with you."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "ErinoakKids Centre for Treatment and Development",
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "25", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "household_income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'The need for financial assistance must result from extraordinary costs directly "
            "related to child's illness/disability'; client of ErinoakKids aged 0-18, OR a client of the "
            "18+ overnight respite program; 'Household annual income to be under $75,000'; 'Families "
            "must have exhausted other available financial resources'; 'Must not have received a grant "
            "from this fund in the preceding 12 months.'"),
        "typical_annual_value_low": "1000", "typical_annual_value_high": "3000",
        "typical_annual_value_notes": (
            "Three bands: up to $1,000 (prescribed medication, recreation, respite) · up to $2,000 "
            "(emergency) · up to $3,000 (equipment). One grant per 12 months."),
        "application_lifecycle": "periodic", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.erinoakkids.ca/all-services/family-supports/family-support-fund",
        "amount_url": "https://www.erinoakkids.ca/all-services/family-supports/family-support-fund",
        "eligibility_url": "https://www.erinoakkids.ca/all-services/family-supports/family-support-fund",
        "apply_url": "https://www.erinoakkids.ca/all-services/family-supports/family-support-fund",
        "contact_url": "https://www.erinoakkids.ca/about-us/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-855-2690 · respiteadmin@erinoakkids.ca. Staff-mediated route: an ErinoakKids staff "
            "member submits with the family. Currency: the application form on the live page is dated "
            "2025-08-13. ⚠ The sweep cited /programs/summer-programs-2026 as currency evidence — that "
            "path is a SOFT-404 (200 with a 404 body); dropped. Pairs with the Independent Living "
            "Program's $800 fee, which the ErinoakKids page itself names as a use for this fund."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "One grant per 12-month period; other funding must be exhausted first.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_erinoak_ssah_fund_management",
        "name": "Special Services at Home — fund management through ErinoakKids",
        "short_name": "ErinoakKids SSAH fund management",
        "plain_language_summary": (
            "If your child has Special Services at Home funding, ErinoakKids will manage the money for "
            "you at no charge — submitting invoices, tracking your balance, running an online portal "
            "and publishing a payment schedule, with a Service Navigator and direct access to the "
            "finance staff. For a family drowning in receipts this removes the administrative half of "
            "SSAH entirely."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "ErinoakKids Centre for Treatment and Development (SSAH supporting agency)",
        "program_type": "reimbursement_funding", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|physical_disability",
        "diagnosis_gate_notes": (
            "The provincial SSAH gate, confirmed verbatim on ErinoakKids' page: the child must 'need "
            "extra support, beyond what is expected for their age, because of a physical and/or "
            "developmental disability', be under 18, be an Ontario resident legally entitled to live in "
            "Canada, and live at home."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "The fund-management service is free, verbatim: 'No charge for this support when families "
            "are utilizing ErinoakKids as a supporting agency.' The SSAH allocation itself is set by "
            "MCCSS, not by ErinoakKids."),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.erinoakkids.ca/all-services/family-supports/special-services-at-home",
        "amount_url": "", "eligibility_url": "https://www.erinoakkids.ca/all-services/family-supports/special-services-at-home",
        "apply_url": "https://www.tpon.gov.on.ca/indiv/#/ssah/apply",
        "contact_url": "https://www.erinoakkids.ca/about-us/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "SSAH Client Financial Service Clerk 905-855-2690 ext. 2467. Role confirmed: accepts "
            "invoice submissions, Service Navigator support, direct contact with financial staff on "
            "balances, online portal, published payment schedule. Deep application path is "
            "tpon.gov.on.ca/indiv/#/ssah/apply. Child page /special-services-at-home/ssah-respite-services "
            "carries the respite-specific detail. This is the operational layer that makes SSAH usable "
            "and it exists in Peel/Halton/Dufferin because ErinoakKids offers it."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_erinoak_independent_living",
        "name": "Independent Living Program — ErinoakKids",
        "short_name": "ErinoakKids Independent Living Program",
        "plain_language_summary": (
            "An annual live-in independence programme for ErinoakKids clients aged 16 to 19 who are "
            "still in high school, held on the University of Toronto Mississauga campus for about "
            "12 participants. It costs $800, and ErinoakKids' own Family Support Fund can help with "
            "that. The filter is not what the name suggests: you must already be receiving centre-based "
            "physiotherapy or occupational therapy at ErinoakKids. The cycle runs on a fixed calendar — "
            "applications in the winter, interviews in March, the programme in early July — so check "
            "the page for the next intake rather than the last one."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "ErinoakKids Centre for Treatment and Development",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "16", "age_max": "19", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "⚠ THE REAL FILTER, verbatim: 'Applicants must be receiving centre-based physiotherapy "
            "and/or occupational therapy services at ErinoakKids' — plus ages 16-19 and still attending "
            "high school. The title says Independent Living; the gate is an active centre-based PT/OT "
            "caseload."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "$800 fee. ErinoakKids' Family Support Fund (prog_erinoak_family_support_fund_peel) is named on the page as a way to cover it.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.erinoakkids.ca/all-services/programs/independent-living-program",
        "amount_url": "https://www.erinoakkids.ca/all-services/programs/independent-living-program",
        "eligibility_url": "https://www.erinoakkids.ca/all-services/programs/independent-living-program",
        "apply_url": "https://www.erinoakkids.ca/all-services/programs/independent-living-program",
        "contact_url": "https://www.erinoakkids.ca/about-us/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Andrea Cachia, Life Skills Coordinator, 905-855-2690 ext. 2684. ~12 participants, held at "
            "UTM. ⚠ WRITTEN CYCLE-AGNOSTIC ON PURPOSE: on 2026-08-20 the page carried BOTH 'we are still "
            "currently accepting applications until spaces fill up!' AND 'Applications for the 2026 ILP "
            "program are now closed', and the 2026 cycle had already run (interviews 2026-03-21; "
            "programme 2026-07-05 to 07-15, six weeks before the check). Do not repeat either sentence "
            "as the current state — give the family the calendar and the coordinator's extension."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "One annual cohort: applications in winter, interviews in March, programme in early July.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_erinoak_respite",
        "name": "Respite (day and overnight) — ErinoakKids",
        "short_name": "ErinoakKids respite",
        "plain_language_summary": (
            "ErinoakKids runs respite for children, youth and young adults with complex medical or "
            "behavioural needs, and the fees ARE published: overnight is $340 a weekend under 18 and "
            "$720 a weekend for ages 18 to 25; day respite is $300 for six Saturday sessions or $250 "
            "for six evening sessions. Overnight happens at the Regional Respite Centre in Brampton, a "
            "26-bed facility with nurses on site, an accessible pool and a Snoezelen room. Two things "
            "to plan around: the price more than doubles at 18, and intake is seasonal — four windows a "
            "year, each opening about three months ahead, so check the specific stream's page rather "
            "than the parent one."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "ErinoakKids Centre for Treatment and Development",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "25", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Parent page, verbatim: 'respite offers a short-term break for caregivers of children, "
            "youth or young adults with complex medical or complex behavioural needs.' OVERNIGHT: "
            "'children, youth and young adults up to age 25 currently living at home, who have complex "
            "medical and/or behavioural needs.' DAY RESPITE: 'children living at home in Peel or Halton "
            "with challenging behaviour needs, autism or developmental disabilities that make it "
            "difficult to access community based programs' — and its exclusion is the routing fact: "
            "children who do NOT require nursing support for medical complexities. That is the exact "
            "complement of the Darling Home for Kids, which requires nursing needs."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "PUBLISHED (the sweep recorded 'not published'): overnight under 18 — $340.00 per weekend "
            "stay; overnight ages 18-25 — $720.00 per weekend stay; Day Respite Saturday, 6 sessions "
            "9am-3pm — $300; Day Respite Mon/Wed evening, 6 sessions 4-7pm — $250; Day Respite Tue/Thu "
            "evening — $250. The 18-25 rate is more than DOUBLE the under-18 rate, which changes what a "
            "family should plan for across the 18 transition."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.erinoakkids.ca/all-services/family-supports/respite",
        "amount_url": "https://www.erinoakkids.ca/all-services/family-supports/respite",
        "eligibility_url": "https://www.erinoakkids.ca/all-services/family-supports/respite",
        "apply_url": "https://www.erinoakkids.ca/all-services/family-supports/respite",
        "contact_url": "https://www.erinoakkids.ca/about-us/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-855-2690 / 1-877-374-6625 PRESS 3 · respiteadmin@erinoakkids.ca. Overnight stays run "
            "Friday to Sunday at the Regional Respite Centre, 10145 McVean Drive, Brampton — a 26-bed "
            "facility opened 2018, two wings (Brannon Family Aspen Lodge and Birch Lodge), nurses on "
            "site, accessible pool, Snoezelen room; ErinoakKids calls it 'The largest and most "
            "specialized respite centre in the province of Ontario'. It is a FACILITY, not a separate "
            "programme. Booking rule, verbatim: 'Stays are booked and confirmed only when: 1. We have "
            "received payment and a signed Terms of Engagement 2. All pre-assessments are complete.' "
            "⚠ THE SITE CONTRADICTS ITSELF ON INTAKE and the child page is the one to trust: the parent "
            "page said 'Currently accepting referrals for fall' while the overnight page said "
            "'Referrals for fall 2026 is now closed…Referrals for winter 2026 will open on October 9, "
            "2026' and day respite said 'Registration for Recreational Respite fall sessions is now "
            "full' (all 2026-08-20). Answer on the seasonal RULE — four intakes, opening 12-14 weeks "
            "before each season — not on either sentence. ⚠ URL: the overnight slug is /respite/overnight; "
            "/respite/overnight-respite is a soft-404 under HTTP 200."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Four seasonal intakes a year, each opening roughly 12-14 weeks ahead. Payment and pre-assessment must be complete before a stay is confirmed.",
        "program_mechanics": "",
    },
    # ───────── BRAMPTON CALEDON COMMUNITY LIVING — an anchor DD provider for two of Peel's three
    # municipalities that we carried with a good provider row and ZERO programme rows, because its
    # own site is behind a Cloudflare challenge that every automated channel we own read as a
    # block. It is not a block; it is an eight-second wait. Eight programmes, enumerated
    # 2026-08-20 from the rendered DOM plus the full body text of all eight service pages.
    # ⚠ The service catchment is Brampton and Caledon only — BCCL is not a Mississauga agency.
    {
        "program_id": "prog_bccl_mftd_respite",
        "name": "MFTD Respite (medically fragile / technologically dependent) — Brampton Caledon Community Living",
        "short_name": "BCCL MFTD Respite",
        "plain_language_summary": (
            "Respite for children aged 1 to 17 who have been deemed medically fragile or "
            "technologically dependent by Ontario Health at Home, living in Brampton or Caledon. Your "
            "care coordinator at Ontario Health at Home is the way in — this is not a programme you "
            "apply to directly. A wheelchair-accessible vehicle is available if you need one, but the "
            "family supplies the equipment for safe transport."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton|Caledon",
        "administering_tier": "city",
        "administering_body": "Brampton Caledon Community Living",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "1", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|developmental_disability",
        "diagnosis_gate_notes": (
            "Verbatim: 'Age: 1-17 years of age · Deemed MFTD by OHH · Child must be able to be safely "
            "transported in a vehicle (wheelchair accessible vehicle available if required). The family "
            "is to provide equipment for safe transport · Family must be living within our service "
            "area of Brampton or Caledon.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Not published. Route is through the Ontario Health at Home care coordinator, who holds the funding.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://bramptoncaledoncl.ca/respite-supports/",
        "amount_url": "", "eligibility_url": "https://bramptoncaledoncl.ca/respite-supports/",
        "apply_url": "https://bramptoncaledoncl.ca/respite-supports/",
        "contact_url": "https://bramptoncaledoncl.ca/find-support/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "BCCL 905-453-8841 (34 Church St W, Brampton) / Caledon office 905-857-9691. Route: your "
            "Ontario Health at Home care coordinator. THE HIGHEST-VALUE SINGLE ROW IN THE BCCL SET — an "
            "Ontario-Health-at-Home-gated respite stream for medically fragile children that Layer 1 "
            "carried nowhere in Peel. ⚠ Note the home-care boundary splits Peel: Brampton and Caledon "
            "are Ontario Health atHome CENTRAL WEST; Mississauga is Mississauga Halton."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_bccl_teen_scene",
        "name": "Teen Scene — Brampton Caledon Community Living",
        "short_name": "BCCL Teen Scene",
        "plain_language_summary": (
            "A monthly Sunday social gathering for autistic teenagers aged 14 to 17 in Brampton and "
            "Caledon. Teens who need extra help are welcome, but they must come with their own support "
            "worker."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton|Caledon",
        "administering_tier": "city",
        "administering_body": "Brampton Caledon Community Living",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "14", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "Verbatim: 'a monthly, Sunday social gathering for youth between the ages of 14 & 17 and "
            "identified with autism spectrum disorder. Teenagers requiring additional support are "
            "welcome but require a support worker.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Not published — ask BCCL.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://bramptoncaledoncl.ca/respite-supports/",
        "amount_url": "", "eligibility_url": "https://bramptoncaledoncl.ca/respite-supports/",
        "apply_url": "https://bramptoncaledoncl.ca/find-support/",
        "contact_url": "https://bramptoncaledoncl.ca/find-support/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": "BCCL direct, no DSO gate. 905-453-8841 · Caledon 905-857-9691.",
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_bccl_the_zone",
        "name": "The Zone — out-of-home respite, Brampton Caledon Community Living",
        "short_name": "BCCL The Zone",
        "plain_language_summary": (
            "Out-of-home respite for families of autistic children aged 9 to 17 in Brampton and "
            "Caledon — Tuesday and Thursday evenings, 4:30 to 7:30, with a seasonal camp as well. You "
            "go to BCCL directly; there is no DSO referral in the way."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton|Caledon",
        "administering_tier": "city",
        "administering_body": "Brampton Caledon Community Living",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "9", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "Verbatim: 'an out-of-home respite initiative for families of children identified with "
            "autism spectrum disorder between the ages of 9-17'. Tue and Thu 4:30-7:30 PM; a seasonal "
            "camp is also offered."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Not published — ask BCCL.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://bramptoncaledoncl.ca/respite-supports/",
        "amount_url": "", "eligibility_url": "https://bramptoncaledoncl.ca/respite-supports/",
        "apply_url": "https://bramptoncaledoncl.ca/find-support/",
        "contact_url": "https://bramptoncaledoncl.ca/find-support/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": "BCCL direct, no DSO gate. 905-453-8841 · Caledon 905-857-9691. One of the very few evening respite options in north Peel.",
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_bccl_connections",
        "name": "Connections — community inclusion for young adults, Brampton Caledon Community Living",
        "short_name": "BCCL Connections",
        "plain_language_summary": (
            "Social, cultural and recreational participation for young adults with a developmental "
            "disability, at sites in Brampton (61 George Street) and Bolton (12 Parr Blvd). This one "
            "IS gated: referrals come through Developmental Services Ontario, so if the adult is not "
            "yet DSO-eligible, that application comes first."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton|Caledon",
        "administering_tier": "city",
        "administering_body": "Brampton Caledon Community Living",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "prog_dso", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Verbatim: 'community inclusion through meaningful social, cultural, and recreational "
            "participation for young adults' and 'Referrals are received through Developmental "
            "Services Ontario (DSO).'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "MCCSS/DSO-funded; no family fee published.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://bramptoncaledoncl.ca/community-participation-supports/",
        "amount_url": "", "eligibility_url": "https://bramptoncaledoncl.ca/community-participation-supports/",
        "apply_url": "https://www.dsocwr.ca/",
        "contact_url": "https://bramptoncaledoncl.ca/find-support/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "SERVICE POINTS, none of them previously carried: Brampton Connections, 61 George Street, "
            "Brampton L6Y 1P4 · 905.460.0319; Caledon Connections, 12 Parr Blvd Unit #1, Bolton "
            "L7E 4H1 · 905.584.5519. Neither number appears on the carried provider row, which holds "
            "only the head office. DSO Central West 1-888-941-1121."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_bccl_community_participation",
        "name": "Community Participation Supports (Fisherman · Venture · Explore) — Brampton Caledon Community Living",
        "short_name": "BCCL Community Participation Supports",
        "plain_language_summary": (
            "Three day-support streams for adults with a developmental disability in Brampton and "
            "Caledon: Fisherman (site-based, virtual and community activities, at 13 Fisherman Drive), "
            "Venture (registration-based, where the person chooses their own community activities and "
            "builds their own schedule) and Explore (person-centred community supports). Which one "
            "fits depends on how much structure the person wants, so ask for all three by name."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton|Caledon",
        "administering_tier": "city",
        "administering_body": "Brampton Caledon Community Living",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Adults with a developmental disability. Fisherman is on-site, virtual and community-based. "
            "Venture, verbatim: 'a registration-based program that empowers people to make the most of "
            "their days by choosing community-based activities' — the participant designs their own "
            "schedule. Explore CPS: person-centred community supports 'following the Journey To "
            "Belonging vision'."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Not published. Passport funding is the usual way families pay for community participation supports — confirm with BCCL and with CWSDS (the Central West Passport agency).",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://bramptoncaledoncl.ca/community-participation-supports/",
        "amount_url": "", "eligibility_url": "https://bramptoncaledoncl.ca/community-participation-supports/",
        "apply_url": "https://bramptoncaledoncl.ca/find-support/",
        "contact_url": "https://bramptoncaledoncl.ca/find-support/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Fisherman site: 13 Fisherman Drive, Brampton L7A 2X9 · 905.846.9700 — a service-point "
            "phone number not previously carried anywhere. Three streams are carried as one row "
            "because BCCL publishes them as one service family with one route; the names matter "
            "because a family has to ask for the right one."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_bccl_community_living_supports",
        "name": "Community Living Supports — group living, SIL and host family (Brampton Caledon Community Living)",
        "short_name": "BCCL Community Living Supports",
        "plain_language_summary": (
            "Where an adult with a developmental disability actually lives, in Brampton and Caledon: "
            "group living, supported independent living, or a host family. Like all funded residential "
            "supports in Ontario this runs through Developmental Services Ontario — the application is "
            "made at DSO Central West and vacancies are matched from there, not by calling the agency."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton|Caledon",
        "administering_tier": "city",
        "administering_body": "Brampton Caledon Community Living",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "prog_dso", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Verbatim: 'provides services to adults across Brampton and Caledon, in various support "
            "models such as: Group Living, Supported Independent Living (SIL), Host Family.' Adult "
            "developmental-services eligibility through DSO Central West is the gate."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "MCCSS-funded; residents contribute toward room and board out of ODSP. Rates not published by BCCL.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://bramptoncaledoncl.ca/community-living-supports-a/",
        "amount_url": "", "eligibility_url": "https://bramptoncaledoncl.ca/community-living-supports-a/",
        "apply_url": "https://www.dsocwr.ca/",
        "contact_url": "https://bramptoncaledoncl.ca/find-support/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ URL: the path is /community-living-supports-a/ — the /en/support-services/… path used "
            "by earlier records is a 404, and the /en/ prefix does not exist on this site. "
            "BCCL 905-453-8841 · Caledon 905-857-9691 · DSO Central West 1-888-941-1121. BCCL is also "
            "a delivery partner in Kerry's Place's SAIL supportive housing (prog_kerrys_sail) and in "
            "the PBS Foundations Program (prog_pbs_foundations) — three residential/day doors, one "
            "agency, and no index links them."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ───────── KERRY'S PLACE AUTISM SERVICES — the Peel queue. 98 products enumerated from the
    # provider's own catalogue on 2026-08-20, 46 tagged `peel`. THE STRUCTURAL FINDING, and it is
    # the headline for a family: this is largely a PAID catalogue. The eight free programmes are
    # without exception the MCCSS/DSO-funded ones; the social, safety and relational-skills groups
    # cost $220-$2,000. Passport funding is the bridge between those two facts.
    # These ten are verified to the full six-test bar. The other 36 ship as ONE enumeration on the
    # provider row (loc_kerrys_place) — a catalogue we can quote, not 36 verified rows.
    # ⚠ Each row's `Regions` field names several regions; serves_municipalities is Peel-only
    # because a program row files into exactly one service area. The wider list is in notes.
    # ⚠ Sessions are booked through the Kerry's Place intake team and then My Community Hub;
    # a published product record is not proof a cohort is running. Route through intake.
    {
        "program_id": "prog_kerrys_peers_young_adults",
        "name": "PEERS® for Young Adults — Kerry's Place Autism Services",
        "short_name": "Kerry's Place PEERS (young adults)",
        "plain_language_summary": (
            "A 16-week evidence-based group for autistic adults aged 18 to 35 on the social skills "
            "behind making and keeping friendships — and dating relationships, which almost nothing "
            "else in Peel teaches. Parents or caregivers attend parallel 'social coach' sessions. It "
            "costs $2,000, it is overseen by a Registered Behaviour Analyst, and Passport funding is "
            "the usual way adults pay for something like this — ask intake whether it can be applied."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region", "administering_body": "Kerry's Place Autism Services",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "35", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "Verbatim: 'a group program for Autistic adults ages 18 – 35 who want to learn and practice "
            "the social skills connected with developing and maintaining both friendships and dating "
            "relationships.' ⚠ CORRECTION: the register recorded '18+' with no ceiling. The published "
            "band is 18-35 — a 42-year-old sent here on our say-so is outside it."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Cost $2,000 (confirmed on the live page 2026-08-20). 16 weeks, 1.5 hours a week, in person and virtual. Whether Passport or OAP may be applied is not published — ask intake.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://kerrysplace.org/product/peers-for-young-adults/",
        "amount_url": "https://kerrysplace.org/product/peers-for-young-adults/",
        "eligibility_url": "https://kerrysplace.org/product/peers-for-young-adults/",
        "apply_url": "https://kerrysplace.org/product/peers-for-young-adults/",
        "contact_url": "https://kerrysplace.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "1-833-77-KERRY / 1-833-775-3779 · info@kerrysplace.org · Brampton office 178 John St "
            "Suite 300, Brampton L6W 2A4, 905-457-8711. Regions published: Dufferin, Halton, Peel, "
            "Simcoe, Toronto, Waterloo, Wellington, York. 'This group program is overseen by a "
            "Registered Behaviour Analyst registered under the College of Psychologists and Behaviour "
            "Analysts of Ontario.' Includes parallel social-coach sessions for parents/caregivers. "
            "Record last modified 2026-08-04."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_kerrys_peers_adolescents",
        "name": "PEERS® for Adolescents — Kerry's Place Autism Services",
        "short_name": "Kerry's Place PEERS (adolescents)",
        "plain_language_summary": (
            "The teen version of PEERS: a 14-week group for autistic 13-to-17-year-olds on making and "
            "keeping friendships, with parent and caregiver education sessions alongside. It is "
            "friendship only — there is no dating module at this age band, unlike the 18-35 programme. "
            "Cost $1,325."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region", "administering_body": "Kerry's Place Autism Services",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "13", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "Verbatim: 'PEERS® is a group social intervention program for Autistic teens ages 13 – 17 "
            "who want to learn and practice the social skills connected with developing and maintaining "
            "friendships.' Additional information: 'ASD diagnosis'."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Cost $1,325. 14 weeks, 1.5 hours a week, in person and virtual.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://kerrysplace.org/product/peers-for-adolescents/",
        "amount_url": "https://kerrysplace.org/product/peers-for-adolescents/",
        "eligibility_url": "https://kerrysplace.org/product/peers-for-adolescents/",
        "apply_url": "https://kerrysplace.org/product/peers-for-adolescents/",
        "contact_url": "https://kerrysplace.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "1-833-775-3779 · info@kerrysplace.org · Brampton office 178 John St Suite 300. Regions: "
            "Dufferin, Halton, Peel, Simcoe, Toronto, Waterloo, Wellington, York. Overseen by a "
            "Kerry's Place Behaviour Analyst; includes parent/caregiver education sessions. Record "
            "modified 2026-04-06."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_kerrys_my_safe_life",
        "name": "My Safe Life — Kerry's Place Autism Services with SophiaSafety",
        "short_name": "Kerry's Place My Safe Life",
        "plain_language_summary": (
            "A 10-week group for autistic children aged 5 to 9 on staying safe online and offline — "
            "home safety, people safety, online safety, travel and fire safety, injury prevention, and "
            "telling an emergency from a non-emergency. It is the earliest entry point in this strand. "
            "⚠ It costs $260; it has been described elsewhere as free and it is not."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region", "administering_body": "Kerry's Place Autism Services, with SophiaSafety",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "5", "age_max": "9", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "Verbatim: 'This group program is for Autistic children ages 5-9 who want to learn the "
            "facts about staying safe online and offline.' Additional information: 'ASD diagnosis'. "
            "⚠ 'People safety' is the abuse-prevention-adjacent content; do not describe this as "
            "sexuality education."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Cost $260. 2 hours a week for 10 weeks, in person.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://kerrysplace.org/product/my-safe-life/",
        "amount_url": "https://kerrysplace.org/product/my-safe-life/",
        "eligibility_url": "https://kerrysplace.org/product/my-safe-life/",
        "apply_url": "https://kerrysplace.org/product/my-safe-life/",
        "contact_url": "https://kerrysplace.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "1-833-775-3779 · info@kerrysplace.org. Regions: Durham, Halton, Peel, Toronto, Wellington. "
            "Record modified 2026-01-15. ⚠ PRICE CORRECTION, both sides: an internal file described "
            "'four free OAP Foundational Family Service workshops' covering this, Home Safety, Online "
            "Safety and Life Skills; the provider's own product pages price them at $260, $260, $220 "
            "and $220 — $960 in total. Telling a caregiver a $260 programme is free is a worse failure "
            "than not knowing about it."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_kerrys_home_safety",
        "name": "Home Safety — Kerry's Place Autism Services with SophiaSafety",
        "short_name": "Kerry's Place Home Safety",
        "plain_language_summary": (
            "A 10-week group for autistic youth aged 10 to 14 building the independence to be safe at "
            "home and out: street smarts, people safety, community and online safety, fire safety, "
            "accident prevention and first aid, weather, and emergencies versus non-emergencies. Every "
            "participant gets the Home Alone Safety manual and a certificate. Cost $260."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region", "administering_body": "Kerry's Place Autism Services, with SophiaSafety",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "10", "age_max": "14", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "Verbatim: 'This group program is for Autistic youth and teens ages 10-14 who want to grow "
            "their independence and safety.' Additional information: 'ASD diagnosis'."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Cost $260. 2 hours a week for 10 weeks, in person. 'All participants will get the Home Alone Safety manual and earn a certificate of completion.'",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://kerrysplace.org/product/home-safety/",
        "amount_url": "https://kerrysplace.org/product/home-safety/",
        "eligibility_url": "https://kerrysplace.org/product/home-safety/",
        "apply_url": "https://kerrysplace.org/product/home-safety/",
        "contact_url": "https://kerrysplace.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": "1-833-775-3779. Regions: Durham, Halton, Peel, Toronto, Wellington. Record modified 2026-01-15. Priced, not free — see prog_kerrys_my_safe_life for the correction.",
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_kerrys_supporting_the_self",
        "name": "Supporting the Self: A Self-Advocacy Group — Kerry's Place Autism Services",
        "short_name": "Kerry's Place Supporting the Self",
        "plain_language_summary": (
            "A 10-week group for autistic children aged 8 to 12 that builds self-knowledge and "
            "self-advocacy, and ends with a personal profile the child can use to explain their own "
            "needs at school, in activities and in the community. That profile is a genuinely useful "
            "artefact to have before an IEP meeting. Cost $220."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region", "administering_body": "Kerry's Place Autism Services",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "8", "age_max": "12", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "Verbatim: 'designed to enhance self-knowledge and develop self-advocacy skills in Autistic "
            "youth and teens ages 8-12'; 'ASD Diagnosis required'. ⚠ The provider's `age` taxonomy "
            "currently reads 8-14 while the visible page says 8-12 — carry 8-12."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Cost $220. 2 hours a week for 10 weeks, in person.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://kerrysplace.org/product/supporting-the-self-a-self-advocacy-group/",
        "amount_url": "https://kerrysplace.org/product/supporting-the-self-a-self-advocacy-group/",
        "eligibility_url": "https://kerrysplace.org/product/supporting-the-self-a-self-advocacy-group/",
        "apply_url": "https://kerrysplace.org/product/supporting-the-self-a-self-advocacy-group/",
        "contact_url": "https://kerrysplace.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": "1-833-775-3779. Regions: Durham, Halton, Peel, Toronto, Wellington. Record modified 2026-01-13. Ends with 'a personal profile that they can use to advocate for their needs at school, recreational activities, and in the community.'",
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_kerrys_life_skills",
        "name": "Life Skills — Kerry's Place with Brampton Caledon Community Living and the Town of Caledon",
        "short_name": "Kerry's Place Life Skills (Peel)",
        "plain_language_summary": (
            "A 10-week recreation-and-respite group for autistic youth aged 12 to 17, and the only "
            "Kerry's Place programme run for Peel alone. Delivered in Caledon by three organisations "
            "together — Kerry's Place, Brampton Caledon Community Living and the Town of Caledon — it "
            "practises real-world skills in the community: grocery shopping, cooking, using the "
            "library, and meeting the local police and OPP. Cost $220."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Kerry's Place Autism Services with Brampton Caledon Community Living and the Town of Caledon",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "12", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "Verbatim: 'This 10-week recreation and respite group supports autistic youth and teens "
            "ages 12–17 through engaging activities within the community focused on independence and "
            "social connection.' Who is this for: 'Autistic Children/Youth 12-17'."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Cost $220. 2 hours a week for 10 weeks.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://kerrysplace.org/product/life-skills/",
        "amount_url": "https://kerrysplace.org/product/life-skills/",
        "eligibility_url": "https://kerrysplace.org/product/life-skills/",
        "apply_url": "https://kerrysplace.org/product/life-skills/",
        "contact_url": "https://kerrysplace.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "1-833-775-3779. ⚠ 'Regions: Peel' — the ONLY single-region tag among the 46 Peel-tagged "
            "Kerry's Place products. Content, verbatim: 'Participants will practice real-world skills "
            "and strengthen friendships by taking part in community outings, such as grocery shopping, "
            "cooking in a kitchen space, visiting the library, and meeting with local Police/OPP and "
            "other community resources… build confidence in daily living routines, money management, "
            "personal safety, community awareness, and social interaction.' Delivered 'in partnership "
            "between Kerry's Place Autism Services, Brampton Caledon Community Living, and Town of "
            "Caledon.' Record modified 2026-02-25. ⚠ Its own topic terms are Recreation, "
            "Recreation/Respite Groups and Respite — describe it as a recreation-and-respite group "
            "that includes personal safety, NOT as a safety programme."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_kerrys_sail",
        "name": "Supporting Adults in Independent Living (SAIL) — Kerry's Place, BCCL and SHIP",
        "short_name": "Kerry's Place SAIL (Brampton)",
        "plain_language_summary": (
            "Supportive housing in Brampton for autistic people aged 16 and over who ALSO have a "
            "mental health diagnosis — the dual-diagnosis population that usually falls between the "
            "developmental and mental-health systems. It is free, it is delivered jointly by Kerry's "
            "Place, Brampton Caledon Community Living and SHIP, and referrals go through Developmental "
            "Services Ontario. Note the age floor: 16, not the usual 18."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Kerry's Place Autism Services with Brampton-Caledon Community Living and Services and Housing In the Province (SHIP)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "16", "age_max": "", "gateway_program_id": "prog_dso", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism|mental_health",
        "diagnosis_gate_notes": (
            "Verbatim: 'community-based, client-centred program offers supportive housing for Autistic "
            "persons with dual diagnoses based in Brampton. Eligible recipients must be aged 16+ with a "
            "mental health and Autism diagnosis. This service is offered in partnership between Kerry's "
            "Place, Brampton-Caledon Community Living, and Services and Housing in the Province "
            "(SHIP)… referrals for this program must go through Developmental Services Ontario (DSO).' "
            "BOTH diagnoses are required, and the age floor of 16 is below the usual adult-services "
            "line — a rare and useful exception."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "FREE — one of the eight free programmes in Kerry's Place's Peel catalogue, and like all of them it is the DSO/MCCSS-funded kind. Up to 10 hours a week of support.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://kerrysplace.org/product/supporting-adults-in-independent-living-sail/",
        "amount_url": "", "eligibility_url": "https://kerrysplace.org/product/supporting-adults-in-independent-living-sail/",
        "apply_url": "https://www.dsocwr.ca/",
        "contact_url": "https://kerrysplace.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "1-833-775-3779 · DSO Central West 1-888-941-1121 · SHIP 905-795-8742. Record modified "
            "2025-05-29. THE CONNECTIVE ROW: it links three bodies Layer 1 already carries or is "
            "building — Kerry's Place, Brampton Caledon Community Living, and SHIP (which also runs "
            "the Short Stay Crisis Support Program and the CHO stream at Oliver House). Dual diagnosis "
            "is the population Peel routes worst, and this is physically in Brampton."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_kerrys_childrens_respite_flexible_funding",
        "name": "Children's Respite Flexible Funding — Kerry's Place Autism Services",
        "short_name": "Kerry's Place Children's Respite Flexible Funding",
        "plain_language_summary": (
            "This one is money, not a service: MCCSS funding that families in Peel can apply for to "
            "buy respite in their own community, for a child 17 or under. You can apply ONCE A YEAR, "
            "and Kerry's Place says plainly that there is no guarantee the funding will exist in "
            "future years — so if you are eligible, apply in the window rather than waiting for a "
            "better moment."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region", "administering_body": "Kerry's Place Autism Services (MCCSS-funded)",
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism|developmental_disability",
        "diagnosis_gate_notes": (
            "Verbatim: 'for families living In York Region, Simcoe County, Durham Region, Peel, "
            "Dufferin, Wellington, And Haliburton, Kawartha & Pine Ridge (HKPR)… from the Ministry of "
            "Children, Community and Social Services to serve as an enhancement for families to access "
            "respite services in their community. Families can only apply for these funds once a year "
            "and there is no guarantee of the availability of these funds in future years.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Amount not published — it IS the money, allocated per family. One application per year, "
            "and the no-guarantee sentence above is the provider's own. Ask intake when the current "
            "window opens."),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://kerrysplace.org/product/childrens-respite-flexible-funding/",
        "amount_url": "", "eligibility_url": "https://kerrysplace.org/product/childrens-respite-flexible-funding/",
        "apply_url": "https://kerrysplace.org/product/childrens-respite-flexible-funding/",
        "contact_url": "https://kerrysplace.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "1-833-775-3779 · info@kerrysplace.org. Record modified 2026-05-07. A cash respite benefit "
            "for Peel that no sweep surfaced and no index carries. Stack-check it against SSAH (which "
            "also funds respite to 18) and Passport (18+) before advising — see prog_ssah and the "
            "Peel Respite Services registry for who you can spend it on."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "One application per year; future-year availability not guaranteed.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_kerrys_childrens_respite_house",
        "name": "Children's Respite House Program — Kerry's Place Autism Services",
        "short_name": "Kerry's Place children's respite houses",
        "plain_language_summary": (
            "Out-of-home overnight respite for autistic children and youth 17 and under, in respite "
            "houses including one in the Brampton-Peel area. The user fee is $75 for a stay of up to "
            "eight hours and $150 for longer."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region", "administering_body": "Kerry's Place Autism Services",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "Verbatim: 'out-of-home respite services and supports out of three respite houses located "
            "in Mono-Dufferin Region and the Brampton-Peel Region… supports Autistic children and youth "
            "ages 17 and younger.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "User fee $75 for stays up to 8 hours, $150 for stays over 8 hours.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://kerrysplace.org/product/childrens-respite-house-program/",
        "amount_url": "https://kerrysplace.org/product/childrens-respite-house-program/",
        "eligibility_url": "https://kerrysplace.org/product/childrens-respite-house-program/",
        "apply_url": "https://kerrysplace.org/product/childrens-respite-house-program/",
        "contact_url": "https://kerrysplace.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "1-833-775-3779. Record modified 2025-07-29. Peel's out-of-home children's respite options "
            "are now four and they do not overlap: this one (autism, to 17, $75/$150), ErinoakKids "
            "(complex medical or behavioural, to 25, $340/$720 a weekend), BCCL's The Zone (autism, "
            "9-17, evenings, Brampton/Caledon) and PBS's therapeutic respite (DD, 2-17, limited "
            "places). Kerry's Place also runs an ADULT respite house (Elliott, 18+, same $75/$150)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ───────── MONEY: the municipal subsidies. Peel's municipal tier is three different
    # countries and a single answer per topic would be wrong in two of the three.
    {
        "program_id": "prog_mississauga_stormwater_subsidy",
        "name": "Stormwater Charge Subsidy — City of Mississauga",
        "short_name": "Mississauga stormwater subsidy",
        "plain_language_summary": (
            "If you qualify for Mississauga's low-income property tax rebate — which for a person with "
            "a disability means being on ODSP — you AUTOMATICALLY qualify for the stormwater charge "
            "subsidy too. There is no second application. For a single-family home it covers 100% of "
            "the annual stormwater charge, credited to your Region of Peel water bill, backdated to "
            "January 1 of the approved year, with up to a three-month lag. ⚠ For a condominium unit it "
            "works differently: your share is the whole property's charge divided by the number of "
            "units, and if that comes to less than $5.00 a year you get nothing at all — and no one "
            "tells you."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga",
        "administering_tier": "city", "administering_body": "City of Mississauga — Taxes",
        "program_type": "reimbursement_funding", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "prog_peel_property_tax_rebate_pwd", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "gis_odsp_or_city_program_enrolment",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Inherited from the tax rebate. Verbatim from the City's stormwater page: 'Low-income "
            "seniors and persons with disabilities may be eligible for a subsidy to help pay their "
            "stormwater charge. If you qualify for tax assistance for residents, you'll automatically "
            "qualify for a stormwater charge subsidy. A separate application is not necessary.' Policy "
            "04-14-02, verbatim: 'applicants in receipt of the Property Tax Rebate will automatically "
            "qualify for the Stormwater Charge Subsidy.' The disability route into the rebate is ODSP "
            "receipt, with no age floor."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Policy 04-14-02, verbatim: '100% of the annual stormwater charge on the eligible portion "
            "of properties identified in this policy, with the exception of Condominium Units. For "
            "Condominium Units, the Stormwater Charge Subsidy will be equal to the total stormwater "
            "charge for the entire property divided by the number of individual Condominiums' — and "
            "'For Condominium Units, no subsidy will be provided where the amount is less than $5.00 "
            "annually.'"),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "City of Mississauga Corporate Policy 04-14-02, under Stormwater Fees and Charges By-law 0295-2020",
        "overview_url": "https://www.mississauga.ca/services-and-programs/home-and-yard/stormwater/stormwater-charge/",
        "amount_url": "https://www.mississauga.ca/services-and-programs/home-and-yard/stormwater/stormwater-charge/",
        "eligibility_url": "https://www.mississauga.ca/services-and-programs/property-taxes/apply-for-a-tax-rebate/tax-rebate-for-residents-with-low-income/",
        "apply_url": "https://www.mississauga.ca/services-and-programs/property-taxes/apply-for-a-tax-rebate/tax-rebate-for-residents-with-low-income/",
        "contact_url": "https://www.mississauga.ca/services-and-programs/home-and-yard/stormwater/stormwater-charge/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "311 / 905-615-4311 · tax@mississauga.ca · stormwater@mississauga.ca · 300 City Centre "
            "Drive Floor 11, Mississauga L5B 3C1. FOUR MECHANICS NOBODY CARRIED, all verbatim from "
            "policy 04-14-02: delivery differs by property type — 'If you own a single-family home, the "
            "subsidy amount will be credited to your Region of Peel water bill. If you own a "
            "condominium, the City will mail you a cheque'; a lag — 'There is a delay of up to three "
            "months between the approval of the Property Tax Rebate application and the Stormwater "
            "Charge Subsidy being applied to the Water Bill'; it backdates — 'If the application is "
            "approved for 2020, the subsidy will be backdated to January 1st 2020'; and it cancels "
            "automatically when the owner is no longer in receipt of the Property Tax Rebate. "
            "⚠ URL FIX: the /property-taxes/stormwater-charge/stormwater-charge-subsidy/ path is a 404; "
            "the live page is under /home-and-yard/. The automatic link is stated on TWO City pages "
            "today — the earlier record sourced it to a healthline and doubted the City said it. It "
            "does."),
        "action_url": "", "appeal_window": "", "retroactive_window": "Backdated to January 1 of the approved year.",
        "alt_action_urls": "", "funding_period_rules": "Runs with the tax rebate; cancels when the rebate does.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_caledon_omap",
        "name": "Outdoor Maintenance Assistance Program (OMAP) — Town of Caledon",
        "short_name": "Caledon OMAP",
        "plain_language_summary": (
            "Caledon pays up to $500 a calendar year toward outdoor maintenance — including snow — for "
            "a person under 65 on ODSP, or someone 65+ receiving the Guaranteed Income Supplement, or "
            "anyone 75 or over. You apply through the Town's Financial Assistance Programs form, and "
            "you must re-apply with all your documents every year. Two things to plan for. The Town "
            "says the fund is limited and the programme is oversubscribed, so apply as early in the "
            "year as you can rather than waiting for the first snow — although the Town publishes no "
            "first-come rule, so ask 311 what the fund state actually is. And you cannot combine it "
            "with the Windrow Removal Assistance Program; you have to pick one."),
        "jurisdiction": "local_on", "serves_municipalities": "Caledon",
        "administering_tier": "city", "administering_body": "Town of Caledon — Finance",
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "gis_odsp_or_city_program_enrolment",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Three parallel routes, verbatim: 'Be 65 years of age or older by the date of the "
            "application and receiving the Guaranteed Income Supplement (GIS); OR be a low-income "
            "person with a disability (under 65) and receiving support from the Ontario Disability "
            "Support Program (ODSP), OR be 75 years or older by the date of application (with proof of "
            "age and residency).' TWO EXCLUSIONS, verbatim: 'You must be responsible for property "
            "maintenance, and the property cannot be a condominium, apartment, or similar dwelling "
            "where outdoor maintenance is managed by a property management company or condominium "
            "corporation' and 'Confirm that no abled-bodied persons under the age of 65 capable of "
            "maintaining the property reside at the address of the application' ('abled-bodied' is the "
            "Town's own typo, reproduced not corrected)."),
        "typical_annual_value_low": "500", "typical_annual_value_high": "500",
        "typical_annual_value_notes": "Verbatim: 'Qualified residents will receive a maximum grant of $500 per calendar year (January to December).'",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.caledon.ca/en/government/accessibility.aspx",
        "amount_url": "", "eligibility_url": "https://www.caledon.ca/en/government/accessibility.aspx",
        "apply_url": "https://www.caledon.ca/en/town-services/assistance-for-seniors-and-persons-with-disabilities.aspx",
        "contact_url": "https://www.caledon.ca/en/town-services/assistance-for-seniors-and-persons-with-disabilities.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "311 inside Caledon · 905-584-2272 x. 7750 from outside · info@caledon.ca. The only Town "
            "web surface for this programme is the Financial Assistance Programs form wizard "
            "(forms.caledon.ca) — checked 2026-08-20, caledon.ca/sitemap.xml contains NO URL matching "
            "'outdoor-maintenance', 'snow-removal-assistance', 'windrow' or 'road-sign'. "
            "TWO FORMER NAMES, both on the same page and both worth carrying because stored references "
            "and the legacy PDF use the first: 'formerly the Snow Removal Financial Assistance Program' "
            "and 'formerly the Snow Removal Assistance program'. "
            "ANNUAL RE-DOCUMENTATION, verbatim: 'all new and returning applicants must provide all of "
            "the above documentation annually for their application to be considered.' "
            "⚠ THE FUND MECHANICS ARE NOT PUBLISHED. The Town's entire published statement on fund "
            "state, verbatim 2026-08-20: 'Thank you for your interest… We have received an overwhelming "
            "response to the program and are in the process of reviewing the applications… While our "
            "funding is limited, we continue to remain committed to supporting older adults and persons "
            "with disabilities in our community.' That supports oversubscribed, limited and still "
            "accepting. It does NOT support a first-come rule, an allocation order, a published fund "
            "balance or a mid-season cutoff — do not assert those. Ask 311: is the current year's fund "
            "still open, is it allocated first-come, can it run out before winter ends, and are late "
            "applicants waitlisted or refused. Practical guidance that IS supportable today: the grant "
            "is per calendar year and the Town is reviewing a backlog, so apply in January rather than "
            "when the snow starts. "
            "⚠ MUTUAL EXCLUSIVITY, verbatim: 'This program is not eligible to be combined with the "
            "Windrow Removal Assistance Program. Please only apply to the program that suits your needs "
            "best.' The sibling programme is unfindable — 0 sitemap URLs 2026-08-20, the obvious path "
            "404s, and the Town's snow page says only that clearing the windrow is the homeowner's "
            "responsibility. Carry the rule; ask 311 whether the Windrow programme still exists."),
        "action_url": "", "appeal_window": "", "retroactive_window": "",
        "alt_action_urls": "", "funding_period_rules": "Maximum $500 per calendar year (January-December); full documentation required annually; cannot be combined with the Windrow Removal Assistance Program.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_mississauga_outdoor_maintenance_subsidy",
        "name": "Outdoor maintenance subsidy for residents with low income — City of Mississauga",
        "short_name": "Mississauga outdoor maintenance subsidy",
        "plain_language_summary": (
            "Mississauga will reimburse yard work, tree and garden maintenance and snow removal you "
            "have already paid for, if you are on ODSP (or 65+ on GIS) and it is your primary "
            "residence. It is the only one of Peel's three outdoor-maintenance programmes that renters "
            "can use. ⚠ THE CASH-FLOW TRAP, and it is the last thing on the page: you pay out of pocket "
            "first, the deadline to claim is March 31 of the FOLLOWING year, and the cheque arrives "
            "after June 15 of the year after the claim year — so up to about 18 months. On an ODSP "
            "budget that decides whether the programme is usable at all."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga",
        "administering_tier": "city", "administering_body": "City of Mississauga — Taxes",
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "gis_odsp_or_city_program_enrolment",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Are at least 65 years old, or have a disability; Qualify as having low income; "
            "You own or rent the property, or you're married to the property owner; The property you're "
            "claiming expenses for must be your primary residence; Receive benefits under the "
            "Guaranteed Income Supplement (GIS) program or Ontario Disability Support Program (ODSP) "
            "during the year you're claiming the subsidy; Have proof of payment or a receipt for "
            "maintenance services you're claiming.' ⚠ HOUSEHOLD BAR, verbatim and harsher than "
            "Caledon's: 'Someone over the age of 16 lives at the property and can perform outdoor "
            "maintenance services at the property' disqualifies you."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Amount is NOT published. Scope, verbatim: 'yard work, tree and garden maintenance and snow removal' — year-round, not winter-only. Ask 311 / tax@mississauga.ca how it is calculated.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.mississauga.ca/services-and-programs/community-support-programs/outdoor-maintenance-subsidy-for-residents-with-low-income/",
        "amount_url": "", "eligibility_url": "https://www.mississauga.ca/services-and-programs/community-support-programs/outdoor-maintenance-subsidy-for-residents-with-low-income/",
        "apply_url": "https://www.mississauga.ca/services-and-programs/community-support-programs/outdoor-maintenance-subsidy-for-residents-with-low-income/",
        "contact_url": "https://www.mississauga.ca/services-and-programs/community-support-programs/outdoor-maintenance-subsidy-for-residents-with-low-income/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "311 / 905-615-4311 · tax@mississauga.ca. Deadline, verbatim: 'your deadline to apply is "
            "March 31 of the following year.' Payment, verbatim: 'If your application is approved, the "
            "City will mail you the subsidy cheque to the property location. The cheque will arrive "
            "after June 15 of the year following the subsidy claim year.' Also verbatim: 'The City may "
            "audit payment receipts and contact service providers to confirm details of services "
            "provided.' Keep receipts. Peel's three outdoor-maintenance programmes use THREE DIFFERENT "
            "DISABILITY TESTS — Mississauga and Caledon accept ODSP receipt; Brampton requires a "
            "permanent PHYSICAL disability. Nothing at the Region."),
        "action_url": "", "appeal_window": "", "retroactive_window": "Claim by March 31 of the following year; no earlier years accepted.",
        "alt_action_urls": "", "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_brampton_snow_removal_assistance",
        "name": "Snow Removal Financial Assistance Program — City of Brampton",
        "short_name": "Brampton snow removal assistance",
        "plain_language_summary": (
            "Brampton gives up to $300 (or $400 for a corner lot with sidewalks on two sides) toward "
            "clearing snow, for property owners and primary renters who are 65+ or have a PERMANENT "
            "PHYSICAL disability. Read that gate carefully: unlike Brampton's own recreation discount, "
            "which accepts developmental, mental-health and episodic conditions, this one is physical "
            "disability only. One application per address. The season runs on a fixed calendar — new "
            "applications closed on April 30, 2026 for the 2025/26 winter, and the City expects "
            "applications for 2026/27 to reopen in October 2026."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton",
        "administering_tier": "city", "administering_body": "City of Brampton — Public Works",
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "Verbatim: 'Be 65 years of age or older at the date of application or be an applicant with "
            "a permanent physical disability.' ⚠ 'Permanent PHYSICAL disability' excludes developmental "
            "disability, autism, mental-health disability and episodic conditions — while the same "
            "City's Accessibility Support Discount explicitly accepts all of them. Two programmes of "
            "one City with opposite definitions of disability."),
        "typical_annual_value_low": "300", "typical_annual_value_high": "400",
        "typical_annual_value_notes": (
            "Verbatim: 'Qualifying applicants can receive a grant of up to $300 for non-corner lot "
            "properties or up to $400 for corner lot properties with sidewalks on two sides of the "
            "property and where both sidewalks are not cleared by City forces.'"),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.brampton.ca/EN/residents/Roads-and-Traffic/Winter-Maintenance/Pages/Snow-Removal-Financial-Assistance.aspx",
        "amount_url": "https://www.brampton.ca/EN/residents/Roads-and-Traffic/Winter-Maintenance/Pages/Snow-Removal-Financial-Assistance.aspx",
        "eligibility_url": "https://www.brampton.ca/EN/residents/Roads-and-Traffic/Winter-Maintenance/Pages/Snow-Removal-Financial-Assistance.aspx",
        "apply_url": "https://www.brampton.ca/EN/residents/Roads-and-Traffic/Winter-Maintenance/Pages/Snow-Removal-Financial-Assistance.aspx",
        "contact_url": "https://www.brampton.ca/EN/residents/Roads-and-Traffic/Winter-Maintenance/Pages/Snow-Removal-Financial-Assistance.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "srfap@brampton.ca · fax 905-874-2599 · Public Works, 1975 Williams Parkway · Service "
            "Brampton kiosk, 2 Wellington St W. One application per municipal address; property owners "
            "and primary renters. ⚠ SEASONAL CALENDAR, quoted from the page 2026-08-20: 'Now Closed for "
            "2025/2026! The deadline for new applications was April 30, 2026' · 'we are still accepting "
            "Renewal and Reimbursement Forms for existing approved applicants for the 2025/2026 winter "
            "season… must be submitted by July 31, 2026' · 'Applications for the 2026/2027 winter "
            "season are expected to reopen in October 2026.' As of 2026-08-20 the July 31 reimbursement "
            "window has ALSO closed, so the page's 'still accepting' notice is stale by three weeks — "
            "everything is shut today and new applications are expected to open in October 2026. "
            "REFRESH TRIGGER: October 2026."),
        "action_url": "", "appeal_window": "", "retroactive_window": "",
        "alt_action_urls": "", "funding_period_rules": "Annual winter season; new applications by April 30, renewals/reimbursements by July 31, next intake expected October 2026.",
        "program_mechanics": "",
    },
    # ───────── TRANSIT AND PARKING. THE SUPPORT-PERSON CELL: there is no support-person card
    # anywhere in Peel, and none is needed. The entitlement is live on all four systems and is
    # exercised by TELLING THE DRIVER. Toronto issues a card and Halton has two; an assistant
    # generalising from either sends a Peel family hunting for an application that does not exist,
    # and they conclude the entitlement is not real. It is.
    {
        "program_id": "prog_miway_support_person_fare",
        "name": "Support person single fare — MiWay (City of Mississauga)",
        "short_name": "MiWay support person fare",
        "plain_language_summary": (
            "On MiWay, a person with a disability travelling with a support person pays ONE fare "
            "between them. There is no card, no application, no assessment and no medical proof — you "
            "tell the operator when you board. People with vision loss ride free on a CNIB card, but "
            "note the wording: the support-person rule applies to 'a CNIB card holder OR a person with "
            "a disability', so CNIB membership is one route in, not the gate."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga",
        "administering_tier": "city", "administering_body": "City of Mississauga — MiWay",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'If you're a CNIB card holder or a person with a disability travelling with a "
            "support person, you only need to pay a single fare. Tell the operator when you board the "
            "bus if you're travelling with a support person.' And the definition: 'A support person "
            "helps to provide assistance to a person with a disability, such as helping you board or "
            "exit the bus, or securing your mobility aid.' No documentation is specified."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "One fare instead of two. Fare table, verbatim: 'Support person — you only need to pay a single fare.' People with vision loss ride free with a valid CNIB card.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "Accessibility for Ontarians with Disabilities Act (AODA)",
        "overview_url": "https://www.mississauga.ca/miway-transit/travelling-with-us/accessible-services/",
        "amount_url": "https://www.mississauga.ca/miway-transit/fares/fare-prices/",
        "eligibility_url": "https://www.mississauga.ca/miway-transit/travelling-with-us/accessible-services/",
        "apply_url": "", "contact_url": "https://www.mississauga.ca/miway-transit/travelling-with-us/accessible-services/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "miwayhelps@mississauga.ca · 905-615-4636 · 311 / 905-615-4311. ⚠ VERIFIED ABSENCE OF THE "
            "ARTEFACT, with method and date: the complete MiWay subsite sitemap "
            "(wp-sitemap-posts-page-1.xml, 40 page URLs) was enumerated 2026-08-20 and grepped for "
            "'support-person', 'attendant' and 'companion' — 0 matches. The only accessibility page in "
            "the whole subsite is /travelling-with-us/accessible-services/. Both fare pages were read "
            "directly. No application, no card, no registration and no eligibility assessment exists "
            "anywhere in Peel — re-confirmed against MiWay, Brampton Transit and TransHelp. THE "
            "SENTENCE A FAMILY NEEDS: 'Peel has no support-person card. On MiWay, Brampton Transit and "
            "Züm, and TransHelp, your support person travels on your single fare — just tell the driver "
            "when you board.' Also on the same page: MiWay's Hidden Disabilities Sunflower Program "
            "(free lanyards from the Information Booth at the City Centre Transit Terminal or via "
            "miwayhelps@mississauga.ca) — no diagnosis, and the carer is named explicitly in its "
            "wording. MiWay is NOT a MagnusCards participant; Brampton Transit and TransHelp are."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_brampton_transit_support_person_fare",
        "name": "Support person free travel — Brampton Transit and Züm",
        "short_name": "Brampton Transit support person fare",
        "plain_language_summary": (
            "On Brampton Transit and Züm a support person accompanying a passenger with a disability "
            "travels FREE — not a shared fare, free. It is in the City's own fee by-law, which is why "
            "it is reliable even though the customer-facing fares page never mentions it. There is "
            "nothing to apply for and no card, though operators may ask for identification at their "
            "discretion. Free apps called MagnusCards give step-by-step guides to riding, transferring, "
            "paying and using an accessibility device."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton",
        "administering_tier": "city", "administering_body": "City of Brampton — Brampton Transit",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Customer page, verbatim: 'A support person accompanying a passenger with a disability "
            "travels for free' and, in the boarding procedure, 'Passengers are required to board "
            "independently or have their Support Person assist them.' User Fee By-law schedule, "
            "verbatim: 'Support Person (with a fare paying passenger) Free Free As per Accessibility "
            "for Ontarians with Disabilities Act (AODA)'. Unsettled and worth saying: 'Riders may be "
            "asked to present identification at the Operators discretion.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free for the support person. Adult cash $4.75 and PRESTO e-purse $3.55 from the 2026-02-09 increase (the $3.55 figure is in the by-law only — the customer fares page does not publish it).",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "City of Brampton User Fee By-law (Q1 2026 fee schedule); AODA",
        "overview_url": "https://www.brampton.ca/EN/residents/transit/Accessible-Service/Pages/accessible-service.aspx",
        "amount_url": "https://www.brampton.ca/EN/residents/transit/Fares/Pages/TransitFares.aspx",
        "eligibility_url": "https://www.brampton.ca/EN/residents/transit/Accessible-Service/Pages/accessible-service.aspx",
        "apply_url": "", "contact_url": "https://www.brampton.ca/EN/residents/transit/Accessible-Service/Pages/accessible-service.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Brampton Transit Customer Service 905-874-2999 · 311 / 905-874-2000. ⚠ THE FARES PAGE "
            "NEVER MENTIONS SUPPORT PERSONS — 0 occurrences, checked 2026-08-20; the by-law is the only "
            "source. And the omission looks deliberate: adjacent free-fare lines name their documents "
            "('Person with Vision Loss (with CNIB Card)', 'Pre-Schooler (age 5 & under, with a fare "
            "paying passenger)') and the support-person line names none. There is nothing to apply "
            "for. ⚠ The path /EN/residents/transit/Pages/Accessibility.aspx is a 404. MagnusCards "
            "(free app, Magnusmode) publishes seven Brampton Transit decks — Fares and PRESTO, Planning "
            "Your Trip, How to Ride the Bus, How to Transfer Buses, Riding the Bus with Your "
            "Accessibility Device, Riding Safely, Staying Up To Date — described as 'designed for those "
            "with autism or other cognitive special needs'. ⚠ CALEDON has no municipal conventional "
            "transit; the Region's own page routes Caledon residents to Caledon Community Services."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_mississauga_city_accessible_parking_permit",
        "name": "City-issued accessible parking permit — City of Mississauga",
        "short_name": "Mississauga city accessible parking permit",
        "plain_language_summary": (
            "If you already hold a provincial accessible parking permit and you cannot get into your "
            "own home because of driveway restrictions, Mississauga will issue a City permit for an "
            "on-street space. The gate is a property condition, not a new medical test — there is no "
            "second assessment. The City inspects your property before issuing, and the permit lasts a "
            "year; call 311 to extend. ⚠ Mississauga is the only Peel municipality that issues its own "
            "permit: Brampton explicitly does not, and Caledon is handled centrally."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga",
        "administering_tier": "city", "administering_body": "City of Mississauga — Parking Enforcement",
        "program_type": "legal_mechanism", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "prog_accessible_parking_permit", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'If you have a provincial accessible parking permit and you're unable to access "
            "your home due to driveway restrictions, you can apply for a City-issued accessible parking "
            "permit.' The provincial permit is a prerequisite; the additional gate is a property "
            "condition."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No fee is stated on the page. Do not assert it is free or that it is paid.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.mississauga.ca/services-and-programs/transportation-and-streets/parking/apply-for-a-city-issued-accessible-parking-permit/",
        "amount_url": "", "eligibility_url": "https://www.mississauga.ca/services-and-programs/transportation-and-streets/parking/apply-for-a-city-issued-accessible-parking-permit/",
        "apply_url": "https://www.mississauga.ca/services-and-programs/transportation-and-streets/parking/apply-for-a-city-issued-accessible-parking-permit/",
        "contact_url": "https://www.mississauga.ca/services-and-programs/transportation-and-streets/parking/apply-for-a-city-issued-accessible-parking-permit/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "enforcement.parking@mississauga.ca · 311 / 905-615-4311 · Parking Enforcement, 950 "
            "Burnhamthorpe Road West, Mississauga L5C 3B4 (moved there effective April 6). Verbatim: "
            "'Once we have received your application we'll need to inspect your property before issuing "
            "the permit' and 'Your permit lasts for one year. To request an extension please call 311.' "
            "⚠ THE THREE-WAY MUNICIPAL SPLIT, and all three differ. BRAMPTON DOES NOT ISSUE PERMITS — "
            "its own words: 'Accessible Parking Permits are issued free of charge to qualified "
            "individuals. The City of Brampton does not issue these permits, the Province of Ontario "
            "assumes this responsibility.' What Brampton has instead is a PRIVILEGE SET for provincial "
            "permit holders: free metered on-street parking during regular hours; on-street parking "
            "between 2am and 6am for a maximum of three hours, driver-side tires to the curb; and "
            "parking in 'no parking' zones but NOT fire routes, no-stopping zones or boulevards. Carry "
            "the overnight allowance with its caveat — the same page says posted restrictions "
            "(including overnight ones) override, and three hours is not permission to leave a vehicle "
            "overnight. Enforcement: Traffic By-Law 93-93, maximum fine $5,000, 905-458-3424. CALEDON "
            "is administered centrally. Do not author a Brampton issuance row."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "One-year permit; extension by calling 311.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_food_bank_2_home",
        "name": "Food Bank 2 Home — Food Banks Mississauga",
        "short_name": "Food Bank 2 Home",
        "plain_language_summary": (
            "Monthly grocery delivery to the door for Mississauga residents who cannot get to a food "
            "bank themselves — homebound with mobility restrictions, or living with a physical "
            "disability or a short- or long-term illness — and who have no one in the household who "
            "could go for them. Volunteers leave the food on the doorstep. ⚠ ONE REQUIREMENT CATCHES "
            "PEOPLE OUT: you must be able to provide medical documentation supporting the criteria, so "
            "this is a documented application rather than a phone-and-go service. Mississauga only — "
            "not Brampton, not Caledon."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga",
        "administering_tier": "city", "administering_body": "Food Banks Mississauga",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "All four criteria, verbatim: 'A homebound individual with mobility restrictions' · 'A "
            "person with a physical disability or short/long-term illness' · 'Does not live with a "
            "household member able to visit a food bank on their behalf' · 'Can provide medical "
            "documentation supporting above eligibility criteria'. The fourth is load-bearing and is "
            "missing from most write-ups of this programme."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free; no fee is stated anywhere on the page. No waitlist or capacity notice published.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.foodbanksmississauga.ca/get-support/food-bank-2-home/",
        "amount_url": "", "eligibility_url": "https://www.foodbanksmississauga.ca/get-support/food-bank-2-home/",
        "apply_url": "https://www.foodbanksmississauga.ca/get-support/food-bank-2-home/",
        "contact_url": "https://www.foodbanksmississauga.ca/get-support/food-bank-2-home/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-270-5589 · foodbank2home@foodbanksmississauga.ca; apply by the contact form on the "
            "page or by email. Verbatim: 'Each month, volunteer drivers will make a delivery to your "
            "home' and 'Volunteers will drop off your food on your doorstep and will not enter your "
            "home.' Site refreshed 2026-08-17; the programme has a live order-confirmation flow, not "
            "just a brochure page. CHANNEL: the page 403s to curl and serves cleanly to WebFetch. "
            "⚠ WHY THIS ROW EXISTS: a bounded 'no disability-gated food support in Peel' absence "
            "explicitly named and checked Food Banks Mississauga and missed this programme. Treat that "
            "absence as void. Sai Dham Food Bank's own site also carries a first-party, age-uncapped "
            "physical-disability gate ('All individuals with physical disabilities, regardless of "
            "age'), GTHA-wide including Peel, 437-988-4422 — a second refutation, carried here as a "
            "routing fact rather than a row."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ───────── MUNICIPAL RECREATION AND INCLUSION. The defining difference between two
    # neighbouring cities: Brampton STAFFS inclusion at 2:1 inside ordinary programmes, while
    # Mississauga mostly asks the family to supply the support person.
    {
        "program_id": "prog_mississauga_adapted_programs",
        "name": "Adapted recreation programs — City of Mississauga",
        "short_name": "Mississauga adapted programs",
        "plain_language_summary": (
            "Mississauga runs seven adapted recreation programmes: adult multi-sport, adapted ice "
            "skating, Adapted Swim for Life (including a preschool stream the City's own page does not "
            "name), Adapted Fine Arts, Children in Motion, the Snoezelen Pool and Sensory Friendly "
            "Swim. Snoezelen and Sensory Friendly Swim need no diagnosis at all. ⚠ THE THING TO PLAN "
            "FOR: five of the seven put the support person on the family, and three make it a hard "
            "condition — for adapted skating your support person must be able to skate and go on the "
            "ice with the participant; for Swim for Life they must go INTO THE WATER; for the "
            "Snoezelen Pool they must be at least 14 and in the water too. A support person you bring "
            "yourself is always free."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga",
        "administering_tier": "city", "administering_body": "City of Mississauga — Recreation",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "3", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "All seven hooks, verbatim: adult multi-sport 'for adults with a learning, intellectual or "
            "physical disability' (and 'participants must be older than 18 years old', which is "
            "narrower than 18+) · adapted ice skating 'designed for individuals with disabilities' · "
            "Adapted Swim for Life 'an adapted swimming program for swimmers with disabilities' · "
            "Adapted Fine Arts 'for participants from ages 13 to 18 with a learning, intellectual or "
            "physical disability' (⚠ the live catalogue says 13-17: 'Age at least 13 yrs but less than "
            "18 yrs' — a 17-year-old turning 18 mid-session is out; take the catalogue, it is the "
            "system you register in) · Children in Motion 'an adapted program for participants with a "
            "learning, intellectual or physical disability' · Snoezelen Pool 'perfect for individuals "
            "with disabilities, ASD, dementia, or acquired brain injuries — no diagnosis required' · "
            "Sensory Friendly Swim 'designed to support individuals with Autism Spectrum Disorder, "
            "Sensory Processing Disorder, or medical needs. No diagnosis required.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Session fees are NOT published — the City's catalogue shows a 'View fee details' link "
            "rather than a value. Payment term published as 'Fall 50% now+50% Oct 5'. ActiveAssist "
            "credit can be applied. Ask Recreation Support, 905-615-3200 ext. 8147."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.mississauga.ca/recreation-and-sports/home/adapted-programs/",
        "amount_url": "", "eligibility_url": "https://www.mississauga.ca/recreation-and-sports/home/adapted-programs/",
        "apply_url": "https://www.mississauga.ca/recreation-and-sports/home/adapted-programs/",
        "contact_url": "https://www.mississauga.ca/recreation-and-sports/home/adapted-programs/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-615-3200 ext. 8147 · recreation.support@mississauga.ca. GOVERNING RULE, verbatim: "
            "'Participants in all recreation programs may bring their own support person at no "
            "additional cost.' Ratios: skating 1:6, Swim for Life 1:3. The four softer conditions: "
            "adult multi-sport 'The City does not offer a one-to-one ratio in this program. Caregiver "
            "support may be required'; Fine Arts and Children in Motion 'Participants may need to bring "
            "their own support persons'; Sensory Friendly Swim 'We encourage swimmers to be accompanied "
            "in the water by a caregiver where appropriate.' "
            "⚠ THE PRESCHOOL STREAM THE CITY PAGE DOES NOT NAME: 'Swim for Life Preschool A-B Adapted', "
            "'Age at least 3 yrs but less than 6 yrs', live Fall 2026 sessions at Burnhamthorpe CC and "
            "Malton CC therapeutic pools — with its own hard condition, verbatim: 'To provide the "
            "highest level of support and safety, a support person is required to accompany each "
            "participant in the water throughout the lesson.' A parent of a three-year-old reading only "
            "the City page concludes there is nothing. Also: 'Children under the age of 10 years must "
            "be dropped off/picked up from the designated program area by a parent/guardian' and, for "
            "Fine Art, 'Caregiver participation may be required to assist within the program.' "
            "SITES, corrected by enumeration 2026-08-20: adapted swim at NINE community centres (Carmen "
            "Corbasson, Burnhamthorpe, River Grove, Huron Park, Malton, Mississauga Valley, Clarkson, "
            "Churchill Meadows, Frank McKechnie); adapted skating at TWO arenas (Iceland, Erin Mills "
            "Twin); adapted fine art at the Living Arts Centre. "
            "PEEL HAS THREE MUNICIPAL SENSORY FACILITIES and Layer 1 carried none: Mississauga's "
            "Snoezelen Pool (here), Brampton's Multi-Sensory Room at Paul Palleschi Recreation Centre "
            "(inclusionprograms@brampton.ca; drop-in and rental rates unpublished) and Caledon's "
            "Snoezelen Room at CCRW in Bolton ($5.75 incl. HST per 30 minutes, booked by phone through "
            "Recreation Customer Service 905-584-2272 ext. 7327; a support person must stay with the "
            "user and complete a short orientation before the first visit)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_mississauga_recreation_support_program",
        "name": "Recreation Support Program (one-to-one camp support) — City of Mississauga",
        "short_name": "Mississauga Recreation Support Program",
        "plain_language_summary": (
            "One-to-one support so a child can attend a City of Mississauga camp — for children who "
            "have an EA at school, have a disability, have attention or behaviour challenges, need "
            "support to be safe in a group, or need extra help with personal care. It costs about $350 "
            "a week ON TOP of the camp fee. ⚠ Read the limits before you decide: facilitators are often "
            "students, they cannot administer medication, cannot help with feeding or toileting, cannot "
            "operate lifts or transfers, and can only give verbal prompts for the washroom — even "
            "though needing personal-care support is one of the reasons a child qualifies. The free "
            "alternative is to send your own support person, who can be anyone over 14 who knows your "
            "child, at no extra cost."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga",
        "administering_tier": "city", "administering_body": "City of Mississauga — Recreation",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "4", "age_max": "14", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Your child may need to attend camp with one-to-one support if they: Receive "
            "one-to-one support at school, such as help from an Educational Assistant; Have a physical, "
            "visual, hearing, development or intellectual disability; Have attention or behaviour "
            "challenges; Need support to participate safely in a group setting; Need extra support at "
            "home for personal care, such as eating or using the bathroom.' Catchment, verbatim: 'This "
            "program is only available for participants registered in City of Mississauga camps.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Verbatim: 'Although the Recreation Support Program is subsidized, the cost of registration "
            "is approximately $350 per week. This amount does not include the cost of camp.' The free "
            "alternative, verbatim: 'If your child requires support, you can have their support person "
            "attend with them at no extra cost… any individual over the age of 14, who is familiar with "
            "your child's needs and requirements.'"),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.mississauga.ca/recreation-and-sports/home/adapted-programs/",
        "amount_url": "https://www.mississauga.ca/recreation-and-sports/home/adapted-programs/",
        "eligibility_url": "https://www.mississauga.ca/recreation-and-sports/home/adapted-programs/",
        "apply_url": "https://www.mississauga.ca/recreation-and-sports/home/adapted-programs/",
        "contact_url": "https://www.mississauga.ca/recreation-and-sports/home/adapted-programs/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "recreation.support@mississauga.ca · 905-615-3200 ext. 8147. ⚠ THE PROGRAMME NO LONGER HAS "
            "ITS OWN PAGE — /recreation-and-sports/camps/recreation-support-program/ 302-redirects to "
            "the adapted-programs page, where all of its content now lives. THE CONTRADICTION THAT MUST "
            "SHIP WITH THE ROW, verbatim: facilitators 'Don't offer the same level of support as "
            "educational assistants or behaviour therapists; Can only provide verbal prompts for going "
            "to the washroom and changing; Can't assist in the operation of personal mobility devices, "
            "such as lifts, transfers and wheelchairs; Can't administer medications; Can't support "
            "personal care needs, such a feeding or toileting; Learn basic behaviour management… Do not "
            "physically stop or restrain participants' ('train' and 'such a' are the City's own "
            "truncations). EXPECTATION-SETTING, verbatim: 'Junior Camps (4.5y-6y) – 1 staff for every "
            "10 participants; Senior Camps (6y-14y) – approximately 1 staff for every 12 participants'; "
            "'Camps may have groups ranging from 20-30 campers in one program space'; and the City "
            "hires 'program staff starting at 15 years old. Many of our program staff are high school "
            "students who may have limited experience and training in behaviour management.'"),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_brampton_inclusion_integration",
        "name": "Inclusion and Integration Programs — City of Brampton",
        "short_name": "Brampton inclusion and integration",
        "plain_language_summary": (
            "Brampton is the one Peel municipality that STAFFS inclusion rather than asking the family "
            "to bring someone: its integrated programmes support participants with a disability at a "
            "2:1 ratio inside ordinary registered programmes, and it also runs a full set of "
            "disability-specific programmes across the whole age range — A.D.A.P.T. for adults 21+, "
            "Early Learning Parent and Child (4-6, explicitly for children newly diagnosed), Life "
            "Skills and Out and About (14+), Swim and Explore (6-13), a Multi-Sensory Drop-In, "
            "inclusive swim and skate drop-ins and small groups, a weekly drop-in dance for teens and "
            "adults, and inclusion camps for 6-13, 14-20 and 21+. No diagnosis list and no "
            "documentation is required — you self-declare and complete an Inclusion and Integration "
            "Participant Profile. For camp you register for the camp first, then separately for "
            "Integration Support for each week you need it."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton",
        "administering_tier": "city", "administering_body": "City of Brampton — Recreation",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Our integrated program encourages participants who have a disability to take "
            "part in registered programs with additional support at a 2:1 ratio.' No diagnosis list and "
            "no documentation requirement is published — self-declared disability plus the Inclusion "
            "and Integration Participant Profile. Camps, verbatim: 'To request additional support for "
            "your child while they take part in a City of Brampton registered camp program, you must "
            "register your child into a camp of their choice and then register for Integration Support "
            "Request. Each week of camp has an Integration Support Request registration option. One to "
            "one support is available in integration and inclusion camp settings for additional fee.' "
            "Non-residents pay a non-resident fee."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "⚠ NO PRICES SHIP HERE. An earlier record carried '$145 to $425 per week' for camps sourced "
            "to a Camp Programming FAQ page; that page is now a 404 and Camp-Information.aspx contains "
            "no dollar figures at all (grepped 2026-08-20, zero '$' matches). The range has no live "
            "source — do not carry it. What IS published: 2:1 integration support carries no stated "
            "extra fee, and 'One to one support is available… for additional fee' — an unpublished fee. "
            "Ask 905-846-2370 / inclusionprograms@brampton.ca for the current camp fee range and the "
            "1:1 supplement."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusion-Integration.aspx",
        "amount_url": "", "eligibility_url": "https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusion-Integration.aspx",
        "apply_url": "https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusion-Integration.aspx",
        "contact_url": "https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusion-Integration.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "inclusionprograms@brampton.ca · 905-846-2370 · recreation@brampton.ca · 311. Registration "
            "on PerfectMind; inclusion camps run 9am-4pm. Multi-Sensory Drop-In serves 6 months-4 years "
            "and 14+, in the Multi-Sensory Room at Paul Palleschi Recreation Centre — 'This therapeutic "
            "space will provide individuals living with a disability a personalized sensory input "
            "experience'; drop-in and rental rates are not published, email inclusionprograms@. "
            "TWO ROWS' WORTH OF VALUE INSIDE THIS ONE: A.D.A.P.T. is a municipal ADULT DAY PROGRAMME "
            "(21+) — Peel's others are NSTAL in Mississauga (acquired physical disability, 21+, "
            "905-615-4820 ext. 2294) and SNAPSO in Brampton ($90/day, 21+, 905-458-6217); and Early "
            "Learning, Parent and Child is explicitly for the newly diagnosed, verbatim: 'This program "
            "offers children that are newly diagnosed with a disability a supportive space where they "
            "will have the opportunity to make connections with other children, parents and "
            "instructors.'"),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_brampton_accessibility_support_discount",
        "name": "Accessibility Support Discount — City of Brampton",
        "short_name": "Brampton Accessibility Support Discount",
        "plain_language_summary": (
            "20% off an annual City of Brampton fitness or swim/skate membership for someone with a "
            "disability or medical condition lasting 12 months or more. There is NO income test — and "
            "the proof is paperwork you almost certainly already have: a Disability Tax Credit "
            "certificate, ODSP documentation, or Passport Program paperwork is complete proof on its "
            "own, with no doctor's appointment needed on the permanent route. It is separate from "
            "ActiveAssist even though they share a mailbox and a web address; whether the two can be "
            "combined is not published, so ask."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton",
        "administering_tier": "city", "administering_body": "City of Brampton — Recreation",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim, with the City's own missing spaces reproduced: 'Individuals with a permanent, "
            "temporary episodic disability or medical condition lasting 12 months or longermay qualify "
            "for the City of BramptonAccessibility Support Discount. Those who have disabilities or "
            "medical conditions that are not fully corrected by technical/ assistive aids (e.g. "
            "glasses, hearing devices. etc.), and significantly affect daily activities (e.g. mobility, "
            "communication, learning, self-care, etc.) may be eligible for the discount.' "
            "DOCUMENTATION, verbatim: 'Applicants with a permanent disability or medical condition must "
            "provide: … one approved government-issued document (i.e. Disability Tax Credit "
            "certificate, Ontario Disability Support Program (ODSP) documentation, or Passport Program "
            "documentation).' NO INCOME TEST IS PUBLISHED."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Verbatim: 'a Accessibility Support Discount (20% discount off the current rates) for an annual City of Brampton Fitness or Swim/Skate Membership.'",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "City of Brampton User Fee By-law",
        "overview_url": "https://www.brampton.ca/EN/residents/Recreation/Active-Assist/Pages/Accessibility-Support-Discount.aspx",
        "amount_url": "https://www.brampton.ca/EN/residents/Recreation/Active-Assist/Pages/Accessibility-Support-Discount.aspx",
        "eligibility_url": "https://www.brampton.ca/EN/residents/Recreation/Active-Assist/Pages/Accessibility-Support-Discount.aspx",
        "apply_url": "https://www.brampton.ca/EN/residents/Recreation/Active-Assist/Pages/Accessibility-Support-Discount.aspx",
        "contact_url": "https://www.brampton.ca/EN/residents/Recreation/Active-Assist/Pages/Accessibility-Support-Discount.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "activeassist@brampton.ca. Verbatim: 'Annual memberships are valid for one year and must be "
            "renewed annually to maintain access and eligibility.' ⚠ DISTINCT FROM ACTIVEASSIST despite "
            "sitting under its URL path and sharing its mailbox — ActiveAssist is income-tested, this "
            "is disability-tested. Whether they stack on the same membership is UNPUBLISHED; ask "
            "activeassist@brampton.ca. Pair with the ActiveAssist find on the same programme family: "
            "Brampton accepts an ODSP DRUG BENEFIT CARD as sole proof of income for ActiveAssist, which "
            "removes the Notice-of-Assessment barrier for families who have not filed."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Annual membership; renew each year.",
        "program_mechanics": "",
    },
]

NEW_RESOURCES = [
    {
        "resource_id": "loc_cdrcp",
        "name": "Child Development Resource Connection Peel (CDRCP)",
        "short_name": "CDRCP (SNIP · InfoPeel · Kids Pathways Peel)",
        "plain_language_summary": (
            "CDRCP is the charity behind Peel's disability information system, and one address and one "
            "phone number — 75 Watline Avenue, 905-890-9432 — is the front door to most of it: Special "
            "Needs Information Peel, Kids Pathways Peel service coordination, and the Peel Respite "
            "Services worker registry. It also maintains all four of Peel's public directories. If you "
            "only remember one Peel number for a child with a disability, this is it."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": "Mississauga|Brampton|Caledon", "service_system_region": "Region of Peel",
        "administers_programs": "prog_snip_peel|prog_kids_pathways_peel|prog_peel_respite_services",
        "parent_org": "",
        "address": "75 Watline Avenue, Unit 103, Mississauga, ON L4Z 3E5",
        "phone": "905-890-9432",
        "overview_url": "https://www.cdrcp.com/",
        "intake_url": "https://infopeel.ca/",
        "contact_url": "https://www.cdrcp.com/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "ALIASES — CDRCP · CIP · CIPP · SNIP · InfoPeel. This resolves the highest-risk duplication "
            "in the Peel pool: ONE organisation, ONE website, FOUR directories, THREE distinct "
            "services. InfoPeel (infopeel.ca) is CDRCP's WEBSITE, not a service — its own footer reads "
            "'© 2026 CDRCP' — so it gets no row. CIPP (Community Information Partners Peel) is CDRCP's "
            "directory-MAINTENANCE function with no eligibility, no intake and no route, so it gets no "
            "row either. SNIP, Kids Pathways Peel and Peel Respite Services are genuinely separate "
            "programmes and do. THE FOUR DIRECTORIES, all live 2026-08-20: peel.cioc.ca (Community "
            "Services) · www.snipeel.ca (Special Needs — 406 records) · peelchildcare.cioc.ca (Early "
            "Learning and Child Care) · peel-francais.cioc.ca (French Language Services). ⚠ A stale "
            "source field names 'Family Directory Peel' as the fourth; no such directory exists — the "
            "fourth is French Language Services. CONTACTS: voice 905-890-9432 · TTY 905-890-8089 · "
            "Caledon toll-free 1-888-836-5550 · fax 905-890-8325 · info@cdrcp.com · Sara Ammar, "
            "Executive Director (sara@cdrcp.com) · Adam Mulqueen-Ducker, Manager, Information and "
            "Service Pathways, ext 325 · peelrespiteservices@cdrcp.com. Fully accessible. Directory "
            "service level '(70) Community Information' — the same classification the directory gives "
            "211 Central, which is the point: CDRCP is Peel's disability-specific counterpart to 211, "
            "not a competitor to it. ⚠ Two different published schedules for the same building: SNIP is "
            "Mon-Fri 9-5 with Tue/Thu to 7:30pm; the CHILD-CARE office is Mon/Wed/Fri 8:30-5 and "
            "Tue/Thu 8:30-7:30. Do not merge them. ⚠ A source record gives CIPP's areas served as "
            "'Brampton ; Caledon ; Mississauga ; Toronto' — almost certainly a directory-partnership "
            "artefact; do not let it widen CDRCP's catchment. www.kidspathwayspeel.com 301s to "
            "infopeel.ca/kpp/. Last full update on the organisation's directory record 2026-07-27."),
    },
    {
        "resource_id": "loc_peel_behavioural_services",
        "name": "Peel Behavioural Services",
        "short_name": "Peel Behavioural Services (PBS)",
        "plain_language_summary": (
            "Peel's specialist behaviour service for people with a developmental disability, autism or "
            "a dual diagnosis who are experiencing behavioural difficulties — a service of Trillium "
            "Health Partners, based in Mississauga, serving all of Peel from age two. It runs five "
            "programmes and, unusually, publishes a French-language service line. As of August 2026 it "
            "has paused new referrals to its core services and its adult sexual-health programme "
            "because it is at capacity, but three of its five programmes are still taking referrals — "
            "so 'PBS is closed' is the wrong thing to tell a family."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": "Mississauga|Brampton|Caledon", "service_system_region": "Region of Peel",
        "administers_programs": ("prog_pbs_core|prog_pbs_sexual_health_education|prog_pbs_take_charge|"
                                 "prog_pbs_childrens_therapeutic_respite|prog_pbs_foundations|"
                                 "prog_pbs_social_skills_group|prog_pbs_anger_management_group"),
        "parent_org": "Trillium Health Partners",
        "address": "5770 Hurontario Street, Suite 101, Mississauga, ON L5R 3G5",
        "phone": "905-712-4124",
        "overview_url": "https://www.peelbehaviouralservices.ca/",
        "intake_url": "https://www.peelbehaviouralservices.ca/referrals",
        "contact_url": "https://www.peelbehaviouralservices.ca/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-712-4124 · referrals by phone ext. 2202 · REFERRAL FAX 905-712-4128 (the fax is the "
            "actual referral channel and was missing from every earlier record) · French-language line "
            "ext. 2201. Fees: None at organisation level. ⚠ FRENCH-LANGUAGE SERVICE, verbatim from the "
            "provider's own page and the only designated French line found anywhere in the Peel sweep: "
            "'PBS fournit des services comportementaux aux enfants de 2 ans et plus qui ont un "
            "diagnostic de déficience intellectuelle. Pour plus de renseignements sur les services en "
            "français, veuillez appeler notre numéro principal au 905-712-4124 poste 2201. Vous pouvez "
            "laisser un message et une intervenante vous rappellera pour discuter de vos options de "
            "service.' ORG-LEVEL GATE, verbatim: clients 'must be over the age of two and live in the "
            "Region of Peel', and 'Individuals living in Supported Living environments are not eligible "
            "for services through PBS.' ⚠ PAUSE SCOPE as of 2026-08-20: PAUSED — Core Program "
            "(preschool, children, adult) and the adult Preventative Sexual Health Education Program. "
            "OPEN — Take Charge Groups (explicitly, on the provider's own referrals page), the "
            "Children's Therapeutic Respite Program and the Foundations Day Support Program. PBS has "
            "committed in writing to updating its site when the paused services reopen; treat the pause "
            "as a dated state with a refresh trigger, not as a closure. CHANNEL: the site 403s to plain "
            "curl (a 75KB WAF interstitial) and to r.jina.ai; WebFetch serves it, and in a browser a "
            "same-origin fetch succeeds where top-level navigation 403s. Duplicate resolved: the "
            "peel.cioc.ca CDR0049 'Trillium Health Partners — Peel Behavioural Services' record is the "
            "same body, same phone, same address."),
    },
    {
        "resource_id": "loc_oliver_house",
        "name": "Oliver House (Housing With Supports / Community Homes for Opportunity)",
        "short_name": "Oliver House",
        "plain_language_summary": (
            "A supportive home in rural north-west Caledon for adults with serious mental illness who "
            "need 24-hour supportive care and do not qualify for long-term care, run with the Region of "
            "Peel and SHIP. It has no website of its own — the only published contact is a Gmail "
            "address and a 519 phone number, both correct. Before applying, know that the home is "
            "recorded as not wheelchair accessible, and that which application route you use depends on "
            "which of its two bed streams you want."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Mississauga|Brampton|Caledon", "service_system_region": "Region of Peel",
        "administers_programs": "prog_peel_housing_with_supports",
        "parent_org": "Region of Peel (HWS stream) · Services and Housing In the Province / SHIP (CHO stream)",
        "address": "18186 Heart Lake Road, Caledon, ON L7K 1Z6",
        "phone": "519-927-5285",
        "overview_url": "https://www.peelregion.ca/housing-social-support/homeless-support/transitional-housing",
        "intake_url": "https://www.peelregion.ca/housing-social-support/homeless-support/transitional-housing",
        "contact_url": "https://www.peelregion.ca/housing-social-support/homeless-support/transitional-housing",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "oliverhousecorbett@gmail.com · 519-927-5285 · fax 519-927-5677 · administration Mon-Fri "
            "8:30am-4:30pm. ⚠ The 519 numbers are CORRECT — rural north-west Caledon is the 519-927 "
            "exchange; normalising them to 905 would break a working contact. ⚠ The Region's own page "
            "prints the email as 'oliverhousecorbett@gmail', dropping the .com. Directory age band "
            "18-70; areas served 'Orangeville ; Peel Region'. Accessibility recorded as 'Not Wheelchair "
            "Accessible' / 'Not Accessible'. The organisation string in the directory record is "
            "literally 'Oliver House - Community Homes for Opportunity SHIP - Housing with Supports "
            "Region of Peel'. SHIP itself is reachable at 905-795-8742 and runs the CHO central intake; "
            "SHIP's own site does not mention Oliver House at all, so the two-stream structure is "
            "index-sourced (mississaugahaltonhealthline id=60280 updated 2026-02-25; "
            "peel.cioc.ca/record/CAL1229 updated 2025-07-23) while the home's existence, eligibility "
            "and referral route are on the Region's own current page. Programme detail on "
            "prog_peel_housing_with_supports."),
    },
    {
        "resource_id": "loc_caledon_meals_on_wheels",
        "name": "Caledon Meals on Wheels",
        "short_name": "Caledon Meals on Wheels (CMOW)",
        "plain_language_summary": (
            "A Caledon charity best known for meals, and the operator of Project Lifesaver for Caledon "
            "and Dufferin — the wandering-location programme run with the OPP that fills the gap left "
            "because Peel Regional Police's vulnerable-persons registry does not cover Caledon. "
            "905-857-7651."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Caledon", "service_system_region": "Region of Peel",
        "administers_programs": "prog_project_lifesaver_caledon",
        "parent_org": "",
        "address": "Caledon, ON",
        "phone": "905-857-7651",
        "overview_url": "https://cmow.org/",
        "intake_url": "https://cmow.org/project-lifesaver/",
        "contact_url": "https://cmow.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-857-7651 · info@cmow.org. Site © 2026 with a live dated fundraising event, so currency "
            "is strong. Project Lifesaver is delivered 'in partnership between Caledon Meals on Wheels "
            "and Caledon and Dufferin OPP' and serves residents of Caledon OR Dufferin County. The "
            "healthline's 'ext 122 / Roxanne Dinova, Project Lifesaver Coordinator' is index-only — the "
            "operator's own page publishes no extension. CMOW is also the Caledon delivery point that "
            "the Town's recreation pages route families to, since Caledon runs no municipal recreation "
            "fee subsidy of its own."),
    },
    {
        "resource_id": "loc_vlro_halton_peel",
        "name": "Vision Loss Rehabilitation Ontario — Halton/Peel office",
        "short_name": "VLRO Halton/Peel",
        "plain_language_summary": (
            "Vision Loss Rehabilitation Ontario is the CLINICAL arm of vision-loss services — "
            "orientation and mobility training, independent living skills, low-vision assessment — as "
            "distinct from CNIB's community programmes. It has a real office in Mississauga serving "
            "Halton and Peel, by appointment, Monday to Friday 8:30 to 4:30."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "custom",
        "serves_municipalities": "Mississauga|Brampton|Caledon", "service_system_region": "Halton/Peel",
        "administers_programs": "",
        "parent_org": "Vision Loss Rehabilitation Canada",
        "address": "10 Kingsbridge Garden Circle, Unit 402, Mississauga, ON L5R 3K6",
        "phone": "",
        "overview_url": "https://visionlossrehab.ca/en/locations",
        "intake_url": "https://visionlossrehab.ca/en/locations",
        "contact_url": "https://visionlossrehab.ca/en/locations",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Charitable Registration No. 708628896RR0001. Published verbatim on the organisation's own "
            "locations page 2026-08-20: 'Halton/Peel — 10 Kingsbridge Garden Cir, Unit 402, Mississauga "
            "ON, L5R 3K6 — Hours: Services by Appointment, Monday to Friday, 8:30 - 4:30'. ⚠ HOW THIS "
            "WAS FOUND, and why the row is here rather than in a later pass: VLRO returned ZERO records "
            "in the entire 288-candidate Peel sweep pool and was surfaced only because a verifier "
            "chased an abbreviation in a brief. A currently-operating, physically-located Peel sensory "
            "service with published hours was missed while two TORONTO Deaf organisations were proposed "
            "as Peel providers. The vision-rehabilitation layer for Peel is otherwise unswept — see the "
            "tier-2 shelf. Confidence medium: the office and hours are first-party; no Peel phone "
            "number and no service list is published at this location, so route through CNIB/VLRO's "
            "national intake and confirm."),
    },
    {
        "resource_id": "loc_chs_mississauga",
        "name": "Canadian Hearing Services — Mississauga (Peel) service point",
        "short_name": "CHS Mississauga",
        "plain_language_summary": (
            "Canadian Hearing Services has an open service point in Mississauga at 2227 South Millway, "
            "Suite 104, Monday to Friday 9 to 5. What it publishes today is hearing care — tests, "
            "hearing-aid consultations and follow-up, no referral needed, with a 90-day trial. ⚠ TWO "
            "CORRECTIONS THAT MATTER FOR OUR FAMILIES: a hearing test is FREE only at 55 and over — "
            "under 55 it is $80, which is most of the people we serve — and tests start at age 5, not "
            "at any age. CHS's other services (counselling, ASL classes, interpreting, employment, "
            "Deafblind) exist provincially but CHS has taken its own service directory offline, so "
            "which office delivers what cannot be quoted."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "custom",
        "serves_municipalities": "Mississauga|Brampton|Caledon", "service_system_region": "Peel (index also lists Halton and Dufferin)",
        "administers_programs": "",
        "parent_org": "Canadian Hearing Services",
        "address": "2227 South Millway, Suite 104, Mississauga, ON L5L 3R6",
        "phone": "1-866-518-0000",
        "overview_url": "https://www.chs.ca/hearing-clinics/mississauga",
        "intake_url": "https://www.chs.ca/hearing-clinics/mississauga",
        "contact_url": "https://www.chs.ca/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "1-866-518-0000 · TTY 1-877-215-9530 · info@chs.ca · emergency interpreting "
            "urgent@chs.ca or text 416-712-6637 · org office 271 Spadina Road, Toronto. Charitable "
            "registration 106846926RR0001. FOUR CORRECTIONS against the index record, both sides: suite "
            "300 -> SUITE 104; 'most programs are free' -> 'Hearing tests are free for individuals 55 "
            "years and older. For those under 55, there is a charge of $80'; 'all ages' -> 'Hearing "
            "tests are available starting from age 5 years and older'; and 'Mississauga Regional "
            "Office' -> what is published today is a hearing CLINIC. Also verbatim: 'No referral "
            "required. 90-day trial available' and 'fees may apply for tests conducted for employment "
            "purposes, reports, or application completions.' ⚠ CHS HAS TAKEN ITS OWN DIRECTORY OFFLINE: "
            "/contact-us/chs-office-locations, /contact-us/programs and "
            "/page/locations-and-areas-served-across-canada all return 403 with the literal body 'You "
            "are not authorized to access this page' — a Drupal permission denial inside a rendered CHS "
            "page, not a WAF and not a soft-404. Its own mississauga-peel-region URL 301s to the "
            "hearing-clinic page. So NO CATCHMENT SENTENCE IS QUOTABLE; the index's 'Dufferin ; Halton "
            "Region ; Peel Region' stands unrefuted but unconfirmed. Build it as: a Deaf-and-hard-of-"
            "hearing agency with a confirmed open Peel service point delivering hearing care, other "
            "streams reachable through the provincial lines with the delivery location unpublished. "
            "⚠ THE OTHER TWO Deaf-serving organisations proposed for Peel have NO Peel service point: "
            "Bob Rumball delivers from North York and Milton (Halton), and Silent Voice has been "
            "renamed Deaf Services Canada and works from one Toronto office ('?s=peel' returns 0 "
            "results). Both serve Peel from outside it."),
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
    print("W0 Part 2 Peel batch (TIER 1) — new rows")
    append(ROOT / "data" / "programs.csv", NEW_PROGRAMS)
    append(ROOT / "data" / "local_resources.csv", NEW_RESOURCES)
