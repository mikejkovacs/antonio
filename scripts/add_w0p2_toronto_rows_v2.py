#!/usr/bin/env python3
"""
add_w0p2_toronto_rows_v2.py — W0 Part 2's Toronto V2 batch: the PROVIDERS / ORGANISATIONS
cluster that add_w0p2_toronto_rows.py deliberately deferred ("verification was cut off by the
monthly spend limit; ships in the follow-on batch, not half-verified here").

Every row below is authored from notes/w0p2_pool/verify_toronto_V2.md and its evidence files
(_v2_partA1.md · _v2_partA2.md · _v2_partB2.md · _v2_partB3.md · _v2_partD.md · _v2_partE.md),
all verified live to the six-test bar on 2026-08-19. Nothing here was re-derived from the web.

⚠ GATE CONSEQUENCE. `prog_direct_funding` is a PROVINCIAL row, so it renders into CORE and turns
this batch's gate from a narrow area gate into a FULL one — the same consequence already logged
for the deferred prog_odsp_employment edit. Batch the two deploys (verify_toronto_V2.md §"Gate
consequence"); a prefix-changing deploy costs a cold rewrite each.

DELIBERATELY NOT AUTHORED (verify_toronto_V2.md §F):
  · MukiBaum Accessibility Centre — PHONE. Entity real (charity 846039683RR0001) and its
    no-formal-diagnosis-required policy would be unusually valuable, but its web presence has
    been gone since after 2024-11-14 and no 2025/2026 dated artifact exists. Test 6 fails;
    LOW does not ship. One call to 416-661-8222 settles it.
  · Common Ground Co-operative — PHONE. Eligibility data is HIGH quality and fully quoted, but
    the newest artifact of any kind is December 2023 and the last site post was Feb 2022.
  · Salvation Army Booth — REJECT (absorbed into Broadview Village; conjunctive mental-health
    AND homelessness gate). Carried as one line on loc_broadview_village instead.
  · Society of St. Vincent de Paul — REJECT. Real, but 18 permanent beds, no published
    eligibility/vacancy/intake route, and residents "ranging in age from 45 to 85 years".
  · Unison Health and Community Services — REJECT for the DS listing (no developmental stream
    published in 2026). Its Keele-Rogers legal clinic is flagged to the legal cluster.
  · New Leaf — REJECT for Toronto (York Region catchment). Handed to the York build as a
    designated French-language DS provider.
  · Goodwill Toronto — defunct Jan 2016, already filed.
  · SickKids caregiver parking passes · Herbie Fund · Disability Awards · CVITP — REJECT.

Run from project root:  python3 scripts/add_w0p2_toronto_rows_v2.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-19"

YORK = ("Vaughan|Markham|Richmond Hill|Newmarket|Aurora|King|East Gwillimbury|Georgina|"
        "Whitchurch-Stouffville")
SIMCOE = ("Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|"
          "Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|Oro-Medonte|"
          "Ramara|Severn")
HALTON = "Oakville|Burlington|Milton|Halton Hills"
PEEL = "Mississauga|Brampton|Caledon"


NEW_PROGRAMS = [
    {
        "program_id": "prog_direct_funding",
        "name": "Direct Funding Program (self-managed attendant services)",
        "short_name": "Direct Funding",
        "plain_language_summary": (
            "Direct Funding pays you to hire your own attendants instead of being assigned "
            "workers by an agency. Money comes to you every month and you become the employer — "
            "you recruit, hire, train, schedule and pay the people who help you with things like "
            "washing, dressing and getting out of bed, up to about 212 hours a month. To qualify "
            "you need to be 16 or older, live in Ontario, need attendant services because of a "
            "permanent physical disability, and be able to run it yourself: the application has "
            "to be written in your own words and you meet a selection panel in person. There is a "
            "province-wide waiting list and its length is not published — call and ask. Being the "
            "employer is real work: about 21% goes on top of wages for CPP, EI, vacation pay and "
            "WSIB, out of the same money."),
        "jurisdiction": "provincial_on", "serves_municipalities": "",
        "administering_tier": "",
        "administering_body": (
            "Ontario Ministry of Health — administered by the Centre for Independent Living in "
            "Toronto (CILT), Inc. with the Ontario Network of Independent Living Centres (ONILC)"),
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "⚠ THE TITLE TRAP, MEASURED AND CONFIRMED: despite the administering body being a "
            "Centre for INDEPENDENT LIVING, this program does NOT serve applicants whose "
            "disability is developmental or intellectual only. Eligibility (verbatim, "
            "dfontario.ca — the applicant must meet ALL): 'you are age 16 or over' · 'you are a "
            "resident of Ontario' · 'you require attendant services due to a permanent physical "
            "disability' · 'you are able to complete the written application on your own "
            "initiative and in your own words' · 'you are able to meet with a Selection Panel to "
            "discuss your needs and determine your eligibility' · 'you are able to schedule "
            "attendants' · 'you are able to hire (and fire, if necessary), train and supervise "
            "one or more attendant workers' · 'you are able to meet all the legal requirements "
            "associated with being an employer' · 'you are capable of managing and accounting for "
            "your funding, according to DF program guidelines'. SELF-DIRECTION IS A HARD GATE: a "
            "person who cannot direct their own care is not eligible, and a substitute "
            "decision-maker cannot self-manage on their behalf. Say this to a caregiver BEFORE "
            "they invest weeks in an application. From the Application Guide (not on the landing "
            "page — do not cite the landing page for these): a valid Ontario Health Card is "
            "required; assistance must be needed in at least two categories with at least one "
            "from basic personal care (turning in bed, washing, dressing, toileting); and needs "
            "must have 'been stable over a period of at least one year'."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "No dollar figure is published — the amount follows the assessed hours. Maximum hours "
            "verbatim: 'The maximum amount of attendant service allowed for any one individual is "
            "an average of 7 hours per day. When averaged over a year, the maximum is 212.2 hours "
            "per month.' Paid as monthly funds to the participant, who self-manages and is the "
            "employer of record. THE HEADLINE FIGURE IS NOT ALL WAGES: the participant must pay "
            "Mandatory Employment Related Costs at 21% of total employee earnings — CPP, EI, "
            "vacation pay, public holidays and WSIB — out of the same funding. Funding is "
            "portable throughout Ontario. For contrast, PACE's agency attendant outreach caps at "
            "'up to 21 hours of personal support/week maximum' — a very different level of "
            "service from ~212 hours a month."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.dfontario.ca/",
        "amount_url": "https://www.dfontario.ca/",
        "eligibility_url": "https://www.dfontario.ca/",
        "apply_url": "https://www.dfontario.ca/",
        "contact_url": "https://www.dfontario.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "ROUTE: a written self-assessment application completed BY THE APPLICANT in their own "
            "words, then an eligibility interview with a Selection Panel at which the applicant "
            "demonstrates self-management capability. The published apply path is "
            "www.dfontario.ca/application (named on the site; the parent is what is stored here "
            "because the parent is what was loaded 200 on 2026-08-19). WAITLIST, verbatim: "
            "'Complete applications will be added to the province-wide waiting list.' The list is "
            "PROVINCE-WIDE, not local, and NEITHER THE SITE NOR THE GUIDE PUBLISHES A CURRENT WAIT "
            "LENGTH — do not invent one; the wait is real and unpublished. → phone ledger "
            "(416-599-2458 ext. 227). CONTACT: CILT, 365 Bloor Street East, Suite 902, Toronto ON "
            "M4W 3L4 · 416-599-2458 ext. 227 · toll-free 1-800-354-9950 · TDD 416-599-5077 · "
            "dfinfo@cilt.ca. RELATED DOOR, and a different one: attendant services delivered BY "
            "an agency in Toronto and York Region are applied for through ASAC at CILT "
            "(416-599-2458 ext. 225, asac.info@cilt.ca) — one application covers every attendant "
            "agency in both regions. Same gate: 16+, permanent physical disability, able to "
            "direct own services, valid OHIP card. SOURCE VINTAGE ⚠: the Application Guide is "
            "posted at a 'march_2025' filename but its own masthead reads 'May 2023 (8th "
            "edition)' — re-pull at refresh and check for a newer edition. CURRENCY: Toronto "
            "Central Healthline record 186326 'Last Updated: July 27, 2026'. FETCHABILITY ⚠: "
            "cilt.ca itself defeats curl, WebFetch AND r.jina.ai (Cloudflare 403) — never record "
            "it as dead; verify via dfontario.ca + Toronto Central Healthline, or grant a browser "
            "extension cilt.ca. Confirmed absent from Layer 1 before authoring: every 'attendant' "
            "hit in programs.csv was a transit support-person/attendant card or the CRA "
            "attendant-care METC, and every 'self-managed' hit was SSAH/Passport fund "
            "administration."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_rmhc_toronto",
        "name": "Ronald McDonald House Toronto (family accommodation)",
        "short_name": "Ronald McDonald House Toronto",
        "plain_language_summary": (
            "If your child is being treated at SickKids or another qualifying Toronto hospital "
            "and you live more than 55 km away, you can stay in a private family bedroom steps "
            "from the hospital for $15 a night. You cannot refer yourself — a hospital social "
            "worker in Toronto has to send the referral, so ask them early, because rooms are "
            "wait-listed and there is no guarantee of one on the day you arrive. Every adult "
            "guest also has to pass a criminal background check, which takes time to arrange. "
            "Laundry, food from the pantry and an on-site school are included."),
        "jurisdiction": "provincial_on", "serves_municipalities": "",
        "administering_tier": "",
        "administering_body": "Ronald McDonald House Charities Toronto (charity 11885 2631 RR0001)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "18", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "The gate is the child's illness and the family's DISTANCE, not a diagnosis category. "
            "Verbatim from the admission-requirements page — families who stay at the House: "
            "'Live a minimum distance of 55 km away from the House / Are parents/legal guardians "
            "of a child, 18 years of age or younger, receiving medical treatment for a "
            "life-threatening or serious illness at SickKids or another qualifying hospital / "
            "Have a referral from a hospital social worker in Toronto, and complete an "
            "application form.' ⚠ THE 55 KM RULE IS AN EXCLUSION AND IT IS EASY TO READ "
            "BACKWARDS: a Toronto family can never qualify. This is a row for an out-of-town "
            "Ontario family travelling INTO Toronto for care — which is why it is authored at the "
            "provincial tier and not as a Toronto local row. No income test is published. "
            "'Another qualifying hospital' is never enumerated publicly; the list is held by "
            "Family Services, 416-977-0458."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "$15 a night per family, verbatim: 'While the actual cost to Ronald McDonald House "
            "Toronto to accommodate one family is $183 per night, donations mean families are "
            "asked to contribute just $15 a night. A family is defined as up to two adults and "
            "their children.' (The admission-requirements page states the internal cost as $288 a "
            "night — the two RMHC pages disagree on the internal figure; $15 is consistent across "
            "both and is the only number worth serving.) Also free: laundry machines and "
            "detergent, pantry and common-fridge food, business centre, on-site school. 81 "
            "bedrooms."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://ronaldmcdonaldhousetoronto.ca/",
        "amount_url": "https://ronaldmcdonaldhousetoronto.ca/staying-with-us/",
        "eligibility_url": "https://ronaldmcdonaldhousetoronto.ca/our-house/admission-requirements/",
        "apply_url": "https://ronaldmcdonaldhousetoronto.ca/our-house/admission-requirements/",
        "contact_url": "https://ronaldmcdonaldhousetoronto.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "HOW IT ACTUALLY WORKS, in order: (1) call Family Services 416-977-0458 with "
            "qualifying questions; (2) ask the Toronto hospital social worker to submit the "
            "referral — FAMILIES CANNOT SELF-REFER; (3) RMHC emails links for a CRIMINAL "
            "BACKGROUND CHECK, required of every adult guest; (4) wait-list confirmation by "
            "email. No deadline; rolling wait list — 'Families are added to the wait list the day "
            "they require a room. We are happy to accept post-dated referrals and applications.' "
            "No guarantee of a room on arrival: the admission page tells families to hold a "
            "backup hotel booking and ask for a 'discounted hospital rate'. If a surgery date "
            "moves, the social worker must resend the referral or call. CONTACT: 240 McCaul "
            "Street, Toronto ON M5T 1W5 · 416-977-0458 · fax 416-977-8807 · "
            "info@ronaldmcdonaldhousetoronto.ca. ⚠ DOMAIN MOVED: rmhctoronto.ca 301s to "
            "ronaldmcdonaldhousetoronto.ca, and the old /programs/ronald-mcdonald-house/ path "
            "404s — store the new domain only. NOT affiliated with SickKids (their own FAQ: 'We "
            "are not formally affiliated with SickKids, but most of the families in the House "
            "have children being treated at SickKids, as well as a few other qualifying Toronto "
            "hospitals.'). RMHC Family Rooms INSIDE SickKids (Atrium 4th floor, Patient Support "
            "Centre 5th floor) are a free daytime space with sleep pods — a service, not this "
            "program, and not a benefit row. CURRENCY: 2025 Annual Report published (unbroken "
            "2015-16 → 2025 series); 2026 Charity Golf Classic event page live. RMHC Canada runs "
            "Houses in Hamilton, London, Ottawa, Kingston, Windsor, Sudbury and Barrie too — this "
            "row is the Toronto House; the others are not modelled."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]


NEW_RESOURCES = [
    # ───────────────────────── attendant services / physical disability ─────────────────────────
    {
        "resource_id": "loc_cilt",
        "name": "Centre for Independent Living in Toronto (CILT)",
        "short_name": "CILT",
        "plain_language_summary": (
            "CILT is where you apply for attendant care in Toronto and York Region. Its Attendant "
            "Service Application Centre (ASAC) is the single front door — one application covers "
            "every attendant-service agency in both regions, so you do not apply to each agency "
            "separately, and CILT keeps the shared waiting list. CILT also runs Direct Funding, "
            "the Ontario program that pays you to hire your own attendants. Read the gate before "
            "you invest time: attendant services here are for people 16 and older with a "
            "permanent physical disability who can direct their own care and have an OHIP card. "
            "Despite the words 'Independent Living' in the name, this is not the route for "
            "someone whose disability is only developmental."),
        "resource_type": "program_administrator",
        "jurisdiction": "local_on", "geography_type": "custom",
        "serves_municipalities": "Toronto|" + YORK,
        "service_system_region": "ASAC: Toronto and York Region · Direct Funding: province-wide",
        "administers_programs": "prog_direct_funding",
        "parent_org": "",
        "address": "365 Bloor Street East, Suite 902, Toronto, ON M4W 3L4",
        "phone": "416-599-2458",
        "overview_url": "https://www.dfontario.ca/",
        "intake_url": "https://www.torontocentralhealthline.ca/displayservice.aspx?id=166582",
        "contact_url": "https://www.dfontario.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ FETCHABILITY, DO NOT RE-DERIVE: cilt.ca defeats curl, WebFetch AND r.jina.ai "
            "(Cloudflare 403 on the root and on every child path, confirmed three ways "
            "2026-08-19). It is bot-blocking, NOT a dead site — the org's own dfontario.ca "
            "sub-brand returns 200 and two health-system registries refreshed its records in July "
            "2026. NEVER record cilt.ca as dead; verify via dfontario.ca + Toronto Central "
            "Healthline, or grant a browser extension cilt.ca. That is why the stored URLs are "
            "dfontario.ca and the healthline records, not the org's own domain. THE TITLE TRAP, "
            "confirmed from three independent quotes: Direct Funding — 'you require attendant "
            "services due to a permanent physical disability'; ASAC (healthline 166582) — "
            "'Centralized point of access for individuals with physical disabilities to apply for "
            "the following attendant services offered by all attendant service providers in "
            "Toronto and York Region', eligibility persons '16 years and older' with 'permanent "
            "physical disabilities' who 'require ongoing personal support services' and are 'able "
            "to direct their own services', with a valid OHIP card; PACE — applicants must 'Be at "
            "least 16 years of age or older' and the completed application 'is sent directly to "
            "the Attendant Service Application Centre (ASAC) at the Centre for Independent Living "
            "in Toronto (CILT)'. So the 0-15 band is NOT served, and an adult whose disability is "
            "only developmental is not served by this stream. HONEST LIMIT: CILT's non-attendant "
            "programs (Peer Support ext. 291, Independent Living Skills Training, the Parenting "
            "With a Disability Network, service navigation) publish NO ELIGIBILITY PROSE in "
            "either direction — the physical-disability gate is proven for Direct Funding and "
            "ASAC only; do not extend it, and do not open it. CONTACTS: main 416-599-2458 · "
            "toll-free 1-800-354-9950 · TDD 416-599-5077 · fax 416-599-3555 · cilt@cilt.ca · "
            "ASAC ext. 225 asac.info@cilt.ca · Direct Funding ext. 227 dfinfo@cilt.ca. Registered "
            "charity 10689 7861 RR0001, formed 1984. CURRENCY: healthline ASAC record updated "
            "2026-07-21, Direct Funding record 2026-07-27; CILT Awards 2026 open with a "
            "2026-09-01 deadline. CATCHMENT CONFLICT resolved honestly: the healthline "
            "Direct-Funding record's local field says 'Toronto (Old Toronto)', which contradicts "
            "the program's own province-wide prose — trust dfontario.ca. This row carries "
            "Toronto + York because that is ASAC's quoted two-region catchment; Direct Funding's "
            "province-wide reach travels on prog_direct_funding, which renders for everyone."),
    },
    {
        "resource_id": "loc_pace_independent_living",
        "name": "PACE Independent Living",
        "short_name": "PACE",
        "plain_language_summary": (
            "PACE provides attendant care for adults in Toronto with physical disabilities and "
            "neurological conditions — workers who come to your own home to help with personal "
            "care, up to about 21 hours a week, plus 24-hour on-site care in nine supportive "
            "housing buildings. You do not apply to PACE. Attendant-service applications for the "
            "whole city go through one place, the Attendant Service Application Centre at CILT "
            "(416-599-2458 ext. 225), and PACE is one of nine agencies that assess them together. "
            "PACE also runs day programs and support services for people living with an acquired "
            "brain injury. Its ABI housing, Edwards Manor in south Etobicoke, is a separate door: "
            "you apply through the Toronto Acquired Brain Injury Network, and the landlord sets a "
            "minimum age of 59, so it is not an option for a younger adult."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "970 Lawrence Ave. West, Suite 210, Toronto, ON M6A 3B6",
        "phone": "416-789-7806",
        "overview_url": "https://www.pace-il.ca/",
        "intake_url": "https://www.pace-il.ca/attendant-outreach",
        "contact_url": "https://www.pace-il.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ EDWARDS MANOR IS AGE 59+, AND THE FLOOR IS LOAD-BEARING. PACE's own ABI "
            "supportive-housing page, verbatim eligibility: '59 years of age or older' · "
            "'mild/moderate acquired brain injury' (medical documentation of the diagnosis "
            "required) · 'Able to work on long-terms goals and make a commitment to the program' "
            "[sic] · 'Do not present a harm to themselves or others' · 'Able to interact safely "
            "when out in the community'. Corroborated by centralhealthline record 133935: "
            "'Minimum age requirement 59 years and older, living with the effects of an acquired "
            "brain injury'. The 59 floor is imposed by the LANDLORD, Toronto Community Housing, "
            "not by PACE's clinical model — so it overlaps our 0-65 population only in the narrow "
            "59-65 band. A row that says 'PACE has ABI supportive housing' without the 59+ gate "
            "sends a 40-year-old with a brain injury to a door that will turn them away. Edwards "
            "Manor: 340 Royal York Rd, Toronto ON M8Y 2P9 · Program Manager Ghazala Mirza "
            "416-789-7806 ext. 314, gmirza@pace-il.ca · front door = TORONTO ACQUIRED BRAIN "
            "INJURY NETWORK community referral form (the person, a caregiver or a professional "
            "may all apply). PACE's OTHER ABI services (ABI Day Programs, ABI Support Services, "
            "Community Support Services for ABI) carry NO published age floor and are the "
            "realistic answer for a younger adult — but NO ELIGIBILITY PROSE IS PUBLISHED for "
            "them, so that is an inference, not a finding → phone ledger (416-789-7806). "
            "ATTENDANT OUTREACH, quoted: for 'individuals who live in the city of Toronto', 'Be "
            "at least 16 years of age or older', able to direct their own services; cap verbatim "
            "'Approved applicants are eligible to receive up to 21 hours of personal "
            "support/week maximum unless PACE approval has been given'. Compare Direct Funding's "
            "~212 hours a month — a very different level of service, and worth contrasting for a "
            "family. TWO DIFFERENT NINES, resolved: 'PACE is one of nine service providers that "
            "work together to assess applicants' (other agencies) AND PACE lists nine of its own "
            "supportive-housing sites — Bathurst/Prince Charles, Broadway, Caboto Terrace, Henry "
            "Lane, The Joanne Wilson Program, Windward Cooperative, Yonge Street, Edwards Manor, "
            "plus 12 Broadway Ave, 8/10 Broadway Ave, 140 The Esplanade, 25 and 49 Henry Lane "
            "Terrace on the healthline record. Age and diagnosis eligibility for the non-Edwards "
            "sites is NOT PUBLISHED. Agency prose: 'adults with physical disabilities and "
            "neurological conditions' — PACE is not a children's service. Charitable registration "
            "not published — gap. CORRECTED PATH: /attendant-services 404s; the live path is "
            "/attendant-outreach. CURRENCY: multiple August 2026 events published on pace-il.ca's "
            "own home page (Train Your Brain, Laughter Healing Circle, Cooking, Breakfast Outing, "
            "Let's Learn); healthline records updated 2026-04-24."),
    },
    {
        "resource_id": "loc_canadian_helen_keller_centre",
        "name": "Canadian Helen Keller Centre",
        "short_name": "CHKC",
        "plain_language_summary": (
            "The Canadian Helen Keller Centre supports people who are deafblind. Its intervenors "
            "act as your eyes and ears — they go with you to appointments, to the bank, to the "
            "grocery store, and help you communicate — and they serve people right across "
            "Ontario, not only in Toronto. The Centre also runs a 16-apartment barrier-free "
            "building on Willowdale Avenue where deafblind tenants live on their own with "
            "intervenors on site around the clock, and a second, much larger building at 150 "
            "Eighth Street is being built now. Ask about the waiting list for either. A Consumer "
            "Support Specialist can also help you apply for things like ODSP and the Assistive "
            "Devices Program."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "101-422 Willowdale Ave., Toronto, ON M2N 5B1",
        "phone": "416-730-9501",
        "overview_url": "https://www.chkc.org/",
        "intake_url": "https://www.chkc.org/intervenors/",
        "contact_url": "https://www.chkc.org/contact/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "CATCHMENT SPLITS BY SERVICE, and it matters: intervenor services are PROVINCE-WIDE "
            "— 'CHKC provides intervenor services to both tenants and consumers who live "
            "throughout Ontario', corroborated by '18 outreach clients who live independently or "
            "with family and friends somewhere in Ontario' and 'All Programs and Services are "
            "funded by the Ministry of Children, Community and Social Services for Ontario "
            "Residents'. The two housing buildings are Toronto-specific (Willowdale and New "
            "Toronto). A family OUTSIDE Toronto can still get the outreach service; this row is "
            "filed in Toronto because that is where the buildings and the office are. SERVICE "
            "PROSE, verbatim: 'An intervenor is professionally trained to provide auditory and "
            "visual information to persons who are deafblind' — an intervenor 'acts as the eyes "
            "and ears of a person who is deafblind' and joins them 'on doctor, dental and banking "
            "appointments as well as grocery shopping or a coffee on a park bench.' Up to 24 "
            "hours of intervenor service; hours vary by individual need. ⚠ NO ELIGIBILITY PROSE "
            "PUBLISHED: CHKC publishes no age requirement and no formal definition of "
            "deafblindness on any page loaded 2026-08-19. Do not assert an age gate that is not "
            "published → phone ledger (416-730-9501). ⚠ THE 56-UNIT BUILDING IS NOT OPEN AND THE "
            "DATES CONFLICT: it is at 150 EIGHTH STREET in New Toronto / Etobicoke-Lakeshore — "
            "NOT at Willowdale — and chkc.org/housing says '56 unit affordable and accessible "
            "housing complex due to open in Spring 2026' while 150eighthstreet.ca says "
            "'COMPLETION DATE: SUMMER 2026'. Both dates have passed or are passing and neither "
            "page has been updated to say 'open'. Do NOT ship an opening date; say a second, "
            "larger building is being built at 150 Eighth Street and to ask about the waiting "
            "list. A third address exists: the Training Centre at 210 Empress Avenue, which the "
            "site says relocates into 150 Eighth Street on completion. Housing waiting-list "
            "contacts, verbatim: cgregorio@chkc.org or lmorales@chkc.org. Toll-free "
            "1-877-748-6964 · info@chkc.org. No TTY is published — notable for a deafblind-serving "
            "agency, but that is what the page says. Charity 86423 9082 RR0001; 150 Eighth Street "
            "is a partnership with the City of Toronto and CMHC; programs funded by MCCSS. THE "
            "'© 2019' FOOTER IS A FALSE STALENESS SIGNAL — content carries 2026 dates; do not "
            "downgrade on a footer year (same pattern logged for SurexCARE's '© 2024'). "
            "CORRECTED PATHS: /intervenor-services/ and /contact-us/ both 404 — use /intervenors/ "
            "and /contact/. External intake site accessintervenorservices.com referenced by CHKC "
            "as the apply route but NOT loaded — flagged, not stored. Confidence capped at medium "
            "by the absent eligibility prose and the stale opening date."),
    },

    # ───────────────────────── developmental services: day / residential ─────────────────────────
    {
        "resource_id": "loc_cota",
        "name": "Cota",
        "short_name": "Cota",
        "plain_language_summary": (
            "Cota supports Toronto adults living with mental health challenges, a brain injury, "
            "or a developmental disability — case management, day programs and supportive "
            "housing. Most of it is reached through Developmental Services Ontario or the Toronto "
            "ABI Network rather than by calling Cota directly, with one exception worth knowing: "
            "the Dual Diagnosis Case Management team takes self-referrals from age 16."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "",
        "phone": "416-785-9230",
        "overview_url": "https://cotainspires.ca/",
        "intake_url": "https://cotainspires.ca/developmental-services/",
        "contact_url": "https://cotainspires.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CATCHMENT IS PER-PROGRAM, not uniformly 'Toronto': Dual Diagnosis Case Management "
            "'City of Toronto' · APSW 'currently resides within the City of Toronto borders' · "
            "ABI Case Management Toronto AND SOUTH YORK REGION (the only stream reaching outside "
            "Toronto) · ABI Crisis and ABI Adult Day Service 'City of Toronto' · Modular Housing "
            "Support Mid-West Toronto and Southwest Scarborough. DS STREAMS, quoted: (1) Dual "
            "Diagnosis Case Management — 'adults (16+ years) living with a co-occurring "
            "developmental disability and a diagnosis of serious mental illness'; the 16+ floor "
            "is confirmed, not a transcription error, and this stream ACCEPTS SELF-REFERRALS — "
            "the only open front door in the DS arm. (2) APSW — 'adults with developmental "
            "disabilities who have lower support needs' living 'with a caregiver(s) 50+ years of "
            "age' who 'want to live more independently'; routed via DSO Toronto Region "
            "1-855-372-3858. (3) Specialized Care Program — 'The service does not accept external "
            "referrals': a CLOSED DOOR, carry it as one. (4) Supportive Housing / Dual "
            "Possibilities and Madison — dual diagnosis, 10 and 8 residents, via DSO. (5) Quality "
            "Assurance / Fee-for-Service Oversight — only four Toronto child welfare agencies may "
            "refer: another closed door. (6) Modular Housing Support 24/7 — 6 units at each of "
            "two sites reserved for residents with a developmental disability. ABI ARM, age band "
            "a hard 16-64: ABI Case Management requires 'between the ages of 16 and 64', 'Have a "
            "documented acquired brain injury and are experiencing long-term (>6 months) "
            "functional and/or psychosocial challenges', 'Have complex support needs (excluding "
            "degenerative conditions such as Korsakoff, dementia, or other degenerative "
            "conditions)', 'Are not in receipt of insurance funds', 'Do not currently have other "
            "case management services in place of a similar nature'. ⚠ TWO HIDDEN SCREEN-OUTS "
            "families discover late: an MVA settlement ('not in receipt of insurance funds') "
            "disqualifies you, and degenerative conditions are excluded. ABI referral: ABI Client "
            "Community Profile at abinetwork.ca or Toronto ABI Network 416-597-3057. ABI Adult "
            "Day Service 'adults 16-64 years of age'; ABI Supportive Housing (downtown, 20 "
            "residents, rent-geared-to-income) has NO ELIGIBILITY PROSE PUBLISHED. Charitable tax "
            "number 12196-9661-RR0001. ⚠ FETCHABILITY: cotainspires.ca returns 406 to plain curl "
            "(user-agent block) and 200 with a browser UA or via r.jina.ai — not dead, never was. "
            "GAPS: no street address or general email on the home page; FEES ARE NOT STATED FOR "
            "ANY COTA PROGRAM — do not assert 'free'. CURRENCY is the weakest part: newest dated "
            "items are November 2025 and June 2025 and the footer still reads 'COTA Health © "
            "2025'."),
    },
    {
        "resource_id": "loc_woodgreen",
        "name": "WoodGreen Community Services",
        "short_name": "WoodGreen",
        "plain_language_summary": (
            "WoodGreen is one of Toronto's biggest community agencies, and it runs free "
            "developmental-disability support for both children and adults in the city's east "
            "end. Adult services are reached only through Developmental Services Ontario, so "
            "start there — but the children's stream and the employment help you can approach "
            "directly. Both developmental streams are also delivered in French."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "815 Danforth Avenue, Suite 100, Toronto, ON M4J 1L2",
        "phone": "416-645-6000",
        "overview_url": "https://www.woodgreen.org/services/disability",
        "intake_url": "https://www.woodgreen.org/programs/services-for-adults-with-developmental-disabilities",
        "contact_url": "https://www.woodgreen.org/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "TWO DISABILITY STREAMS, quoted: Services for Adults with Developmental Disabilities "
            "— 'Adults 18+ with a developmental disability.' and 'Clients must be referred by "
            "Developmental Services Ontario.' Fees: 'Free'. Services for Children with "
            "Developmental Disabilities — 'Children under 18 with a developmental disability'. ⚑ "
            "THE CHILDREN'S STREAM IS A NON-DSO FRONT DOOR, since DSO only serves 18+ — that is "
            "the useful, non-obvious fact on this row. BOTH are delivered in French ('Services "
            "pour les Adultes ayant d'une Déficience Intellectuelle', 'Offert aux adultes de plus "
            "de 18 ans'; 'Offert aux enfants de moins de 18 ans ayant une déficience "
            "intellectuelle') — genuinely useful for a francophone Toronto family. Disability "
            "services direct line 416-578-1952. Other disability-relevant streams: Meals on "
            "Wheels — 'Seniors ages 55+ and adults living with disabilities who are unable to "
            "prepare nutritious meals'; Wellesley Central Residences — 'Seniors ages 59+ and "
            "people living with HIV/AIDS' (mostly outside our 0-65 band on the seniors limb; the "
            "HIV/AIDS limb states no age floor). ⚠ REAL GAP, stated plainly: NO CATCHMENT IS "
            "PUBLISHED on the developmental-disability pages — no geographic boundary at all. "
            "WoodGreen is a Toronto agency historically rooted in the east end, head office 815 "
            "Danforth Ave; for adult services the effective gate is the DSO referral, not a "
            "WoodGreen catchment. Do not fabricate a boundary. Charitable registration 891038507 "
            "RR0001; on the DSO Toronto agency list (Family Support / Residential / Specialized "
            "Supports); registered in-house lobbying organization. Employment Ontario sites named "
            "in earlier evidence (1533 Victoria Park Ave, 219 Dufferin St, 2930 Lake Shore Blvd "
            "W) were NOT individually re-verified — carried here as unverified, not on the row's "
            "face. CURRENCY is the strongest in the batch: 2025-2026 Impact Report blog post "
            "published 2026-01-22 with hard figures (2,836 young people through the Youth "
            "Wellness Centre; 64,422 Meals on Wheels meals; 1,260 clients employed; '$22 million "
            "dollars in tax benefits secured for clients'; 1,846 social housing units across 39 "
            "properties)."),
    },
    {
        "resource_id": "loc_jvs_toronto",
        "name": "JVS Toronto",
        "short_name": "JVS Toronto",
        "plain_language_summary": (
            "JVS Toronto helps people with disabilities find and keep work. Most of its "
            "disability employment services are free and government-funded, including streams for "
            "people on ODSP and a six-month project with a paid work placement for adults 18 to "
            "30 on the autism spectrum. One program is different: the year-long RiseAbility "
            "skills program is fee-paying and the fees published on its own pages are large — "
            "$10,000 to $25,000 — while another JVS page lists the same program as free. Ask "
            "about cost first, on 416-787-1151, before you plan around it."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "custom",
        "serves_municipalities": "Toronto|" + YORK,
        "service_system_region": "Toronto and York Region (RiseAbility); Ontario-wide by eligibility (EO/ODSP streams)",
        "administers_programs": "",
        "parent_org": "",
        "address": "Al Green Resource Centre, Toronto, ON",
        "phone": "416-787-1151",
        "overview_url": "https://www.jvstoronto.org/find-a-job/disability-employment-services/",
        "intake_url": "https://www.jvstoronto.org/riseability/",
        "contact_url": "https://www.jvstoronto.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ DO NOT SHIP A FEE STATEMENT FOR RISEABILITY — JVS publishes two contradictory "
            "claims on pages that are simultaneously live (both loaded 2026-08-19). The "
            "RiseAbility pages publish 'Package 1 (Full-Time): Fees: $25,000' · 'Package 2 "
            "(Part-Time): Fees: $17,500' · 'Package 3 (Part-Time): Fees: $10,000' with 'A deposit "
            "of first and last months' fees will be required to secure the package of your "
            "choice. Monthly payment options are available for the remainder of the fee.' The "
            "Disability Employment & Inclusion Programs page lists RiseAbility with 'Cost: Free'. "
            "→ phone ledger, 416-787-1151: which is current, is there a subsidy or sliding scale, "
            "and does 'Cost: Free' refer to a differently funded cohort? Publishing 'free' would "
            "harm a family that then commits; publishing '$25,000' would wrongly scare off a "
            "family who qualifies for a funded seat. FOR SCALE: Ontario Passport runs on the "
            "order of ~$5,500/year for most recipients — roughly a fifth to a half of the "
            "CHEAPEST package. Never imply Passport pays for RiseAbility. RISEABILITY "
            "ELIGIBILITY, quoted: '18 years of age or older' · 'Diagnosed with developmental "
            "disabilities' · 'Able to commute to and from the program site' — that third one is "
            "the hidden screen-out, excluding a young adult who cannot travel independently "
            "before anything else is assessed; plus able to use supervised transportation for "
            "community outings. Structure: 1-year in-person, quarterly intake January / April / "
            "July / October, Full-Time 5 days/wk or Part-Time 3 days (Mon/Tue/Fri) or 2 days "
            "(Wed/Thu), 9:30-15:30. THE FREE, PUBLICLY FUNDED STREAMS — show these first: Get "
            "Ready To Work ('Identify as having a disability. Not in school and not working "
            "full-time. Ontario resident, eligible to work in Canada. Actively looking for work.' "
            "· Free) · Specialized Employment Services ODSP ('Receiving ODSP supports… Open to "
            "individuals of legal working age.' · Free) · ASD Job Readiness Project ('Age 18 to "
            "30, who have been diagnosed on the Autism Spectrum, including Asperger's, and are "
            "struggling to find or maintain employment.' · Free, INCLUDES A PAID WORK PLACEMENT, "
            "6 months) · Al Green Resource Centre ('Individuals with learning or developmental "
            "disabilities. These programs require a referral from Developmental Services "
            "Ontario.') · Developing Work Connections ('Individuals 18 and older, with "
            "developmental disabilities.') · Youth: Community Choices for Success ('Individuals "
            "aged 18 to 29 with Dual Diagnosis'). A family told only about RiseAbility is being "
            "shown the expensive door first. SCOPE RULING: legal name Jewish Vocational Service "
            "of Metropolitan Toronto, charity 107535015RR0001, mixed public funding (Employment "
            "Ontario, ESDC, ODSP Employment Supports) — the fee-for-service stream sits inside a "
            "charity, so the 'private fee-only businesses are out' rule does not bite. "
            "intake@jvstoronto.org. Free streams' catchment is 'must be resident of Ontario and "
            "eligible to work in Canada' — province-wide by eligibility, not Toronto-bounded; "
            "RiseAbility's is Toronto and York Region, which is why this row carries both areas. "
            "Dead path: /service-category/people-with-disabilities/ 404s. CURRENCY is EXTERNAL — "
            "a federal open.canada.ca grants record under 2025-2026 Q2, ODEN membership, live "
            "quarterly intake calendar; no 2025/2026 dated item on jvstoronto.org itself."),
    },
    {
        "resource_id": "loc_saaac",
        "name": "SAAAC Autism Centre",
        "short_name": "SAAAC",
        "plain_language_summary": (
            "SAAAC is a Scarborough autism centre offering therapy, family support, art, camps "
            "and adult day programs. Despite its origins serving South Asian families it is open "
            "to everyone — say that out loud, because the name puts families off. Its caregiver "
            "counselling program, SAAAC CARES, is free, runs across Ontario, and the only "
            "requirement is that your child has an autism diagnosis."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "705 Progress Ave, Unit 63, Scarborough, ON M1H 2X1",
        "phone": "416-289-0100",
        "overview_url": "https://saaac.org/programs/",
        "intake_url": "https://saaac.org/program/saaac-cares/",
        "contact_url": "https://saaac.org/contact-us/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚑ THE TITLE TRAP SETTLES IN THE INCLUSIVE DIRECTION — the name reads as a South "
            "Asian community gate and it is not one. Verbatim mission: 'Making autism services "
            "equitable for all Canadians.' The org 'began providing services to diverse newcomer "
            "communities' and then 'modified our mission to help make autism services equitable "
            "for ALL Canadians'; the vision says 'culturally responsive' — not culturally "
            "restricted. A non-South-Asian family IS eligible. Say so explicitly in any answer. "
            "SAAAC CARES, the strongest finding: eligibility verbatim 'Have a child diagnosed "
            "with Autism Spectrum Disorder (ASD).' — that is the whole gate: no income test, no "
            "caregiver-diagnosis test, no municipal boundary. Cost verbatim 'No cost' — 'This "
            "program is generously supported by the Ministry of Children, Community, and Social "
            "Services.' It is an 8-week peer-facilitated group counselling program FOR CAREGIVERS, "
            "'serves over 200 families annually', 'offers multilingual access', and operates "
            "ACROSS ONTARIO ('Operating across Ontario with partners like SAAAC Autism Centre and "
            "Autism Ontario') — so a caregiver anywhere in the province can use it. Intake is "
            "two-step: register with SAAAC (intake form + speak to the Intake Team), then "
            "register for CARES separately. FREE (ministry-funded): SAAAC CARES, Urgent Response "
            "Services, Entry to School, OAP-funded services generally. Other programs: ABA, "
            "Speech-Language Therapy, Occupational Therapy, Case Management; Visual Arts "
            "(Children's 7-12, Youth 13-20, Adult 21+, Advanced); Camps & Recreation incl. "
            "Living'N'Learning Adult Day Program (21+). Catalogue age bands: Preschool 1.5-6 · "
            "Primary-Junior 7-12 · Teens 13-20 · Adults 21+ — all inside our 0-65 population. ⚠ "
            "HONEST GAP: the catalogue publishes NO ELIGIBILITY PROSE for the individual clinical "
            "programs and does not label each free or fee — route everything except CARES to "
            "intake rather than asserting a price ('Can't find what you are looking for? Please "
            "contact our Centre'). Second campus: Birchmount, 1870 Birchmount Road, Scarborough "
            "M1P 2J7. info@saaac.org · 'By Appointment Only' · 'Our team will aim to respond to "
            "your inquiry within 24-48 hours.' Charity 822333829RR0001; named Ontario Autism "
            "Program provider; Toronto Foundation grantee; Autism Ontario partner listing carries "
            "CARES. CURRENCY: '© SAAAC Autism Centre 2026' verified live; 2026 Walk-A-Thon raised "
            "over $143,000."),
    },
    {
        "resource_id": "loc_strides_toronto",
        "name": "Strides Toronto",
        "short_name": "Strides Toronto",
        "plain_language_summary": (
            "Strides Toronto runs autism and developmental services for children, youth and young "
            "adults in Toronto's east end and Scarborough — including some of the only respite "
            "left in the city. Alternate Saturdays, after-school, and cover for March break, "
            "summer and school closure days, at 184 Galloway Road. You do not need a referral: "
            "call 416-438-3697 and press 1 to book an intake appointment. Some services are free "
            "through the Ontario Autism Program; respite and after-school programs charge $50 to "
            "$90 a session, and it is worth knowing that before you call."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "100 Consilium Place, Suite 600, Toronto, ON M1H 3E3",
        "phone": "416-438-3697",
        "overview_url": "https://stridestoronto.ca/programs-services/autism-and-developmental-services/",
        "intake_url": "https://stridestorontoautismservices.ca/programs-services/",
        "contact_url": "https://stridestoronto.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚑ THE GALLOWAY SATURDAY RESPITE PROGRAM RUNS TO AGE 35, not 12-18 as earlier "
            "evidence had it. Verbatim: 'youth aged 12 to 18 and adults aged 18 to 35' · 'Must "
            "have an ASD diagnosis and/or developmental disability' · 'accessible relief services' "
            "that 'promote the development of both social and life skills' · Fee '$90.00 a "
            "session' · alternate Saturdays 10:00-16:00 · 184 Galloway Road · NO REFERRAL NEEDED "
            "— call 416-438-3697 option 1, book an intake appointment, complete paperwork with "
            "support available. For a Toronto family with a young adult past school age this is "
            "one of very few open doors. GALLOWAY SCHOOL BREAK PROGRAM (the March-break / summer "
            "/ closure-day cover): ages '12 - 18' · same diagnosis gate · 'service during school "
            "holidays, March Break, and an 8-week summer program' with 'community access, "
            "outings, physical activities, and skill development' · Fees '$50.00 a session/$250.00 "
            "a week' · 4:1 ratio · same self-referral intake. FULL CATALOGUE: OAP core clinical, "
            "fee-based — 1-to-1 Centre-Based ABA (0-18), Group ABA (0-18), ABA Behaviour "
            "Consultations (0-18). Ministry-funded OAP, free — Foundational Family Services "
            "(0-18), Caregiver Mediated Early Years Services (12-48 months), Entry to School "
            "(3-6), Urgent Response Services (0-18). Developmental services, fee-based — Galloway "
            "After School / GASP (12-18), AYCES After School (12-18, high-functioning autism), "
            "Galloway Saturday Respite (12-35), AYCES Saturday (12-18), Galloway School Break "
            "(12-18), AYCES School Break (12-18). Adult day program — AAIMS, Adults Achieving "
            "Independence through Motivation and Skill (18-35). Every band sits inside our 0-65 "
            "population. ⚠ THE DETAIL LIVES ON THE SECOND DOMAIN: stridestoronto.ca is vague by "
            "design ('Age eligibility vary by program', 'Fees vary by program'); the concrete "
            "ages, fees and intake are only on stridestorontoautismservices.ca. ⚠ FETCHABILITY, "
            "diagnosed precisely: stridestorontoautismservices.ca returns 200 and its certificate "
            "is VALID (CN=stridestorontoautismservices.ca, GoDaddy Secure Certificate Authority - "
            "G2), but the server SHIPS AN INCOMPLETE CHAIN — it omits the GoDaddy intermediate, "
            "producing 'unable to get local issuer certificate' in strict clients including "
            "WebFetch. Browsers and curl-on-macOS succeed. This is a PERSISTENT SERVER "
            "MISCONFIGURATION: our own freshness checker will keep flagging this host as broken "
            "and it is not. Fetch via r.jina.ai or a full-trust-store client. Both domains are "
            "live and both are carried. Charity 87040 9489 RR0001; formed by the merger of "
            "Aisling Discoveries + East Metro Youth Services; MCCSS-designated Lead Agency for "
            "Infant, Children and Youth Mental Health since 2015. contactus@stridestoronto.ca · "
            "fax 416-438-7424. (One independent source cites Suite #102 at the same 100 Consilium "
            "Place after a 2025 office move; the site says Suite 600 — use Suite 600 as "
            "published.) CURRENCY: Operational-Plan-2025-2026.pdf live at 200 plus a 2025 audited "
            "financial statement; the news page carries no 2025/2026 items. CONTEXT: Toronto has "
            "had no respite-matching registry since 2025-04-01, so published ages, fees and a "
            "no-referral intake are what a family actually gets."),
    },
    {
        "resource_id": "loc_bob_rumball_toronto",
        "name": "Bob Rumball Canadian Centre of Excellence for the Deaf — Toronto (North York) campus",
        "short_name": "Bob Rumball Toronto",
        "plain_language_summary": (
            "The main campus of Bob Rumball, on Bayview Avenue in North York. It supports Deaf, "
            "deafened and hard-of-hearing adults who also have a developmental disability or dual "
            "diagnosis — residential support, community participation, a day program, and respite "
            "and parent relief — all delivered in sign language rather than through an "
            "interpreter. Signing respite effectively does not exist anywhere else in the city. "
            "Adult residential support is arranged through Developmental Services Ontario; other "
            "streams you can contact directly. Two gates to know before you call: both adult "
            "streams are 18 to 65, and the community programs require the person to be receiving "
            "ODSP."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Bob Rumball Foundation for the Deaf",
        "address": "2395 Bayview Ave., North York, ON M2L 1A2",
        "phone": "416-449-9651",
        "overview_url": "https://bobrumball.org/adult-developmental-services/",
        "intake_url": "https://www.torontocentralhealthline.ca/displayservice.aspx?id=166505",
        "contact_url": "https://www.bobrumball.org/contact-us/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "⚑ SIBLING ROW: loc_bob_rumball_milton is the SAME ORGANISATION's Milton site, "
            "entered from the Halton build. THIS is the main campus and the one that runs the "
            "Adult Developmental Services stream. Reconcile the two before answering — a family "
            "in either area should be pointed at the right campus, not at whichever row their "
            "slice happens to hold. (The Toronto dossier's claim that 'no Deaf-serving org is "
            "carried at all' was false; one was, scoped to Milton.) ⚠ THE ORG'S OWN PAGE "
            "PUBLISHES NO ELIGIBILITY. bobrumball.org/adult-developmental-services/ describes "
            "services for 'Deaf, deafened and Hard of Hearing individuals who also have a "
            "developmental disability and/or dual diagnosis' and states the mission 'We provide "
            "care and opportunities in a communication-rich environment that enhances the quality "
            "of life of the Deaf community.' — but NO criteria, ages, catchment, funder, referral "
            "route or fees appear on the org's own site. The eligibility prose exists only in "
            "funder/directory records, both Last Updated 2025-12-16: Adult COMMUNITY Programs — "
            "'Deaf or hard of hearing adults 18-65 years with a developmental delay * must be "
            "receiving Ontario Disability Support Program (ODSP) benefit', area served 'Ontario', "
            "fees 'Vary per service', application 'Email, call, fax, or drop-in', direct line "
            "416-993-7008. Adult RESIDENTIAL Services — 'Deaf adults 18-65 years with "
            "developmental disabilities', area served 'Toronto', fees 'Vary per program', "
            "individuals must be deemed eligible and REGISTERED WITH DSO. ⚠ TWO HIDDEN GATES: (1) "
            "the ODSP-receipt requirement on Community Programs screens out a Deaf adult with a "
            "developmental disability who is not on ODSP — this is an income program acting as a "
            "service gate, and it now appears at THREE independent Toronto providers (Broadview "
            "Village, Participation House Toronto, Bob Rumball), so it is a pattern in Toronto "
            "adult DS, not a quirk of one agency; (2) the 18-65 ceiling, which lines up almost "
            "exactly with our population bound. Sub-programs: Residential Services · Community "
            "Participation Supports · Virtual and Day Program · RESPITE AND PARENT RELIEF. "
            "CATCHMENT BY STREAM: Adult Residential 'Toronto' (with services also in Milton); "
            "Adult Community Programs 'Ontario' — province-wide, so a family outside Toronto can "
            "use it. NOT TORONTO and not carried here: Deaf Long Term Care, 1 Royal Parkside "
            "Drive, Barrie; Deaf Camp, 236 Blackstone Crane Lake Rd, Parry Sound. CONTACT: TTY "
            "416-449-2728 (carrying the TTY number is not optional for this org) · fax "
            "416-449-8881 · reception Mon-Fri 08:30-17:30. Charity 892423740 RR0001; the charity "
            "is the Bob Rumball FOUNDATION for the Deaf while every directory record uses the "
            "campus name Canadian Centre of Excellence — a family will meet either. ⚠ DO NOT "
            "CITE: 211central.ca records 82475255 and 93014105 return HTTP 200 with a 'Resource "
            "Not Found' body — a soft 404; the torontocentralhealthline records (166505 "
            "residential, 166506 community) carry the same content and load properly. Seniors' "
            "Services is 59+ and partly outside our band; the fee-for-service ASL adult education "
            "stream is adult education, not a disability support, and is not carried. CURRENCY: "
            "ASL Adult Immersion Summer Camp 2026 (early-bird $975, deposit deadline 2026-07-13); "
            "EarlyON programming scheduled July-August 2026. Confidence medium: every eligibility "
            "fact rests on directory records rather than the org's own site."),
    },
    {
        "resource_id": "loc_surexcare",
        "name": "SurexCARE (formerly Surex Community Services)",
        "short_name": "SurexCARE",
        "plain_language_summary": (
            "SurexCARE runs eleven staffed group homes in Toronto's east end and Scarborough for "
            "adults with developmental disabilities, with support available around the clock. Its "
            "John Carbone Centre in Scarborough runs day programs — and those are open to people "
            "from the community, not only to residents of its homes, which is the part most "
            "families miss."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "40 Wynford Drive, Suite 311, North York, ON M3C 1J5",
        "phone": "416-469-4109",
        "overview_url": "https://www.surexcare.com/",
        "intake_url": "https://www.surexcare.com/programs/community-support-program/",
        "contact_url": "https://www.surexcare.com/contact/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚑ NAME CHANGE — SUREX DID NOT WIND UP. The 2026-08-18 pass saw surexcs.com serving a "
            "HugeDomains 'for sale' page and inferred the agency was defunct. Wrong: Surex "
            "rebranded to SurexCARE and moved domain; the squatter holds the ABANDONED domain. Do "
            "not store surexcs.com. A dead domain is evidence about a domain, not about an "
            "organisation. SERVICE PROSE, verbatim: 'We are a community-based non-profit "
            "organization providing support through housing and community supports programs to "
            "adults with developmental and intellectual disabilities. We promote social "
            "inclusion, active participation in our communities, offer choice, and facilitate "
            "independence for those we support.' Group Living: 'SurexCARE operates eleven adult "
            "group homes in the east end of Toronto and Scarborough with twenty-four hour seven "
            "days a week staffing.' Community Support: 'John Carbone Centre (JCC) is a vibrant "
            "hub fostering learning, growth and inclusion. We serve our group living clients and "
            "other individuals from the community.' ⚑ THAT LAST CLAUSE IS THE ACTIONABLE "
            "SENTENCE: the day program is NOT closed to its own residents — a family whose "
            "relative lives elsewhere can still ask about JCC. ⚠ HONEST GAPS: no numeric age "
            "band, no formal eligibility screen, no fee or funding statement and no published "
            "intake route. 'Adults' is the only age signal. Funded DS residential in Toronto "
            "routes through the DSO, but SurexCARE does not say so on its own pages — do not "
            "assert a DSO route we have not read. SECOND SITE: Community Supports Program, 2265 "
            "Midland Avenue, Unit 1, Scarborough ON M1P 4S2 · 416-299-0202 · fax 416-299-1980 · "
            "Mon-Fri 08:30-16:00. Head office fax 416-469-4184 · info@surexcare.com. ⚠ DO NOT "
            "STORE the child URL /programs/group-living-support-program/ — the nav links it but "
            "it 404s; the working path differs. CURRENCY: Yoast sitemap lastmod "
            "2026-08-11T19:43:07+00:00, eight days before verification; careers page live and "
            "actively recruiting. Counter-signal recorded honestly: the footer reads '© 2024 "
            "SurexCARE' — a stale footer against a fresh lastmod; the lastmod is the better "
            "evidence, and this is the same footer-vs-content pattern logged for Canadian Helen "
            "Keller Centre. Do not read a footer year as a currency signal in either direction."),
    },
    {
        "resource_id": "loc_participation_house_toronto",
        "name": "Participation House Toronto",
        "short_name": "Participation House Toronto",
        "plain_language_summary": (
            "Participation House Toronto runs staffed homes in Scarborough for adults 18 and over "
            "who live with both physical and developmental disabilities and need help around the "
            "clock — a combination very little else in Toronto serves. Places are limited and "
            "referrals go through Developmental Services Ontario, and you need to be receiving "
            "ODSP to qualify. The organisation has no website of its own; call 416-439-3226."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Participation House Toronto Parent Association (PHTPA)",
        "address": "1 Burnview Crescent, Toronto, ON M1H 1B4",
        "phone": "416-439-3226",
        "overview_url": "https://www.torontocentralhealthline.ca/displayservice.aspx?id=51148",
        "intake_url": "",
        "contact_url": "https://www.torontocentralhealthline.ca/displayservice.aspx?id=51148",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "⚑ THE 'DOMAIN DEAD' CALL WAS WRONG. participationhousetoronto.org is NXDOMAIN, but "
            "Wayback CDX returns ZERO captures for it, EVER — a domain a real organisation used "
            "for years leaves an archive trail, so that domain was never theirs. It was a guess. "
            "The legal name is PARTICIPATION HOUSE TORONTO PARENT ASSOCIATION (email domain "
            "phtpa.ca), a registered Canadian charity listed under that exact name on CanadaHelps "
            "and Charitable Impact. ⚠ DO NOT STORE participationhousetoronto.org, phtpa.ca, "
            "www.phtpa.ca or participationhousetoronto.ca — all DNS FAIL. THIS ORG HAS NO LIVE "
            "WEBSITE OF ITS OWN; its public presence is the Ontario Health atHome healthline "
            "records, which is why they are the stored URLs and why confidence is capped below "
            "high. SERVICE PROSE, verbatim: 'Designated supportive housing with 24-hour on-site "
            "personal care and support services to assist adults 18 years and over who have "
            "moderate to severe physical and developmental disabilities.' Catchment: 'Scarborough "
            "and surrounding areas.' ⚠ HIDDEN GATE — the same one Broadview Village and Bob "
            "Rumball have: eligibility requires the person to be 18+ AND IN RECEIPT OF ODSP. "
            "'Has a developmental disability' is not sufficient. Intake: 'Referrals are made "
            "through Developmental Services Ontario.' Fees vary by program. This is a DUAL "
            "physical+developmental provider, genuinely scarce in Toronto, and worth surfacing "
            "for exactly that reason. NAMED HOMES and records: Burnview Crescent (healthline "
            "51148/51149), Eaglewing Court (51151), Sheppard Avenue East. Second site: 11753 "
            "Sheppard Ave E, Scarborough ON M1B 5M3 · 416-282-9354. "
            "information@phtpa.ca. CURRENCY: the Ontario Health atHome healthline record is "
            "stamped 'Last Updated: January 14, 2026' — a third-party maintained record, the best "
            "available given there is no own-site. A call to 416-439-3226 would take this to high "
            "confidence; it is not required to ship."),
    },
    {
        "resource_id": "loc_aptus",
        "name": "Aptus Treatment Centre",
        "short_name": "Aptus",
        "plain_language_summary": (
            "Aptus supports children and adults with developmental disabilities and complex "
            "needs, including dual diagnosis, across Toronto and York Region — supported living "
            "homes, day programs and clinical services. Important right now: Aptus is in a legal "
            "strike, and as of its last update the school programs and the adult day program at "
            "Samor Road are closed. Supported living is still running. Call 416-633-5775 to check "
            "what is open before you plan around it."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "custom",
        "serves_municipalities": "Toronto|" + YORK,
        "service_system_region": "Toronto and York Region",
        "administers_programs": "",
        "parent_org": "",
        "address": "40 Samor Rd, Toronto, ON M6A 1J6",
        "phone": "416-633-5775",
        "overview_url": "https://aptustc.com/",
        "intake_url": "https://aptustc.com/contact-us",
        "contact_url": "https://aptustc.com/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ LIVE SERVICE-AVAILABILITY FACT, re-verified 2026-08-19 and UNCHANGED: 'Aptus is "
            "currently experiencing a legal strike involving employees represented by OPSEU "
            "following the expiry of the collective agreement in October 2022' (Labour Update, "
            "2026-06-04). Still stated as of today: SCHOOL PROGRAMS in Toronto and York Region "
            "remain CLOSED · the ADULT DAY PROGRAM at the Samor Road location remains CLOSED · "
            "supported living services continue operating with temporary staff deployed for "
            "continuity of care. A second update dated 2026-06-30 addresses picketing at "
            "residential homes. No update newer than 2026-06-30 was found, so the strike is ~2.5 "
            "months old and unresolved. Do not send a family to the Samor Rd adult day program or "
            "to the school programs today; tell them to call first. REFRESH TRIGGER: re-check the "
            "Labour Update page at the next pass — a resolution changes what is open. Catchment "
            "quote: 'Toronto and York Region'. Population: children and adults with developmental "
            "disabilities and complex needs / dual diagnosis. ⚠ GAP NOT CLOSED: NO EXPLICIT "
            "AGE-BAND PROSE IS PUBLISHED anywhere on the site. Programs named live: Supported "
            "Living Homes, Re-Imagined Day Program, Community-Based Activity, Clinical Services, "
            "ECPP, Sensory Workout, and French-language Jardin d'apprentissage / Entraînement "
            "sensoriel. OTHER SITES: Children's Day Program, 111 Anthony Rd, Toronto M3K 1B7 · "
            "416-633-3971; York Region, 301 Roney Ave, Richmond Hill. Est. 1979; MCCSS-funded; on "
            "the DSO Toronto Region agency list. CURRENCY: sitemap.website.xml gives every page a "
            "lastmod of 2026-08-06."),
    },
    {
        "resource_id": "loc_core_toronto",
        "name": "CORE Toronto",
        "short_name": "CORE Toronto",
        "plain_language_summary": (
            "CORE runs a day program in west-end Toronto for adults 18 and over who have a "
            "developmental disability or a dual diagnosis. There are two ways in and they are "
            "different doors: for government-funded support the application goes through "
            "Developmental Services Ontario – Toronto Region, but if you have Passport funding or "
            "are paying privately you can contact CORE directly at intake@core-toronto.ca or "
            "416-340-7929. Service is available in French."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "41 Alma Ave, 2nd Floor, Toronto, ON M6K 3L6",
        "phone": "416-340-7929",
        "overview_url": "https://core-toronto.ca/",
        "intake_url": "https://core-toronto.ca/apply-now/",
        "contact_url": "https://core-toronto.ca/contact-us/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "ELIGIBILITY, quoted: 'CORE supports adults (age 18+) who have a developmental "
            "disability or dual diagnosis.' Route, quoted: 'Applications for funded supports at "
            "CORE are processed through Developmental Services Ontario – Toronto Region "
            "(DSO-TR).' Fee-for-service is also offered for people with PASSPORT FUNDING OR "
            "PRIVATE PAY — direct contact, not DSO. That two-door split is the useful fact: a "
            "family holding Passport dollars does not have to wait on a DSO allocation. "
            "information@core-toronto.ca · intake@core-toronto.ca · Service en français at "
            "/apply-now/service-en-francais/. ⚠ DO NOT CITE /eligibility-how-to-apply/ — it 404s "
            "and always did; the real eligibility page is /apply-now/ (the earlier 404 was a "
            "guessed URL, not a missing page, found via core-toronto.ca/sitemap.xml; "
            "/sitemap_index.xml 404s). ⚠ GAP NOT CLOSED: no explicit geographic catchment "
            "statement is published anywhere. Toronto is implied by the DSO-Toronto-Region intake "
            "route and the Alma Ave location, not stated. Registered charity; complies with MCCSS "
            "Quality Assurance Measures. CURRENCY: Strategic Plan 2025-2030 page lastmod "
            "2026-01-05; board page 2026-08-06; Summer Fitness Challenge 2026-05-22."),
    },
    {
        "resource_id": "loc_montage_support_services",
        "name": "Montage Support Services",
        "short_name": "Montage",
        "plain_language_summary": (
            "Montage supports adults 18 and over with a developmental disability who live in the "
            "GTA — group homes, supported independent living, planning help, and respite. The "
            "order matters: you need to be registered with Developmental Services Ontario FIRST, "
            "and only then do you apply to Montage directly. They confirm within about seven "
            "business days, then arrange an intake meeting and trial visits. If you have no DSO "
            "file yet, that registration is a months-long detour — start with Meta Centre "
            "instead, which does not require it. Call 416-780-9630."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "Unit #1 – 130 North Queen Street, Etobicoke, ON M8Z 2E4",
        "phone": "416-780-9630",
        "overview_url": "https://montagesupport.ca/",
        "intake_url": "https://montagesupport.ca/our-services/respite/",
        "contact_url": "https://montagesupport.ca/contact/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "ELIGIBILITY, all three quoted verbatim: 'Adults 18 and over with a developmental "
            "disability' · 'Residing in the Greater Toronto Area (GTA)' · 'Registered with "
            "Developmental Services Ontario (DSO)'. ⚠ DSO REGISTRATION IS A HARD PREREQUISITE — "
            "the application itself then goes DIRECT to Montage: form → confirmation within 7 "
            "business days → review → intake meeting → trial visits. ⚑ SEQUENCING, and it is the "
            "whole answer for a family in crisis: Toronto lost its respite-matching registry on "
            "2025-04-01 (respiteservices.com now serves a closure notice with HTTP 200) and there "
            "is no successor. Two agency respite doors survive and they differ in ONE way that "
            "decides which to call first — Meta Centre states NO DSO prerequisite and takes a "
            "direct intake call; Montage requires DSO registration first. A family with no DSO "
            "file who calls Montage first loses months at the exact moment they are asking for "
            "relief. Serve the prerequisite, not just the list. Respite framing, quoted: 'Respite "
            "isn't just about a safe space; it's about creating a supportive community where both "
            "families and people supported can re-charge and thrive.' ⚠ CORRECTED PATH: "
            "/our-services/respite-services/ 404s — the live path is /our-services/respite/. Do "
            "not store the 404 form. SERVICES: Community Homes (residential), Person-Directed "
            "Planning, Innovative Supports (fee-for-service), Respite, Supported Independent "
            "Living, Relationship Group, employment. No public email is published on the contact "
            "page. MCCSS-funded; on the DSO Toronto Region agency list including its Respite / "
            "Caregiver Support category. ⚠ GAP OPEN: RESPITE FEES / FUNDING MODEL ARE NOT "
            "PUBLISHED — no Passport, MCCSS or private-pay statement anywhere. CURRENCY: sitemap "
            "regenerated 2026-08-19 (the day of verification); home lastmod 2026-08-08."),
    },
    {
        "resource_id": "loc_meta_centre",
        "name": "Meta Centre",
        "short_name": "Meta Centre",
        "plain_language_summary": (
            "Meta Centre has supported people with developmental disabilities, dual diagnoses and "
            "multiple disabilities across the GTA for forty years. Its respite runs in Toronto as "
            "well as Vaughan — Saturdays at 401 Champagne Drive, a Tuesday and Thursday evening "
            "social club, one Sunday a month, and holiday, March break and summer camps. This is "
            "the one respite door in Toronto you can phone directly without a Developmental "
            "Services Ontario file: call Nicole Corasaniti at 416-736-0199 ext. 337 and ask for "
            "an intake. Fees are not published, so ask about cost on the same call."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "custom",
        "serves_municipalities": "Toronto|Vaughan",
        "service_system_region": "GTA — Toronto, Vaughan, Scarborough",
        "administers_programs": "",
        "parent_org": "",
        "address": "401 Champagne Drive, Toronto, ON M3J 2C6",
        "phone": "416-736-0199",
        "overview_url": "https://metacentre.ca/",
        "intake_url": "https://metacentre.ca/programs/respite-services/",
        "contact_url": "https://metacentre.ca/contact/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚑ THE DIRECTLY-REACHABLE TORONTO RESPITE DOOR. Intake, quoted: 'An initial intake is "
            "required before accessing any of these services.' → Nicole Corasaniti, Respite "
            "Services Supervisor, 416-736-0199 ext. 337, ncorasaniti@metacentre.ca. NO DSO "
            "REFERRAL IS STATED AS A REQUIREMENT. In a city whose respite-matching registry died "
            "2025-04-01 and whose other surviving routes (Montage, and every funded residential "
            "provider) require DSO registration first, this is the door a family with no DSO file "
            "can phone today. THE SEQUENCING RULE, carried on both rows: no DSO file → start with "
            "Meta Centre; Montage requires DSO registration first and that is a months-long "
            "detour. RESPITE OFFER, verbatim from /programs/respite-services/: definition "
            "'Respite care is a support service that provides families and caregivers with "
            "temporary relief from the physical and emotional demands of caring for a loved one "
            "with special needs.' · SATURDAY PROGRAMS at BOTH Vaughan (7465 Kipling Avenue) AND "
            "TORONTO (401 Champagne Drive), 09:00-15:00 · EVENING RESPITE SOCIAL CLUB Tuesday and "
            "Thursday 15:00-20:00 · once-per-month Sunday program · holiday and March Break camps "
            "· summer camp June-August, ages '10+'. POPULATION, quoted: 'people with "
            "developmental disabilities, persons with dual diagnoses, and individuals with "
            "multiple disabilities' — the DUAL-DIAGNOSIS capability is scarce in Toronto. Scale: "
            "'5 Community Participation Support Services, 28 Residences, as well as Respite and "
            "Supported Independent Living services in multiple locations in the GTA'. FOUR SITES: "
            "Toronto head office 401 Champagne Drive M3J 2C6 · Vaughan 7465 Kipling Avenue L4K "
            "5K8 · Scarborough (Morningside) 1345 Morningside Avenue Unit 10 · Scarborough "
            "(Morrish) 211 Morrish Road. STAFF: CEO Joe Passaretti; Director of Operations Carla "
            "Torbidone ext. 341; Toronto facilitator Maredith Stephenson ext. 317; Vaughan Sara "
            "Williamson ext. 320; Scarborough Audrey Daley 416-286-3634 ext. 604. French: 'Pour "
            "services en francais, composez le numero 416-749-5489'. Fax 416-736-9181 · "
            "lcianfrini@metacentre.ca. FOCUS-accredited; publishes audited financial statements, "
            "annual reports, governance and a complaint process; runs an MCSS-branded staff "
            "curriculum portal at mcss.metacentre.ca/curriculum; links dsontario.ca and "
            "dsotoronto.ca/fr/ from its own footer. ⚠ GAPS NOT CLOSED: RESPITE FEES, general age "
            "band (the only published figure is summer camp '10+') and charity registration "
            "number → phone ledger, 416-736-0199 ext. 337. ⚠ metacentre.ca/sitemap_index.xml "
            "404s — nav-link extraction is the way in. CURRENCY: home-page news 2026-08-17; "
            "'Celebrating 40 years!' 2026-07-21; Strategic Plan 2026-2029 dated 2026-06-30."),
    },
    {
        "resource_id": "loc_harmony_place",
        "name": "Harmony Place Support Services",
        "short_name": "Harmony Place",
        "plain_language_summary": (
            "Harmony Place runs weekday programs in North York for adults with disabilities — "
            "wellness, life skills, community outings and learning. There are two ways in and the "
            "age matters: from 18 you can buy a spot directly by sending an intake questionnaire "
            "to Jackie Kelly, but government-funded spots only start at 21 and go through DSO "
            "Toronto. Between 18 and 21 the private-pay route is the only one."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "6-132 Railside Rd., Toronto, ON M3A 1A3",
        "phone": "416-510-3114",
        "overview_url": "https://www.harmonyplace.on.ca/",
        "intake_url": "https://www.harmonyplace.on.ca/hp/accessing-services",
        "contact_url": "https://www.harmonyplace.on.ca/hp/contact-us/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚑ THE SPLIT AGE GATE IS THE MOST USEFUL FACT ON THIS ROW and it survived "
            "re-verification verbatim. Fee-for-service: 'Individuals over 18 interested in "
            "purchasing services may fill out HPSS' Intake Questionnaire and return it to Jackie "
            "Kelly, Program Manager by email to jackie@harmonyplace.on.ca or by mail to 132 "
            "Railside Rd. Unit #6 Toronto, ON. M3A 1A3'. Government-funded: 'For funded services "
            "for people over 21 visit www.dsotoronto.ca or call 1-855-DS-ADULT (1-855-372-3858)'. "
            "→ an 18-21 PRIVATE-PAY-ONLY WINDOW. ⚠ THE GATE LIVES ONLY ON /hp/accessing-services "
            "— neither the home page nor /hp/day-programs/ publishes any age or eligibility text, "
            "so anyone re-checking must go to the intake page. Dead guesses to avoid: /hp/intake/ "
            "404 · /hp/services/ 404 · /hp/how-to-access-services/ 404. The site has NO sitemap.xml "
            "and no wp-sitemap.xml; harmonyplace.on.ca 301s to www.harmonyplace.on.ca. French "
            "service is described as for 'adults with intellectual disabilities in Toronto', same "
            "DSO contact (local 416-925-4930 is the French DSO Toronto line). Programs: Health "
            "and Wellness · Leisure · Community Outings · Educational Programs · Life Skills · "
            "additional specialized day programs. info@harmonyplace.on.ca. Charity 13740 8316 "
            "RR0001. GAP: the fee-for-service PRICE is not published, only the route to request "
            "it. CURRENCY: blog posts dated 2026-08-12/13 and 2026-05-01."),
    },
    {
        "resource_id": "loc_addus",
        "name": "Addus",
        "short_name": "Addus",
        "plain_language_summary": (
            "Addus runs day programs, art studios and supported employment in Toronto for young "
            "adults with developmental disabilities, across five sites. You pay with Passport "
            "funding or privately — there is no DSO-allocated route in, which means no DSO "
            "waitlist either. Call 416-544-8847 to ask about space and cost, because neither the "
            "age range nor the fees are published anywhere."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "40 Orchard View Blvd., Suite 213, Toronto, ON M4R 1B9",
        "phone": "416-544-8847",
        "overview_url": "https://addus.org/",
        "intake_url": "https://addus.org/day-supports-programs/",
        "contact_url": "https://addus.org/contact/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "POPULATION PROSE, and it is the ONLY population sentence on the entire site: 'Since "
            "1997, in partnership with the Toronto community, Addus has provided fun, meaningful, "
            "and individualized day supports for young adults with developmental disabilities.' ⚠ "
            "NO ELIGIBILITY PROSE PUBLISHED — no age band, no minimum or maximum age, no DSO "
            "requirement, no intake screen. Re-checked across /about/, /day-supports-programs/, "
            "/f-a-q-s/ (retail only), /contact/ and /events/. This is a site-level absence, not a "
            "search failure. FUNDING MODEL, partly closed: the About page names 'Passport "
            "Funding' as accommodated and references fee-for-service; NO MCCSS / ministry / "
            "transfer-payment claim appears anywhere on addus.org. So a family needs Passport "
            "dollars or private funds, and there is no DSO-allocated route in. Fee amounts are "
            "unpublished. SITES: head office 40 Orchard View Blvd. Suite 213 M4R 1B9 · "
            "416-544-8847 · fax 416-544-0951 · Windermere 360 Windermere Ave. M6S 3L4 · "
            "416-604-2449 · Mt. Pleasant 745 Mt Pleasant Rd. M4S 2N4 · 416-481-9930 · Orchard "
            "View Suite 209 ext. 228 · Addus@Work ext. 224 · Art Club & Art Plus Studio Suite 213 "
            "ext. 223. STAFF: Mary Vieni, Executive Director (ext. 222); Ann Beatty, Program "
            "Manager (ext. 223); Lorne Weinreb, Office Manager (ext. 221). ⚠ ENTITY EVIDENCE IS "
            "WEAK-PARTIAL: the About page says 'registered non-profit charitable organization' but "
            "NO charity registration number is published anywhere on the site; verifiable instead "
            "by operating history since 1997, six published Toronto addresses with distinct "
            "extensions, and a published AGM package. CATCHMENT: Toronto by implication of the "
            "addresses; the only catchment prose is 'in partnership with the Toronto community'. "
            "CURRENCY: the site flyer PDF returns last-modified 2026-07-29 (a server-side "
            "artifact three weeks before verification); AGM package 2025-06-11; footer '©2026 "
            "Addus'. Confidence capped medium on the four unpublished fundamentals → phone "
            "ledger: 'What is the age range, and what does a day of Day Supports cost per "
            "Passport hour?'"),
    },
    {
        "resource_id": "loc_card_riding",
        "name": "CARD — Community Association for Riding for the Disabled",
        "short_name": "CARD",
        "plain_language_summary": (
            "CARD runs therapeutic horseback riding in North York for children and adults with "
            "disabilities. Riders start at age 4 and there is no upper age limit. Everyone is "
            "assessed by CARD staff first; that assessment costs $100, and a session of 9 to 11 "
            "weeks runs $570 to $870, with CARD fundraising to cover the rest of the real cost of "
            "more than $1,500. There is a 160 lb weight limit for riders without physical "
            "impairments — if balance or motor control is the issue, they assess case by case "
            "rather than turning you away on weight. Call 416-667-8600."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "4777 Dufferin Street, Toronto, ON M3H 5T3",
        "phone": "416-667-8600",
        "overview_url": "https://card.ca/",
        "intake_url": "https://card.ca/program-riders/",
        "contact_url": "https://card.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚠ TWO HEADLINE FACTS MOVED ON RE-VERIFICATION, and both corrections matter to "
            "families. (1) AGE: 'Riders can be as young as 4 years of age and there is no upper "
            "age limit' — the no-upper-limit clause is now explicit. (2) THE WEIGHT CAP IS NOT AN "
            "ABSOLUTE GATE: 'There is a weight restriction of 160 lbs for riders with no physical "
            "impairments. Riders with balance or motor control challenges will be assessed on a "
            "case-by-case basis for participation in mounted programs.' Carrying the old absolute "
            "'under 160 lbs' framing would wrongly screen out many of our families. (3) FEES ARE "
            "PER SESSION, NOT PER LESSON: 'The cost of assessment is $100' and 'Each rider pays "
            "$570 – $870 per session – CARD fund raises to subsidize the remaining funds', "
            "against 'The cost for one rider to participate in a term is more than $1500'. An "
            "earlier '$60-65 per lesson' note is arithmetically consistent over 9-11 weeks but "
            "$570-$870 up front is the number a family actually has to find — use the session "
            "figure. Also quoted: 'All clients are assessed by CARD staff prior to program "
            "placement.' Riders are grouped by age, ability and goals; for riders 8+ the levels "
            "are differentiated as Physical, Cognitive, Dual and Sport. Sessions are 'organized "
            "into Fall, Winter & Spring sessions which are 9-11 weeks long', classes 45-60 min, "
            "max 4 riders per class, 6 days/week year-round, plus one-week summer blocks in July "
            "and August. Programs: Mounted Therapy (Therapy 1/2/3), Ground programs (external "
            "groups/schools), Friends of CARD (able-bodied, CARD volunteers only). ⚠ PASSPORT NOT "
            "SETTLED: Passport funding is named NOWHERE on card.ca; CARD states only that it "
            "fundraises to subsidise the gap. Very likely payable since Passport can generally "
            "buy community-participation recreation, but UNCONFIRMED — and the affordability of a "
            "$570-$870 session turns on it → phone ledger, 416-667-8600. ⚠ GAP: no geographic "
            "catchment published; single facility in G. Ross Lord Park, North York, open to "
            "anyone who can travel there; no residency screen found. Charity 11887 0138 RR0001. "
            "info@card.ca. ⚠ FETCHABILITY: r.jina.ai returns a Cloudflare Robot Challenge Screen "
            "for card.ca — a bot-block, not a dead page; direct curl with a browser UA returns "
            "full content. CURRENCY is excellent: full 2026 season calendar published — Winter "
            "Jan 12-Mar 14, Spring Apr 7-Jun 19, Summer Jul 6-Aug 21, Fall Sep 21-Dec 5; home "
            "lastmod 2026-08-06."),
    },
    {
        "resource_id": "loc_united_for_literacy_toronto",
        "name": "United for Literacy — Toronto Independent Studies Program",
        "short_name": "United for Literacy (Toronto)",
        "plain_language_summary": (
            "United for Literacy runs Independent Studies in Toronto — free one-to-one and "
            "small-group tutoring for adults with a mild intellectual disability who want to keep "
            "building reading, writing and everyday self-management skills. It runs September to "
            "June, online or in person at 35 Jackes Avenue near Yonge and St. Clair, with trained "
            "volunteer tutors for one or two hours a week. You do not need DSO approval to join."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "United for Literacy (formerly Frontier College)",
        "address": "35 Jackes Ave, Toronto, ON M4T 1E2",
        "phone": "1-800-555-6523",
        "overview_url": "https://www.unitedforliteracy.ca/Programs/Ontario",
        "intake_url": "https://www.unitedforliteracy.ca/",
        "contact_url": "https://www.unitedforliteracy.ca/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "⚑ A PRIOR 'DELIST — no DD stream' RECOMMENDATION IS REFUTED. A Toronto "
            "developmental-disability-specific program is published, named and running: the "
            "INDEPENDENT STUDIES PROGRAM. It was missed because the sitemap does not expose an "
            "Independent Studies page — the program is named only inside the /Programs/Ontario "
            "prose and in third-party directory records, so guessed-URL and sitemap approaches "
            "both fail on it. Searching the PROGRAM NAME rather than the disability term found "
            "it. ⚠ NAME AND DOMAIN CHANGE: Frontier College → United for Literacy (2022); "
            "frontiercollege.ca returns 404 with NO redirect, confirmed again 2026-08-19 — "
            "repoint it wherever it is carried. Charity 10740 8445 RR0001 (unchanged through the "
            "rename). CATCHMENT, verbatim from /Programs/Ontario: southern Ontario communities "
            "served are 'Guelph, Hamilton, Kingston, Kitchener-Waterloo, Toronto (Downtown and "
            "Scarborough), Ottawa, North Bay, Sudbury'; Toronto-specific adult programming is "
            "listed verbatim as 'Independent Studies, Computer Skills, and Credential "
            "Preparation.' PROGRAM DETAIL, from the 211/Toronto directory record: for adults with "
            "developmental disabilities, working with adult learners who have MILD INTELLECTUAL "
            "DISABILITIES; eligibility adults 18+ who have completed high school, have lower "
            "literacy and mild intellectual disabilities; delivery 1-to-1 or small group with "
            "trained volunteer tutors, 1-2 hours/week, online and in person Monday-Thursday, "
            "mandatory weekly attendance September-June; located at 35 Jackes Avenue. ⚠ CAVEAT "
            "THAT CAPS CONFIDENCE: that eligibility text comes from a directory record which "
            "could NOT be loaded directly — 211ontario.ca/service/92364392/ and "
            "torontoservicedirectory.ca/record/92364392/ both return 403 / a 'Verification' "
            "interstitial to curl, WebFetch AND r.jina.ai. Treat the exact wording as "
            "unquoted-at-source; ONE BROWSER LOAD of that record upgrades this row to high. "
            "SEPARATE AND FULLY LOADED: /Programs/Learning-Disability-Program-Adults is a free "
            "NATIONAL ONLINE program — 'Must be 18 years or older', 'Access to a stable internet "
            "connection', 'Access to a computer or tablet', 'Motivated to learn and engage in the "
            "program', cost 'At no cost to you', contact Madina Asefi. That is a "
            "learning-disability/literacy program, not Toronto-scoped, and a weaker disability "
            "hook than Independent Studies. Fees: free — volunteer-tutor model, NOT DSO-gated. "
            "fax 1-866-923-5837 · information@unitedforliteracy.ca. CURRENCY: sitemap lastmod "
            "values include 2026-08-04, 2026-07-20, 2026-06-19, 2026-06-16; healthline record "
            "190592 updated 2026-02-27."),
    },
    {
        "resource_id": "loc_lights_toronto",
        "name": "LIGHTS (Community Living Toronto)",
        "short_name": "LIGHTS",
        "plain_language_summary": (
            "LIGHTS helps Toronto families set up a home outside the family house for an adult "
            "with an intellectual disability. A facilitator works with you on the plan, the "
            "budget and the funding proposal, and the program itself can contribute up to $25,000 "
            "a year for up to five years while you wait for ministry funding. You need to be 18 "
            "or over, found eligible by DSO Toronto, and looking to live in Toronto — and "
            "families are asked to cover at least 20% of the funding gap themselves."),
        "resource_type": "program_administrator",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Community Living Toronto",
        "address": "20 Spadina Road, Toronto, ON M5R 2S7",
        "phone": "647-725-1326",
        "overview_url": "https://www.lights.to/",
        "intake_url": "https://www.lights.to/faq",
        "contact_url": "https://www.lights.to/contact-us",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "ELIGIBILITY, verbatim from /faq: applicants must 'have an intellectual disability "
            "and be eligible for supports in the developmental services sector as assessed "
            "through Developmental Services Ontario -Toronto Region (DSOTR)' · 'be at least 18 "
            "years of age' · 'live within and be seeking residential opportunities within the "
            "city of Toronto' — strictly Toronto; plus a desire to connect with other families, "
            "willingness to develop comprehensive plans and budgets, and preparedness to "
            "self-manage the living situation. ⚠ A CONTRADICTION TO CARRY CAREFULLY: Community "
            "Living Toronto's own program description says 'You do not need DSO (Developmental "
            "Services Ontario) funding to access LIGHTS', while the FAQ requires DSOTR-assessed "
            "eligibility. These reconcile — you must be FOUND ELIGIBLE by DSO Toronto, but you do "
            "not need ALLOCATED DSO FUNDING in hand, and LIGHTS explicitly supports families "
            "'while waiting for Ministry-funded supports'. Do not let a caregiver read 'no DSO "
            "needed' as 'no DSO assessment needed'. MONEY MECHANICS, verbatim: 'LIGHTS funding is "
            "also available, up to a maximum of $25,000 annually for up to 5 years per family' · "
            "'If there is a need to request funding from LIGHTS, families are asked to contribute "
            "a minimum of 20% of the funding gap.' · 'LIGHTS funding is possible through the "
            "support of our generous community of donors.' 98% of donations go to individualized "
            "living costs; launched 2011; 81 people housed to date. Steps: initial consultation "
            "and eligibility assessment → life planning → budget determination → funding proposal "
            "assistance → implementation support; eligibility screening form at "
            "/initial-consult-form. STAFF: Mike Adair, Senior Facilitator, madair@cltoronto.ca · "
            "LIGHTS@cltoronto.ca · CLT main line 647-426-3220. Operates under Community Living "
            "Toronto, charity 10769 4143 RR0001; MCCSS funds two LIGHTS Facilitator positions. "
            "ADJACENT, NOT PART OF THIS ROW: TIFS (Trying-It-On-For-Size), a fee-for-service "
            "short-stay apartment program for building independent-living skills — named in CLT's "
            "description but not published on lights.to. ⚠ NEVER CITE cltoronto.ca/lights* — "
            "/lights/, /lights-to/ and /lights-newsletter-february-edition/ all 404 after the CLT "
            "relaunch. They are MOVED, not dead: the program is verified alive on its own domain, "
            "so those 404s carry no negative weight. lights.to 301s to www.lights.to. ⚠ "
            "CONFIDENCE CAPPED MEDIUM ON A SPECIFIC RISK: the ORGANISATION is demonstrably current "
            "(sitemap lastmod /leadership-1 2026-05-29, /our-impact 2026-04-30, /ways-to-give "
            "2026-03-03, /contact-us 2026-01-21) but the ELIGIBILITY TEXT ITSELF is 2023-vintage "
            "(/faq lastmod 2023-06-27, /our-services-1 2023-08-11). Re-check the eligibility and "
            "the $25,000 figure at the next refresh."),
    },
    {
        "resource_id": "loc_variety_village",
        "name": "Variety Village",
        "short_name": "Variety Village",
        "plain_language_summary": (
            "Variety Village is a sports and recreation centre in Scarborough built to be usable "
            "by people with disabilities — one-to-one adapted swim lessons from age 3, adapted "
            "sport, camps with a support worker, and evening respite programs from age 14 so you "
            "get a break. It also runs a structured Adult Day Program for people 18 and over who "
            "identify as having a disability, two or three days a week, working on handling "
            "money, taking transit and finding work. Membership is open to everyone and costs "
            "about $67 a month for an adult or $136 for a family, but subsidies are available "
            "based on household income — and people with disabilities register by phone on the "
            "first day, ahead of everyone else. Nobody publishes whether Passport can pay for it, "
            "so ask when you call."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Variety – the Children's Charity (Ontario)",
        "address": "3701 Danforth Ave, Toronto, ON M1N 2G2",
        "phone": "416-699-7167",
        "overview_url": "https://www.varietyvillage.ca/",
        "intake_url": "https://www.varietyvillage.ca/adult-day-programs/",
        "contact_url": "https://www.varietyvillage.ca/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "IT IS BOTH — an open fee-for-service facility AND a set of genuinely disability-gated "
            "programs. Do not overclaim in either direction: the BUILDING and its MEMBERSHIP are "
            "open to everyone at every age; the PROGRAMS below are gated. Adult Day Program, "
            "verbatim from /adult-day-programs/: '18 years of age or older. Identify as a person "
            "with a disability. Be able to participate in a group setting with appropriate "
            "support.' Two structured streams — a 2-day stream (Tue+Thu 09:00-15:30, a 5-year "
            "program) and a 3-day stream (Mon/Wed/Fri 09:00-15:30, a 3-year program) covering "
            "money management, travel training, health and wellness, community engagement and "
            "employment connections. 1:1 Adapted Swim (ages 3+), verbatim: '1:1 Adapted Swim "
            "lessons are for participants with a disability who would benefit from 1:1 "
            "instruction.' Respite programs (ages 14+): Funky Friday, Sport/Swim & Social, Wicked "
            "Wednesday — named as respite, i.e. built for caregivers. Seasonal camps with 1:1 "
            "support. ⚠ AGE CONFLICT, THREE DIFFERENT GATES ACROSS THREE PAGES: the dedicated "
            "adult-day-programs page says 18+ and 'identify as a person with a disability'; the "
            "general programs page says 'Designed for individuals 21 years of age and older with "
            "a physical and/or developmental disability'; Toronto Central Healthline record 51586 "
            "says 'adults with developmental disabilities aged 21 years and older'. Carry the "
            "org's own dedicated page (18+, any disability) as authoritative and note the intake "
            "team may apply 21+ → phone ledger. SUBSIDY, quoted: 'Membership subsidies are "
            "available for individuals and families who may need financial assistance, through "
            "Variety – the Children's Charity of Ontario (Foundation)'; assistance is 'determined "
            "based on total household income'; apply with a financial-assistance application and "
            "income documentation via membership@varietyontario.ca / 416-699-7167. Note the "
            "subsidy gate is INCOME, not disability. DISABILITY PRIORITY IS STRUCTURAL: 211 "
            "Central record 69797877 states 'priority given to children and youth with physical, "
            "developmental, or medical disabilities', and REGISTRATION IS BY PHONE ON THE FIRST "
            "DAY FOR PERSONS WITH DISABILITIES while general registration is online — people with "
            "disabilities get first call on scarce spots. Parasport Ontario partner. ⚠ PASSPORT "
            "IS UNVERIFIED: no published statement anywhere — not on the site, membership page, "
            "day-program page, healthline or 211 records — that Variety Village accepts Passport. "
            "Comparable day programs say so explicitly; this one does not. DO NOT ASSERT "
            "PASSPORT-PAYABILITY → phone ledger, dayprograms@varietyontario.ca / 416-699-7167. "
            "MEMBERSHIP FEES, published verbatim, annual paid monthly: Adult (21-64) $67.48 · "
            "Child (2-13) $36.28 · Youth (14-20) $42.90 · Senior (65+) $41.92 · Family $136.28 · "
            "Infant/Toddler $19.99. Four-month one-time: Adult $375.10 · Child $194.75 · Youth "
            "$231.54 · Senior $225.65 · Family $750.20 · Infant/Toddler $106.60. DAY-PROGRAM FEES "
            "ARE NOT PUBLISHED ANYWHERE. CATCHMENT, two published answers both worth carrying: "
            "Toronto Central Healthline says 'Toronto and Scarborough'; 211 Central says 'Durham "
            "Region, Greater Toronto Area, Halton Region, Peel Region, York Region' — a Toronto "
            "row with a GTA-wide draw. Charity 12362 5618 RR0001 (Variety Ontario). Programs "
            "416-699-7167 ext. 254 / programs@varietyontario.ca · info@varietyontario.ca. Dead "
            "path: /about-us/ 404s. CURRENCY: 211 record updated 2026-03-25; healthline records "
            "2025-11-27; Fall 2026 Program Guide and open 2026 registration on the live site. "
            "Confidence medium on the three named gaps (Passport, the 18-vs-21 gate, day-program "
            "fees)."),
    },

    # ───────────────────────── specialised early years / licensed child care ─────────────────────
    {
        "resource_id": "loc_centennial_infant_child_centre",
        "name": "Centennial Infant and Child Centre",
        "short_name": "Centennial Infant and Child Centre",
        "plain_language_summary": (
            "A Toronto charity for young children with developmental delays or disabilities, from "
            "birth to about age four. An early-childhood interventionist comes into your home to "
            "work on goals alongside you, and there is an integrated half-day preschool at Yonge "
            "and St. Clair with a physiotherapist, occupational therapist and speech-language "
            "pathologist on site. You can refer your own child and no diagnosis is needed."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "1580 Yonge St, Toronto, ON M4T 1Z8",
        "phone": "416-935-0200",
        "overview_url": "https://cicc.ca/",
        "intake_url": "https://cicc.ca/programs/early-intervention/",
        "contact_url": "https://cicc.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚑ THE HOOK IS NOT EVERY CHILD BELONGS. This centre RECEIVES ECB like every licensed "
            "Toronto centre (its assigned ECB Resource Consultation Staff member is Lisa Iozzo, "
            "416-392-6622) — delivering ECB is NOT a disability hook. The real hook is that the "
            "City of Toronto lists it BY NAME under its own heading 'Specialized Child Care "
            "Programs' on the extra-support-needs page (Date modified 2026-05-14), alongside "
            "Silver Creek, Yes I Can and two Holland Bloorview sites. The registered legal name "
            "settles it on its own: 'CENTENNIAL INFANT AND CHILD CENTRE (FOR CHILDREN WITH "
            "SPECIAL NEEDS)', charity 118842194RR0001 (plus a separate Foundation, "
            "894082437RR0001). TWO SERVICES, quoted: EARLY INTERVENTION (home-visiting) — 'For "
            "children from birth to childcare or school entry.' · 'A home-visiting service that "
            "supports families with children who have delays in two or more areas of development, "
            "or who may be at risk for delays due to premature birth or other complications.' · "
            "'Parents, guardians, and health-care professionals can refer – no diagnosis is "
            "required.' SELF-REFERRAL IS EXPLICITLY ALLOWED — genuinely useful. INTEGRATED "
            "PRESCHOOL — 'For children from 30 months – 4 years' · 'Children with special needs "
            "and those who are typically developing come together in an educational setting and "
            "learn from one another', with on-site Physiotherapist, Occupational Therapist and an "
            "Early Abilities Speech-Language Pathologist and an Individual Program Plan per "
            "child. Also runs H2H (Hospital-to-Home) with Sunnybrook's NICU BOOST program for "
            "infants born extremely premature. CATCHMENT, from torontocentralhealthline (updated "
            "2026-02-25): area served 'Greater Toronto Area' with the residency rule 'Toronto, in "
            "a postal code beginning with M'; CICC is one of 'a network of five Infant and Child "
            "Development Agencies in Toronto', so Early Intervention is geographically allocated "
            "across the city and the intra-Toronto boundary is not published. INTAKE: preschool "
            "Racquel Manzano 416-935-0200 ext. 261, rmanzano@cicc.on.ca; Early Intervention "
            "Jessie Kimmel 647-226-0953, intake@cicc.on.ca, fax 416-935-0300; general "
            "info@cicc.on.ca; French service via Centre Francophone du Grand Toronto 416-922-2672 "
            "ext. 230. ⚠ DO NOT SHIP THE PRESCHOOL FEE TABLE: the figures on /programs/preschool/ "
            "are headed 'September 2023-June 2024' ($318.94/mo AM, $269.33/mo PM) and are stale. "
            "Ship the durable pointer instead — non-profit licensed child care participating in "
            "Canada-Wide Early Learning and Child Care, with fee subsidy via toronto.ca/children. "
            "City child-care registry #7382. CURRENCY: sitemap lastmod 2026-07-17; 2025 funding "
            "breakdown published (City 41%, Province 27%, Donors 18%, Parent Fees 14%); registry "
            "page updated 2026-08-19. This is a 0-6 resource, not a general disability service."),
    },
    {
        "resource_id": "loc_silver_creek_preschool",
        "name": "Silver Creek Centre for Early Learning & Development (Silver Creek Pre-School)",
        "short_name": "Silver Creek",
        "plain_language_summary": (
            "A fifty-year-old Etobicoke charity preschool built around children with physical and "
            "developmental challenges, taking children from 18 months through kindergarten. "
            "Therapy is part of the ordinary school day rather than a separate appointment — "
            "occupational therapy, physiotherapy, music therapy, and speech and language support "
            "on site through Surrey Place — and there is a parent support program alongside it. "
            "The school runs its own transportation."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "65 Hartsdale Drive, Etobicoke, ON M9R 2S8",
        "phone": "416-249-9770",
        "overview_url": "https://silvercreekpreschool.ca/",
        "intake_url": "https://silvercreekpreschool.ca/programs/",
        "contact_url": "https://silvercreekpreschool.ca/contact-us/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚑ THE HOOK IS NOT EVERY CHILD BELONGS — Silver Creek RECEIVES ECB like every "
            "licensed Toronto centre (assigned consultant Renata Canelas-Menezes, 416-397-7371). "
            "The hook is the City of Toronto's own listing by name under 'Specialized Child Care "
            "Programs' (extra-support-needs page, modified 2026-05-14) PLUS its own service "
            "model. Quoted: 'We accept children who are 18 months of age through kindergarten.' · "
            "'Silver Creek has been serving children with physical and developmental challenges "
            "since 1975 when local parents petitioned the provincial government for funding and "
            "support in starting a program to serve the pre-academic and therapeutic needs of "
            "their children.' · 'Silver Creek continues to provide support for children with "
            "special needs.' · funding hook: 'Government assistance is now provided by Toronto's "
            "Children's Services through subsidies directly to qualifying families, and through "
            "special needs resourcing funding to Silver Creek.' · model: 'Structured within an "
            "early childhood classroom setting, therapeutic services are designed to support "
            "participation within a group.' On-site occupational therapy and physiotherapy, music "
            "therapy, and Preschool Speech and Language services onsite through a partnership "
            "with Surrey Place, plus a Parent Support Program. It describes itself as a 'reversely "
            "integrated setting' — the majority of children have special needs and "
            "typically-developing peers are added, the inverse of a mainstream centre that "
            "accommodates. ⚠ CATCHMENT IS UNPUBLISHED — RECORD IT AS UNPUBLISHED, DO NOT GUESS. "
            "The site states location only (65 Hartsdale Drive, central Etobicoke) and never a "
            "boundary. Funding via Toronto Children's Services implies Toronto-wide eligibility "
            "and the school runs its own transportation (/school-transportation/), which argues "
            "against a tight boundary — but neither is a published catchment. Treat as "
            "Toronto-wide, sited in Etobicoke, boundary NOT PUBLISHED; that one field is MEDIUM "
            "confidence while the rest of the row is high. NAMES: the City's formal name is "
            "Silver Creek Centre for Early Learning & Development; the site and domain trade as "
            "Silver Creek Pre-School; the registry adds 'It is located in Silver Creek Nursery "
            "School'. Carry all as aliases. Charity 10798 0856 RR 0001; City registry #6474 "
            "('non-profit, licensed child care', Canada-Wide Early Learning and Child Care, fee "
            "subsidy available). Contact per the registry is Irena Setnik at the same number; "
            "email info@silvercreekpreschool.com — note the .com against a .ca website, as "
            "published; do not 'correct' it. www.silvercreekpreschool.ca redirects to the apex. "
            "CURRENCY: sitemap lastmod /events/ 2026-07-03, /student-resources/ and /news/ "
            "2026-06-24, /current-job-opportunities/ 2026-06-11, /tuition-fees/ 2026-01-22; dated "
            "awards Jan 26 2025, Apr 5 2025, Oct 5 2025, and a 50th Anniversary Gala 2025-11-08; "
            "City registry page updated 2026-08-19. A 0-6 resource, not a general disability "
            "service."),
    },
    {
        "resource_id": "loc_yes_i_can_nursery_school",
        "name": "Yes I Can Nursery School",
        "short_name": "Yes I Can Nursery School",
        "plain_language_summary": (
            "A North York charity nursery school where children with and without disabilities are "
            "in the same rooms on purpose, serving ages 18 months to 10. Alongside the regular "
            "preschool it runs specialized communication classes for children with autism or "
            "social communication delays, a specialized kindergarten, and a Friday morning "
            "playgroup for medically fragile children and their caregivers. Fee subsidy is "
            "available and children from anywhere in Toronto can attend."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "25 Old York Mills Rd, Toronto, ON",
        "phone": "416-486-4911",
        "overview_url": "https://yesicannurseryschool.com/",
        "intake_url": "https://yesicannurseryschool.com/our-programs/",
        "contact_url": "https://yesicannurseryschool.com/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⚑ THE HOOK IS NOT EVERY CHILD BELONGS — this school RECEIVES ECB like every licensed "
            "Toronto centre (assigned consultant Lucy Patterson, 437-326-8869). The hook is the "
            "City of Toronto's own listing by name under 'Specialized Child Care Programs' "
            "(extra-support-needs page, modified 2026-05-14) PLUS its own specialised streams. "
            "THE DISABILITY QUOTE: 'We offer Preschool (am/pm), Specialized Kindergarten, "
            "Specialized communication classes for children 2.6 months to 6 years with ASD and/or "
            "social communication delays.' — the '2.6 months' is the site's own typo for 2 years "
            "6 months; the City registry independently gives 2y6m-4y for the licensed preschool. "
            "DO NOT REPRODUCE THE TYPO. Also quoted: '…providing unique, innovative, Early "
            "Childhood Education programs to children in the community ages 18 months to 10 "
            "years.' · 'Providing programs for children with exceptionalities and unique "
            "differences allows the staff at Yes I Can to plan a program that caters to a variety "
            "of needs.' · 'A warm, inclusive and enriched early learning setting, where children "
            "of differing abilities learn side by side.' PROGRAMS: Preschool (2.3-6 years) · "
            "Build My Social Skills (peer socialization / social communication, Tue+Thu) · Junior "
            "Communicate ('Specialized language / communication program… Mixed age group, placed "
            "based on developmental level'). ⚑ PLAY HAVEN, worth naming on its own: 'Play Haven "
            "is managed by Yes I Can! operating as an unique satellite. Play Haven is a Friday "
            "Morning playgroup for children who are medically fragile accompanied by their "
            "caregiver. This program is funded by the Ontario Government.' PARTNER: Early "
            "Abilities (City of Toronto Public Health) 'Provides speech and language services for "
            "children with Autism enrolled at Yes I Can! (up to 5 years)'. CATCHMENT, quoted and "
            "unusually explicit: 'When the province down-loaded Children's Services into the "
            "City, Yes I Can! was the first Nursery School offered a Purchase of Service "
            "Agreement with the City- thus enabling children from all areas to attend. The City "
            "helps some families pay the fees. Subsidy is available.' ⚠ FETCHABILITY: "
            "yesicannurseryschool.com returns 403 to curl on EVERY path including the root and "
            "the sitemap, and full content comes back through r.jina.ai — that is bot-blocking, "
            "NOT a dead site. Never record it as dead. ⚠ CORRECTED PATH: /programs/ 404s; the "
            "real path is /our-programs/. ⚠ NO EMAIL IS PUBLISHED — the contact page carries only "
            "a form; phone 416-486-4911 (registry contact Jessica Similien at the same number). "
            "CRA charity 'YES I CAN NURSERY SCHOOL OF TORONTO', registration 888632650RR0001; "
            "self-attested 'a non-profit organization, 33 years young… licensed and inspected "
            "annually by the Ministry of Education, City of Toronto and Public Health.' City "
            "registry #6809, Ward Don Valley West, preschool capacity 24, 'Vacancy: Yes' as of "
            "2026-08-19. CURRENCY: full 2025-2026 school-year calendar published forward to "
            "2026-06-18; registry page updated 2026-08-19. A 0-10 resource, not a general "
            "disability service."),
    },
]


# ── IN-PLACE EDITS (idempotent; each checks its own marker) ─────────────────────────────────

def edit_csv(path, key_col, edits):
    with path.open(encoding="utf-8", newline="") as f:
        rdr = csv.DictReader(f)
        fields = rdr.fieldnames
        rows = list(rdr)
    changed = 0
    for r in rows:
        if r[key_col] in edits and edits[r[key_col]](r):
            changed += 1
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"  {path.name}: {changed} row(s) edited")


def karis(r):
    """Catchment correction. `loc_karis` shipped scoped to Hamilton alone; Karis's own live
    community list names ELEVEN of our twelve in-scope areas. A row scoped too narrowly is
    invisible in exactly the way a missing row is — and we would have re-discovered this once
    per area build, at full research cost each. Fixed once, against the whole list."""
    marker = "W0P2 V2 (2026-08-19):"
    if marker in r["notes"]:
        return False
    r["serves_municipalities"] = "|".join(
        ["Hamilton", "Toronto", YORK, SIMCOE, HALTON, PEEL])
    r["service_system_region"] = (
        "Central (Toronto, Simcoe & York) · West (Halton-Peel, Hamilton-Niagara & "
        "Waterloo-Wellington) · plus Central East, East, North and South districts")
    r["plain_language_summary"] = (
        "Karis Disability Services (formerly Christian Horizons) supports adults 18 and over "
        "with a developmental disability — supportive living, community participation and "
        "employment supports — across most of southern Ontario, including Toronto, York, "
        "Simcoe, Halton, Peel and Hamilton. Funded supports are arranged through Developmental "
        "Services Ontario; community day and recreation activities are booked and paid for "
        "directly through MyCommunityHub, and Passport funding can be used.")
    r["phone"] = r["phone"] or "416-633-0614"
    r["address"] = r["address"] or "2972 Islington Ave, Unit 2-5, Toronto, ON"
    r["notes"] += (
        " " + marker + " CATCHMENT CORRECTED from 'Hamilton' alone. Karis's own community list, "
        "verbatim from /our-services and /find-services/community (loaded 2026-08-19): Central "
        "District 'Toronto, Simcoe & York' · Central East 'Cobourg, Port Hope, Lindsay, Durham & "
        "Peterborough' · East 'Ottawa & Kingston' · North 'Algoma & Sudbury, Nipissing, Almaguin, "
        "Muskoka, & Orillia' · South 'Elgin, Essex, Kent, Lambton, London, & Oxford' · West "
        "'Halton-Peel, Hamilton-Niagara & Waterloo-Wellington'. That hits ELEVEN of our twelve "
        "in-scope areas; this field now carries the SIX we cover today (Hamilton, Toronto, York, "
        "Simcoe, Halton, Peel) and must be extended as Durham, Peterborough, Ottawa, Niagara and "
        "Waterloo are onboarded — do NOT re-research it then. Independent corroboration: "
        "torontocentralhealthline record 130361 'Karis Disability Services - Central District "
        "Office', last updated 2026-07-14, areas served 'Toronto, York and Simcoe regions'. "
        "TORONTO CONTACTS: Toronto CPS 416-633-0614 / 416-744-8067 · torontoCPS@karis.org · "
        "2972 Islington Ave, Unit 2-5, Toronto (second venue 1035 Sheppard Ave. W); Central "
        "District Office (serves Toronto/York/Simcoe) 3901 Hwy 7 Suite 301, Woodbridge ON L4L "
        "8L5 · 416-630-3646 · cdo@karis.org; HQ 26 Peppler St, Waterloo N2J 3C4 · 519-783-6810 / "
        "1-866-362-6810. ⚠ KARIS DOES NOT DELIVER RESPITE IN TORONTO — NEVER PRESENT IT AS A "
        "TORONTO RESPITE OPTION. Karis publishes respite at ORGANISATION level only (Adult "
        "Respite 'for adults 18 years of age or over'; Children's Respite 'for people with "
        "developmental disabilities who are under 18 years old', host-family model), and three "
        "independent signals say Toronto is not covered: (1) the Children's respite page says "
        "overnight respite runs 'in some areas' — an explicit signal that availability varies by "
        "community; (2) the Central District Office record, the unit that covers Toronto, lists "
        "ONLY supportive living and employment supports, with respite not named; (3) "
        "/find-services/community exposes Respite only as a filter checkbox and Toronto's actual "
        "listings are day and recreation programmes, while karis.org/find-services/respite 404s. "
        "This is the title trap one level up: an organisation-level service claim that does not "
        "hold at district level. → phone ledger, 416-633-0614 or 416-630-3646. ELIGIBILITY, "
        "quoted: 'Community Participation Supports are available for adults aged 18 and older "
        "with a developmental disability.' FEES: community programmes are fee-for-service booked "
        "through MyCommunityHub with per-activity prices published ($110-$160 per Toronto summer "
        "day activity); residential/supported living is MCCSS/DSO-routed ('Contact Developmental "
        "Services Ontario to apply for services'; 'Program fees may apply, call for more "
        "information'); existing Passport funding is accepted. christian-horizons.org 308s to "
        "karis.org, confirming the 2023 rename. karis.org/sitemap.xml returns the SvelteKit app "
        "shell, not XML. CURRENCY: live Toronto programme page carries 2026-dated events through "
        "2026-08-12."
    )
    r["last_verified_date"] = VERIFIED
    return True


def bob_rumball_milton(r):
    marker = "W0P2 V2 (2026-08-19):"
    if marker in r["notes"]:
        return False
    r["notes"] += (
        " " + marker + " SIBLING SITE — the organisation's MAIN CAMPUS is 2395 Bayview Ave, "
        "North York (Toronto), now carried as loc_bob_rumball_toronto, and it is the campus that "
        "runs the Adult Developmental Services stream. Milton is one site of the same "
        "organisation, entered from the Halton build; reconcile the two so a family in either "
        "area is pointed at the right campus rather than at whichever row their slice happens to "
        "hold. The Toronto row carries the eligibility prose the org's own site does not publish: "
        "Adult Residential Services 'Deaf adults 18-65 years with developmental disabilities', "
        "area served Toronto (with services also in Milton), DSO registration required; Adult "
        "Community Programs 'Deaf or hard of hearing adults 18-65 years with a developmental "
        "delay * must be receiving Ontario Disability Support Program (ODSP) benefit', area "
        "served Ontario, direct line 416-993-7008. Both directory records last updated "
        "2025-12-16. Charity 892423740 RR0001; the charity is the Bob Rumball FOUNDATION for the "
        "Deaf while directory records use the campus name."
    )
    r["last_verified_date"] = VERIFIED
    return True


def dso_toronto_agency_roster(r):
    marker = "W0P2 V2 (2026-08-19):"
    if marker in r["notes"]:
        return False
    r["notes"] += (
        " " + marker + " ⚠ THERE IS NO LONGER ANY PUBLIC PER-CATEGORY AGENCY ROSTER FOR DSO "
        "TORONTO REGION. The roster was NOT carried forward in Surrey Place's 2026 site "
        "relaunch: the old path /services/dso-toronto-region/dso-service-navigation/"
        "residential-services-and-supports/ now 404s with the banner 'We recently launched an "
        "updated Surrey Place website, so some older saved links now have a new location', and "
        "the new sitemap (surreyplace.ca/sitemap.xml, 200, 220 URLs, pulled 2026-08-19) contains "
        "NO agency-list page anywhere on the site — the nav has 'Eligibility & Who We Serve → DSO "
        "Toronto Region' but no per-category roster. So the only enumerations that exist are the "
        "2021-05-06 Wayback capture and the agency set we now carry. Treat that as routing "
        "knowledge, not as a gap to re-research: a future pass will not find a list, because "
        "there is not one. ALSO LIVE: Surrey Place has been on strike since 2026-05-25 ('Surrey "
        "Place OPSEU members began strike action on May 25, 2026') and it holds DSO Toronto "
        "Region, the SmartStart Hub and an OAP provider role — an intake-availability fact for "
        "Toronto families, not trivia. AND THE DEAD-REFERRAL FAILURE SURVIVED THE RELAUNCH: "
        "Surrey Place's CURRENT resources-programs-and-community-services-list page (200 on "
        "2026-08-19) still tells families 'Respiteservices.com – or calling 416-322-6317' — a "
        "registry that ceased 2025-04-01 and whose domain now serves its own closure notice with "
        "HTTP 200. Twice-verified, sixteen months stale. If a family is given that route, "
        "redirect them: Meta Centre (416-736-0199 ext. 337, no DSO file needed) or Montage "
        "(416-780-9630, DSO registration required first)."
    )
    r["last_verified_date"] = VERIFIED
    return True


RESOURCE_EDITS = {
    "loc_karis": karis,
    "loc_bob_rumball_milton": bob_rumball_milton,
    "loc_dso_toronto": dso_toronto_agency_roster,
}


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
    print("W0 Part 2 Toronto V2 batch — new rows")
    append(ROOT / "data" / "programs.csv", NEW_PROGRAMS)
    append(ROOT / "data" / "local_resources.csv", NEW_RESOURCES)
    print("W0 Part 2 Toronto V2 batch — in-place edits")
    edit_csv(ROOT / "data" / "local_resources.csv", "resource_id", RESOURCE_EDITS)
