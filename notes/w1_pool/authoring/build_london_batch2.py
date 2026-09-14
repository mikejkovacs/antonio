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


# ─────────────────────────────────────────────────────────────────────────────
# CHILDREN'S TREATMENT AND MENTAL HEALTH — TVCC, Vanier, CPRI
# ─────────────────────────────────────────────────────────────────────────────

P(  # L058
    program_id="prog_tvcc_smartstart_hub",
    name="SmartStart Hub (Thames Valley Children's Centre)",
    short_name="TVCC SmartStart Hub",
    plain_language_summary=(
        "If you have a worry about your child's development and do not know where to start, this is "
        "the door. TVCC holds the SmartStart Hub designation for this region, covering London and "
        "Middlesex and five other counties. Phone an Intake Coordinator on 519-685-8716 (or "
        "1-866-590-8822 ext. 58716) or use the online referral form and tick \"SmartStart Hub "
        "Services\". What happens next is a scheduled phone call, not a waitlist letter: \"We will "
        "book a telephone call with the family and the team member. This call will explore strengths "
        "and needs of your child/youth.\" With your consent they gather the information once so you "
        "only have to tell your story once. It is for concerns about how your child moves, manages "
        "daily activities like feeding or dressing, understands others or makes themselves understood, "
        "gets along with people, or how behaviour affects taking part. If you already know what "
        "service you want, you can refer directly instead — you do not need the hub."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Thames Valley Children's Centre (TVCC), for MCCSS",
    program_type="service_eligibility_gateway", acquisition_model="gateway",
    age_min="0", age_max="21", is_gateway="true", is_means_tested="false",
    eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "No diagnosis required — developmental concern is the gate. \"Children aged 0 – 19, (or up to "
        "age 21 if they are in school), living in London/Middlesex, Elgin, Oxford, Huron, Perth, Grey, "
        "and Bruce counties may be eligible.\" ⚠ A SOURCE-INTERNAL AGE INCONSISTENCY THAT MUST BE "
        "CARRIED, NOT RECONCILED: the \"function\" section of the same page calls it a \"Clear entry "
        "point to services for families with concerns about their child's development (birth to school "
        "exit)\", while the \"Access\" section says \"0 – 19, (or up to age 21 if they are in "
        "school)\". Ship the WIDER band with the caveat — a family with a 17-year-old will otherwise "
        "self-screen out."),
    typical_annual_value_notes="No fee is stated on the page; it is an MCCSS-funded hub. Ship as \"no fee published\", not as a verified free.",
    application_lifecycle="one_time",
    overview_url="https://www.tvcc.on.ca/visionhearing",
    amount_url="https://www.tvcc.on.ca/smartstart-hub-tvcc",
    eligibility_url="https://www.tvcc.on.ca/smartstart-hub-tvcc",
    apply_url="https://www.tvcc.on.ca/smartstart-hub-tvcc",
    contact_url="https://www.tvcc.on.ca/smartstart-hub-tvcc",
    last_verified_date=V, confidence="medium",
    notes=(
        "L058. AREA-UNIFORM, and worth saying so out loud because most of this batch is not: the "
        "source writes \"London/Middlesex\" as ONE UNIT, which is how this region's agencies name it. "
        "City of London YES; all eight Middlesex municipalities YES — same hub, same numbers, same "
        "eligibility from Newbury as from downtown London. Also: Elgin, Oxford, Huron, Perth, Grey, "
        "Bruce. ⚠ NOT LAMBTON. "
        "⚠ DO NOT GENERALISE ONE TVCC CATCHMENT TO ANOTHER: Lambton is IN the Blind-Low Vision Early "
        "Intervention catchment (eight counties) and OUT of the SmartStart Hub catchment (seven). Same "
        "agency, two programmes, two different footprints, confirmed on both live pages. "
        "WHAT HAPPENS AFTER YOU CALL, and the pool row stopped at \"how to refer\": \"Once our intake "
        "team receives a referral, we will contact you to let you know we received the referral. We "
        "will book a telephone call with the family and the team member. This call will explore "
        "strengths and needs of your child/youth. If appropriate, we will help connect you to "
        "assessments, services and resources at TVCC and in the community.\" "
        "THE TELL-YOUR-STORY-ONCE PROMISE, which is the whole point of the model: \"With your consent, "
        "gather information about your child's strengths, goals and needs so you only have to tell "
        "your story once.\" "
        "A FASTER PATH IF YOU ALREADY KNOW WHAT YOU WANT: \"If you know what services are needed, you "
        "can refer directly using our online referral form\", with separate links for School Therapy "
        "Service and Preschool Speech and Language. A family that already has a diagnosis does not "
        "need the hub. "
        "FOCUS AREAS, verbatim: the child's ability to \"move around, perform daily activities such as "
        "feeding or getting dressed, understand other people or tell people what they want, get along "
        "with others, understand how behaviour impacts their ability to participate.\" "
        "A separate free door on the same site's banner: \"Book a free 'Talk With Me' consultation for "
        "parents/caregivers of children/youth with autism\" (prog_tvcc_talk_with_me). "
        "The repo already carries prog_hamilton_smartstart_hub — this is the parallel London-area "
        "instance, not a duplicate."),
)

P(  # L066
    program_id="prog_southwest_infant_hearing",
    name="Infant Hearing Program — Southwest Region (TVCC is lead agency and coordinator)",
    short_name="Southwest Infant Hearing",
    plain_language_summary=(
        "Newborn hearing screening, audiology assessment, hearing-aid prescription and family language "
        "support for children from birth to six across southwestern Ontario, including London and "
        "Middlesex. Screening happens automatically in the community — but here is the line that "
        "actually helps a parent: \"If your baby is over 2 weeks old and you have not been contacted "
        "to book a hearing screening: Please call 1-877-818-8255 or 519-663-0273.\" And if a community "
        "screener leaves you a message, call back within five days of the birth. If permanent hearing "
        "loss is identified, a Social Worker or Family Support Worker is part of what you get, not an "
        "extra."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Thames Valley Children's Centre (TVCC) as lead agency and coordinator for the Southwest region, funded by MCCSS",
    program_type="direct_service", acquisition_model="entitlement",
    age_min="0", age_max="6", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="sensory",
    diagnosis_gate_notes=(
        "\"Infant Hearing services focus on identifying all infants with permanent hearing loss; "
        "giving parents and caregivers the information they need to make timely, informed decisions; "
        "and providing the services necessary to maximize family communication and language "
        "development.\" Named services: \"Audiological assessment for infants identified with a "
        "'refer' result from the screening · Re-assessment of high-risk infants ('surveillance') · "
        "Amplification (i.e., hearing instrument) prescription and verification · Information and "
        "support for families (Social Worker / Family Support Worker) for those identified with "
        "permanent hearing loss\". ⚠ AGE RANGE IS BIRTH TO 6 — this differs from the sibling "
        "Blind-Low Vision programme's \"birth to school entry\". DO NOT HARMONISE THEM."),
    typical_annual_value_notes="No fee stated on the programme page; MCCSS-funded. Carry as \"no fee stated\", not as a verified free.",
    application_lifecycle="one_time",
    overview_url="https://www.tvcc.on.ca/visionhearing",
    amount_url="https://www.tvcc.on.ca/program/infant-hearing-program",
    eligibility_url="https://www.tvcc.on.ca/program/infant-hearing-program",
    apply_url="https://www.tvcc.on.ca/program/infant-hearing-program",
    contact_url="https://www.tvcc.on.ca/program/infant-hearing-program",
    last_verified_date=V, confidence="high",
    notes=(
        "L066. THE LEAD-AGENCY SENTENCE IS QUOTABLE AND IS WHAT MAKES THIS A LONDON-AREA ROW AT ALL: "
        "\"TVCC is the lead agency and coordinator of the Infant Hearing Program for the Southwest "
        "region. The Infant Hearing Program is funded by the Ministry of Children, Community and "
        "Social Services (MCCSS).\" The parent page says the same for both sensory programmes: \"TVCC "
        "provides oversight and administration of the Blind Low Vision Early Intervention and Infant "
        "Hearing Programs… living in the southwest region.\" "
        "THE PARENT-INITIATED FALLBACK IS THE SINGLE MOST USEFUL LINE, verbatim: \"Universal Newborn "
        "Hearing Screening takes place in the community. If your baby is over 2 weeks old and you have "
        "not been contacted to book a hearing screening: Please call 1-877-818-8255 or 519-663-0273.\" "
        "And: \"If a community screener leaves a message, please call back within 5 days of the birth "
        "of your baby.\" "
        "AREA-UNIFORM, and one of the minority of rows in this batch that is: \"Children from birth to "
        "6 years of age in Southwestern Ontario including Elgin, London/Middlesex, Oxford, Huron, "
        "Perth, Grey, Bruce and Lambton counties.\" EIGHT counties — true for a City of London family "
        "AND for all eight Middlesex municipalities, and reaching well beyond both. ⚠ Do not narrow it "
        "to \"London\" in a row title. "
        "The repo already carries prog_infant_hearing (the provincial row) and "
        "prog_central_south_infant_hearing (the ASCY / Hamilton lead-agency instance) — this is the "
        "Southwest lead-agency instance and follows that pattern. "
        "⚠ CURRENCY: the pool row's stated currency evidence did not exist on the page. Currency rests "
        "on the live sitemap and the live programme pages."),
)

P(  # L117
    program_id="prog_tvcc_cmey",
    name="Caregiver-Mediated Early Years (C-MEY) at TVCC — JASPER, PRT and Social ABCs",
    short_name="TVCC C-MEY",
    plain_language_summary=(
        "The Ontario Autism Program stream where the PARENT is coached to run the intervention. TVCC "
        "delivers three of the six models that exist province-wide — JASPER, Pivotal Response "
        "Treatment and Social ABCs — for children roughly 12 to 48 months at the start (Social ABCs is "
        "12 to 42 months). It is free and available for up to six months per child. ⚠ Two gates decide "
        "whether this is for you. You cannot self-refer: you must already be registered in the Ontario "
        "Autism Program AND have received an invitation from the Ministry. And if your child is "
        "receiving OAP core clinical services or has an active behaviour plan, you are NOT eligible "
        "for C-MEY. The good news on the other side: you CAN combine it with other OAP supports such "
        "as foundational family services or urgent response services. To register once you have the "
        "invitation, contact the C-MEY Program Coordinator — email Samantha.McCarthy@tvcc.on.ca, call "
        "866-590-8822 ext. 53777, or TEXT 519-953-5680. For help registering with the OAP first, "
        "email abs@tvcc.on.ca."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Thames Valley Children's Centre (TVCC), as regional lead with partner agencies, under the Ontario Autism Program (MCCSS)",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="1", age_max="4", gateway_program_id="", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="autism",
    diagnosis_gate_notes=(
        "\"Please note, that families must receive an invitation from the Ministry of Children, "
        "Community and Social Services through the Government of Ontario before participating in "
        "C-MEY.\" \"You will be asked for your OAP Client Reference Number when you register for this "
        "program.\" ⚠⚠ THE HARD DISQUALIFIER, from the province's own page and NOT in the pool row: "
        "\"If your child is receiving core clinical services or has an active behaviour plan, you're "
        "not eligible to receive caregiver-mediated early years programs.\" ⚠ THE COMPATIBILITY HALF, "
        "which is the good news: \"Children who are receiving caregiver-mediated early years programs "
        "can receive other Ontario Autism Program supports (other than OAP core clinical services), "
        "special needs supports and/or early intervention programs at the same time… for example, "
        "foundational family services or urgent response services.\" AGES: JASPER and PRT state "
        "\"children 12 to 48 months at start of intervention\"; SOCIAL ABCs IS 12 TO 42 MONTHS, stated "
        "separately by the province."),
    typical_annual_value_notes=(
        "\"Programs are free of charge and available for up to six months per child.\" JASPER "
        "specifically: \"8-12 weeks in length. Appointments are 30-45 minutes and occur once or twice "
        "per week.\""),
    application_lifecycle="one_time",
    overview_url="https://www.ontario.ca/page/ontario-autism-program-caregiver-mediated-early-years-programs",
    amount_url="https://www.ontario.ca/page/ontario-autism-program-caregiver-mediated-early-years-programs",
    eligibility_url="https://www.ontario.ca/page/ontario-autism-program-caregiver-mediated-early-years-programs",
    apply_url="https://www.tvcc.on.ca/intake-referrals",
    contact_url="https://www.tvcc.on.ca/intake-referrals",
    last_verified_date=V, confidence="high",
    notes=(
        "L117. ⚠ THE SIX-MONTH CAP AND THE CORE-CLINICAL-SERVICES DISQUALIFIER ARE THE TWO FACTS THAT "
        "DECIDE WHETHER THE ROW IS USEFUL OR MISLEADING, and neither was in the pool row. "
        "THE THREE-PROGRAMME CLAIM IS CONFIRMED AGAINST AN INDEPENDENT GOVERNMENTAL SOURCE: the "
        "province lists TVCC's programmes as exactly \"PRT, Social ABCs, JASPER\", out of SIX that "
        "exist province-wide. ⚠ THE OTHER THREE (ESI/SCERTS, PLAY Project, Project ImPACT) ARE NOT "
        "AVAILABLE FROM TVCC — a real limitation for a London-area family and worth carrying as the "
        "negative. "
        "⚠ THE \"FOUR PARTNER AGENCIES\" REMAIN UNNAMED. All three TVCC programme pages say \"you will "
        "be connected with an experienced clinician from TVCC and/or one of our four partner agencies "
        "providing C-MEY in southwestern Ontario\", but the four are named neither on TVCC's pages nor "
        "in the province's register entry (which, unlike Hamilton Health Sciences' and CTC "
        "Chatham-Kent's entries, carries no \"Partnered with\" line). Carry it as an open question, "
        "not as a fact. "
        "⭐ A TEXT NUMBER FOR A PROGRAMME COORDINATOR IS UNUSUAL AND IS THE LOWEST-FRICTION ROUTE "
        "PUBLISHED ANYWHERE IN THIS AREA: \"Email Samantha.McCarthy@tvcc.on.ca · Call: 866-590-8822 "
        "ext 53777 · Text: 519-953-5680.\" General ABS route abs@tvcc.on.ca; \"Toll-free: "
        "1-866-590-8822, then press 1.\" "
        "CATCHMENT: the province's own wording is \"Middlesex (including London)\" — the county is the "
        "unit and London is called out as being inside it for this purpose. City of London YES; all "
        "eight Middlesex municipalities YES. Virtual delivery removes the travel barrier for the "
        "eight: \"Online/virtual programs: yes, for families located anywhere in Ontario as space "
        "allows.\" An area-uniform row. "
        "CURRENCY, and it is unusually clean: TVCC is recruiting an SLP for Autism & Behavioural "
        "Services whose posting text reads \"…offer Core Clinical Services, Foundational Family "
        "Services, Entry to School and Caregiver Mediated Early Years programing\", with a sitemap "
        "lastmod of 2026-08-12, plus Instructor Therapist postings at 2026-08-20."),
)

P(  # L146
    program_id="prog_tvcc_talk_with_me",
    name="Talk With Me — free autism consultation for parents and caregivers (TVCC Foundational Family Services)",
    short_name="TVCC Talk With Me",
    plain_language_summary=(
        "A free 45-minute session with a skilled Family & Community Consultant, for parents and "
        "caregivers of a child or youth with autism who is registered — or in the process of "
        "registering — with the Ontario Autism Program. It runs online on Teams or Zoom, or by phone, "
        "so it reaches a family in Newbury on exactly the same terms as a family in downtown London; "
        "you can also ask to meet in person at a TVCC location. ⭐ There is a named FRANCOPHONE "
        "consultant: the page carries a \"Contacter un consultant francophone\" link to "
        "Lucie.Volquardsen@tvcc.on.ca. Book the English sessions through TVCC's online booking page, "
        "one appointment at a time, and cancel or reschedule through the link in your confirmation "
        "email. If you want to book in person, email FFS@tvcc.on.ca — have your child's OAP reference "
        "number ready, because the template asks for it."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Thames Valley Children's Centre (TVCC) — Autism & Behavioural Services / Foundational Family Services",
    program_type="direct_service", acquisition_model="entitlement",
    age_min="0", age_max="18", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="autism",
    diagnosis_gate_notes=(
        "\"These consultation sessions are for parents and caregivers of children/youth with ASD who "
        "are registered (or are in the process of registering) with the Ontario Autism Program "
        "(OAP).\" ⚠ THE OAP-REGISTRATION GATE IS REAL — a family whose child is not yet OAP-registered "
        "is, on this page's words, not eligible, though \"in the process of registering\" is "
        "deliberately wide. \"Reach out to us today if you are in Ontario and are eligible for "
        "registration with the Ontario Autism Program.\" ⚠ AGE: the Foundational Family Services tile "
        "is labelled \"ALL AGES\", but TVCC's own ABS FAQ states \"Children receive services and "
        "supports until the age of 18.\" \"ALL AGES\" means all ages of child/youth WITHIN the OAP, "
        "not all ages full stop — the row must not tell a caregiver of a 22-year-old this is open to "
        "them."),
    typical_annual_value_notes="Free. \"Each 45-minute consultation is free and will take place online using TEAMS or by phone.\"",
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.tvcc.on.ca/program/talk-me",
    amount_url="https://www.tvcc.on.ca/program/talk-me",
    eligibility_url="https://www.tvcc.on.ca/program/talk-me",
    apply_url="https://outlook.office365.com/book/FoundationalFamilyServicesTalkwithMe@tvcc.on.ca/",
    contact_url="https://www.tvcc.on.ca/autism-behavioural-services",
    last_verified_date=V, confidence="high",
    notes=(
        "L146. ⭐ THE FIND IS THE NAMED FRANCOPHONE CONSULTANT, published on the centre's own live "
        "page: a link reading verbatim \"Contacter un consultant francophone\" whose target is "
        "mailto:Lucie.Volquardsen@tvcc.on.ca. ⚠ A KEYWORD SWEEP OF TVCC WOULD HAVE MISSED IT — the "
        "French words appear only inside a link label on one page that is ABSENT FROM THE SITEMAP. "
        "TVCC's own /search/node?keys= is the instrument that works on this host. "
        "⚠⚠ TWO TRAPS ON THIS HOST, both measured: (1) /service/foundational-family-services — the "
        "path search engines index — returns HTTP 403 carrying a full page of site chrome and the "
        "words \"You are not authorized to access this page.\" It is a Drupal node-access restriction, "
        "not a block on us. The real public path is /program/talk-me and only the on-site banner gives "
        "it. (2) /program/autism-behavioural-services is a 404 carrying full chrome while "
        "/autism-behavioural-services (no /program/) is the live page — the sibling path pattern does "
        "not hold on this site. And tvcc.on.ca/sitemap.xml has only 272 URLs, written with an http:// "
        "scheme, and does not contain /program/talk-me — it would have produced a false absence for "
        "this whole find. "
        "⚠ CURRENCY CORRECTION: the footer as served reads \"TVCC Copyright . All Rights Reserved\" "
        "with NO YEAR (it is script-injected). DO NOT CITE THE FOOTER YEAR AS CURRENCY EVIDENCE FOR "
        "THIS HOST. The real anchors are the live Microsoft Bookings link and the ABS page's \"for 25 "
        "years\". "
        "AN OPERATIONAL RULE PUBLISHED BESIDE THE BOOKING LINK: \"Please only schedule ONE appointment "
        "at a time. If you are unable to keep your appointment, kindly cancel or reschedule using the "
        "link provided in your confirmation email.\" "
        "THE IN-PERSON ROUTE IS MORE SPECIFIC THAN IT LOOKS: the mailto to FFS@tvcc.on.ca is "
        "pre-templated and asks for your name · the TVCC location near you · date/time · the child's "
        "INITIALS · the child's OAP REFERENCE NUMBER · the topic. Have the OAP number in hand. "
        "DELIVERY MODE is broader than one quote suggests: \"online using TEAMS or by phone\" and, "
        "lower down, \"virtually (either TEAMS or Zoom) or by phone\", requiring \"a device with a "
        "camera and internet connection\" for a virtual session. "
        "CATCHMENT: City of London YES, all eight Middlesex municipalities YES, ON IDENTICAL TERMS, "
        "because the consultation is virtual or by phone by default and the only published gate is OAP "
        "registration, not geography. One of the few rows where the city/county answer genuinely does "
        "not differ — worth saying so explicitly since so few here are. Independent first-party "
        "corroboration of the reach: \"Autism & Behavioural Services are available in all 10 counties "
        "of South-Western Ontario.\" "
        "CONTACT: general ABS Shellee Hamilton, Autism Family Liaison, abs@tvcc.on.ca, 1-866-590-8822 "
        "ext. 53746. Centre: 779 Base Line Road East, London N6C 5Y6, 519.685.8700, fax 519.685.8689."),
)

P(  # L070
    program_id="prog_vanier_talk_in",
    name="Talk-In / Drop-In Counselling Clinics (Vanier Children's Mental Wellness)",
    short_name="Vanier Talk-In",
    plain_language_summary=(
        "Quick-access counselling for children, youth and their caregivers, with no appointment needed "
        "in London. ⚠ Two things decide whether this is your answer. First, the clinic is for CHILDREN "
        "14 AND UNDER and their families — Vanier's agency-wide bound is birth to 18, but this clinic "
        "is not. For a 15- to 17-year-old, One Stop Talk (free virtual counselling, ages 0–17) is the "
        "answer instead. Second, the route is different in the city and the county: in London you walk "
        "in every Wednesday, 2 to 6 p.m., at 871 Trafalgar Street — but the LAST APPOINTMENT IS 4:30 "
        "and they may fill up before that. In Middlesex County you phone Tandem on 519-433-0334 and "
        "book; locations are available within the county. One more thing that stops a session at the "
        "door: consent from ALL caregivers must be received to proceed. For immediate crisis support, "
        "Tandem is 24/7 on 519-433-0334, and there is a walk-in crisis door at 648 Huron Street, "
        "Monday to Friday 4:00 to 8:30 p.m., subject to staffing."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Vanier Children's Mental Wellness (also published as Vanier Children's Mental Health) — the MCCSS-designated Lead Agency for the London-Middlesex child and youth mental health service area",
    program_type="direct_service", acquisition_model="entitlement",
    age_min="0", age_max="14", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="mental_health",
    diagnosis_gate_notes=(
        "No diagnosis gate. \"Talk-in clinics provide quick access to counseling services for "
        "children, youth, and their caregivers. Families meet with trained professionals who can "
        "provide individual or family counseling sessions.\" ⚠⚠ THE AGE BOUND IS THE MOST CONSEQUENTIAL "
        "CORRECTION ON THIS ROW: the clinic poster says \"For Children 14 and under, and their "
        "families.\" Vanier's AGENCY bound is birth–18; THIS CLINIC'S bound is 14 and under. A family "
        "with a 16-year-old sent to a walk-in they cannot use is a wasted trip at the worst possible "
        "moment. ⚠ A CONSENT GATE: \"Consent from ALL caregivers must be received to proceed\" — in a "
        "separated or shared-custody family this stops the session at the door."),
    typical_annual_value_notes=(
        "No fee stated. Vanier's programmes page hedges deliberately and the hedge is preserved: "
        "\"Most are supported through provincial funding and are offered at no cost to the family.\" "
        "\"Most\", not all — do not upgrade this to \"free\"."),
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.vanier.com/service/drop-services",
    amount_url="https://www.vanier.com/service/drop-services",
    eligibility_url="https://www.vanier.com/service/drop-services",
    apply_url="https://www.vanier.com/service/drop-services",
    contact_url="https://www.vanier.com/contact-us",
    last_verified_date=V, confidence="medium",
    notes=(
        "L070. ⚠⚠ THE ROUTE IS DIFFERENT IN THE CITY AND THE COUNTY, AND THIS IS THE BATCH'S CLEAREST "
        "SINGLE-ORGANISATION DIVERGENCE IN THE ROUTE RATHER THAN THE CATCHMENT. Verbatim: \"In-Person "
        "Locations — Every Wednesday, 2-6 pm, Vanier Children's Mental Wellness (871 Trafalgar St.), "
        "with the LAST Appointment available at 4:30 pm. Please note we may fill up prior to this due "
        "to capacity limits. Middlesex County families may call Tandem to book a Talk-In. Locations "
        "available within the county.\" LONDON = WALK IN ON WEDNESDAYS. MIDDLESEX = PHONE TANDEM AND "
        "BOOK. A single \"walk in\" answer is wrong for every county family. Never give a Middlesex "
        "family the Wednesday walk-in. "
        "⚠ THE 2–6 WINDOW IS REALLY 2–4:30: telling a family \"2 to 6\" would send them at 5. "
        "⚠ DO NOT PUBLISH A TOWN LIST FOR THIS CLINIC. The named rural communities (Strathroy, "
        "Parkhill, Glencoe, Dorchester, Lucan) come from elsewhere on Vanier's site; the clinic's own "
        "poster says only \"Locations available within the county.\" The county answer is the phone "
        "number. "
        "A SECOND, DIFFERENT WALK-IN DOOR AT A DIFFERENT ADDRESS, and it is a CRISIS door: \"If you "
        "are in need of immediate Crisis Support, a Tandem CYC may be available to support you, or you "
        "can visit us at 648 Huron Street, Monday to Friday, from 4:00 to 8:30. Subject to staffing "
        "availability.\" 648 Huron Street is NOT 871 Trafalgar Street — two addresses, two services, "
        "two schedules. And every page of the site carries \"If you are in crisis, contact Tandem 24/7 "
        "at 519.433.0334.\" "
        "TWO MORE SERVICES ON THE SAME PAGE, both worth naming: ONE STOP TALK — \"free virtual "
        "counselling services and seamless entry into Ontario's child and youth mental health "
        "services… children and youth aged 0-17… no prior booking or appointment required\", Monday to "
        "Friday 12:00–20:00 and Saturday 12:00–16:00 ET, with \"entry to the service closes 45 minutes "
        "before the posted closure time\", \"OST is not anonymous – the program requires children and "
        "youth to provide… their name, date of birth, and postal code\", and \"OST has dedicated "
        "Francophone therapists and interpretation services to over 200+ languages, including ASL.\" ⚠ "
        "ONE STOP TALK'S 0–17 BAND IS WIDER THAN THIS CLINIC'S 14-AND-UNDER — for a 15- to "
        "17-year-old, OST is the answer and the Talk-In clinic is not. And the PARENT AND INFANT "
        "RELATIONSHIP CLINIC (PAIR) for \"families as they provide healthy connections to their "
        "children under the age of 3\" — consultation, single-session therapy with the parent or "
        "parent and child, and \"hands-on practical 'in the moment' role modeling\". "
        "⚠ CURRENCY: the schedule poster is \"Talk-In Poster – April 2025\". Phrase every schedule "
        "fact as \"per Vanier's April 2025 schedule poster, still the current one on the site\" — not "
        "as a live guarantee — and confirm by phone before sending anyone."),
)

P(  # L091
    program_id="prog_vanier_hope",
    name="HOPE — Helping Other Parents Excel (Vanier Children's Mental Wellness)",
    short_name="Vanier HOPE",
    plain_language_summary=(
        "Peer support run by caregivers, for caregivers — people who have faced the same challenges "
        "with a child's mental health. You get telephone support, one-to-one meetings, monthly support "
        "groups and information sharing, e-blasts, and — the offer that appears only in the flyer and "
        "is the concrete one — SUPPORT AT SCHOOL MEETINGS AND WITH OTHER COMMUNITY PROGRAMS. In their "
        "own words: \"We have faced similar challenges and understand what it is really like.\" "
        "Contact hope@vanier.com or 226-235-4426. Joining involves signing a service consent form. And "
        "if you are in crisis, Tandem is 24/7 on 519-433-0334."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Vanier Children's Mental Wellness — MCCSS-designated CYMH Lead Agency for the London-Middlesex service area",
    program_type="direct_service", acquisition_model="entitlement",
    is_gateway="false", is_means_tested="false", eligible_diagnosis_categories="mental_health",
    diagnosis_gate_notes=(
        "No diagnosis gate — it is caregiver peer support attached to a child and youth mental health "
        "agency. Use the FLYER'S wording, \"run by caregivers, for caregivers\", rather than the "
        "page's \"run by parents, for parents\": a grandparent or kinship carer reading \"parents\" "
        "may exclude themselves."),
    typical_annual_value_notes="No fee published. Vanier's services are MCCSS-funded. Carry as \"no fee published\", not as \"free\".",
    application_lifecycle="ongoing_reimbursement",
    overview_url="https://www.vanier.com/service/hope",
    amount_url="https://www.vanier.com/service/hope",
    eligibility_url="https://www.vanier.com/service/hope",
    apply_url="https://www.vanier.com/service/hope",
    contact_url="https://www.vanier.com/contact-us",
    last_verified_date=V, confidence="high",
    notes=(
        "L091. ⭐ A 24/7 CRISIS LINE IS ON EVERY PAGE OF THIS SITE AND THE POOL ROW DID NOT HAVE IT: "
        "\"If you are in crisis, contact Tandem 24/7 at 519.433.0334.\" For a caregiver in the moment "
        "that is the most valuable number on the row. "
        "THE SERVICE LIST: page — \"telephone support · one-to-one support meetings · support and "
        "advocacy · monthly information sharing and support groups\" plus e-blasts. THE FLYER IS MORE "
        "SPECIFIC AND MORE USEFUL: \"telephone support · one-to-one meetings · SUPPORT AT SCHOOL "
        "MEETINGS AND WITH OTHER COMMUNITY PROGRAMS · monthly support groups and information sharing · "
        "e-blasts…\". Support at school meetings appears only in the PDF. "
        "A SIGNED SERVICE CONSENT IS PART OF JOINING — the document trail is real and current: HOPE "
        "Flyer.pdf, HOPE Service Consent.pdf, Connect & Chat Group Flyer.pdf and HOPE Fillable "
        "Group.pdf, all under /sites/default/files/2025-07/. "
        "CATCHMENT: Vanier is \"the Lead Agency for the London-Middlesex service area\" and \"the "
        "multi-service lead agency in London and Middlesex County\" — City of London YES, all eight "
        "Middlesex municipalities YES. ⚠ NOTE THE GRAIN: the lead-agency designation is a SYSTEM-LEVEL "
        "fact about London-Middlesex as one service area, and it is separate from whether HOPE's "
        "monthly groups physically sit in the county (they are not published as doing so). Vanier's "
        "address is in London (871 Trafalgar Street, N5Z 1E6). Lead agency ≠ every service delivered "
        "in every township — the same distinction the London addendum draws about the City's own CMSM "
        "designation. "
        "CONTACT: hope@vanier.com; 226-235-4426 (this number comes from a Community Living London "
        "newsletter of April 2026, not from Vanier's own page — flagged rather than presented as "
        "first-party). ⚠ THE PAGE IS REACHABLE ONLY FROM THE SITEMAP AND THE SERVICE INDEX — it is not "
        "in the main nav. ⚠ Every URL in Vanier's sitemap is declared as http://; they redirect, but "
        "store the https form. Documents dated 2025-07."),
)

P(  # L109 arm 1
    program_id="prog_cpri_ddbac",
    name="Dual Diagnosis Behaviour and Anxiety Clinic (CPRI, London)",
    short_name="CPRI DDBAC",
    plain_language_summary=(
        "Assessment and a service plan for children and youth aged 2 to 18 who have BOTH a "
        "developmental disability AND mental health concerns, behaviour problems or emotional "
        "disorders. Clinicians meet with the caregiver and the child, talk through what is happening "
        "and create a service plan. Be clear on two things: it is an assessment-and-plan service "
        "rather than ongoing therapy; and you cannot self-refer — the outpatient referral form must be "
        "SIGNED BY YOUR CHILD'S DOCTOR. It is a provincially operated facility at 600 Sanatorium Road "
        "in London, so a London or Middlesex family gets proximity, not priority — a family anywhere "
        "in Ontario has the same claim. English and French, with French interpretation on request. "
        "519-858-2774 or 1-877-494-2774; cpri.intake@ontario.ca."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Child and Parent Resource Institute (CPRI) — an Ontario government facility",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="2", age_max="18", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="developmental_disability|mental_health",
    diagnosis_gate_notes=(
        "\"Children 2-18 years with a developmental disability and mental health concerns, behaviour "
        "problems, or emotional disorders.\" ⚠ THE REAL GATE IS A DOCTOR'S SIGNATURE, NOT GEOGRAPHY: "
        "\"Fill out outpatient referral form * must be signed by child's doctor.\" A family cannot "
        "self-refer, and it is the thing they will not guess."),
    typical_annual_value_notes="No fee stated; a provincially operated facility. Ship as \"no fee published\", not as a positive \"free\".",
    application_lifecycle="one_time",
    overview_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12654",
    amount_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12654",
    eligibility_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12654",
    apply_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12654",
    contact_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12654",
    last_verified_date=V, confidence="medium",
    notes=(
        "L109, arm 1 of 2. WHAT ACTUALLY HAPPENS: \"clinicians meet with parent/caregiver and child to "
        "discuss needs and concerns, and create service plan.\" It is assessment-and-plan, not ongoing "
        "treatment; a family expecting therapy should know. "
        "⚠ CPRI HAS TWO DIFFERENT FRONT DOORS AND THE ROW MUST NOT COLLAPSE THEM. Outpatient clinics "
        "are physician-referred to cpri.intake@ontario.ca. But CPRI's LIVE-IN door has MOVED: Vanier's "
        "Tandem page states \"All referrals for live-in treatment (Humana, Vanier, CPRI) will now "
        "follow our coordinated access shared pathway… by calling Tandem at 519-433-0334.\" Two routes "
        "into one provincial institution. "
        "SEE ALSO prog_cpri_ias — Interdisciplinary Autism Services, a sibling clinic with a DIFFERENT "
        "age band and a wider gate (it accepts SUSPECTED diagnosis and has no lower age bound). "
        "FRENCH: \"English * French * French website * French interpretation available upon request.\" "
        "CATCHMENT: catchment is \"Ontario\", so City of London YES and all eight Middlesex "
        "municipalities YES on identical terms — AREA-UNIFORM. ⚠ THE LOCAL FACT IS SITING, NOT "
        "PRIORITY: 600 Sanatorium Rd, London N6H 3W7 (London West). A Thunder Bay family has the same "
        "claim on CPRI as a London one. What London and Middlesex families get is proximity — worth "
        "stating plainly and not overstating. "
        "HISTORICAL CONTEXT worth carrying: the London Down Syndrome Association \"began as a Parent "
        "Support Group through the CPRI in 1983\" — CPRI has long been the local hub for this "
        "population. Contact 519-858-2774 / 1-877-494-2774; cpri.intake@ontario.ca. Record last "
        "completely updated 7 August 2026."),
)

P(  # L109 arm 2
    program_id="prog_cpri_ias",
    name="Interdisciplinary Autism Services (CPRI, London)",
    short_name="CPRI IAS",
    plain_language_summary=(
        "Assessment for children and youth 18 and under who have — or are SUSPECTED of having — "
        "complex autism spectrum disorder. Clinicians work with the child and family to review current "
        "concerns: symptoms, interfering behaviour and the diagnosis itself. Note two differences from "
        "CPRI's dual-diagnosis clinic: there is no lower age bound, and a suspected diagnosis is "
        "enough — you do not need a confirmed one. Like the other clinic, you cannot self-refer: the "
        "outpatient referral form must be signed by your child's doctor. 519-858-2774 or "
        "1-877-494-2774; cpri.intake@ontario.ca; 600 Sanatorium Road, London."),
    jurisdiction="local_on", serves_municipalities=NINE, administering_tier="",
    administering_body="Child and Parent Resource Institute (CPRI) — an Ontario government facility",
    program_type="direct_service", acquisition_model="discretionary_allocation",
    age_min="0", age_max="18", is_gateway="false", is_means_tested="false",
    eligible_diagnosis_categories="autism",
    diagnosis_gate_notes=(
        "\"Children 18 years and younger diagnosed with, or SUSPECTED of having, complex autism "
        "spectrum disorder.\" ⚠ TWO DIFFERENCES FROM DDBAC THAT MATTER: no lower age bound, and a "
        "SUSPECTED diagnosis is accepted. The referral gate is the same: \"Fill out outpatient "
        "referral form * must be signed by child's doctor.\""),
    typical_annual_value_notes="No fee stated; a provincially operated facility. Ship as \"no fee published\".",
    application_lifecycle="one_time",
    overview_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12649",
    amount_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12649",
    eligibility_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12649",
    apply_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12649",
    contact_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12649",
    last_verified_date=V, confidence="medium",
    notes=(
        "L109, arm 2 of 2 — shipped as its own row rather than as a footnote to prog_cpri_ddbac "
        "because the age band and the diagnostic gate both differ. \"Assessment of children and youth "
        "with a suspected or confirmed diagnosis of complex autism spectrum disorder * clinicians work "
        "with child and family to review current concerns such as symptoms, interfering behaviour, and "
        "diagnosis.\" "
        "FRENCH: \"English * French * French website * French interpretation available upon request.\" "
        "CATCHMENT: Ontario — City of London YES, all eight Middlesex municipalities YES, area-uniform "
        "on identical terms; the local fact is siting (600 Sanatorium Rd, London N6H 3W7), not "
        "priority. Record last completely updated 7 August 2026."),
)

P(  # L160 — federal / national
    program_id="prog_cfmws_child_youth_disability_reimbursement",
    name="National Child and Youth Disability Reimbursement Program (Support Our Troops / CFMWS)",
    short_name="SOT disability reimbursement",
    plain_language_summary=(
        "For serving Canadian Armed Forces members — Regular and Reserve Force — with a school-aged "
        "child with a disability who needs accommodations to access their education. It reimburses up "
        "to $1,500 a year for assessments and therapies and up to $1,000 for equipment, to a combined "
        "$2,500 per applicant per fiscal year, for costs not already covered by insurance. ⚠ Three "
        "things shape how you use it. There is no pre-approval — you pay first and submit PAID "
        "invoices with a qualified professional's validation and the member's Member Personnel Record "
        "Resume. Applications are only accepted inside three windows a fiscal year, first-come "
        "first-served until that window's money runs out, so apply on the day a window opens rather "
        "than before it closes. And camps, respite care and tutoring are explicitly excluded — the two "
        "things caregivers ask for most. One useful softener: \"Additional populations will be "
        "considered on a case-by-case basis\", so a family who is not currently serving should ask "
        "rather than assume they are out. education@cfmws.com; locally, SWOMFRC on 519-660-5366."),
    jurisdiction="federal", serves_municipalities="", administering_tier="",
    administering_body="Support Our Troops — the charitable arm of Canadian Forces Morale and Welfare Services (CFMWS)",
    program_type="reimbursement_funding", acquisition_model="discretionary_allocation",
    is_gateway="false", is_means_tested="false", eligible_diagnosis_categories="any",
    diagnosis_gate_notes=(
        "\"Currently serving Regular and Reserve Force CAF members with dependent school-aged children "
        "with disabilities who require accommodations to access their education… Dependent school-aged "
        "children must be enrolled in an accredited elementary or secondary school or following a "
        "homeschool program.\" ⭐ AND A SOFTENER THE POOL ROW TREATED AS A HARD GATE: \"Additional "
        "populations will be considered on a case-by-case basis.\" A veteran or otherwise-connected "
        "family should be told to ask rather than be turned away. Expenses must be \"validated by "
        "qualified professional\"."),
    typical_annual_value_low="0", typical_annual_value_high="2500",
    typical_annual_value_notes=(
        "\"The program provides a one-time reimbursement per category of support per child per fiscal "
        "year: Assessments/therapies, up to a maximum of $1,500, not already covered by insurance; "
        "and/or Equipment, up to a maximum of $1,000, not already covered by insurance\" — and the "
        "combined cap the pool row omitted, \"up to a total of $2,500 per applicant per fiscal year\". "
        "⚠ IT STACKS BEHIND INSURANCE — only what is \"not already covered\". EXCLUSIONS, verbatim and "
        "severe for this population: \"Camps, respite care, tutoring services, life sustaining medical "
        "services, medical travel expenses\" and \"Warranties, repair/replacement packages, cellular "
        "devices, delivery/shipping fees, accessories… life sustaining medical equipment/"
        "prescriptions.\" ⭐ BUT THE EQUIPMENT EXCLUSION IS SOFTER THAN IT READS: \"Replacement of "
        "previously reimbursed devices that have become broken or unusable may be considered on a "
        "case-by-case basis, subject to program eligibility criteria, the availability of funding…\""),
    application_lifecycle="annual",
    overview_url="https://cfmws.ca/support-services/education/education-supports/national-child-and-youth-disability-reimbursement-program",
    amount_url="https://cfmws.ca/support-services/education/education-supports/national-child-and-youth-disability-reimbursement-program",
    eligibility_url="https://cfmws.ca/support-services/education/education-supports/national-child-and-youth-disability-reimbursement-program",
    apply_url="https://cfmws.ca/support-services/education/education-supports/national-child-and-youth-disability-reimbursement-program",
    contact_url="https://cfmws.ca/support-services/education/education-supports/national-child-and-youth-disability-reimbursement-program",
    last_verified_date="2026-08-21", confidence="high",
    notes=(
        "L160. ⚠ CLASSIFICATION FLAG FOR THE MERGE: this is authored as jurisdiction=federal with an "
        "EMPTY serves_municipalities, which is correct in substance (the gate is CAF service, not "
        "geography) but means it renders into the SHARED CORE rather than the London slice. It was "
        "found on a London-area pass; the orchestrator should decide whether to accept it into core or "
        "hold it. Flagged in london_batch2_EDITS.md. "
        "⚠ THE FORM DOES NOT EXIST BETWEEN WINDOWS and a family told \"apply now\" out of window finds "
        "nothing — the page says so itself: \"The request for reimbursement form will be available "
        "here in the next application window\", with a notification list to join in the meantime. Ship "
        "that with its observation date (2026-08-21). "
        "AFTER YOU APPLY: \"Eligible submissions will receive a separate form by email to provide "
        "banking information required for reimbursement. Non-eligible submissions will be notified of "
        "denial. Please check your email for your application status.\" "
        "⚠ URL TRAP: the intuitive slug "
        "/support-services/families/children-youth/families-with-children-youth-with-disabilities is a "
        "404 carrying 24,664 bytes of chrome; the real one is …/families-with-special-needs and only "
        "the sitemap gives it. ⚠ The page footer reads \"© 2024 CFMWS\" — A COPYRIGHT FOOTER IS NOT A "
        "CURRENCY SIGNAL IN EITHER DIRECTION; the dated windows settle it. "
        "AREA-UNIFORM: uniformly true for a City of London family and for a family in all eight "
        "Middlesex municipalities. Locally, SWOMFRC (the military family resource centre) on "
        "519-660-5366. education@cfmws.com; Support Our Troops, 4210 Labelle Street, Ottawa ON K1A "
        "0K2, supportourtroops@cfmws.com."),
    funding_period_rules=(
        "Applications are accepted ONLY inside three windows each fiscal year, and the fiscal year "
        "begins 1 April. As published on 2026-08-21 for FY2026-27: \"Application Window 1: 15 June "
        "2026 at 06:00 – 3 July 2026 at 16:00; Application Window 2: 15 October 2026 at 06:00 – 5 "
        "November 2026 at 16:00; Application Window 3: 15 February 2027 at 06:00 – 5 March 2027 at "
        "16:00. All application window open and close times are listed in Eastern Time (ET). Each "
        "application window accepts receipts dated at any time during the fiscal year, starting 1 "
        "April 2026.\" ⚠ MONEY CAN RUN OUT BEFORE A WINDOW CLOSES: \"Reimbursement requests will be "
        "accepted within designated application windows or until the maximum funding amount for the "
        "application window is reached, whichever comes first.\" So the instruction is \"apply on the "
        "day the window opens\", not \"apply before it closes\". ⭐ AND A FLEXIBILITY WORTH KNOWING: "
        "\"You may submit assessment/therapy receipts in one application window and equipment receipts "
        "in a different application window.\""),
    program_mechanics=(
        "⚠ THE FAMILY PAYS FIRST: \"There is no pre-approval process; all required validating "
        "documents and paid invoices must be submitted together in the Request for Reimbursement "
        "Form.\" The submission must include the member's Member Personnel Record Resume, professional "
        "validation of the disability-related expense, AND the paid receipts, together. \"Submitting "
        "the reimbursement request form does not guarantee funding.\""),
)


# ═════════════════════════════════════════════════════════════════════════════
# LOCAL RESOURCES
# ═════════════════════════════════════════════════════════════════════════════

R(  # L015 + L056 + L111
    resource_id="loc_middlesex_human_services",
    name="County of Middlesex — Human Services (the Middlesex County Benefits Team)",
    short_name="Middlesex Human Services",
    plain_language_summary=(
        "The County's own social-services department, and the door for the benefits London does NOT "
        "deliver for county residents: discretionary benefits, burial assistance, the reusable hygiene "
        "benefit, the Homelessness Prevention Program and Ontario Works. Phone 519-434-7321, select "
        "extension 2, then extension 4 — a plain extension number will not reach the Benefits Team. "
        "For housing and homelessness help the number is 519-930-1012, which is also the County's "
        "Community Navigator line. ⚠ The offices are at 399 Ridout Street North IN LONDON, but this is "
        "a County service for the eight Middlesex municipalities: City of London residents are "
        "explicitly not eligible for County discretionary benefits and are served by the City's own "
        "desk on 519-661-5910."),
    resource_type="program_administrator", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=EIGHT,
    service_system_region="County of Middlesex",
    administers_programs=("prog_middlesex_discretionary_benefits|prog_middlesex_burial_assistance|"
                          "prog_middlesex_reusable_hygiene|prog_middlesex_hpp"),
    address="399 Ridout Street North, London, ON N6A 2P1",
    phone="519-434-7321 ext. 2 then ext. 4 (Benefits Team); 519-930-1012 (housing and homelessness / Community Navigator)",
    overview_url="https://www.middlesex.ca/departments/human-services",
    intake_url="https://www.middlesex.ca/departments/human-services/discretionary-benefits",
    contact_url="https://www.middlesex.ca/departments/human-services",
    last_verified_date=V, confidence="high",
    notes=(
        "L015 + L056 + L111. ⚠ THE STRUCTURAL FACT THIS ROW EXISTS TO CARRY: London holds the "
        "service-system-manager DESIGNATION for the whole area, and the COUNTY OF MIDDLESEX DELIVERS "
        "Ontario Works, child-care fee subsidy and discretionary benefits ITSELF for the eight. Those "
        "are different facts and the second is the one a family acts on. service_system_role is "
        "deliberately LEFT EMPTY here — the County is not the CMSM and tagging it as one would "
        "contradict the crosswalk, which names the City of London as CMSM for all nine. "
        "⚠ THE COUNTY'S \"COMMUNITY SUPPORTS\" DIRECTORY (middlesex.ca/humanservices/communitysupports) "
        "IS VALUABLE AND PARTLY STALE — NEVER QUOTE A DATED FACT OUT OF IT WITHOUT CHECKING THE "
        "DEDICATED PAGE BEHIND IT. Two measured defects: it says \"The 2025 Ontario Renovates Program "
        "has closed - please check back in the spring for the 2026 application package\" while the "
        "dedicated Ontario Renovates page says \"Now accepting applications for 2026!\" — two pages on "
        "one governmental domain disagreeing, and the directory is the wrong one. And its free-tax-"
        "clinic entry still lists 2022/2023 tax-year documents in August 2026. Internal "
        "inconsistencies: Next Wave YOU appears at both 32 Front St W and 23 Front St W on the same "
        "page; HPP carries both (519) 434-7321 and 519-930-1012; \"Reach Out Program - Coming Soon\" "
        "is an unfilled placeholder. "
        "⭐ WHAT THE DIRECTORY IS GENUINELY GOOD FOR: it is the only place in this sweep that states, "
        "IN THE COUNTY'S OWN VOICE, which bodies serve \"Middlesex County\" versus \"London & "
        "Middlesex\" — a per-entry catchment field. Examples that settle other rows: WRRC \"Serves "
        "Middlesex County\" · Anova \"Serves London & Middlesex\" · Reach Out \"Serves Elgin, Middlesex "
        "& London\" · Community Navigator \"Serves Middlesex County\", 34B Frank St, Strathroy, "
        "519-930-1012 · CMHA TVAMHS, 21 Richmond St, Strathroy, (519) 245-0120, \"Serves Middlesex "
        "County\" · Victim Services Middlesex-London, (519) 661-5636, \"Serves London & Middlesex\" · "
        "NLSLM, (519) 438-2890, \"Serves London & Middlesex\". "
        "INsite (Vanier) free, immediate, confidential counselling runs every THURSDAY with named "
        "clinic sites in five of the eight: \"Dorchester - Dorchester Community Church · Glencoe - "
        "Quest Centre · Lucan - Lucan Public Library · Parkhill - Parkhill Public Library · Strathroy "
        "- Next Wave Youth Centre.\" "
        "⭐ A VERIFIED ABSENCE AT THE RIGHT GRAIN, WITH ITS METHOD NAMED: the County runs NO adult day "
        "programme. Tested five ways — a 1,568-URL sitemap grep, an \"adult day\" grep across every "
        "fetched page, the six-page Long-Term Care tree read in full, the Community Supports directory "
        "read in full, and a 2,460-file media-store filename scan — all zero. County-run respite in "
        "Middlesex is a Strathmere Lodge short-stay bed, or nothing County-run. ⚠ THAT IS NOT THE "
        "WHOLE PICTURE and the answer must say so: Diversified Dynamic Care in Arva runs a PRIVATE "
        "adult day programme inside Middlesex Centre. \"No County-run adult day programme\" and \"no "
        "adult day programme\" are different findings. "
        "⚠ Email addresses render as the Drupal @email placeholder across middlesex.ca and are "
        "recoverable only from the pages' ROT13-encoded attributes: benefits@middlesex.ca, "
        "outreach@middlesex.ca. ⚠ Some department pages are reachable from the sitemap but NOT from "
        "the menu-shaped path, which returns a 200 with a \"Page not found\" body. "
        "⚠ FLAGGED FOR A LATER PASS: the County's Human Services → Children's Services menu lists, "
        "live, \"Child Care Service Plan · Middlesex and London Child Care Waitlist (OneHSN) · Child "
        "Care Centres · Childcare Fee Subsidy Program · Canada-Wide Early Years and Child Care Program "
        "· Fanshawe College Bursary – Early Childhood Education Program.\" The COUNTY-SIDE CHILD-CARE "
        "FEE SUBSIDY is authorable from middlesex.ca/departments/human-services/children-s-services and "
        "is not in this batch."),
    service_system_role="",
)

R(  # L009
    resource_id="loc_strathmere_lodge",
    name="Strathmere Lodge (County of Middlesex long-term care home)",
    short_name="Strathmere Lodge",
    plain_language_summary=(
        "The County of Middlesex's own not-for-profit long-term care home, 160 residents on a "
        "five-acre site outside Strathroy, rebuilt in 2006 — with a dementia special care area and "
        "SHORT-STAY RESPITE beds, which is the part most relevant to a family under 65. Two named "
        "people are worth asking for rather than the switchboard: Kristie Ouellette, Resident & Family "
        "Liaison, ext. 6223, if you are navigating admission; and Behavioural Supports Ontario at ext. "
        "6322 if the question is responsive behaviours. ⚠ You do not apply to the Lodge: applications, "
        "the waiting list and the monthly co-payment are all decided by Ontario Health atHome, on "
        "519-473-2222 (the County's own page still calls it by its old name, HCCSS South West — that "
        "organisation no longer exists under that name). Subsidies are available for people who cannot "
        "afford the basic accommodation rate. Dental care is NOT provided and is the resident's own "
        "responsibility, though staff will book appointments and drive within Strathroy."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="County of Middlesex; admission co-ordinated by Ontario Health atHome",
    address="599 Albert Street, Box 5000, Strathroy, ON N7G 3J3",
    phone="519-245-2520 (Resident & Family Liaison ext. 6223; Behavioural Supports Ontario ext. 6322)",
    overview_url="https://www.middlesex.ca/departments/long-term-care",
    intake_url="https://www.middlesex.ca/departments/long-term-care/admissions-care",
    contact_url="https://www.middlesex.ca/departments/long-term-care",
    last_verified_date=V, confidence="high",
    notes=(
        "L009 + L056. ⚠ AGE CAUTION AND SCOPE: long-term care is overwhelmingly a 65+ setting and this "
        "project's population is 0–65. The genuinely in-scope pieces are SHORT-STAY RESPITE and "
        "BEHAVIOURAL SUPPORTS ONTARIO, plus the fact that adults under 65 with young-onset dementia, "
        "acquired brain injury or very high care needs do enter LTC. Do not present this as a general "
        "0–65 row; present the respite and the named contacts. County respite here is quoted at "
        "$44.38/day in the sweep material — confirm before quoting. "
        "⚠ A STALE ORGANISATION NAME ON A LIVE GOVERNMENT PAGE, confirmed first-party: the admissions "
        "page reads \"All applications are handled through Home and Community Care Support Services "
        "South West (HCCSS) (please call 519-473-2222).\" HCCSS NO LONGER EXISTS UNDER THAT NAME — it "
        "is Ontario Health atHome. Carry the NUMBER; a caregiver searching \"HCCSS South West\" today "
        "finds nothing. This is the second row in this batch with the same defect (see "
        "loc_sjhc_osi_clinic). "
        "WHAT ONTARIO HEALTH ATHOME DECIDES, quoted because it saves a family a call: \"HCCSS will "
        "tell you the eligibility criteria, the types of information you need to give them, how the "
        "admission process works, how to get on the waiting list, the prospective-resident's rights, "
        "and the monthly co-payment rates.\" Applications, waitlist and co-payment are NOT handled by "
        "the Lodge. "
        "⚠ DENTAL IS NOT PROVIDED and families assume otherwise: \"Dental care is not provided and is "
        "the responsibility of the resident. Our staff will assist with making dental appointments and "
        "provide transportation within Strathroy\" — the transport help stops at the town line. "
        "CONFIRMED: 160 residents in five 32-bed home areas (Hickory Woods, Arbour Glen, Parkview "
        "Place, Bear Creek, Sydenham Meadows); rebuilt 2006; RN/RPN on duty 24 hours; medical director "
        "Dr. Philip Vandewalle; \"Each resident will be assigned a physician; however, residents may "
        "continue with their own physician with their agreement\"; \"Most medications are provided "
        "without charge under the Ontario Drug Benefit Plan\"; \"Our staff will help arrange for "
        "custom wheelchairs and other mobility devices, dentures, glasses, and hearing aids\"; "
        "specialised foot care by a contracted RPN; a Lodge-operated bus for local recreation; a "
        "Residents' Council and a published Family Council brochure; guest meals $9.00. Subsidies: "
        "\"Subsidies from the Ministry of Health and Long-Term Care are available for those who cannot "
        "afford the full rate of basic accommodation.\" "
        "⚠ RATES: the County publishes BOTH the current and the coming year's accommodation rates — "
        "phrase it that way, never as a single year. "
        "CATCHMENT: City of London family YES (a London resident may be placed here; placement is by "
        "the provincial co-ordinator, not by residence). All eight Middlesex municipalities YES, and "
        "this is THEIR County-owned home. ⚠ But the practical answer differs: for the eight it is the "
        "local home; for a London family it is a 25-minute drive out of the city — do not present it "
        "as a London option without saying where it is. "
        "The County's own LTC page cross-links \"VON Accessible Transportation Program and Dental "
        "Hygiene Services\" — independent confirmation that VON Middlesex-Elgin is the transport "
        "answer the County itself points residents to. "
        "CURRENCY IS STRONG: an August 2026 Family Newsletter (4 pages) lists events on 4, 11, 12, 21, "
        "26 and 29 August 2026 and records a change \"effective July 1, 2026\" moving monthly "
        "accommodation and trust-account statements from post to email — already in effect, phrase in "
        "the past-completed tense. Staff emails render as the Drupal @email placeholder — do not "
        "record them. Strathmere Lodge also has its own separate website, linked from the County "
        "footer, not swept."),
    service_system_role="",
)

R(  # L052
    resource_id="loc_london_middlesex_childcare_waitlist",
    name="London and Middlesex Region Child Care Waitlist (OneHSN / \"OneList\")",
    short_name="OneList child care waitlist",
    plain_language_summary=(
        "One online waitlist for licensed child care covering BOTH the City of London and the County "
        "of Middlesex — \"One application. One list.\" ⚠ And one rule that catches families out, "
        "published only inside the system itself: \"You must apply for child care prior to completing "
        "your child care subsidy application.\" If you go to the City or the County counter first "
        "asking for subsidy, you are in the wrong order. ⚠ The LIST is shared; the SUBSIDY is not. A "
        "London family applies to the City; a county family applies to the County — the system itself "
        "links to two different websites. It travels under two names, OneHSN and OneList, so search "
        "both. Extended hours: 3rd and 4th Tuesday, 8:30 to 6:00. One thing to know before you apply: "
        "\"If your child has attended a child care centre in the past, information regarding "
        "outstanding child care fees may be shared between child care operators before your child is "
        "placed again.\""),
    resource_type="intake_routing", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="City of London and County of Middlesex (shared waitlist, two separate subsidy programs)",
    administers_programs="",
    address="Manager of Children's Services, 151 Dundas St., London, ON N6A 4L6; and Suite 248 - 355 Wellington St, London, ON N6A 3N7",
    phone="519-661-4834",
    overview_url="https://london.onehsn.com/",
    intake_url="https://london.onehsn.com/",
    contact_url="https://london.onehsn.com/",
    last_verified_date=V, confidence="high",
    notes=(
        "L052. ⚠⚠ THIS IS THE ROW WHERE \"ONE LIST\" AND \"TWO DOORS\" MUST NEVER BE COLLAPSED INTO "
        "ONE SENTENCE — it is the single most misroutable fact on the child-care axis in this area. "
        "The shared system says it itself, which is the strongest possible place for it to come from: "
        "\"The City of London and the County of Middlesex Child Care Fee Subsidy programs help "
        "families pay for licensed child care so they can go to work or school\", followed by TWO "
        "SEPARATE LINKS, one to london.ca and one to middlesex.ca. Plural \"programs\". This is the "
        "two-body answer the London structural addendum says the pool carries only one side of. And "
        "the two differ in a way that matters: the County does NOT name OW or ODSP as a qualifying "
        "category where London does. "
        "⚠ IT TRAVELS UNDER TWO NAMES: the County calls it OneHSN; the London-Middlesex family portal "
        "calls it \"OneList\". Carry both as aliases or a family searching one will not find the "
        "other. The page title is literally \"City of London & County of Middlesex | Child Care "
        "Waitlist\". "
        "⚠ THE SEQUENCING RULE IS PUBLISHED NOWHERE BUT INSIDE THE SYSTEM'S OWN MODAL, verbatim: \"You "
        "must apply for child care prior to completing your child care subsidy application. To "
        "Continue, click Apply to Programs below or Cancel to return to the Home screen.\" "
        "⭐ EXTENDED HOURS — the only after-hours window published anywhere on this axis, and exactly "
        "what a working caregiver needs: \"3rd and 4th Tuesday 8:30 to 6:00.\" "
        "⚠ A COLLECTION NOTICE WITH A REAL CONSEQUENCE: \"If your child has attended a child care "
        "centre in the past, information regarding outstanding child care fees may be shared between "
        "child care operators before your child is placed again.\" A family with an old balance should "
        "know that before they apply. "
        "TWO REAL ADDRESSES, both carried and not merged: the collection notice gives \"Manager of "
        "Children's Services 151 Dundas St., London, ON N6A 4L6. Tel: 519 661-4834\" while the "
        "service-manager block gives \"Suite 248 - 355 Wellington St, London, N6A 3N7\". Two "
        "postcodes, one phone number. "
        "CATCHMENT: City of London YES, all eight Middlesex municipalities YES — the LIST is genuinely "
        "shared. Currency: the page footer renders a live server timestamp (observed 2026-08-21) and "
        "\"Copyright © 2026 OneHSN\", Version 3.133.0.4."),
    service_system_role="",
)

R(  # L119
    resource_id="loc_london_housing_access_centre",
    name="Housing Access Centre (City of London and County of Middlesex)",
    short_name="Housing Access Centre",
    plain_language_summary=(
        "The single access centre for rent-geared-to-income community housing across BOTH the City of "
        "London and the County of Middlesex — one of the very few instruments in this area that is "
        "genuinely the same for a city family and a county family. ⚠ The thing to know before you "
        "apply is the sequencing, and it appears on no web page: alongside the housing application you "
        "complete an Independent Living Assessment, and it requires that any support services you need "
        "are ALREADY ARRANGED — \"If support services are required they must be arranged for by the "
        "applicant prior to housing.\" So case management, life-skills training, rehabilitation or "
        "treatment supports have to be lined up BEFORE the housing application can succeed. The form "
        "also needs a WITNESS SIGNATURE, so you cannot complete it alone. Housing Access Centre, Citi "
        "Plaza, 355 Wellington Street, Suite 248, London; 519-661-0861; hac@london.ca."),
    resource_type="intake_routing", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="City of London and County of Middlesex (Housing Services Act, 2011, ss. 169-176)",
    administers_programs="",
    address="Citi Plaza, 355 Wellington Street, Suite 248, 2nd Floor, London, ON N6A 3N7",
    phone="519-661-0861",
    overview_url="https://london.ca/business-development/resources-community-housing-providers",
    intake_url="https://london.ca/sites/default/files/2020-08/Independent%20Living%20Assessment.pdf",
    contact_url="https://london.ca/business-development/resources-community-housing-providers",
    last_verified_date=V, confidence="high",
    notes=(
        "L119. ⚠ THIS IS THE EXCEPTION THAT PROVES THE ADDENDUM'S RULE, AND SAYING SO PRECISELY "
        "PREVENTS THE OPPOSITE ERROR. Housing is one of the four split social services the London "
        "addendum flags — but on THIS instrument it is not split: the City runs ONE access centre for "
        "both tiers. The form states it twice: \"Housing Access Centre (HAC) for the City of London & "
        "County of Middlesex\" in the header, and in the collection notice \"collected by the City of "
        "London Housing Access Centre on behalf of Housing Providers in the City of London and the "
        "County of Middlesex, pursuant to the Housing Services Act (2011) Sections 169-176.\" THE "
        "SPLIT IN HOUSING IS IN DELIVERY AND IN DISCRETIONARY BENEFITS, NOT IN THE RGI WAITING LIST. "
        "⭐ THE INDEPENDENT LIVING ASSESSMENT IS THE ROW'S REAL CONTENT and it reads as an exclusion, "
        "which is what it is. Verbatim: \"In order to be eligible, the applicant must be able to live "
        "independently in a housing unit with or without support services. If support services are "
        "required they must be arranged for by the applicant prior to housing.\" The three "
        "requirements: (1) \"Able to manage the activities of daily living such as: Mobility · "
        "Budgeting · Housekeeping · Cooking · Personal hygiene\"; (2) \"Able to assume the "
        "responsibility of a tenant/member under the Residential Tenancies Act (2006) and/or The "
        "Co-operative Corporations Act, which includes paying rent/member charge and maintaining the "
        "unit in a good state of repair\"; (3) \"Be in receipt of any needed support services, such "
        "as: Case management · Life skills training · Social or vocational/rehabilitation services · "
        "Treatment program, such as assessment and counseling.\" The form also asks \"Is there a "
        "substitute decision-maker in place for your financial affairs?\" ⚠ REQUIREMENT 3 PLUS THE "
        "\"PRIOR TO HOUSING\" SENTENCE MEANS THE SUPPORTS MUST BE IN PLACE BEFORE THE APPLICATION CAN "
        "SUCCEED. That sequencing is the single most useful thing here and it appears on no web page. "
        "⚠ A WITNESS SIGNATURE IS REQUIRED: the declaration block ends \"Name of witness: _______ "
        "Signature of witness: _______\" alongside the applicant's own. An applicant filling this in "
        "alone cannot complete it — for an isolated applicant that is a real barrier, invisible from "
        "any web page. "
        "⚠ AND A BROAD CONSENT TO DISCLOSURE, not optional: \"I hereby authorize the release of any "
        "required information to the Housing Access Centre… and provide a copy to the Housing Provider "
        "if requested.\" The privacy notice adds that information \"may be disclosed to housing "
        "providers, other municipal or provincial departments and agencies that assist in the "
        "provision of social housing and social agencies providing social assistance\", and \"All "
        "applicants must consent to the verification, disclosure and the transfer of information.\" "
        "⚠ THE POLICY DIRECTION IS FORWARD-LOOKING, from the City's RGI Implementation Update to CPSC "
        "of 13 April 2026: \"Households with assessed higher support needs will continue to be "
        "redirected toward alternative affordable options.\" Phrase as \"the City's April 2026 update "
        "says higher-support households will continue to be redirected\", not as a completed change. "
        "CURRENCY: the form is \"Form no. 3008 (rev. 2017.06)\" — nine years old and still the current "
        "instrument; say the revision date rather than implying it is new. It cites the Housing "
        "Services Act (2011) and the Residential Tenancies Act (2006). Found by enumerating "
        "london.ca's sitemap to the /business-development/resources-community-housing-providers index "
        "and its 97 PDFs."),
    service_system_role="",
)

R(  # L060
    resource_id="loc_lres",
    name="London Regional Employment Services (LRES) — Employment Ontario Service System Manager",
    short_name="LRES",
    plain_language_summary=(
        "The City of London is the Employment Ontario Service System Manager for a catchment covering "
        "the City of London, the County of Middlesex, St. Thomas–Elgin and Oxford. You do not walk "
        "into LRES itself — you walk into one of the providers it funds, and TWO OF THEM ARE "
        "DISABILITY-KEYED: Employment Solutions, which \"help individuals with disabilities find work, "
        "and help employers create opportunities\", and LEADS Employment Services, which has been "
        "providing \"specialized and customized services for people with disabilities and/or "
        "employment-related barriers\" since 1986. ⚠ The provider lists for the City and for the "
        "County are DIFFERENT — do not give a Middlesex family the City list. In the county, Community "
        "Employment Choices has staffed locations at the Parkhill Library, in Strathroy, in Glencoe, "
        "in Lucan and in Dorchester. LRES: 355 Wellington Street, London; 519-661-2525; "
        "LRES@LRESNetwork.ca."),
    resource_type="program_administrator", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="London catchment area (Employment Ontario Service System Manager: City of London)",
    administers_programs="",
    address="355 Wellington Street, London, ON",
    phone="519-661-2525",
    overview_url="https://london.ca/lresnetwork",
    intake_url="https://london.ca/lresnetwork/service-providers/county-middlesex",
    contact_url="https://london.ca/lresnetwork",
    last_verified_date=V, confidence="medium",
    notes=(
        "L060. CATCHMENT, verbatim from the City's own 2024–2027 business plan: \"London Regional "
        "Employment Services (LRES) is the lead for employment services delivery across the London "
        "catchment area that includes the City of London, County of Middlesex, St. Thomas–County of "
        "Elgin, and County of Oxford.\" One of Ontario's 15 Employment Ontario catchments; the City "
        "has held the designation since 2023. "
        "⚠ THE DESIGNATION IS A FACT ABOUT WHO HOLDS IT — THE FAMILY WALKS INTO A PROVIDER, NOT INTO "
        "LRES. And there are separate provider pages for the City and for the County "
        "(/lresnetwork/service-providers/city-london and /service-providers/county-middlesex), a rare "
        "instance of the City publishing a county-specific answer rather than a merged one. THE "
        "PROVIDERS DIFFER — do not give a Middlesex family the City list. "
        "⭐⭐ TWO DISABILITY-KEYED PROVIDERS NAMED ON THE CITY'S OWN PAGE: EMPLOYMENT SOLUTIONS — \"The "
        "team at Employment Solutions help individuals with disabilities find work, and help employers "
        "create opportunities. The team offers case management, job search programs, candidate "
        "development and coaching, and market research analysis… to promote client independence and "
        "community acceptance through proactive planning, job placement techniques, and education.\" "
        "(No verified standalone contact was captured for Employment Solutions in this batch, so it is "
        "named here rather than authored as its own row — recorded in london_batch2_EDITS.md as an "
        "open lead.) And LEADS EMPLOYMENT SERVICES — see loc_leads_employment_services. "
        "PHYSICAL SERVICE POINTS IN THE COUNTY: \"Community Employment Choices has locations at the "
        "Parkhill Library, in Strathroy and the Glencoe Library\" per this page — but CEC's own site "
        "publishes FIVE (Strathroy, Parkhill, Lucan, Glencoe, Dorchester). See "
        "loc_community_employment_choices; the five-location version is the current one and it gives "
        "Thames Centre a service point the three-location version does not. "
        "ALSO NAMED: Youth Opportunities Unlimited (YOU) — \"Since 1982, YOU has helped lead youth in "
        "London and Middlesex County… basic needs and housing; access to physical, mental or dental "
        "health care; or education and employment supports.\" "
        "⭐ A CLEAN, CITABLE, FIRST-PARTY ENUMERATION OF THE EIGHT, on a City of London page: \"The "
        "County of Middlesex encompasses the Township of Adelaide Metcalfe, Township of Lucan "
        "Biddulph, Municipality of Middlesex Centre, Municipality of Southwest Middlesex, Municipality "
        "of North Middlesex, Municipality of Strathroy-Caradoc, Municipality of Thames Centre, and the "
        "Village of Newbury.\" "
        "⚠ TOOLING NOTE THAT REFUTES A PHASE-A RULE: every london.ca path returned 200 FIRST TIME with "
        "a browser User-Agent — the \"a 403 is transient, retry it\" rule is wrong for this host; a "
        "default user agent 403s and a Chrome UA clears it. london.ca/sitemap.xml is a 299-byte INDEX; "
        "paginate ?page=1..3 for the full ~3,570 URLs. Currency: the Middlesex provider page carries "
        "\"Last modified: Wednesday, April 01, 2026\"; the SSM designation news release is dated "
        "Thursday 9 March 2023 (historical context, not currency)."),
    service_system_role="",
)

R(  # L058/L066/L117/L146 parent body
    resource_id="loc_tvcc",
    name="Thames Valley Children's Centre (TVCC)",
    short_name="TVCC",
    plain_language_summary=(
        "The children's treatment centre for London, Middlesex and southwestern Ontario, and the front "
        "door to most of what a family with a young disabled child needs here. It holds the SmartStart "
        "Hub designation for this region — the \"I have a worry and don't know where to start\" number "
        "is 519-685-8716 or 1-866-590-8822 ext. 58716. It is also the lead agency for the Infant "
        "Hearing and Blind-Low Vision Early Intervention programs across the southwest, runs School "
        "Therapy Services in publicly funded schools, delivers three of the Ontario Autism Program's "
        "caregiver-coaching models, and offers free 45-minute \"Talk With Me\" autism consultations "
        "including with a named francophone consultant. Same numbers, same eligibility from Newbury as "
        "from downtown London. 779 Base Line Road East, London; 519-685-8700."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="ctc_catchment",
    serves_municipalities=NINE,
    service_system_region="Thames Valley Children's Centre (TVCC)",
    administers_programs=("prog_tvcc_smartstart_hub|prog_southwest_infant_hearing|prog_tvcc_cmey|"
                          "prog_tvcc_talk_with_me"),
    address="779 Base Line Road East, London, ON N6C 5Y6",
    phone="519-685-8700 (intake 519-685-8716; toll-free 1-866-590-8822, then press 1)",
    overview_url="https://www.tvcc.on.ca/",
    intake_url="https://www.tvcc.on.ca/intake-referrals",
    contact_url="https://www.tvcc.on.ca/",
    last_verified_date=V, confidence="high",
    notes=(
        "L058 / L066 / L117 / L146. TVCC is the crosswalk's named Children's Treatment Centre for all "
        "nine municipalities, so service_system_role is tagged ctc_name and the catchment covers the "
        "full nine. "
        "⚠ DO NOT GENERALISE ONE TVCC CATCHMENT TO ANOTHER — this is measured and confirmed on live "
        "pages. SmartStart Hub: seven counties, NOT Lambton. Blind-Low Vision Early Intervention: "
        "eight counties, INCLUDING Lambton. Infant Hearing: eight counties including Lambton. Autism & "
        "Behavioural Services: \"available in all 10 counties of South-Western Ontario\". School "
        "Therapy Services: \"in publicly funded schools in London, Middlesex, Elgin, Oxford, Huron, "
        "Perth, Grey and Bruce counties\". Same agency, five different footprints. "
        "⚠⚠ THREE MEASURED TRAPS ON tvcc.on.ca: (1) /service/foundational-family-services — the path "
        "the search engines index — returns HTTP 403 CARRYING FULL SITE CHROME and the words \"You are "
        "not authorized to access this page.\" It is a Drupal node-access restriction, not a block on "
        "us. (2) /program/autism-behavioural-services is a 404 with full chrome while "
        "/autism-behavioural-services (no /program/) is the live page — the sibling path pattern does "
        "not hold. (3) tvcc.on.ca/sitemap.xml carries only 272 URLs, written with an http:// scheme, "
        "and does NOT contain /program/talk-me — a sitemap-only sweep produces false absences here. "
        "TVCC's own /search/node?keys= is the instrument that works. ⚠ The footer reads \"TVCC "
        "Copyright . All Rights Reserved\" with NO YEAR (script-injected) — do not cite a footer year "
        "as currency for this host. "
        "ROLES CARRIED HERE: SmartStart Hub (prog_tvcc_smartstart_hub) · Infant Hearing Program lead "
        "agency and coordinator for the Southwest region (prog_southwest_infant_hearing) · "
        "Caregiver-Mediated Early Years, three of the six provincial models "
        "(prog_tvcc_cmey) · Talk With Me / Foundational Family Services, with a named francophone "
        "consultant (prog_tvcc_talk_with_me). Also, and NOT authored in this batch: Blind-Low Vision "
        "Early Intervention, School Therapy Services, Preschool Speech and Language, and Autism & "
        "Behavioural Services core clinical services. "
        "CURRENCY is unusually clean: TVCC job postings dated 2026-08-12 and 2026-08-20 name \"Core "
        "Clinical Services, Foundational Family Services, Entry to School and Caregiver Mediated Early "
        "Years\" as its current programme set. General ABS contact: Shellee Hamilton, Autism Family "
        "Liaison, abs@tvcc.on.ca, 1-866-590-8822 ext. 53746. Fax 519-685-8689."),
    service_system_role="ctc_name",
)

R(  # L068
    resource_id="loc_vanier_childrens_mental_wellness",
    name="Vanier Children's Mental Wellness (also published as Vanier Children's Mental Health)",
    short_name="Vanier",
    plain_language_summary=(
        "The MCCSS-designated lead agency for the child and youth mental health system across London "
        "and Middlesex County, and a direct treatment provider itself. The number to write down is "
        "TANDEM, 519-433-0334 — it is the crisis and intake line for the whole local system and it is "
        "24/7. Vanier's own programmes include family therapy, in-home family service, day treatment, "
        "live-in treatment, an Assertive Community Treatment team, the H.A.V.E.N. eating disorders "
        "programme, Ontario's Western Hub for Tele-Mental Health, drop-in and Talk-In clinics, and "
        "HOPE, peer support run by caregivers for caregivers. Services are delivered in London and in "
        "the rural Middlesex communities of Strathroy, Parkhill, Glencoe, Dorchester and Lucan. Most "
        "services are provincially funded and free at the point of use — \"most\", which is the word "
        "they use. ⚠ Vanier's own instruction about how to make contact: \"In-person or telephone "
        "communication should be used instead of e-mail to discuss sensitive matters.\""),
    resource_type="intake_routing", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="London-Middlesex child and youth mental health service area (MCCSS-designated Lead Agency)",
    administers_programs="prog_vanier_talk_in|prog_vanier_hope",
    address="871 Trafalgar Street, London, ON N5Z 1E6",
    phone="519-433-3101 (Tandem Crisis and Intake Line, 24/7: 519-433-0334)",
    overview_url="https://www.vanier.com/lead-agency",
    intake_url="https://www.vanier.com/programs-services",
    contact_url="https://www.vanier.com/contact-us",
    last_verified_date=V, confidence="high",
    notes=(
        "L068. ⚠ THE ROUTE IS 24/7 AND EVERY PAGE SAYS SO: \"If you are in crisis, contact Tandem 24/7 "
        "at 519.433.0334.\" For a caregiver at 2 a.m. the \"24/7\" is the whole fact. "
        "THE LEAD-AGENCY DESIGNATION, quoted: \"Moving on Mental Health is a province-wide action plan "
        "initiated by the Ministry of Children and Youth Service in 2014… Vanier Children's Mental "
        "Wellness is the Lead Agency for the London-Middlesex service area. As Lead Agency, Vanier is "
        "responsible for working to improve the functioning of the system collaboratively with the six "
        "other agencies in our area that receive funding to deliver at least one of a set of seven "
        "specific children and youth mental health services, including brief services, crisis "
        "services, counselling and therapy, family caregiver support, residential/intensive Services, "
        "targeted prevention, and specialized consultation and assessment.\" \"In 2019, the Ministry "
        "of Health transferred responsibility for funding CYMH services.\" "
        "⭐ THE PROVIDER SET, ENUMERATED BY THE LEAD AGENCY ITSELF — a register, not a guess, and the "
        "highest-value list on this axis: 1. Boys and Girls Club of London · 2. Community Services "
        "Coordination Network (CSCN) — the same body that runs DSO South West Region and Passport, and "
        "a funded CYMH provider too · 3. Humana Community Services · 4. London Health Sciences Centre, "
        "Child and Adolescent Mental Health Care Program · 5. Merrymount Family Support and Crisis "
        "Centre · 6. St. Leonard's Community Services · 7. Vanier. ⚠ THE LIST IS UNDATED ON THE PAGE — "
        "medium confidence in its currency — but it is cross-corroborated from the other side by three "
        "rows in this area's pool (CSCN, Merrymount, Humana). "
        "PROGRAMME SET from /programs-services: Family Therapy · In Home Family Service · HOPE (\"run "
        "by parents, for parents\") · Live-In Treatment · ACT (Assertive Community Treatment Team) · "
        "Groups and Workshops · H.A.V.E.N. Eating Disorders Program · Tele-Mental Health, Ontario's "
        "Western Hub, hosted by Vanier · School Community Intervention Partnership (SCIP) · Child & "
        "Family Therapy · Day Treatment · Drop In Services (\"in various locations across London and "
        "rural Middlesex\"). Two matter disproportionately: HOPE is caregiver-facing peer support, and "
        "Drop In is the only no-appointment door in the set. "
        "⚠ COST IS HELD AT THE SOURCE'S OWN HEDGE: \"Most are supported through provincial funding and "
        "are offered at no cost to the family.\" \"Most\", not all — do not upgrade to \"free\". "
        "⚠ A PRIVACY INSTRUCTION THAT CHANGES HOW WE TELL A FAMILY TO MAKE CONTACT, verbatim from "
        "/contact-us: \"We caution against sharing sensitive matters through our website… In-person or "
        "telephone communication should be used instead of e-mail to discuss sensitive matters.\" "
        "Phone, don't email — pass on Vanier's own instruction rather than handing out the web form. "
        "⚠ TWO NAMES IN LIVE USE ON ONE SITE: the page title and footer read \"Vanier Children's "
        "Mental HEALTH\" while the body, nav and sitemap path use \"Mental WELLNESS\". Carry both as "
        "aliases or a family searching one will not find us pointing at the other. "
        "CATCHMENT, and the grain matters: \"Our services are provided in London and rural Middlesex "
        "communities (Strathroy, Parkhill, Glencoe, Dorchester, and Lucan)\" — those are DELIVERY "
        "SITES in five of the eight (Strathroy-Caradoc, North Middlesex, Southwest Middlesex, Thames "
        "Centre, Lucan Biddulph). Adelaide-Metcalfe, Middlesex Centre and Newbury are INSIDE the "
        "service area (\"London and Middlesex County\") but have NO NAMED LOCAL DELIVERY SITE — they "
        "travel. That distinction is the row; collapsing it either way is wrong. "
        "CONTACT: general 519-433-3101; Tandem 24/7 519-433-0334; fax 519.930.8690; askvanier@vanier.com "
        "(rendered on the page in [at]/[dot] obfuscation — decode it, do not store the obfuscated "
        "string). ⚠ NOT RE-VERIFIED: a French-language line \"519-433-3101 poste 228\" appears on the "
        "/tandem page, which was not loaded — flagged rather than presented as confirmed. "
        "⚠ vanier.com/sitemap_index.xml is a real 404; the working sitemap is /sitemap.xml (38 EN "
        "URLs), and every URL in it is declared http:// — store the https form. Currency: /about-us "
        "lastmod 2025-05-08, /contact-us 2025-02-04, plus a \"Tandem Walk In Flyer Revised September "
        "2025.pdf\"."),
    service_system_role="",
)


R(  # VON body
    resource_id="loc_von_middlesex_elgin",
    name="VON Canada — Middlesex-Elgin branch",
    short_name="VON Middlesex-Elgin",
    plain_language_summary=(
        "The Victorian Order of Nurses' local branch, and one body running several very different "
        "services: accessible and volunteer-driver transportation across Middlesex and Elgin, "
        "Special Services at Home coordination for children with disabilities, Passport fund "
        "management for adults, a Familyhome shared-living programme, overnight and weekend respite, "
        "and an adult day programme with three overnight respite beds at the Strathroy office. ⚠ THE "
        "CATCHMENT IS DIFFERENT FOR EACH ARM — do not answer the organisation, answer the arm. The "
        "branch page names only four communities (Elgin, London, Strathroy, Thames Centre); the "
        "transportation and Passport records reach further. Branch head office 1151 Florence St, "
        "London, 519-659-2273 option 0, Monday to Friday 8:30 to 4:30. Strathroy office 274 Head "
        "Street N, 519-245-3170 — ask for \"Accessible Transportation\"."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="VON Middlesex-Elgin (Middlesex and Elgin counties)",
    administers_programs=("prog_von_me_transportation|prog_von_me_ssah_coordination|"
                          "prog_von_me_passport_fund_mgmt|prog_von_me_familyhome|"
                          "prog_von_me_overnight_respite|prog_von_me_strathroy_adult_day"),
    parent_org="VON Canada (Victorian Order of Nurses)",
    address="Head office 100-1151 Florence St, London, ON N5W 2M7; Strathroy office 274 Head Street N, Strathroy, ON N7G 4L7",
    phone="519-659-2273 option 0 (London); 1-866-559-5532; home care 1-866-865-6711; Strathroy 519-245-3170; Family Supports intake 519-657-4570 ext. 22336 / ext. 22353",
    overview_url="https://von.ca/en/locations/middlesex-elgin",
    intake_url="https://von.ca/en/locations/middlesex-elgin",
    contact_url="https://von.ca/en/locations/middlesex-elgin",
    last_verified_date=V, confidence="high",
    notes=(
        "L037 / L056 / L062 / L076 / L162 / L164 / L170 — six pool rows, one body. ⚠ THE POOL'S "
        "`already_carried: No` WAS WRONG FOR EVERY VON ROW: data/local_resources.csv carries "
        "loc_von_hamilton and data/programs.csv carries five prog_von_hamilton_* rows. These London "
        "rows follow that established pattern (loc_von_middlesex_elgin + prog_von_me_*) rather than "
        "inventing one. ⚠ AND prog_von_hamilton_overnight_respite SITS ON THE SAME NATIONAL PAGE as "
        "prog_von_me_overnight_respite — Hamilton's Red-Book-sourced detail (\"24 hours starting at "
        "4pm\") MUST NOT be copied onto the Middlesex-Elgin row. "
        "⚠⚠ CATCHMENT IS PER-ARM, AND THE SOURCES DISAGREE. Quoted, all of them: BRANCH PAGE — \"VON "
        "services are available in these Middlesex Elgin communities: Elgin · London · Strathroy · "
        "Thames Centre.\" HEALTHLINE, Strathroy office, Area Served — \"Elgin and Middlesex\" (county "
        "grain). HEALTHLINE, Strathroy office, SERVICE DESCRIPTION — \"wheelchair accessible and "
        "ambulatory transportation is available in Strathroy-Caradoc, Thames Centre, Aylmer, East "
        "Elgin, St Thomas and Central Elgin\", WITH LONDON ABSENT. STRATHROY ADULT DAY record — "
        "\"Strathroy ; Adelaide-Metcalfe (Rural Middlesex) and area\", the ONLY source in the whole "
        "sweep that names Adelaide-Metcalfe. PASSPORT record — \"London, Middlesex and Elgin\", all "
        "nine, BROADER than the branch page. The honest reading: the Strathroy office's published "
        "transport area does not include the City of London while the Dorchester office's does; the "
        "Passport fund-management service is published as county-wide; the general service-community "
        "list is narrower than both. Answer the ARM. Every VON programme page carries the footnote "
        "\"Not all services and programs are available at all locations.\" "
        "⚠⚠ THE TWO NUMBERS THAT DECIDE AN ANSWER: 8% administrative fee on Passport funds VON manages "
        "(prog_von_me_passport_fund_mgmt) — published in the service record and NOWHERE on the "
        "Passport agency's own pages; and \"Most vehicles non-accessible *** wheelchair acessible van "
        "available in some communities\" [sic] on the transportation record — the row that would "
        "otherwise send a power-chair user to a service that cannot take them. "
        "⚠ CONTACT DISCIPLINE: publish the MAIN LINE, not a person's name — two differently-dated "
        "sources name two different transport coordinators (Kelly Noakes, record updated 2025-09-24; "
        "Liz Dupuis, a 2024 letter). Do NOT ship the archived 519-657-4570 as the BRANCH line or the "
        "archived staff names from 2023 Wayback captures; DO carry 519-657-4570 ext. 22336 / ext. "
        "22353 as the FAMILY SUPPORTS INTAKE line, which appears on a record last updated 24 October "
        "2025. Named managers on that record: Cherry Groulx, Senior Manager, Community Support "
        "Services; Eric Nigh, Manager, Home and Community Care. "
        "⚠ VON'S NATIONAL SITE CANNOT SUPPLY BRANCH OPERATIONAL DETAIL: "
        "/en/middlesex-elgin/service/transportation-services returns 200 but is JS-only (confirmed "
        "through a render proxy too); /en/services-programs?location=607 likewise; "
        "/en/locations/607/services 400s; /en/locations/middlesex-elgin/services and "
        "/en/service/accessible-transportation 404. That is why the health-line records and the "
        "County-hosted client letter are load-bearing. Charitable Registration # 13750 8057 RR0001. "
        "Fax 519-659-6191 (London), 519-245-3164 (Strathroy)."),
    service_system_role="",
)

R(  # L043
    resource_id="loc_middlesex_community_living",
    name="Middlesex Community Living",
    short_name="Middlesex Community Living",
    plain_language_summary=(
        "An independent local charity in Strathroy providing services to adults with developmental "
        "disabilities — caregiver respite, employment assistance, person-directed planning, "
        "residential supports, and social and recreational activities. It also runs a Host Family "
        "Partner programme, the room-and-board alternate-living model. ⚠ Do not phone the agency to "
        "apply: the route for funded services is Developmental Services Ontario South West Region, "
        "1-855-437-6797. There is also a \"Purchase Services & Programs\" tier alongside the funded "
        "one, and it is not priced — ask. Its own catchment is broader than the directories say: "
        "\"serving adults with developmental disabilities in Strathroy and the northern and western "
        "areas of Middlesex County.\" 82 Front St W, Strathroy; 519-245-1301."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=("Adelaide-Metcalfe|Lucan Biddulph|Middlesex Centre|North Middlesex|"
                           "Southwest Middlesex|Strathroy-Caradoc"),
    service_system_region="Strathroy and the northern and western areas of Middlesex County",
    administers_programs="",
    address="82 Front St W, Strathroy, ON N7G 1X7",
    phone="519-245-1301",
    overview_url="https://www.southwesthealthline.ca/displayService.aspx?id=13765",
    intake_url="https://www.southwesthealthline.ca/displayService.aspx?id=13765",
    contact_url="https://www.southwesthealthline.ca/displayService.aspx?id=13765",
    last_verified_date=V, confidence="medium",
    notes=(
        "L043. ⚠⚠ THE CATCHMENT CORRECTION IS THE CONSEQUENTIAL ONE, both sides quoted. THE DIRECTORY "
        "RECORD says \"Area Served: Strathroy-Caradoc.\" THE ORGANISATION'S OWN HOMEPAGE says "
        "\"Middlesex Community Living is a non-profit organization and registered charity serving "
        "adults with developmental disabilities in Strathroy and the northern and western areas of "
        "Middlesex County.\" ANSWER FROM THE AGENCY, NOT THE INDEX: \"northern and western Middlesex\" "
        "reaches North Middlesex, Lucan Biddulph, Adelaide-Metcalfe, Middlesex Centre and Southwest "
        "Middlesex. Shipping the one-word catchment would tell a Parkhill or Ailsa Craig family they "
        "are out of area when the agency says they are not. "
        "⚠⚠ THE ROUTE CORRECTION: the pool row said \"How to apply: call.\" The health-line record "
        "says \"Application: Call Developmental Services Ontario (DSO) South West Region at "
        "1-855-437-6797.\" Calling the agency is NOT the route — it is DSO, as with every other "
        "developmental-services agency in this batch. "
        "PER-MUNICIPALITY DETAIL: Strathroy-Caradoc YES (the office is at 82 Front St W). North "
        "Middlesex, Lucan Biddulph, Adelaide-Metcalfe, Middlesex Centre: inside \"northern… areas of "
        "Middlesex County\". Southwest Middlesex and Newbury: inside \"western areas\" on the agency's "
        "own wording — BUT this is the corner Quad County Support Services explicitly names, so the "
        "practical answer for Wardsville, Glencoe and Newbury is likely Quad County. BOTH AGENCIES "
        "OVERLAP HERE AND NEITHER SAYS SO. serves_municipalities carries Southwest Middlesex on the "
        "agency's own words and omits Newbury, which neither agency names. THAMES CENTRE (Dorchester) "
        "is EAST of Strathroy — not covered by \"northern and western\", and not named by either "
        "agency. A GENUINE GAP FOR DORCHESTER IN THE DEVELOPMENTAL-SERVICES LAYER, worth flagging. "
        "⚠ CITY OF LONDON: NO. London's association is Community Living London, a SEPARATE charity "
        "with a separate registration. ⚠ DO NOT MERGE THE TWO COMMUNITY LIVINGS — the names invite it "
        "and the charity registrations forbid it (10804 0791 RR0001 vs 10808 7222 RR0001). "
        "⚠ A FEE-FOR-SERVICE TIER EXISTS against the record's \"cost: not published\": the site's own "
        "\"I'm looking for\" menu offers \"Purchase Services & Programs\" alongside \"Support "
        "Services\". There is a purchasable tier and it is not priced — name the gap. "
        "A HOST FAMILY PROGRAM: \"Become a Host Family Partner\" — the same room-and-board "
        "alternate-living model Quad County runs and VON's Familyhome programme runs. "
        "FUNDING MODEL, first-party: \"funded by the Ministry of Children Community and Social "
        "Services, membership fees and fundraising events.\" Membership matters — the site also offers "
        "\"Become a Member\", and in other areas a membership requirement has turned out to gate a "
        "benefit. Currency: record last completely updated 22 January 2026; site footer © 2026."),
    service_system_role="",
)

R(  # L046
    resource_id="loc_family_service_thames_valley",
    name="Family Service Thames Valley",
    short_name="FSTV",
    plain_language_summary=(
        "The Adult Protective Service Worker programme for London, Middlesex and Elgin — free "
        "advocacy, case management, crisis support and criminal-justice coordination for adults with a "
        "developmental disability living in the community. Referrals come through Developmental "
        "Services Ontario South West Region, 1-855-437-6797. ⭐ Its hours are unusual and useful for a "
        "working caregiver: Monday, Tuesday and Thursday 9 a.m. to 8 p.m., Wednesday 9 to 5, Friday 9 "
        "to 4. English and French, with interpreters available on request. FSTV also runs Passport "
        "programme services, so it is one of the places you can compare against for who administers "
        "your Passport funding. 500 South St, Suite 2, London; 519-433-0184."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="London, Middlesex and Elgin",
    administers_programs="prog_apsw",
    address="500 South St, Suite 2, London, ON N6B 1C3",
    phone="519-433-0184 ext. 8501",
    overview_url="https://www.southwesthealthline.ca/displayService.aspx?id=12053",
    intake_url="https://www.southwesthealthline.ca/displayService.aspx?id=12053",
    contact_url="https://www.southwesthealthline.ca/displayService.aspx?id=12053",
    last_verified_date=V, confidence="medium",
    notes=(
        "L046. Kind-2 local delivery fact: the provincial Adult Protective Service Worker programme "
        "(carried as prog_apsw) delivered here for London, Middlesex and Elgin. "
        "THE SIX SERVICE COMPONENTS, verbatim from the agency's own page and matching the index "
        "exactly: \"Resource Information and Referral – Providing comprehensive information and "
        "referral to appropriate community services · Case Management – Assisting individuals to "
        "develop support plans of their choice · Advocacy – Advocating with or on behalf of people "
        "having difficulty accessing service · Crisis – Providing crisis management in situations "
        "where there has been a drastic change in support needs · Community Development/Education – "
        "Assisting individuals and families to link with natural community supports · Criminal Justice "
        "Coordination – Providing advocacy and support required to navigate the Criminal Justice "
        "System.\" "
        "⭐ HOURS ARE A CAREGIVER FACT AND THE POOL ROW DID NOT HAVE THEM: \"Mon, Tue, Thu 9am-8pm * "
        "Wed 9am-5pm * Fri 9am-4pm.\" Three evenings a week to 8pm. LANGUAGES: \"English * French\", "
        "and \"Interpreters are available upon request.\" "
        "⭐ FSTV ALSO RUNS PASSPORT PROGRAM SERVICES, a separate arm on the same nav. THAT MAKES IT THE "
        "SECOND PASSPORT ADMINISTRATOR IN THIS AREA'S POOL alongside Alice Saddy — and the two publish "
        "DIFFERENT TERMS: Alice Saddy charges 10% for agency-managed Passport and VON charges 8%; "
        "FSTV's terms are not published on this page. A family choosing a Passport administrator needs "
        "all three (see prog_alice_saddy_passport_fund_mgmt and prog_von_me_passport_fund_mgmt). "
        "ROUTE: \"Referrals for the APSW program are made through Developmental Services Ontario "
        "(DSO)\"; the index adds the number, \"Call Developmental Services Ontario South West Region "
        "at 1-855-437-6797.\" Fees: FREE. "
        "CATCHMENT: City of London YES (the agency's own words; the office is at 500 South Street, "
        "London). All eight Middlesex municipalities YES, as \"Middlesex\", in both sources — "
        "AREA-UNIFORM, with one caveat: the office is in London and no county outreach location is "
        "published, so a Newbury family's contact is by phone or by travel. Also Elgin County. ⚠ The "
        "gate is DSO eligibility, not municipality. "
        "CORROBORATING DETAIL WORTH CARRYING: FSTV's own land acknowledgement names \"the three First "
        "Nations communities neighbouring the City of London: Chippewas of the Thames First Nation, "
        "Oneida Nation of the Thames and Munsee-Delaware Nation\" — independent corroboration that "
        "these are distinct jurisdictions BESIDE, not inside, the municipal structure. "
        "reception@fstv.ca; fstv.ca/developmental-services/individual-services. Currency: record last "
        "completely updated 18 March 2026; the site's own footer reads © 2023 — both maintenance "
        "stamps, neither a service date."),
    service_system_role="",
)

R(  # L048 body
    resource_id="loc_phss",
    name="PHSS — Medical and Complex Care in Community",
    short_name="PHSS",
    plain_language_summary=(
        "A London charity for adults who are medically fragile and technologically dependent, "
        "including people who are vent-dependent, and for adults with physical disabilities and "
        "complex medical needs. It runs two very different things from 620 Colborne Street: overnight "
        "respite with 24/7 specialised support at $15 a night for stays of 4 to 7 days, and a FREE "
        "weekday day programme for adults who are no longer eligible for educational supports. Both go "
        "through Ontario Health atHome — there is no self-referral. The overnight service offers "
        "American Sign Language as well as English and French; the day programme does not. "
        "519-660-6635."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="London and Middlesex (overnight respite also Bruce, Grey, Huron, Oxford, Perth, Elgin and Lambton)",
    administers_programs="prog_phss_overnight_respite|prog_phss_day_respite",
    address="620 Colborne St, Unit 101, London, ON N6B 3R9",
    phone="519-660-6635",
    overview_url="https://www.southwesthealthline.ca/displayservice.aspx?id=164678",
    intake_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12137",
    contact_url="https://www.southwesthealthline.ca/displayservice.aspx?id=164678",
    last_verified_date=V, confidence="medium",
    notes=(
        "L048. ⚠ THE TWO ARMS ARE AUTHORED AS TWO PROGRAM ROWS BECAUSE EVERY OPERATIONAL FIELD DIFFERS "
        "— fee, hours, length of stay, area served, eligibility AND languages. A family told \"PHSS, "
        "$15 a night\" when they need weekday day supports has the wrong programme and the wrong "
        "price. ⭐ LANGUAGES: the OVERNIGHT record lists \"English * French * American Sign Language "
        "(ASL)\" with \"French reception; French programming available upon request\"; the DAY "
        "programme record lists English and French but NOT ASL. For a Deaf family that difference is "
        "the whole answer. "
        "⚠ THE \"NO LONGER ELIGIBLE FOR EDUCATIONAL SUPPORTS\" CLAUSE ON THE DAY PROGRAMME IS A "
        "TRANSITION-TO-ADULTHOOD TRIGGER — this is a 21+ landing place, and the moment families most "
        "need to be told it exists. "
        "⚠ THE OVERNIGHT EXCLUSION IS A GATE, NOT COLOUR: it is for people who \"cannot access any "
        "other overnight respite service\", so a family will be asked what else they have tried (VON "
        "overnight respite, Salvation Army, Four Counties). "
        "CATCHMENT is not uniform between the arms and neither says \"all nine\" outright. OVERNIGHT: "
        "\"Bruce County, Grey County, Huron County, Oxford County, Perth County, Elgin, Lambton, and "
        "Middlesex\" — all eight Middlesex municipalities explicitly; LONDON IS NOT NAMED SEPARATELY, "
        "and is almost certainly served (London sits inside the Middlesex census division and the "
        "centre is IN London), but say it is inferred. DAY: \"London and Middlesex\" — both, "
        "explicitly, all nine. "
        "⚠ ACCESS CAVEAT: both are delivered at 620 Colborne St in central London, and for a medically "
        "fragile adult the transport question is larger than for anyone else in this batch. Neither "
        "record mentions transport. "
        "info@phsscommunity.com; Bailey Dawson, Family and Community Supports Associate, "
        "baileyd@phsscommunity.com. Records updated 2026-03-18; organisation record 2026-04-16."),
    service_system_role="",
)

R(  # L050 body
    resource_id="loc_hutton_house",
    name="Hutton House",
    short_name="Hutton House",
    plain_language_summary=(
        "A London charity serving adults with disabilities across London and Middlesex County. Its Day "
        "Break programme is the best \"school has ended, now what\" answer in this area for a young "
        "adult needing 24-hour care or support who lives at home with family — and its eligibility "
        "names Middlesex County explicitly. Ask for the Intake Specialist on 519-472-6381 or "
        "hhservices@huttonhouse.com. ⚠ Two addresses, both real: the organisation is at 654 Wonderland "
        "Road North and the Day Break programme runs at 140 Ann Street."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="London and Middlesex County",
    administers_programs="prog_hutton_house_day_break",
    address="654 Wonderland Road North, London, ON (Day Break programme at 140 Ann Street, London)",
    phone="519-472-6381",
    overview_url="https://huttonhouse.com/respite",
    intake_url="https://huttonhouse.com/respite",
    contact_url="https://huttonhouse.com/respite",
    last_verified_date=V, confidence="medium",
    notes=(
        "L050. ⚠ CONTACT CORRECTION, both sides: the index record gives \"519-472-6381 ext 1301 · "
        "daybreak@huttonhouse.com\"; NEITHER appears on the live first-party page, which publishes "
        "\"519-472-6381 · hhservices@huttonhouse.com · 654 Wonderland Road North\" and the instruction "
        "\"contact our Intake Specialist below or fill out the contact form.\" Carry the published "
        "pair. "
        "⚠ THE FUNDING GATE IS ON THE PROGRAM ROW AND IT MATTERS: Day Break hours come through Ontario "
        "Health atHome (519-473-2222) after an assessment, not from Hutton House directly — see "
        "prog_hutton_house_day_break, which also carries the waitlist, the physical-component "
        "eligibility narrowing, and the lunch and transport costs the family carries. "
        "CATCHMENT: City of London YES, all eight Middlesex municipalities YES, first-party — one of "
        "very few bodies in this batch whose own eligibility names Middlesex County. ⚠ For a county "
        "family the transport to 140 Ann Street is entirely their own problem, and the funded hours "
        "run through Ontario Health atHome — South West for seven of the eight, but NEWBURY IS IN ERIE "
        "ST. CLAIR, so never assert a home-care region for a Newbury family; route them to the "
        "province's postal-code router. Record last completely updated 31 October 2025."),
    service_system_role="",
)

R(  # L072 + L143
    resource_id="loc_nlslm",
    name="Neighbourhood Legal Services (London and Middlesex) Inc.",
    short_name="NLSLM",
    plain_language_summary=(
        "The Legal Aid Ontario-funded community legal clinic for low-income people across the City of "
        "London AND all of Middlesex County — one of the genuinely area-uniform bodies here. What they "
        "do is exactly this population's problem set: \"Primarily, we can assist with OW, ODSP, and "
        "CPP-D appeals, some employment matters, and landlord and tenant disputes.\" ⭐ If your income "
        "is from Ontario Works or ODSP you are automatically financially eligible; you may also "
        "qualify on CPP, WSIB or a minimal working income, and you can get advice even if you are "
        "employed. The two deadlines that decide an ODSP refusal are 30 days each: an Internal Review "
        "within 30 days of the decision, then an appeal to the Social Benefits Tribunal within 30 days "
        "of that. Contact them as soon as you have the written decision. ⚠ Two catches: the work is "
        "free IF you qualify financially, but \"We only ask that you reimburse us for the medical "
        "reports we pay for on your behalf if you win your appeal\"; and the office is closed "
        "Wednesday afternoons — Monday to Friday 9 to 5 EXCEPT Wednesday 9 to 12. Phone is the only "
        "usable channel: (519) 438-2890, TTY 711. French service: extension 44."),
    resource_type="advocacy_legal", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="London and Middlesex County (Legal Aid Ontario clinic)",
    administers_programs="",
    address="717 Richmond Street, Unit 200, London, ON N6A 1S2",
    phone="(519) 438-2890 (TTY 711; French service ext. 44)",
    overview_url="https://www.legalaid.on.ca/legal-clinics/neighbourhood-legal-services-london-and-middlesex-inc/",
    intake_url="https://nlslm.com/overview/",
    contact_url="https://nlslm.com/contact/",
    last_verified_date=V, confidence="high",
    notes=(
        "L072 + L143 (the NLSLM half). ⚠⚠ DO NOT MERGE WITH loc_neighbourhood_legal_toronto — this is "
        "the exact duplicate trap the brief warns about. data/local_resources.csv carries "
        "\"Neighbourhood Legal Services (Toronto)… for low-income residents of downtown-east Toronto\". "
        "DIFFERENT CORPORATION, DIFFERENT CITY, NEAR-IDENTICAL NAME. LAO's own register lists both "
        "separately. "
        "⚠⚠ AND DO NOT SEND A LONDON OR MIDDLESEX FAMILY TO THE ELGIN-OXFORD LEGAL CLINIC. The pool "
        "row L143 merged EOLC's St. Thomas address and phone with NLSLM's as though they were one "
        "service; EOLC serves Elgin and Oxford ONLY and would decline a London caller on residence. "
        "EOLC is deliberately NOT authored for this area — see london_batch2_EDITS.md. "
        "⭐ SCOPE, the most useful sentence about the clinic: \"Primarily, we can assist with OW, ODSP, "
        "and CPP-D appeals, some employment matters, and landlord and tenant disputes.\" CPP-DISABILITY "
        "appeals are named. Full service list: \"Income, disability and social assistance · Housing · "
        "Discrimination · Employment law · Help with legal documents\". "
        "⭐ AUTOMATIC FINANCIAL ELIGIBILITY: \"If you want us to do anything on your behalf you must "
        "have a low income. If your income is from Ontario Works or ODSP you are eligible. You may "
        "also be eligible if you are on CPP or WSIB or if you have a minimal working income.\" And: "
        "\"You may still be able to receive legal advice from us even if you are employed.\" "
        "⭐ THE MONEY CONDITION THE POOL ROW DID NOT CARRY: \"We can only represent you if you qualify "
        "financially for our services and in this case the work we do for you is free. We only ask "
        "that you reimburse us for the medical reports we pay for on your behalf if you win your "
        "appeal and start receiving this benefit.\" A family told \"free legal help\" and then invoiced "
        "for medical reports has been misled. "
        "⭐ TWO 30-DAY DEADLINES, the operational core of an ODSP refusal: \"The first step in "
        "challenging any decision is to request an Internal Review. The deadline for requesting an "
        "Internal Review is 30 days from the date ODSP has issued their decision. If you miss the 30 "
        "day deadline… you can request an extension of time…\"; and \"If your request for an Internal "
        "Review is denied, the next step is to file an appeal to the Social Benefits Tribunal "
        "('SBT')… The deadline for filing an appeal to the SBT is also 30 days.\" Also: \"It is "
        "important that you contact us as soon as possible with the written decision you need help "
        "with.\" These are RELATIVE deadlines, safe in any window. "
        "TENANT DUTY COUNSEL — the operational detail that decides whether a family gets help: \"TDC "
        "is available via telephone only. Please contact our office to learn more or if you have an "
        "accommodation need.\" And \"TDC is a very popular service and there is no guarantee that Duty "
        "Counsel will be available to speak with you. As such, please contact us as soon as possible "
        "after you receive your Notice of Hearing from the LTB.\" Sign up by calling 519-438-2890 or "
        "via acto.ca. "
        "FRENCH, with a jurisdictional caveat: \"La Clinique offre des services de conseils juridiques "
        "sommaires et de représentation en anglais et en français… 519-438-2890, poste 44.\" And "
        "\"Le droit de la famille et le droit pénal ne sont pas compris… les personnes doivent être "
        "dirigées au bureau d'Aide juridique Ontario au numéro sans frais 1(800)668-8258.\" Family law "
        "and criminal law are out of scope in both languages. "
        "⚠ A \"HELP WITH\" vs \"INFORMATION ONLY\" DISTINCTION observed on the sister clinic's site "
        "and almost certainly mirrored here: representation for ODSP, OW, CPP, employment, housing and "
        "Indigenous justice issues; INFORMATION ONLY for \"Health and Disability\" and for \"Wills and "
        "Powers of Attorney\". A family expecting representation on a POA will not get it — a "
        "correction to the natural reading of any legal-clinic row. "
        "HOURS confirmed twice and the Wednesday half-day is the easy-to-miss fact: \"Monday-Friday "
        "9AM-5PM except for Wednesday 9AM-12PM\", matching LAO's record exactly. A caregiver phoning "
        "Wednesday afternoon gets nobody. "
        "⚠ PHONE IS THE ONLY USABLE CHANNEL: the clinic's /contact/ page renders its email as the "
        "literal string \"[email protected]\" and LAO's record carries no email at all. Say that, "
        "rather than leaving an email field blank without explanation. LAO's record: motor/mobility "
        "accessible YES, visual YES, auditory YES, a support person YES; language English only. TTY "
        "711; fax (519) 438-3145. "
        "⚠⚠ DATA-QUALITY DEFECT ON THE LIVE SITE, CONFIRMED: nlslm.com/odsp/ carries INJECTED SEO SPAM "
        "MID-ARTICLE — replica-goods/vape/jersey link spam sitting BETWEEN the \"Increase in asset "
        "limits\" and \"Increased limit on gifts\" sections, inside the legal content, not in a "
        "sidebar. The WordPress install has been compromised at some point. NEVER QUOTE THAT PAGE "
        "VERBATIM INTO AN ANSWER without stripping, and prefer LAO's record for facts about the clinic "
        "itself. Same failure class as hivaidsconnection.ca in this area. "
        "⚠ AND THE /odsp/ PAGE IS STALE IN A NAMED WAY: last modified 2024-08-07, it still says the "
        "new federal disability benefit \"will be effective July 2025\" with \"The application for "
        "this benefit can be found at (coming soon)\" — written before the Canada Disability Benefit "
        "opened — and still calls the ministry the \"Ministry of Community and Social Services\", a "
        "name retired in 2018. DO NOT INGEST ITS FORWARD-LOOKING PROSE. Its ODSP asset limits ($40,000 "
        "single / $50,000 couple, and the $10,000 annual gift exemption, all effective 1 September "
        "2017) are correct and still current and can be carried. "
        "⚠ CATCHMENT EVIDENCE IS INDIRECT AND IS FLAGGED AS SUCH: there is NO \"we serve…\" sentence "
        "anywhere on nlslm.com (checked, including via its wp-json page enumeration). The catchment "
        "rests on (a) the registered corporate name as LAO publishes it — \"Neighbourhood Legal "
        "Services (London and Middlesex) Inc.\" — and (b) the clinic's own ODSP prose describing the "
        "2024 social-assistance restructuring as impacting \"London/Middlesex County\". A third "
        "witness: the County of Middlesex's own Community Supports directory lists NLSLM, (519) "
        "438-2890, as serving \"London & Middlesex\". City of London YES; all eight Middlesex "
        "municipalities YES — the answer for a Glencoe, Parkhill or Newbury family is this clinic, in "
        "London. Practical caveat: the office is at 717 Richmond Street in the City, so a county "
        "family travels or phones. "
        "Site currency is MIXED and that is a genuine caution: /staff/ and /board-of-directors/ "
        "modified 2026-01-26, /contact/ and /workers-rights/ 2025-08-12 (so the site IS maintained), "
        "but /odsp/ 2024-08-07. Found by full enumeration of LAO's clinic register via its WordPress "
        "RSS feed, not by searching for \"London\"."),
    service_system_role="",
)

R(  # L089 body
    resource_id="loc_alice_saddy",
    name="Alice Saddy Association",
    short_name="Alice Saddy",
    plain_language_summary=(
        "A London charity that has been doing supported independent living since 1973 — individualised "
        "support plans for people living in their OWN homes, ranging from a few hours a week to 24 "
        "hours a day. Four living-support models: Share Your Home, where a neighbourly support "
        "provider opens their home; neighbourly supports, where a monitor lives nearby and provides a "
        "consistent overnight presence; monitored living; and long-term care supports. ⚠ Answer the "
        "ARM, not the organisation: supported independent living is published as \"throughout "
        "London\", while the long-term-care community-participation arm covers \"long term care "
        "facilities in London AND Middlesex County\" — and that arm has its OWN referral form rather "
        "than going through the DSO waiting list. ⚠ And they explicitly do NOT run group homes: "
        "\"While we don't provide group home living, we do support people to find secure housing.\" "
        "They also administer Passport funding for a 10% fee. 519-433-2801."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="London (supported independent living); London and Middlesex County (long-term care community participation supports)",
    administers_programs="prog_alice_saddy_passport_fund_mgmt",
    address="London, Ontario",
    phone="519-433-2801",
    overview_url="https://www.alicesaddy.com/ourservices",
    intake_url="https://www.alicesaddy.com/ourservices",
    contact_url="https://www.alicesaddy.com/who-we-are",
    last_verified_date=V, confidence="high",
    notes=(
        "L089. ⚠⚠ ANSWER THE ARM, NOT THE ORGANISATION — this body is a worked example of the "
        "per-arm-catchment rule. SUPPORTED INDEPENDENT LIVING / SHARE YOUR HOME / NEIGHBOURLY / "
        "MONITORED LIVING: City of London YES; the eight Middlesex municipalities NOT STATED "
        "(\"throughout London\"). No exclusion is published, so do not write a refusal. LONG-TERM-CARE "
        "COMMUNITY-PARTICIPATION SUPPORT: City of London YES and all eight Middlesex municipalities "
        "YES, stated — \"long term care facilities in London and Middlesex County.\" That arm reaches "
        "a family in Strathroy (Strathmere Lodge) that the other arms do not claim, AND it has a "
        "SEPARATE ROUTE — a \"Referral for Community Participation Support in Long Term Care\" with "
        "its own application form, i.e. NOT gated behind the DSO waiting list. PASSPORT FUND "
        "MANAGEMENT: not geographically stated at all; the practical gate is DSO's own region. ⚠ "
        "Telling a Middlesex family \"Alice Saddy serves London\" would wrongly deny them the LTC arm; "
        "telling them \"Alice Saddy serves London and Middlesex\" would wrongly promise them supported "
        "independent living. "
        "THE FOUR LIVING-SUPPORT MODELS, quoted: \"Share your home, neighbourly support providers open "
        "their homes to provide a supportive, family-oriented environment\" · \"Neighbourly supports… "
        "The monitor lives nearby and provides a consistent overnight presence\" · monitored living · "
        "long-term care supports. Intensity: \"This ranges from a few hours a week to 24-hours a "
        "day.\" "
        "⚠ THE EXCLUSION IS REAL AND A FAMILY SENT HERE FOR A GROUP HOME IS SENT WRONG: \"While we "
        "don't provide group home living, we do support people to find secure housing. We work closely "
        "with London/Middlesex Housing Authority.\" ⚠ THE NAMED HOUSING BODY IS THE AGENCY'S OWN "
        "SHORTHAND, not the current legal name of the London and Middlesex community-housing "
        "corporation — do not propagate it as an entity. "
        "ROUTE (for the funded arms): \"Families must apply through Developmental Services Ontario. "
        "Once an assessment is complete, individuals who require government funded developmental "
        "services will be placed on a waiting list. This list is managed by Developmental Services "
        "Ontario.\" "
        "⭐ THE 10% PASSPORT FEE is carried on prog_alice_saddy_passport_fund_mgmt, together with what "
        "Passport can pay for and the no-fee family-managed alternative. "
        "AGES: an adult service (Passport is \"financial assistance to adults with developmental "
        "disabilities\"; DSO is the adult door) — in scope 18–65. "
        "OBSERVATION, FRAMED AS ONE AND NOT AS A CLAIM EITHER BODY MAKES: 519-433-2801 is also the "
        "phone number published by Southwest Collaborative Communities, whose registered address is "
        "459 King Street, London — Alice Saddy appears to host the collaborative's administration. Not "
        "re-tested. "
        "info@alicesaddy.com; Charitable Registration #10669 9903 RR0001. ⚠ alicesaddy.ORG DOES NOT "
        "RESOLVE — the live domain is alicesaddy.com. Currency: \"Serving the community for over 50 "
        "years\", \"Since 1973\", live campaign pages and a /celebrating50 page."),
    service_system_role="",
)


R(  # L085
    resource_id="loc_deafblind_ontario_london",
    name="DeafBlind Ontario Services — London supported living homes",
    short_name="DeafBlind Ontario (London)",
    plain_language_summary=(
        "A provincial charity running THREE supported living homes in the City of London for people "
        "who are deafblind, and for people with a developmental disability who are Deaf, hard of "
        "hearing or who use non-traditional forms of communication — accessible, barrier-free housing "
        "with support services 24/7. ⚠ Be clear what this is and is not: in London it is RESIDENTIAL "
        "ONLY. There is no community or outreach service here, so it is an answer for a family "
        "considering a residential move and not an answer for a family looking for support at home. "
        "There are TWO different application doors depending on which half of the eligibility you fall "
        "under: if the person is DEAFBLIND, apply through Access Intervenor Services (AIS), Ontario's "
        "single digital point of access for Intervenor Services. If the person has a DEVELOPMENTAL "
        "DISABILITY and is Deaf, hard of hearing or uses non-traditional communication, apply through "
        "Developmental Services Ontario — here that is DSO South West Region."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="municipal",
    serves_municipalities=LON,
    service_system_region="DeafBlind Ontario Services (provincial charity; three supported living homes in the City of London)",
    administers_programs="",
    address="City of London (three supported living homes; individual addresses not published)",
    phone="",
    overview_url="https://deafblindontario.com/",
    intake_url="https://deafblindontario.com/apply-for-service/",
    contact_url="https://deafblindontario.com/apply-for-service/",
    last_verified_date=V, confidence="medium",
    notes=(
        "L085. ⭐⭐ THE ROUTE IS TWO DIFFERENT DOORS AND THE POOL ROW HAD NEITHER, verbatim from "
        "/apply-for-service/: \"People who are deafblind or their families who wish to apply for new "
        "or enhanced ministry-funded services must apply through the Access Intervenor Services (AIS). "
        "AIS is a digital, single point of access for the Intervenor Services program in Ontario.\" "
        "And: \"People with a developmental disability who are Deaf, hard of hearing or use "
        "non-traditional forms of communication can apply for service through Developmental Services "
        "Ontario (DSO). There are 9 DSO locations across Ontario.\" ⚠ For this area the DSO door is "
        "DSO SOUTH WEST REGION, operated by CSCN — a direct interaction between two rows in this "
        "area's pool. "
        "⚠ THE PRECISE NEGATIVE IS WHAT MAKES THE ROW HONEST: London has THREE SUPPORTED LIVING HOMES "
        "AND NO COMMUNITY OR OUTREACH SERVICE. A row that says \"DeafBlind Ontario serves London\" "
        "without that distinction is misleading. "
        "⚠ NO MIDDLESEX COUNTY TOWN APPEARS IN THE PROVIDER'S OWN COMPLETE PROVINCE-WIDE ENUMERATION — "
        "an absence at the right grain. But the service is RESIDENTIAL, so a county family would be "
        "MOVING to a London home: the honest answer is \"the homes are in the City of London; you "
        "apply through DSO South West or AIS regardless of which municipality you live in.\" THE "
        "APPLICATION ROUTE IS AREA-UNIFORM; THE HOUSING IS NOT. "
        "SERVICE DEFINITION, confirmed: \"Supported living homes provide accessible, barrier-free, "
        "affordable housing and access to support services 24/7.\" "
        "The apply page carries a live enquiry form with fields for Sensory Loss (deafblind vs "
        "Deaf/hard of hearing/non-traditional communication) and Service Areas, so a family can "
        "self-initiate contact even though the FUNDED route runs through AIS or DSO. "
        "⚠ CONTACT AND A DATED ARTIFACT ARE THE THIN LEGS on this row — no phone was captured and no "
        "dated artifact was found; \"© 2026\" is a currency signal, not a commitment. Confidence "
        "medium for that reason. \"deafblind\" returned 0 hits in both data/ CSVs, so this is new."),
    service_system_role="",
)

R(  # L094 + L135
    resource_id="loc_robarts_school_deaf",
    name="Robarts School for the Deaf (Provincial School, London)",
    short_name="Robarts School",
    plain_language_summary=(
        "One of Ontario's three Provincial Schools for the Deaf, run by the Ministry of Education, and "
        "it is in London — 1515 Cheapside Street. Elementary and secondary programmes for deaf "
        "students from pre-school to graduation, in a bilingual/bicultural environment using American "
        "Sign Language and English. ⭐ TWO THINGS THAT CHANGE THE ANSWER FOR A RURAL FAMILY AND THAT "
        "YOU WOULD NEVER GUESS: the school provides \"residential facilities five days per week for "
        "those students who do not live within reasonable commuting distance from the school\", and "
        "\"Transportation to Provincial Schools for students is provided by school boards.\" So a "
        "Newbury or Parkhill child can get a residential place and a bus, while a London child "
        "commutes. ⚠ You cannot apply as a parent. The route starts with YOUR CHILD'S OWN SCHOOL "
        "BOARD contacting the school's resource services, and admission is decided by the Provincial "
        "Schools Admission Committee with an IPRC recommendation. But you CAN phone for information: "
        "\"Our resource team will consult with the student, family and school-based team to provide "
        "information and support the application process.\""),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="Provincial and Demonstration Schools Branch — western Ontario region (catchment is defined by SCHOOL BOARD, not municipality)",
    administers_programs="",
    parent_org="Ontario Ministry of Education — Provincial and Demonstration Schools Branch",
    address="1515 Cheapside Street, London, ON",
    phone="519-453-4400",
    overview_url="https://pdsbnet.ca/",
    intake_url="https://pdsbnet.ca/",
    contact_url="https://pdsbnet.ca/",
    last_verified_date=V, confidence="high",
    notes=(
        "L135 + L094. ⚠ A COUNT CORRECTION, both sides quoted: the pool row called Robarts \"one of "
        "Ontario's FOUR Provincial Schools for the Deaf.\" The Branch's own admissions page lists "
        "THREE by name: \"Provincial Schools for the Deaf: Robarts · Ernest C. Drury · Sir James "
        "Whitney.\" (Centre Jules-Léger, the French-language school, sits outside that list.) Carry "
        "three. "
        "⚠ THE CATCHMENT IS DEFINED BY SCHOOL BOARD, NOT BY MUNICIPALITY — a structural fact the pool "
        "row got wrong in shape. The Branch's catchment page, quoting PPM 1: \"Robarts School for the "
        "Deaf: All boards in the western Ontario Region, plus the Brant County Board of Education, the "
        "Brant County R.C.S.S. Board, Haldimand. Norfolk R.C.S.S. Board, and Norfolk Board of "
        "Education.\" ⚠ NOTE THAT LIST USES PRE-1998 BOARD NAMES THAT NO LONGER EXIST — a genuinely "
        "stale governing document, still published as authoritative. The practical answer is unchanged "
        "and should be stated that way: it is your BOARD that determines the school, and both Thames "
        "Valley DSB and the London District Catholic School Board cover the City AND the whole County. "
        "⭐⭐ THE TWO HIDDEN BENEFITS, verbatim: \"Provide residential facilities five days per week for "
        "those students who do not live within reasonable commuting distance from the school\" and "
        "\"Transportation to Provincial Schools for students is provided by school boards.\" ⚠ THIS IS "
        "ONE OF THE FEW ROWS WHERE THE COUNTY FAMILY GETS MORE THAN THE CITY FAMILY — a London child "
        "commutes, a Newbury child gets a residential place and a bus. "
        "⚠ THE ROUTE IS NOT A PARENT APPLICATION and families get this wrong: \"Admittance… is "
        "determined by the Provincial Schools Admission Committee in accordance with… Regulation 296 "
        "and an IPRC recommendation as per PPM 1\", and \"All considerations for admission need to "
        "proceed through a process which begins with a district school board personnel contacting "
        "resource services at the Provincial/Demonstration School.\" BUT DO NOT STOP THERE — the "
        "Branch adds: \"Our resource team will consult with the student, family and school-based team "
        "to provide information and support the application process.\" A family may call for "
        "information and support; they simply cannot lodge the application. Telling them \"you can't "
        "apply\" without the second half sends them away from a service that will help them. "
        "FIVE ADMISSION CONDITIONS, all published: meet the requirements in O. Reg. 296 · \"Qualify as "
        "a resident pupil of a school board… and be registered in their home school\" · \"Be under the "
        "age of 21 years on the first day of the school year\" · \"Have an audiogram indicating type "
        "and level of hearing\" · \"Have a recommendation from an Identification, Placement, and "
        "Review Committee (IPRC)… The board must provide a copy of the IPRC statement to our "
        "admissions committee.\" "
        "PROGRAMME: \"Provide education for students who are deaf or blind, or who have severe "
        "learning disabilities\"; \"Provide rich and supportive bilingual/bicultural educational "
        "environments… through American Sign Language (ASL) and English\"; \"elementary and secondary "
        "school programs for deaf students from pre-school level to high school graduation.\" "
        "CATCHMENT for this area: City of London YES, all eight Middlesex municipalities YES — but SAY "
        "IT THE RIGHT WAY: it is not that the county family is \"part of London\", it is that their "
        "BOARD is inside Robarts' region. "
        "⚠ DO NOT READ A BOARD HEADCOUNT AS AN OPERATING SIGNAL: LDCSB's Special Education Plan "
        "reports \"0 students\" attending Robarts in 2026-27 — that is a fact about ONE board's "
        "placements, not about the school's operation, and says nothing about TVDSB attendance. "
        "⚠ AN OPEN LEG, NOT SHIPPED: the Branch's Student Lodging pages (/programs_and_services/"
        "student_lodging, with Admissions, Student Development Plans and Inspections sub-pages) were "
        "not read in full — flagged for a deep-dive rather than shipped as detail. "
        "⚠ A SOURCE-PROVENANCE WARNING FROM THE POOL: the Robarts/Amethyst addresses in one finder "
        "file came from \"Viamonde's Plan annuel 2026-2027\", and the verifier brief names viamonde.ca "
        "as a PARKED DOMAIN FOR SALE — the real board is csviamonde.ca. The 1515 Cheapside Street "
        "address carried here comes from the verifier's own reading, not from that PDF."),
    service_system_role="",
)

R(  # L094
    resource_id="loc_amethyst_demonstration_school",
    name="Amethyst Demonstration School (Provincial Demonstration School, London)",
    short_name="Amethyst School",
    plain_language_summary=(
        "Ontario's provincial Demonstration School in London for students with SEVERE LEARNING "
        "DISABILITIES, run by the Ministry of Education's Provincial and Demonstration Schools Branch "
        "— the same branch and the same rules as Robarts. Like Robarts, it provides residential "
        "facilities five days a week for students who cannot reasonably commute, and transportation to "
        "Provincial Schools is provided by school boards. ⚠ A parent cannot apply. The process begins "
        "with your child's own school board contacting the school's resource services, and admission "
        "is decided by the Provincial Schools Admission Committee under Regulation 296 with an IPRC "
        "recommendation. Start with your child's special education team; the school's resource team "
        "will support the application."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="Provincial and Demonstration Schools Branch — western Ontario region (catchment is defined by SCHOOL BOARD, not municipality)",
    administers_programs="",
    parent_org="Ontario Ministry of Education — Provincial and Demonstration Schools Branch",
    address="",
    phone="",
    overview_url="https://pdsbnet.ca/",
    intake_url="https://pdsbnet.ca/",
    contact_url="https://pdsbnet.ca/",
    last_verified_date=V, confidence="medium",
    notes=(
        "L094. SHIPPED THIN AND DELIBERATELY WITHOUT A STREET ADDRESS OR PHONE. The Amethyst address "
        "in the pool material came from \"Viamonde's Plan annuel 2026-2027\", and the verifier brief "
        "names viamonde.ca as a PARKED DOMAIN FOR SALE (the real board is csviamonde.ca). If that PDF "
        "was reached through the wrong host the citation is unsafe, so the address is NOT shipped. "
        "RE-CITE FROM csviamonde.ca OR FROM LDCSB'S OWN PLAN BEFORE ADDING IT. Named gap. "
        "WHAT IS SAFE AND SHIPPED: Amethyst is Ontario's Provincial DEMONSTRATION School for students "
        "with severe learning disabilities, operated by the Ministry of Education's Provincial and "
        "Demonstration Schools Branch, physically in London, and it runs under the SAME branch rules "
        "as Robarts (loc_robarts_school_deaf): five-day residential facilities for students who cannot "
        "reasonably commute; board-provided transportation; admission by the Provincial Schools "
        "Admission Committee under O. Reg. 296 with an IPRC recommendation per PPM 1; the process "
        "starts with district school board personnel contacting resource services, not with a parent "
        "application; and the resource team will consult with the student, family and school-based "
        "team to support the process. "
        "CATCHMENT for this area: City of London and all eight Middlesex municipalities, via the "
        "board, on the same reasoning as Robarts — say \"your board is inside the school's region\", "
        "never \"you are part of London\". "
        "⚠ A ROSTER-WEIGHT FINDING THAT SHOULD GOVERN HOW THIS AREA'S SEAC EVIDENCE IS USED: LDCSB's "
        "SEAC has only FIVE local associations against TVDSB's TWELVE. Not an absence — a smaller "
        "board — but THE TVDSB ROSTER IS THE LOAD-BEARING ONE FOR THIS AREA, and any completeness "
        "claim built on LDCSB alone is structurally thin. "
        "⚠ A NAME CORRECTION FROM THE SAME SOURCE SET, applied: TVDSB's 2021 handbook carries \"Autism "
        "Ontario, 1340 Dundas Street East, London N5W 3B6, (519) 433-3390\"; LDCSB's current page "
        "carries \"Autism Ontario - Western Region\" with no address. THE LONDON ADDRESS IS THE STALE "
        "SIDE — the London chapter no longer exists as a chapter. Do not publish the Dundas Street "
        "address. (Checked: no carried row in data/ contains it, so no edit was needed.)"),
    service_system_role="",
)

R(  # L101
    resource_id="loc_cottfn_ontario_works",
    name="Chippewas of the Thames First Nation (Deshkan Ziibiing) — Ontario Works Department",
    short_name="COTTFN Ontario Works",
    plain_language_summary=(
        "The First Nation's OWN Ontario Works office at Muncey — financial assistance and employment "
        "supports for Chippewas of the Thames First Nation members in temporary need. A member living "
        "on reserve is served HERE, not by the County of Middlesex office and not by the City of "
        "London's. It also delivers two things the municipal offices do not: the Anishinabek Food "
        "Rights program, giving members access to monthly food baskets and basic necessities, and the "
        "Transitional Support Fund, which helps low-income members with housing, utility and "
        "household-related costs. 328 Chippewa Road, Muncey, ON N0L 1Y0; (519) 289-5621. The band "
        "office is at 320 Chippewa Road, 519-289-5555."),
    resource_type="program_administrator", jurisdiction="local_on", geography_type="custom",
    serves_municipalities="Strathroy-Caradoc",
    service_system_region="Chippewas of the Thames First Nation (Deshkan Ziibiing) — First Nation tier, NOT a municipal service area",
    administers_programs="",
    address="328 Chippewa Road, Muncey, ON N0L 1Y0",
    phone="(519) 289-5621",
    overview_url="https://cottfn.com/departments/ontario-works/",
    intake_url="https://cottfn.com/departments/ontario-works/",
    contact_url="https://cottfn.com/departments/ontario-works/",
    last_verified_date=V, confidence="high",
    notes=(
        "L101, verdict SHIP with nothing moved — the whole quoted block, including the AFR and TSF "
        "sentence, reads back word-for-word off the live page, and every phone number, address and "
        "email matches. Saying so explicitly because a clean pass was the surprising outcome. "
        "⚠⚠ THE serves_municipalities VALUE IS A RETRIEVAL KEY, NOT A JURISDICTIONAL CLAIM. "
        "data/geography_crosswalk.csv CARRIES NO ROW FOR CHIPPEWAS OF THE THAMES FIRST NATION (nor for "
        "Oneida Nation of the Thames or Munsee-Delaware Nation) — verified; the only First-Nation-"
        "shaped name in the crosswalk's 414 rows is \"Thames Centre\", which is a township. The "
        "reserve is at Muncey, geographically enclosed by Middlesex County beside Strathroy-Caradoc, "
        "so \"Strathroy-Caradoc\" is carried here PURELY so the row reaches families whose address "
        "resolves there. IT IS NOT A STATEMENT THAT THIS COMMUNITY IS PART OF STRATHROY-CARADOC. This "
        "is flagged as a spine gap in london_batch2_EDITS.md. "
        "⚠⚠ DO NOT RESOLVE A CHIPPEWAS OF THE THAMES ADDRESS TO STRATHROY-CARADOC FOR SOCIAL-"
        "ASSISTANCE ROUTING. This is the axis checklist's own named trap: a First Nation may "
        "administer its own social assistance, so \"social assistance here is delivered by the region\" "
        "is simply wrong for its residents. City of London: N/A. All eight Middlesex municipalities: "
        "N/A. Conversely, a member living OFF-reserve is not automatically served here — that is a "
        "question for the same phone number. "
        "SERVICES, verbatim: the department \"provides financial assistance and employment supports to "
        "Chippewas of the Thames First Nation members who are in temporary need\", and \"Ontario Works "
        "at COTTFN also delivers the Anishinabek Food Rights (AFR) program, giving members access to "
        "monthly food baskets and basic necessities, and manages the Transitional Support Fund (TSF), "
        "which assists low-income members with housing, utility, and household-related costs.\" AFR "
        "and TSF amounts are not published. No age gate on the page. "
        "NAMED OFFICER: Jana Kechego, Ontario Works Administrator, jkechego@cottfn.com. Band office "
        "320 Chippewa Road, 519-289-5555, info@cottfn.com. "
        "⚠ TOOLING: cottfn.com returns 200 / ~218 KB to curl but with ZERO extractable hrefs — a "
        "render proxy was required to read the site. ⚠ CURRENCY IS A THIN LEG, named honestly: the "
        "department page carries no date stamp; currency rests on the named-administrator listing plus "
        "site assets dated 2025/06 and a sister Chippewa Transit schedule stamped \"Effective 2025\". "
        "Independent corroboration that these are distinct jurisdictions beside the municipal "
        "structure: Family Service Thames Valley's own land acknowledgement names \"the three First "
        "Nations communities neighbouring the City of London: Chippewas of the Thames First Nation, "
        "Oneida Nation of the Thames and Munsee-Delaware Nation.\""),
    service_system_role="",
)

R(  # L103 arm 1
    resource_id="loc_oneida_social_services",
    name="Oneida Nation of the Thames — Community and Social Services (Ontario Works, Healing Lodge, Band Representation)",
    short_name="Oneida social services",
    plain_language_summary=(
        "The Nation's own social-services division for Oneida Nation community members. Its Ontario "
        "Works office assesses eligibility, helps prepare applications, identifies financial benefits "
        "and provides family support — 2213 Elm Ave, Southwold, 519-652-1055. Two other things it runs "
        "matter and are easy to miss. The HEALING LODGE offers emergency shelter for up to six weeks "
        "with safety, crisis intervention, support and referrals for abused individuals and families "
        "24/7/365, plus \"advocacy in the areas of housing, legal issues, financial needs and medical "
        "assistance\" — 1683 Elijah Rd, 519-652-6705, with a 24/7 crisis line on 519-652-0657. And the "
        "BAND REPRESENTATIVE PROGRAM provides a named advocate for child-welfare clients involved with "
        "the Children's Aid Society and represents the Nation as a party in all Family Court "
        "proceedings — for a family with a disabled child and a CAS file, that is a real advocate."),
    resource_type="program_administrator", jurisdiction="local_on", geography_type="custom",
    serves_municipalities="Strathroy-Caradoc",
    service_system_region="Oneida Nation of the Thames — First Nation tier, NOT a municipal service area",
    administers_programs="",
    address="Ontario Works Office, 2213 Elm Ave, Southwold, ON N0L 2G0; Healing Lodge, 1683 Elijah Rd, Southwold, ON N0L 2G0",
    phone="519-652-1055 (Ontario Works); 519-652-6705 (Healing Lodge); 519-652-0657 (24/7 crisis line)",
    overview_url="https://oneida.on.ca/social-services/",
    intake_url="https://oneida.on.ca/social-services/",
    contact_url="https://oneida.on.ca/social-services/",
    last_verified_date=V, confidence="high",
    notes=(
        "L103. ⚠⚠ THE serves_municipalities VALUE IS A RETRIEVAL KEY, NOT A JURISDICTIONAL CLAIM. "
        "ONEIDA NATION OF THE THAMES IS NOT IN data/geography_crosswalk.csv (0 rows), the same gap as "
        "Chippewas of the Thames and Munsee-Delaware Nation. \"Strathroy-Caradoc\" is carried here so "
        "the row reaches families in the adjacent covered municipality; IT IS NOT A STATEMENT THAT "
        "THIS COMMUNITY IS PART OF STRATHROY-CARADOC OR OF MIDDLESEX. Flagged as a spine gap in "
        "london_batch2_EDITS.md. "
        "⚠ CATCHMENT IS MEMBERSHIP AND COMMUNITY-BASED, NOT MUNICIPAL, and the source says so: the OW "
        "office \"helps Oneida Nation community members\". City of London: NO. All eight Middlesex "
        "municipalities: NO. An Oneida member living in the community: THIS is their system. And the "
        "mirror holds — an Oneida member living off-community is not served by the community-bounded "
        "programmes. NEVER WRITE \"PART OF MIDDLESEX\" OR \"PART OF LONDON\". "
        "⚠ THE ADDRESS GRAIN IS SOUTHWOLD FOR EVERY ONEIDA SERVICE, not just the long-term care "
        "facility. A family searching \"Middlesex\" will not find these. "
        "⚠ THE POOL ROW HAD NO ONTARIO WORKS PHONE NUMBER AND ONE IS PUBLISHED — the most consequential "
        "fix: \"Oneida Nation Ontario Works Office, 2213 Elm Ave, Southwold, Ontario N0L 2G0 · Tel: "
        "519-652-1055 · Fax: 519-652-9880.\" The pool row gave only a Recreation extension and the "
        "Healing Lodge crisis line — every number except the one for the programme it was named after. "
        "⭐ THE HEALING LODGE IS A REAL, BOUNDED EMERGENCY-SHELTER SERVICE, verbatim: \"The program "
        "offers emergency shelter for up to six (6) weeks. During residency, staff will provide "
        "safety, crisis intervention, support and referrals for abused individuals and families on a "
        "24/7/365 basis. Additionally, we offer advocacy in the areas of housing, legal issues, "
        "financial needs and medical assistance.\" 1683 Elijah Rd, Southwold N0L 2G0; Tel 519-652-6705; "
        "fax 519-652-2622; 24/7 crisis line 519-652-0657. \"Up to six (6) weeks\" is a duration, not a "
        "date. "
        "⭐ THE BAND REP PROGRAM, a whole programme the pool row omitted: \"Oneida Nation of the Thames "
        "provides a strong advocacy role for child welfare clients involved with Ontario Children's "
        "Aid Society to ensure that they understand their rights and are respected. The Band "
        "Representation Service provides representation on behalf of Oneida Nation of the Thames as a "
        "party to all Family Court Proceedings.\" Same address and number as the Healing Lodge. "
        "OW SERVICES, verbatim: \"The Oneida Nation's Ontario Works office helps Oneida Nation "
        "community members seeking Ontario Works program information and requirements which includes "
        "assessing eligibility, assisting in the preparation of applications, identifying financial "
        "benefits; and provides family support services.\" Recreation: 519-652-0855 ext. 806, "
        "recreation.supervisor@oneida.on.ca, \"geared to all ages with a focus on Children & Youth\". "
        "⚠ A VERIFIED ABSENCE THAT WAS NOT AN ABSENCE, recorded as a method lesson: the pool row said "
        "oneida.on.ca had \"No sitemap.xml (empty body)\". There IS one — 200 / 1,152 bytes with 7 "
        "<loc> entries. The \"empty body\" was a brotli zero-byte artefact. Same for munsee.ca/"
        "sitemap.xml (200 / 750 b, 4 entries). A fetch-only \"not found\" is not a verified absence."),
    service_system_role="",
)

R(  # L103 arm 2
    resource_id="loc_oneida_home_community_care",
    name="Oneida Nation of the Thames — Home and Community Care",
    short_name="Oneida Home and Community Care",
    plain_language_summary=(
        "A PARALLEL HOME-CARE SYSTEM run by the Nation itself, alongside Ontario Health atHome. It "
        "provides home and community based health services \"to assist individuals of all ages with "
        "chronic and acute illness, disabilities, and the elderly to receive care in their homes "
        "within the Oneida Community\" — client assessment, case management, referrals and links to "
        "other community and external health services, personal care support (bathing, grooming, "
        "dressing, simple dressings, blood pressure and blood sugar and medication monitoring), and a "
        "LOAN CUPBOARD for short-term medical equipment. All ages, explicitly. 2213 Elm Avenue, "
        "Southwold; 519-652-0500. (The Oneida Long Term Care Facility is a separate service at 2229 "
        "Elm Ave, 519-652-1345 — two Elm Avenue addresses, two numbers, read the label.)"),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities="Strathroy-Caradoc",
    service_system_region="Oneida Nation of the Thames — a parallel home-care system running alongside Ontario Health atHome South West",
    administers_programs="",
    address="2213 Elm Avenue, Southwold, ON N0L 2G0 (Oneida Long Term Care Facility: 2229 Elm Ave, Southwold, ON N0L 2G0)",
    phone="519-652-0500 (Oneida Long Term Care Facility: 519-652-1345)",
    overview_url="https://oneida.on.ca/health-wellness/home-community-care/",
    intake_url="https://oneida.on.ca/health-wellness/home-community-care/",
    contact_url="https://oneida.on.ca/health-wellness/home-community-care/",
    last_verified_date=V, confidence="high",
    notes=(
        "L103. ⚠⚠ THIS IS A PARALLEL HOME-CARE SYSTEM AND THE CROSSWALK'S oh_athome_region COLUMN DOES "
        "NOT DESCRIBE IT. For an Oneida member living in the community, this is the home-care answer — "
        "not \"Ontario Health atHome South West\", which is what the spine would otherwise return. "
        "⚠⚠ serves_municipalities = \"Strathroy-Caradoc\" IS A RETRIEVAL KEY ONLY. Oneida Nation of "
        "the Thames has no row in data/geography_crosswalk.csv, and its offices are physically in "
        "SOUTHWOLD (Elgin County), which is outside this area's nine. It is NOT part of "
        "Strathroy-Caradoc, Middlesex or London. Flagged as a spine gap in london_batch2_EDITS.md. "
        "SERVICES, verbatim: \"Home and Community Care provides home and community based health "
        "services to assist individuals of all ages with chronic and acute illness, disabilities, and "
        "the elderly to receive care in their homes within the Oneida Community.\" Listed: client "
        "assessment · case management · referrals and links with other community support services and "
        "external healthcare services · \"Loan cupboard for short term needs (medical equipment)\" · "
        "personal care support (bathing, grooming, dressing, simple dressings, blood pressure/blood "
        "sugar and medication monitoring). Ages: \"individuals of all ages\", explicitly. "
        "CATCHMENT is the Oneida Community, by membership, not municipality. City of London: NO. All "
        "eight Middlesex municipalities: NO. Never write \"part of Middlesex\" or \"part of London\". "
        "⚠ TWO ELM AVENUE ADDRESSES AND TWO NUMBERS: Home and Community Care at 2213 Elm Avenue, "
        "519-652-0500, is DISTINCT from the Oneida Long Term Care Facility at 2229 Elm Ave, "
        "519-652-1345. Read the label. "
        "⚠ oneida.on.ca has no page-level date stamps; currency rests on the live site and its "
        "sitemap. No dated or future-effective fact on this row."),
    service_system_role="",
)

R(  # L105
    resource_id="loc_namerind_friendship_centre",
    name="N'Amerind (London) Friendship Centre",
    short_name="N'Amerind",
    plain_language_summary=(
        "London's Friendship Centre, and its Life Long Care Program provides culturally appropriate, "
        "holistic support for Indigenous elders, chronically ill and disabled individuals — "
        "transportation, home visits, CAREGIVER SUPPORT and hospice care, addressing physical, "
        "emotional, mental and spiritual needs. There is no central intake and no referral: you "
        "contact the programme coordinator directly, Laurel Day, lday@namerind.on.ca, 519-672-0131 "
        "ext. 139. ⚠ One thing to ask about before you count on it: the programme description names "
        "\"disabled individuals\", while the direct-service-user description says \"Indigenous seniors "
        "and at-risk individuals\" — the two sentences do not agree, so an under-65 disabled person "
        "should phone and ask which one governs. Main office 260 Colborne St., London, 519-672-0131, "
        "Monday to Friday 8:30 to 4:30. There is also a courthouse office at 80 Dundas St., "
        "519-432-4104."),
    resource_type="community_hub", jurisdiction="local_on", geography_type="municipal",
    serves_municipalities=LON,
    service_system_region="N'Amerind (London) Friendship Centre — an OFIFC member centre",
    administers_programs="",
    address="260 Colborne St., London, ON N6E 1V8 (Courthouse Office: 80 Dundas St., London, ON N6A 6B4)",
    phone="519-672-0131 (Life Long Care ext. 139; Courthouse Office 519-432-4104)",
    overview_url="https://www.namerind.on.ca/programs/life-long-care",
    intake_url="https://www.namerind.on.ca/programs/life-long-care",
    contact_url="https://www.namerind.on.ca/programs/life-long-care",
    last_verified_date=V, confidence="medium",
    notes=(
        "L105. ⚠ AN INTERNAL CONTRADICTION IN THE ELIGIBILITY, NOT RESOLVED SILENTLY. The programme "
        "description: \"The Life Long Care Program provides culturally appropriate, holistic support "
        "for Indigenous elders, chronically ill, and disabled individuals, helping them live "
        "independently and achieve their highest well-being.\" The DIRECT SERVICE USERS sentence "
        "narrows it: \"Direct service users are Indigenous seniors and at-risk individuals who require "
        "assistance in maintaining their health and independence.\" An under-65 disabled Indigenous "
        "person is named in the first and not in the second. PHONE LEDGER, 519-672-0131 ext. 139: (1) "
        "does Life Long Care serve a non-senior Indigenous adult with a disability — which sentence "
        "governs; (2) is the catchment London only or does it extend into Middlesex. "
        "⭐ \"CAREGIVER SUPPORT\" IS NAMED ON THE PROGRAMME'S OWN PAGE and is not in the pool row's "
        "summary — for a caregiver-facing product that is the headline. Full list, verbatim: "
        "\"transportation, home visits, caregiver support, and hospice care.\" "
        "ROUTE: \"Program Intake: Contact Below\" — direct to the named coordinator, no central intake "
        "and no referral. Low-barrier, and worth saying. Cost: not published. "
        "THREE SITES, one of them out of area: main office 260 Colborne St., London N6E 1V8; "
        "COURTHOUSE OFFICE 80 Dundas St., London N6A 6B4, 519-432-4104 (it matters for the justice "
        "axis — the centre's programme families are grouped as Children & Youth · Healing and Wellness "
        "· Health and Social · JUSTICE PROGRAMS); and a WINDSOR OFFICE, \"Aboriginal Child Resource "
        "Centre, 763 Giles Blvd., Windsor, ON N9A 4E5, 519-282-9183.\" Named staff: Laurel Day, "
        "Program Coordinator, lday@namerind.on.ca, ext. 139; Mimi Tooshkenig, Program Assistant, ext. "
        "105. "
        "⚠ CATCHMENT: City of London YES — 260 Colborne St., and this is THE London Friendship Centre. "
        "All eight Middlesex municipalities: UNSTATED, AND NOT INFERRED. The site says only that the "
        "centre is in London and runs a Windsor office; no service-area sentence exists at any grain. "
        "Friendship Centres generally serve the urban Indigenous population of their area, and "
        "Chippewas of the Thames, Oneida Nation of the Thames and Munsee-Delaware Nation are all "
        "adjacent to Middlesex — but the source does not say so, and inventing \"London and Middlesex\" "
        "here would be the same error the addendum forbids in the other direction. ⚠ AND A STRUCTURAL "
        "CAUTION: services flowing to First Nations members run BY COMMUNITY, NOT BY MUNICIPALITY. A "
        "member of Chippewas of the Thames is not \"a Middlesex Centre resident\" for this purpose. "
        "⚠ CURRENCY IS WEAK AND LABELLED HONESTLY: sitemap lastmod values run to 2024-10-23 across the "
        "programme pages — 22 months before the sweep — and the footer reads © 2023. The programme "
        "pages carry named staff with extension numbers, which is a stronger signal than the sitemap "
        "date, but confirm by phone. Say the date; do not smooth it."),
    service_system_role="",
)


R(  # L109 body
    resource_id="loc_cpri",
    name="Child and Parent Resource Institute (CPRI)",
    short_name="CPRI",
    plain_language_summary=(
        "A provincially operated tertiary centre for children and youth with complex needs, "
        "physically in London at 600 Sanatorium Road. Two of its outpatient clinics matter most here: "
        "the Dual Diagnosis Behaviour and Anxiety Clinic, for children 2–18 with a developmental "
        "disability AND mental health concerns, and Interdisciplinary Autism Services, for children 18 "
        "and under with a suspected or confirmed complex autism spectrum disorder. ⚠ Both are "
        "physician-gated: the outpatient referral form must be signed by your child's doctor, and a "
        "family cannot self-refer. ⚠ And CPRI now has TWO different front doors — outpatient referrals "
        "go to cpri.intake@ontario.ca (519-858-2774 / 1-877-494-2774), but LIVE-IN treatment referrals "
        "now go through Tandem on 519-433-0334 under a local coordinated-access pathway shared with "
        "Humana and Vanier. English and French, with French interpretation on request."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="Province of Ontario (a provincially operated facility sited in London)",
    administers_programs="prog_cpri_ddbac|prog_cpri_ias",
    parent_org="Government of Ontario",
    address="600 Sanatorium Road, London, ON N6H 3W7",
    phone="519-858-2774 / 1-877-494-2774",
    overview_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12654",
    intake_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12654",
    contact_url="https://www.southwesthealthline.ca/displayservice.aspx?id=12654",
    last_verified_date=V, confidence="medium",
    notes=(
        "L109. ⚠ TWO ROUTES INTO ONE PROVINCIAL INSTITUTION, and the pool row carried neither the "
        "second nor the distinction. OUTPATIENT clinics: physician-signed referral form to "
        "cpri.intake@ontario.ca. LIVE-IN treatment: Vanier's Tandem page states \"All referrals for "
        "live-in treatment (Humana, Vanier, CPRI) will now follow our coordinated access shared "
        "pathway… by calling Tandem at 519-433-0334.\" A local children's-mental-health phone number "
        "is now the door to a provincial institution's live-in beds. "
        "TWO CLINICS, TWO AGE BANDS, TWO GATES — authored as two program rows (prog_cpri_ddbac, "
        "prog_cpri_ias) rather than one with an aside: DDBAC is 2–18 and requires a developmental "
        "disability AND mental health concerns; IAS has NO LOWER AGE BOUND and accepts a SUSPECTED "
        "diagnosis of complex autism spectrum disorder. "
        "⚠ CATCHMENT IS \"ONTARIO\" — City of London YES and all eight Middlesex municipalities YES on "
        "identical terms, AREA-UNIFORM. THE LOCAL FACT IS SITING, NOT PRIORITY: a Thunder Bay family "
        "has the same claim on CPRI as a London one. What London and Middlesex families get is "
        "proximity, which for an assessment-and-plan service with a physician gate is worth stating "
        "plainly and not overstating. THE REAL GATE IS A DOCTOR'S SIGNATURE, NOT GEOGRAPHY. "
        "COST: neither record states a fee; it is a provincially operated facility. Ship as \"no fee "
        "published\", not as a positive \"free\". LANGUAGES: \"English * French * French website * "
        "French interpretation available upon request.\" "
        "CONTEXT WORTH CARRYING: the London Down Syndrome Association \"began as a Parent Support "
        "Group through the CPRI in 1983\" — CPRI has long been the local hub for this population. "
        "Records last completely updated 7 August 2026. \"CPRI\" returned 0 hits in data/ — new."),
    service_system_role="",
)

R(  # L122
    resource_id="loc_maac",
    name="Middlesex Accessibility Advisory Committee (MAAC) and the County joint accessibility plan",
    short_name="MAAC",
    plain_language_summary=(
        "One accessibility advisory committee for the County of Middlesex AND all eight lower-tier "
        "municipalities, working to a single instrument: the \"Middlesex County and LMPs Joint "
        "Multi-Year Accessibility Plan 2022-2027\" (LMPs meaning the lower-tier municipal partners). "
        "What it means for a family: the County commits to \"Allow people with disabilities to use "
        "their own personal assistive devices\", to \"Accommodate the accessibility needs of people "
        "with disabilities\", and that \"Accessible formats and communication supports are available "
        "to the public upon request.\" ⚠ A JOINT PLAN IS NOT A JOINT COUNTER: if your complaint or "
        "accommodation request is about a lower-tier service — an arena, a pool, a municipal office — "
        "it goes to THAT municipality, not to the County. Strathroy-Caradoc, for example, has its own "
        "accessibility@strathroy-caradoc.ca and a published five-business-day response standard. And "
        "this is not London's committee: the City of London has its own advisory function, its own "
        "office (accessibility@london.ca, 519-661-2489 ext. 2425) and its own plan."),
    resource_type="advocacy_legal", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=EIGHT,
    service_system_region="County of Middlesex and its eight lower-tier municipal partners",
    administers_programs="",
    address="County of Middlesex, 399 Ridout Street North, London, ON N6A 2P1",
    phone="519-434-7321",
    overview_url="https://www.middlesex.ca/",
    intake_url="",
    contact_url="https://www.middlesex.ca/",
    last_verified_date=V, confidence="medium",
    notes=(
        "L122. ⚠⚠ THE \"SINGLE COMMITTEE SERVING THE COUNTY AND ALL EIGHT LOWER TIERS\" CLAIM IS NOW "
        "FIRST-PARTY, not inferred from meeting agendas: the County's own accessibility page names the "
        "instrument — \"Middlesex County and LMPs Joint Multi-Year Accessibility Plan 2022-2027\" — "
        "with Joint Annual Accessibility Status Reports for 2022, 2023, 2024 and 2025 and County "
        "Accessibility Compliance Reports for 2023 and 2025. ⚠ AND IT IS CORROBORATED FROM THE OTHER "
        "SIDE: Strathroy-Caradoc's accessibility page describes itself as \"party to the Middlesex "
        "County Joint Accessibility Plan 2022-2027.\" Upper tier and lower tier, same instrument, two "
        "sources. "
        "⚠ A POLICY-LAYER CORRECTION: the pool row's catchment field was not a catchment at all — it "
        "was three AGENDA ITEMS about LOWER-TIER policies (\"Review of Updated Accessibility Policy "
        "LS09\" replacing CP-A-3.1, effective 9 May 2016 and revised 9 January 2017; two \"2026 "
        "Municipal Election Accessibility Plan\" reports from different clerks; and \"Appendix A – "
        "Southwest Middlesex Accessibility Policy\", updated 21 May 2026). THE COUNTY'S OWN INSTRUMENT "
        "IS A DIFFERENT DOCUMENT — \"Legislative Policy 7.01 Corporate Accessibility Policy\", named "
        "on its accessibility page. DO NOT PRESENT LS09 AS THE COUNTY'S POLICY. Two tiers, two "
        "policies. "
        "THE COUNTY'S OWN COMMITMENTS, verbatim and useful to a family: \"Allow people with "
        "disabilities to use their own personal assistive devices to obtain, use or benefit from the "
        "services offered by the County\"; \"Accommodate the accessibility needs of people with "
        "disabilities to ensure they can obtain, use or benefit from the County's goods, services, "
        "programs and facilities\"; \"Accessible formats and communication supports are available to "
        "the public upon request.\" A NOTICE-OF-DISRUPTION STANDARD with five required elements — "
        "\"Type of Disruption · Reason for Disruption · Disruption Duration · Alternate "
        "Facilities/Services · Contact Information\" — and a \"Disaster Preparedness for those with "
        "Special Needs\" section. "
        "⚠ CATCHMENT: all eight Middlesex lower tiers YES. CITY OF LONDON: NO — London is a single "
        "tier with its own Accessibility Advisory Committee function, its own office "
        "(accessibility@london.ca, 519-661-2489 ext. 2425) and its own plan. TWO SEPARATE PLANS, TWO "
        "SEPARATE COMMITTEES, TWO SEPARATE COMPLIANCE REPORTS. Never route a Londoner to MAAC or a "
        "county resident to the City's office. "
        "⚠ AND A JOINT PLAN IS NOT A JOINT COUNTER: complaints and accommodation requests for "
        "LOWER-TIER services still go to the lower tier. Strathroy-Caradoc has "
        "accessibility@strathroy-caradoc.ca with a five-business-day response standard; Southwest "
        "Middlesex has its own policy; North Middlesex has its own Support Person Procedure "
        "(prog_north_middlesex_support_person_waiver); Middlesex Centre has its own admission-fee "
        "waiver (prog_middlesex_centre_support_person_waiver). "
        "⚠ DATES: the joint plan RUNS TO 2027 — phrase as \"the current joint plan runs to 2027\", "
        "never as lapsed. Contrast London's 2022-2026 plan, which is in its final year — the two "
        "neighbouring plans expire a year apart, which is itself worth knowing. Latest joint status "
        "report 2025; latest County compliance report 2025; MAAC agenda 28 July 2026 (escribe "
        "pub-middlesexcounty FileStream.ashx?DocumentId=18659, 291pp; earlier DocumentIds 17745 "
        "2026-04-09, 17788 minutes 2025-11-20, 3836 2022-04-27). "
        "SEASONAL: the 2026 municipal election accessibility plans appear twice in the agenda material "
        "from two different lower-tier clerks — an election is being run this year and accessible-"
        "voting arrangements are live."),
    service_system_role="",
)

R(  # L128
    resource_id="loc_bial_r",
    name="Brain Injury Association of London and Region",
    short_name="BIAL&R",
    plain_language_summary=(
        "Peer support groups, a peer mentor programme, social leisure groups, education and a services "
        "directory for people living with the effects of a brain injury and their families, across "
        "London and Middlesex and neighbouring counties. You have to pre-register before attending — "
        "fill in the Support Group Participant Form and a Group Leader will contact you, so it is not "
        "an instant booking. ⚠ Two scheduling facts decide whether you get help this week. The London "
        "/ Middlesex group meets the first Tuesday of each month, 6:30 to 8:30 p.m., at Lerners LLP, "
        "85 Dufferin Ave, London — but there are NO MEETINGS IN DECEMBER, JULY AND AUGUST, so after "
        "the summer break the next sitting is the first Tuesday of September. And there is only ONE "
        "group for the whole of London AND Middlesex, and it sits in downtown London: for a county "
        "family the practical option is the virtual group, second Tuesday, 2 to 4 p.m., which is "
        "capacity-limited with a possible waitlist. Their own expectation: \"our phones are answered "
        "when staff are available… We aim to respond to all messages within 5 business days.\" If it "
        "is urgent, they point to the Ontario Brain Injury Association 24/7 Helpline, 1-800-263-5404."),
    resource_type="community_hub", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="Huron, Perth, London & Middlesex, Oxford and Elgin",
    administers_programs="",
    address="201 King Street, London, ON N6A 1C9 (London/Middlesex support group meets at Lerners LLP, 85 Dufferin Ave, London N6A 1K4)",
    phone="(519) 642-4539",
    overview_url="http://www.braininjurylondon.on.ca/",
    intake_url="http://www.braininjurylondon.on.ca/support-groups",
    contact_url="http://www.braininjurylondon.on.ca/contact-us",
    last_verified_date=V, confidence="high",
    notes=(
        "L128. ⚠⚠ THE LONDON/MIDDLESEX GROUP HAS A PUBLISHED SEASONAL CLOSURE AND THE POOL ROW DID NOT "
        "SAY SO: under \"London / Middlesex County Support Group\" the site publishes \"NO MEETINGS: "
        "DECEMBER, JULY AND AUGUST.\" Phrasing that survives its date: \"the London/Middlesex group "
        "meets the first Tuesday of each month, 6:30–8:30 p.m., except December, July and August — so "
        "the next sitting after the summer break is the first Tuesday of September.\" "
        "⚠⚠ \"A STRATHROY FAMILY IS INSIDE THE CATCHMENT\" IS TRUE FOR ELIGIBILITY AND MISLEADING FOR "
        "ACCESS. There is exactly ONE group for the whole of London AND Middlesex and it sits in "
        "downtown London (Lerners LLP, 85 Dufferin Ave). THERE IS NO MEETING LOCATION ANYWHERE IN THE "
        "EIGHT TOWNSHIPS. A Newbury or North Middlesex family drives 45–60 minutes each way or uses "
        "the virtual group. "
        "THE VIRTUAL GROUP IS THE COUNTY ANSWER AND IT IS CAPACITY-LIMITED, verbatim: \"Second Tuesday "
        "of each month, 2:00pm to 4:00pm, ZOOM MEETINGS. Online support for members that are unable to "
        "attend meetings in-person due to such challenges as transportation, health, childcare, etc. "
        "Limited spots – waitlist may be in effect.\" That last clause is the one a county family hits. "
        "ROUTE: \"We require all prospective members to pre-register before attending a meeting… "
        "please click on the button below which will take you to our online Support Group Participant "
        "Form. We will review your information and forward to the appropriate Group Leader who will "
        "contact you.\" The family does NOT get an instant booking — a leader calls them back. The "
        "form is a Google Form linked from /support-groups. No fee published for support groups. "
        "CATCHMENT, verbatim: \"Support Groups are offered virtually and in the counties of Huron, "
        "Perth, London & Middlesex, Oxford and Elgin.\" ⚠ NOTE THE GRAIN — it writes \"London & "
        "Middlesex\" as ONE UNIT, which is how this region's agencies name it, so a Strathroy family "
        "is inside the catchment. City of London YES, in person. All eight Middlesex municipalities "
        "YES on paper, but with NO IN-COUNTY VENUE. Do not write this as \"serves Middlesex\" without "
        "the venue fact. "
        "OTHER GROUPS, for the record (outside London/Middlesex but inside the catchment sentence): "
        "Huron County — third Monday, 2–4 p.m., OMAFRA Building, 100 Don Street, Clinton, no meetings "
        "July and August; Oxford County — first Tuesday, 6:30–8 p.m., Unifor Hall Local 636, 126 Beale "
        "Street, Woodstock, no meetings July and August; plus a Stratford/Perth social leisure group "
        "and a St. Thomas location. "
        "THEIR OWN PUBLISHED EXPECTATION, worth passing on: \"our phones are answered when staff are "
        "available. The best way to reach us is by sending an email or leaving a voicemail. We aim to "
        "respond to all messages within 5 business days.\" And the escalation they name: \"If your "
        "matter is urgent… please contact the Ontario Brain Injury Association through their 24/7 "
        "Helpline at 1-800-263-5404.\" "
        "info@braininjurylondon.on.ca; Charitable Registration No. 139093736 RR 0001; \"Proud Affiliate "
        "Of\" brainhealthnetwork.ca. Currency: \"© 2026\", \"Thank you to our 2026 Annual Sponsors\", "
        "and a live 2026 golf-classic registration page. Ages not stated (adult-oriented in practice, "
        "not published)."),
    service_system_role="",
)

R(  # L130
    resource_id="loc_wrrc_strathroy",
    name="Women's Rural Resource Centre of Strathroy and Area",
    short_name="WRRC",
    plain_language_summary=(
        "Education, prevention and support for individuals and families affected by violence against "
        "women in MIDDLESEX COUNTY — one of the very few bodies in this area whose own mission "
        "statement names the County as its service area. The help line is 24/7: 1-800-265-5390, and "
        "they say it is not only for an emergency — \"WRRC has a 24/7 phone number you can call if you "
        "are in any kind of crisis, or just need to talk through your options.\" Their own four "
        "headings are \"I'm in Crisis Right Now\", \"I Want to Explore my Options\" (a confidential "
        "risk-assessment conversation, whether you decide to leave the relationship or stay), \"I'm on "
        "a Healing Journey\" and \"I Want to Change the World\". There is also a Community Food "
        "Cupboard, open Mondays and Thursdays 10 a.m. to 7 p.m. 145 Beech Street, Strathroy; general "
        "line 519-246-1526."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=EIGHT,
    service_system_region="Middlesex County",
    administers_programs="",
    address="145 Beech Street, Strathroy, ON N7G 1K9",
    phone="1-800-265-5390 (24/7 help line); 519-246-1526 (general)",
    overview_url="https://wrrcsa.org/",
    intake_url="https://wrrcsa.org/about-us/",
    contact_url="https://wrrcsa.org/about-us/",
    last_verified_date=V, confidence="medium",
    notes=(
        "L130, SHIP-THIN and honestly labelled. ⚠ NO DISABILITY PROVISION IS PUBLISHED — no accessible "
        "shelter beds, no disability-specific stream, no ODSP carve-out was found on the pages read, "
        "and not every page was read. So this is \"not published as far as we read\", which is WEAKER "
        "than a verified absence, and under the disability-relevance inclusion rule this row sits at "
        "the routing-knowledge end. It is carried because it is one of the very few county-grain "
        "bodies in this area and because a 24/7 line matters. "
        "⚠ THE 24/7 LABEL WAS THE POOL ROW'S DEFECT AND IT POINTS THE HELPFUL WAY HERE: the services "
        "page labels it \"WRRC 24/7 HelpLine: 1-800-265-5390\" and adds \"WRRC has a 24/7 phone number "
        "you can call if you are in any kind of crisis, or just need to talk through your options.\" "
        "The pool row listed the number under \"Crisis\" with no hours. Mis-stating a crisis line's "
        "availability is a measured defect class. "
        "⚠ CATCHMENT: MIDDLESEX COUNTY, on the agency's own words — \"we provide education, "
        "prevention, and support services for individuals and families impacted by violence against "
        "women in Middlesex County.\" ⚠ CITY OF LONDON — NO. The City of London is a separated "
        "single-tier city and is NOT part of the County; London's equivalent is a different agency. Do "
        "not tell a Strathroy-Caradoc family this is \"a London service\", and do not offer it to a "
        "London family as theirs. In practice a 24/7 VAW help line will not refuse a caller, but the "
        "row must publish the catchment as the agency states it. "
        "INDEPENDENT GOVERNMENTAL SECOND WITNESS: the County of Middlesex's own Community Supports "
        "directory lists \"WRRC — Serves Middlesex County\", alongside \"Anova — Serves London & "
        "Middlesex\" as the London-side counterpart. "
        "A CONCRETE FREE RESOURCE the pool row missed: a Community Food Cupboard, open Mondays and "
        "Thursdays 10am–7pm. General line 519-246-1526, fax 519-246-1422, info@wrrcsa.org, Mon–Fri "
        "9:00–17:00. No dated artifact found."),
    service_system_role="",
)

R(  # L132
    resource_id="loc_epilepsy_swo",
    name="Epilepsy Southwestern Ontario (formerly Epilepsy Support Centre)",
    short_name="Epilepsy SWO",
    plain_language_summary=(
        "The regional epilepsy agency for southwestern Ontario, serving London and Middlesex among "
        "other areas. For adults: Clinic To Community, a Peer-to-Peer Network, Project UPLIFT, support "
        "groups and workplace support. For children and youth: Clinic To Community, classroom "
        "presentations (\"age-appropriate information about the brain, what a seizure is, and what to "
        "do if someone is having a seizure… online or in-person… Ages 3+\"), the M3-E research study, "
        "a Student Support Program and YEP!. For educators there is a Teacher Tool Kit. ⚠ Its office "
        "is in St. Thomas and is appointment-only, so \"serving London/Middlesex\" describes outreach "
        "and programmes rather than a walk-in door anywhere in the nine municipalities. Phone "
        "519-433-4073."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="Southwestern Ontario — London/Middlesex, Windsor/Essex, Chatham-Kent, Sarnia/Lambton and St. Thomas/Elgin",
    administers_programs="",
    address="",
    phone="519-433-4073",
    overview_url="https://epilepsyswo.ca",
    intake_url="https://epilepsyswo.ca",
    contact_url="https://epilepsyswo.ca",
    last_verified_date=V, confidence="medium",
    notes=(
        "L132. ⚠ NOT THE SAME BODY AS THE CARRIED loc_epilepsy_sco (Epilepsy South Central Ontario, "
        "which serves Halton, Peel, Hamilton, Brantford, Haldimand/Norfolk, Kitchener/Waterloo, Guelph "
        "and Cambridge). Two different regional epilepsy agencies with confusable names — do not "
        "merge, and do not extend one's catchment to cover the other's. "
        "⚠ NO STREET ADDRESS IS SHIPPED, DELIBERATELY. The pool row carried \"690 Hale Street, London, "
        "ON N5W 1H4\" from a school board's SEAC handbook, and the verifier found the address had "
        "moved — a school-board document being the stale source. The office is in ST. THOMAS and is "
        "appointment-only. Publish the phone, not a stale address. "
        "⚠ AND DO NOT PUBLISH A NAMED EXECUTIVE DIRECTOR: the pool row's \"Michelle Franklin\" comes "
        "from the same board handbook and was not corroborated on the agency's own Our Team page. Treat "
        "a named individual from a board document as short-half-life. "
        "THE PROGRAMME SET, none of which was in the pool row. ADULT SERVICES: Clinic To Community©, "
        "Peer-to-Peer Network, Project UPLIFT, Support Groups, Workplace Support. CHILDREN AND YOUTH: "
        "Clinic To Community©, Classroom Presentations, M3-E Program (a research study), Student "
        "Support Program, YEP!. FOR EDUCATORS: Teacher Tool Kit. Classroom presentations are "
        "\"age-appropriate information about the brain, what a seizure is, and what to do if someone "
        "is having a seizure… online or in-person… Ages 3+\". Scale claim, first-party: \"There are "
        "approximately 300,000 Canadians living with Epilepsy.\" "
        "CATCHMENT: City of London YES and all eight Middlesex municipalities YES, tagged "
        "\"London/Middlesex\" by the agency — AREA-UNIFORM. Also Windsor/Essex, Chatham-Kent, "
        "Sarnia/Lambton and (by mailing address) St. Thomas/Elgin. ⚠ BUT SAY THE ACCESS FACT PLAINLY: "
        "the office is in St. Thomas and appointment-only, so this is outreach and programmes, not a "
        "walk-in door in the nine. "
        "⚠ CURRENCY: the site footer reads \"Copyright © 2024\" — STALE CHROME, and a copyright-year "
        "footer is not a currency signal in either direction. The live signals are dated fundraising "
        "and event pages, including an annual \"Seize the Day – London\" event held at 16033 Medway "
        "Rd, Arva ON N0M 1C0 (⚠ note the venue is in ARVA, MIDDLESEX CENTRE, not in the City). "
        "\"Epilepsy Support Centre\" survives as an alias domain (epilepsysupport.ca) and as the "
        "agency's former name — carry both or a family searching the old name will not find it. Found "
        "on the TVDSB SEAC member table and on no municipal or CMSM surface in this area."),
    service_system_role="",
)

R(  # L139 body
    resource_id="loc_ldsa",
    name="London Down Syndrome Association",
    short_name="LDSA",
    plain_language_summary=(
        "A volunteer-run registered charity supporting people with Down syndrome and their families "
        "across London and the surrounding counties — programmes, events, resources and advocacy, and "
        "an annual THERAPY BURSARY of up to $500 with no age restriction (applications 1 June to 31 "
        "August each year). It has no government funding: \"We operate entirely on community support "
        "— donations, fundraising, and the generosity of our neighbours.\" It began as a parent support "
        "group through CPRI in 1983 and has served Elgin, Huron, Middlesex, Oxford and Perth Counties "
        "since. PO Box 52022 Commissioners RD, London; 1-888-376-7008; info@ldsa.ca."),
    resource_type="community_hub", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="Elgin, Huron, Middlesex, Oxford and Perth Counties",
    administers_programs="prog_ldsa_therapy_bursary",
    address="PO Box 52022 Commissioners RD, London, ON N6C 0A1",
    phone="1-888-376-7008",
    overview_url="https://ldsa.ca/",
    intake_url="https://ldsa.ca/pages/bursary",
    contact_url="https://ldsa.ca/pages/about",
    last_verified_date=V, confidence="high",
    notes=(
        "L139. Found on the TVDSB SEAC roster and NOWHERE ELSE in five prior modality files — no "
        "municipal, CMSM or index surface in this area carries it. "
        "⚠ URL DISCIPLINE: ldsa.ca is the ONLY live domain — londondownsyndrome.ca, londondsa.ca, "
        "londondownsyndromeassociation.ca, ldsa.on.ca and downsyndromelondon.ca all fail to resolve "
        "(HTTP 000 each). And /pages/bursaries 404s even though the site's own footer links to "
        "\"Bursaries\" — the working path is /pages/bursary. A finder trusting the nav label would "
        "have recorded a dead programme. "
        "⚠ CATCHMENT — THE TWO FIRST-PARTY STATEMENTS DISAGREE ABOUT THE CITY OF LONDON AND THE "
        "DISAGREEMENT RUNS THE OPPOSITE WAY TO THIS AREA'S USUAL FAILURE MODE. The site header on "
        "every page: \"Serving Elgin, Huron, Middlesex, Oxford & Perth Counties Since 1983.\" The "
        "About-page mission: the LDSA serves \"all individuals and families living with Down syndrome "
        "in London and the surrounding counties.\" London is a SEPARATED CITY and is legally not part "
        "of Middlesex County, so the county list read literally excludes it — while the mission names "
        "it and the organisation is named for London, registered in London and has a London PO box. "
        "All eight Middlesex municipalities: YES, unambiguously. City of London: almost certainly YES, "
        "but the bursary page's own wording does not say so — see prog_ldsa_therapy_bursary, and DO "
        "NOT let a London family self-screen out of a $500 bursary on a drafting artifact. Phone "
        "ledger item. "
        "FUNDING MODEL, which sets expectations: \"No government funding.\" ORIGIN, which links to "
        "CPRI: \"The London Down Syndrome Association began as a Parent Support Group through the CPRI "
        "in 1983.\" "
        "info@ldsa.ca; BN 86694 2493 RR 0001; a full named board of twelve (Chair Dan Twist; "
        "Vice-Chair Norman Askew; Treasurer Rhonda Askew). Currency: \"© 2026, London Down Syndrome "
        "Association\" and a 2026-dated recurring programme. Note the repo already carries five "
        "Down-syndrome-related local_resources rows for other areas (loc_halton_down_syndrome, "
        "loc_dsasc, loc_dsah and others) — this is the London-area association, a separate body."),
    service_system_role="",
)

R(  # L141
    resource_id="loc_ddc_arva",
    name="Diversified Dynamic Care (DDC) — Arva",
    short_name="Diversified Dynamic Care",
    plain_language_summary=(
        "A privately operated, fee-for-service adult day programme at 11 St. Johns Drive in Arva — "
        "which puts it inside the Municipality of MIDDLESEX CENTRE, not London. That matters: it is "
        "the only adult day programme physically located in one of the eight county municipalities. "
        "The facility is 12,000 sq ft, wheelchair accessible, and \"a Semi-lockdown facility so we can "
        "accommodate the needs of those that have physical and cognitive needs\" — which is a "
        "wandering-risk answer. ⭐ And the hours are the longest in this area: 8:00 a.m. to 10:00 p.m., "
        "with \"early drop-off and late pick-up… designed to accommodate caregivers who have work "
        "responsibilities or who need extended respite\", and \"We are open as needed on Saturdays.\" "
        "⚠ Two things to ask before you go: whether the day programme takes an adult UNDER 65 with a "
        "developmental disability (the site's framing leans towards seniors), and whether Passport "
        "funding can be used. Nothing is priced. (519) 643-0001."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="municipal",
    serves_municipalities="Middlesex Centre",
    service_system_region="",
    administers_programs="",
    address="11 St Johns Dr, Arva, ON N0M 1C0",
    phone="(519) 643-0001",
    overview_url="https://www.ddchealthservices.com/adult-day-program/developmental-services",
    intake_url="https://www.ddchealthservices.com/adult-day-program/developmental-services",
    contact_url="https://www.ddchealthservices.com/adult-day-program/developmental-services",
    last_verified_date=V, confidence="medium",
    notes=(
        "L141. ⚠ THE GEOGRAPHY IS THE REASON THE ROW EXISTS: \"located at 11 St. Johns Drive Arva, "
        "Ontario (North of London)\" — Arva is in MIDDLESEX CENTRE. A Middlesex Centre family has an "
        "adult day programme in their OWN municipality, and no municipal or CMSM file in this whole "
        "sweep names it. It is also the counterweight to the verified absence recorded on "
        "loc_middlesex_human_services: \"no COUNTY-RUN adult day programme\" and \"no adult day "
        "programme\" are different findings. "
        "⚠⚠ THE SENIORS FRAMING IS THE MOST IMPORTANT CORRECTION. The pool row quoted only the "
        "developmental-services sentences (\"our Day program is designed for individuals with "
        "developmental disabilities\"; \"Our facility is wheelchair accessible and a Semi-lockdown "
        "facility so we can accommodate the needs of those that have physical and cognitive needs\"), "
        "and a reader of that row would send an under-65 adult with a developmental disability to what "
        "reads elsewhere as a seniors' day centre. PHONE LEDGER, (519) 643-0001: does the Adult Day "
        "Program accept adults UNDER 65 with a developmental disability, and can Passport funding be "
        "used? "
        "⚠ IT IS A COMMERCIAL SERVICE and the row must say so: the company also sells Healthcare "
        "Staffing · Home Care Services · Residential Placement · Respite Care Services · Training. "
        "Nothing is priced. State the cost as \"privately operated, fee-for-service; Passport funding "
        "may be usable\" — the London District Catholic School Board's own framing of this class of "
        "provider is \"Some can be paid for using Passport funding or by paying a fee\" — not as blank. "
        "⭐ THE RESPITE OFFER IS GENUINELY VALUABLE AND WAS NOWHERE IN THE POOL ROW: \"Our early "
        "drop-off and late pick-up are designed to accommodate caregivers who have work "
        "responsibilities or who need extended respite. We are open as needed on Saturdays.\" With "
        "hours of 8:00 AM – 10:00 PM this is by some distance the longest-hours day programme in the "
        "area and weekend availability is close to unique. For a caregiver-facing product that is the "
        "headline — it just may not be for this age group. "
        "FACILITY: 12,000 sq ft total, of which the Adult Day Program occupies 11,000 sq ft; "
        "wheelchair accessible; SEMI-LOCKDOWN, which is a wandering-risk answer and should be surfaced "
        "as such. Published Monthly Calendar and Monthly Newsletter. "
        "⚠ NO CATCHMENT IS PUBLISHED AT ANY GRAIN. serves_municipalities carries Middlesex Centre "
        "because that is where it physically is. City of London: Arva is ~5 km north of the London "
        "boundary — closer than several London-side programmes — but NOTHING PUBLISHED SAYS THE "
        "SERVICE IS OPEN TO THEM OR NOT; recorded as unstated. The other seven Middlesex "
        "municipalities: unstated. It is a private business and presumably takes anyone who pays, but "
        "a catchment the source does not state is not asserted here. "
        "⚠ CURRENCY IS WEAK: the footer reads \"©2023\" and no dated item was found — a weak signal in "
        "either direction, and the row must not lean on it. The stronger signal is LDCSB's 2026 page "
        "linking the provider. Absent from all 19 prior findings files and 0:0 in data/."),
    service_system_role="",
)


R(  # L158
    resource_id="loc_la_ribambelle",
    name="La ribambelle, centre préscolaire francophone de London",
    short_name="La ribambelle",
    plain_language_summary=(
        "The francophone licensed child-care and ON y va (EarlyON) operator for London — and \"le seul "
        "service de garde agréé du Sud-ouest de l'Ontario qui est désigné sous la Loi sur les services "
        "en français\", the only FLSA-designated licensed child-care operator in southwestern Ontario. "
        "⭐ For a francophone family with a child who may need extra support, the thing that makes this "
        "row matter is a staff role: an \"intervenante en éducation\" whose job is to know every "
        "service available in French AND English that can support a child's particular developmental "
        "needs, and to work with the educators and the family to put the specialists' strategies into "
        "practice. Age groups: poupons 0–18 months, bambins 18–30 months, préscolaires 30 months to 5 "
        "years, plus ON y va for 0–6. ⚠ The child-care place is in London; the fee subsidy behind it "
        "is not the same body for everyone — a London family applies to the City, and a Middlesex "
        "family driving into London for francophone care applies to the COUNTY, 519-434-7321 ext. "
        "2289. Siège social 403 Springbank Drive, London; 1-519-472-2334."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="municipal",
    serves_municipalities=LON,
    service_system_region="La ribambelle — London and Sarnia (FLSA-designated public service agency)",
    administers_programs="",
    address="Siège social, 403 Springbank Drive, London, ON N6J 1G7 (bureau satellite: 1103 Michigan Ave, Sarnia, ON N7S 2B5)",
    phone="1-519-472-2334; sans frais 1-800-575-0674 (Sarnia: 1-519-542-2129, sans frais 1-866-484-9544)",
    overview_url="https://www.laribambelle.ca/",
    intake_url="https://www.laribambelle.ca/",
    contact_url="https://www.laribambelle.ca/",
    last_verified_date="2026-08-21", confidence="high",
    notes=(
        "L158. ⭐ THE FIND IS THE STAFF ROLE, verbatim: \"Nous fournissons du support à l'enfant, aux "
        "parents et à l'éducateur par l'entremise de notre intervenante en éducation dont le rôle est "
        "de connaître tous les services offerts en français et anglais pouvant supporter les besoins "
        "particuliers de certains enfants dans leurs développements. Avec l'aide de l'intervenante, "
        "les éducateurs et les familles travaillent en collaboration afin de pratiquer les stratégies "
        "proposées pour l'enfant par les partenaires communautaires spécialisées.\" A staff person "
        "whose job is to navigate special-needs services in BOTH languages — the francophone door into "
        "this area's special-needs resourcing. "
        "THE FLSA DESIGNATION, verbatim: \"La ribambelle est aussi le seul service de garde agréé du "
        "Sud-ouest de l'Ontario qui est désigné sous la Loi des services en français de l'Ontario.\" "
        "⚠ A REGULATION CORRECTION THE POOL ROW GOT WRONG: the designation relied on here is O. Reg. "
        "398/93 (consolidation period beginning 1 January 2026), NOT O. Reg. 272/25 — that is the "
        "NIAGARA designation instrument cited in a different area's addendum. Drop any 272/25 sentence; "
        "the London designation is not evidenced by it. Phrase as \"as consolidated from 1 January "
        "2026\", not as an event that happened. "
        "AGE BANDS: \"Poupons 0–18 mois · Bambins 18–30 mois · Préscolaires 30 mois–5 ans\", plus ON y "
        "va (parent-and-child, 0–6). "
        "⚠ CATCHMENT: CITY OF LONDON — head office and the London centres. The organisation's own "
        "words name \"les régions de London et Sarnia\" and nothing else; NO MIDDLESEX COUNTY SITE IS "
        "PUBLISHED. ⚠⚠ AND THE MONEY SPLITS EVEN THOUGH THE SERVICE DOES NOT: a London family's fee "
        "subsidy is the CITY's (the City's page says \"Be living in London\"); a Middlesex family "
        "driving into London for francophone care goes to the COUNTY for subsidy — a different body, a "
        "different counter, 519-434-7321 ext. 2289. Telling a Middlesex family \"the City handles it\" "
        "is exactly the error the London addendum names. The waitlist itself is shared "
        "(loc_london_middlesex_childcare_waitlist); the subsidy is not. "
        "COST: not published; licensed care, so CWELCC and fee subsidy apply. "
        "⚠ CONFIRMED GAP, NOT CLOSED: the NINE CENTRE ADDRESSES ARE NOT IN THE STATIC HTML. "
        "/centres-on-y-va/london-sarnia, /london and /centres/london are 200s that render as "
        "JS-populated shells. We cannot publish a list of the nine sites from this source. A phone "
        "call to 1-519-472-2334 closes it — phone ledger item. "
        "⚠ A URL TRAP: the nav label renders correctly as \"Énoncés de programme\" while the only "
        "working path is the unaccented, MISTYPED /noncs-de-programme; /enonces-de-programme is a 404 "
        "carrying 36,732 bytes. Anyone reconstructing the URL from the visible label gets a 404; only "
        "the sitemap gives the real slug. "
        "⚠ CURRENCY IS MEDIUM AND IS NOT UPGRADED: the strongest dated first-party artifact is still a "
        "\"Plan pluriannuel 2022-2027\" (still running — phrase as \"runs to 2027\", never as "
        "expired); nothing 2025- or 2026-dated surfaced on a second look. The legal designation is "
        "current and the registration funnel is live. Say so on the row rather than leaning on \"the "
        "site is live.\" Sarnia satellite full block: 1103 Michigan Ave, Sarnia N7S 2B5, 1-519-542-2129, "
        "sans frais 1-866-484-9544, télécopieur 1-519-542-4473. London fax 1-519-472-1374."),
    service_system_role="",
)

R(  # L166/L193 body
    resource_id="loc_regional_support_associates",
    name="Regional Support Associates (RSA) — South West",
    short_name="RSA",
    plain_language_summary=(
        "The specialised clinical and case-management resource for adults with a developmental "
        "disability across southwestern Ontario — behaviour consultation, psychological assessment, "
        "Complex Support Coordination, Health Care Facilitation, Enhanced Community Response, and Dual "
        "Diagnosis Justice Case Management. Most of it is reached through Developmental Services "
        "Ontario, which decides eligibility and makes the referral. ⭐ ONE EXCEPTION IS WORTH KNOWING: "
        "Dual Diagnosis Justice Case Management is the only RSA service where a referral can be made "
        "DIRECTLY to RSA — by the person, a family member, a community agency, a lawyer, a "
        "correctional facility, police or a hospital. Email rsaadmin@woodstockhospital.ca or phone "
        "519-421-4248 / 1-800-640-4108. ⚠ Two things RSA cannot do, stated plainly, and both go back "
        "to DSO: it \"cannot offer support in obtaining a residential placement\" and \"cannot offer "
        "support to access Passport Services\". French-language service can be requested."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="South West Region (adult developmental services; DSO South West is the gate)",
    administers_programs="prog_rsa_ddjcm|prog_rsa_ecr",
    address="",
    phone="519-421-4248 / 1-800-640-4108",
    overview_url="https://www.regionalsupport.on.ca/case-management-services",
    intake_url="https://www.regionalsupport.on.ca/faq",
    contact_url="https://www.regionalsupport.on.ca/faq",
    last_verified_date=V, confidence="high",
    notes=(
        "L166 + L193. ⭐ THE MOST ACTIONABLE SENTENCE ON RSA'S SITE SITS INSIDE A COLLAPSED FAQ "
        "ACCORDION: DDJCM is the only RSA service reachable without a DSO referral, and the people who "
        "may refer include \"their family members, community partner agencies, lawyers, correctional "
        "facilities, police and hospitals.\" A caregiver can refer their own adult child. "
        "⚠ BUT \"NO DSO REFERRAL NEEDED\" OVERSTATES IT: \"DDJCM can be accessed through Ontario's "
        "centralized access point for adult developmental services, Developmental Services Ontario "
        "(DSO)… Also, this is the only case management service where referrals can be made directly to "
        "RSA.\" You may go through DSO OR straight to RSA — a family already working with DSO should "
        "not be told to start over. "
        "FIVE SERVICES CARRIED OR NAMED HERE: Dual Diagnosis Justice Case Management (prog_rsa_ddjcm) "
        "and Enhanced Community Response (prog_rsa_ecr) are authored as program rows. Also on the same "
        "page and DSO-initiated: COMPLEX SUPPORT COORDINATION (CSC) — \"case management for adults "
        "with developmental disabilities who have high-support and complex care needs that exceed the "
        "supports and services available to them\", with the honest caveat \"we cannot influence wait "
        "times or access funding\" — and HEALTH CARE FACILITATION (HCF), a health review, an action "
        "plan and \"coordinate cross-sectoral services to meet complex health needs\". Plus behaviour "
        "consultation and psychological assessment. "
        "⚠ WAITLIST, correctly scoped: \"RSA maintains a prioritized waitlist for clinical services "
        "including behaviour consultation and psychological assessment\" — that is the CLINICAL side, "
        "not DDJCM. Do not attach it to DDJCM; do not let a row imply RSA has no waits either. "
        "⚠ TWO EXCLUSIONS A CAREGIVER WILL OTHERWISE ASSUME WRONGLY: \"RSA cannot offer support in "
        "obtaining a residential placement\" and \"RSA cannot offer support to access Passport "
        "Services\" — both go back to DSO. "
        "FRENCH: \"At the time of engagement in RSA services, French language services can be "
        "requested and will be accommodated\"; RSA acknowledges operating in designated French "
        "Language communities. "
        "⚠ A SITE-WIDE URL PATTERN: the dedicated /dual-diagnosis-justice-case-management and ECR "
        "pages EXIST BUT ARE EMPTY SHELLS in the REST payload — the content lives on "
        "/case-management-services. Not a one-off. "
        "CATCHMENT: City of London YES and all eight Middlesex municipalities YES, on identical terms, "
        "within \"Southwestern Ontario\". AREA-UNIFORM — the access route is the same from Newbury as "
        "from downtown London. No municipal enumeration is published and the row must not invent a "
        "finer grain; the practical variable is which DSO office (DSO South West), not which "
        "municipality. Administration is hosted through Woodstock Hospital "
        "(rsaadmin@woodstockhospital.ca). /case-management-services modified 2026-05-11 (page "
        "maintenance)."),
    service_system_role="",
)

R(  # L168 (+L045)
    resource_id="loc_quad_county_support_services",
    name="Quad County Support Services",
    short_name="Quad County",
    plain_language_summary=(
        "A developmental-services agency rooted in rural Ontario, running supported independent "
        "living, residential supports, family supports, employment and a host-family model for adults "
        "with developmental disabilities. Its four counties are Middlesex, Elgin, Chatham-Kent and "
        "Lambton, and the part inside this area is SOUTHWEST MIDDLESEX: an office at 195 Wellington "
        "St, Wardsville (519-693-4812) and Residential Services at 203 Main St, Glencoe "
        "(519-287-2306). It has been running since 1963, when it began as a school for children with "
        "developmental disabilities. ⚠ You apply through Developmental Services Ontario, not to the "
        "agency: \"Please visit Developmental Services Ontario to apply.\" It also runs Community "
        "Employment Choices, the county's Employment Ontario service — which is why that storefront, "
        "which publishes no disability wording of its own, is a disability door. info@quadcounty.ca."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities="Newbury|Southwest Middlesex",
    service_system_region="Southwest Middlesex, West Elgin, and eastern parts of Chatham-Kent and Lambton",
    administers_programs="",
    address="P.O. Box 65, 195 Wellington St., Wardsville, ON N0L 2N0 (Residential Services: 203 Main St, Glencoe, ON)",
    phone="519-693-4812 (Residential Services, Glencoe: 519-287-2306)",
    overview_url="https://quadcounty.ca/",
    intake_url="https://quadcounty.ca/supports-and-services/",
    contact_url="https://quadcounty.ca/contact/",
    last_verified_date=V, confidence="medium",
    notes=(
        "L168, merged with the health-line record leg (L045) — the same organisation from two sources, "
        "and neither is complete without the other. "
        "⚠ THE NAMED GAP IS CLOSED AND THE ANSWER WAS ALREADY IN THE POOL. The finder wrote \"the name "
        "implies four counties and the site never says which four — named gap, phone question.\" The "
        "health-line record answers it: \"Area Served: Southwest Middlesex, West Elgin, Eastern parts "
        "of Kent and Lambton counties.\" Four counties: Middlesex, Elgin, Chatham-Kent and Lambton. No "
        "phone call needed. (Recorded as a method lesson: open the other row before flagging a gap.) "
        "⚠ CATCHMENT IS NARROW AND THIS ROW IS THE REVERSE OF THE BATCH'S USUAL FAILURE — the risk "
        "here is over-claiming for the COUNTY, not for the city. CITY OF LONDON: NO — London is not in "
        "\"Southwest Middlesex, West Elgin, Eastern parts of Kent and Lambton\", and a London family "
        "routed here will be sent back to DSO. SOUTHWEST MIDDLESEX (Wardsville, Glencoe): YES, both "
        "offices are here. NEWBURY: the record names \"Southwest Middlesex\", and NEWBURY IS A "
        "SEPARATE VILLAGE MUNICIPALITY surrounded by Southwest Middlesex, NOT part of it. The record "
        "does not name Newbury. Given the offices are 12 km away and the collaborative's framing is "
        "regional it is likely served — serves_municipalities carries Newbury so the row REACHES that "
        "family, and the row must tell them the record names Southwest Middlesex and to ask. Phone "
        "question. THE OTHER SIX MIDDLESEX MUNICIPALITIES (Strathroy-Caradoc, Middlesex Centre, Thames "
        "Centre, North Middlesex, Lucan Biddulph, Adelaide-Metcalfe): NOT NAMED, and the record's "
        "phrasing is specific enough that their absence is meaningful. DO NOT WRITE \"QUAD COUNTY "
        "SERVES MIDDLESEX.\" ⚠ Note the overlap with Middlesex Community Living, whose own words claim "
        "\"the northern and WESTERN areas of Middlesex County\" — both agencies reach this corner and "
        "NEITHER SAYS SO. "
        "⚠ THE OBFUSCATED EMAIL IS DECODED BY THE SECOND BACKEND: quadcounty.ca's own pages render the "
        "placeholder \"[email protected]\" (do NOT store that string); the health-line record supplies "
        "info@quadcounty.ca and, for the Executive Director, l.long@quadcounty.ca. "
        "⚠ A SECOND SITE IN THE SAME MUNICIPALITY: \"Residential Services 203 Main St, Glencoe, "
        "519-287-2306.\" Two Middlesex addresses, two phone numbers; the pool row carried one. "
        "ROUTE, two backends agreeing: \"Interested in any of the supports and services listed above? "
        "Please visit Developmental Services Ontario to apply\" / \"Applications are processed through "
        "Developmental Services Ontario.\" "
        "⭐ IT IS A MEMBER OF SOUTHWEST COLLABORATIVE COMMUNITIES: \"Quad County Support Services is a "
        "member of Southwest Collaborative Communities, a formal collaborative of five developmental "
        "services agencies in Southwestern Ontario.\" ⭐ AND IT OPERATES COMMUNITY EMPLOYMENT CHOICES — "
        "\"Since 1999, Quad County Support Services has operated Community Employment Choices (CEC), a "
        "separate program that shares the same Board of Directors and Executive Director\" (Quad "
        "County Annual Report 2025-2026, p.7). THAT SENTENCE IS WHAT MAKES loc_community_employment_"
        "choices A DISABILITY ROW AT ALL. "
        "Origin, first-party: \"From our beginnings in 1963, Quad County Support Services has evolved "
        "from a school for children with developmental disabilities to providing supported independent "
        "living and in community resources.\" Governance: Executive Director Linda Long; board Brenda "
        "Szusz (Chair), Bonnie Campbell (Vice Chair), Doug Bartlett, Lyn Moniz, Andrea MacKellar, "
        "Laurie Vereecken (Secretary). Fax 519-693-7055. "
        "⚠ CURRENCY, split honestly: the EXISTENCE is current (own site © 2026, a named current "
        "Executive Director, a linked 2023-2024 Annual Report); the RECORD DETAIL (hours, emails, the "
        "Glencoe number) comes from a health-line record last completely updated 25 August 2025 — a "
        "year old. Say which is which."),
    service_system_role="",
)

R(  # L173 body
    resource_id="loc_dale_brain_injury",
    name="Dale Brain Injury Services",
    short_name="Dale Brain Injury",
    plain_language_summary=(
        "A London agency for adults with an acquired brain injury, running group programming five days "
        "a week with occasional evening and weekend activities — including the Nigel and Rhonda Gilby "
        "Centre for New Tomorrows day programme and a specialised Life After Stroke programme. "
        "Services can be short-term, transitional or LIFE-LONG. ⭐ One of the eligibility routes is "
        "\"caregiver requires respite\" on its own, which is a clause families almost never find. "
        "Referrals come from Ontario Health atHome care coordinators and from hospitals. There are set "
        "fees, not published. 345 Saskatoon St, London; 519-668-0023 ext. 1126 for group services; "
        "Monday to Friday 10 a.m. to 4 p.m. English and French, with interpretation on request."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="municipal",
    serves_municipalities=LON,
    service_system_region="London and area",
    administers_programs="prog_dale_group_services",
    address="345 Saskatoon St, London, ON N5W 4R4",
    phone="519-668-0023 (group services ext. 1126)",
    overview_url="https://www.southwesthealthline.ca/displayService.aspx?id=12042",
    intake_url="https://www.southwesthealthline.ca/displayService.aspx?id=12042",
    contact_url="https://www.southwesthealthline.ca/displayService.aspx?id=12042",
    last_verified_date=V, confidence="medium",
    notes=(
        "L173. ⚠ CATCHMENT NOT DETERMINED FOR THE COUNTY, and it is left that way deliberately. "
        "\"London and area\" is not a catchment. The referral route (Ontario Health atHome care "
        "coordinators) is region-wide, which SUGGESTS county reach, but nothing published says so. "
        "serves_municipalities carries London only; ASK on 519-668-0023 ext. 1126 and do not assert "
        "either way. Note that a Strathroy-Caradoc family attending a five-day-a-week day programme at "
        "345 Saskatoon St has an unsolved transport problem — London Transit's specialized service "
        "does not serve the eight. "
        "⚠ ROUTE CORRECTION on the program row (prog_dale_group_services): the pool row's own heading "
        "said \"self-referral accepted\"; the record's Application field says \"Accepts referrals from "
        "Ontario Health atHome care coordinators and hospitals.\" Carry the published route; flag "
        "self-referral as a phone question. "
        "⚠ DALE'S OWN CURATED RESOURCE LIST IS USEFUL FOR DISCOVERY AND UNRELIABLE FOR CONTACT "
        "DETAILS: its Recreation Activities page publishes a stale extension for the Parkwood Fitness "
        "Centre. Cross-check any number taken from it. "
        "Manager of Group Services Kim Hathaway, ext. 342, kimk@daleservices.on.ca. See also "
        "loc_bial_r (Brain Injury Association of London and Region) — the peer-support half of this "
        "area's ABI layer; the two are complementary, not duplicates."),
    service_system_role="",
)

R(  # L175
    resource_id="loc_community_employment_choices",
    name="Community Employment Choices (CEC)",
    short_name="CEC",
    plain_language_summary=(
        "Free Employment Ontario job-seeker and employer services for MIDDLESEX COUNTY, with staffed "
        "locations in Strathroy, Parkhill, Lucan, Glencoe and Dorchester — and Dorchester is the only "
        "physical, staffed service point found anywhere in this area's disability-employment or "
        "developmental-services layer for Thames Centre. ⭐ The reason to know about it: CEC's own "
        "website contains no disability wording at all and reads like a generic employment storefront, "
        "but it has been OPERATED SINCE 1999 BY QUAD COUNTY SUPPORT SERVICES, a developmental-services "
        "agency, sharing the same board and executive director — so the warm handoff from supported "
        "employment to a job placement is real. Job seeker and employer services are both free, and "
        "employer incentives cover wages, apprenticeship and placement. ⚠ There is NO London location: "
        "a London jobseeker with a disability goes to LEADS or Hutton House instead. 16 B Second "
        "Street, Strathroy; 519-245-4500 ext. 200 or 1-888-478-2111 ext. 200; Monday to Friday 9:00 to "
        "16:30."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=EIGHT,
    service_system_region="Middlesex County (Employment Ontario, within the London catchment area)",
    administers_programs="",
    parent_org="Quad County Support Services",
    address="16 B Second Street, Strathroy, ON N7G 3H8 (also Parkhill, Lucan, Glencoe and Dorchester)",
    phone="519-245-4500 ext. 200; toll-free 1-888-478-2111 ext. 200",
    overview_url="https://communityemploymentchoices.ca/",
    intake_url="https://communityemploymentchoices.ca/contact-us/",
    contact_url="https://communityemploymentchoices.ca/contact-us/",
    last_verified_date=V, confidence="high",
    notes=(
        "L175. ⚠⚠ THE DISABILITY HOOK IS INVISIBLE ON CEC'S OWN SITE AND IT IS THE REASON THE ROW "
        "EXISTS. The homepage and contact page carry NO disability wording anywhere, which is why a "
        "prior pass scored CEC \"general\". The fact that makes it admissible comes from Quad County "
        "Support Services' Annual Report 2025-2026, p.7, verbatim: \"Since 1999, Quad County Support "
        "Services has operated Community Employment Choices (CEC), a separate program that shares the "
        "same Board of Directors and Executive Director.\" CEC is run by a DEVELOPMENTAL-SERVICES "
        "AGENCY, and Quad's own case study shows the handoff in use — a supported person whose "
        "cleaning job ended was connected with a CEC employment advisor and CEC's wage incentive "
        "created the new position. ⚠ SHIP THE OPERATOR RELATIONSHIP ON THE ROW ITSELF OR THE ROW IS "
        "INDEFENSIBLE under the disability-relevance inclusion rule. "
        "⚠ FIVE LOCATIONS, NOT THREE — a correction against an earlier file and verified live. CEC's "
        "own site header, footer and job-board location filter all read \"Strathroy • Parkhill • Lucan "
        "• Glencoe • Dorchester\", and the filter's options are literally Dorchester / Glencoe / Lucan "
        "/ Middlesex County / Parkhill / Strathroy / All. The City of London's LRES page says three "
        "(\"the Parkhill Library, in Strathroy and the Glencoe Library\"). ⚠ WHY THE COUNT MATTERS, "
        "and it is a per-municipality fact: DORCHESTER IS IN THAMES CENTRE and LUCAN IS IN LUCAN "
        "BIDDULPH. The three-location version leaves Thames Centre with no CEC presence; the "
        "five-location version gives it one, and it is the ONLY physical, staffed service point found "
        "in Thames Centre anywhere in this area's disability-employment or developmental-services "
        "layer. "
        "⚠ CATCHMENT — THIS IS A COUNTY SERVICE, NOT A LONDON ONE, THE INVERSE OF MOST ROWS IN THIS "
        "BATCH. CITY OF LONDON: NO. The site's own <title> is \"Community Employment Choices | "
        "Employment Services for Middlesex County Ontario Canada\", the body says \"Providing Job "
        "Seekers in Middlesex County communities\", and no London location exists. A London jobseeker "
        "with a disability goes elsewhere — LEADS (loc_leads_employment_services) has a London "
        "presence, and Hutton House is the other London door. Strathroy-Caradoc YES (head office) · "
        "North Middlesex YES (Parkhill) · Lucan Biddulph YES (Lucan) · Southwest Middlesex YES "
        "(Glencoe) · Thames Centre YES (Dorchester). Middlesex Centre, Adelaide-Metcalfe and Newbury: "
        "NO SITE, but the filter carries a \"Middlesex County\" option and the service is "
        "county-scoped, so they are inside the catchment and travel to one of the five. State it that "
        "way. "
        "COST — the pool row had none and it is FREE on both sides: \"Job Seeker Services are "
        "available at no-cost\" and \"Employer Services are available at no-cost.\" "
        "SERVICE SET, first-party: for job seekers — \"Job search support · Career planning · Training "
        "information · Job placement opportunities\", plus Better Jobs Ontario and Apprenticeship "
        "streams, a Job Board, workshops and employment counselling; for employers — \"Incentives to "
        "support wages, apprenticeship and placement.\" "
        "⚠ URL AND EMAIL DISCIPLINE: cecjobs.ca, cec-jobs.ca and cecemployment.ca DO NOT RESOLVE — the "
        "only live domain is communityemploymentchoices.ca. And the site renders its email as the "
        "obfuscation placeholder \"[email protected]\" — do NOT record that string. Fax 519-245-4507. "
        "Currency: a news post dated 8 July 2026; footer \"© CEC 2026\"."),
    service_system_role="",
)

R(  # L064
    resource_id="loc_leads_employment_services",
    name="LEADS Employment Services",
    short_name="LEADS",
    plain_language_summary=(
        "A London-headquartered not-for-profit that has been providing specialised, customised "
        "employment services for people with disabilities and employment-related barriers across "
        "southwestern Ontario since 1986 — including post-employment supports, and training and "
        "accommodation advice for employers. It serves people 15 and over who are of legal working "
        "age. ⚠ Read the exclusion, because it lands exactly at transition-planning age: you must NOT "
        "be attending full-time school or training, so a 17-year-old still in secondary school does "
        "not qualify for the main service — pair that with the school-based transition routes rather "
        "than treating it as a dead end. (There is a youth volunteer stream, which sits interestingly "
        "beside that rule.) It is by appointment, not walk-in: \"Call for appointment.\" There is a "
        "Strathroy office as well as the London base, and the offices are wheelchair accessible. "
        "Toll-free 1-866-955-3237; \"Si vous souhaitez être servi en français, veuillez composer le "
        "numéro indiqué ci-dessus.\""),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="Southwestern Ontario",
    administers_programs="",
    address="Strathroy office (Frank St and Front St W area); LEADS is headquartered in London",
    phone="toll-free 1-866-955-3237",
    overview_url="https://www.leadsservices.com",
    intake_url="https://www.leadsservices.com",
    contact_url="https://www.leadsservices.com",
    last_verified_date=V, confidence="medium",
    notes=(
        "L064. ⚠ THE POOL ROW WAS TITLED \"Strathroy office\" AND THE AGENCY IS FAR BIGGER THAN THAT. "
        "All eight Middlesex municipalities YES — the Strathroy office is inside the county and the "
        "agency serves \"throughout Southwestern Ontario\". CITY OF LONDON YES — same sentence, and "
        "LEADS is a London-headquartered agency. ⚠ THIS IS THE IMPORTANT CORRECTION AGAINST COMMUNITY "
        "EMPLOYMENT CHOICES, which is Middlesex-County-only with no London site: FOR A LONDON "
        "JOBSEEKER WITH A DISABILITY, LEADS IS A DOOR AND CEC IS NOT. Ship the pair together. There is "
        "no city/county divergence in the service; the divergence is in which office you walk into, "
        "and hours are by appointment either way. "
        "ELIGIBILITY, verbatim, and the exclusion should LEAD: \"People 15 years and older with "
        "disabilities or employment-related barriers, of legal working age and NOT ATTENDING FULL TIME "
        "SCHOOL OR TRAINING; must be resident of Ontario and eligible to work in Canada.\" A "
        "17-year-old still in secondary school does not qualify — precisely the age at which a family "
        "starts transition planning. "
        "⚠ FRENCH-LANGUAGE SERVICE ON THE SAME TOLL-FREE LINE, published and not in the pool row: \"Si "
        "vous souhaitez être servi en français, veuillez composer le numéro indiqué ci-dessus.\" "
        "⚠ NO WALK-IN: \"Call for appointment\"; hours \"By appointment\". Wheelchair accessible per "
        "the record. "
        "SCALE, first-party and dated: \"30,000+ Hired since 1986 · 3500+ Hired since March 15, 2020 · "
        "600+ Youth volunteer placements since March 15, 2020.\" There IS a youth volunteer stream, "
        "which sits interestingly against the not-in-full-time-school exclusion. Employer-side detail "
        "on the live site (a Home Depot hiring page, \"Post a Job\", workshops) indicates active "
        "placement partnerships — context, not a row fact. "
        "LEADS is also named on the City of London's own LRES service-provider page as a "
        "disability-keyed provider: \"a not-for-profit employment and skills development agency. Since "
        "1986, LEADS has been providing specialized and customized services for people with "
        "disabilities and/or employment-related barriers throughout Southwestern Ontario\", including "
        "post-employment supports and employer-side \"training and accommodation recommendations.\" "
        "⚠ CURRENCY: the index record is \"last completely updated 6 November 2025\" — nine months "
        "old, and the pool row's \"Confidence HIGH\" is qualified accordingly. \"Since 1986\" is "
        "open-ended and safe. fax 519-245-5065; info2@leadsservices.com."),
    service_system_role="",
)

R(  # L151/L153 body
    resource_id="loc_lifespin",
    name="LIFE*SPIN",
    short_name="LIFE*SPIN",
    plain_language_summary=(
        "A London anti-poverty charity that turns out to be one of the most useful disability-"
        "navigation doors in the city. Its free Community Advocate helps complete ODSP, CPP-Disability, "
        "Assistive Devices, home modification, DISABILITY TAX CREDIT, low-cost internet and pension "
        "applications — including chasing doctors for the medical reports those applications live or "
        "die on. It also runs a Community Food Box delivered to the door, a Free Store at 872 Dundas "
        "Street, an income tax clinic, and a shelf of free plain-language guidebooks including an "
        "Assistance for Children with Severe Disabilities guide (with an Arabic translation), a "
        "17-page summary of the Assistive Devices Program, and an RDSP guide. Office 866A Dundas "
        "Street; 519-438-8676; Monday to Wednesday 9 to 4 (closed 12:00–12:30), Thursday and Friday by "
        "appointment."),
    resource_type="advocacy_legal", jurisdiction="local_on", geography_type="municipal",
    serves_municipalities=LON,
    service_system_region="City of London",
    administers_programs="prog_lifespin_community_advocate|prog_lifespin_food_box",
    address="866 / 866A Dundas Street, London, ON N5W 2Z7 (Free Store: 872 Dundas Street; postal: P.O. Box 2801, London, ON N6A 4H4)",
    phone="519-438-8676",
    overview_url="https://www.lifespin.org/our-story",
    intake_url="https://www.lifespin.org/community-advocate",
    contact_url="https://www.lifespin.org/contact",
    last_verified_date="2026-08-21", confidence="high",
    notes=(
        "L151 + L153. ⚠ CATCHMENT: CITY OF LONDON, said by the source three times over (\"led "
        "programming in London for over 25 years\", \"the low-income community of London\"). All eight "
        "Middlesex municipalities: NOT STATED — and that is NOT converted into an exclusion. The site "
        "publishes no exclusion clause. Write \"London is what the source claims\", never \"a Strathroy "
        "family is refused.\" ⚠ ONE ARM IS STRUCTURALLY CITY-ONLY REGARDLESS: help applying for "
        "discretionary benefits available through the CITY cannot benefit a Middlesex resident, because "
        "the County's own page excludes City residents and vice versa. The ODSP/CPP-D/DTC/ADP advocacy "
        "has no such structural limit. The Community Food Box is city-only in a harder sense — "
        "eligibility says \"Londoners\" and delivery runs on postal-code routes. "
        "⚠ THE PUBLISHED INTAKE ROUTE DOES NOT WORK — the site's instruction is circular (see "
        "prog_lifespin_community_advocate). Ship the phone: 519-438-8676, or walk in Monday–Wednesday. "
        "⚠ DO NOT BUILD AN INSTRUCTION AROUND A STAFF NAME — the pages name a current Community "
        "Advocate and the site elsewhere names a previous one. Short half-life. "
        "TWO DOORS WITH DIFFERENT HOURS: advocacy at 866/866A Dundas Street (the site's own two "
        "footers differ by one character; both carried), Mon–Wed 9:00–16:00 with a 12:00–12:30 lunch "
        "closure, Thu/Fri by appointment; and the FREE STORE at 872 Dundas Street (corner of Ontario "
        "and Dundas), Tue 10:00–14:00, Wed 14:00–18:00, Thu 10:00–14:00. "
        "⭐ THE GUIDEBOOK SHELF IS THE UNDER-RATED ASSET, from /sign-up-forms: an \"Assistance for "
        "Children with Severe Disabilities (ACSD) Guide\" (\"walks you through applying for ACSD, with "
        "QR Codes included\") plus an ARABIC translation (2023); an \"Assistive Devices Guide (2022)\" "
        "(\"the government's Assistive Devices Program guide is over 100 pages long… we summarized the "
        "basics down to 17 pages\"); a \"Registered Disability Savings Plan Guide (2018)\"; an RESP "
        "guide (2018, + Arabic); \"Senior Resource Roundup (February 2026)\"; \"Labour of Love: "
        "Resource Guide for New Parents (2026)\"; a Co-Op Housing Guide (2023). Recorded workshops "
        "include \"Finances for Children With Disabilities (May 2024)\" and \"Caregiving Support "
        "(January 2024)\". Cite each with its own edition year — those are publication dates, not a "
        "currency claim about the service. "
        "⚠ SITE ENUMERATION TRAP, measured: /community-food-box IS NOT IN lifespin.org/sitemap.xml (53 "
        "URLs) — only the homepage navigation links it, so a sitemap-only sweep misses the single most "
        "relevant page on the food axis. And sitemap_index.xml, wp-sitemap.xml and wp-json/wp/v2/pages "
        "are all 404s carrying 29,380 bytes of Squarespace chrome — three identical big-bodied 404s on "
        "one host, so a byte-floor check passes all three. "
        "CURRENCY IS STRONG AND DATED: /s/Newsletter-Jan-2026-V2.pdf (7pp) says \"Our 2026 LIFE*SPIN "
        "Program Registration forms are now open on our website — Income Tax Clinic… Community "
        "Advocate… Community Food Box… LIFE*SPIN Free Store… Just 4 Us\" and \"Assistance with pension "
        "and discretionary benefits from our internal Community Advocate.\" Counter-signal, stated: "
        "much of the video library is 2021–2022. Charity Number 89196 7069 RR0001; fax 519-438-7983; "
        "life@execulink.com. A separate Seniors Fair is 64+ and a separate teen-girls programme, Just "
        "4 Us, is youth — neither is the Community Advocate service, which has no age gate."),
    service_system_role="",
)

R(  # L155
    resource_id="loc_sjhc_osi_clinic",
    name="Operational Stress Injury (OSI) Clinic, Parkwood Institute — St. Joseph's Health Care London",
    short_name="Parkwood OSI Clinic",
    plain_language_summary=(
        "A specialised outpatient mental-health clinic at Parkwood Institute in London for veterans, "
        "currently serving Canadian Forces members and eligible RCMP members experiencing mental "
        "health conditions as a result of their operational service. It has run since 2003 and treats "
        "through individual therapy, group therapy, medication, couples and/or family counselling, and "
        "education, at no cost — it is fully funded by Veterans Affairs Canada. It covers all of "
        "southwestern Ontario, the GTA, Hamilton and Niagara, and northern and western Ontario, so a "
        "Strathroy-Caradoc veteran has the same claim as a Londoner. ⚠ Two things to be clear about. "
        "VETERANS AFFAIRS CANADA DECIDES WHO IS ELIGIBLE, not the hospital — 1-866-522-2122 (English) "
        "or 1-877-678-4711 (French). And the client is the member or veteran: a spouse is reached "
        "through couples or family counselling as part of the member's care, not as a client in their "
        "own right — a military spouse seeking her own support is routed to the military family "
        "resource centre instead."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="Southwestern Ontario, Greater Toronto Area, Hamilton and Niagara, Northern and Western Ontario",
    administers_programs="",
    parent_org="St. Joseph's Health Care London",
    address="Parkwood Institute, 550 Wellington Road, London, ON N6C 0A7",
    phone="519-646-6100 (St. Joseph's general; Patient Relations ext. 61234). Parkwood tours: 519-685-4053.",
    overview_url="https://www.sjhc.london.on.ca/areas-of-care/veterans-care/veterans-care-operational-stress-injury-clinic",
    intake_url="https://www.sjhc.london.on.ca/areas-of-care/veterans-care",
    contact_url="https://www.sjhc.london.on.ca/areas-of-care/veterans-care",
    last_verified_date=V, confidence="medium",
    notes=(
        "L155, SHIP-THIN — the clinic, its mandate, funding and catchment are high-confidence; the "
        "CONTACT is the thin leg and is deliberately incomplete rather than guessed. "
        "⚠ NO CLINIC-SPECIFIC PHONE NUMBER COULD BE EXTRACTED FROM ST. JOSEPH'S OWN TWO PAGES — the "
        "only numbers in those bodies are Patient Relations (519-646-6100 ext. 61234) and 519-646-6100 "
        "ext. 64545. A widely-published clinic address and number — Parkwood Institute, Arthur J. "
        "Hobbins Entrance, Zone D 3rd Floor, Room D3-106, 550 Wellington Road, London N6C 0A7; "
        "519-685-4292 ext. 42399; toll-free 1-888-237-6967; fax 519-685-4585 — appears in SECONDARY "
        "sources including a health-line family record. IT IS RECORDED HERE AS SECONDARY-SOURCED AND "
        "NOT FIRST-PARTY VERIFIED, per the correction rule. "
        "CATCHMENT — the clinic's own page states it as a flat four-item list with no hedge: \"St. "
        "Joseph's OSI Clinic provides service across Ontario to those living in: Southwestern Ontario "
        "· Greater Toronto Area · Hamilton and Niagara · Northern and Western Ontario.\" (The parent "
        "page paraphrases it with a \"portions of\" hedge; the clinic page is the more specific "
        "source.) Either way ALL NINE of this area's municipalities are inside it. City of London YES, "
        "all eight Middlesex municipalities YES — AREA-UNIFORM, because THE GATE IS SERVICE "
        "AFFILIATION, NOT GEOGRAPHY. ⚠ NEVER PHRASE IT AS \"LONDON SERVES YOU\" — the correct sentence "
        "to a Strathroy-Caradoc veteran is that the clinic covers southwestern Ontario and eligibility "
        "is decided by VAC. Satellite clinics in Toronto and Hamilton, plus \"an access point for "
        "assessment… in partnership with the University of Waterloo.\" "
        "⚠ THE VAC GATE IS CONFIRMED VERBATIM: \"Veterans Affairs Canada decides who is eligible for "
        "our programs and services.\" And the FAQ's practical answer for a family who cannot find the "
        "service records: \"Please contact Veterans Affairs Canada (VAC) at 1-866-522-2122 (English) "
        "or 1-877-678-4711 (French) for assistance.\" "
        "⚠ READ FOR EXCLUSIONS — THE ELIGIBLE CLIENT IS THE MEMBER OR VETERAN, NOT THE FAMILY. Family "
        "appears only inside the treatment list (\"couples and/or family counseling\"), i.e. a spouse "
        "is treated as part of the member's care. A military spouse seeking her own support goes to "
        "SWOMFRC, the military family resource centre. "
        "WHAT AN OSI IS, in the clinic's own definition: \"any persistent psychological difficulty "
        "resulting from operational duties… OSIs include diagnosed mental health conditions such as "
        "anxiety disorder, depression and post-traumatic stress disorder, as well as other conditions "
        "that may be less severe, but interfere with daily functioning.\" Established 2003; \"one of "
        "10\" such clinics. Cost: no cost to the client — \"fully funded by Veterans Affairs Canada.\" "
        "Working-age serving members and veterans, squarely inside the 0–65 bound. "
        "⚠⚠ DO NOT CONFLATE WITH THE SIBLING PROGRAMME ON THE SAME PAGE. The VETERANS CARE PROGRAM is "
        "141 long-term-care beds across three units at Parkwood and \"Most of our resident veterans "
        "served in World War II and/or the Korean War\" — OUT OF POPULATION ON AGE. Also \"Only "
        "eligible veterans can be admitted to a bed in the VCP\", so a non-veteran family member "
        "cannot use the respite beds. Conflating the two under \"Parkwood serves veterans\" would be a "
        "real error. "
        "⚠ A STALE ORGANISATION NAME ON A LIVE HOSPITAL PAGE, the same defect as loc_strathmere_lodge: "
        "the Veterans Care page routes long-term care and short-term respite applications to \"Home and "
        "Community Care Support Services. Please call 519-473-2222.\" HCCSS NO LONGER EXISTS UNDER "
        "THAT NAME — it is Ontario Health atHome. Carry the number; the organisation name on the "
        "hospital's own live page is wrong today. ⭐ AND NOTE: 519-473-2222 IS THE SAME NUMBER ST. "
        "JOSEPH'S HOSPICE GIVES FOR HOSPICE ADMISSION — the Ontario Health atHome London line is the "
        "single door for both. "
        "Currency: live first-party hospital pages with current notices; a current-year Remembrance "
        "Day photo caption naming the sitting President and CEO and the Foundation CEO; active "
        "2026-era research collaborations. ⚠ The top search result for this clinic is ementalhealth.ca, "
        "which is on the owner's do-not-enumerate list and was not opened; the find is entirely from "
        "St. Joseph's own two pages."),
    service_system_role="",
)

R(  # L190
    resource_id="loc_chs_london",
    name="Canadian Hearing Services — London Region",
    short_name="CHS London",
    plain_language_summary=(
        "Canadian Hearing Services' London office, serving London and Middlesex and seven other "
        "counties. It runs two things, and the second is the one most people miss. The Communication "
        "Devices Program is an e-store with an in-person wrapper — \"a full range of technical devices "
        "which promote better communication\", with \"initial consultation to installation and "
        "training\"; device costs vary. ⭐ GENERAL SUPPORT SERVICES is the Layer-1 one: \"Guidance, "
        "advocacy, support and counselling to Deaf and hard of hearing individuals who need assistance "
        "managing everyday life events such as completing government forms, navigating systems, and "
        "coping with hearing loss. Services include help with: completing forms and applications · "
        "renewing driver's license and health card · navigating government services · attending "
        "meetings with yourself where additional support is needed.\" Support services are FREE; "
        "devices and sign-language interpreting have set fees. NO REFERRAL IS NEEDED for either — "
        "call, fax or email. English, French and American Sign Language. 301 Oxford St W, Unit 4, "
        "London; 1-866-518-0000; TTY 1-877-215-9530."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="London Region (London, Middlesex, Bruce, Elgin, Grey, Huron, Lambton, Oxford and Perth)",
    administers_programs="",
    parent_org="Canadian Hearing Services",
    address="301 Oxford St W, Unit 4, London, ON N6H 1S6",
    phone="toll-free 1-866-518-0000; TTY 1-877-215-9530",
    overview_url="https://www.chs.ca/",
    intake_url="https://www.chs.ca/",
    contact_url="https://www.chs.ca/",
    last_verified_date=V, confidence="medium",
    notes=(
        "L190. Follows the carried loc_chs_hamilton / loc_chs_mississauga / loc_chs_newmarket pattern. "
        "⚠⚠ THE POOL ROW MODELLED ONLY THE DEVICE STORE AND MISSED THE LAYER-1-RELEVANT PROGRAMME. "
        "GENERAL SUPPORT SERVICES, verbatim: \"Guidance, advocacy, support and counselling to Deaf and "
        "hard of hearing individuals who need assistance managing everyday life events such as "
        "completing government forms, navigating systems, and coping with hearing loss. Services "
        "include help with: completing forms and applications · renewing driver's license and health "
        "card · navigating government services · attending meetings with yourself where additional "
        "support is needed.\" That is form-filling and system navigation for a disabled person — "
        "precisely the job this project exists to help with. "
        "⚠ THE TWO PROGRAMMES ARE PRICED DIFFERENTLY and the pool row's cost field was empty: devices "
        "— \"Cost of devices vary\"; general support — \"Support services are free * set fees for "
        "devices and sign language interpreting services * membership available.\" THE ADVOCACY IS "
        "FREE; THE INTERPRETING IS NOT. "
        "⚠ NO REFERRAL IS NEEDED FOR EITHER, which is unusual and worth saying: devices — \"Call, fax, "
        "email * no referral required\"; general support — \"Call or email for appointment.\" "
        "LANGUAGES: \"English * French * American Sign Language (ASL)\", with \"French programs, "
        "publications, and website * French interpretation available upon request.\" ASL service is the "
        "whole point for part of this population and was absent from the pool row. "
        "WHAT THE DEVICE PROGRAMME IS: \"E-store with a full range of technical devices which promote "
        "better communication… offers a full range of services from initial consultation to "
        "installation and training.\" An e-store with an in-person service wrapper, not a walk-in shop. "
        "CATCHMENT: City of London YES, named. All eight Middlesex municipalities YES, named as "
        "\"Middlesex\". AREA-UNIFORM, and one of the few rows where the source names the city and the "
        "county SEPARATELY and includes both. Also Bruce, Elgin, Grey, Huron, Lambton, Oxford and "
        "Perth. ⚠ THERE IS ONE OFFICE, IN LONDON — a county family travels or is served remotely; the "
        "row should say the catchment is county-wide and the office is not. "
        "⚠ CORROBORATION CAUTION: familyinfo.ca and informationlondon.ca carry the same record under "
        "the same ids — SAME BACKEND, DIFFERENT SKINS. One witness, not three. "
        "sales@chs.ca; fax 1-855-259-8152; chs.ca/shop-chs; wheelchair accessible; Mon–Fri 9am–5pm. "
        "Record last completely updated 9 September 2025 — a maintenance stamp."),
    service_system_role="",
)

R(  # L202
    resource_id="loc_all_and_every",
    name="All & Every",
    short_name="All & Every",
    plain_language_summary=(
        "A private, fee-for-service provider of in-home special education, life-skills and community "
        "support in the London area, listed by the London District Catholic School Board under "
        "London-Middlesex. It works with clients \"from teenagers to adults\" on academic and everyday "
        "skills, regulation and independence — and, unusually, \"We also teach strategies to the family "
        "members and caretakers who love and care for our clients\", which is a caregiver-training "
        "offer you rarely see priced and published. Community Supports and Special Education Supports "
        "are $60 for 60 minutes; a KTEA-3 academic achievement assessment is $450 for the short form "
        "or $750 for the long form. There is a free consultation to start. ⚠ Nothing is published "
        "about how far they will travel, so a family outside London should ask whether in-person "
        "service is offered before booking — the online option is the part that genuinely reaches the "
        "whole area."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=NINE,
    service_system_region="London-Middlesex (per the London District Catholic School Board's listing); in-home and online delivery",
    administers_programs="",
    address="",
    phone="",
    overview_url="https://www.allandevery.ca/",
    intake_url="https://www.allandevery.ca/",
    contact_url="https://www.allandevery.ca/",
    last_verified_date=V, confidence="medium",
    notes=(
        "L202. A PRIVATE, FOR-PROFIT, FEE-FOR-SERVICE PROVIDER — the row must say so. The site runs on "
        "\"Book Now\", an Intake Form and a Service Agreement Form. "
        "RATES, published and absent from the pool row: Community Supports 60 min | $60 · Special "
        "Education Supports 60 min | $60 · KTEA-3 (Kaufman Test of Educational Achievement, Third "
        "Edition) Short Form (KTEA-3 Brief) $450 · Long Form $750. There is a \"Book A FREE "
        "CONSULTATION\" and, for the new counselling service, a free 15-minute introductory meeting. "
        "⚠⚠ A FUTURE-DATED SERVICE THAT MUST NOT BE PRESENTED AS AVAILABLE: \"Neurodiversity-Affirming "
        "Psychotherapy and Counselling Services are provided through Registered Psychotherapist "
        "(Qualifying) Madison Kramreither… SERVICES WILL BEGIN VIRTUALLY IN SEPTEMBER 2026.\" Sessions "
        "50 minutes, virtual; \"Psychotherapy and counselling services may be covered through many "
        "extended health benefit plans. Individuals are encouraged to confirm coverage details "
        "directly with their insurance provider.\" Areas supported: \"anxiety and emotional "
        "regulation, self-understanding and identity development, family relationships, emotional "
        "processing, the impact of disability and neurodivergence, autism, ADHD, learning differences, "
        "executive functioning, and building independence.\" Phrase as \"a virtual psychotherapy "
        "service is due to start in September 2026\", never as available. "
        "WHAT THE KTEA-3 IS, in the site's own careful words: \"an individually administered battery "
        "that provides in-depth assessment and evaluation in reading, written language, oral language, "
        "and mathematics… designed to assess academic achievement for individuals aged 4 years and 6 "
        "months through 25 years and 11 months… This does not predict learning outcomes in the future, "
        "but rather helps to understand exactly what academic skills have been gained.\" ⚠ THAT AGE "
        "BAND (4;6–25;11) IS WIDER ON THE YOUNG END than the site's own \"teenagers to adults\" "
        "framing. "
        "FOUR SERVICE LINES: Independent Living & Daily Living Skills (\"personal care, safety, health "
        "management, money management, and building routines\") · Social & Community Support · "
        "Executive Function & Self-Regulation · Special Education Tutoring — plus \"collaborating with "
        "schools and educational teams\". "
        "⭐ THE CAREGIVER-TRAINING OFFER IS REAL AND UNUSUAL ENOUGH TO KEEP, verbatim: \"We help our "
        "clients—from teenagers to adults—strengthen their academic and everyday skills, practice "
        "regulation, and achieve independence. We also teach strategies to the family members and "
        "caretakers who love and care for our clients.\" "
        "⚠ CATCHMENT: City of London YES, by the LDCSB listing and by in-person delivery. All eight "
        "Middlesex municipalities: LISTED under \"London-Middlesex\" BY THE BOARD, NOT STATED BY THE "
        "PROVIDER. In-home delivery across a rural county is a travel question the provider does not "
        "answer, and THE VIRTUAL/ONLINE OPTION IS THE PART THAT IS GENUINELY AREA-UNIFORM. Write it "
        "that way: \"in-person in the London area; online anywhere.\" A family in Newbury should ask "
        "whether in-person travel is offered before booking. The binding gates are $60/hour and no "
        "published catchment. "
        "⚠ ITS OWN NAV CARRIES AN \"EDUCATION FUND\" ITEM THAT 404s (/education-fund, 404, 25,791 "
        "bytes). If that fund is real it would be the most valuable thing on the site; AS PUBLISHED IT "
        "DOES NOT EXIST. Logged, not assumed. "
        "⚠ CURRENCY: \"All content copyright All & Every 2023\" — a stale copyright, and NOT a currency "
        "signal in either direction. LDCSB's 2026 page linking the provider is the fresher signal. "
        "\"Madison has been a valued member of the All & Every team since early 2025\" is a standing "
        "fact. No address or phone was captured — a thin leg, named rather than guessed."),
    service_system_role="",
)

R(  # L205
    resource_id="loc_special_olympics_london",
    name="Special Olympics Ontario — London Community",
    short_name="Special Olympics London",
    plain_language_summary=(
        "The London community club of Special Olympics Ontario — year-round sport training and "
        "competition for people with an intellectual disability, with its own posted sport calendar. "
        "To join as a NEW athlete, use Special Olympics Ontario's provincial athlete-registration "
        "portal: it asks for contact information for TWO people who can help in an emergency, and the "
        "terms must be signed by the athlete's legal guardian. If you have taken part with Special "
        "Olympics Ontario before, do NOT fill in that form — contact your Community to re-register "
        "instead. ⚠ Fees and age ranges are not published at the London level, so ask; 519-455-3323."),
    resource_type="service_provider", jurisdiction="local_on", geography_type="municipal",
    serves_municipalities=LON,
    service_system_region="Special Olympics Ontario — London Community",
    administers_programs="",
    parent_org="Special Olympics Ontario",
    address="London, Ontario",
    phone="519-455-3323",
    overview_url="https://www.soolondon.com/",
    intake_url="https://portal.specialolympics.ca/ontario/athlete-registration",
    contact_url="https://www.soolondon.com/",
    last_verified_date=V, confidence="medium",
    notes=(
        "L205, SHIP-THIN. The repo already carries loc_special_olympics_on (the provincial body) plus "
        "Hamilton, Halton and York community rows — this is the London community, following that "
        "pattern. "
        "⭐ THE REGISTRATION ROUTE, which the pool row did not have: the national portal at "
        "portal.specialolympics.ca/ontario/athlete-registration carries the actual intake — an Athlete "
        "Intake Form for NEW athletes, with \"Be ready to give contact information for TWO people who "
        "can help in an emergency\" and \"[Terms & Conditions] must be signed by the athlete's LEGAL "
        "GUARDIAN.\" And the rule that saves a returning family a wasted form: \"This form is for NEW "
        "athletes who have never participated with Special Olympics Ontario before. If you are a "
        "returning Special Olympics Ontario athlete, please contact your Community to re-register.\" "
        "The London site's own \"Become an Athlete\" route is a downloadable Athlete Profile PDF, "
        "consistent with the portal but older. "
        "⚠ DO NOT PRINT A FEE OR AN AGE RANGE FOR THE LONDON CLUB — neither is published at the London "
        "level. Phone items. (The provincial body's eligibility is intellectual disability, or a "
        "closely related developmental disability with adaptive-skill limitations; see "
        "loc_special_olympics_on for the provincial age bands.) "
        "⚠ A CURRENCY CORRECTION THAT POINTS THE WRONG WAY: the /sport-schedule page lists exactly two "
        "calendars — \"2025-2026 Sport Calendar\" (V4) and \"2024-2025 Sport Calendar\" (V5). There is "
        "NO 2026-2027 calendar. The Special Olympics sport year runs September to August, so the most "
        "recent posted calendar covers a season that has just ended. That is THINNER evidence than it "
        "looks — it shows the club was running last season, not that this season's programme is set. "
        "Phrase as \"the club's most recently posted sport calendar covers the 2025-26 season\", never "
        "as \"this year's schedule\". "
        "⚠ CATCHMENT: City of London YES. All eight Middlesex municipalities: NOT STATED — no "
        "geographic eligibility is published anywhere on the London club's site. Special Olympics "
        "organises by \"Community\", and a county family would be told which Community they belong to "
        "at registration. THE HONEST ANSWER IS: register provincially and ask which Community serves "
        "your municipality — do not assert that London's club covers the eight. "
        "The site renders only through a render proxy; 519-455-3323 comes from TVCC's recreation list. "
        "This was a DECLARED HANDOFF in the sweep (\"needs a browser\") that no later file picked up "
        "until a critic pass."),
    service_system_role="",
)

R(  # L212
    resource_id="loc_mcsn",
    name="Middlesex Children's Services Network (MCSN)",
    short_name="MCSN",
    plain_language_summary=(
        "A County planning table, not a service — service providers meeting to coordinate children's "
        "services across Middlesex County. There is nothing here for a family to apply to. The one "
        "family-facing fact is that membership is open: \"The Network will consist of any organization, "
        "agency or individual with a mandate and/or interest in the provision of service and/or the "
        "well-being of children and their families residing in Middlesex County\" — so a parent "
        "advocate could in principle sit at a service-system planning table. Contact through the "
        "County: 519-434-7321."),
    resource_type="community_hub", jurisdiction="local_on", geography_type="custom",
    serves_municipalities=EIGHT,
    service_system_region="County of Middlesex",
    administers_programs="",
    address="County of Middlesex, 399 Ridout Street North, London, ON N6A 2P1",
    phone="519-434-7321 (Director of Human Services ext. 2260; Early Years Project Manager 519-245-8237 ext. 4023)",
    overview_url="https://www.middlesex.ca/departments/social-services/middlesex-childrens-services-network",
    intake_url="",
    contact_url="https://www.middlesex.ca/departments/social-services/middlesex-childrens-services-network",
    last_verified_date=V, confidence="medium",
    notes=(
        "L212, SHIP-THIN and honestly labelled: ROUTING KNOWLEDGE, NOT A BENEFIT. Verbatim: \"The "
        "Middlesex Children's Services Network was established to create a coordinated forum for "
        "children's services across Middlesex County. Its purpose is to bring service providers "
        "together to work collaboratively and in an integrated way to better support children and "
        "families.\" "
        "⭐ MEMBERSHIP IS OPEN and it is the only family-facing fact on the row: \"Membership: The "
        "Network will consist of any organization, agency or individual with a mandate and/or interest "
        "in the provision of service and/or the well-being of children and their families residing in "
        "Middlesex County.\" "
        "MISSION AND OBJECTIVES, verbatim: \"Mission: Strategic Planning, Networking, Collaboration, "
        "and Knowledge Mobilization within an Inter-professional Community of Practice. Vision: "
        "Middlesex County; where children and families reach their full potential within their own "
        "unique, rural community. Objectives: Strategically review, update and implement the current "
        "service system plan · Networking to understand local services… · Collaboration of local "
        "organizations within Middlesex County and region · Develop and or support professional "
        "learning opportunities · Identify and support addressing any emerging issues within Middlesex "
        "County.\" "
        "⭐⭐ A STRUCTURAL FINDING FROM THIS PAGE'S NAVIGATION THAT IS BIGGER THAN THE ROW, and it is "
        "flagged for the orchestrator: the County's Human Services → Children's Services menu lists, "
        "live, \"Child Care Service Plan · Middlesex and London Child Care Waitlist (OneHSN) · Child "
        "Care Centres · CHILDCARE FEE SUBSIDY PROGRAM · Canada-Wide Early Years and Child Care Program "
        "· Fanshawe College Bursary – Early Childhood Education Program.\" That is DIRECT EVIDENCE "
        "that the County of Middlesex delivers child-care fee subsidy ITSELF — the second half of the "
        "two-body answer the London addendum names — and it is NOT in this batch. Authorable from "
        "middlesex.ca/departments/human-services/children-s-services. See london_batch2_EDITS.md. "
        "⚠ CATCHMENT: County of Middlesex — all eight — and NOT the City of London. The network's own "
        "scope is \"children's services across Middlesex County\" and membership is open to anyone "
        "serving \"children and their families residing in Middlesex County\". A London family: NO; "
        "London has its own children's services planning structures. "
        "Named contacts, ROT13-decoded from the County's obfuscated markup: Joe Winser, Director of "
        "Human Services (the contacts page says ACTING Director), 519-434-7321 ext. 2260, "
        "jwinser@middlesex.ca; Nadine Devin, Early Years Project Manager, 519-245-8237 ext. 4023, "
        "ndevin@middlesex.ca. Currency: Terms of Reference footer \"Updated March 2026\"."),
    service_system_role="",
)


# ═════════════════════════════════════════════════════════════════════════════
# WRITE-OUT
# ═════════════════════════════════════════════════════════════════════════════

def header(name):
    with (DATA / f"{name}.csv").open(encoding="utf-8") as fh:
        return next(csv.reader(fh))


def write(name, rows, key):
    cols = header(name)
    seen = set()
    for r in rows:
        bad = set(r) - set(cols)
        if bad:
            raise SystemExit(f"{name}: unknown columns on {r.get(key)!r}: {sorted(bad)}")
        if r[key] in seen:
            raise SystemExit(f"{name}: duplicate id {r[key]!r}")
        seen.add(r[key])
    out = OUT / f"london_batch2_{name}.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="raise")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})
    return out, len(rows)


def check_crosswalk(rows, key):
    valid = {r["municipality"] for r in csv.DictReader((DATA / "geography_crosswalk.csv").open(encoding="utf-8"))}
    bad = []
    for r in rows:
        for m in (r.get("serves_municipalities") or "").split("|"):
            m = m.strip()
            if m and m not in valid:
                bad.append((r[key], m))
    return bad


def check_ids(rows, name, key):
    existing = {r[key] for r in csv.DictReader((DATA / f"{name}.csv").open(encoding="utf-8"))}
    return [r[key] for r in rows if r[key] in existing]


if __name__ == "__main__":
    for rows, name, key in ((PROGRAMS, "programs", "program_id"),
                            (RESOURCES, "local_resources", "resource_id")):
        clash = check_ids(rows, name, key)
        if clash:
            raise SystemExit(f"{name}: id already exists in data/: {clash}")
        bad = check_crosswalk(rows, key)
        if bad:
            raise SystemExit(f"{name}: serves_municipalities not in crosswalk: {bad}")
        path, n = write(name, rows, key)
        print(f"wrote {n:3d} rows -> {path}")

    # FK sanity: administers_programs must point at a real program (carried or new)
    known = {r["program_id"] for r in csv.DictReader((DATA / "programs.csv").open(encoding="utf-8"))}
    known |= {r["program_id"] for r in PROGRAMS}
    for r in RESOURCES:
        for p in (r.get("administers_programs") or "").split("|"):
            p = p.strip()
            if p and p not in known:
                print(f"  ⚠ dangling administers_programs on {r['resource_id']}: {p}")
    # gateway_program_id sanity
    for r in PROGRAMS:
        g = (r.get("gateway_program_id") or "").strip()
        if g and g not in known:
            print(f"  ⚠ dangling gateway_program_id on {r['program_id']}: {g}")
    print("\nCITY-ONLY / COUNTY-ONLY / BOTH (by serves_municipalities):")
    for rows, key in ((PROGRAMS, "program_id"), (RESOURCES, "resource_id")):
        city = county = both = other = 0
        for r in rows:
            s = {m for m in (r.get("serves_municipalities") or "").split("|") if m}
            if not s:
                other += 1
            elif s == {"London"}:
                city += 1
            elif "London" in s:
                both += 1
            else:
                county += 1
        print(f"  {key}: city-only {city} · county-only {county} · both {both} · no-locale {other}")
