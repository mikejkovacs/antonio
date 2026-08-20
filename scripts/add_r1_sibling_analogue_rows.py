#!/usr/bin/env python3
"""
add_r1_sibling_analogue_rows.py — session R1, 2026-08-20. One-shot, idempotent.

THE SIBLING-ANALOGUE PASS'S SHIPPABLE OUTPUT. Owner-approved 2026-08-20 (R1 block item 5):
data-diff each covered area against every other area's carried categories, then verify the gaps.
`scripts/audit_sibling_analogues.py` is the diff; `notes/w0p2_pool/sibling_analogue_findings.md`
is the verification, 676 lines, every claim sourced with the channel that established it. This
script is the rows.

Of the 14 candidates the diff produced at k>=4, verification classed **5 as instrument defects**
(the matcher could not see rows we already carry — fixed in the diff script), 2 as SHAPE
DIFFERENCES that are not rows, 2 as VERIFIED ABSENCES, and **5 as real gaps**. These are those
five. Every one is verified to the six-test bar, and the sibling row it is an analogue of is
named on it.

  prog_tps_vulnerable_person_registry     toronto  <- 4 siblings carry a VPR; Toronto did not
  prog_peel_public_health_dental_children peel     <- 5 siblings carry public/community dental
  loc_chs_newmarket                       york     <- 4 siblings carry a hearing/Deaf-serving body
  prog_simcoe_housing_retention           simcoe   <- 5 siblings carry a rent bank / stability fund
  prog_wasaga_snow_removal_assistance     simcoe   <- 4 siblings carry snow/windrow assistance

NOT HERE: york accessible parking. It is a nine-municipality patchwork and the honest shape is a
roll-up like `prog_york_windrow_snow_clearing`. Three of nine were verified (Richmond Hill and
East Gwillimbury have a privilege, Vaughan is a verified absence) and six were unread, so the
grain was closed separately before authoring — see the `# 10b` section of the findings file.

⚠ THE TENSE RULE (runbook v1.13) BINDS HARDEST ON THE WASAGA ROW. Its published dates —
"applications up to January 23, 2026" and "reimbursement forms by July 23, 2026" — are BOTH IN THE
PAST as of 2026-08-20. The findings file quotes them as live because that is what the page says;
writing them into a served field as though the window were open would tell a family in August to
meet a deadline that closed in January. The row states the annual shape and dates the season it
saw, which is true before and after the next season opens. This is the same defect W0 Part 2
caught on the TTC Fair Pass row ("a row can be factually right and still be wrong on the day
someone reads it").

Run from project root:  python3 scripts/add_r1_sibling_analogue_rows.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V = "2026-08-20"

NEW_PROGRAMS = [
    {
        "program_id": "prog_tps_vulnerable_person_registry",
        "name": "Vulnerable Persons Registry (Toronto Police Service)",
        "short_name": "TPS Vulnerable Persons Registry",
        "plain_language_summary": (
            "You can tell Toronto police in advance, for free, what an officer would need to know if "
            "they ever meet the person you care for in a crisis — what behaviours to expect, what "
            "calms them, who to call. Dispatchers see it when they are sent to that person. Two "
            "things Toronto does differently from every neighbouring registry, and both catch "
            "people out. YOU CANNOT FINISH THE REGISTRATION ONLINE: after you submit, police email "
            "you to come IN PERSON to your local Division with government photo ID and proof you "
            "are the guardian or hold power of attorney, and the record is not on the registry "
            "until you do. And the entry is DELETED AFTER TWO YEARS if nothing is updated — police "
            "say they will try to warn you, the form's own privacy text does not promise it."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "single_tier",
        "administering_body": "Toronto Police Service",
        "program_type": "service_eligibility_gateway", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No diagnosis requirement and no income test — it turns on RISK, not on a label. "
            "Verbatim from the live form: 'Not all persons living with these conditions need be "
            "registered - only if the individual, their family member or their support person "
            "believes that their condition affects their cognitive ability, their behaviour could "
            "be perceived as violent, they may pose a danger to themselves or others or are likely "
            "to be reported missing.' WHO MAY SUBMIT, verbatim: 'The information will only be "
            "accepted if it is entered by the vulnerable person named in the record, their parent "
            "or guardian or a person with power of attorney or similar authority over the "
            "individual.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "periodic", "renewal_interval_years": "2",
        "legislation_reference": "",
        "overview_url": "https://www.tps.ca/services/vulnerable-persons-registry/",
        "amount_url": "", "eligibility_url": "",
        "apply_url": "https://core.tps.ca/dors/startreport/100001500/101865500",
        "contact_url": "", "action_url": "https://core.tps.ca/dors/startreport/100001500/101865500",
        "alt_action_urls": "", "appeal_window": "", "retroactive_window": "",
        "funding_period_rules": (
            "Entries EXPIRE two years after registration. Verbatim: 'Entries on the Vulnerable "
            "Person Registry are set to expire 2 years after a person has been entered onto the "
            "system.' Toronto Police say they will attempt to make contact before expiry; the "
            "form's own privacy text is blunter — 'If no update to the record has been submitted "
            "within two years the record will be deleted from the system.' Treat the renewal as "
            "yours to diarise."),
        "program_mechanics": (
            "THREE STEPS, AND THE SECOND IS WHERE REGISTRATIONS DIE. (1) Submit the online form. "
            "(2) Police email you to attend your local Division IN PERSON with government photo ID "
            "plus proof of guardianship or power of attorney — the record is not live until this "
            "is done. (3) It is then visible to dispatchers and responding officers. A paper "
            "'Vulnerable Persons Registry Occurrence Form' can be taken to a Division instead. "
            "YOU CANNOT EDIT OR REMOVE IT ONLINE, verbatim: 'If you wish to change the information "
            "or want to remove the entry from the registry, please visit the police station to "
            "file a supplemental report.' DATA SHARING IS WIDER THAN FAMILIES EXPECT — the form's "
            "privacy policy says the information 'may be accessible to other police agencies upon "
            "request', may be shared with 'Toronto Fire Services, Toronto Paramedic Services or "
            "other police organizations', and 'may also be shared with organizations such as media "
            "and public transit organizations in cases where a Vulnerable Person has been reported "
            "missing.'"),
        "last_verified_date": V, "confidence": "high",
        "notes": (
            "SIBLING-ANALOGUE FIND (R1, 2026-08-20). Four of six covered areas carried a vulnerable-"
            "person registry and Toronto did not; the diff flagged it and verification confirmed "
            "the gap. Siblings: prog_mississauga_vulnerable_person_registry, "
            "prog_hrps_vulnerable_person_registry (Halton), prog_yrp_vulnerable_person_registry "
            "(York), prog_barrie_vulnerable_person_registry. CHANNEL: www.tps.ca returns HTTP 403 "
            "to WebFetch AND a challenge page through r.jina.ai; both were disbelieved as "
            "bot-blocking per url-freshness-bot-block-false-negatives and the page was read in a "
            "real browser, where it renders fully. UPTAKE IS DOCUMENTED AS VERY LOW: Toronto's "
            "Ombudsman investigated in 2024 and found the registry had 'failed to do its job', "
            "with roughly 305 people registered four years after launch, because it was not "
            "promoted and nobody owned it. That is context for a caregiver deciding whether "
            "officers will actually see it — carried here rather than in the served prose because "
            "it is about the institution, not about how to apply. NOT DUPLICATED: Hamilton has NO "
            "free police registry — HPS delegates to MedicAlert Connect Protect, a PAID "
            "subscription; recorded as a shape difference in the findings file, not authored."),
    },
    {
        "program_id": "prog_peel_public_health_dental_children",
        "name": "Preventive Dental Services for Children — Peel Public Health",
        "short_name": "Peel Public Health children's dental",
        "plain_language_summary": (
            "If the child you care for is 17 or under, lives in Peel, and the dentist is simply out "
            "of reach financially, Peel Public Health's own dental staff will clean their teeth, "
            "seal the molars and apply fluoride — free, with no programme to join first and no "
            "diagnosis test. Peel is also where you enrol a child in Healthy Smiles Ontario, the "
            "provincial card a regular dentist bills for fillings and emergencies. THE SENTENCE "
            "MOST FAMILIES GET WRONG, verbatim from the Region: 'Households with dental insurance "
            "or the Canadian Dental Care Plan can still enroll in Healthy Smiles Ontario.' Having "
            "coverage does not disqualify you."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Region of Peel — Peel Public Health (Health Services)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "household_income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No diagnosis gate. Affordability-screened, NOT document-tested — no income threshold "
            "is published. Verbatim: 'Children may qualify for preventive dental services if: They "
            "live in Peel. They are 17 years and younger. The cost of going to the dentist is too "
            "expensive for the family.' Healthy Smiles Ontario, the separate provincial card Peel "
            "enrols you in, is 'a government funded dental program that provides free dental "
            "services for eligible children 17 years and younger.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Free. Covers, verbatim: 'Dental cleaning · Pit and fissure sealants · Professionally "
            "applied topical fluoride', plus oral-health education, delivered by Peel Public Health "
            "dental staff 'free of charge'. ⚠ The Healthy Smiles EMERGENCY AND ESSENTIAL SERVICES "
            "stream is rationed and the Region says so plainly: 'Children enrolled in this stream "
            "are covered for 6 months' and 'Each child can enroll up to a maximum of 3 times in "
            "their lifetime.' Three uses, ever."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://peelregion.ca/children-parenting/childrens-dental-health/preventive-dental-services",
        "amount_url": "", "eligibility_url": "", "apply_url": "", "contact_url": "",
        "action_url": "", "alt_action_urls": "", "appeal_window": "", "retroactive_window": "",
        "funding_period_rules": (
            "NOTHING IS RETROACTIVE, verbatim: 'Dental services received before approval will not "
            "be reimbursed.' And there is a HARD 20-BUSINESS-DAY CLOCK on returning the Parent "
            "Notification Form after a school dental screening flags urgent need."),
        "program_mechanics": (
            "Two clinics, verbatim: Brampton East Dental Clinic, 10 Peel Centre Drive, Suite A, "
            "Suite 101, Brampton ON L6T 4B9; and the Fairview clinic, Parkways West Plaza, 325 "
            "Central Parkway W., Unit 21, Mississauga. Book on 905-799-7700 or 1-888-919-7800. "
            "⚠ NOT EVERY DENTIST TAKES THE HEALTHY SMILES CARD — 'Ask your dentist if they accept "
            "Healthy Smiles Ontario'; Peel Public Health will help find one by phone."),
        "last_verified_date": V, "confidence": "high",
        "notes": (
            "SIBLING-ANALOGUE FIND (R1, 2026-08-20). Five of six covered areas carried public or "
            "community dental and Peel carried only its Ontario Works emergency streams; the direct "
            "sibling is prog_york_public_health_dental_clinics (children 0-17). CHANNEL: browser, "
            "three peelregion.ca pages with real bodies. DISABILITY-RELEVANCE: this is "
            "affordability-gated with no disability gate, and it clears the inclusion rule the same "
            "way prog_hamilton_adult_dental_clinic and the Toronto and York public-health dental "
            "rows already do — dental is a chronically unmet need for this population and ODSP "
            "dental coverage for dependants is thin. The interaction with "
            "prog_peel_disability_additional_benefits belongs on a future pass. ⚠ NOT ESTABLISHED: "
            "whether Peel Public Health delivers any CLINICAL dental stream for uninsured adults "
            "18-64 as Hamilton and Toronto do — the Region's adult page is written around the 65+ "
            "OSDCP. On the phone ledger; it does not block this children's row."),
    },
    {
        "program_id": "prog_simcoe_housing_retention",
        "name": "Housing Retention Program (County of Simcoe)",
        "short_name": "Simcoe Housing Retention Program",
        "plain_language_summary": (
            "If you are behind on rent, mortgage or utilities anywhere in Simcoe County — or you "
            "have found somewhere affordable and cannot cover first or last month's rent, or the "
            "move itself — the County can pay it once, directly to the landlord, the utility or the "
            "moving company. It is a grant, not a loan. YOU APPLY BY PHONE, NOT ONLINE: a "
            "caseworker takes the application and decides on the call, so have the N4, your income "
            "figures and the landlord's details in front of you before you dial."),
        "jurisdiction": "local_on",
        "serves_municipalities": ("Barrie|Orillia|Wasaga Beach|Collingwood|Clearview|Midland|"
                                  "Penetanguishene|Tiny|Tay|Springwater|Bradford West Gwillimbury|"
                                  "New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|Oro-Medonte|"
                                  "Ramara|Severn"),
        "administering_tier": "region",
        "administering_body": ("County of Simcoe — Social Housing, funded through the provincial "
                               "Homelessness Prevention Program; Empower Simcoe is a named intake partner"),
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "household_income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No diagnosis gate — need- and income-based. ODSP MATTERS HERE AND IS NAMED: recipients "
            "of social assistance qualify, with ODSP recipients on basic needs explicitly named for "
            "the First Month's Rent stream, and the programme also serves 'individuals and families "
            "with low-income (non-social application)'. Arrears help is aimed at people who have "
            "been ISSUED AN N4 and are facing eviction, and total housing costs must be sustainable "
            "against monthly income. ⚠ UNLIKE TORONTO, SIMCOE DOES NOT SPLIT THE DOOR: Toronto "
            "sends OW/ODSP recipients to its Housing Stabilization Fund and everyone else to the "
            "Rent Bank. Here one programme serves both, so there is no wrong door to pick."),
        "typical_annual_value_low": "1500", "typical_annual_value_high": "3500",
        "typical_annual_value_notes": (
            "Verbatim: 'up to $1,500 within a 24-month period' for singles and couples; 'up to "
            "$3,500 within a 24-month period' for families. ⚠ THAT CAP IS COMBINED ACROSS ALL THE "
            "INTERVENTIONS, not per intervention — spending it on arrears this winter leaves "
            "nothing for a move next year. Covers first month's rent, last month's rent, rental and "
            "mortgage arrears, utility arrears, and moving and storage costs."),
        "application_lifecycle": "periodic", "renewal_interval_years": "2",
        "legislation_reference": "",
        "overview_url": "https://www.simcoe.ca/residents/housing/housing-retention-program/",
        "amount_url": "", "eligibility_url": "", "apply_url": "", "contact_url": "",
        "action_url": "", "alt_action_urls": "", "appeal_window": "", "retroactive_window": "",
        "funding_period_rules": (
            "The $1,500 / $3,500 ceiling runs on a ROLLING 24-MONTH WINDOW and is shared across "
            "every stream — the same structural trap carried on prog_hamilton_housing_emergency_fund."),
        "program_mechanics": (
            "PHONE INTAKE, verbatim: 'Call 705-722-3132 ext. 1833 to complete an application over "
            "the phone.' Second route, and it matters for this population because the agency is one "
            "families already know: Empower Simcoe, 705-739-0485, housingcalls@empowersimcoe.ca. "
            "⚠ FUNDS ARE ISSUED TO THIRD PARTIES, NEVER TO YOU — landlord, utility or moving "
            "company. Do not plan on receiving cash."),
        "last_verified_date": V, "confidence": "high",
        "notes": (
            "SIBLING-ANALOGUE FIND (R1, 2026-08-20). Five of six covered areas carried a rent bank "
            "or housing-stability fund and Simcoe carried none — siblings prog_toronto_rent_bank, "
            "prog_peel_housing_stability, prog_halton_housing_stability_fund, the York equivalent "
            "and prog_hamilton_housing_emergency_fund. ⚠ UNRESOLVED, on the phone ledger: which "
            "door a family should actually use. The County page names County caseworkers; Empower "
            "Simcoe's own site presents itself as an intake route for the Housing Retention Fund. "
            "The two have not been reconciled, so the row gives both numbers rather than choosing."),
    },
    {
        "program_id": "prog_wasaga_snow_removal_assistance",
        "name": "Snow Removal Financial Assistance Program — Town of Wasaga Beach",
        "short_name": "Wasaga Beach snow removal grant",
        "plain_language_summary": (
            "If you own and live in your Wasaga Beach home and cannot clear your own driveway "
            "because of a permanent mobility disability — or you are 65+ and on the Guaranteed "
            "Income Supplement — the Town pays you back up to $400 a winter for hiring someone to "
            "do it. YOU PAY FIRST AND CLAIM AFTER, so plan the cash flow. It runs season by season "
            "with an application deadline in JANUARY and a receipts deadline the following JULY, "
            "and the Town does not arrange the contractor — you hire and it reimburses."),
        "jurisdiction": "local_on", "serves_municipalities": "Wasaga Beach",
        # `city` is the schema's value for a lower-tier municipality — matches
        # prog_brampton_snow_removal_assistance, prog_innisfil_fair, prog_collingwood_affordable_rec.
        "administering_tier": "city",
        "administering_body": "Town of Wasaga Beach — Treasury / Finance",
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "⚠ THIS IS A MOBILITY GATE, NOT A DISABILITY GATE, and the difference decides most "
            "applications. Verbatim: 'eligible low-income older adults (65+ years of age) OR a "
            "person who have been permanently confined to a wheelchair, restricted to the permanent "
            "use of crutches or braces, or otherwise be permanently disabled in such a way as to "
            "restrict physical mobility'. Developmental disability, autism, mental-health "
            "disability and episodic conditions are OUTSIDE it — the same trap already carried on "
            "prog_brampton_snow_removal_assistance. NO AGE FLOOR on the disability route. The other "
            "conditions, verbatim: 'Own and occupy the property on which the application is made, "
            "with direct driveway access to a municipally assumed road · Not have claimed a credit "
            "on any other property for the same winter season · Not live in a condominium dwelling "
            "whereby all snow removal is the direct responsibility of the condominium corporation · "
            "Not have an able-bodied person capable of removing snow from the property residing at "
            "the address'. The separate 65+ route requires being 'in receipt of the monthly "
            "qualified Guaranteed Income Supplement (GIS)'."),
        "typical_annual_value_low": "", "typical_annual_value_high": "400",
        "typical_annual_value_notes": "Verbatim: 'Qualifying applicants will receive a grant of up to $400.'",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.wasagabeach.com/programs-services/roads",
        "amount_url": "", "eligibility_url": "", "apply_url": "", "contact_url": "",
        "action_url": "", "alt_action_urls": "", "appeal_window": "", "retroactive_window": "",
        "funding_period_rules": (
            "RUNS SEASON BY SEASON, and the deadlines are the thing to diarise. In the most recent "
            "published season the application closed 23 January 2026 and reimbursement forms were "
            "due 23 July 2026; the Town has not yet published the next season's dates, so confirm "
            "them before relying on the pattern. If your provider demands payment up front you may "
            "submit the reimbursement form early. Funding is conditional — the Town's own wording "
            "is 'available while program funding remains in place.'"),
        "program_mechanics": (
            "⚠ THE TOWN FUNDS THE GRANT BUT DOES NOT ARRANGE THE CONTRACTOR, verbatim: 'The Town of "
            "Wasaga Beach only provides the financial assistance for clearing snow from driveways, "
            "not the service.' You hire, you pay, you claim; a cash receipt per occurrence is the "
            "preferred proof. The application PDF is linked from the Roads page; return it by mail, "
            "in person at 30 Lewis Street, or scanned to financemanager@wasagabeach.com. Inquiries: "
            "Finance Manager, 705-429-3844."),
        "last_verified_date": V, "confidence": "high",
        "notes": (
            "SIBLING-ANALOGUE FIND (R1, 2026-08-20). Four of six covered areas carried snow or "
            "windrow assistance and Simcoe carried none of any kind. CHANNEL: browser — the Roads "
            "page's answers are collapsed accordions and are not in the plain-text extraction; they "
            "were read from the accessibility tree. ⚠ THE TENSE RULE APPLIES AND WAS APPLIED: the "
            "page's dates (apply by 2026-01-23, receipts by 2026-07-23) are BOTH IN THE PAST as of "
            "2026-08-20, so the served prose states the annual shape and dates the season it saw "
            "rather than presenting a closed window as open. Same defect class as the TTC Fair Pass "
            "row W0 Part 2 caught. ⚠ NOT ESTABLISHED: the income threshold on the DISABILITY route "
            "— the page publishes 'low-income' for the 65+/GIS route and no income test for the "
            "disability route, and the application PDF body was never opened. On the phone ledger; "
            "closes by opening the fillable PDF or calling 705-429-3844. VERIFIED ABSENCE recorded "
            "alongside this row: the City of Barrie clears no driveway windrows and runs no "
            "municipal snow-clearing subsidy."),
    },
]

NEW_RESOURCES = [
    {
        "resource_id": "loc_chs_newmarket",
        "name": "Canadian Hearing Services — Newmarket (York Region)",
        "short_name": "CHS Newmarket",
        "plain_language_summary": (
            "Canadian Hearing Services has a clinic on Yonge Street in Newmarket for hearing tests, "
            "hearing-aid consultations and follow-up, Monday to Friday. Two things decide whether "
            "it is affordable: THE HEARING TEST IS FREE ONLY AT 55 AND OVER — under 55 it costs "
            "$80, which is most of the people we serve — and TESTING STARTS AT AGE 5, not at any "
            "age. CHS's wider services (counselling, ASL classes, interpreting, employment support) "
            "are organisational rather than necessarily delivered from this room, so ask when you "
            "book. No referral needed."),
        "resource_type": "service_provider", "jurisdiction": "local_on",
        "geography_type": "municipality",
        "serves_municipalities": ("Vaughan|Markham|Richmond Hill|Newmarket|Aurora|King|"
                                  "East Gwillimbury|Georgina|Whitchurch-Stouffville"),
        "service_system_region": "York Region", "administers_programs": "",
        "parent_org": "Canadian Hearing Services",
        "address": "Yonge Street, Newmarket, ON",
        "phone": "1-866-518-0000",
        "overview_url": "https://www.chs.ca/contact/locations/newmarket-york-region",
        "intake_url": "", "contact_url": "",
        "last_verified_date": V, "confidence": "medium",
        "notes": (
            "SIBLING-ANALOGUE FIND (R1, 2026-08-20). Four of six covered areas carried a hearing or "
            "Deaf-serving body and York carried none — siblings loc_chs_mississauga (Peel), "
            "loc_bob_rumball_toronto, loc_bob_rumball_milton and loc_deaf_access (Simcoe). TTY "
            "1-877-215-9530. Emergency interpreting is ORGANISATIONAL, not from this clinic: "
            "urgent@chs.ca or text 416-712-6637. ⚠ WRITE THIS ROW FROM THE OPERATOR'S PAGE, NEVER "
            "FROM 211 — the Peel sibling already carries four corrections against its directory "
            "record (suite number, 'most programs are free', 'all ages', catchment) and the same "
            "four traps apply here. CONFIDENCE MEDIUM, matching the Peel sibling: the page "
            "publishes services and price but no eligibility document, and the relationship between "
            "this clinic and CHS's non-clinical programmes in York is not stated on the operator's "
            "own surface. Extra fees apply for employment-related tests, reports or applications."),
    },
]


def append(path, rows, key):
    with path.open(encoding="utf-8", newline="") as f:
        rdr = csv.DictReader(f)
        fields = rdr.fieldnames
        existing = {r[key] for r in rdr}
    fresh = [r for r in rows if r[key] not in existing]
    if not fresh:
        print(f"  {path.name}: nothing new")
        return
    for r in fresh:
        unknown = set(r) - set(fields)
        if unknown:
            raise SystemExit(f"{path.name}: {r[key]} has fields not in the schema: {sorted(unknown)}")
    with path.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        for r in fresh:
            w.writerow({k: r.get(k, "") for k in fields})
    print(f"  {path.name}: +{len(fresh)} rows")


if __name__ == "__main__":
    print("R1 sibling-analogue batch — the five verified gaps")
    append(ROOT / "data" / "programs.csv", NEW_PROGRAMS, "program_id")
    append(ROOT / "data" / "local_resources.csv", NEW_RESOURCES, "resource_id")
