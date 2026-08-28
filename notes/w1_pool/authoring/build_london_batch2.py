#!/usr/bin/env python3
"""Build the London batch-2 staging CSVs from the verified pool rows.

Writes ONLY to notes/w1_pool/authoring/ — never to data/.
Column sets are read from data/programs.csv and data/local_resources.csv.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data"
OUT = ROOT / "notes" / "w1_pool" / "authoring"

NINE = ("London|Adelaide-Metcalfe|Lucan Biddulph|Middlesex Centre|Newbury|"
        "North Middlesex|Southwest Middlesex|Strathroy-Caradoc|Thames Centre")
EIGHT = ("Adelaide-Metcalfe|Lucan Biddulph|Middlesex Centre|Newbury|"
         "North Middlesex|Southwest Middlesex|Strathroy-Caradoc|Thames Centre")
LON = "London"
V = "2026-08-22"

PROGRAMS = []
RESOURCES = []


def P(**kw):
    PROGRAMS.append(kw)


def R(**kw):
    RESOURCES.append(kw)


# ─────────────────────────────────────────────────────────────────────────────
# CITY OF LONDON — municipal programs (City-only unless stated)
# ─────────────────────────────────────────────────────────────────────────────

P(  # L003 — the rare area-uniform housing row: City administers for BOTH tiers
    program_id="prog_london_ontario_renovates",
    name="Ontario Renovates — Home Repair and Accessibility Funding (City of London and County of Middlesex)",
    short_name="London Ontario Renovates",
    plain_language_summary=(
        "If you own and live in your home in the City of London or anywhere in Middlesex County, and "
        "you or someone in the household has a disability, this can pay for accessibility work and "
        "essential repairs. The first $5,000 of accessibility work is an outright grant you do not pay "
        "back; beyond that it is a 10-year forgivable loan, up to $25,000 in total. A person with a "
        "disability qualifies at any age — you do not have to be a senior. The City of London runs it "
        "for both the City and the County, so a Strathroy, Parkhill or Glencoe family applies to the "
        "same counter a London family does. Three hard limits catch people out: household income at or "
        "below $95,000, liquid assets at or below $30,000, and a property tax ASSESSMENT value at or "
        "below $320,000 — assessment, not what the house would sell for. Call 519-661-2489 ext. 7831 "
        "or email housingprograms@london.ca."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="single_tier",
    administering_body="City of London — Municipal Housing (as Service System Manager, for the City of London and the County of Middlesex)",
    program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
    age_min="", age_max="", is_gateway="false", is_means_tested="true",
    means_tested_on="family", eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "No diagnosis gate and no age gate on the disability stream. Verbatim: \"provide financial "
        "assistance to low-to-moderate income seniors aged 60 or older and individuals with "
        "disabilities\", and under Eligibility criteria: \"Seniors aged 60 or older and/or persons with "
        "disabilities.\" The \"and/or\" is load-bearing — a person with a disability qualifies at any "
        "age. \"Additional documentation, such as a medical form, may be requested for accessibility "
        "modification eligibility assessment.\""),
    typical_annual_value_low="", typical_annual_value_high="25000",
    typical_annual_value_notes=(
        "City wording governs (the City administers): \"A one-time 10-year forgivable loan up to "
        "$25,000 for home repairs and/or accessibility modifications. If approved for accessibility "
        "modifications, the first $5,000 is a one-time grant.\" ⚠ THE TWO GOVERNMENT PAGES DISAGREE and "
        "both are quoted: the County's page drops the word \"forgivable\" and splits the envelopes — "
        "\"a one-time 10-year loan up to $25,000 for home repairs · a one-time grant up to $5,000 for "
        "home accessibility modifications.\" Carry the City's."),
    application_lifecycle="one_time",
    overview_url="https://london.ca/living-london/building-renovating/home-repair-accessibility-funding",
    amount_url="https://london.ca/living-london/building-renovating/home-repair-accessibility-funding",
    eligibility_url="https://london.ca/living-london/building-renovating/home-repair-accessibility-funding",
    apply_url="https://london.ca/living-london/building-renovating/home-repair-accessibility-funding",
    contact_url="https://london.ca/living-london/building-renovating/home-repair-accessibility-funding",
    last_verified_date=V, confidence="high",
    notes=(
        "L003. AREA-UNIFORM AND SAID THE RIGHT WAY: the County's own page states \"Administered by the "
        "City of London Municipal Housing, the program extends support to homeowners in the City of "
        "London and Middlesex County.\" One allocation, one door, both tiers. Never phrase this as "
        "Middlesex being part of London — the City administers the fund for both. "
        "THREE HARD GATES, verbatim, and they are the ones that disqualify people: \"Annual gross "
        "household income at or below $95,000 (based on previous year Notice of Assessment line "
        "15000)\" · \"Total household liquid assets at or below $30,000\" · \"Property tax assessment "
        "value at or below $320,000 (not fair market value/resale value).\" ⚠ THE ASSESSMENT CAP IS "
        "BEING APPLIED AGAINST 2016 VALUES — Ontario's province-wide reassessment has not happened "
        "(confirmed first-party on the Adelaide-Metcalfe tax page: \"Property assessments will "
        "continue to be based on the fully phased-in January 1, 2016 current values\"). That is "
        "decisive for who qualifies and it is published nowhere else in this area. "
        "ONE-TIME ONLY: \"Applicants who had previously received Ontario Renovates Program funding\" "
        "are ineligible, as are households that received Affordable Housing Program or Off-Reserve "
        "Aboriginal Housing (Trust) funding. EXCLUSIONS: central air conditioning, cosmetic work, "
        "landscaping, solar, and \"Supportive care, nursing care or therapeutic equipment\" — this "
        "fund does NOT buy equipment. "
        "⚠ THE COUNTY'S OWN COMMUNITY SUPPORTS DIRECTORY CONTRADICTS THIS PAGE and would tell a family "
        "a live programme is closed: it says \"The 2025 Ontario Renovates Program has closed - please "
        "check back in the spring for the 2026 application package\" while the dedicated page says "
        "\"Now accepting applications for 2026!\" The dedicated page is right. "
        "Contact email on the County page renders as the Drupal placeholder @email — do not source an "
        "address from there. Contact: housingprograms@london.ca, 519-661-2489 ext. 7831. "
        "Currency: page header \"Now accepting applications for 2026!\"; City news release Monday 15 "
        "June 2026 quoting Matt Feldberg, Director, Municipal Housing and Industrial Development; and "
        "the requirement for a 2025 CRA Notice of Assessment. County page "
        "https://www.middlesex.ca/departments/human-services/housing-and-homelessness/ontario-renovates-program "
        "is in the County sitemap and was read for the administration sentence."),
    funding_period_rules=(
        "The intake is annual and first-come, first-served until the allocation is exhausted — phrase "
        "as \"the current year's intake opens each spring and runs until the money is gone\", never as "
        "a date that has passed. Requires the PREVIOUS year's CRA Notice of Assessment (the 2026 "
        "intake asks for 2025). Repairs must begin within 60 days of the Letter of Agreement; "
        "accessibility modifications within 30 days; \"All approved work must be completed by the end "
        "of the calendar year.\""),
    program_mechanics=(
        "Apply with the year's Homeowner Application package downloaded from the page. Required: signed "
        "application forms · government photo ID for ALL homeowners · CRA Notice of Assessment for each "
        "adult · property tax document showing assessment value and that taxes are up to date · "
        "confirmation of mortgage and insurance · list of liquid assets for household members 18+ · "
        "THREE contractor estimates per project, each carrying the contractor's HST number and quoting "
        "the same scope · photos of the areas needing work. ⚠ The City's own tip warns \"Many "
        "contractor quotes expire after 30–90 days… If estimates expire during the application "
        "process, updated quotes may be required.\" PAYMENT GOES TO THE HOMEOWNER, NOT THE CONTRACTOR, "
        "about 15 business days after completion documents are approved, and \"Any project costs that "
        "exceed the approved funding amount are the homeowner's responsibility\" — so the family must "
        "be able to pay the contractor and wait."),
)

P(  # L005
    program_id="prog_london_accessible_parking",
    name="Accessible Parking Benefits Beyond the Provincial Permit (City of London)",
    short_name="London accessible parking",
    plain_language_summary=(
        "With a valid Ontario Accessible Parking Permit displayed, you park free at any City of London "
        "on-street meter and get two hours free per day in marked accessible bays in City off-street "
        "Pay-n-Display lots. There is nothing to apply for at the City — the provincial permit is the "
        "whole gate. Two limits matter: the free on-street parking only lasts as long as the meter's "
        "posted time limit, so a three-hour hospital appointment on a two-hour meter still gets a "
        "ticket; and in an off-street lot the two free hours apply only in the marked accessible bays, "
        "not anywhere else in the lot. This is a benefit of WHERE YOU PARK, not where you live — a "
        "Strathroy resident parking at a London hospital gets it, and the same resident parking in "
        "Strathroy does not."),
    jurisdiction="local_on", serves_municipalities=LON, administering_tier="single_tier",
    administering_body="City of London — Parking Services",
    program_type="discount_access", acquisition_model="entitlement",
    is_gateway="false", is_means_tested="false", eligible_diagnosis_categories="physical_disability",
    diagnosis_gate_notes=(
        "Gated entirely by the provincial Accessible Parking Permit (APP), issued by ServiceOntario. "
        "City page verbatim: \"Accessible parking spots are only available for vehicles: operated by, "
        "or carrying a person with physical disabilities\", with the \"original and current… entire "
        "permit clearly visible through the windshield.\""),
    typical_annual_value_notes=(
        "No dollar value published; the benefit is free metered parking. Verbatim: \"Any on-street "
        "meter, without depositing coinage, for up to the time limit of the meter as posted. If the "
        "time limit is surpassed, a parking ticket will be issued for parking at an expired meter.\" "
        "And: \"In Municipal Off-Street Parking Lots that use a Pay n Display Master Meter, an APP "
        "must be displayed when parking in designated accessible spots. A daily maximum of two hours "
        "free parking is available in these designated spaces. In all other parking spaces within the "
        "lot, time must be purchased from the Master Meter and the receipt displayed on the dash.\""),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://london.ca/living-london/parking/accessible-veterans-parking",
    amount_url="https://london.ca/living-london/parking/accessible-veterans-parking",
    eligibility_url="https://london.ca/living-london/parking/accessible-veterans-parking",
    apply_url="https://london.ca/living-london/parking/accessible-veterans-parking",
    contact_url="https://london.ca/living-london/parking/accessible-veterans-parking",
    last_verified_date=V, confidence="high",
    notes=(
        "L005. ⚠ THE MOST CONSEQUENTIAL FACT IS THE ONE THAT MAKES IT NOT FREE: the meter's posted "
        "time limit still applies and a ticket is issued past it. A caregiver at a long hospital or "
        "assessment appointment must know this. "
        "ROUTE: nothing to apply for at the City. \"Please visit or phone ServiceOntario to renew or "
        "apply for a permit.\" The City benefit is automatic once the provincial APP exists. "
        "PLACE-OF-PARKING, NOT RESIDENCY: this is a City of London by-law benefit at City meters and "
        "City lots. It follows the car, not the household — so it is available to a Middlesex family "
        "parking in London and says nothing about the eight townships' own lots, whose parking by-laws "
        "are not settled by this row. Never tell a Middlesex family they get this because London is "
        "their service system manager. "
        "A SECOND, SEPARATE BENEFIT ON THE SAME PAGE, not disability-keyed and recorded so it is not "
        "silently lost: veterans' parking — \"limited free parking to any veteran displaying a "
        "veteran's licence plate… on-street meters no longer than the maximum period allowable… City "
        "of London off-street parking lots for a daily maximum of 2 hours. Look for a green sign with "
        "a white 'P' symbol… plates with a red poppy and the word 'Veteran' underneath.\" "
        "CONTACT: Parking Services, 824 Dundas Street, ParkingEnforcement@london.ca, 519-661-4537. "
        "Accessible-parking SIGNAGE requests go to accessibility@london.ca. "
        "⚠ CURRENCY: the page's only dated artifact is \"Last modified: Thursday, July 04, 2024\" — "
        "over two years old. Carried as the verified date and flagged for the next freshness pass. "
        "london.ca 403s a default user agent; every path returns 200 with a browser User-Agent."),
    program_mechanics=(
        "The City-side entitlement follows the ServiceOntario permit shape (the APP is the gateway "
        "document). Authoring shape follows the York accessible-parking roll-up (commit 4e8bb65) "
        "rather than the one-off prog_orillia_accessible_parking. This row closes the grain for the "
        "CITY OF LONDON ONLY; the eight Middlesex municipalities' own parking by-laws are a separate, "
        "unsettled question."),
)

P(  # L011
    program_id="prog_london_dearness_adult_day",
    name="Dearness Adult Day Program and Wellness Centre (City of London)",
    short_name="Dearness Adult Day",
    plain_language_summary=(
        "A weekday programme at the City's own long-term care home for adults who need help because of "
        "physical frailty, disability or chronic illness — and it is designed to give the family "
        "caregiver a break. $15 a day, plus $15 if you need the transport. That covers help with "
        "personal care, all the programming and a three-course lunch. It runs Monday to Friday, "
        "10:45 a.m. to 4:00 p.m. — a five-hour day, not a work day, which matters if you are trying to "
        "cover a shift. You do not apply to the City: contact Ontario Health atHome and a care "
        "coordinator assesses the need. French interpretation is available on request."),
    jurisdiction="local_on", serves_municipalities=LON, administering_tier="single_tier",
    administering_body="City of London — Dearness Home",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    is_gateway="false", is_means_tested="false", eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "Verbatim: \"designed to support and engage individuals who may need assistance with physical "
        "frailty, disability or chronic illness.\" ⚠ NO AGE IS PUBLISHED on the City page despite the "
        "URL sitting under \"senior-supports\" — the prose says \"individuals\" and \"adults\", never "
        "\"seniors\". The lower age bound is an open phone question."),
    typical_annual_value_notes=(
        "\"$15 per day * additional $15 fee for transportation.\" Included in the $15: \"assistance "
        "with personal care, all recreational programming and a three course meal lunch\". EXTRA and "
        "not included: transportation (+$15/day) and hair care, foot care and bathing (the City's own "
        "list says whirlpool bath and non-diabetic foot care; the destination record says hair care, "
        "foot care, bathing — both carried, they differ slightly)."),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://london.ca/living-london/community-services/senior-supports/dearness-home/adult-day-program",
    amount_url="https://london.ca/living-london/community-services/senior-supports/dearness-home/adult-day-program",
    eligibility_url="https://london.ca/living-london/community-services/senior-supports/dearness-home/adult-day-program",
    apply_url="https://london.ca/living-london/community-services/senior-supports/dearness-home/adult-day-program",
    contact_url="https://london.ca/living-london/community-services/senior-supports/dearness-home/adult-day-program",
    last_verified_date=V, confidence="medium",
    notes=(
        "L011. ⚠ THE SINGLE MOST CONSEQUENTIAL CORRECTION: YOU DO NOT APPLY TO THE CITY. \"Application: "
        "Contact Ontario Health atHome\", and \"care coordinators assess the needs of applicants.\" A "
        "family phoning the City will be redirected; a family that does not know to call Ontario "
        "Health atHome will not get in at all. Ontario Health atHome London line: 519-473-2222. "
        "⚠ CATCHMENT — CITY OF LONDON, said carefully. This is a City programme at the City's own home "
        "with a London address, so serves_municipalities is London. But it is NOT a county exclusion: "
        "the destination record's Area Served is \"London and area\", and the access route is Ontario "
        "Health atHome, whose catchment is the home-care region (South West), not the municipality. A "
        "Strathroy or Dorchester family could in principle be referred here — the right instruction is "
        "\"ask your care coordinator\", not \"you are not eligible\". ⚠ There is NO county-side "
        "counterpart: the County's own Long Term Care pages carry no adult day programme (five-way "
        "verified absence — sitemap grep, whole-page grep, the six-page LTC tree, the Community "
        "Supports directory and a 2,460-file media-store filename scan, all zero). The nearest "
        "county-side alternatives are VON's Strathroy adult day programme and, privately, Diversified "
        "Dynamic Care in Arva. "
        "PROGRAMME CONTENT: specialised pet, music and art therapies; exercise; discussion and trivia; "
        "tabletop, floor and board games; cards and seasonal crafts; music entertainment and theme "
        "days; education programmes with guests; food programmes and baking; computer/iPad/tablet "
        "training. \"Smoke-free and scent-free environment.\" \"French interpretation available upon "
        "request\"; French website. "
        "RESPITE FRAMING IS THE DESTINATION'S OWN WORDS, not our inference: \"helps to support family "
        "caregivers who provide day-to-day care.\" "
        "CURRENCY: City page \"Last modified: Wednesday, July 02, 2025\"; the destination record was "
        "\"last completely updated on July 8, 2026\" — prefer the 2026 record for the fee and contact. "
        "Both are maintenance stamps, not service dates. "
        "PHONE LEDGER: confirm the lower age bound (no age is published anywhere) and whether a "
        "Middlesex resident can be referred."),
)

P(  # L013
    program_id="prog_london_asd_registry",
    name="Autism Spectrum Disorder (ASD) Registry — London Police Service",
    short_name="London ASD Registry",
    plain_language_summary=(
        "A free, voluntary registry with the London Police Service that records, for a person with "
        "autism, what calms them, what upsets them, how to approach them, what they look like and who "
        "to call. Officers use it both when they meet the person and when the person is missing. A "
        "parent, guardian or support worker can register; if the person is over 16, consent must be "
        "obtained \"if possible\". Start from the \"I want to join the ASD Registry\" link on the "
        "London Police page. It takes about two weeks and you get a PIN so you can update the details "
        "later — they suggest updating yearly. One thing to weigh before you register: the page says "
        "officers \"may access this information for any reason related to their duties\", not only in "
        "a crisis."),
    jurisdiction="local_on", serves_municipalities=LON, administering_tier="single_tier",
    administering_body="London Police Service — Crisis Intervention / Victim Support Unit, in partnership with the London Region Chapter of Autism Ontario",
    program_type="service_eligibility_gateway", acquisition_model="entitlement",
    is_gateway="false", is_means_tested="false", eligible_diagnosis_categories="autism",
    diagnosis_gate_notes=(
        "Disability-defined by construction — the registrant is a person with Autism Spectrum "
        "Disorder. No income test and no other gate. No lower age bound. ⚠ There IS an upper-age "
        "consent rule that matters to a parent: \"If the person with ASD is over the age of 16, "
        "consent, if possible, must be obtained before joining or remaining on the registry.\" The "
        "\"if possible\" leaves room for a person who cannot consent."),
    typical_annual_value_notes="Free.",
    application_lifecycle="one_time",
    overview_url="https://www.londonpolice.ca/services/autism-spectrum-disorder-registry/",
    amount_url="https://www.londonpolice.ca/services/autism-spectrum-disorder-registry/",
    eligibility_url="https://www.londonpolice.ca/services/autism-spectrum-disorder-registry/",
    apply_url="https://www.londonpolice.ca/services/autism-spectrum-disorder-registry/",
    contact_url="https://www.londonpolice.ca/services/autism-spectrum-disorder-registry/",
    last_verified_date=V, confidence="medium",
    notes=(
        "L013. ⚠ THIS IS AN AUTISM REGISTRY, NOT A GENERAL VULNERABLE-PERSON REGISTRY. The repo "
        "carries prog_yrp_vulnerable_person_registry, prog_tps_vulnerable_person_registry and "
        "prog_tay_functional_needs_registry, which are general. Do not flatten this into \"London has "
        "a vulnerable person registry\" — it is run with the London Region Chapter of Autism Ontario "
        "and is autism-specific. "
        "⚠ THE PRIVACY CLAUSE, verbatim, and a caregiver should hear it before registering: \"While "
        "the registry is intended to assist a person with ASD in crisis, our officers may access this "
        "information for any reason related to their duties.\" "
        "⚠ CITY OF LONDON ONLY, and the answer for the eight is a real absence, not silence. LPS's "
        "jurisdiction is the City (\"information about people in our community\"). The eight Middlesex "
        "municipalities are policed by the OPP — except Strathroy-Caradoc, which has its own municipal "
        "service (Strathroy-Caradoc Police) — so this registry does not reach any of them. Whether an "
        "OPP or Strathroy-Caradoc equivalent exists is a separate, unsettled question. Never tell a "
        "Middlesex family they are covered because London is their service manager. "
        "ROUTE, said the safe way: start from the LPS page's \"I want to join the ASD Registry\" link "
        "rather than typing the third-party form URL (https://www.coplogic.ca/dors/startreport/… "
        "renders client-side and a bare link lands a family on \"file an incident report\", which "
        "reads as the wrong door). Then: \"You may include a picture of the person's face. A school or "
        "passport photo is best.\" \"Once submitted an e-mail will be sent out to confirm the form was "
        "received.\" \"The registration form will be processed and you will receive a PIN number.\" "
        "\"The process will be completed as soon as possible but usually takes about 2 weeks.\" \"Once "
        "registered, the person will remain on the registry until the London Police Service is asked "
        "to remove it\" — removal at any time. \"We suggest you update information on a yearly basis.\" "
        "CONTACT: Crisis Intervention / Victim Support Unit 519-661-5636; LPS non-emergency "
        "519-661-5670; 601 Dundas Street, London N6B 1X1. Use the www. host — the bare domain "
        "308-redirects. "
        "⚠ CURRENCY IS THE WEAK LEG AND IS LABELLED HONESTLY: the page carries no date. Currency rests "
        "on the live third-party form URL and the unit's current phone number in the current sitemap."),
)

P(  # L017
    program_id="prog_london_family_centres",
    name="Family Centres and Early Learning Programs (City of London)",
    short_name="London Family Centres",
    plain_language_summary=(
        "Free neighbourhood centres across London for families with children — and unlike most "
        "early-years programmes, they are not limited to under-sixes: the City says they support "
        "families with children \"of all ages, including school age and teens\". If you have a worry "
        "about your child's development and no paediatrician, this is a walk-in route with no referral "
        "to developmental screening, speech and language, and support for children with disabilities "
        "or complex needs. A Community Connector greets you at the door and links you to what you "
        "need. There are separate French-language (ON y va) and Indigenous-led streams — for the "
        "Indigenous programmes, filter the online calendar by \"Indigenous\". Most programmes are "
        "free."),
    jurisdiction="local_on", serves_municipalities=LON, administering_tier="single_tier",
    administering_body="City of London",
    program_type="direct_service", acquisition_model="entitlement",
    age_min="0", age_max="18", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "No diagnosis gate. The disability-relevant stream is named: \"Specialized supports and "
        "services — Family Centres offer connections for families who need extra support, including: "
        "Speech and language services · Developmental screening · Support for children with "
        "disabilities or complex needs · Referrals to child and family mental wellness.\" ⚠ The page "
        "says \"connections for\", not that the City delivers any of it."),
    typical_annual_value_notes="\"Most programs are free to join and everyone is welcome!\" — \"most\", not all.",
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://london.ca/family-centres-early-learning-programs",
    amount_url="https://london.ca/family-centres-early-learning-programs",
    eligibility_url="https://london.ca/family-centres-early-learning-programs",
    apply_url="https://london.ca/family-centres-early-learning-programs",
    contact_url="https://london.ca/family-centres-early-learning-programs",
    last_verified_date=V, confidence="medium",
    notes=(
        "L017. ⚠ WHO ACTUALLY DOES THE DEVELOPMENTAL SCREENING IS NOT ESTABLISHED and must not be "
        "asserted. The City page says Family Centres offer \"connections for families who need extra "
        "support\" — it does not say the City delivers speech, screening or disability support. Ship "
        "the \"connections to\" phrasing with the gap named; do not tell a parent the City will screen "
        "their child. (A partial lead only: Merrymount's All Kids Belong Resource Consultants "
        "\"support developmental screening\", but AKB works inside licensed child-care settings, not "
        "in Family Centres.) "
        "⚠ CITY OF LONDON ONLY, AND THE COUNTY COUNTERPART HAS A DIFFERENT NAME AND A DIFFERENT "
        "EMPLOYER. Middlesex's equivalent is Middlesex Family Connections, run by the COUNTY LIBRARY "
        "(familyinfo.ca; middlesex.ca → Library → Middlesex Family Connections), alongside Middlesex "
        "EarlyON. A Strathroy family told to \"go to a Family Centre\" will find none. ⚠ THE TRAP IS "
        "THE SHARED JOB TITLE, not the shared service: both systems call their front-line staff "
        "\"Community Connector\", but London's are City staff in a Family Centre and Middlesex's are "
        "County Library staff on 519-245-8237. Middlesex family → the library. London family → a "
        "Family Centre. Never say a Middlesex family is served by London's system. "
        "AGE RANGE IS WIDER THAN EARLYON AND IS WORTH LEADING WITH: \"birth through the school years\" "
        "and \"Family Centres support families with children of all ages, including school age and "
        "teens\" — a parent who assumes the standard EarlyON 0–6 rule rules themselves out at 7. "
        "TWO ACCESS STREAMS: \"ON y va & Francophone — Find French-language early learning programs "
        "for Francophone families\" (the door to La ribambelle, loc_la_ribambelle) and \"Indigenous-led "
        "Early Years Programs — Find programs grounded in Indigenous cultures, languages, and "
        "teachings led by Indigenous organizations. Use the calendar search and filter results by "
        "'Indigenous'.\" That filter instruction is something a family would never guess. "
        "⚠ URL NOTE: this is a TOP-LEVEL london.ca path, not under /living-london/community-services/ "
        "— a sweep walking only the community-services tree misses it. Currency: \"Last modified: "
        "Tuesday, July 22, 2025\"."),
)

P(  # L031
    program_id="prog_london_specialized_transit",
    name="London Transit Specialized Transit (paratransit)",
    short_name="LTC Specialized Transit",
    plain_language_summary=(
        "Shared-ride, door-to-door bus for people whose disability stops them using regular London "
        "Transit buses. There is no age bar and no income test — the eligibility is about function, "
        "not who you are. You register once (application form, with Parts B and C filled in by you and "
        "Part D by a health-care professional), and may be asked for an interview or a functional "
        "assessment. Once approved you book on 519-453-3444 up to three days ahead, and — this is the "
        "sentence caregivers need — someone who supports you can book, change or cancel your trips as "
        "long as they have your registration number. A support person travels free with confirmed "
        "eligibility; companions pay the same fare you do. Allow 90 minutes of travel time, and cancel "
        "at least three hours ahead or it counts as a late cancellation. ⚠ This is a CITY OF LONDON "
        "service: a family in any of the eight Middlesex municipalities cannot register."),
    jurisdiction="local_on", serves_municipalities=LON, administering_tier="single_tier",
    administering_body="London Transit Commission (a municipal commission of the City of London)",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    is_gateway="false", is_means_tested="false", eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "\"This service is intended for persons with disabilities, either permanent or temporary, "
        "which prevent them from being able to access London's standard fixed route transit service.\" "
        "THREE ELIGIBILITY CATEGORIES, verbatim: \"Unconditional – All trips require specialized "
        "services, i.e for a permanent disability.\" \"Temporary – All trips require specialized "
        "services for a limited duration i.e for a temporary disability such as during recovery from a "
        "hip/knee surgery.\" \"Conditional – Trips taken by a person with disabilities who require "
        "specialized services under certain circumstances, such as with extreme weather or variable "
        "environmental barriers.\" The self-evaluation checklist names: Intellectual Disability · "
        "Respiratory Deficiency · Cardiac Deficiency · Traumatic Brain Injury · End Stage Renal "
        "Failure · Mental Health · Orthopedic Injury · Other. ⚠ EXPLICITLY NOT A GATE: \"Eligibility "
        "will not be based upon the following: The age of the applicant · The income of the "
        "applicant…\""),
    typical_annual_value_notes=(
        "Same fare structure as conventional London Transit. A support person travels FREE with "
        "confirmed eligibility (there is a separate Support Person Application Form). Companions are "
        "different and are NOT free: \"All companions must each pay the same one way fare as the "
        "customer.\""),
    application_lifecycle="one_time",
    overview_url="https://www.londontransit.ca/our-services/specialized-transit/",
    amount_url="https://www.londontransit.ca/our-services/specialized-transit/",
    eligibility_url="https://www.londontransit.ca/our-services/specialized-transit/",
    apply_url="https://www.londontransit.ca/wp-content/uploads/2025/08/ST-application-Updated-August-2025-Clickable.pdf",
    contact_url="https://www.londontransit.ca/booking-specialized-transit-services/",
    last_verified_date=V, confidence="high",
    notes=(
        "L031. ⚠ CITY OF LONDON ONLY, AND THIS ROW MUST NEVER BE ANSWERED WITHOUT THAT SENTENCE "
        "ATTACHED. \"designed to meet the needs of the citizens of London.\" A Strathroy-Caradoc, "
        "Lucan Biddulph, Thames Centre, Middlesex Centre, North Middlesex, Southwest Middlesex, "
        "Adelaide-Metcalfe or Newbury family CANNOT register. Name the county alternatives in the same "
        "breath: Middlesex County Connect (prog_middlesex_county_connect), VON Middlesex-Elgin "
        "transportation (prog_von_me_transportation), and Four Counties Transit "
        "(prog_four_counties_transit) for Newbury and Southwest Middlesex. "
        "⚠ THE PAGE AND THE FORM DISAGREE ABOUT WHICH PARTS YOU FILL IN, and the form is the "
        "authority. Page: \"complete sections A through C and have a health care professional complete "
        "section D.\" Form: \"1. Carefully read Part A of this application. 2. Fill out Parts B and C "
        "of this application. 3. Have your health care professional review parts B and C and then "
        "complete Part D.\" Part A is read-only guidance. Carry the form's instruction. "
        "\"Trips are not guaranteed\" and \"Return trips are also not guaranteed.\" "
        "CONTACT: London Transit Commission, 450 Highbury Avenue North, London N5W 5L2; 519-451-1347; "
        "ltc@londontransit.ca. Application forms by post: Brokerage Office 519-451-1340 ext. 381 "
        "(leave your name and address). Registrations go to 450 Highbury Ave N, \"Attention: "
        "Specialized Transit Services\". Currency: the application form is \"Updated August 2025\" — "
        "phrase as \"the current application form, last revised August 2025\", not as a date the "
        "programme changed."),
    program_mechanics=(
        "REGISTER: get the form online, at either LTC office, or by phoning the Brokerage Office on "
        "519-451-1340 ext. 381. Assessment: \"Your application will be assessed by London Transit. You "
        "may be requested for additional information, to participate in an interview (by phone or in "
        "person), and/or participate in a functional assessment.\" On approval you receive a card with "
        "a registration number and the booking numbers. "
        "BOOK: trips up to 3 days in advance, first-come first-served, on 519-453-3444 (open "
        "8:00am–7:00pm Sundays and holidays). \"Scheduled trips not cancelled at least 3 hours before "
        "the scheduled pick-up time will be recorded as a late cancellation.\" Allow 90 minutes of "
        "travel time. Non-peak personal trips are requested between 10:00am and 2:30pm. "
        "⭐ THIRD-PARTY BOOKING IS EXPLICITLY ALLOWED and is the single most caregiver-relevant "
        "sentence on the site: \"People who support registered customers may make bookings, "
        "modifications, or cancel trips, provided they have the proper registration number for that "
        "customer.\" "
        "PERMANENT (\"subscription\") BOOKINGS change daily life: \"Permanent booking arrangements for "
        "service may be requested for persons who will be traveling on a regular pre-determined basis "
        "to or from a destination such as work or post-secondary school or certain medical purposes. "
        "In addition, one personal permanent booking may be requested.\" ⚠ WITH A TRAP: \"All "
        "subscription bookings that fall on a Statutory Holiday will be considered cancelled by the "
        "service provider unless otherwise notified by the customer.\" "
        "ONLINE PORTAL PRECONDITION: \"before being able to use the online customer portal, London "
        "Transit must have your preferred email on file and you must have notifications set up – "
        "please confirm or provide your email to a Specialized Booking Agent.\""),
)

P(  # L033
    program_id="prog_london_community_bus",
    name="London Transit Community Bus — Routes 51, 52, 53, 54, 55 and 56",
    short_name="LTC Community Bus",
    plain_language_summary=(
        "Six weekday loops on a fully accessible low-floor bus, running at a gentle pace between "
        "shopping, medical and community stops in London: Route 51 Monday, 52 Tuesday, 53 and 56 "
        "Wednesday, 54 Thursday and 55 Friday. Regular London Transit fares. The one thing to know "
        "before you rely on it: \"There are no 'courtesy' stops\" — the bus will only pick up at the "
        "stops printed on the schedule, so you cannot flag it down between them. Some stops are "
        "\"on request\", and there are a few quirks worth checking on the schedule before your first "
        "trip."),
    jurisdiction="local_on", serves_municipalities=LON, administering_tier="single_tier",
    administering_body="London Transit Commission",
    program_type="direct_service", acquisition_model="entitlement",
    is_gateway="false", is_means_tested="false", eligible_diagnosis_categories="any",
    diagnosis_gate_notes="No diagnosis or eligibility gate — it is a public bus route on an accessible low-floor vehicle.",
    typical_annual_value_notes="Regular London Transit fares; no separate community-bus fare is published.",
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.londontransit.ca/plan-a-trip/schedules/",
    amount_url="https://www.londontransit.ca/plan-a-trip/schedules/",
    eligibility_url="https://www.londontransit.ca/plan-a-trip/schedules/",
    apply_url="https://www.londontransit.ca/plan-a-trip/schedules/",
    contact_url="https://www.londontransit.ca/plan-a-trip/schedules/",
    last_verified_date=V, confidence="high",
    notes=(
        "L033. ⭐ THE SINGLE MOST CONSEQUENTIAL FACT, verbatim on both schedule PDFs: \"Please note "
        "that only locations listed on schedule will be serviced. There are no 'courtesy' stops.\" A "
        "rider with mobility challenges cannot flag this bus down between listed stops. "
        "SIX LOOPS: 51 Monday · 52 Tuesday · 53 Wednesday · 54 Thursday · 55 Friday · 56 Wednesday. ⚠ "
        "There are TWO Wednesday community buses (53 and 56) and it is easy to miss. "
        "⚠ ROUTE 56 IS LIVE AND ITS MAP IS STALE: the live schedules page lists \"Route 56 – Community "
        "Bus (Wednesday)\" today, linking a PDF uploaded 2024/08 whose internal map still reads "
        "\"Effective: May 1st, 2019\". Do NOT read the 2019 date as a closure — the service is live, "
        "the artifact is old. The 51–55 schedule is \"Effective: November 26th, 2025\". "
        "THREE PUBLISHED OPERATIONAL QUIRKS, each of which will strand someone, verbatim: \"Call-in "
        "pickups are ONLY available at this location for Route 55 (Friday) before 1:30pm\" "
        "(Walnut/Riverside; pickups 9:08am at 85 Walnut and 9:10am at 201 Riverside, drop-offs 12:25pm "
        "and 2:40pm) · \"The bus cannot turn around in the parking lot at 445 Sugarcreek Trail. "
        "Passengers will be required to walk to 425 Sugarcreek Trail to board the bus\" · \"Operators "
        "will not be permitted to pick up / drop off customers at any other stores besides Walmart "
        "within the Hyde Park Power Centre, or along the route, for safety reasons.\" Some stops carry "
        "an \"On Request\" stop type, and a drop at Cherryhill Village Mall's rear entrance can be "
        "requested after the Cherryhill Loop pickups. "
        "⚠ CITY OF LONDON ONLY — LTC routes and City stops (Cherryhill, Proudfoot, Oakridge, Hyde "
        "Park, White Oaks, Southdale/Berkshire), and only useful if you live near a listed stop on the "
        "right weekday. For all eight Middlesex municipalities the answer is NO; their inter-community "
        "option is Middlesex County Connect, a different service with different fares. "
        "Schedule PDFs: "
        "https://www.londontransit.ca/wp-content/uploads/2025/11/Route-51-55-November-25-2025.pdf and "
        "https://www.londontransit.ca/wp-content/uploads/2024/08/Route-56-Community-Bus.pdf. "
        "⚠ /community-bus/ is a DETOUR TAG ARCHIVE, not a service description — the service "
        "description lives only inside the schedule PDFs. Detour notices posted there are short-lived "
        "and must never be carried as standing facts."),
)

P(  # L099
    program_id="prog_london_income_transit_pass",
    name="Income Related Transit Pass Program (City of London)",
    short_name="London income transit pass",
    plain_language_summary=(
        "A subsidised monthly London Transit bus pass at a flat $72 a month for London residents 18 "
        "and over on a low income. It is administered by the same City Discretionary Benefits desk "
        "that serves ODSP and Ontario Works recipients — 519-661-5910 — and a Statement of Assistance "
        "is accepted as proof of income. Apply online or on paper. Two things catch people out: you "
        "need photo ID for EVERY household member, not just yourself; and approval is not the end — "
        "once approved you still have to go and BUY the pass, with photo ID showing your name and "
        "address, at one of the City or LTC sales locations. Call 519-661-5910 if you want an "
        "application mailed to you or need help filling it in."),
    jurisdiction="local_on", serves_municipalities=LON, administering_tier="single_tier",
    administering_body="City of London — Social Services / Discretionary Benefits",
    program_type="discount_access", acquisition_model="entitlement",
    age_min="18", age_max="", is_gateway="false", is_means_tested="true", means_tested_on="family",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "⚠ INCOME-ONLY ON ITS FACE — \"Have a current income below the 'Low Income Cut Off After "
        "Tax'\". The disability connection is indirect but real: the accepted income verification list "
        "names the \"Statement of Assistance\" (the OW/ODSP document) and the programme is run by the "
        "Discretionary Benefits desk that serves ODSP and OW recipients. ⏳ WHETHER ODSP RECEIPT "
        "AUTO-QUALIFIES IS NOT STATED ON THE PAGE AND IS UNRESOLVED — do not tell a family it does."),
    typical_annual_value_notes=(
        "\"If you are eligible for the program, your monthly bus pass will be $72 per month.\" The "
        "income test uses the LICO after-tax table — the City is currently applying the 2024 figures, "
        "and they move."),
    application_lifecycle="annual",
    overview_url="https://london.ca/living-london/transportation/income-related-transit-pass-program",
    amount_url="https://london.ca/living-london/transportation/income-related-transit-pass-program",
    eligibility_url="https://london.ca/living-london/transportation/income-related-transit-pass-program",
    apply_url="https://london.ca/application/transit-subsidy",
    contact_url="https://london.ca/living-london/transportation/income-related-transit-pass-program",
    last_verified_date=V, confidence="high",
    notes=(
        "L099. ⚠ CITY OF LONDON ONLY, and there is NO county counterpart. Residency in London is a "
        "stated criterion and proof of a London address is a required document. NEVER tell a Middlesex "
        "family they can get this because London is their service system manager — London holds the "
        "designation; this benefit is scoped to London residents. The County of Middlesex publishes no "
        "equivalent income-tested transit subsidy; Middlesex County Connect has its own fares and a "
        "$120 30-day pass, which is a discount, not an income-tested subsidy. "
        "THREE REQUIRED DOCUMENT CLASSES: (1) Verification of Income — Statement of Assistance, "
        "monthly bank statements, pay stubs, support order, or most recent Notice of Assessment; (2) "
        "PHOTO ID FOR EACH HOUSEHOLD MEMBER — Age of Majority card, birth certificate, immigration "
        "documents, health card, Ontario Photo ID, driver's licence or passport (this is the one that "
        "catches people out); (3) Proof of Address in London — utility bill, driver's licence, "
        "government-issued mail, mortgage document, or rent receipt/lease. "
        "⚠ APPROVAL IS NOT THE END: \"Once your application is approved, you are eligible to purchase "
        "your pass. To purchase a subsidized bus pass, residents will be asked to provide a piece of "
        "photo ID that contains their full name and address. A piece of mail, such as utility bill, "
        "alongside photo ID will also be accepted.\" "
        "PURCHASE LOCATIONS (a DIFFERENT list from the drop boxes): City Hall, 300 Dufferin Ave, "
        "Mon–Fri 8:30–16:30 · Citi Plaza, 355 Wellington St Suite 248, Mon–Fri 8:30–16:30 · Canada "
        "Games Aquatic Centre, 1045 Wonderland Rd N, Mon–Fri 8:00–20:00, Sat–Sun 12:00–17:00 · East "
        "Lions Community Centre, 1731 Churchill Ave, daily 8:00–20:00 · South London Community Centre, "
        "1119 Jalna Blvd, Mon–Fri 8:30–16:30 · North London Optimist Community Centre, 1345 Cheapside "
        "St, daily 8:00–21:00 · LTC Downtown Office, 150 Dundas St, Mon–Fri 7:30–19:00, Sat "
        "8:30–18:00 · LTC Main Office, 450 Highbury Ave N, Mon–Fri 8:00–22:00, weekends and holidays "
        "8:30–12:00 and 13:00–16:30. "
        "APPLICATION DROP BOXES: Citi Plaza, 355 Wellington St Suite 248, 2nd Floor South Wing N6A "
        "3N7 · Social Services London East, 1835 Dundas St Unit 1, 519-661-4520 · Social Services "
        "Northland Mall, 1275 Highbury Ave N, N5Y 1A8, 519-661-4520 · Social Services Westmount "
        "Shopping Centre, 785 Wonderland Rd S, N6K 1M6, 519-661-4520 · South London Community Centre, "
        "1119 Jalna Blvd, N6E 3B3. "
        "The source's own typo is preserved for searchability: \"Be 18 years of age of older. Seniors "
        "with low-income will be eligible to purchase a subsidized transit pass through this "
        "program.\" Page \"Last modified: Friday, May 15, 2026\"."),
    action_url="https://london.ca/application/transit-subsidy",
)

P(  # L078
    program_id="prog_london_property_tax_deferral",
    name="Property Tax Deferral for Low-Income People with Disabilities (City of London, Municipal Act s.319)",
    short_name="London tax deferral",
    plain_language_summary=(
        "London runs the property tax deferral that every Ontario municipality must offer. For the "
        "disability stream you need BOTH the Income Tax Act disability amount AND ODSP (or GAINS for "
        "the disabled) — being on ODSP alone is not stated as enough. Two things to understand before "
        "you count on it. First, the only thing it defers is a tax increase caused by a change in your "
        "property's ASSESSED value of at least $200 — and while Ontario's assessment freeze continues, "
        "that trigger is essentially not firing. Second, deferred taxes are a lien on the home: they "
        "become payable in full if the property changes hands OR if your eligibility changes — so if "
        "ODSP stops, the whole deferred balance comes due. You must reapply every year, and there is "
        "no application page online: phone the City's Tax office."),
    jurisdiction="local_on", serves_municipalities=LON, administering_tier="single_tier",
    administering_body="City of London — Finance Supports (Tax)",
    program_type="reimbursement_funding", acquisition_model="entitlement",
    is_gateway="false", is_means_tested="true", means_tested_on="family",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "⚠ THE DISABILITY TEST IS CONJUNCTIVE. Verbatim: \"low-income seniors (aged 65 or older) who "
        "receive the Guaranteed Income Supplement (GIS) or benefits under the Guaranteed Annual Income "
        "System (GAINS) program and low-income persons with disabilities who are eligible to claim a "
        "disability amount as defined under the Income Tax Act and receive benefits under Ontario "
        "Disability Support Program (ODSP) or GAINS for the disabled are eligible to defer a portion "
        "of property taxes under this program.\" The Income Tax Act disability amount AND ODSP (or "
        "GAINS-D). Being on ODSP alone is not stated as sufficient. The seniors stream is 65+ and out "
        "of this project's population; the disability stream has no age floor stated, and that is what "
        "makes this row in scope."),
    typical_annual_value_notes=(
        "\"If the value of the property changes enough to cause a property tax increase of at least "
        "$200 for the year, applicants may defer the total amount of the property tax increase. Only "
        "changes in the assessed value of the property would initiate the applicability of the "
        "deferral program. An increase in property taxes from year to year does not align with the "
        "deferral program.\" ⚠ IT IS A DEFERRAL, NOT A GRANT — the money is not kept."),
    application_lifecycle="annual",
    legislation_reference="Municipal Act, 2001, s. 319",
    overview_url="https://pub-london.escribemeetings.com/filestream.ashx?DocumentId=114826",
    amount_url="https://pub-london.escribemeetings.com/filestream.ashx?DocumentId=114826",
    eligibility_url="https://pub-london.escribemeetings.com/filestream.ashx?DocumentId=114826",
    apply_url="https://pub-london.escribemeetings.com/filestream.ashx?DocumentId=114826",
    contact_url="https://london.ca/",
    last_verified_date=V, confidence="medium",
    notes=(
        "L078. ⚠⚠ THE TRIGGER IS DORMANT AND THE ROW IS WRONG WITHOUT THAT SENTENCE. City staff "
        "report, verbatim: \"Assessed property value changes that would trigger a property tax "
        "deferral are NOT OCCURRING DURING THE CURRENT ASSESSMENT FREEZE. Once reassessment occurs, it "
        "is expected that more property owners will qualify for a deferral of the property tax "
        "increase from assessment changes through this existing program.\" Ontario assessment is still "
        "frozen at 1 January 2016 current values (independently confirmed on Adelaide-Metcalfe's tax "
        "page). Phrase as a present-tense condition: \"while the provincial assessment freeze "
        "continues, the trigger for this deferral is not firing; that changes when reassessment "
        "happens.\" "
        "⚠ THE ELIGIBILITY-CHANGE CLAUSE IS THE CRUEL ONE: \"Deferred taxes form a lien on the "
        "property and must be paid in full when there is any registered change in title (sale or "
        "change in ownership), or there is any change to applicant eligibility.\" If the person stops "
        "receiving ODSP, the whole deferred balance becomes payable. State it; do not imply it. "
        "\"Applicants must apply to defer property taxes each year and include supporting documents… "
        "Property tax deferral applies to current taxes and are only deferred after payment in full is "
        "received for any current or past year amounts payable.\" "
        "COUNCIL DECLINED TO EXPAND IT (24 March 2025), verbatim: \"The Civic Administration BE "
        "DIRECTED to take no further action for the implementation of an expanded Tax Deferral Program "
        "at this time…\" So London has only the MANDATORY s.319 programme, not the fuller deferrals "
        "Ottawa, Halton Region and Hamilton offer under ss. 8/11/107. \"A legal opinion from the City "
        "of London Legal Services has confirmed that the City could use its general grant powers under "
        "Section 107…\" — could, and has chosen not to. Currency anchor: the Year 2026 Tax Policy "
        "report to ICSC, 23 March 2026 (escribe DocumentId=122652). "
        "⚠ CITY OF LONDON ONLY — BUT DO NOT WRITE \"NOT AVAILABLE\" FOR THE COUNTY. s.319 is MANDATORY "
        "for every Ontario municipality. The correct answer for a Middlesex family is \"your own "
        "municipality must offer this; call your municipal office\" — and in Middlesex the instrument "
        "is County By-law 5576 (see prog_middlesex_property_tax_assistance), with different terms. "
        "The upper-tier County does not administer property tax; the lower tiers do. "
        "ROUTE: annually, to the City's Tax office, with proof of eligibility for the applicant and "
        "the property. No application page is published on london.ca (independently confirmed by full "
        "sitemap enumeration) — the route is to phone the City. Source is the staff report "
        "\"Considerations for an updated low-income seniors and low-income persons with disabilities "
        "Tax Deferral Program\", Anna Lisa Barbon, Deputy City Manager, Finance Supports, to the "
        "Infrastructure and Corporate Services Committee, 24 March 2025."),
)

# ─────────────────────────────────────────────────────────────────────────────
# COUNTY OF MIDDLESEX — upper-tier programmes (the EIGHT, never London)
# ─────────────────────────────────────────────────────────────────────────────

P(  # L007 + L111 merged
    program_id="prog_middlesex_discretionary_benefits",
    name="Discretionary Benefits (County of Middlesex)",
    short_name="Middlesex Discretionary Benefits",
    plain_language_summary=(
        "County money for health-related and emergency costs that no other programme covers, for "
        "people on ODSP, people on Ontario Works, and low-income Middlesex residents generally — ODSP "
        "on its own is a qualifying route. ⚠ The County does not publish what it actually pays for, so "
        "the honest instruction is to phone the Benefits Team and ask by name for the thing you need "
        "(dental, glasses, prosthetics and mobility devices, diabetic and surgical supplies are the "
        "standard Ontario list and none of it is published here). Phone 519-434-7321, select extension "
        "2, then extension 4 — a plain extension number will not reach them. ⚠ Residents of the City "
        "of London are not eligible for this and are served by the City's own discretionary benefits "
        "desk on 519-661-5910."),
    jurisdiction="local_on", serves_municipalities=EIGHT, administering_tier="region",
    administering_body="County of Middlesex — Human Services (the Middlesex County Benefits Team)",
    program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
    is_gateway="false", is_means_tested="true", means_tested_on="family",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "Verbatim: \"Support may be available to: Ontario Works recipients; Ontario Disability Support "
        "Program (ODSP) recipients; and Low-income residents of Middlesex County.\" ODSP recipiency is "
        "named as a qualifying route in its own right, alongside a non-social-assistance low-income "
        "stream. No age condition anywhere on the page."),
    typical_annual_value_notes=(
        "⚠ NOT PUBLISHED for the umbrella. The page says only \"financial assistance for eligible "
        "health-related and emergency needs that are not covered through other programs.\" Confirmed "
        "by full page read: no amounts, no item list. A row must NOT invent the list from other "
        "areas' discretionary-benefit rows. Two named benefits underneath it DO publish terms and are "
        "carried as separate rows: prog_middlesex_burial_assistance and "
        "prog_middlesex_reusable_hygiene."),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    amount_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    eligibility_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    apply_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    contact_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    last_verified_date=V, confidence="high",
    notes=(
        "L007 + L111 (one programme, two pool rows, merged). ⚠⚠ THE CITY EXCLUSION IS STATED BY THE "
        "COUNTY ITSELF: \"Please note that residents of the City of London are not eligible for "
        "Middlesex County Discretionary Benefits.\" This is the clearest instance in the batch of an "
        "answer that is FALSE IN THE CITY AND TRUE IN THE COUNTY. Never route a London family here — "
        "their door is the City's own discretionary benefits desk, 519-661-5910, a different body with "
        "different rules. And never tell a Middlesex family they are \"part of London\". "
        "⚠ THE UNPUBLISHED ITEM LIST IS A REAL, CONFIRMED GAP, not an oversight to be papered over: "
        "dental, vision, prosthetics/mobility devices, diabetic and surgical supplies are NOT "
        "published anywhere on this page or its sections. \"Phone the Benefits Team and ask by name\" "
        "is the right answer, and it is a phone item, not a gap to be filled by analogy with Peel or "
        "Hamilton. "
        "CONTACT: Middlesex County Benefits Team, 519-434-7321 ext. 2 then ext. 4 (a two-step IVR). "
        "Email benefits@middlesex.ca (the page renders it as the Drupal placeholder @email; the "
        "address is recoverable from the page's own ROT13-encoded data-mail-to attribute). County "
        "admin offices: 399 Ridout Street North, London ON N6A 2P1, tel 519-434-7321, fax "
        "519-434-0638. ⚠ THE COUNTY'S OFFICES ARE IN LONDON — do not let the address make this a "
        "London service. "
        "⚠ REACHING THE PAGE: it is in middlesex.ca's sitemap but the menu-shaped path returns a 200 "
        "with a \"Page not found\" body. "
        "COMPANION FUND ON THE SAME AXIS: the Homelessness Prevention Program "
        "(prog_middlesex_hpp), same eligibility shape, different money."),
)

P(  # L007 child — burial assistance
    program_id="prog_middlesex_burial_assistance",
    name="Burial Assistance (County of Middlesex)",
    short_name="Middlesex burial assistance",
    plain_language_summary=(
        "If you cannot afford a funeral for someone who has died, the County will, if you are "
        "eligible, agree to pay the funeral costs up to a set maximum. ⚠ The one thing that decides "
        "whether this is available to you: you must contact the County BEFORE a funeral contract is "
        "signed. Once the contract is signed the County cannot reimburse it — the County says this "
        "twice, and families lose the benefit by making the arrangements first. Phone the Middlesex "
        "County Benefits Team on 519-434-7321, extension 2, then extension 4, before you agree "
        "anything with a funeral home."),
    jurisdiction="local_on", serves_municipalities=EIGHT, administering_tier="region",
    administering_body="County of Middlesex — Human Services (the Middlesex County Benefits Team)",
    program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
    is_gateway="false", is_means_tested="true", means_tested_on="family",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "Sits under Discretionary Benefits, whose eligible classes are Ontario Works recipients, ODSP "
        "recipients, and low-income residents of Middlesex County. No diagnosis gate and no age gate "
        "published."),
    typical_annual_value_notes=(
        "\"if eligible, the County will agree to pay the funeral costs up to a prescribed maximum\" — "
        "⚠ THE MAXIMUM ITSELF IS NOT PUBLISHED. Ask the Benefits Team for the current figure; do not "
        "quote one."),
    application_lifecycle="one_time",
    overview_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    amount_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    eligibility_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    apply_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    contact_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    last_verified_date=V, confidence="medium",
    notes=(
        "L007 (child page: …/discretionary-benefits/burial-assistance). ⚠⚠ THE TIMING RULE IS THE "
        "WHOLE ROW AND IT WAS MISSING FROM THE POOL: burial assistance CANNOT be reimbursed once a "
        "funeral contract has been signed — the County states this twice and the pool row stated it "
        "never. A family that arranges the funeral first loses the benefit entirely. Lead every answer "
        "with \"contact the County before you sign anything\". "
        "⚠ CITY OF LONDON — NO. The parent programme's own words exclude City of London residents "
        "(\"Please note that residents of the City of London are not eligible for Middlesex County "
        "Discretionary Benefits\"). A London family's equivalent runs through the City's discretionary "
        "benefits desk on 519-661-5910. Never write that a Middlesex family is part of London or the "
        "reverse. All eight Middlesex municipalities: YES. "
        "The prescribed maximum is NOT published — carry the gap, not a number. "
        "CONTACT: 519-434-7321 ext. 2 then ext. 4; benefits@middlesex.ca; County offices at 399 Ridout "
        "Street North, London ON N6A 2P1 (the County's address is IN London — that does not make this "
        "a London service). "
        "CONFIDENCE medium: the entitlement sentence and the contract-timing rule are first-party "
        "County statements; the maximum, the eligible-cost list and the documentation requirements are "
        "unpublished."),
    program_mechanics=(
        "Approach the County BEFORE a funeral contract is signed — approval cannot be given "
        "retroactively against a signed contract. The County agrees the cost with the funeral provider "
        "up to its prescribed maximum. Amounts, covered items and required documents are not "
        "published; the Benefits Team is the only source."),
)

P(  # L007 child — hygiene
    program_id="prog_middlesex_reusable_hygiene",
    name="Reusable Hygiene Product Initiative (County of Middlesex)",
    short_name="Middlesex reusable hygiene benefit",
    plain_language_summary=(
        "If you are on ODSP or Ontario Works in Middlesex County, the County will reimburse up to $50 "
        "per person in your household — you, a spouse, and any dependants who menstruate — for "
        "reusable period products such as washable pads, panty-liners or a menstrual cup. It has been "
        "available since February 2023. Ask the Middlesex County Benefits Team on 519-434-7321, "
        "extension 2, then extension 4. ⚠ Unlike the rest of the County's discretionary benefits, the "
        "low-income route does not reach this one — it is for OW and ODSP clients only."),
    jurisdiction="local_on", serves_municipalities=EIGHT, administering_tier="region",
    administering_body="County of Middlesex — Human Services (the Middlesex County Benefits Team)",
    program_type="reimbursement_funding", acquisition_model="entitlement",
    is_gateway="false", is_means_tested="true", means_tested_on="family",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "⚠ NARROWER THAN THE PARENT PROGRAMME: restricted to Ontario Works and ODSP clients. The "
        "\"low-income residents of Middlesex County\" route that reaches the rest of Discretionary "
        "Benefits does NOT reach this benefit. That narrowing is on the page."),
    typical_annual_value_low="50", typical_annual_value_high="50",
    typical_annual_value_notes=(
        "Verbatim: \"a benefit of a reimbursement of up to $50 per eligible person in your household "
        "(you, a spouse, and any dependents who experience a period/menstruation) if you purchase a "
        "reusable period product, such as washable pads, panty-liners, or menstrual cups.\""),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    amount_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    eligibility_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    apply_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    contact_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    last_verified_date=V, confidence="high",
    notes=(
        "L007 (child page: …/discretionary-benefits/reusable-hygiene-product-initiative). ⚠ CITY OF "
        "LONDON — NO, on the parent programme's own exclusion. All eight Middlesex municipalities — "
        "YES, for OW and ODSP clients. "
        "CURRENCY: the initiative carries a start date of \"Starting February 2023\" and is still "
        "running with no end date published — phrase as \"has been available since February 2023\", "
        "never as a 2023 event. "
        "Contact 519-434-7321 ext. 2 then ext. 4; benefits@middlesex.ca."),
)

P(  # L210
    program_id="prog_middlesex_hpp",
    name="Homelessness Prevention Program (County of Middlesex)",
    short_name="Middlesex HPP",
    plain_language_summary=(
        "Problems with hydro bills? An eviction notice? The County of Middlesex may be able to help "
        "through the Homelessness Prevention Program. It is open to people on Ontario Works, people on "
        "ODSP, and low-income Middlesex residents. There are two different doors depending on your "
        "situation: if you are already on OW or ODSP, contact your caseworker; otherwise phone "
        "Middlesex County Human Services on 519-930-1012 or email outreach@middlesex.ca. That number "
        "is also the County's Community Navigator line, so it is a low-barrier place to start. ⚠ The "
        "County does not publish how much it pays or what it covers — ask."),
    jurisdiction="local_on", serves_municipalities=EIGHT, administering_tier="region",
    administering_body="County of Middlesex — Human Services (provincially funded, County-administered)",
    program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
    is_gateway="false", is_means_tested="true", means_tested_on="family",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "Verbatim: \"HPP may be available to OW and ODSP recipients as well as low-income residents of "
        "Middlesex County.\" ODSP receipt is a named qualifying route. No age gate published."),
    typical_annual_value_notes=(
        "⚠ NOT PUBLISHED. Full page read confirms: no amounts, no caps, no arrears limits, no "
        "application window. Ship as \"the County does not publish amounts; ask\" — never blank and "
        "never invented."),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.middlesex.ca/departments/human-services/housing-and-homelessness/homelessness-prevention-program-hpp",
    amount_url="https://www.middlesex.ca/departments/human-services/housing-and-homelessness/homelessness-prevention-program-hpp",
    eligibility_url="https://www.middlesex.ca/departments/human-services/housing-and-homelessness/homelessness-prevention-program-hpp",
    apply_url="https://www.middlesex.ca/departments/human-services/housing-and-homelessness/homelessness-prevention-program-hpp",
    contact_url="https://www.middlesex.ca/departments/human-services/housing-and-homelessness/homelessness-prevention-program-hpp",
    last_verified_date=V, confidence="medium",
    notes=(
        "L210. \"This program is sponsored by the Government of Ontario and administered by the County "
        "of Middlesex\" — this one really is the County, for all eight. "
        "⚠ CITY OF LONDON — NO. London is its own Service Manager and runs its own HPP allocation "
        "through the City. This is one of the four split social services the London structural "
        "addendum names, and the pool carries only the County side; the City of London's HPP is the "
        "missing half of the two-body answer. Do not let a \"London\" area label answer for the "
        "County, and do not tell a Middlesex family they are \"part of London\". "
        "LEAD WITH THE TRIGGER WORDS — they are how a family recognises their own situation: "
        "\"Problems with hydro bills? Do you have an eviction notice? You may be eligible for some "
        "help through the Homelessness Prevention Program (HPP).\" "
        "TWO DOORS, verbatim: \"To see if you qualify for help through HPP, contact Middlesex County "
        "Human Services, at 519-930-1012 or email [outreach@middlesex.ca]\" AND \"If you are already "
        "on OW or ODSP, please contact your caseworker.\" "
        "⭐ 519-930-1012 IS ALSO THE COUNTY'S COMMUNITY NAVIGATOR LINE (34B Frank St, Strathroy) — the "
        "Navigator is in practice the front door to HPP, which means the Navigator's \"no referral, no "
        "eligibility requirements, no cost\" framing is the way into a programme that does have "
        "eligibility requirements. ⚠ The County's Community Supports directory gives HPP two different "
        "numbers on one page (519-434-7321 in one entry, 519-930-1012 in another); the programme page "
        "gives 519-930-1012 and that is the one to carry. "
        "The email renders as the Drupal @email placeholder on the page and is recoverable from its "
        "ROT13-encoded attribute. "
        "NOT A DUPLICATE: \"Homelessness Prevention\" returns four rows in data/programs.csv, none of "
        "them Middlesex. HPP is a provincial programme delivered by every Service Manager, so this is "
        "a new delivery instance."),
)

P(  # L019 + L196 merged
    program_id="prog_middlesex_property_tax_assistance",
    name="Seniors and Disability Property Tax Assistance (County of Middlesex By-law 5576, Municipal Act s.319)",
    short_name="Middlesex tax assistance",
    plain_language_summary=(
        "If you have a disability and receive ODSP, and you own your home in one of the eight "
        "Middlesex municipalities, you may be able to get property tax relief under County of "
        "Middlesex By-law 5576. Ask your OWN municipal office — the County enacted the by-law but the "
        "lower-tier municipalities administer it, and the terms they publish are not the same. "
        "Middlesex Centre publishes an assessment threshold of $150,000; Adelaide-Metcalfe publishes "
        "no threshold at all and says only that \"additional eligibility requirements apply\". ⚠ One "
        "thing to settle before you rely on it: s.319 relief is usually a DEFERRAL — a debt against "
        "the house — rather than money you keep. Ask which it is, and name By-law 5576 when you call. "
        "This is not a City of London programme; London runs its own, with different terms."),
    jurisdiction="local_on", serves_municipalities=EIGHT, administering_tier="city",
    administering_body="County of Middlesex (By-law 5576), administered by each lower-tier municipal office",
    program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
    is_gateway="false", is_means_tested="true", means_tested_on="family",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "Middlesex Centre's published wording: \"If your property is assessed at $150,000 or less and "
        "you receive either the Guaranteed Income Supplement for seniors or if you have a disability, "
        "and you receive support through the Ontario Disability Support Program, you may be eligible "
        "for property tax assistance. Please contact the municipal office for information.\" ⚠ "
        "Adelaide-Metcalfe's page for the same instrument OMITS the assessment threshold and says only "
        "\"additional eligibility requirements apply beyond the basic criteria listed above.\" Both "
        "sides are carried; neither is generalised to the other six."),
    typical_annual_value_notes=(
        "⚠ NOT SETTLED, and this is the single most consequential open question on the row. Municipal "
        "Act s.319 relief is typically a DEFERRAL of the tax increase, not a forgiveness — the same "
        "trap class measured in Waterloo, where a deferral becomes a debt payable the moment ODSP "
        "stops. The County Council report says only \"property tax assistance\" without specifying. DO "
        "NOT describe this as money the family keeps until By-law 5576 itself is read."),
    application_lifecycle="annual",
    legislation_reference="Municipal Act, 2001, s. 319; County of Middlesex By-law 5576",
    overview_url="https://www.adelaidemetcalfe.on.ca/services/taxes-and-assessments",
    amount_url="https://www.adelaidemetcalfe.on.ca/services/taxes-and-assessments",
    eligibility_url="https://www.adelaidemetcalfe.on.ca/services/taxes-and-assessments",
    apply_url="https://www.adelaidemetcalfe.on.ca/services/taxes-and-assessments",
    contact_url="https://www.adelaidemetcalfe.on.ca/services/taxes-and-assessments",
    last_verified_date=V, confidence="medium",
    notes=(
        "L019 + L196 (two views of one instrument, merged). ⚠ THE STRUCTURAL FINDING: it is a COUNTY "
        "by-law (5576), which flips the practical answer for seven municipalities — s.319 attaches to "
        "the upper tier, so a resident of ANY of the eight can ask about it, and the natural "
        "assumption that each lower tier has its own scheme or none is wrong. ⚠ BUT ONLY MIDDLESEX "
        "CENTRE'S WORDING IS EVIDENCED. By-law 5576's text is not published anywhere reachable. State "
        "it as \"the County enacted By-law 5576 under s.319; the published terms come from one "
        "municipality's page and the other seven should be asked directly.\" DO NOT print $150,000 "
        "flatly for all eight. "
        "⚠ ADELAIDE-METCALFE'S PAGE MAY BE CONFLATING TWO PROGRAMMES: it routes the resident to MPAC "
        "on 1-866-296-6722, and MPAC is the assessment corporation, not the administrator of s.319 "
        "relief. The linked MPAC page is the \"Exemption for Seniors and Persons with a Disability\", "
        "a DIFFERENT legal instrument — an Assessment Act exemption for the VALUE OF ACCESSIBILITY "
        "IMPROVEMENTS. Tell a family to ask the township office AND to look at the MPAC exemption "
        "separately; they are two different things and the MPAC one is worth its own enquiry. "
        "⚠ EVERY ASSESSMENT THRESHOLD IN THIS AREA IS BEING APPLIED AGAINST 2016 VALUES, verbatim from "
        "Adelaide-Metcalfe: \"Properties were to be re-assessed in 2020, but due to the COVID-19 "
        "pandemic this has been delayed. Property assessments will continue to be based on the fully "
        "phased-in January 1, 2016 current values.\" That is decisive for who qualifies — here, and "
        "for Ontario Renovates' $320,000 cap. "
        "⚠ CITY OF LONDON — NO, explicitly. London is a single tier with its own s.319 programme "
        "(prog_london_property_tax_deferral) and the two have DIFFERENT terms; a London resident "
        "naming By-law 5576 at a City counter will get nowhere. A clean instance of an answer true in "
        "the county and false in the city. "
        "TWO OTHER TAX RELIEFS ON THE SAME MUNICIPAL PAGES, recorded because families meet them: "
        "s.357/358 refunds for fire, demolition, renovations preventing normal use, ceasing to be "
        "liable, or becoming exempt — \"you must complete and submit the Application for Tax Relief "
        "Form no later than February 28 of the year following the taxation year to which the "
        "application relates\" (a recurring annual deadline); and a 40% property-tax rebate for "
        "registered charities. Tax certificates cost $60, or $85 rush (24-hour) — a real cost when "
        "selling a home. "
        "⚠ ONLY TWO OF THE EIGHT PUBLISH ANYTHING: Middlesex Centre and Adelaide-Metcalfe. Six of the "
        "eight publish nothing, and a family in those six must ask their own office. Do not generalise "
        "to \"Middlesex County offers property tax assistance\" without the by-law framing. "
        "⚠ SITEMAP TRAP: Adelaide-Metcalfe's /services/taxes-and-assessments is NOT in its sitemap.xml "
        "(202 entries), nor is /services/accessibility, nor most of /services/*. A sitemap-only sweep "
        "misses the township's entire services tree; the text also sits inside a collapsed "
        "<details><summary>Property Tax Assistance</summary> element. "
        "NEXT STEP, concrete: request By-law 5576 from the County Clerk (Legislative Services, "
        "519-434-7321) or via the County's eSCRIBE by-law repository. One document settles the "
        "threshold, the eight-municipality scope, and the deferral-versus-grant question. Currency: a "
        "County Council report of 10 February 2026 describes the by-law as in force."),
)

P(  # L080
    program_id="prog_middlesex_earlyon",
    name="Middlesex EarlyON Child and Family Centres (County of Middlesex Library)",
    short_name="Middlesex EarlyON",
    plain_language_summary=(
        "The County's free drop-in early-years programme, run by the Middlesex County Library at sites "
        "in Strathroy, Glencoe, Parkhill, Lucan, Ilderton, Komoka, Dorchester and River Heights. For a "
        "parent with a worry it is the easiest developmental-screening route in the county: Check & "
        "Connect clinics run inside the ordinary Play & Learn and Baby Time sessions, so you turn up "
        "rather than book, and specialists come to you — TVCC occupational therapy and physiotherapy, "
        "TVCC Autism and Behavioural Services, tykeTALK speech and language, Middlesex-London Health "
        "Unit oral health, London Health Sciences car-seat safety. There are take-home kits you can "
        "borrow, and evening and weekend sessions funded by County Council. Programme dates change: "
        "check library.middlesex.ca/events. ⚠ This is the County's programme, not London's — London "
        "runs its own EarlyON centres."),
    jurisdiction="local_on", serves_municipalities=EIGHT, administering_tier="region",
    administering_body="Middlesex County Library (County of Middlesex — an upper-tier service)",
    program_type="direct_service", acquisition_model="entitlement",
    age_min="0", age_max="6", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "No diagnosis gate — it is universal drop-in early years with specialist clinics inside it. "
        "The disability-relevant streams: Check & Connect developmental screening clinics; Kinder "
        "Connect, a monthly drop-in where you can \"ask questions, and access early developmental "
        "screenings\"; M.I.friends, \"a self-directed resource to support emotional self-regulation "
        "for children aged 3 and older\" with a comfort toy (Poppy), videos, activities and parent "
        "resources; Little Sensory Seekers and the Sensory Light Room; and a standing partner-clinic "
        "roster including TVCC OT, TVCC PT and TVCC Autism & Behavioural Services."),
    typical_annual_value_notes="Free and drop-in. Ready Set Learn is registered rather than drop-in (six bi-weekly sessions).",
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://library.middlesex.ca/events",
    amount_url="https://library.middlesex.ca/events",
    eligibility_url="https://library.middlesex.ca/events",
    apply_url="https://library.middlesex.ca/events",
    contact_url="https://library.middlesex.ca/locations",
    last_verified_date=V, confidence="medium",
    notes=(
        "L080. Source: Middlesex County Library Board agenda package, 26 May 2026 (escribe "
        "pub-middlesexcounty FileStream.ashx?DocumentId=18227, 46pp), containing the EarlyON Quarter 1 "
        "2026 report and the May 2026 programme calendar. "
        "⚠⚠ \"AUTISM CONNECTIONS\" IS FUTURE TENSE IN THE SOURCE AND MUST NOT BE PRESENTED AS RUNNING. "
        "It appears in the report's QUARTER 2 PREVIEW: \"Autism Connections is an EarlyON drop-in "
        "program specifically designed for children under six years of age with autism and their "
        "caregivers… The program will be co-facilitated with a Family and Community Consultant from "
        "TVCC's Autism & Behavioural Services. This new initiative is designed to…\" Phrase as "
        "\"announced for Quarter 2 2026 — confirm on the library's events calendar\", never as live. "
        "Sending the parent of an autistic four-year-old to a drop-in that never started is the exact "
        "harm to avoid. "
        "SITES — EIGHT SITES ACROSS SIX MUNICIPALITIES: Strathroy (Strathroy-Caradoc) · Glencoe "
        "(Southwest Middlesex) · Parkhill (North Middlesex) · Lucan (Lucan Biddulph) · Ilderton and "
        "Komoka (Middlesex Centre) · Dorchester and River Heights (Thames Centre). ⚠ "
        "ADELAIDE-METCALFE AND NEWBURY HAVE NO SITE and their families travel (Adelaide-Metcalfe to "
        "Strathroy, Newbury to Glencoe). Do not read eight sites as eight municipalities. "
        "⚠ CITY OF LONDON — NO. London runs its own EarlyON centres and its own Family Centres "
        "(prog_london_family_centres). "
        "CHECK & CONNECT, verbatim and quantified: \"held quarterly to ensure timely developmental "
        "screenings… During the most recent Check & Connect clinics, 160 developmental screens were "
        "completed. Additionally, 12 referrals were made to various specialized services, including "
        "TVCC, Vanier, Tyke Talk, Family Provider, and the MI Friends program.\" The clinics \"take "
        "place during regularly scheduled Play & Learn and Baby Time programs\" — you do not book a "
        "screening, you turn up. "
        "BORROWABLE KITS, a real answer for a family who cannot get to a session: \"A total of 26 "
        "families borrowed the Ready Set Learn kit, and another 32 families borrowed the Social "
        "Emotional Learning for Families kit.\" "
        "EVENING AND WEEKEND PROGRAMMING, County-Council-funded: \"a total of 24 evening or weekend "
        "programs have been offered between January and March, resulting in 195 child visits\", paid "
        "for by \"funding from County Council\" which also bought \"a part-time EarlyON Facilitator, "
        "as well as an extension of hours for our existing casual\" staff. "
        "STANDING PARTNER CLINICS, verbatim: \"Speech & Language Development with TykeTALK · Car Seat "
        "Safety with London Health Sciences · Occupational Therapy with TVCC · Physiotherapy with TVCC "
        "· Oral Health with Middlesex-London Health Unit · Autism & Behavioral Services with TVCC · "
        "Infant Care with West Elgin Community Health Centre.\" "
        "SENSORY PROGRAMMES have a stated cadence: Sensory Seeker launched in Strathroy in April and "
        "\"will be offered again in June, August, and October\"; Little Sensory Seekers with the "
        "Sensory Light Room \"welcomed 160 children and 143 caregivers\". Confirm on the events "
        "calendar rather than asserting a session is running. "
        "SCALE, for calibration: Q1 2026 served 1,697 children and 1,322 caregivers (3,019 unique "
        "individuals) over 6,139 visits. Earlier report editions for trend: DocumentIds 17647 "
        "(2026-03-24), 15249/15269/15021 (2025-05-27), 9774 (2023-09-26), 6314 (2022-09-27)."),
)

P(  # L035
    program_id="prog_middlesex_county_connect",
    name="Middlesex County Connect (inter-community transit)",
    short_name="County Connect",
    plain_language_summary=(
        "The County's public bus linking Middlesex towns to each other and to London, Woodstock, "
        "Ingersoll, St. Thomas, Southwold and Sarnia. Every bus is wheelchair accessible with two "
        "wheelchair spaces and a lift, and — this is the disability provision, not just a fare — a "
        "support person travels FREE with someone who has an identified medical need for assistance, "
        "as do veterans and children five and under. Routes 1, 2 and 3 are a flat $5 one way; Route 4 "
        "(London–Komoka–Mount Brydges–Strathroy–Sarnia) is priced by distance from $5 to $20. Route 3 "
        "now stops at Victoria Hospital in London. Book or ask on 1-888-465-0783, 9 a.m. to 5 p.m. "
        "daily. ⚠ Four municipalities have no route at all — Adelaide-Metcalfe, Newbury, North "
        "Middlesex and Southwest Middlesex — and for Newbury and Southwest Middlesex the answer is "
        "Four Counties Transit instead, not \"no transit exists\"."),
    jurisdiction="local_on",
    serves_municipalities="Lucan Biddulph|Middlesex Centre|Strathroy-Caradoc|Thames Centre",
    administering_tier="region",
    administering_body="County of Middlesex — Economic Development (operator: Voyago; booking app: Blaise Transit)",
    program_type="direct_service", acquisition_model="entitlement",
    is_gateway="false", is_means_tested="false", eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "No eligibility gate to ride. The disability provisions, verbatim: \"All our buses are "
        "wheelchair accessible with two (2) wheelchair spaces and an accessible lift. The lift can be "
        "used by passengers with limited mobility or who require a mobility aid which prevents them "
        "from boarding at the front of the bus. The lift can be deployed by the bus operator upon "
        "request; however, you must be able to maneuver your mobility aid into the designated area on "
        "the bus. The final decision concerning if the mobility aid can be safely loaded onto the bus "
        "will be at the discretion of operator.\" And: \"Free Support Person Travel: We value the "
        "importance of support for individuals with disabilities. Therefore, a support person can "
        "travel free of charge with someone who has an identified medical requirement for "
        "assistance.\" Service animals: \"proper documentation is required, and service animals must "
        "wear their vest.\" Temporary inaccessible stops: \"our riders will be given the option to "
        "board or exit the bus at the nearest accessible and safe location.\""),
    typical_annual_value_notes=(
        "\"All trips on Routes 1–3 are $5.00 one-way.\" Route 4 is distance-based, \"ranging from $5 "
        "for short trips to $20 for longer trips\"; the Sarnia–London fare is $20 one-way and the "
        "shortest-distance fares are $5. ⚠ The County publishes the Route 4 table only as an image — a "
        "Strathroy family's exact London fare has to come by phone. A 30-DAY PASS is being opened to "
        "all riders: \"unlimited rides on Routes 1, 2 and 3 for 30 days at a discounted rate of $120\", "
        "purchasable only through the Blaise Transit app, \"non-refundable and cannot be cancelled\", "
        "and a new pass can only be bought after the current one expires; its extension to Route 4 is "
        "under consideration and NOT available. Children five and under, veterans and support persons "
        "ride free on both fare blocks."),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.middlesex.ca/humanservices/communitysupports",
    amount_url="https://www.middlesex.ca/humanservices/communitysupports",
    eligibility_url="https://www.middlesex.ca/humanservices/communitysupports",
    apply_url="https://www.middlesex.ca/humanservices/communitysupports",
    contact_url="https://www.middlesex.ca/humanservices/communitysupports",
    last_verified_date=V, confidence="high",
    notes=(
        "L035 (+ the County's own Community Supports directory, L015). "
        "WHO IS SERVED, per municipality: Lucan Biddulph YES (Lucan, Route 1, weekdays only) · "
        "Middlesex Centre YES (Ilderton and Arva on Route 1; Komoka and Mount Brydges on Route 4) · "
        "Thames Centre YES (Dorchester and Putnam on Routes 2 and 3) · Strathroy-Caradoc YES "
        "(Strathroy, Route 4, seven days a week). ⚠ ADELAIDE-METCALFE, NEWBURY, NORTH MIDDLESEX AND "
        "SOUTHWEST MIDDLESEX — NO ROUTE. Re-tested against the current post-17-August-2026 network: "
        "the improvements added stops and hours, NOT new communities. For Newbury and Southwest "
        "Middlesex route the family to Four Counties Transit (prog_four_counties_transit) — \"no "
        "transit exists\" is the wrong answer. "
        "CITY OF LONDON: a DESTINATION on all four routes (Masonville, Richmond & Oxford, Argyle Mall, "
        "Fanshawe College, White Oaks, Victoria Hospital, downtown) but NOT a London local service — a "
        "London family cannot use it to move around London; London Transit does that. That is why "
        "London is not in serves_municipalities. "
        "⭐ THE VICTORIA HOSPITAL STOPS ARE NEW AND ARE EXACTLY WHAT A CAREGIVER NEEDS: Route 3, "
        "LTC#189 (to St. Thomas) and LTC#190 (to Dorchester). "
        "⭐ A FREE WAY TO TRY IT: \"Explore Middlesex County Connect for free with our individual and "
        "family library bus passes, available at the Dorchester, Lucan, and Ilderton libraries. The "
        "family bus pass is valid for two (2) adults and up to four (4) accompanying children under 18 "
        "years of age, residing in the same household. The individual bus pass is valid for one (1) "
        "adult aged 18 years or older.\" "
        "⚠ THE FREE-FARE CONCESSIONS HAVE NO CARD AND NO ISSUING BODY: \"Veterans and Support Persons "
        "must be able to provide proper identification if asked\" — and no application, no card and no "
        "issuing process is published anywhere. Tell a caregiver to carry something. "
        "PAYMENT: Routes 1–3 take cash (exact change) or credit/debit on the bus via Square (major "
        "cards, debit, Apple Pay, Android Pay), or prepay in the Blaise Transit app. ⚠ Route 4's fares "
        "page still lists cash (exact change) only even though the July 2026 release said card payment "
        "would be introduced on Route 4 — the two surfaces disagree, so tell a Route 4 rider to carry "
        "exact change. \"Bus drivers do not carry change.\" Children 12 and under must be accompanied "
        "by an adult. "
        "CONNECTIONS are NOT free and must be paid separately: London Transit (Masonville #2831 EB, "
        "Richmond & Oxford #1334, Argyle Mall #2212 SB, Fanshawe College Lot 11, White Oaks #294 WB / "
        "#297 EB, Woodward & Oxford W #1266/#1326, Downtown YMCA on Waterloo St), Railway City Transit "
        "in St. Thomas, Sarnia Transit, Woodstock Transit, plus Huron Shores Area Transit and PC "
        "Connect near Masonville. "
        "CONTACT: 1-888-465-0783, daily 9:00–17:00; out of hours leave a message and Voyago staff "
        "return the call. County admin 399 Ridout Street North, London N6A 2P1, 519-434-7321. "
        "Community Transportation Project Manager Demetri Makrakos, 519-434-7321 ext. 2231 (direct "
        "519-520-5886). ⚠ Email addresses are masked as \"@email\" by the CMS on every County page — "
        "no email is publishable from this source. "
        "CURRENCY: the current network took effect 17 August 2026, announced in a County release of 7 "
        "July 2026 with a quantified 9.4% service increase (an additional 1,124 service hours "
        "annually). Route 3 has no Sunday service and the release confirms \"There will remain no "
        "service on Sundays\" — a standing fact. Route 4 now runs three weekend round trips with "
        "weekday and weekend schedules identical."),
)

# ─────────────────────────────────────────────────────────────────────────────
# LOWER-TIER MIDDLESEX MUNICIPALITIES — per-municipality, never generalised
# ─────────────────────────────────────────────────────────────────────────────

P(  # L023
    program_id="prog_middlesex_centre_support_person_waiver",
    name="Support Person Admission-Fee Waiver (Municipality of Middlesex Centre)",
    short_name="Middlesex Centre support-person waiver",
    plain_language_summary=(
        "Middlesex Centre lets a person with a disability be accompanied by a support person in all "
        "municipally-owned and operated public facilities, and the support person's admission fee is "
        "waived. That is real money at the pool, the arena or a community centre in Ilderton, Komoka, "
        "Kilworth, Arva, Delaware or Coldstream. There is nothing to apply for — ask at the facility. "
        "Two related commitments in the same policy: you may use your own assistive devices, and if "
        "your own device will not let you access a service the municipality will work with you to find "
        "another way. ⚠ This is Middlesex Centre's own policy — it says nothing about Strathroy's or "
        "any other municipality's arena."),
    jurisdiction="local_on", serves_municipalities="Middlesex Centre", administering_tier="city",
    administering_body="Municipality of Middlesex Centre — Office of the Clerk / Legislative Services",
    program_type="discount_access", acquisition_model="entitlement",
    is_gateway="false", is_means_tested="false", eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "No diagnosis gate; an AODA customer-service commitment. Verbatim: \"Middlesex Centre will "
        "allow people with disabilities to be accompanied by a support person in all "
        "municipally-owned and operated public facilities\" and \"Admission fees will be waived for "
        "support persons who accompany a person with a disability.\""),
    typical_annual_value_notes="The support person's admission fee is waived; no dollar figure published.",
    application_lifecycle="ongoing_reimbursement",
    legislation_reference="Accessibility for Ontarians with Disabilities Act, 2005 (customer service standard)",
    overview_url="https://www.middlesexcentre.ca/services/residents/accessibility-and-inclusion",
    amount_url="https://www.middlesexcentre.ca/services/residents/accessibility-and-inclusion",
    eligibility_url="https://www.middlesexcentre.ca/services/residents/accessibility-and-inclusion",
    apply_url="https://www.middlesexcentre.ca/services/residents/accessibility-and-inclusion",
    contact_url="https://www.middlesexcentre.ca/services/residents/accessibility-and-inclusion",
    last_verified_date=V, confidence="medium",
    notes=(
        "L023. ⚠⚠ THE POLICY CUTS BOTH WAYS AND A FAMILY SHOULD KNOW THE OTHER HALF EXISTS: \"The "
        "municipality reserves the right to request a person with a disability to be accompanied by a "
        "support person when on the premises, but only if, after consulting with the person with a "
        "disability, [it is necessary] to protect the health or safety of the person with a disability "
        "or the health or safety of others on the premises; and there is no other reasonable way to "
        "protect [them].\" The waiver and the requirement sit in the same policy. "
        "SERVICE ANIMALS: \"an individual accompanied by a service animal is permitted to enter the "
        "premises with the animal and to keep the animal with the individual, unless the animal is "
        "otherwise excluded by law from the premises.\" "
        "ASSISTIVE DEVICES, with a genuine backstop: personal assistive devices are permitted, and "
        "\"if a person with a disability is unable to access a service through the use of their own "
        "personal assistive device, the municipality will work with the individual to determine an "
        "alternate means for accessing services.\" "
        "ACCESSIBLE FORMATS, with the cost rule: alternate formats \"upon request, in a timely manner "
        "and at a cost that is no more than the cost charged\" to other people, and \"When it is not "
        "practicable to provide an alternate format, Middlesex Centre will provide an explanation and "
        "a summary of the document in an accessible format.\" Emergency information in an accessible "
        "format \"as soon as practicable, upon request.\" A disruption notice must state \"the reason "
        "for the disruption, its anticipated duration and a description of alternative facilities or "
        "services, if any.\" "
        "⚠ MUNICIPALITY OF MIDDLESEX CENTRE ONLY — the commitment binds \"all municipally-owned and "
        "operated public facilities\", i.e. Middlesex Centre's own. City of London: NO (the City has "
        "its own AODA regime). The other seven Middlesex municipalities: each has its own policy and "
        "they are NOT interchangeable. The COUNTY-LEVEL instrument that does bind all eight is the "
        "Middlesex County and LMPs Joint Multi-Year Accessibility Plan 2022-2027 (see loc_maac), and "
        "the County-wide concession that IS safe to state everywhere is Middlesex County Connect's "
        "free support-person fare. "
        "CONTACT: Office of the Clerk / Legislative Services, 519-666-0190 ext. 5225. Currency: DEI "
        "policy annual reports for 2023, 2024 and 2025 are linked, as is the County joint plan. "
        "Parked as out-of-window: Middlesex Centre's Age-Friendly Community Action Plan (skews 65+) "
        "and its Community Services Master Plan 2023-2027."),
)

P(  # L025
    program_id="prog_north_middlesex_support_person_waiver",
    name="Support Person Fee Waiver (Municipality of North Middlesex)",
    short_name="North Middlesex support-person waiver",
    plain_language_summary=(
        "North Middlesex has a council-approved procedure that requires staff to waive the fee for a "
        "support person accompanying a person with a disability at municipally owned or operated "
        "facilities — Parkhill and Ailsa Craig. A support person does not have to be paid staff: a "
        "parent, sibling or friend counts. Nothing to apply for — ask at the facility. ⚠ Two things "
        "worth knowing: the municipality can also REQUIRE a support person on health-and-safety "
        "grounds, after consulting you; and if confidential information is to be shared with your "
        "support person, your consent is needed first."),
    jurisdiction="local_on", serves_municipalities="North Middlesex", administering_tier="city",
    administering_body="Municipality of North Middlesex",
    program_type="discount_access", acquisition_model="entitlement",
    is_gateway="false", is_means_tested="false", eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "No diagnosis gate. Definitions, verbatim: \"A support person, in relation to a person with a "
        "disability, another person who accompanies him or her in order to help with communication, "
        "mobility, personal care or medical needs or with access to goods, services or facilities.\" "
        "\"A support person may provide transportation, communication, interpretation services or help "
        "with daily activities. A support person does not necessarily have to be a paid individual.\" "
        "Scope: \"areas/premises that are open to the public, when accessing goods, services or "
        "facilities owned or operated by the Municipality of North Middlesex.\""),
    typical_annual_value_notes=(
        "\"Where fees for services are charged, staff shall ensure that the fee is waived for the "
        "support person.\" No dollar figure published."),
    application_lifecycle="ongoing_reimbursement",
    legislation_reference="Accessibility for Ontarians with Disabilities Act, 2005; North Middlesex Accessibility Policy 003-2013 (as amended and approved January 25, 2017); Support Person Procedure, May 2017",
    overview_url="https://www.northmiddlesex.on.ca/services/accessibility",
    amount_url="https://www.northmiddlesex.on.ca/sites/default/files/2020-12/Accessibility%20-%20Support%20Person%20Procedure.pdf",
    eligibility_url="https://www.northmiddlesex.on.ca/sites/default/files/2020-12/Accessibility%20-%20Support%20Person%20Procedure.pdf",
    apply_url="https://www.northmiddlesex.on.ca/services/accessibility",
    contact_url="https://www.northmiddlesex.on.ca/services/accessibility",
    last_verified_date=V, confidence="medium",
    notes=(
        "L025. THE MONEY SENTENCE, verbatim: \"Where fees for services are charged, staff shall ensure "
        "that the fee is waived for the support person.\" "
        "⚠ THE OTHER SIDE OF THE COIN — THE MUNICIPALITY CAN REQUIRE A SUPPORT PERSON: \"The "
        "Municipality reserves the right to request a person with a disability be accompanied by a "
        "support person when on Municipal owned or operated facilities, but only after consulting with "
        "the person and considers the available evidence, the Municipality determines that because of "
        "a health and safety risk a person would benefit from attending with a support person.\" Staff "
        "must then \"Support the person to the best of their ability while respecting the dignity of "
        "the individual\", \"Contact their supervisor after the support is requested\", and "
        "\"Supervisors/Managers are to contact the Accessibility Coordinator to discuss how the "
        "individual can be supported.\" A row publishing only the fee waiver tells half the story. "
        "CONSENT CLAUSE: \"If there is confidential information to be disclosed, consent must be "
        "received from the person with the disability.\" Purpose, verbatim: \"To ensure a safe and "
        "welcoming environment for people with disabilities and their support workers.\" "
        "RELATED INSTRUMENTS on the same accessibility page: a Request for Accessible Format or "
        "Communication Support Policy; an Accessibility Feedback or Request Form; Accessibility and "
        "Workplace Accommodation Procedures; an Employment Accommodations Policy including \"a return "
        "to work program for staff\"; and a Service Animal in the Workplace Procedure (also amended 25 "
        "January 2017). The site states it conforms to WCAG 2.0 level AA. "
        "⚠ NORTH MIDDLESEX ONLY, AND ONLY NORTH MIDDLESEX. The procedure binds one municipal "
        "corporation's own facilities (Parkhill and Ailsa Craig are its communities). City of London: "
        "NO. The other seven Middlesex municipalities: NO — every one of the eight has its own AODA "
        "customer-service policy and they are NOT interchangeable. A support-person fee waiver at "
        "Parkhill arena says nothing about Strathroy arena. Do not generalise this row to "
        "\"Middlesex\". The underlying AODA obligation is province-wide so the substance is likely "
        "mirrored elsewhere — but only North Middlesex's is verified and quotable here. "
        "⚠ NOT RE-VERIFIED: the named venue list (the arena, the Ailsa Craig Recreation Centre, the "
        "North Middlesex Community Centre). The procedure says \"owned or operated\" facilities "
        "generally; the venue list is an inference and should be written as one. "
        "CURRENCY: the document is headed \"Support Person Procedure May 2017\" and \"Accessibility "
        "Policy 003-2013 (as amended and approved January 25, 2017)\", still the live linked version — "
        "phrase as \"in force since 2017 and still the current published version (checked August "
        "2026)\", never as a 2017 event."),
)

P(  # L027
    program_id="prog_strathroy_caradoc_can_i_play_too",
    name="\"Can I Play, Too?\" / \"Play It Forward\" Recreation Registration Subsidy (Strathroy-Caradoc)",
    short_name="Can I Play, Too?",
    plain_language_summary=(
        "If money is stopping your child taking part in sport or recreation and you live in "
        "Strathroy-Caradoc, the municipality will pay part of the registration. ODSP and Ontario Works "
        "income are explicitly accepted as proof of income. ⚠ How much is genuinely unclear and you "
        "should ask: the municipality's current page says up to 50% of registration with no cap, while "
        "its application form — last updated January 2020 — says up to 75%, capped at $500 per child "
        "and $1,000 per family per year. Take the application and proof of income directly to the "
        "Director of Community Services at 52 Frank Street, Strathroy; incomplete applications are not "
        "considered. The cheque goes to the club, not to you — and if your child drops out the "
        "municipality expects the money back. Uniforms not included in registration, equipment, "
        "volunteer fees, fundraising items and travel are not covered."),
    jurisdiction="local_on", serves_municipalities="Strathroy-Caradoc", administering_tier="city",
    administering_body="Municipality of Strathroy-Caradoc — Community Services Department, with the assistance of the County of Middlesex",
    program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
    age_min="0", age_max="18", is_gateway="false", is_means_tested="true", means_tested_on="family",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "⚠ NO DISABILITY-KEYED ELIGIBILITY TEST — the test is financial: families \"whose financial "
        "situation creates barriers that limit children, in their care, from participating in "
        "community sports and recreation programs.\" The ONLY disability contact point is the "
        "proof-of-income list, which names ODSP explicitly: applicants submit \"proof of income (recent "
        "pay stub, Ontario Works, ODSP, T4, etc.)\" and the income form asks for \"OTHER MONTHLY "
        "INCOME (include rent, alimony, child support, Disability benefits, E.l., Ontario Works or "
        "Ontario Disability Support Program...)\". Classification: income-based with an explicit ODSP "
        "hook. The row must NOT imply a disability test."),
    typical_annual_value_low="", typical_annual_value_high="500",
    typical_annual_value_notes=(
        "⚠ THE RATE IS SELF-CONTRADICTORY AND SHIPS AS A CONTRADICTION, both sides quoted. LIVE PAGE: "
        "\"With the assistance of the County of Middlesex, the 'Can I Play Too?' Program supports "
        "programs offered in Strathroy-Caradoc by paying up to 50% of registration costs for children "
        "of families in financial need\" — no dollar cap given. APPLICATION FORM, \"Updated January "
        "31, 2020\": \"Up to a maximum of 75% of the sport or recreational program registration. "
        "Maximum subsidy per child is $500.00 per year. Maximum subsidy per family is $1,000.00 per "
        "year. Proof of Registration Cost Required (Copy of Invoice).\" These cannot both be "
        "operative. Say both and tell the family to ask when they apply. Do NOT publish 75% as the "
        "entitlement and do NOT silently drop the caps."),
    application_lifecycle="annual",
    overview_url="https://www.strathroy-caradoc.ca/recreation-community-culture/recreation-day-camps-and-aquatics/subsidy-program-s/",
    amount_url="https://www.strathroy-caradoc.ca/recreation-community-culture/recreation-day-camps-and-aquatics/subsidy-program-s/",
    eligibility_url="https://www.strathroy-caradoc.ca/media/e05lp25e/can-i-play-too-play-it-forward-form-updated-january-31-2020.pdf",
    apply_url="https://www.strathroy-caradoc.ca/media/e05lp25e/can-i-play-too-play-it-forward-form-updated-january-31-2020.pdf",
    contact_url="https://www.strathroy-caradoc.ca/recreation-community-culture/recreation-day-camps-and-aquatics/subsidy-program-s/",
    last_verified_date=V, confidence="medium",
    notes=(
        "L027. FIVE EXCLUSIONS, verbatim: \"Uniforms, not included in registration · Equipment · "
        "Volunteer Fees · Fundraising Items · Travel Costs.\" "
        "THE REFUND CLAUSE IS A REAL RISK TO A FAMILY: \"If a child does not participate or drops out "
        "of the funded sports or recreation program, the municipality will expect a full or pro-rated "
        "refund of the program, paid on behalf of the funded recipient. Returned funds will be "
        "reinstated to the 'Can I Play, Too?' program.\" For a child whose participation may not stick "
        "— which is many disabled children — that matters. "
        "PROCESS: applications with proof of income go to the Community Services Department, 52 Frank "
        "Street, Strathroy N7G 2R4. \"Application forms are to be given directly to the Director of "
        "Community Services, or designate.\" \"INCOMPLETE APPLICATIONS WILL NOT BE CONSIDERED.\" "
        "\"Applicants will be notified of acceptance or denial, for all submissions.\" \"the cheque(s) "
        "are issued directly to the service provider.\" Information handled under MFIPPA. "
        "PROGRAMME SCOPE is separately narrowed: \"The emphasis will be placed on supporting programs "
        "offered in Strathroy-Caradoc but exceptions may be made at the department's discretion.\" "
        "⚠ STRATHROY-CARADOC ONLY, stated twice on the form: families \"whom reside within the "
        "boundaries of Strathroy-Caradoc\". City of London: NO. The other seven Middlesex "
        "municipalities: NO. ⚠ THE COUNTY CO-FUNDS IT BUT DOES NOT OPEN IT UP — county money, "
        "municipal gate. That is a structural pattern worth carrying: each Middlesex lower tier runs "
        "its own County-assisted recreation subsidy and they are NOT interchangeable. Lucan Biddulph, "
        "for instance, publishes no equivalent at all. "
        "CONTACT: Community Services, Recreation, 52 Frank Street, Strathroy N7G 2R4, 519-245-1105, "
        "recreation@strathroy-caradoc.ca. The form itself gives 519-245-1105 ext. 245 and "
        "plattimore@strathroy-caradoc.ca. Main municipal line 519-245-1070. "
        "CURRENCY: the form is stamped \"Updated January 31, 2020\" in its own filename and header — "
        "that vintage is the reason to distrust its 75%/$500/$1,000 figures against the live page's "
        "50%. The subsidy page is a permanent nav item on the municipality's current CMS and the form "
        "is the only one on its Documents & Forms index, i.e. it is the current form."),
)

P(  # L029
    program_id="prog_strathroy_caradoc_day_camps",
    name="Municipal Day Camps (Strathroy-Caradoc) — including the published limit on one-to-one support",
    short_name="Strathroy-Caradoc day camps",
    plain_language_summary=(
        "Strathroy-Caradoc runs summer, PA-day and March-break camps at locations across the "
        "municipality, with After Care from 4:30 to 6:00 p.m. at $7 a camper. The reason this row "
        "exists is the answer most municipalities do not publish: under its PA-day and March-break "
        "camps the municipality states that its camps cannot provide one-to-one care. If your child "
        "needs one-to-one support, phone 519-245-1105 and ask about the summer programme "
        "specifically before you register. There is a subsidy route — see \"Can I Play, Too?\" — and a "
        "separate cancellation policy worth reading if your child may not cope. Accessible formats and "
        "communication supports are available on request, and accessibility complaints go to "
        "accessibility@strathroy-caradoc.ca with a published five-business-day response standard."),
    jurisdiction="local_on", serves_municipalities="Strathroy-Caradoc", administering_tier="city",
    administering_body="Municipality of Strathroy-Caradoc — Community Services",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="4", age_max="14", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "No diagnosis gate — a general municipal camp. ⚠ THE DISABILITY-RELEVANT FACT IS A PUBLISHED "
        "LIMIT: the Prerequisites block states the camps cannot provide one-to-one care. ⚠ PLACEMENT "
        "CAVEAT, recorded because it changes how firmly this can be stated: on the live page that "
        "block sits under the \"PA Day and March Break Camps\" heading, NOT under \"Summer Day "
        "Camps\". It is the only prerequisites block on the page and probably governs generally, but "
        "the layout does not put it beyond doubt for summer camps. Ship it as \"the municipality "
        "publishes, under its PA-day and March-break camps, that its camps cannot provide one-to-one "
        "care\" — accurate either way — and phone 519-245-1105 about the summer programme."),
    typical_annual_value_notes=(
        "After Care 4:30–6:00 p.m. is $7 per camper; base camp fees are set in the online registration "
        "system and are not published as a figure. Drop-off from 7:00 a.m., pick-up 4:00–4:30 p.m."),
    application_lifecycle="annual",
    overview_url="https://www.strathroy-caradoc.ca/recreation-community-culture/recreation-day-camps-and-aquatics/day-camps/",
    amount_url="https://www.strathroy-caradoc.ca/recreation-community-culture/recreation-day-camps-and-aquatics/day-camps/",
    eligibility_url="https://www.strathroy-caradoc.ca/recreation-community-culture/recreation-day-camps-and-aquatics/day-camps/",
    apply_url="https://app.univerusrec.com/strathroycaradocpub/index.asp",
    contact_url="https://www.strathroy-caradoc.ca/recreation-community-culture/recreation-day-camps-and-aquatics/day-camps/",
    last_verified_date=V, confidence="medium",
    notes=(
        "L029. ⭐ THE COMPARISON IS WORTH MORE THAN ANY ONE ROW, and it needs all three to see it: "
        "STRATHROY-CARADOC publishes a refusal of one-to-one care · LUCAN BIDDULPH "
        "(prog_lucan_biddulph_summer_camp) publishes nothing either way · THE CITY OF LONDON publishes "
        "three inclusion-support options including one the City pays for. Three neighbouring "
        "municipalities, three completely different answers, and a family moving 20 km changes their "
        "child's summer. "
        "⚠ THERE IS A SUBSIDY PAGE: the live recreation navigation carries a top-level \"Subsidy "
        "Program(s)\" item under Recreation, Day Camps and Aquatics, alongside Registration, Day "
        "Camps, Recreation Programs and Registration FAQ. That is the \"Can I Play, Too?\" route "
        "(prog_strathroy_caradoc_can_i_play_too), and it is also the delivery arm of the County's "
        "Middlesex Supports Program. Point the family at it. "
        "AGE BANDS: Summer Jr. 4–7 (Aquatic) / 6–8 (other); Sr. 8–12 (Aquatic) / 9–14 (other); PA Day "
        "and March Break 4–12. "
        "CANCELLATION IS ITS OWN POLICY: \"Need to Cancel For Any Reason? Visit our Cancellation "
        "Policies webpage\" — a separate page, and refunds are a live question for a family whose "
        "child may not cope. "
        "⚠ AN ODDITY WORTH THE PHONE CALL: the kit list includes \"Medications if needed\", which "
        "implies medication administration is contemplated — and that sits oddly beside \"cannot "
        "provide one to one care.\" Also: \"Certain times of year may include swimming and skating "
        "during camps, when available. You will be notified by email prior to camp.\" "
        "ACCESSIBILITY SURFACE BESIDE IT: \"Accessible formats and communication supports are "
        "available upon request\"; complaints to accessibility@strathroy-caradoc.ca, Legal & "
        "Legislative Services, with a published standard — \"A response to your feedback will be "
        "provided within five (5) business days of receipt\"; and the municipality is party to the "
        "Middlesex County Joint Accessibility Plan 2022-2027 (independently confirmed on the County's "
        "own accessibility page — two-sided corroboration). "
        "⚠ NO RESIDENCY RULE IS PUBLISHED for the camps themselves — do not write \"residents only\". "
        "serves_municipalities is Strathroy-Caradoc because it is \"at various locations throughout "
        "the Municipality\"."),
)

P(  # L021
    program_id="prog_lucan_biddulph_summer_camp",
    name="Lucan Biddulph Summer Day Camp",
    short_name="Lucan summer camp",
    plain_language_summary=(
        "The Township of Lucan Biddulph runs a summer day camp at the Lucan Biddulph Community "
        "Memorial Centre for children 4 and up, Monday to Friday 8 a.m. to 5 p.m., at $200 a week with "
        "a discount for more than one child; swimming lessons inside the camp day are another $80 a "
        "week. Registration opens 1 April each year and spots fill quickly. ⚠ The reason to know about "
        "this row: the township publishes NOTHING about accommodating a child who needs support — no "
        "offer of one-to-one help and, unlike Strathroy-Caradoc, no published refusal either. You have "
        "to ask, on 519-227-4491. And there is no fee subsidy on this side: Lucan Biddulph has no "
        "equivalent of Strathroy-Caradoc's \"Can I Play, Too?\", so a Lucan family pays the full $200 "
        "(plus $80) a week with no published help."),
    jurisdiction="local_on", serves_municipalities="Lucan Biddulph", administering_tier="city",
    administering_body="Township of Lucan Biddulph",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="4", age_max="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "⚠ NO DISABILITY HOOK IS PUBLISHED — and that absence IS the finding. The page was rewritten "
        "on 24 May 2026 and the inclusion language went with it: a grep of the live body for "
        "\"inclusi\", \"disab\", \"accommodat\", \"special needs\", \"1:1\", \"one to one\", \"HIGH "
        "FIVE\" and \"PHCD\" returns ZERO for every term. The earlier inclusion wording was on JPEG "
        "posters that are now gone. So this is a GENERIC municipal camp — routing knowledge rather "
        "than a disability programme — carried for one reason only: the honest, checked negative that "
        "Lucan Biddulph publishes no accommodation policy either way, which is only visible because "
        "the neighbouring municipality was checked too."),
    typical_annual_value_notes=(
        "$200 per week per child. \"Discounts are available for families enrolling more than one "
        "child, please note that this price is subject to change.\" ⚠ A SECOND COST THE POOL MISSED: "
        "\"CAMP SWIMMING LESSONS — 5 lessons per week, 45 minutes each, Monday to Friday during camp "
        "hours. Cost is $80 per week. Lessons are built into the camp day, so there's no extra travel "
        "or scheduling needed.\" ⚠ NO FEE SUBSIDY IS PUBLISHED and Lucan Biddulph is not shown as a "
        "Middlesex Supports Program service provider — a genuine per-municipality inequality."),
    application_lifecycle="annual",
    overview_url="https://www.lucanbiddulph.on.ca/articles/news/summer-day-camp-information",
    amount_url="https://www.lucanbiddulph.on.ca/articles/news/summer-day-camp-information",
    eligibility_url="https://www.lucanbiddulph.on.ca/articles/news/summer-day-camp-information",
    apply_url="https://www.lucanbiddulph.on.ca/community-services/rentalsregistration",
    contact_url="https://www.lucanbiddulph.on.ca/articles/news/summer-day-camp-information",
    last_verified_date=V, confidence="medium",
    notes=(
        "L021, SHIP-THIN and honestly labelled. ⚠ THE PAGE WAS REWRITTEN SINCE THE POOL WAS BUILT AND "
        "THE CHANGE CUTS AGAINST US. The pool recorded \"The page body is EMPTY — all the substance is "
        "in two attached JPEG posters.\" Today the body is full HTML text, posted 24 May 2026, "
        "carrying the fee, the route and all ten weekly themes — but the inclusion language that was "
        "on the posters is gone and the posters with it. "
        "✅ WHAT SURVIVES AND IS THE REASON TO KEEP THE ROW: the negative. No one-to-one support policy "
        "either way — no offer and no published refusal (contrast Strathroy-Caradoc, which publishes a "
        "refusal). Ship it as: \"Lucan Biddulph runs a summer camp and publishes nothing about "
        "accommodating a child who needs support — you must ask, 519-227-4491.\" "
        "⚠ REGISTRATION URL: store the TOWNSHIP path, not the vendor backend. The page's own "
        "instruction is \"follow the link provided below: "
        "https://www.lucanbiddulph.on.ca/community-services/rentalsregistration … Select Camps under "
        "Programs … Choose the weeks … Complete the registration steps.\" (The vendor host "
        "lucanbiddulph.perfectmind.com is what the pool carried.) "
        "TIMING: camp registration opens 1 April each year, aquatic registration 15 April — phrase as "
        "recurring annual dates, never as a 2026 event. \"Spots fill quickly and early registration is "
        "strongly recommended\", so a family finding us in August has missed the season. "
        "⚠ NO RESIDENCY RULE is published for the camp itself; the only residency requirement attaches "
        "to the Leaders in Training volunteers, who \"are 14–15 and must be residents\". Do not write "
        "\"Lucan residents only\". serves_municipalities is Lucan Biddulph because it is the "
        "township's own programme at the township's own centre. "
        "Hours Mon–Fri 8:00 a.m. – 5:00 p.m., at the Lucan Biddulph Community Memorial Centre."),
)

# write-out happens in part two

# ─────────────────────────────────────────────────────────────────────────────
# TRANSPORT — the county side, and the wheelchair truth
# ─────────────────────────────────────────────────────────────────────────────

P(  # L037 + L056
    program_id="prog_von_me_transportation",
    name="Accessible Transportation Program (VON Middlesex-Elgin)",
    short_name="VON Middlesex-Elgin transportation",
    plain_language_summary=(
        "Registered, pre-booked rides in a volunteer's own car for adults with disabilities and older "
        "adults across Middlesex and Elgin — to medical appointments first, but also shopping, errands "
        "and social outings. ⚠ READ THIS BEFORE YOU RELY ON IT: most of the fleet is NOT wheelchair "
        "accessible. VON's own record says \"Most vehicles non-accessible *** wheelchair accessible "
        "van available in some communities.\" If a wheelchair is involved you must ask for the "
        "accessible van by name and by community — do not assume. Two other rules change the cost of a "
        "day: if the appointment involves an anaesthetic you MUST have a caregiver with you on the "
        "ride or the ride will not be accepted; and if you are out more than five hours you are billed "
        "for a four-way ride, roughly double. Register first, book at least 48 hours ahead, and call "
        "the office rather than the driver: 519-245-3170."),
    jurisdiction="local_on", serves_municipalities=EIGHT, administering_tier="",
    administering_body="VON Canada (Victorian Order of Nurses), Middlesex-Elgin branch — a charity (Charitable Registration # 13750 8057 RR0001)",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="18", age_max="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "\"Registrant is either a senior and/or an adult with disabilities who require "
        "transportation.\" ⚠ NOTE THE AGE FLOOR: both sources say \"adults\" with disabilities. A Care "
        "Receiver under 18 is not covered by the published eligibility. ⚠⚠ AND THE ACCESSIBILITY "
        "CAVEAT IS THE MOST CONSEQUENTIAL THING ON THIS ROW, verbatim from the healthline record's "
        "Accessibility Notes: \"Most vehicles non-accessible *** wheelchair acessible van available in "
        "some communities.\" [sic] This is presented elsewhere as an accessible transport service; "
        "most of the fleet is not."),
    typical_annual_value_notes=(
        "⚠ FEES ARE FROM A COUNTY-HOSTED VON LETTER FILED UNDER /2024-05/ — over two years old. Print "
        "them with their date (\"as published by the County in May 2024\") and confirm on "
        "519-245-3170; the healthline record and VON's own booking platform say only \"Set fee\" / "
        "\"Cost is based on distance travelled.\" As published: \"Under 10 kilometres round trip: "
        "$6.30 flat rate. Above 10 kilometres round trip: $0.60 per kilometre. Mileage starts at 274 "
        "Head St. N, Strathroy.\" Waiting: \"no charge for the first hour that a Driver is waiting but "
        "the fee will begin after the initial hour waited. The cost will be $15.00 per hour or $7.50 "
        "per half hour.\" Parking is the client's. ⚠ MILEAGE IS MEASURED FROM STRATHROY, so a Newbury "
        "trip (~40 km round trip) costs roughly $24 where a Strathroy resident pays $6.30 — a real "
        "per-municipality difference that belongs in the answer. ⚠ THE FIVE-HOUR RULE: \"if the "
        "duration of the appointment is greater than five (5) hours from the time of pick up to drop "
        "off, the client is billed for a four-way ride\" — a dialysis or day-surgery day costs roughly "
        "double."),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://von.ca/en/locations/middlesex-elgin",
    amount_url="https://www.middlesex.ca/sites/default/files/2024-05/Accessible%20TRANS%20Middlesex%20Letter.pdf",
    eligibility_url="https://www.southwesthealthline.ca/displayservice.aspx?id=10862",
    apply_url="https://www.caredove.com/service/detail/sid/5960",
    contact_url="https://von.ca/en/locations/middlesex-elgin",
    last_verified_date=V, confidence="high",
    notes=(
        "L037 + L056 (the operational rules the extractor dropped). "
        "⚠⚠ THE ANAESTHETIC RULE SILENTLY CANCELS RIDES, verbatim: \"If a client is attending an "
        "appointment where an anaesthetic is being used the client MUST have a caregiver present "
        "during the ride. A ride request will not be accepted unless this is confirmed. If VON is not "
        "notified of this and the ride does take place the driver will notify the office immediately "
        "and the client will be responsible to arrange their own transportation home.\" "
        "BOOKING RULES: \"All clients must be registered and provide 48 hours minimum (or two business "
        "days) to request a drive.\" \"Requests for rides must be made with the VON office and not "
        "with the drivers.\" Maximum 3 stops per ride. CANCELLATION: \"a minimum of 24 hours notice… "
        "If a ride is not cancelled and a VON driver arrives… the client will be billed for the "
        "mileage incurred.\" "
        "⭐ BILLING BY INVOICE IS A REAL ACCESSIBILITY FEATURE: \"Invoices are sent by mail each month. "
        "There is no need to bring along money for payment on the day of the ride except for the cost "
        "of parking.\" No money changes hands at the door. "
        "⚠ A CAPABILITY LIMIT: \"Staff are instructed never to lift or move a client.\" "
        "SCOPE IS WIDER THAN \"MEDICAL\": \"Do you place priority on medical appointments? Yes. "
        "However, we also accommodate ride requests for shopping, errands and social outings.\" "
        "⚠ CATCHMENT — THREE SOURCES DISAGREE AND ALL THREE ARE QUOTED. VON's own location page: \"VON "
        "services are available in these Middlesex Elgin communities: Elgin · London · Strathroy · "
        "Thames Centre.\" The healthline record's Area Served field: \"Elgin and Middlesex\" (county "
        "grain). The healthline record's service description for THIS (Strathroy) office: "
        "\"wheelchair accessible and ambulatory transportation is available in Strathroy-Caradoc, "
        "Thames Centre, Aylmer, East Elgin, St Thomas and Central Elgin\" — AND LONDON IS NOT IN THAT "
        "LIST. Read together: the STRATHROY office's published service area does not include the City "
        "of London; the DORCHESTER office's does. That is a routing finding, not a quibble, and it is "
        "the opposite of what the branch's London head-office address suggests. serves_municipalities "
        "carries the eight county municipalities on the county-grain \"Elgin and Middlesex\" field; "
        "only Strathroy-Caradoc and Thames Centre are NAMED, and a family in Adelaide-Metcalfe, Lucan "
        "Biddulph, Middlesex Centre, Newbury, North Middlesex or Southwest Middlesex should ASK rather "
        "than assume — with mileage billed from Strathroy either way. "
        "CITY OF LONDON: route them to the Dorchester office, whose description names London "
        "explicitly; this Strathroy row does not claim London. "
        "PRE-BOOKING IS REQUIRED — both the healthline record (\"Call * pre-booking required\") and "
        "VON's own Caredove booking platform agree. Not a same-day service. "
        "INDEPENDENT GOVERNMENTAL CORROBORATION: the County of Middlesex's own Strathmere Lodge page "
        "cross-links \"VON Accessible Transportation Program and Dental Hygiene Services\" — the "
        "County itself routes residents here. "
        "CONTACT: 274 Head Street N., Strathroy N7G 4L7; 519-245-3170; toll free 1-800-265-7058; fax "
        "519-245-3164; Mon–Fri 8am–4pm. Ask for \"Accessible Transportation\". ⚠ TWO NAMED "
        "COORDINATORS FROM TWO DIFFERENTLY-DATED SOURCES (Kelly Noakes, record updated 2025-09-24; Liz "
        "Dupuis, 2024 letter) — PUBLISH THE MAIN LINE, NOT A PERSON'S NAME. "
        "⚠ VON's national site cannot supply branch operational detail: "
        "von.ca/en/middlesex-elgin/service/transportation-services returns 200 but is JS-only; "
        "/en/locations/607/services 400s; /en/locations/middlesex-elgin/services and "
        "/en/service/accessible-transportation 404. That is why the index record and the "
        "County-hosted letter are load-bearing here."),
)

P(  # L039
    program_id="prog_four_counties_transit",
    name="Four Counties Community Transit System",
    short_name="Four Counties Transit",
    plain_language_summary=(
        "⭐ This is the transit answer for Newbury and Southwest Middlesex — the two municipalities "
        "Middlesex County Connect does not reach. A pre-booked, wheelchair-accessible bus run out of "
        "Rodney by Four Counties Health Services, open to older adults, people with disabilities and "
        "anyone needing to get to a medical appointment. The fare is either $7 one way (the operator's "
        "own site) or $8 one way / $16 return (the health-services index) — the two sources disagree, "
        "so ask when you book. Service runs Monday to Friday 8 a.m. to 5 p.m.; book at least 24 hours "
        "ahead. Two booking numbers are published and neither source mentions the other: dispatch "
        "519-358-8129, and West Elgin's own page gives 519-693-8604, Monday to Friday 9 a.m. to 4 p.m. "
        "Trips outside the hours or the service area can sometimes be arranged and cost extra."),
    jurisdiction="local_on", serves_municipalities="Newbury|Southwest Middlesex",
    administering_tier="",
    administering_body="Four Counties Health Services — Community Support Services (part of the Middlesex Hospital Alliance)",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    is_gateway="false", is_means_tested="false", eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "\"Older adults, people with disabilities and anyone needing transportation to a medical "
        "appointment.\" ⚠ This is the BROADEST eligibility of anything in this area's transport layer "
        "— it explicitly includes \"anyone needing transportation to a medical appointment\", and "
        "unlike VON it does not say \"adults\", so it is not obviously closed to a child. Do not "
        "over-read that; but it is not age-barred on its face. The vehicle is wheelchair accessible — "
        "a real difference from VON's mostly non-accessible volunteer fleet."),
    typical_annual_value_notes=(
        "⚠ THE FARE IS CONTRADICTED AND MUST SHIP AS A RANGE WITH BOTH ATTRIBUTIONS. The health-line "
        "record (updated October 2025) says \"$8 one-way or $16 return * will consider special "
        "arrangements\". The operator's own site says \"The cost to take the Four Counties Transit bus "
        "is $7 one way.\" One of the two is stale and the index is not automatically the wrong one — "
        "never present $8/$16 as confirmed. \"Special trips will cost extra.\""),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://mhalliance.on.ca/about/about-four-counties-health-services/",
    amount_url="https://www.westelgin.net/living-here/transit",
    eligibility_url="https://www.southwesthealthline.ca/displayservice.aspx?id=11127",
    apply_url="https://www.westelgin.net/living-here/transit",
    contact_url="https://mhalliance.on.ca/about/about-four-counties-health-services/",
    last_verified_date=V, confidence="high",
    notes=(
        "L039. ⭐ THIS ROW AND prog_middlesex_county_connect MUST BE READ TOGETHER or a Newbury family "
        "gets \"no transit exists\". County Connect reaches only Lucan Biddulph, Middlesex Centre, "
        "Thames Centre and Strathroy-Caradoc; this reaches Newbury and Southwest Middlesex. Middlesex "
        "County's own Connections page points at it — \"OTHER INTER-COMMUNITY TRANSIT SERVICE IN THE "
        "COUNTY — Four Counties Transit\" — but the link it gives (westelgin.net/en/living-here/…) is "
        "a 404; the live page is https://www.westelgin.net/living-here/transit. "
        "CATCHMENT RESOLVED at municipality grain by West Elgin's own list: West Elgin, SOUTHWEST "
        "MIDDLESEX, NEWBURY, Chatham-Kent ward 3. That changes the answer from \"phone to find out\" "
        "to \"yes, you are in it\" — and it covers Glencoe, Wardsville, Appin and Melbourne. THREE "
        "SOURCES DRAW THREE FOOTPRINTS: the health-line record says \"Rodney and area (Parts of "
        "Western Middlesex, Elgin, Kent and Lambton)\"; the parent hospital says \"available to the "
        "residents of the Four Counties area, including the counties of Elgin, Kent, Lambton and "
        "Middlesex\"; West Elgin's is the narrowest and most specific, so it governs at municipality "
        "grain. Adelaide-Metcalfe, Lucan Biddulph, Middlesex Centre, North Middlesex, "
        "Strathroy-Caradoc and Thames Centre are NOT NAMED and West Elgin's list reads as exhaustive — "
        "treat as out-of-area with the \"special trips… will cost extra\" fallback, not as a refusal. "
        "CITY OF LONDON: NO. No route, no listing, no mention. "
        "BOOKING MECHANICS: service Monday to Friday 8:00–17:00; the booking line answered Mon–Fri "
        "9:00–16:00; \"To ensure service, please book a ride at least 24 hours in advance of your "
        "trip\"; after-hours callers leave a message. \"If you need transportation outside of our "
        "regular operating hours or outside of the service area, we do provide special trips, "
        "depending on availability. Special trips will cost extra.\" "
        "⚠ TWO BOOKING NUMBERS, both first-party-ish, neither mentioning the other — ship both, "
        "labelled: dispatch 519-358-8129 (health-line record and the hospital's own page: \"To reach "
        "dispatch or for more information, call 519-358-8129\"); and West Elgin's page: \"Booking a "
        "Ride: please call 519-693-8604, Monday to Friday from 9:00 a.m. to 4:00 p.m.\" "
        "⚠ READ THE LABEL: the health-line record publishes linda.dunn@mha.tvh.ca as the transit "
        "contact, but on the hospital's own page Linda Dunn's phone (519-693-7111 ext. 2478) is given "
        "for the SUPPORTIVE HOUSING programme, not transit. Do not ship her as the transit intake. "
        "ADDRESS: c/o Municipality of West Elgin, 22413 Hoskins Line, Rodney ON N0L 2C0 (at Furnival "
        "and Hoskins) — also West Elgin's municipal office. Parent hospital: 1824 Concession Dr, "
        "Newbury ON N0L 1Z0, 519-693-4441. Toll-free 1-800-724-3401. "
        "⚠ www.fourcountieshealth.ca DOES NOT RESOLVE — there is no standalone site; the organisation "
        "lives under mhalliance.on.ca. Currency: transit record last completely updated 21 October "
        "2025; parent-hospital record updated 11 June 2026."),
)

P(  # L041
    program_id="prog_ccs_driving_program",
    name="Driving Program and Travel Treatment Fund (Canadian Cancer Society)",
    short_name="CCS Driving Program",
    plain_language_summary=(
        "Volunteer drivers take people to cancer treatment, and a separate Travel Treatment Fund helps "
        "with fuel, taxi and public-transit fares for people who are in cancer treatment or about to "
        "start. Your healthcare team at the hospital or clinic has to refer you to the driving "
        "programme — you cannot self-refer. ⚠ The driving programme cannot take a wheelchair, and you "
        "need to be able to get in and out of a car on your own or bring an adult escort to every "
        "appointment. If that rules you out, the Travel Treatment Fund is the answer — it will pay for "
        "the taxi the volunteer car cannot be. Ask an information specialist on 1-888-939-3333 what is "
        "running in your area; the Society publishes no regional breakdown for Ontario."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Canadian Cancer Society (a charity; Ontario / Southwest service region)",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    is_gateway="false", is_means_tested="false", eligible_diagnosis_categories="physical_disability",
    diagnosis_gate_notes=(
        "Cancer treatment is the gate, not a disability determination. ⚠ THE OPERATIVE GATES ARE NOT "
        "GEOGRAPHIC: a healthcare-team referral, the ability to transfer in and out of a car "
        "independently (or an adult escort at every appointment), and NO WHEELCHAIR. Those decide who "
        "can use it far more than where they live."),
    typical_annual_value_notes=(
        "⚠ THE POOL'S \"$100 annual registration fee\" AND \"three business days notice\" ARE REFUTED "
        "AND MUST NOT SHIP IN ANY TENSE — neither appears anywhere on the Society's own transportation "
        "page. They came from search-result summaries, not a fetched page. The Travel Treatment Fund "
        "provides \"short-term financial assistance to offset some travel costs when traveling to "
        "cancer treatments. This includes expenses like fuel and taxi or public transit fares.\""),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://cancer.ca/en/living-with-cancer/how-we-can-help/transportation",
    amount_url="https://cancer.ca/en/living-with-cancer/how-we-can-help/transportation",
    eligibility_url="https://cancer.ca/en/living-with-cancer/how-we-can-help/transportation",
    apply_url="https://cancer.ca/en/living-with-cancer/how-we-can-help/transportation",
    contact_url="https://cancer.ca/en/living-with-cancer/how-we-can-help/transportation",
    last_verified_date=V, confidence="medium",
    notes=(
        "L041. ⚠ NAME CORRECTION: in Ontario it is the \"Driving Program\". \"Wheels of Hope\" appears "
        "on the Society's page ONLY under Manitoba, in a funding acknowledgement. Ship \"Driving "
        "Program\" and note \"Wheels of Hope\" as a legacy or other-province name so a family "
        "searching the old name still lands here. "
        "⚠ THE EXCLUSION CLAUSE IS THE MOST CONSEQUENTIAL FACT: the driving programme cannot take a "
        "wheelchair, and the passenger must be able to transfer independently or bring an adult escort "
        "to every appointment. ⭐ FOR A WHEELCHAIR USER THE TRAVEL TREATMENT FUND IS THE ANSWER — it "
        "pays for the taxi the volunteer car cannot be. Apply with the Travel Treatment Fund "
        "Application Form (its Section 6 says where to send it) plus \"a copy of a 'VOID' cheque or "
        "direct deposit form\" for direct deposit. It is \"available to people in Canada who are "
        "currently or will soon be undergoing cancer treatment.\" "
        "ROUTE CONFIRMED: \"Clients need to be referred to our volunteer driver program by a member of "
        "their healthcare team at the hospital or cancer clinic where they are receiving treatment.\" "
        "⚠ THE csl.cancer.ca RECORD IS GONE — do not cite it. "
        "⚠ CATCHMENT IS PROVINCE-GRAIN AND THE SOCIETY DISTINGUISHES NOTHING BELOW IT: the page says "
        "only \"Check your local programs or call an information specialist at 1-888-939-3333.\" "
        "serves_municipalities carries the nine so a London or Middlesex family sees it; that is a "
        "retrieval key, not a claim of a London-specific service. Area-uniform in the sense that the "
        "source distinguishes nothing below the province. Put the availability question to "
        "1-888-939-3333. "
        "NOT APPLICABLE HERE but easy to confuse: Air Daffodil is Northern Ontario, 100 km+ travel, "
        "tied to the Northern Health Travel Grant."),
)

P(  # L183
    program_id="prog_bgc_london_transit",
    name="BGC London Members' Transit to the Horton Street 50+ Centre",
    short_name="BGC London transit",
    plain_language_summary=(
        "A members-only, wheelchair-accessible ride from your home to one place: the Horton Street 50+ "
        "Centre at 184 Horton Street East in London. $3.50 a ride, or 10 trips for $35, with tickets "
        "sold at the Aquaplex booth. Three days' notice is needed to set up a regular trip, and "
        "non-members may use it once before joining. ⚠ As of August 2026 the service is at maximum "
        "capacity for members and non-members with a considerable waiting list — ask about current "
        "waits before counting on it. The gate is membership of a 50+ Centre, so for a Care Receiver "
        "under 50 this is simply not applicable."),
    jurisdiction="local_on", serves_municipalities=LON, administering_tier="",
    administering_body="BGC London (formerly the Boys and Girls Club of London) — a charity",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="50", age_max="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "⚠ NO DISABILITY HOOK IN THE ELIGIBILITY PROSE. The only published gate is membership of a "
        "\"50+ Centre\". The vehicle is wheelchair accessible, but vehicle accessibility is not an "
        "eligibility hook. ⇒ Marginal for a 0–65 Care Receiver: usable only from 50 to 65, and it goes "
        "to exactly one building. Do not present it as a general ride service."),
    typical_annual_value_notes=(
        "\"$3.50 per ride\", and \"Prepaid trips can be purchased at a cost of 10 Trips for $35\". "
        "Tickets at the Aquaplex booth."),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.bgclondon.ca/transit",
    amount_url="https://www.bgclondon.ca/transit",
    eligibility_url="https://www.bgclondon.ca/transit",
    apply_url="https://www.bgclondon.ca/transit",
    contact_url="https://www.bgclondon.ca/transit",
    last_verified_date=V, confidence="medium",
    notes=(
        "L183, low value to this population and shipped honestly. ⚠⚠ THE CAPACITY NOTICE IS AN "
        "OPERATIVE FACT, NOT CURRENCY EVIDENCE, verbatim: \"Note: We are at our maximum capacity for "
        "members and non-members transit service. As a result, our waiting list is considerable and "
        "wait times are longer than we would like them to be. We apologize and thank you in advance "
        "for your patience.\" A row describing an available ride service without this is wrong about "
        "the only thing that matters. Phrase as \"as of August 2026 the service is at maximum capacity "
        "with a considerable waiting list\" and re-check rather than treating it as permanent. "
        "MECHANICS: \"3 days notice is required to schedule a trip on a permanent basis.\" \"Tickets "
        "can be purchased at Aquaplex booth.\" \"Non-members may use the transit service one time "
        "before becoming a member.\" \"Our members-only transit service provides safe, friendly, and "
        "reliable transportation from your home to the Horton Street 50+ Centre… Transportation is "
        "wheelchair accessible and is scheduled at reliable times.\" "
        "⚠ CITY OF LONDON ONLY, and only a subset of it — the service picks up \"from your home\" and "
        "delivers to one address, so it is useful only to someone within BGC London's pickup area who "
        "wants to attend the Horton Street 50+ Centre. All eight Middlesex municipalities: NO. A "
        "Middlesex resident wanting a ride uses Middlesex County Connect or Four Counties Transit. "
        "184 Horton Street East, London. BGC London's main line is 519-434-9119 (not restated on the "
        "transit page itself)."),
)

# ─────────────────────────────────────────────────────────────────────────────
# VON MIDDLESEX-ELGIN — the remaining arms (follow the loc_von_hamilton pattern)
# ─────────────────────────────────────────────────────────────────────────────

P(  # L076
    program_id="prog_von_me_ssah_coordination",
    name="Special Services at Home — application help and service coordination (VON Middlesex-Elgin)",
    short_name="VON Middlesex-Elgin SSAH",
    plain_language_summary=(
        "VON's Middlesex-Elgin branch will help you apply for Special Services at Home — the "
        "provincial fund for a child with a developmental and/or physical disability up to age 18 — "
        "and then coordinate and deliver the services it buys. To be clear about who decides: MCCSS "
        "approves and funds SSAH; VON helps you apply and \"support you through every step of the "
        "process\", and then delivers. The money can pay for a worker to teach your child new skills "
        "or to give you respite. Phone the branch on 519-659-2273, option 0, or toll free "
        "1-866-559-5532, Monday to Friday 8:30 to 4:30."),
    jurisdiction="local_on",
    serves_municipalities="London|Strathroy-Caradoc|Thames Centre",
    administering_tier="",
    administering_body="VON Canada (Victorian Order of Nurses), Middlesex-Elgin branch — a charity; SSAH itself is approved and funded by MCCSS",
    program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
    age_min="0", age_max="17", gateway_program_id="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="developmental_disability|physical_disability",
    diagnosis_gate_notes=(
        "\"Our Special Services at Home Program (SSAH) provides personalized support for children with "
        "developmental and/or physical disabilities, up until the age of 18. This program is funded by "
        "Ontario's Ministry of Children, Community and Social Services to help the child learn new "
        "skills or abilities or to provide respite support for the family.\" Age gate 0–17, matching "
        "the carried prog_ssah."),
    typical_annual_value_notes=(
        "SSAH funding is provincial and allocated per approved plan (see the carried prog_ssah row). "
        "No fee for VON's coordination is published on any VON page loaded."),
    application_lifecycle="annual",
    overview_url="https://von.ca/en/von-care/family-supports-special-services-home",
    amount_url="https://www.ontario.ca/page/special-services-home",
    eligibility_url="https://von.ca/en/von-care/family-supports-special-services-home",
    apply_url="https://www.ontario.ca/page/special-services-home",
    contact_url="https://von.ca/en/locations/middlesex-elgin",
    last_verified_date=V, confidence="high",
    notes=(
        "L076. ⚠ THIS IS A LOCAL COORDINATION / FUND-DELIVERY ROW, NOT \"THE LOCAL DELIVERY AGENT FOR "
        "SSAH\" — that framing would send a family to the wrong door. MCCSS decides and funds "
        "(data/programs.csv already carries prog_ssah with administering_body MCCSS and apply_url "
        "ontario.ca/page/special-services-home). VON's own words are \"We can help you apply for this "
        "funding and support you through every step of the process\" and \"coordinate and support the "
        "delivery of eligible services\". The repo pattern to follow is "
        "prog_erinoak_ssah_fund_management / prog_clh_passport_ssah_fund_mgmt. "
        "⚠ THE POOL'S \"already_carried: No\" WAS WRONG FOR EVERY VON ROW IN THIS BATCH: "
        "data/local_resources.csv carries loc_von_hamilton and data/programs.csv carries five "
        "prog_von_hamilton_* rows. These London rows follow that established pattern "
        "(loc_von_middlesex_elgin + prog_von_me_*). "
        "⚠ CATCHMENT — NOT AREA-UNIFORM, and the two facts must be two sentences. The branch page: "
        "\"VON services are available in these Middlesex Elgin communities: Elgin · London · Strathroy "
        "· Thames Centre.\" So: City of London YES; Strathroy-Caradoc and Thames Centre YES; "
        "Middlesex Centre, Adelaide-Metcalfe, Lucan Biddulph, North Middlesex, Southwest Middlesex and "
        "Newbury are NOT in VON's published community list. SSAH ITSELF IS PROVINCE-WIDE, so a family "
        "in those six is eligible for the PROGRAMME; what is not established is that VON takes their "
        "file. Tell them the provincial programme reaches them, this coordinating agency's published "
        "communities do not name their township, and to ask VON directly and fall back to the MCCSS "
        "regional office. Every VON programme page carries the footnote \"Not all services and "
        "programs are available at all locations.\" "
        "WHAT THE MONEY IS FOR, verbatim: \"SSAH funding can be used to help your child learn new "
        "skills and develop new abilities… It can also be used to provide respite support, providing "
        "you a break…\" "
        "CONTACT: 100-1151 Florence St, London N5W 2M7; 519-659-2273 option 0; toll free "
        "1-866-559-5532 option 0; separate home-care line 1-866-865-6711; fax 519-659-6191; branch "
        "hours Mon–Fri 8:30–16:30 (a family calling outside those hours gets nothing). "
        "⚠ DO NOT SHIP the archived number 519-657-4570 as the branch line or the archived staff names "
        "(Eric Nigh ext. 22334; Claudia Gonzalez) — they come from 2023 Wayback captures of a page "
        "that no longer exists. (Note the separate, live-as-of-2025 FAMILY SUPPORTS INTAKE line "
        "carried on prog_von_me_passport_fund_mgmt.) "
        "PROVENANCE NOTE: this programme is not reachable from any London front page — it was found "
        "via the respiteservices.com closure notice → Wayback → VON's live site."),
)

P(  # L062
    program_id="prog_von_me_passport_fund_mgmt",
    name="Passport Fund Management (VON Middlesex-Elgin Family Supports)",
    short_name="VON Middlesex-Elgin Passport",
    plain_language_summary=(
        "If you have a Passport allocation and do not want to manage the money yourself, VON's "
        "Middlesex-Elgin Family Supports team will administer it for you. ⚠ Know the price before you "
        "choose: VON charges an 8% administrative fee, and it comes straight out of the allocation — "
        "on a $10,000 Passport allocation that is $800 of support not purchased. It is published in "
        "the service record and nowhere on the Passport agency's own pages. At least one other London "
        "agency does the same job for a different fee (Alice Saddy charges 10%), and you can also "
        "self-manage — so compare before you commit. Intake: 519-657-4570 ext. 22336 or ext. 22353."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="VON Canada (Victorian Order of Nurses), Middlesex-Elgin branch — a fund MANAGER, not the Passport agency",
    program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
    age_min="18", age_max="", gateway_program_id="prog_dso", is_gateway="false",
    is_means_tested="false", eligible_diagnosis_categories="developmental_disability",
    diagnosis_gate_notes=(
        "The gate is Passport eligibility itself, which runs through Developmental Services Ontario "
        "(adults 18+ with a developmental disability). This row is the fund-administration service "
        "sitting behind that determination, not a separate eligibility."),
    typical_annual_value_notes=(
        "⭐⭐ \"8% administrative fee\" — verbatim from the service record's Fees field, as published "
        "October 2025. It is charged against the family's Passport allocation. Carry it as \"as "
        "published October 2025\" and confirm on the intake line, because a percentage fee is exactly "
        "the kind of thing that changes."),
    application_lifecycle="annual",
    overview_url="https://www.southwesthealthline.ca/displayService.aspx?id=134727",
    amount_url="https://www.southwesthealthline.ca/displayService.aspx?id=134727",
    eligibility_url="https://www.southwesthealthline.ca/displayService.aspx?id=134727",
    apply_url="https://www.southwesthealthline.ca/displayService.aspx?id=134727",
    contact_url="https://von.ca/en/locations/middlesex-elgin",
    last_verified_date=V, confidence="medium",
    notes=(
        "L062 (the pool row's `name` field was a broken fragment of a prose heading — renamed here). "
        "⭐⭐ THE 8% FEE IS THE POINT OF THE ROW AND THE EXTRACTOR DROPPED IT. It appears nowhere on "
        "CSCN's or passportfunding.ca's pages. On a $10,000 allocation it is $800 of support not "
        "purchased. This is the class of operational fact this project exists to surface. "
        "⚠ DO NOT PRINT \"VON IS THE PASSPORT AGENCY.\" CSCN is the Passport funder/administering "
        "agency for the South West; VON is a fund MANAGER a family may CHOOSE. The record's own "
        "\"Related Service: Ontario. Ministry of Community and Social Services – Passport Program\" "
        "supports the brokerage reading. ⚠ The record still names the ministry by its pre-2018 name; "
        "it is MCCSS. "
        "⭐ COMPARE BEFORE COMMITTING: Alice Saddy Association charges 10% for agency-managed Passport "
        "(prog_alice_saddy_passport_fund_mgmt), and Salvation Army London Village offers the same "
        "service with an unpublished fee. A family has at least three options in London and should be "
        "told to compare — including self- or family-management, where Alice Saddy states no fee "
        "because the family keeps the bookkeeping. "
        "INTAKE: \"Call 519-657-4570 ext 22336 or ext 22353 for program intake\" — distinct from the "
        "branch switchboard 519-659-2273, and live on a record last updated 24 October 2025. Confirm "
        "on the phone. Address 1151 Florence St, Suite 100, London N5W 2M7; administration "
        "519-659-2273; toll-free 1-866-865-6711; fax 519-659-6191; wheelchair accessible; Mon–Fri "
        "8:30–16:30. Named managers on the record: Senior Manager, Community Support Services Cherry "
        "Groulx; Manager, Home and Community Care Eric Nigh. "
        "⚠ CATCHMENT — TWO FIRST-PARTY-ISH SOURCES DISAGREE. This record's Area Served is \"London, "
        "Middlesex and Elgin\" (all nine), which is BROADER than VON's own branch page (\"Elgin · "
        "London · Strathroy · Thames Centre\"). The honest answer: the Passport fund-management "
        "service is published as county-wide; VON's general service-community list is narrower. Tell a "
        "family in the other six townships that this service is listed for Middlesex and to confirm on "
        "the intake line — do not assert either version."),
)

P(  # L162
    program_id="prog_von_me_familyhome",
    name="Familyhome Program (VON Middlesex-Elgin)",
    short_name="VON Familyhome",
    plain_language_summary=(
        "A permanent shared-living arrangement: an adult with a developmental disability moves in with "
        "a screened host family and lives as part of that household. VON matches the person with a "
        "compatible family — \"This match is the cornerstone\" — and when a match is found there is a "
        "gradual transition until the person moves in, so this is not a placement you get next month. "
        "The criminal record check and interview are for the HOST family, not for the person moving "
        "in. VON's definition of family is deliberately broad: \"it could be a couple with children, a "
        "single person, or empty nesters.\" Ask the branch on 519-659-2273."),
    jurisdiction="local_on",
    serves_municipalities="London|Strathroy-Caradoc|Thames Centre",
    administering_tier="",
    administering_body="VON Canada (Victorian Order of Nurses), Middlesex-Elgin branch",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="18", age_max="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="developmental_disability",
    diagnosis_gate_notes=(
        "\"The Familyhome program matches adults with a developmental disability with a family looking "
        "to open their home… The Familyhome Program provides a safe, healthy and respectful home to "
        "individuals with developmental disabilities.\" Adults; 18+ implied by \"adults\", no upper "
        "bound published — carried as published rather than invented."),
    typical_annual_value_notes="Not published.",
    application_lifecycle="one_time",
    overview_url="https://von.ca/en/von-care/family-supports%3A-familyhome-program",
    amount_url="https://von.ca/en/von-care/family-supports%3A-familyhome-program",
    eligibility_url="https://von.ca/en/von-care/family-supports%3A-familyhome-program",
    apply_url="https://von.ca/en/locations/middlesex-elgin",
    contact_url="https://von.ca/en/locations/middlesex-elgin",
    last_verified_date=V, confidence="medium",
    notes=(
        "L162. ⚠ THE SCREENING IS THE HOST FAMILY'S, NOT THE CLIENT'S — verbatim: \"VON complete a "
        "screening process that includes a criminal reference check and a personal interview\", in a "
        "paragraph whose subject is \"a family's desire to welcome someone to live in their home\". A "
        "row that reads as though the client is criminal-record-checked would be wrong. "
        "THE MATCH IS THE PROGRAMME: \"Each client of our Familyhome program is matched with a "
        "compatible family. This match is the cornerstone… When a compatible match is found, a gradual "
        "transition occurs until the person moves in.\" "
        "⚠ ROUTE IS THIN, HONESTLY: there is no intake page, no form and no named coordinator — the "
        "only route is the branch switchboard. "
        "⚠ CATCHMENT — NOT AREA-UNIFORM. The programme page says \"Offered in the following locations: "
        "Middlesex-Elgin, Oxford\"; the branch page says which communities that means: \"Elgin · "
        "London · Strathroy · Thames Centre.\" City of London YES; Strathroy-Caradoc and Thames Centre "
        "YES; Adelaide-Metcalfe, Lucan Biddulph, Middlesex Centre, Newbury, North Middlesex and "
        "Southwest Middlesex NOT NAMED. Do not write \"Middlesex\" as though it were all eight. The "
        "universal VON footnote applies and belongs in the answer: \"Not all services and programs are "
        "available at all locations.\" "
        "A COMPARABLE MODEL IN THE COUNTY: Middlesex Community Living runs a Host Family Partner "
        "programme and Quad County Support Services runs the same room-and-board alternate-living "
        "model — worth naming together."),
)

P(  # L164
    program_id="prog_von_me_overnight_respite",
    name="Overnight and Weekend Respite (VON Middlesex-Elgin)",
    short_name="VON Middlesex-Elgin overnight respite",
    plain_language_summary=(
        "VON runs staffed overnight and weekend respite centres, and Middlesex-Elgin is one of the "
        "locations listed. Clients get meals, help with daily living and recreational and therapeutic "
        "activities, with a multi-disciplinary team monitoring how they are doing. ⚠ Two honest "
        "limits: this is a mixed-population service described as being for \"seniors, people with "
        "intellectual or cognitive challenges\" and others, so confirm it takes an adult under 65; and "
        "VON does not publish where the Middlesex-Elgin centre actually is, which for an overnight "
        "stay matters as much as whether you qualify. Ask the branch on 519-659-2273."),
    jurisdiction="local_on",
    serves_municipalities="London|Strathroy-Caradoc|Thames Centre",
    administering_tier="",
    administering_body="VON Canada (Victorian Order of Nurses), Middlesex-Elgin branch",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="18", age_max="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "\"people with intellectual or cognitive challenges\" — ⚠ A MIXED-POPULATION SERVICE, not a "
        "disability-only one. The title says respite; the eligibility says seniors-and-others. Confirm "
        "with the local branch that it takes an under-65 Care Receiver before relying on it."),
    typical_annual_value_notes="Not published for Middlesex-Elgin. ⚠ Do NOT import Hamilton's published figures or hours.",
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://von.ca/en/von-care/overnight-weekend-respite",
    amount_url="https://von.ca/en/von-care/overnight-weekend-respite",
    eligibility_url="https://von.ca/en/von-care/overnight-weekend-respite",
    apply_url="https://von.ca/en/locations/middlesex-elgin",
    contact_url="https://von.ca/en/locations/middlesex-elgin",
    last_verified_date=V, confidence="medium",
    notes=(
        "L164. ⚠⚠ NOT A DUPLICATE, BUT IT SHARES A PAGE WITH ONE THAT IS CARRIED. "
        "data/programs.csv already carries prog_von_hamilton_overnight_respite on this exact "
        "overview_url, verified 2026-08-20, including the operationally decisive Red Book fact "
        "\"Overnight stay is available for 24 hours starting at 4pm, seven days per week\". ⚠ THAT "
        "FACT IS HAMILTON'S, SOURCED FROM HAMILTON'S RED BOOK, AND MUST NOT BE COPIED ONTO A "
        "MIDDLESEX-ELGIN ROW without a Middlesex-Elgin source. This row is a sibling with its own thin "
        "contact and catchment, and it flags the shared page. "
        "LOCATION LIST, verbatim and complete: \"Offered in the following locations: Hamilton · "
        "Hastings Northumberland Prince Edward · Middlesex-Elgin · Napanee (Greater Napanee) · Oxford "
        "· Perth-Huron · Simcoe County · Sudbury.\" ⚠ Hamilton AND Simcoe County are both "
        "already-carried areas. "
        "WHAT A CLIENT GETS (the same national prose the Hamilton row quotes): \"Clients receive "
        "nutritious meals and help with activities of daily living and enjoy recreational and "
        "therapeutic activities. Clients are assisted by a multi-disciplinary team that monitors their "
        "progress.\" "
        "⚠ THE VON FOOTNOTE IS LOAD-BEARING HERE MORE THAN ANYWHERE: \"Not all services and programs "
        "are available at all locations.\" A national page listing Middlesex-Elgin is weaker evidence "
        "than a branch page would be, and there is no branch page for this service. "
        "⚠ CATCHMENT: the programme page says \"Middlesex-Elgin\"; the branch page says that means "
        "Elgin · London · Strathroy · Thames Centre. City of London: probably yes, subject to where "
        "the centre physically is (unpublished). Strathroy-Caradoc and Thames Centre: plausibly. The "
        "other six: not named. FOR AN OVERNIGHT RESIDENTIAL SERVICE, \"in the catchment\" AND \"can "
        "get there\" ARE DIFFERENT QUESTIONS and neither is settled by this page. Ship the catchment "
        "at branch level and the location as unknown."),
)

P(  # L170
    program_id="prog_von_me_strathroy_adult_day",
    name="Adult Day Program and Overnight Respite Beds — VON Middlesex-Elgin, Strathroy Office",
    short_name="VON Strathroy adult day",
    plain_language_summary=(
        "A weekday adult day programme in Strathroy for older adults and adults with disabilities who "
        "need physical, social or emotional support — with a Snoezelen multi-sensory room, a secured "
        "environment for anyone at risk of wandering, and help with meals, health care, medication, "
        "mobility and incontinence. It also holds THREE overnight respite beds, available to "
        "registered clients up to four times a month — that cap is the whole planning constraint for a "
        "caregiver. There is a daily fee plus extras for transport and bathing; the amounts are not "
        "published, so ask. ⚠ You do not phone DSO for this one: the route is Ontario Health atHome "
        "South West, and a care coordinator assesses the need. 274 Head St N, Strathroy, "
        "519-245-3170."),
    jurisdiction="local_on", serves_municipalities="Adelaide-Metcalfe|Strathroy-Caradoc",
    administering_tier="",
    administering_body="VON Canada (Victorian Order of Nurses), Middlesex-Elgin branch — Strathroy office",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="18", age_max="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "\"Older adults and adults with disabilities, who need physical, social, or emotional supports "
        "* Ontario Health atHome care coordinators assess the needs of applicants.\" Not seniors-only, "
        "so in scope — but a mixed-population service."),
    typical_annual_value_notes=(
        "\"Set fee per day * additional fee for transportation and bathing\" — ⚠ THE AMOUNT IS NOT "
        "PUBLISHED. Ship \"there is a daily fee plus extras for transport and bathing; ask what they "
        "are\", never a number."),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.southwesthealthline.ca/displayService.aspx?id=10848",
    amount_url="https://www.southwesthealthline.ca/displayService.aspx?id=10848",
    eligibility_url="https://www.southwesthealthline.ca/displayService.aspx?id=10848",
    apply_url="https://www.southwesthealthline.ca/displayService.aspx?id=10848",
    contact_url="https://von.ca/en/locations/middlesex-elgin",
    last_verified_date=V, confidence="medium",
    notes=(
        "L170. ⚠ THE RESPITE OFFER WAS IN THE POOL ROW'S TITLE AND IN NONE OF ITS FIELDS, and it "
        "carries a hard limit: \"Three overnight respite beds available for registered clients (four "
        "times per month).\" Three beds, registered clients only, capped at four times a month — for a "
        "caregiver that cap is the whole planning constraint. "
        "⭐ A SNOEZELEN ROOM: \"Snoezelen room used by day program and overnight respite clients\" — "
        "directly relevant to a developmental-disability population and absent from the pool row. "
        "SERVICE INVENTORY, which tells a caregiver whether their person can actually be accommodated: "
        "overnight respite · meal · health care assistance · medication assistance · mobility "
        "assistance · incontinence care · SECURED ENVIRONMENT (matters for anyone at risk of "
        "wandering) · transportation. "
        "⚠ THE ROUTE IS ONTARIO HEALTH ATHOME SOUTH WEST, NOT DSO — \"Contact the Ontario Health "
        "atHome South West area.\" Two different front doors for two different systems, and mixing "
        "them up costs a family weeks. "
        "⚠ CATCHMENT: \"Area Served: Strathroy ; Adelaide-Metcalfe (Rural Middlesex) and area\" — the "
        "ONLY source in this whole sweep that names Adelaide-Metcalfe. Middlesex Centre, Lucan "
        "Biddulph, North Middlesex, Southwest Middlesex, Newbury and Thames Centre are NOT NAMED, but "
        "the record says \"and area\" and the real gate is an Ontario Health atHome care-coordinator "
        "assessment whose boundary is the home-care region, not the municipality. Write it as "
        "\"Strathroy and Adelaide-Metcalfe named; elsewhere in the county, ask your care coordinator.\" "
        "CITY OF LONDON: NOT NAMED — a London family's nearer equivalent is Dearness "
        "(prog_london_dearness_adult_day), reached through the SAME door (Ontario Health atHome), so "
        "the two rows are alternatives on one referral and should cross-reference. "
        "⚠ NEWBURY: the London crosswalk carries BOTH South West and Erie St. Clair. For a family in "
        "the far south-west of the county do NOT assert a home-care region — route them to the "
        "province's postal-code lookup. "
        "CAREGIVER PURPOSE, first-party: \"helps to support family caregivers who provide day-to-day "
        "care.\" CONTACT: 274 Head St N, Strathroy N7G 4L7 (at Kittridge Ave E); 519-245-3170; "
        "wheelchair accessible; administration Mon–Fri 8am–4pm; Program Supervisor Meghan Lee. Record "
        "last completely updated 24 September 2025 — a maintenance stamp."),
)


# ─────────────────────────────────────────────────────────────────────────────
# AGENCY AND CHARITY PROGRAMMES
# ─────────────────────────────────────────────────────────────────────────────

P(  # L089
    program_id="prog_alice_saddy_passport_fund_mgmt",
    name="Passport Fund Management (Alice Saddy Association)",
    short_name="Alice Saddy Passport",
    plain_language_summary=(
        "Alice Saddy will administer your Passport funding for you — \"We look after Passport One and "
        "charge a 10% fee for this service.\" That 10% comes out of the allocation. The alternative is "
        "on the same page and costs nothing: keep the money individual- or family-managed, and Alice "
        "Saddy will still help you find and hire staff — job postings, interviews, screening, "
        "training, mentoring and templates — because \"the role of managing finances remains with the "
        "individual/family.\" ⚠ Compare before you choose: VON Middlesex-Elgin does the same job for "
        "8%. You reach Passport itself through Developmental Services Ontario, and there is a waiting "
        "list DSO manages. 519-433-2801."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Alice Saddy Association — a charity (Charitable Registration #10669 9903 RR0001); Passport itself is MCCSS",
    program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
    age_min="18", age_max="", gateway_program_id="prog_dso", is_gateway="false",
    is_means_tested="false", eligible_diagnosis_categories="developmental_disability",
    diagnosis_gate_notes=(
        "The gate is Passport eligibility, determined by Developmental Services Ontario for adults "
        "with a developmental disability. Passport is \"financial assistance to adults with "
        "developmental disabilities\" — an adult (18+) service, in scope 18–65."),
    typical_annual_value_notes=(
        "\"We look after Passport One and charge a 10% fee for this service.\" That is a 10% "
        "administration charge against the family's Passport allocation for agency-managed funding. "
        "THE ALTERNATIVE IS STATED ON THE SAME PAGE WITH NO FEE: individual/family-managed, where "
        "Alice Saddy \"can help in engaging independent contractors… creating and circulating "
        "individualized job postings, organizing interviews, screening potential applicants, training, "
        "mentoring\" and provides templates, because \"the role of managing finances remains with the "
        "individual/family.\""),
    application_lifecycle="annual",
    overview_url="https://www.alicesaddy.com/ourservices",
    amount_url="https://www.alicesaddy.com/ourservices",
    eligibility_url="https://www.alicesaddy.com/ourservices",
    apply_url="https://www.alicesaddy.com/ourservices",
    contact_url="https://www.alicesaddy.com/who-we-are",
    last_verified_date=V, confidence="high",
    notes=(
        "L089. ⭐ THE 10% FEE WAS MISSING FROM THE POOL ROW'S COST FIELD ENTIRELY and it is "
        "decision-changing. Pair it with VON Middlesex-Elgin's 8% "
        "(prog_von_me_passport_fund_mgmt) and with self-management at no fee — a family choosing a "
        "Passport administrator in this area has at least three options and different prices, and "
        "nobody publishes the comparison. "
        "ROUTE: \"Families must apply through Developmental Services Ontario. Once an assessment is "
        "complete, individuals who require government funded developmental services will be placed on "
        "a waiting list. This list is managed by Developmental Services Ontario.\" "
        "WHAT PASSPORT CAN PAY FOR, quoted from this page and useful independently of the agency: "
        "community participation and daily-living activities; fees and supplies for programs and "
        "classes (literacy, cooking, financial, computer skills); admission to community events, clubs "
        "and recreational memberships; employment training and supports; transportation costs for "
        "activities; the wage and fees of a support worker; RESPITE FOR CAREGIVERS — \"day, evening, "
        "weekend at home, or out-of-home\"; person-directed planning purchased from independent "
        "facilitators or a developmental service agency; and administration — \"Employment Insurance, "
        "WSIB premiums and CPP contributions… bank fees, bookkeeping costs, fees for scheduling "
        "support workers.\" "
        "⚠ CATCHMENT IS NOT GEOGRAPHICALLY STATED FOR THIS ARM AT ALL — the practical gate is DSO's "
        "own region (South West), not a municipal line. serves_municipalities carries the nine on that "
        "basis. See loc_alice_saddy for the per-arm catchment, which differs sharply between arms. "
        "519-433-2801; info@alicesaddy.com; London, Ontario."),
)

P(  # L048 arm 1
    program_id="prog_phss_overnight_respite",
    name="Overnight Respite (PHSS — Medical and Complex Care in Community)",
    short_name="PHSS overnight respite",
    plain_language_summary=(
        "Overnight respite in a community home with 24/7 specialised support, for adults who are "
        "medically fragile and technologically dependent — including people who are vent-dependent — "
        "living at home with their families. Short-term stays of 4 to 7 days, scheduled in advance, at "
        "$15 a night, with help with daily living, personal care, medical health, and wellness and "
        "safety. Service is available in English, French and American Sign Language, with French "
        "reception and French programming on request. ⚠ Two gates: it is for people who \"cannot "
        "access any other overnight respite service\", so expect to be asked what else you have tried; "
        "and the route is Ontario Health atHome, not self-referral."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="PHSS — Medical and Complex Care in Community (a charity)",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="18", age_max="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="physical_disability|developmental_disability",
    diagnosis_gate_notes=(
        "\"Adults considered medically fragile and technologically dependent, including those who are "
        "vent-dependent, who live at home with their families and cannot access any other overnight "
        "respite service.\" ⚠ THE EXCLUSION CLAUSE IS A GATE, NOT COLOUR — a family will be asked what "
        "else they have tried (VON overnight respite, Salvation Army, Four Counties)."),
    typical_annual_value_notes="$15 per night. \"short-term stays of 4-7 days available on a scheduled basis.\" Daily, 24 hours.",
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.southwesthealthline.ca/displayservice.aspx?id=164678",
    amount_url="https://www.southwesthealthline.ca/displayservice.aspx?id=164678",
    eligibility_url="https://www.southwesthealthline.ca/displayservice.aspx?id=164678",
    apply_url="https://www.southwesthealthline.ca/displayservice.aspx?id=164678",
    contact_url="https://www.southwesthealthline.ca/displayservice.aspx?id=164678",
    last_verified_date=V, confidence="medium",
    notes=(
        "L048, arm 1 of 2. ⚠ THE TWO PHSS ARMS ARE SPLIT INTO TWO ROWS BECAUSE EVERY OPERATIONAL FIELD "
        "DIFFERS — fee ($15/night vs free), hours (24h vs Mon–Fri 8–4), length of stay, area served "
        "and eligibility. A family told \"PHSS, $15 a night\" when they need weekday day supports has "
        "the wrong programme and the wrong price. See prog_phss_day_respite. "
        "⭐ LANGUAGES — AND ONLY ON THIS ARM: \"English * French * American Sign Language (ASL)\", with "
        "\"French reception; French programming available upon request.\" The day-programme record "
        "lists English and French but NOT ASL. For a Deaf family that difference is the whole answer. "
        "WHAT IT DOES: \"Overnight respite services provided in a community-based setting with 24/7 "
        "specialized support * short-term stays of 4-7 days available on a scheduled basis * "
        "assistance provided with daily living, personal care, medical health, and wellness and "
        "safety.\" "
        "⚠ ROUTE IS CARE-COORDINATOR-GATED: \"Contact Ontario Health atHome.\" There is no "
        "self-referral path published. "
        "⚠ CATCHMENT: \"Bruce County, Grey County, Huron County, Oxford County, Perth County, Elgin, "
        "Lambton, and Middlesex.\" All eight Middlesex municipalities are explicit. LONDON IS NOT "
        "NAMED SEPARATELY — almost certainly served (London sits inside the Middlesex census division "
        "and the centre is at 620 Colborne St IN LONDON), but say it is inferred rather than "
        "published. "
        "⚠ ACCESS CAVEAT: delivered at 620 Colborne St in central London, and for a medically fragile "
        "adult the transport question is larger than for anyone else in this batch. Neither record "
        "mentions transport. "
        "Records updated 2026-03-18 (organisation record 2026-04-16)."),
)

P(  # L048 arm 2
    program_id="prog_phss_day_respite",
    name="Day Respite and Adult Day Program (PHSS — Medical and Complex Care in Community)",
    short_name="PHSS day program",
    plain_language_summary=(
        "A free, centre-based weekday day programme in London for adults with physical disabilities "
        "and complex medical needs who are no longer eligible for educational supports — in other "
        "words, the \"school has ended, now what\" answer for a young adult with high medical needs. "
        "Monday to Friday, 8 a.m. to 4 p.m., with individually-designed support in all areas including "
        "activities of daily living, leisure and social activities and community participation. The "
        "route is Ontario Health atHome, not self-referral. It serves London and Middlesex, both "
        "explicitly. 620 Colborne St, Unit 101, London, 519-660-6635."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="PHSS — Medical and Complex Care in Community (a charity)",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="18", age_max="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="physical_disability",
    diagnosis_gate_notes=(
        "\"Adults with physical disabilities and complex medical needs who are no longer eligible for "
        "educational supports and live at home with their families.\" ⚠ THE \"NO LONGER ELIGIBLE FOR "
        "EDUCATIONAL SUPPORTS\" CLAUSE IS A TRANSITION-TO-ADULTHOOD TRIGGER — this is a 21+ landing "
        "place, and it is exactly the moment families most need to be told something exists."),
    typical_annual_value_notes="FREE. Monday to Friday, 8am–4pm.",
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12137",
    amount_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12137",
    eligibility_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12137",
    apply_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12137",
    contact_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12137",
    last_verified_date=V, confidence="medium",
    notes=(
        "L048, arm 2 of 2. See prog_phss_overnight_respite — the two arms differ on fee, hours, length "
        "of stay, area served and eligibility, and merging them would give a family the wrong "
        "programme at the wrong price. "
        "WHAT IT DOES: \"Centre-based day supports for adults with physical disabilities and complex "
        "medical needs * individually-designed support and assistance provided in all areas, including "
        "activities of daily living, leisure and social activities, as well as community "
        "participation.\" "
        "⚠ ROUTE: \"Contact Ontario Health atHome.\" No self-referral path is published. "
        "⚠ LANGUAGES: English and French — but NOT ASL. The overnight arm lists ASL and this one does "
        "not; do not carry ASL across. "
        "CATCHMENT: \"London and Middlesex\" — both explicitly, all nine. Area-uniform on the "
        "published catchment, but the programme is delivered at 620 Colborne St in central London and "
        "neither record mentions transport, which for this population is the binding practical "
        "question. "
        "CONTACT: 620 Colborne St, Unit 101, London N6B 3R9; 519-660-6635; info@phsscommunity.com; "
        "Bailey Dawson, Family and Community Supports Associate, baileyd@phsscommunity.com. Records "
        "updated 2026-03-18 (organisation record 2026-04-16)."),
)

P(  # L050
    program_id="prog_hutton_house_day_break",
    name="Day Break (Hutton House) — day programme for young adults with complex needs",
    short_name="Hutton House Day Break",
    plain_language_summary=(
        "The \"school ends at 21, then what\" answer for London and Middlesex, and it explicitly covers "
        "the county. Day Break is a weekday programme, 9 to 4, at 140 Ann Street in London for adults "
        "18+ who live at home with family and need 24-hour care or support — fitness, health and "
        "wellness, life-skills training, literacy, peer support and community outings in the "
        "programme's own wheelchair-accessible van. The building has lifts and lift tracks throughout, "
        "two large accessible bathrooms, a Snoezelen room, a spa room, a computer lab and a community "
        "garden. ⚠ It is NOT simply free: you can attend up to 20 hours a week of FUNDING through "
        "Ontario Health atHome, which means an assessment first (519-473-2222), and Hutton House sells "
        "additional hours if there is space. There is currently a wait list, and you cover lunch and "
        "your own transport. Ask for the Intake Specialist on 519-472-6381 or hhservices@huttonhouse.com."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Hutton House (a charity)",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="18", age_max="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="physical_disability|developmental_disability|intellectual_disability",
    diagnosis_gate_notes=(
        "⚠ THE FIRST-PARTY ELIGIBILITY IS NARROWER THAN THE INDEX RECORD'S, and both are quoted. INDEX "
        "RECORD: \"must required 24-hour care or support due to physical, cognitive, or developmental "
        "disability * must no longer be eligible for educational support.\" FIRST-PARTY: \"Must live "
        "at home with your family or caregiver · Reside in London or Middlesex County · Require 24 "
        "hour care or support due to physical or physical/cognitive/intellectual disability · Are not "
        "attending high school · Are at least 18 years of age.\" THE FIRST-PARTY WORDING REQUIRES A "
        "PHYSICAL COMPONENT — a young adult with a developmental disability and no physical care needs "
        "may not qualify. And \"are not attending high school\" is the actual, checkable test."),
    typical_annual_value_notes=(
        "⚠ \"FREE\" IS WRONG AND THE CORRECTION MATTERS. The index record says \"Free for up to 20 "
        "hours per week * additional hours may be available for a fee.\" THE FIRST-PARTY PAGE SAYS: "
        "\"Individuals can attend Day Break up to 20 hours of funding per week through Ontario Health "
        "@Home. Additional hours may be available for a fee through Hutton House. Fee for service is "
        "offered if space is available.\" It is not free — it is FUNDED, and the funding is allocated "
        "by Ontario Health atHome after an assessment. Two costs the family carries either way: "
        "\"Individuals are responsible for their own lunch and transportation to and from Hutton "
        "House.\""),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://huttonhouse.com/respite",
    amount_url="https://huttonhouse.com/respite",
    eligibility_url="https://huttonhouse.com/respite",
    apply_url="https://huttonhouse.com/respite",
    contact_url="https://huttonhouse.com/respite",
    last_verified_date=V, confidence="medium",
    notes=(
        "L050. ⚠⚠ THE ACCESS GATE IS THE CORRECTION: a family told \"free, call Hutton House\" hits a "
        "gate they did not know existed. The hours come through Ontario Health atHome (519-473-2222) "
        "after a care-coordinator assessment; Hutton House sells additional hours if space allows. "
        "⚠ THERE IS A WAITLIST, stated plainly: \"Please note that currently, the Day Break Program "
        "has a wait list.\" Phrase as \"the programme maintains a waiting list; ask the Intake "
        "Specialist about current wait times.\" "
        "⚠ CONTACT CORRECTION, both sides: the index record gives \"519-472-6381 ext 1301 · "
        "daybreak@huttonhouse.com\"; NEITHER appears on the live first-party page, which gives "
        "\"519-472-6381 · hhservices@huttonhouse.com · 654 Wonderland Road North\" and says \"contact "
        "our Intake Specialist below or fill out the contact form.\" ⚠ TWO ADDRESSES, both real: THE "
        "PROGRAMME RUNS AT 140 ANN STREET; the organisation is at 654 Wonderland Road North. "
        "⭐ FACILITY DETAIL, genuinely decision-relevant: \"Day Break has its own wheelchair-accessible "
        "van\" for outings; \"Two large accessible bathrooms · Open leisure areas · Lifts and lift "
        "tracks throughout · A computer lab · Snoezelen room · Spa room · Games and crafts area · "
        "Large, open kitchen · Community garden.\" Objectives include OT/PT, massage, literacy, cooking "
        "and nutrition, personal care, laundry, personal safety, bowling and shopping. Monday to "
        "Friday 9am–4pm. "
        "CATCHMENT: City of London YES, all eight Middlesex municipalities YES, first-party — one of "
        "very few adult day programmes in this batch whose own eligibility names Middlesex County. ⚠ "
        "BUT THE ANSWER IS NOT THE SAME IN PRACTICE: a county family must solve transport to 140 Ann "
        "Street themselves (London Transit's specialized transit does not serve the eight), and the "
        "funded hours come through Ontario Health atHome — South West for seven of the eight, but "
        "NEWBURY SITS IN ERIE ST. CLAIR. Do not state a home-care region for a Newbury family; route "
        "them to the province's postal-code router."),
)

P(  # L139
    program_id="prog_ldsa_therapy_bursary",
    name="Therapy Bursary (London Down Syndrome Association)",
    short_name="LDSA therapy bursary",
    plain_language_summary=(
        "The London Down Syndrome Association gives out ten bursaries a year, up to $500 each, to "
        "offset the cost of PRIVATE therapy for a person with Down syndrome — speech, occupational, "
        "physical, behavioural or music therapy, and other approved therapies. ⭐ There is no age "
        "restriction, so an adult with Down syndrome can apply, not just a child. Applications open 1 "
        "June and close 31 August each year; the Board reviews in September and tells recipients in "
        "October. Ten bursaries across five counties means the odds are real, not nominal — \"Submitting "
        "an application does not guarantee a bursary award.\" The eligibility clause lists Elgin, "
        "Huron, Middlesex, Oxford and Perth Counties; if you live in the City of London, apply anyway "
        "and say so — the association's own mission names London. Guidelines and the form are at "
        "ldsa.ca/pages/bursary."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="London Down Syndrome Association — a volunteer-run registered charity (BN 86694 2493 RR 0001)",
    program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
    is_gateway="false", is_means_tested="false", eligible_diagnosis_categories="intellectual_disability",
    diagnosis_gate_notes=(
        "Diagnosis IS the eligibility: \"No age restriction — open to individuals of all ages with a "
        "Down syndrome diagnosis.\" Residency test: \"Must reside in Elgin, Huron, Middlesex, Oxford, "
        "or Perth County.\" Applications accepted once per year."),
    typical_annual_value_low="0", typical_annual_value_high="500",
    typical_annual_value_notes=(
        "10 bursaries per year · $500 maximum per recipient. Covers \"Speech therapy · Occupational "
        "therapy · Physical therapy · Behavioural therapy · Music therapy · Other approved "
        "therapies\", \"including but not limited to\". ⚠ MUSIC THERAPY is named only on the dedicated "
        "bursary page, not in the resources-page summary. \"All decisions are made at the sole "
        "discretion of the LDSA Board of Directors. Submitting an application does not guarantee a "
        "bursary award.\""),
    application_lifecycle="annual",
    overview_url="https://ldsa.ca/pages/bursary",
    amount_url="https://ldsa.ca/pages/bursary",
    eligibility_url="https://ldsa.ca/pages/bursary",
    apply_url="https://ldsa.ca/pages/bursary",
    contact_url="https://ldsa.ca/",
    last_verified_date=V, confidence="high",
    notes=(
        "L139. ⭐ A DATED, DEADLINE-BEARING, DOLLAR-VALUED LOCAL FUND that exists on no municipal, CMSM "
        "or index surface in this area. "
        "⚠ URL: the working path is /pages/bursary. /pages/bursaries 404s even though the site's own "
        "footer links to \"Bursaries\", and /pages/resources carries only a summary. A finder trusting "
        "the nav label would record a dead programme. ldsa.ca is the ONLY live domain — "
        "londondownsyndrome.ca, londondsa.ca, londondownsyndromeassociation.ca, ldsa.on.ca and "
        "downsyndromelondon.ca all fail to resolve. "
        "⚠ THE APPLICATION WINDOW IS ANNUAL AND MUST BE PHRASED AS RECURRING: applications open 1 June "
        "and close 31 AUGUST each year; \"September — the Board reviews all applications\"; \"October "
        "— recipients notified… by email\". Never write \"applications opened in June\" or "
        "\"closed\" — write the recurring cycle and the next close date. "
        "⚠⚠ THE TWO FIRST-PARTY STATEMENTS DISAGREE ABOUT THE CITY OF LONDON, AND THE DISAGREEMENT "
        "RUNS THE OPPOSITE WAY TO THIS AREA'S USUAL FAILURE MODE. The BURSARY ELIGIBILITY CLAUSE — the "
        "operative one for the money — says \"Must reside in Elgin, Huron, Middlesex, Oxford, or Perth "
        "County.\" London is a SEPARATED CITY and is legally not part of Middlesex County, so read "
        "literally a London family is out. The ABOUT-PAGE MISSION says the LDSA serves \"all "
        "individuals and families living with Down syndrome in London and the surrounding counties\", "
        "and the organisation is named for London, registered in London and has a London PO box. Ship "
        "it as \"London families should apply and say so\" and put the question in the phone ledger — "
        "DO NOT let a London family self-screen out of a $500 bursary on a drafting artifact. All "
        "eight Middlesex municipalities: YES, unambiguously, as \"Middlesex County\". Also served: "
        "Elgin, Huron, Oxford and Perth. "
        "FUNDING MODEL, and it matters for expectations: \"No government funding. We operate entirely "
        "on community support — donations, fundraising, and the generosity of our neighbours.\" "
        "ORIGIN, and it links to CPRI: \"The London Down Syndrome Association began as a Parent "
        "Support Group through the CPRI in 1983.\" "
        "CONTACT: PO Box 52022 Commissioners RD, London ON N6C 0A1; 1-888-376-7008; info@ldsa.ca. "
        "Currency: \"© 2026, London Down Syndrome Association\"; a 2026-dated programme; a full named "
        "board of twelve."),
    funding_period_rules=(
        "One application per person per year. Window: 1 June – 31 August each year. June — applications "
        "open. September — the Board reviews all applications. October — recipients notified by email. "
        "Ten bursaries available annually across five counties; a decision is discretionary and an "
        "application does not guarantee an award."),
)

P(  # L126
    program_id="prog_london_track3_snow_school",
    name="London Track 3 Adaptive Snow School",
    short_name="London Track 3",
    plain_language_summary=(
        "Volunteer-instructor adaptive ski and snowboard lessons for people with physical and/or "
        "intellectual challenges, run at Boler Mountain in Byron, London. The programme costs $300, "
        "and you can reduce that by raising money for the Halloween Haunting Fun Run. ⚠ Registration "
        "does not guarantee a spot — the school is limited by how many volunteer instructors it has — "
        "but the other half of that sentence is the reassuring one: \"If there are not enough "
        "instructors to meet the needs and numbers of registered students, refunds will be provided.\" "
        "Registration opens 1 October at 9 a.m. for the coming season. Phone 226-289-2943 to confirm "
        "the date and the fee before you rely on them."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="London Track 3 Adaptive Snow School — a volunteer-run charity, in partnership with Boler Mountain",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="physical_disability|intellectual_disability",
    diagnosis_gate_notes=(
        "Adaptive instruction by design, with an explicit \"physical and/or intellectual challenges\" "
        "clause on the Students page. The teaching-resources shelf corroborates it: \"Autism Awareness "
        "videos, CSIA documentation and videos, CADS information and Canadian Ski Council videos\" "
        "(CADS = Canadian Adaptive Snowsports). No age range is published for the London club."),
    typical_annual_value_notes=(
        "$300 for the programme, paid by credit card during registration. \"Students can save on their "
        "registration fees by raising money for the Halloween Haunting Fun Run.\""),
    application_lifecycle="annual",
    overview_url="https://www.londontrack3.ca/",
    amount_url="https://www.londontrack3.ca/",
    eligibility_url="https://www.londontrack3.ca/page/show/8088372-students",
    apply_url="https://www.londontrack3.ca/",
    contact_url="https://www.londontrack3.ca/",
    last_verified_date=V, confidence="medium",
    notes=(
        "L126. ⚠⚠ TIMING — THE TWO PAGES DISAGREE IN TENSE AND THE ROW MUST NOT SAY REGISTRATION IS "
        "OPEN. The home page says \"Registration opened on October 1, 2025\"; the Students page says "
        "\"Registration is set to open October 1st at 9AM\" with no year. Phrase as \"registration for "
        "the coming season opens 1 October at 9:00 a.m.; the site still shows the previous season's "
        "wording — call 226-289-2943 to confirm the date and fee before relying on them.\" "
        "⚠ THE CAPACITY CAVEAT NEEDS BOTH HALVES: \"Registration does not guarantee a spot in the "
        "program. We are limited by how many volunteers we have\" AND \"If there are not enough "
        "instructors to meet the needs and numbers of registered students, refunds will be provided.\" "
        "A family risking $300 needs the second sentence too. "
        "VENUE: Boler Mountain, in Byron, City of London — \"Enhancing our partnership with the Boler "
        "Mountain and other partner community groups.\" That converts an unstated catchment into a "
        "knowable location. "
        "⚠ CATCHMENT: City of London YES in practice. The eight Middlesex municipalities are NOT "
        "EXCLUDED and NOT NAMED — no residency test is published anywhere, so serves_municipalities "
        "carries the nine and the row says the school is at Boler Mountain. For a Lucan, Ilderton, "
        "Komoka or Mount Brydges family that is a short drive; for a Newbury family it is not. THE "
        "BINDING GATES ARE $300, INSTRUCTOR AVAILABILITY AND GETTING TO BYRON — not municipality. "
        "CONTACT: 226-289-2943 (a published phone number does exist — the pool row's \"fails the "
        "verifiable-contact test\" is wrong). TVCC's recreation list also gives 519-657-2554."),
)

P(  # L148
    program_id="prog_sj_hospice_community_care",
    name="Community and Supportive Care (St. Joseph's Hospice of London) — volunteer visiting, respite, counselling and bereavement",
    short_name="SJ Hospice community care",
    plain_language_summary=(
        "The non-residential half of St. Joseph's Hospice: free volunteer visiting, respite for "
        "caregivers, counselling and spiritual care, complementary therapies, and bereavement support "
        "— and you do not need a referral. Volunteers do companionship in the home (conversation, "
        "reading, films, legacy work like photo albums and videos) and outings in the community "
        "including TRIPS TO APPOINTMENTS. Bereavement support is open if you are \"grieving the loss of "
        "someone due to illness in the past two years\". Everything is free. There is a confidential "
        "intake process to match you with the right volunteer, so it is not same-day. ⚠ The published "
        "gate is \"If you're 18 or older and live in London\" — the residence takes Middlesex, these "
        "community programmes publish a London residency line. Phone 519-931-3474 and ask; the website "
        "calendar is years out of date, so never rely on the dates it shows."),
    jurisdiction="local_on", serves_municipalities=LON, administering_tier="",
    administering_body="St. Joseph's Hospice of London (a charity)",
    program_type="direct_service", acquisition_model="entitlement",
    age_min="18", age_max="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "Terminal illness, or bereavement following an illness. Verbatim: \"Living with a terminal "
        "illness can be an isolating experience and caring for someone can be challenging for a loved "
        "one. Our Volunteer Visiting Program provides companionship, comfort, and practical support "
        "for the person living with a terminal illness as well as respite care for their caregivers "
        "and family.\" Bereavement: \"Whether you're living with a terminal illness or grieving the "
        "loss of someone due to illness in the past two years.\" ⚠ 18+ FOR THE COMMUNITY PROGRAMMES — "
        "published, explicit, and the opposite of the residence. A grieving 14-year-old in London is "
        "outside this gate. (The charity does run some child-facing grief resources — a donated "
        "memory-making wagon described in a 2025 post — but that is a resource, not an enrolled "
        "programme, and it does not contradict the 18+ line.)"),
    typical_annual_value_notes="\"All programs are offered at no cost, thanks to the generosity of our donors.\"",
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.sjhospicelondon.com/hospice-programs",
    amount_url="https://www.sjhospicelondon.com/hospice-programs",
    eligibility_url="https://www.sjhospicelondon.com/hospice-programs",
    apply_url="https://www.sjhospicelondon.com/hospice-programs",
    contact_url="https://www.sjhospicelondon.com/hospice-programs",
    last_verified_date=V, confidence="medium",
    notes=(
        "L148. ⚠⚠ THIS IS THE SHARPEST CITY/COUNTY DIVERGENCE IN THE BATCH, and it is INSIDE ONE "
        "CHARITY. The RESIDENCE takes London and Middlesex; the COMMUNITY programmes publish \"If "
        "you're 18 or older and live in London.\" A family in Strathroy-Caradoc, Glencoe, Parkhill, "
        "Dorchester, Lucan, Arva, Newbury or Adelaide-Metcalfe can be admitted to the residence and is "
        "outside the published catchment for home visiting, respite, bereavement, counselling and the "
        "wellness groups. THE BITE IS WORST EXACTLY WHERE IT SHOULD BE LEAST: four Middlesex "
        "municipalities have no transit at all, and the service gated out is the one whose volunteers "
        "drive people to appointments. ⚠ DO NOT resolve this by telling a Middlesex family they are "
        "\"part of London\" — tell them the residence is open to them, the community programmes "
        "publish a London-residency line, and give them 519-931-3474 to ask. Nobody has phoned to test "
        "whether the London line is enforced or is boilerplate; given the residence takes Middlesex it "
        "is plausibly a drafting error, but we ship what the source publishes. PHONE LEDGER item. "
        "⚠⚠ A CURRENCY TRAP THAT IS THE STRONGEST ARGUMENT IN THIS BATCH FOR \"A LIVE PAGE CAN BE THE "
        "STALE SOURCE\": /hospice-programs renders a live-looking events list under a link labelled "
        "\"September Calendar\" whose entries are all from 2022 — H.E.A.L., Mon 31 Oct 2022 to Mon 5 "
        "Dec 2022; Practicing Self-Compassion, Tue 18 Oct 2022 to Tue 22 Nov 2022 — complete with "
        "working \"Google Calendar / ICS\" add buttons. Nearly four years stale and still offering to "
        "add itself to your calendar. SHIP THE PROGRAMME NAMES AND THE PHONE LINE, NEVER THE DATES. If "
        "a date is wanted: \"programme dates on the website are not maintained — phone 519-931-3474 "
        "for the current calendar.\" "
        "THE FIVE STREAMS, named: Groups & Wellness Programs · Visiting Program · COUNSELLING & "
        "SPIRITUAL CARE · Complementary Therapies · Resources. \"Counselling & Spiritual Care\" is a "
        "distinct clinical offer that a volunteer-visiting framing hides entirely. "
        "THERE IS A FORMAL INTAKE, not just a phone call: \"Using a confidential and thorough intake "
        "process we ensure that you, or your loved one, is matched with a volunteer who can support "
        "your unique needs.\" Not same-day. "
        "WHAT THE VOLUNTEER ACTUALLY DOES — the caregiver-respite proof: \"Companionship in the home: "
        "Conversation · Reading · Watching movies · Legacy work (photo albums, videos, etc.)\" and "
        "\"Outings in the community: Walks · Trips to appointments · Activities (coffee, shopping, "
        "etc.)\" "
        "NO REFERRAL is required for the community programmes — a contrast with the residence, which "
        "requires Ontario Health atHome. Bereavement eligibility is a ROLLING window (\"in the past "
        "two years\") and must ship with that phrasing, not as a fixed cutoff. "
        "CONTACT: 519-931-3474, admin.assistant@sjhospicelondon.com. ⚠ The site misspells its own "
        "volunteer-visiting slug (/volunteer-visting)."),
)

P(  # L151
    program_id="prog_lifespin_community_advocate",
    name="Community Advocate (LIFE*SPIN)",
    short_name="LIFE*SPIN Community Advocate",
    plain_language_summary=(
        "A free advocate who sits with you and helps you complete the applications this system runs "
        "on: ODSP, CPP-Disability, the Assistive Devices Program, home modification grants, the "
        "DISABILITY TAX CREDIT, low-cost internet and pensions. ⭐ The reason this matters: the "
        "advocate will \"help gather and review supporting medical documents, contact doctors for "
        "updated reports, and frequently help clients complete the complicated application forms\" — "
        "LIFE*SPIN's own page notes the Social Benefits Tribunal reports more than 80% of ODSP "
        "applications are denied for missing objective medical evidence, and that same bottleneck "
        "blocks a T2201. They also help apply for assistive devices — TENS machines, scooters, grab "
        "bars, hearing aids — and, if you are on OW or ODSP or have a child with a severe disability "
        "and heat is a medical risk, for an air conditioner through Discretionary Benefits. Phone "
        "519-438-8676 or walk in Monday to Wednesday, 9 to 4 (closed 12:00–12:30 for lunch); Thursday "
        "and Friday are by appointment. 866A Dundas Street, London."),
    jurisdiction="local_on", serves_municipalities=LON, administering_tier="",
    administering_body="LIFE*SPIN — a registered charity (Charity Number 89196 7069 RR0001)",
    program_type="direct_service", acquisition_model="entitlement",
    is_gateway="false", is_means_tested="true", means_tested_on="family",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "No diagnosis gate — the service is anti-poverty advocacy, and the disability content is "
        "explicit. Verbatim: \"She can assist you in completing applications for: disability supports "
        "(ODSP, CPP-D, Assistive Devices); financial supports (home modification grants, Disability "
        "Tax Credits, low-cost internet, pensions…).\" No age gate on the Community Advocate service."),
    typical_annual_value_notes="Free.",
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.lifespin.org/community-advocate",
    amount_url="https://www.lifespin.org/community-advocate",
    eligibility_url="https://www.lifespin.org/community-advocate",
    apply_url="https://www.lifespin.org/community-advocate",
    contact_url="https://www.lifespin.org/contact",
    last_verified_date="2026-08-21", confidence="high",
    notes=(
        "L151. ⭐ THIS ROW REFUTES A PRIOR VERIFIED ABSENCE: there IS a body in this area that helps "
        "complete a Disability Tax Credit application. It was invisible to a search for \"Disability "
        "Tax Credit London Ontario\" (which returns only canada.ca and national tax-refund firms) and "
        "was found by re-drawing the provider set around ANTI-POVERTY ADVOCACY rather than disability "
        "agencies. "
        "⚠ THE PUBLISHED ROUTE DOES NOT WORK — SHIP THE PHONE. The site says \"complete the Intake "
        "Form on our Community Advocate page\", but /community-advocate carries no intake form and no "
        "booking link (all 37 hrefs enumerated; the only form-ish target on the site is /sign-up-forms, "
        "a guidebook and video library). The instruction is circular. Ship: phone 519-438-8676, or "
        "walk in Monday–Wednesday. "
        "HOURS, complete: Mon/Tue/Wed 9:00–16:00; Thursday and Friday BY APPOINTMENT ONLY; weekends "
        "closed; CLOSED 12:00–12:30 ON WEEKDAYS FOR LUNCH; closed on holidays. The lunch closure will "
        "otherwise waste a trip. "
        "ADDRESSES: the advocacy office is 866 / 866A Dundas Street, London N5W 2Z7 (the site's own two "
        "footers differ by one character — carry both). The FREE STORE is a different door at 872 "
        "Dundas Street, open Tue 10:00–14:00, Wed 14:00–18:00, Thu 10:00–14:00. Postal: P.O. Box 2801, "
        "London N6A 4H4. Phone 519-438-8676, fax 519-438-7983, life@execulink.com. "
        "⭐ FREE FIRST-PARTY GUIDEBOOKS, squarely disability-navigation material, from /sign-up-forms: "
        "an \"Assistance for Children with Severe Disabilities (ACSD) Guide\" (\"walks you through "
        "applying for ACSD, with QR Codes included\") plus an Arabic translation (2023); an "
        "\"Assistive Devices Guide (2022)\" (\"the government's Assistive Devices Program guide is over "
        "100 pages long… we summarized the basics down to 17 pages\"); a \"Registered Disability "
        "Savings Plan Guide (2018)\"; an RESP guide (2018, + Arabic); \"Senior Resource Roundup "
        "(February 2026)\"; \"Labour of Love: Resource Guide for New Parents (2026)\"; a Co-Op Housing "
        "Guide (2023). Recorded workshops include \"Finances for Children With Disabilities (May "
        "2024)\" and \"Caregiving Support (January 2024)\". Cite each guide with its own edition year. "
        "⚠ CATCHMENT: CITY OF LONDON, said by the source three times (\"led programming in London for "
        "over 25 years\", \"the low-income community of London\"). All eight Middlesex municipalities: "
        "NOT STATED — and that is NOT converted into an exclusion here. The site publishes no "
        "exclusion clause. Write \"London is what the source claims\", never \"a Strathroy family is "
        "refused.\" ⚠ ONE ARM IS STRUCTURALLY CITY-ONLY REGARDLESS: help applying for discretionary "
        "benefits available through the CITY cannot benefit a Middlesex resident, because the County's "
        "own page excludes City residents and vice versa. The ODSP/CPP-D/DTC/ADP help has no such "
        "structural limit. "
        "⚠ DO NOT BUILD AN INSTRUCTION AROUND A STAFF NAME. The pages name \"our Community Advocate, "
        "Nicole\" and the site elsewhere names a previous advocate — the service is current, the name "
        "has a short half-life. "
        "CURRENCY IS STRONG AND DATED: the January 2026 newsletter (/s/Newsletter-Jan-2026-V2.pdf) "
        "says \"Our 2026 LIFE*SPIN Program Registration forms are now open on our website — Income Tax "
        "Clinic… Community Advocate… Community Food Box… LIFE*SPIN Free Store… Just 4 Us\", and the "
        "guidebook shelf carries February 2026 and 2026 publication dates."),
)

P(  # L153
    program_id="prog_lifespin_food_box",
    name="Community Food Box (LIFE*SPIN)",
    short_name="LIFE*SPIN Food Box",
    plain_language_summary=(
        "A free box of fresh fruit and vegetables delivered to the door for low-income Londoners who "
        "are at high risk of poor health from poverty \"and for those who struggle with shopping, due "
        "to age or mobility\" — which makes it one of the few food programmes in this area with a "
        "mobility clause in its own eligibility. One box per household, and you get one box over the "
        "course of two months, so treat it as an occasional top-up rather than a standing grocery "
        "supply. ⚠ The registration form only exists on the page when there are boxes to order, so if "
        "you cannot find it, the cycle is closed — check back. What you DO need is a working email "
        "address you check: the delivery company emails you on the Monday of your delivery week and "
        "again on the morning with an approximate time. Check your address, buzzer, email and phone "
        "carefully before you submit, and if you cannot be home, leave a note on the door for the "
        "driver with a neighbour's contact."),
    jurisdiction="local_on", serves_municipalities=LON, administering_tier="",
    administering_body="LIFE*SPIN (Charity Number 89196 7069 RR0001), delivered by On The Move Organics",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    is_gateway="false", is_means_tested="true", means_tested_on="family",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "\"The Community Food Box Program is for low-income Londoners who are at high-risk of bad "
        "health outcomes, from the long-term effects of surviving in poverty, and for those who "
        "struggle with shopping, due to age or mobility.\" The mobility clause is the disability hook "
        "and it is in the eligibility prose itself. No age gate published."),
    typical_annual_value_notes=(
        "Free — \"we are able to provide a limited number of free boxes of fresh fruits and "
        "vegetables.\" \"One Community Food Box will be delivered per household.\" \"we will send one "
        "box to each low-income household registered, over the course of two months.\" ⚠ The page "
        "never promises a recurring box: this is an occasional top-up, not a standing grocery supply, "
        "and the row should say so rather than leave a family expecting monthly food."),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.lifespin.org/community-food-box",
    amount_url="https://www.lifespin.org/community-food-box",
    eligibility_url="https://www.lifespin.org/community-food-box",
    apply_url="https://www.lifespin.org/community-food-box",
    contact_url="https://www.lifespin.org/contact",
    last_verified_date="2026-08-21", confidence="high",
    notes=(
        "L153. ⚠ THE OPERATIONAL GATE IS UNUSUAL AND MUST SHIP WITH THE ROW: \"The registration form "
        "is only accessible when there are boxes available to order.\" Registration runs in cycles; "
        "phrase as \"the form only exists while boxes are available\", never as \"you can register\". "
        "⚠ A CORRECTION THAT MAKES THE SERVICE LOOK BETTER, NOT WORSE, and carrying only the "
        "pessimistic half would have been wrong. The page does say \"As orders are added to their "
        "regular delivery routes, we cannot tell you when your order is coming\" — but the NEXT TWO "
        "SENTENCES are \"On the Move Organics will email you on the Monday of the week that your food "
        "box will be delivered. You will then receive another email the morning of the delivery day "
        "indicating an approximate delivery time.\" So there IS notice — a week-of email and a "
        "morning-of window. That reframes the barrier from \"unscheduled delivery\" to \"YOU NEED A "
        "WORKING EMAIL ADDRESS YOU CHECK\", which is a different and more accurate warning for a "
        "housebound or cognitively-impaired client. "
        "Consequently the page's insistence on checking details is not boilerplate: \"Please check the "
        "address/buzzer you entered… that your email address is correct… that your phone number is "
        "correct before clicking submit. If any of your delivery information is incorrect or "
        "incomplete, it will decrease the probability of a successful delivery.\" Fallback if you "
        "cannot be home: leave a note on the door for the driver with a neighbour's contact. "
        "⚠ CITY OF LONDON ONLY — \"low-income Londoners\", and delivery runs on the courier's "
        "commercial routes organised \"by postal code areas\". All eight Middlesex municipalities: NO. "
        "Do not soften this into \"London area\". "
        "⚠ THE PAGE IS NOT IN lifespin.org/sitemap.xml. The 53-URL sitemap does not contain it; only "
        "the homepage navigation does. A sitemap-only enumeration of this site — the standard method — "
        "misses the single most relevant page on this axis. "
        "CONTACT: 519-438-8676, life@execulink.com, 866A Dundas St, London N5W 2Z7. Currency: the page "
        "showed an open registration cycle when read on 2026-08-21, and the January 2026 newsletter "
        "lists \"Community Food Box\" among the 2026 programme registrations that are open."),
)

P(  # L207
    program_id="prog_easterseals_camp_woodeden",
    name="Easter Seals Camp Woodeden (London)",
    short_name="Camp Woodeden",
    plain_language_summary=(
        "Easter Seals Ontario's fully accessible residential camp, on 107 acres overlooking the Thames "
        "River at London's western edge — open since 1946, staffed by 68 people including three "
        "registered nurses and three health-care assistants. Cabins are air-conditioned if required, "
        "with roll-in showers, no bunk beds, and Hoyer lifts and some hospital beds available. There "
        "is an accessible high ropes course, an indoor climbing wall, a life-skills kitchen, sledge "
        "hockey and wheelchair basketball. ⚠ It is not free and the fee depends sharply on age: an "
        "individual session for ages 6–18 is $425 at the subsidised rate against a $2,500 full fee, "
        "and there is NO subsidised rate published for 19 and over — a 19-year-old camper pays $2,500. "
        "Camp runs to age 42 through the Voyager and Family Camp streams, so ask about it for an adult "
        "son or daughter too. You must be registered with Easter Seals Ontario BEFORE you register for "
        "camp, and getting to and from camp is the family's responsibility. (519) 471-6640."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Easter Seals Ontario",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="0", age_max="42", is_gateway="false", is_means_tested="true", means_tested_on="family",
    eligible_diagnosis_categories="physical_disability",
    diagnosis_gate_notes=(
        "Easter Seals' population — children, youth and adults with physical disabilities. The "
        "published criterion is: \"be registered with Easter Seals Ontario and be age 6 – 42 years as "
        "of July 1 of the camping year.\" ⚠ FIVE ELIGIBILITY GATES THE POOL ROW LACKED, all "
        "first-party: \"Camp is typically NOT able to meet the needs of children/youth who require "
        "skilled nursing care\"; campers must \"have no recurring history of problems with "
        "respiration, swallowing, or choking\"; must \"be able to communicate a consistent yes and "
        "no\"; must \"be able to receive assistance with physical care… from more than one "
        "caregiver\"; and \"there is no 1:1 care provided at camp\" (ratio 1:2). Easter Seals \"has "
        "the right and duty to rescind an acceptance or to send a camper home early.\" There is a "
        "strict no-cellphone policy and campers may not email back."),
    typical_annual_value_low="225", typical_annual_value_high="2500",
    typical_annual_value_notes=(
        "⚠ THE POOL'S \"camps are 100% donor-funded\" IS WRONG AND SHIPPING IT WOULD MIS-INSTRUCT IN "
        "BOTH DIRECTIONS. The 2026 fee chart: Individual, ages 6–18 — subsidised $425, full fee "
        "$2,500. Individual, ages 19–26 — no subsidised rate, $2,500. Voyager 19+, ages 19–42 — no "
        "subsidised rate, $2,275. 5-day Family Camp, ages 0–18 — $225 per person subsidised, $300 full. "
        "7-day Family Camp, ages 0–18 — $275 subsidised, $375 full. 7-day Family Camp, ages 19–42 — no "
        "subsidised rate, $375 per person. ⚠ THE SUBSIDISED RATE EXISTS ONLY FOR AGES 6–18: a "
        "19-year-old pays $2,500. And the $425 subsidised rate is a figure a family aged 6–18 should "
        "be asking for BY NAME."),
    application_lifecycle="annual",
    overview_url="https://www.eastersealscamps.org/about/camp-woodeden/",
    amount_url="https://www.eastersealscamps.org/",
    eligibility_url="https://www.eastersealscamps.org/about/camp-woodeden/",
    apply_url="https://www.eastersealscamps.org/",
    contact_url="https://www.eastersealscamps.org/about/camp-woodeden/",
    last_verified_date=V, confidence="high",
    notes=(
        "L207. ⚠ AGE CORRECTION: this is an ADULT service as well as a children's one — \"children and "
        "youth\" would have hidden it from every family with an adult son or daughter. Streams: "
        "Individual 6–26, LIT 17–26, Voyager 19–42, Family Camp 0–18 or 0–42 depending on session. Age "
        "is assessed \"as of July 1 of the camping year\" — a dated eligibility test, not an event. "
        "⚠ THE PREREQUISITE THE POOL ROW MISSED: \"be registered with Easter Seals Ontario\". "
        "Registration with the provincial charity comes BEFORE camp registration; the CampBrain portal "
        "is step two, not step one. And \"transportation to and from camp is the parent/guardian's "
        "responsibility.\" "
        "SITE: opened 1946, overlooking the Thames River on the outskirts of London, 107 acres, 18 "
        "buildings, 7 camper cabins; 68 staff including 3 registered nurses and 3 health-care "
        "assistants; accessible high ropes course, indoor climbing wall, life-skills kitchen, sledge "
        "hockey, wheelchair basketball; cabins air-conditioned if required, roll-in showers, Hoyer "
        "lifts and some hospital beds available, no bunk beds. "
        "⚠ CATCHMENT IS PROVINCIAL AND THE LOCAL FACT IS SITING, NOT PRIORITY. City of London YES and "
        "all eight Middlesex municipalities YES, on identical terms — an Ottawa family has the same "
        "claim on it and a London family has no priority. Do NOT write it as a London-area "
        "entitlement. The genuinely local fact: 2311 Oxford St W, London N6K 4P1, just past the "
        "Kilworth sign toward Komoka — a Middlesex Centre family has the shortest drive of anyone in "
        "Ontario. THE REAL GATE IS PHYSICAL DISABILITY + EASTER SEALS ONTARIO REGISTRATION + FEE, not "
        "geography. "
        "SEASONAL PHRASING: the 2026 season ran 22 June – 29 August 2026 with Session 7 (Family Camp, "
        "ages 0–42) on 23–29 August. Phrase seasons as recurring. The summer camp team email "
        "wec@easterseals.org is \"monitored May 20 – August 30\" — phrase as \"monitored until 30 "
        "August each year\". Off-season rentals: \"camps are unavailable to rent between May 15th and "
        "September 1st annually\" — recurring. "
        "CONTACT: 2311 Oxford St W, London ON N6K 4P1; (519) 471-6640. Registration through the "
        "CampBrain portal linked from the site. ⚠ NOTE: no finder file in this area mentioned Woodeden "
        "— it was found only on a critic pass against a camps-geography axis the shared checklist's "
        "own table omits."),
)

P(  # L166
    program_id="prog_rsa_ddjcm",
    name="Dual Diagnosis Justice Case Management (Regional Support Associates)",
    short_name="DDJCM",
    plain_language_summary=(
        "Case management for adults with a dual diagnosis — a developmental disability and a mental "
        "health condition — who have come into contact with the criminal justice system. ⭐ It is the "
        "one Regional Support Associates service you can be referred to DIRECTLY, without going "
        "through Developmental Services Ontario first — and a family member can make the referral. "
        "They can step in at any point: while the person is in custody, on release, or at any court "
        "hearing. They help the person, the family and the support team understand court proceedings "
        "and etiquette, connect to developmental, mental health and health care services, housing and "
        "financial supports, and legal aid and legal counsel — and for minor offences they can help "
        "apply for court diversion. Download the referral form, then email "
        "rsaadmin@woodstockhospital.ca or phone 519-421-4248 / 1-800-640-4108. French-language service "
        "can be requested."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Regional Support Associates (RSA), South West",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="18", age_max="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="developmental_disability|mental_health",
    diagnosis_gate_notes=(
        "\"provides support to adults who have a dual diagnosis and have come into contact with some "
        "aspect of the criminal justice system.\" Adults 18+."),
    typical_annual_value_notes="No fee published; a provincially funded specialised service.",
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.regionalsupport.on.ca/case-management-services",
    amount_url="https://www.regionalsupport.on.ca/case-management-services",
    eligibility_url="https://www.regionalsupport.on.ca/case-management-services",
    apply_url="https://www.regionalsupport.on.ca/case-management-services",
    contact_url="https://www.regionalsupport.on.ca/faq",
    last_verified_date=V, confidence="high",
    notes=(
        "L166. ⚠ ROUTE CORRECTION — \"no DSO referral needed\" overstates it. The source says DSO is "
        "still a route, just not the only one: \"DDJCM can be accessed through Ontario's centralized "
        "access point for adult developmental services, Developmental Services Ontario (DSO)… Also, "
        "this is the only case management service where referrals can be made directly to RSA.\" The "
        "right phrasing is \"you may go through DSO or straight to RSA\" — a family already working "
        "with DSO should not be told to start over. "
        "⭐ WHO MAY REFER, enumerated and unusually broad: \"by the person or others they're connected "
        "to including: their family members, community partner agencies, lawyers, correctional "
        "facilities, police and hospitals.\" A CAREGIVER CAN REFER THEIR OWN ADULT CHILD. That is the "
        "actionable sentence. "
        "⚠ THERE IS A DOWNLOADABLE REFERRAL FORM: \"Click here to download our referral form.\" Email "
        "and phone are how you ask; the form is what you send. "
        "WHAT THE SERVICE DOES, quoted: \"We support people through the justice process and can "
        "intervene at any point – whether that be while the person is in custody, upon release from "
        "custody or at any court hearing\" · \"We help the person, their family and their support team "
        "to understand court proceedings and etiquette\" · connects to \"developmental, mental health "
        "and health care services, as well as housing and financial supports\" and \"legal aid and "
        "legal counsel\" · \"For minor offences we can help the person apply for court diversion\". "
        "RE-ENGAGEMENT: \"Once a referral has been completed and closed, should there be a requirement "
        "to re-engage with DDJCM a new referral would be required.\" "
        "⚠ TWO EXCLUSIONS A CAREGIVER WILL OTHERWISE ASSUME WRONGLY: \"RSA cannot offer support in "
        "obtaining a residential placement\" and \"RSA cannot offer support to access Passport "
        "Services\" — both go back to DSO. "
        "FRENCH: \"At the time of engagement in RSA services, French language services can be "
        "requested and will be accommodated\"; RSA acknowledges operating in designated French "
        "Language communities. "
        "WAITLIST: \"RSA maintains a prioritized waitlist for clinical services including behaviour "
        "consultation and psychological assessment\" — that is the CLINICAL side, not DDJCM. Do not "
        "attach it to this row; do not let the row imply RSA has no waits either. "
        "⚠ URL: the dedicated /dual-diagnosis-justice-case-management page exists but its body is "
        "empty in the REST payload — the content lives on /case-management-services. Same defect as "
        "the ECR page; it is a site-wide pattern. "
        "CATCHMENT: City of London YES, all eight Middlesex municipalities YES, on identical terms, "
        "within \"Southwestern Ontario\". Area-uniform — the access route is the same from Newbury as "
        "from downtown London. No municipal enumeration is published and the row must not invent a "
        "finer grain. The practical variable is which DSO office (DSO South West), not which "
        "municipality."),
)

P(  # L193
    program_id="prog_rsa_ecr",
    name="Enhanced Community Response (Regional Support Associates, South West)",
    short_name="ECR",
    plain_language_summary=(
        "When an adult with a developmental disability has urgent and complex support needs, ECR "
        "facilitators pull the developmental service providers and the broader system together for a "
        "time-limited push — planning, coordination and linkages to community resources to reduce "
        "short-term risk. ⚠ Be clear about what it is not: \"It is not a crisis service, does not "
        "provide direct service, and does not operate after-hours.\" If you are in crisis at 2 a.m., "
        "this is not the number. You cannot refer yourself: Developmental Services Ontario initiates "
        "every ECR referral, including re-referrals, when the eligibility criteria are met. So the one "
        "thing you CAN do is make sure DSO South West knows your full situation and circumstances. Ask "
        "DSO about Complex Support Coordination and Health Care Facilitation too — they are the "
        "sibling services families are often sorted into instead."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Regional Support Associates (RSA), South West Region",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="18", age_max="", gateway_program_id="prog_dso", is_gateway="false",
    is_means_tested="false", eligible_diagnosis_categories="developmental_disability",
    diagnosis_gate_notes=(
        "\"Enhanced Community Response (ECR) facilitators support collaboration among developmental "
        "service providers and broader community service systems to address the specific urgent and "
        "complex support needs of adults who have a developmental disability, on a time-limited basis, "
        "in order to mitigate risk. ECR follows a consistent and standardized approach across the "
        "Southwest Region of Ontario. It is not a crisis service, does not provide direct service, and "
        "does not operate after-hours.\" The gate is DSO's eligibility determination, not geography."),
    typical_annual_value_notes="No fee published; a provincially funded regional function.",
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.regionalsupport.on.ca/case-management-services",
    amount_url="https://www.regionalsupport.on.ca/case-management-services",
    eligibility_url="https://www.regionalsupport.on.ca/case-management-services",
    apply_url="https://www.regionalsupport.on.ca/faq",
    contact_url="https://www.regionalsupport.on.ca/faq",
    last_verified_date=V, confidence="high",
    notes=(
        "L193. ⚠ SHIP THE NEGATIVE DEFINITION INTACT — \"It is not a crisis service, does not provide "
        "direct service, and does not operate after-hours.\" A caregiver in crisis at 2 a.m. must not "
        "be sent here. "
        "AND THE POSITIVE ONE, which the pool row lacked: \"Depending on the person's unique needs, "
        "ECR facilitates planning, coordination, and linkages to a variety of community resources, "
        "services, and supports in order to mitigate short-term risk.\" "
        "ROUTE: \"Developmental Services Ontario… initiates all ECR referrals, INCLUDING RE-REFERRALS, "
        "if eligibility criterion is met.\" You cannot re-open ECR directly, unlike DDJCM. The single "
        "actionable thing a family can do is stated on the page: \"It is important to ensure the DSO "
        "is aware of your unique needs and circumstances so that they can ensure timely engagement of "
        "ECR when appropriate.\" "
        "⭐ THE SIBLING SERVICES A FAMILY WILL BE SORTED INTO INSTEAD, both DSO-initiated and both on "
        "the same page — a family told \"ECR\" and nothing else will not know these exist: COMPLEX "
        "SUPPORT COORDINATION (CSC), \"case management for adults with developmental disabilities who "
        "have high-support and complex care needs that exceed the supports and services available to "
        "them\", with the honest caveat \"we cannot influence wait times or access funding\"; and "
        "HEALTH CARE FACILITATION (HCF) — a health review, an action plan, and \"coordinate "
        "cross-sectoral services to meet complex health needs\". "
        "⚠ URL: the dedicated ECR page is an empty shell — the content lives on "
        "/case-management-services. Same site-wide pattern as the DDJCM page. "
        "CATCHMENT: City of London YES, all eight Middlesex municipalities YES. Area-uniform at "
        "Southwest-Region grain. ⚠ The gate is not geography at all — it is DSO's eligibility "
        "determination, and DSO's own region is the operative boundary."),
)

P(  # L173
    program_id="prog_dale_group_services",
    name="Group Services (Dale Brain Injury Services) — including the Gilby Centre for New Tomorrows and Life After Stroke",
    short_name="Dale group services",
    plain_language_summary=(
        "Group programming for adults 18 and over with an acquired brain injury — social, recreational "
        "and rehabilitation-oriented — five days a week with occasional evening and weekend "
        "activities, at 345 Saskatoon Street in London. It runs the Nigel and Rhonda Gilby Centre for "
        "New Tomorrows, a day programme for adults with an ABI, and a specialised Life After Stroke "
        "programme. ⭐ Read the eligibility carefully, because one of the qualifying routes is the one "
        "families never find: you need to meet at least ONE of \"potential to improve through the "
        "rehabilitation process\", \"CAREGIVER REQUIRES RESPITE\", or \"requires support to maintain or "
        "increase quality of life\". Caregiver respite on its own qualifies. Services are available on "
        "a short-term, transitional or LIFE-LONG basis — a life-long option is rare and is exactly "
        "what a family planning past their own capacity needs to hear. There are set fees, not "
        "published. The published route is a referral from an Ontario Health atHome care coordinator "
        "or a hospital: 519-668-0023 ext. 1126. English and French, with interpretation on request."),
    jurisdiction="local_on", serves_municipalities=LON, administering_tier="",
    administering_body="Dale Brain Injury Services",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="18", age_max="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="physical_disability|mental_health",
    diagnosis_gate_notes=(
        "\"Adults 18 years and older with an acquired brain injury * must be medically stable * must "
        "[have] identified rehabilitation or quality of life goals * must have needs that can be "
        "address[ed] through group programming * must have demonstrated ability to learn and/or "
        "benefit from staff interventions * must be able to appropriately contribute, participate, and "
        "benefit in a group services setting * must meet AT LEAST ONE of the following: potential to "
        "improve through the rehabilitation process · CAREGIVER REQUIRES RESPITE · requires support to "
        "maintain or increase quality of life.\" 🔑 \"caregiver requires respite\" is an explicit "
        "qualifying route and should be quoted to a caregiver directly."),
    typical_annual_value_notes="\"Set fees\" — the amount is not published. Not free. Phone item.",
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.southwesthealthline.ca/displayService.aspx?id=12042",
    amount_url="https://www.southwesthealthline.ca/displayService.aspx?id=12042",
    eligibility_url="https://www.southwesthealthline.ca/displayService.aspx?id=12042",
    apply_url="https://www.southwesthealthline.ca/displayService.aspx?id=12042",
    contact_url="https://www.southwesthealthline.ca/displayService.aspx?id=12042",
    last_verified_date=V, confidence="medium",
    notes=(
        "L173. ⚠⚠ ROUTE CORRECTION, both sides quoted. The pool row's own heading says \"self-referral "
        "accepted\". The record's Application field says: \"Accepts referrals from Ontario Health "
        "atHome care coordinators and hospitals.\" There is no self-referral statement on the record "
        "loaded. A family told they can self-refer, who then call and are asked for their care "
        "coordinator, has been sent wrong. Carry the published route and flag self-referral as a phone "
        "question on 519-668-0023 ext. 1126. "
        "PROGRAMMES NAMED: the Nigel and Rhonda Gilby Centre for New Tomorrows (a London adult day "
        "programme for adults with an acquired brain injury) and a Life After Stroke specialised day "
        "programme. \"Variety of group services offered five days a week with occasional evening and "
        "weekend activities.\" "
        "⭐ SERVICE DURATION IS UNUSUAL AND ABSENT FROM THE POOL ROW: \"services available on a "
        "short-term, transitional, or life-long basis.\" "
        "FRENCH: \"English * French\", \"Interpretation available upon request.\" "
        "⚠ CATCHMENT NOT DETERMINED FOR THE COUNTY. \"London and area\" is not a catchment. The "
        "referral route (Ontario Health atHome care coordinators) is region-wide, which SUGGESTS "
        "county reach, but nothing published says so. serves_municipalities carries London only; ASK "
        "on 519-668-0023 ext. 1126 and do not assert either way. Note that a Strathroy-Caradoc family "
        "attending a five-day-a-week day programme at 345 Saskatoon St has an unsolved transport "
        "problem. "
        "CONTACT: 345 Saskatoon St, London N5W 4R4; 519-668-0023 (ext. 1126 group services); Mon–Fri "
        "10am–4pm; Manager of Group Services Kim Hathaway, ext. 342, kimk@daleservices.on.ca. "
        "⚠ Dale's own curated Recreation Activities resource page publishes a stale extension for the "
        "Parkwood Fitness Centre — its list is useful for discovery and unreliable for contact "
        "details."),
)

