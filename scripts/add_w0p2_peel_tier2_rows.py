#!/usr/bin/env python3
"""
add_w0p2_peel_tier2_rows.py — THE REGION OF PEEL, TIER 2 (one-shot, idempotent).

Companion to add_w0p2_peel_rows.py (tier 1) and apply_w0p2_peel_edits.py. Source of truth:
notes/w0p2_pool/peel/tier2_shelf.md and the four cluster files under
notes/w0p2_pool/peel/_verify/. The shelf was verified live on 2026-08-20, which is the date
this script was written, so nothing here is a stale carry-forward. Where a URL, a title or a
price was re-touched in this pass the re-check is named on the row.

WHY TIER 2 SHIPS NOW. Tier 1 stopped at 72,000 real tokens per slice under owner decision "A".
Session R1 raised the band as a declared change — slice warn 90,000 / fail 120,000, served
prefix warn 360,000 / fail 400,000 (see the block on SIZE_FAIL_SLICE_TOKENS in
scripts/validate_data.py). Peel is the deepest slice in the system, so this batch is written
tight: the evidence record lives in `notes`, which the slice renderer does NOT serve, and the
caregiver-facing content lives in the served fields.

ID FREEZE — Peel's own §15d lesson was that ids re-pointed mid-critique and dangled every
citation. These ids are frozen. Every one maps to the shelf item NAME it was verified under:

  prog_mississauga_nstal              = "Next Step to Active Living — Mississauga adult day programme" (§1, P043)
  prog_mississauga_sauga_stroke_breakers = "Sauga Stroke Breakers" (§1, P048)
  prog_mississauga_therapeutic_recreation = "Mississauga Therapeutic Recreation" (§1, P047)
  prog_brampton_multisensory_room     = "Multi-Sensory Room, Paul Palleschi Recreation Centre" (§1, P063)
  prog_caledon_snoezelen_room         = "Snoezelen Room at the Caledon Centre for Recreation and Wellness" (§1, P069)
  prog_miway_sunflower                = "Hidden Disabilities Sunflower Program, MiWay" (§1, P004)
  prog_magnuscards_peel               = "MagnusCards — Brampton Transit and TransHelp" (§1, P005)
  prog_erinoak_adrs                   = "ErinoakKids Assistive Devices Resource Service" (§1, P240)
  prog_erinoak_transitions            = "ErinoakKids Transitions Services" (§1, P241)
  prog_erinoak_preschool_speech_language = "ErinoakKids Preschool Speech and Language" (§1, P194)
  prog_erinoak_oap_delivery           = "ErinoakKids as an OAP delivery agency" (§1, P198)
  prog_kerrys_online_safety_gaming    = "Online Safety and Video Gaming, Kerry's Place" (§1, P040)
  prog_pirs                           = "Peel Inclusion Resource Services (PIRS)" (§4 item 10, P119)
  prog_mississauga_library_homebound  = "Mississauga Library — Homebound" (§2 Libraries, P050)
  prog_brampton_library_vls           = "Brampton Library — Visiting Library Service" (§2 Libraries, P065)
  prog_caledon_library_vls            = "Caledon Public Library — Visiting Library Service" (§2 Libraries, P071)
  loc_oh_athome_peel_halton           = "A Peel-specific Ontario Health atHome provider row" (§4 item 11)
  loc_snapso                          = "SNAPSO (Special Needs Adult Program Services Organization)" (§2, P086)
  loc_wheretostart                    = "WhereToStart.ca" (§2, P188)
  loc_everymind                       = "EveryMind Mental Health Services" (§2, P130)
  loc_icds_peel                       = "Infant and Child Development Services Peel" (§2, P120)

DELIBERATELY NOT SHIPPED, and why (the long form is in the build report):
  · Kerry's Place's four Ontario-Wide axis-3 workshops (P038, L09, L11, L12) — their own
    `location` taxonomy says Ontario-Wide. A local_on row spanning every area fails shard
    classification; a core row rewrites every user's prefix. NOT a Peel filing. Core decision.
  · prog_oap_foundational_family_services — province-wide by construction ("regardless of where
    you live"). Core, not Peel.
  · Peel Infant-Parent Program (PIPP), §4 item 9 — verified first-party in this pass and it
    FAILS the disability-relevance rule, not the six-test bar. Its eligibility is caregiver
    distress plus a child under 3; there is no disability or developmental-delay gate anywhere
    on it. Routing knowledge, carried on prog_peel_earlyon_resource_consultant and on
    loc_wheretostart. See apply_w0p2_peel_tier2_edits.py.
  · Every §3 do-not-ship hold (P070, P136, P037/P273, P135, P279, P281, P089, P095, P150, P155,
    P145, the duplicates, P175, P271, Brampton parking issuance, the Brampton inclusion-camp
    fee range whose source 404s, "GOALS", Karis "Respect, Disrespect & Abuse").
  · §4 residue items 1-8, 12, 13 — still open. They are OPEN RESEARCH, not verified budget
    deferrals, and this pass did not take them to the six-test bar.

Run from project root:  python3 scripts/add_w0p2_peel_tier2_rows.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"

NEW_PROGRAMS = [
    # ───────── MISSISSAUGA'S THERAPEUTIC-RECREATION STACK. Peel carried NO adult day programme
    # ───────── at all before this batch. Three rows, parent first in the reading but filed in
    # ───────── the order the shelf ranked them.
    {
        "program_id": "prog_mississauga_nstal",
        "name": "Next Step to Active Living (NSTAL) — City of Mississauga",
        "short_name": "NSTAL adult day program (Mississauga)",
        "plain_language_summary": (
            "An adult day program for people living with an acquired physical disability — "
            "Parkinson's, MS, stroke and conditions like them — run by the City of Mississauga at "
            "Huron Park Recreation Centre. It runs all year in four sessions, and you can join "
            "part-way through a session with the fees prorated, so a diagnosis in March does not "
            "mean waiting until September. TWO THINGS TO CHECK BEFORE YOU CALL: it is not for "
            "someone whose primary diagnosis is Alzheimer's or another dementia, and a physician or "
            "allied health professional has to complete the referral — you cannot self-refer. "
            "Halton residents are eligible too. Dawn Pech, 905-615-4820 ext. 2294."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga",
        "administering_tier": "city",
        "administering_body": "City of Mississauga — Recreation and Culture (Therapeutic Recreation)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "21", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "Verbatim: 'Next Step to Active Living (NSTAL) is an adult day program for persons with "
            "an acquired physical disability.' Criteria, verbatim: 'Age 21 or older with a primary "
            "diagnosis of an acquired physical disability including but not limited to Parkinson's "
            "Disease, Multiple Sclerosis, and stroke.' ⚠ EXCLUSION, verbatim: 'This program is not "
            "suitable for individuals with a diagnosis of Alzheimer's Disease or other dementias.' "
            "⚠ CATCHMENT IS CROSS-BOUNDARY, verbatim: 'A resident of Mississauga or Halton region' — "
            "a Halton family can attend a City of Mississauga programme here, which is unusual and "
            "which nothing else in Layer 1 would tell them."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "PHONE for the rate. Verbatim: 'Registration is required with fees calculated on a per "
            "activity basis. Activity fees are calculated each session, which varies in length. "
            "Scheduled payments are available and there is no drop-in.' No dollar figure is "
            "published anywhere on the page. Ask Dawn Pech, 905-615-4820 ext. 2294: what does a "
            "typical session cost, what is the per-activity rate, and does ActiveAssist "
            "(prog_mississauga_activeassist) reduce it."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/next-step-to-active-living/",
        "amount_url": "",
        "eligibility_url": "https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/next-step-to-active-living/",
        "apply_url": "https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/next-step-to-active-living/",
        "contact_url": "https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/next-step-to-active-living/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Huron Park Recreation Centre, 830 Paisley Blvd. W., Mississauga. Dawn Pech, Program "
            "Coordinator, dawn.pech@mississauga.ca, 905-615-4820 ext. 2294, weekdays 8:30-4:30. "
            "⚠ THE PAGE PRINTS THE NUMBER TWICE AND ONE INSTANCE IS A TYPO ('905-6915-4820'). Use "
            "905-615-4820. Do not 'correct' it the other way. Application is made through "
            "centralregistry.ca — the same Mississauga-side central registry that sits behind "
            "several Peel food and support programmes (905-281-4443 ext 122). "
            "⚠ FILED PEEL-ONLY DELIBERATELY. The published catchment includes Halton, but no "
            "program row in Layer 1 spans two service areas today and this batch is not the place "
            "to become the first. The Halton eligibility is quoted in diagnosis_gate_notes so it "
            "reaches an answer; a Halton filing of the same programme is a one-line follow-up. "
            "PAIRS WITH: A.D.A.P.T. on prog_brampton_inclusion_integration (Brampton, 21+) and "
            "SNAPSO (loc_snapso, Brampton/Caledon, 21+, $90/day) — with those three Peel now has "
            "an adult day-programme answer in all three municipalities. "
            "Own page 200 LOADED-OK 2026-08-20, re-checked the same day for this build ('acquired "
            "physical disability' present)."),
        "action_url": "https://www.centralregistry.ca/", "appeal_window": "", "retroactive_window": "",
        "alt_action_urls": "",
        "funding_period_rules": (
            "Verbatim: 'The program runs year-round organized into four annual sessions: winter, "
            "spring, summer, and fall' and 'Sessions vary in length from 8 to 12 weeks.' Mid-session "
            "entry is allowed, verbatim: 'Admission to the program can occur at any time throughout "
            "a session with fees prorated based on the number of days remaining in the session.'"),
        "program_mechanics": (
            "Referral is the gate, verbatim: 'Completion of the Referral for participation which can "
            "be completed by a physician or allied health professional.' Then registration with "
            "per-activity fees; scheduled payments available; no drop-in. Apply through "
            "centralregistry.ca."),
    },
    {
        "program_id": "prog_mississauga_sauga_stroke_breakers",
        "name": "Sauga Stroke Breakers — City of Mississauga",
        "short_name": "Sauga Stroke Breakers",
        "plain_language_summary": (
            "A City of Mississauga programme for stroke survivors working on mobility and "
            "independence, at Mississauga Valley Community Centre. It is for adults who are "
            "medically stable and who manage personal care and decisions independently or with "
            "minimal help — so it sits after rehab, not instead of it. You start with a meet-and-"
            "greet, an intake interview and a tour, and you will need a physician or medical "
            "professional to sign a referral form. Participants bring their own lunch and arrange "
            "their own transport. terri.dale@mississauga.ca, 905-615-4670 ext. 8282."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga",
        "administering_tier": "city",
        "administering_body": "City of Mississauga — Recreation and Culture (Therapeutic Recreation)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "Verbatim: 'Sauga Stroke Breakers (SSB) is a program that gives stroke survivors the "
            "chance to work on improving their mobility and independence.' The four criteria, "
            "verbatim: '18 years of age or older · Medically stable · Stroke survivor · Independent "
            "or requires minimal assistance in personal care and decision-making.' Diagnosis-gated "
            "on stroke specifically — not a general physical-disability programme."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "PHONE — no cost is published on the page. Ask on the intake call (905-615-4670 ext. "
            "8282), and ask at the same time whether ActiveAssist "
            "(prog_mississauga_activeassist) applies."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/sauga-stroke-breakers/",
        "amount_url": "",
        "eligibility_url": "https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/sauga-stroke-breakers/",
        "apply_url": "https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/sauga-stroke-breakers/",
        "contact_url": "https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/sauga-stroke-breakers/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Mississauga Valley Community Centre, 1275 Mississauga Valley Blvd. Terri Dale, "
            "terri.dale@mississauga.ca, 905-615-4670 ext. 8282. Residency is not published as a "
            "bar — do not assert one either way. Own page 200 LOADED-OK 2026-08-20 and re-checked "
            "the same day for this build ('Stroke survivor' present). Parent stream: "
            "prog_mississauga_therapeutic_recreation."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "",
        "program_mechanics": (
            "Live intake, verbatim: 'A meet and greet with an intake interview, facility tour, and "
            "opportunity to ask questions will be scheduled with program staff.' Consent and a "
            "physician / medical-professional referral form are required. Participants bring their "
            "own lunch and arrange their own transport — plan TransHelp (prog_peel_transhelp) or "
            "MiWay around it."),
    },
    {
        "program_id": "prog_mississauga_therapeutic_recreation",
        "name": "Therapeutic Recreation programs — City of Mississauga",
        "short_name": "Mississauga Therapeutic Recreation",
        "plain_language_summary": (
            "Mississauga's land and water therapeutic programs are the middle rung nobody tells you "
            "about: gentler than a regular fitness class, and open without a disability label. The "
            "City's own wording is 'anyone who requires gentle fitness, is living with chronic "
            "disease, or recovering from an injury or surgery' — arthritis, diabetes, heart "
            "conditions, and a Warm Water Fibromyalgia stream by name. It is the parent of two "
            "programmes that ARE diagnosis-gated: Next Step to Active Living and Sauga Stroke "
            "Breakers. If you have extended health coverage, ask your insurer first — some plans "
            "reimburse these."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga",
        "administering_tier": "city",
        "administering_body": "City of Mississauga — Recreation and Culture (Therapeutic Recreation)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Our land and water therapeutic programs are designed for anyone who requires "
            "gentle fitness, is living with chronic disease, or recovering from an injury or "
            "surgery. They are helpful after completing required rehabilitation or after being "
            "advised to be physically active by a doctor.' And: 'Safe and gentle classes help manage "
            "chronic pain and conditions. Programs build strength, stamina, and stability for those "
            "living with arthritis, diabetes, heart conditions, and more.' THE HOOK IS A CHRONIC "
            "CONDITION, NOT A DISABILITY LABEL — this reaches the person who falls between ODSP "
            "framing and a generic gym, and no referral or assessment is published."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Registered and drop-in fees are in the City's recreation catalogue. Worth knowing "
            "before you pay, verbatim from the City: 'Coverage varies depending on your insurance, "
            "you should check with your provider.' ActiveAssist "
            "(prog_mississauga_activeassist) reduces City recreation fees for low-income residents."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/",
        "amount_url": "",
        "eligibility_url": "https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/",
        "apply_url": "https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/",
        "contact_url": "https://www.mississauga.ca/recreation-and-sports/sports-and-activities/therapeutic/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Own page 200 LOADED-OK 2026-08-20, re-checked the same day for this build "
            "('Fibromyalgia' present). Twenty-four classes and five referral programmes published "
            "at verification. Children: prog_mississauga_adapted_programs. "
            "⚠ CARRY ONCE, CROSS-REFERENCE: the Snoezelen Pool Program and Sensory Friendly Swim "
            "appear on BOTH this page and the adapted-programs page. They are modelled on "
            "prog_mississauga_adapted_programs; do not duplicate them here."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "",
        "program_mechanics": "",
    },

    # ───────── PEEL'S THREE MUNICIPAL SENSORY FACILITIES. Layer 1 carried none as rows; tier 1
    # ───────── carried Brampton's and Caledon's as prose on prog_mississauga_adapted_programs.
    # ───────── Mississauga's Snoezelen Pool stays on that row. These two get their own.
    {
        "program_id": "prog_brampton_multisensory_room",
        "name": "Multi-sensory Room at Paul Palleschi Recreation Centre — City of Brampton",
        "short_name": "Brampton Multi-sensory Room",
        "plain_language_summary": (
            "A calm, low-stimulus room at Paul Palleschi Recreation Centre with light features, "
            "sounds and objects, which the City runs both as a drop-in and as a space you can rent. "
            "The drop-in runs in two bands — 6 months to 4 years, and age 14 and up — and the City "
            "describes it as a personalised sensory experience for people living with a disability. "
            "There is one route in for both uses: email inclusionprograms@brampton.ca. Neither the "
            "drop-in nor the rental rate is published, so ask when you email."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton",
        "administering_tier": "city",
        "administering_body": "City of Brampton — Recreation (Inclusion and Integration)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Sensory needs are met with calming light features, sounds, and objects in "
            "our new, comfortable, and relaxing sensory space.' Programmed use, verbatim: "
            "'Multi-Sensory Drop-In (6 months to 4 years, age 14+) — This therapeutic space will "
            "provide individuals living with a disability a personalized sensory input experience.' "
            "No diagnosis test and no assessment is published. ⚠ THE AGE STRING IS TWO BANDS, NOT A "
            "RANGE — a tots band of 6 months to 4 years and a separate 14-and-over band. There is "
            "no published drop-in for a child between 5 and 13."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "PHONE / EMAIL — neither the drop-in fee nor the rental rate is published anywhere on "
            "the City's pages. Ask inclusionprograms@brampton.ca, and ask whether the Accessibility "
            "Support Discount (prog_brampton_accessibility_support_discount) or ActiveAssist "
            "(prog_brampton_activeassist) applies."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusion-Integration.aspx",
        "amount_url": "",
        "eligibility_url": "https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusive-Registered-and-Drop-in-Programs.aspx",
        "apply_url": "https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusion-Integration.aspx",
        "contact_url": "https://www.brampton.ca/EN/residents/Recreation/Programs-Activities/Pages/Inclusion-Integration.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Paul Palleschi Recreation Centre, Brampton. Route for both drop-ins and rentals, "
            "verbatim: 'For information about drop-ins and rentals email "
            "inclusionprograms@brampton.ca.' 311 / 905-874-2000 for registration help. "
            "Both URLs re-loaded 200 with real bodies 2026-08-20 for this build; the City page "
            "spells it 'Multi-sensory Room at Paul Palleschi Recreation Centre' and the drop-in "
            "listing spells it 'Multi-Sensory Drop-In' — that inconsistency is the City's. "
            "⚠ THE CITY'S WORD 'new' IS NOT CARRIED INTO ANY SERVED SENTENCE except inside the "
            "verbatim quote — an undated 'new' goes stale the moment it is repeated as ours. "
            "PEEL HAS THREE MUNICIPAL SENSORY FACILITIES: this one, Mississauga's Snoezelen Pool "
            "(prog_mississauga_adapted_programs) and Caledon's Snoezelen Room "
            "(prog_caledon_snoezelen_room). Brampton's is the only one with no published price."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_caledon_snoezelen_room",
        "name": "Snoezelen Room at the Caledon Centre for Recreation and Wellness",
        "short_name": "Caledon Snoezelen Room (CCRW)",
        "plain_language_summary": (
            "A bookable low-stimulus sensory room in Bolton, $5.75 including HST for a 30-minute "
            "block — the only one of Peel's three municipal sensory spaces with a published price, "
            "and no residency restriction is published, so a Brampton or Mississauga family can "
            "book it too. READ THIS BEFORE YOU GO: the room is NOT staffed while you use it. The "
            "person using it must be accompanied the whole time by a parent, guardian or support "
            "person and may never be left alone, and the support person has to complete a short "
            "orientation before the first visit. Book in person or by phone through Recreation "
            "Customer Service, 905-584-2272 ext. 7327."),
        "jurisdiction": "local_on", "serves_municipalities": "Caledon",
        "administering_tier": "city",
        "administering_body": "Town of Caledon — Recreation (Support and Inclusion)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'The room is often used by individuals with disabilities, diverse sensory "
            "needs, or anyone who benefits from a low-stimulus, controlled setting.' No diagnosis "
            "test, no age gate, and NO RESIDENCY RESTRICTION IS PUBLISHED. "
            "⚠ THE ACCESS CONDITION IS A HARD ONE, verbatim: 'The room is not supervised by staff "
            "during use. Participants must always be accompanied by a parent, guardian, or support "
            "person and may not be left alone in the space. For the best experience, a one-to-one "
            "support ratio is recommended, although groups up to a maximum of four individuals may "
            "attend, if appropriate.' And: 'Before the first visit, support persons are required to "
            "complete a short orientation.' This is not respite — the caregiver stays."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Verbatim: 'The Snoezelen Room is available for $5.75 (HST included) per 30-minute time "
            "blocks.' Confirmed on the Town's own page 2026-08-20 and re-checked the same day for "
            "this build. Caledon's recreation fees are set annually by Council, so treat the figure "
            "as current-year and confirm on booking."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.caledon.ca/en/living-here/inclusive-recreation-services.aspx",
        "amount_url": "https://www.caledon.ca/en/living-here/inclusive-recreation-services.aspx",
        "eligibility_url": "https://www.caledon.ca/en/living-here/inclusive-recreation-services.aspx",
        "apply_url": "https://www.caledon.ca/en/living-here/inclusive-recreation-services.aspx",
        "contact_url": "https://www.caledon.ca/en/living-here/inclusive-recreation-services.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Caledon Centre for Recreation and Wellness (CCRW), Bolton. Booking, verbatim: "
            "'Reservation requests are made in person or by phone through Recreation Customer "
            "Service' — 905-584-2272 ext. 7327, recreation.inclusion@caledon.ca. The page is titled "
            "'Support and Inclusion'; 200 LOADED-OK 2026-08-20 and re-checked the same day for this "
            "build ('$5.75' present). "
            "HOURS, written so they are true in both windows: outside July and August the room is "
            "open Mon-Fri 09:00-19:00; in July and August the weekday windows narrow to 09:00-10:00 "
            "and 16:00-19:00. Weekends are 09:00-16:00 year-round. "
            "⚠ CAVEAT WORTH SAYING OUT LOUD BEFORE A FAMILY TRAVELS, verbatim: 'Equipment "
            "availability may vary from time to time due to maintenance, technical issues, or "
            "cleaning requirements. Not all sensory features may be available during every visit.' "
            "Sits alongside prog_caledon_support_inclusion (the Town's inclusion-support service)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "",
        "program_mechanics": "",
    },

    # ───────── TRANSIT: the two rows tier 1 could only carry as prose. Between them they cover
    # ───────── the invisible-disability population and the cognitive/autistic rider.
    {
        "program_id": "prog_miway_sunflower",
        "name": "Hidden Disabilities Sunflower Program — MiWay (Mississauga)",
        "short_name": "MiWay Sunflower lanyard",
        "plain_language_summary": (
            "A free lanyard you wear on MiWay to signal, without explaining yourself, that you may "
            "need a bit more help or a bit more time. There is no application, no diagnosis and no "
            "assessment — you collect one. MiWay's own wording names the carer explicitly: 'You or "
            "your carer can use your Sunflower to tell us about the additional help you may need.' "
            "Lanyards are at the Information Booth inside the City Centre Transit Terminal, or ask "
            "at miwayhelps@mississauga.ca. Brampton Transit and TransHelp are not participants — "
            "their equivalent is MagnusCards (prog_magnuscards_peel)."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga",
        "administering_tier": "city",
        "administering_body": "City of Mississauga — MiWay",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No gate at all. Verbatim: 'The Hidden Disabilities Sunflower lets us know that you may "
            "need some additional support. It is a discreet sign to indicate to people around you "
            "that you may need additional support, help or a little more time.' MiWay's own framing, "
            "verbatim: 'MiWay is joining the Sunflower Program to improve the customer experience "
            "for individuals with hidden disabilities through the creation of an inclusive "
            "environment that destigmatizes disabilities and ensures no individual feels "
            "overlooked.' ⚠ THE CARER IS NAMED IN THE PROGRAMME'S OWN WORDING, which is rare: 'You "
            "or your carer can use your Sunflower to tell us about the additional help you may need.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free. No fee, no application, no proof of diagnosis.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.mississauga.ca/miway-transit/travelling-with-us/accessible-services/",
        "amount_url": "",
        "eligibility_url": "https://www.mississauga.ca/miway-transit/travelling-with-us/accessible-services/",
        "apply_url": "https://www.mississauga.ca/miway-transit/travelling-with-us/accessible-services/",
        "contact_url": "https://www.mississauga.ca/miway-transit/travelling-with-us/accessible-services/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "miwayhelps@mississauga.ca · 905-615-4636 · 311 / 905-615-4311. Route, verbatim: "
            "'Lanyards are available at the Information Booth inside the City Centre Transit "
            "Terminal, or via Customer Service at miwayhelps@mississauga.ca' — a PHYSICAL pickup "
            "point, which is the operational fact a family needs and which no directory carries. "
            "Own page 200 LOADED-OK 2026-08-20 and re-checked the same day for this build "
            "('Sunflower' present, 9 occurrences). WHY THIS ROW EARNS ITS PLACE: every other "
            "disability transit row in Peel reaches people through MOBILITY framing. This one "
            "reaches the invisible-disability population — autism, cognitive difference, chronic "
            "illness, mental-health conditions — with no diagnosis test at all. Sits with "
            "prog_miway_support_person_fare, which carries the single-fare rule."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_magnuscards_peel",
        "name": "MagnusCards — Brampton Transit and TransHelp",
        "short_name": "MagnusCards (Brampton Transit · TransHelp)",
        "plain_language_summary": (
            "A free app that turns riding the bus into step-by-step picture cards, built for people "
            "with autism or other cognitive differences. Two Peel transit bodies publish their own "
            "decks: Brampton Transit has seven (fares and PRESTO, planning a trip, riding, "
            "transferring, riding with an accessibility device, riding safely, staying up to date) "
            "and TransHelp has six, including one on buying and using taxi vouchers and one on "
            "travelling beyond Peel's borders. Nothing to apply for and no cost. ⚠ MiWay does NOT "
            "publish MagnusCards decks — Mississauga's equivalent is the Sunflower lanyard."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton|Mississauga|Caledon",
        "administering_tier": "region",
        "administering_body": "City of Brampton (Brampton Transit) and Region of Peel (TransHelp), with Magnusmode",
        "program_type": "education", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism|intellectual_disability|developmental_disability",
        "diagnosis_gate_notes": (
            "No gate — a free public app. Verbatim: 'a free mobile app designed for those with "
            "autism or other cognitive special needs. It provides structured, step-by-step guidance "
            "with a game design to help teach a variety of life skills through free downloadable "
            "card decks.' The Region's own page, verbatim: 'supports new transit riders and "
            "passengers with autism and other cognitive special needs.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free app, free decks. No registration and no proof of diagnosis.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.brampton.ca/EN/residents/transit/Accessible-Service/Pages/MagnusCards.aspx",
        "amount_url": "",
        "eligibility_url": "https://www.brampton.ca/EN/residents/transit/Accessible-Service/Pages/MagnusCards.aspx",
        "apply_url": "https://www.brampton.ca/EN/residents/transit/Accessible-Service/Pages/MagnusCards.aspx",
        "contact_url": "https://www.peelregion.ca/transhelp/eligibility-categories-application-guidelines/accessible-public-transit-peel",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Brampton Transit Customer Service 905-874-2999; TransHelp 905-791-1015. Both pages 200 "
            "LOADED-OK 2026-08-20 and both re-checked the same day for this build ('MagnusCards' "
            "present on each). BRAMPTON'S SEVEN DECKS, verbatim: Fares and PRESTO · Planning Your "
            "Trip · How to Ride the Bus · How to Transfer Buses · Riding the Bus with Your "
            "Accessibility Device · Riding Safely · Staying Up To Date. TRANSHELP'S SIX, verbatim: "
            "Book a trip · Get ready on trip day · Ride TransHelp · Make a payment · Travel beyond "
            "Peel's borders · Buy and use taxi vouchers — the last one matches the live "
            "prog_peel_taxi_vouchers programme, which is good corroboration. "
            "⚠ MiWay IS NOT A PARTICIPANT. Do not generalise this to 'Peel transit'. Mississauga's "
            "analogue is prog_miway_sunflower. "
            "⚠ ALSO ON THE REGION'S PAGE: for CONVENTIONAL transit it routes Caledon residents to "
            "Caledon Community Services, because Caledon has no municipal conventional transit."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },

    # ───────── THE ERINOAKKIDS STACK, PART 2. Tier 1 shipped SmartStart, the Family Support Fund,
    # ───────── SSAH fund management, Independent Living and Respite. These four complete it.
    {
        "program_id": "prog_erinoak_adrs",
        "name": "Assistive Device Resource Service (ADRS) — ErinoakKids",
        "short_name": "ErinoakKids ADRS",
        "plain_language_summary": (
            "ErinoakKids assesses children for communication devices, writing aids and adapted "
            "switch access, and is an Assistive Devices Program authorizer for those device classes "
            "— which matters, because Ontario publishes no list of who can authorise ADP funding. "
            "Three streams, each with its own gate, and the gates are specific enough to check "
            "before you refer: a full communication assessment expects a child already using at "
            "least 20 different symbols to communicate on purpose in more than one setting; if your "
            "child uses 2 to 19 symbols there is a workshop instead; writing aids run 7 to 18 for "
            "ADP funding and need a long-term PHYSICAL disability, not a primary learning "
            "disability. 905-855-2690."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "ErinoakKids Centre for Treatment and Development",
        "program_type": "service_eligibility_gateway", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "18", "gateway_program_id": "prog_adp", "is_gateway": "true",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|developmental_disability|autism",
        "diagnosis_gate_notes": (
            "THREE STREAMS, THREE GATES, all verbatim. Face-to-Face Communication, full assessment: "
            "'Client currently uses a minimum of 20 different symbols…to communicate intentionally "
            "in more than one environment'; adapted access: 'at least 2 different symbols… and has "
            "difficulty pushing buttons'; and the Communicating with Pictures workshop covers "
            "'2-19 different symbols'. Writing Aids: 'Client is unable to use a pen/pencil and paper "
            "to write due to a long-term physical disability' — ages 7-18 for ADP funding, a "
            "PHYSICAL rather than a primary learning disability, and home-based writing needs beyond "
            "homework; there is a separate pathway for under-6s on adjusted criteria. Adapted "
            "Access: a documented physical disability with complex switch needs at home."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "The service itself is part of ErinoakKids' funded programme. The DEVICE is funded "
            "through the provincial Assistive Devices Program (prog_adp), which pays 75% of an "
            "approved device's cost — ADRS is the authorizing route, not the money."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.erinoakkids.ca/all-services/services/assistive-device-resource-services",
        "amount_url": "",
        "eligibility_url": "https://www.erinoakkids.ca/all-services/services/assistive-device-resource-services",
        "apply_url": "https://www.erinoakkids.ca/all-services/services/assistive-device-resource-services",
        "contact_url": "https://www.erinoakkids.ca/about-us/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-855-2690 / 1-877-374-6625. Sites: Brampton, Mississauga, Oakville, Orangeville. "
            "⚠ THE SITE'S OWN NAME IS SINGULAR — the page title is 'ErinoakKids - Assistive Device "
            "Resource Service', not 'Assistive Devices'. URL confirmed by <title> 2026-08-20 for "
            "this build; erinoakkids.ca returns HTTP 200 with a '404' title on every bad path, so a "
            "status code proves nothing here. "
            "⭐ THIS PARTIALLY ANSWERS A STANDING LAYER 1 ABSENCE: the project records that Ontario "
            "publishes NO ADP authorizer registry. Here is a named authorizer with published "
            "criteria — for CHILDREN only, and only for communication devices, writing aids and "
            "adapted access. Do not over-claim it as a general ADP answer."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "",
        "program_mechanics": (
            "Referral into ErinoakKids, then a stream-specific assessment against the criteria "
            "above, then ADP authorization for the device where the child qualifies. The workshop "
            "route (Communicating with Pictures) exists precisely for the child who does not yet "
            "meet the 20-symbol threshold — a 'no' on the full assessment is not the end of it."),
    },
    {
        "program_id": "prog_erinoak_transitions",
        "name": "Transitions Services — ErinoakKids",
        "short_name": "ErinoakKids Transitions",
        "plain_language_summary": (
            "Help planning the two hard handovers: into high school, and out of children's services "
            "into the adult system at 19. ⚠ YOU CANNOT REFER YOURSELF AND YOU CANNOT PHONE YOUR WAY "
            "IN. Your child must already be receiving at least one other ErinoakKids service, and an "
            "ErinoakKids clinician makes the referral. So the thing to do is ask the clinician you "
            "already see — the OT, the physio, the speech-language pathologist — to refer your child "
            "to Transitions. If nobody at ErinoakKids sees your child, this door is closed and the "
            "adult-side route is Developmental Services Ontario Central West instead."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "ErinoakKids Centre for Treatment and Development",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "12", "age_max": "19", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Three referral reasons, verbatim: 'Clients approaching age 19 and preparing to enter "
            "the adult service sector or post-secondary education' · 'Clients transitioning to high "
            "school with concerns regarding the appropriate setting and program' · 'Clients with "
            "complex medical needs, to ensure those needs will be met within the adult service "
            "system.' ⚠ THE REAL GATE IS NOT A DIAGNOSIS, IT IS EXISTING ATTACHMENT: the youth must "
            "already be receiving at least one other ErinoakKids service, and the referral comes "
            "from an ErinoakKids clinician. A family cannot self-refer."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Not published. Not decision-blocking — this is a clinician-referred service inside an "
            "existing ErinoakKids relationship, so cost comes up in that conversation."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.erinoakkids.ca/all-services/family-supports/transitions-services",
        "amount_url": "",
        "eligibility_url": "https://www.erinoakkids.ca/all-services/family-supports/transitions-services",
        "apply_url": "https://www.erinoakkids.ca/all-services/family-supports/transitions-services",
        "contact_url": "https://www.erinoakkids.ca/about-us/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Jon Greenaway, Transitions Consultant, 905-855-2690 ext. 2420. "
            "⚠ URL CORRECTION MADE IN THIS BUILD. The shelf's path "
            "/all-services/services/transitions-services returns HTTP 200 with '<title>ErinoakKids "
            "- 404</title>' — a soft-404. The live page is "
            "/all-services/family-supports/transitions-services, confirmed by <title> 2026-08-20. "
            "This is the erinoakkids.ca failure mode in the channel findings: a 200 is verified by "
            "its BODY, never by its status code. "
            "PAIRS WITH: prog_erinoak_independent_living, prog_dso (the adult-side door "
            "at 16+ through DSO Central West) and the 18-transition rows in core. The right answer "
            "to a Peel parent whose child is not an ErinoakKids client is DSO Central West and the "
            "SmartStart Hub (prog_erinoak_smartstart_hub), not this."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "",
        "program_mechanics": (
            "Route: an ErinoakKids clinician already working with the youth submits the referral. "
            "There is no public application form and no intake line for families."),
    },
    {
        "program_id": "prog_erinoak_preschool_speech_language",
        "name": "Preschool Speech and Language — ErinoakKids",
        "short_name": "ErinoakKids Preschool Speech and Language",
        "plain_language_summary": (
            "Speech and language help for children from six months old until the June 30 of the "
            "year they are eligible to start junior kindergarten — and if a child was seen and "
            "discharged, they can be referred back up until April 1 of the JK year. Free, no "
            "diagnosis needed, for families living in Peel, Halton or Dufferin. ⚠ ONE PRACTICAL "
            "TRAP THAT STOPS FAMILIES COLD: the referral form is a password-protected PDF, and the "
            "password is shown on the thank-you page after you submit the request. If you close "
            "that page you cannot open your own form — screenshot it, or call 905-855-2690."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "ErinoakKids Centre for Treatment and Development",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "5", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Children with speech and/or language problems, aged six months until June 30 "
            "of the year they are eligible to enter junior kindergarten (JK).' Re-referral, "
            "verbatim: 'the child can be referred to the program again, up until April 1 of the year "
            "that they are about to enter JK.' Catchment, verbatim: 'Must live in Peel, Halton or "
            "Dufferin.' No diagnosis is required — the gate is an observed speech or language "
            "problem. ⚠ DO NOT CALL ERINOAKKIDS THE 'LEAD AGENCY' FOR THIS PROGRAMME. The phrase "
            "returns zero hits on the page; it is a plausible claim with no source."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free — a provincially funded preschool speech and language service. No fee is published.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.erinoakkids.ca/all-services/services/preschool-speech-and-language",
        "amount_url": "",
        "eligibility_url": "https://www.erinoakkids.ca/all-services/services/preschool-speech-and-language",
        "apply_url": "https://www.erinoakkids.ca/all-services/services/preschool-speech-and-language",
        "contact_url": "https://www.erinoakkids.ca/about-us/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-855-2690 / 1-877-374-6625. URL confirmed by <title> ('ErinoakKids - Preschool "
            "Speech and Language') 2026-08-20 for this build, and 'password' present on the page. "
            "⚠ THE OPERATIONAL TRAP IS THE REASON THIS ROW EXISTS, verbatim: 'A password is required "
            "to open the PDF referral form, which is identified on the Thank You page.' A family "
            "that closes the confirmation window cannot open the form it was just sent. Nothing in "
            "any directory carries this and it is a silent drop-off point. "
            "TWO DATES, and they are the ones parents get wrong: eligibility ENDS on June 30 of the "
            "JK-entry year, and RE-REFERRAL closes on April 1 of that same year — so the re-referral "
            "door shuts nearly three months before the main one. "
            "Feeds prog_erinoak_smartstart_hub, which is the general front door to ErinoakKids."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "",
        "program_mechanics": (
            "Request a referral form on the page; the form is a password-protected PDF and the "
            "password appears on the Thank You page after the request — capture it before you "
            "navigate away. Then submit the completed form to ErinoakKids."),
    },
    {
        "program_id": "prog_erinoak_oap_delivery",
        "name": "Ontario Autism Program services delivered by ErinoakKids",
        "short_name": "OAP delivery — ErinoakKids",
        "plain_language_summary": (
            "ErinoakKids is one of the agencies that actually delivers Ontario Autism Program "
            "services in Peel, so this is where a registered family goes to receive them rather "
            "than to apply for them. What it publishes today: Caregiver-Mediated Early Years "
            "(12 months to four years), Entry to School (three to six, for children entering school "
            "for the first time), Urgent Response Services (to 18), Autism/ABA services and free "
            "Foundational Family Services. The gate for the funded streams is the same one the "
            "province sets: 'your child must be registered with the OAP to access these services.' "
            "905-855-2690."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "ErinoakKids Centre for Treatment and Development (an OAP delivery agency)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "18", "gateway_program_id": "prog_oap_core", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "Gate, verbatim: 'your child must be registered with the OAP to access these services.' "
            "Stream bands, verbatim: Caregiver-Mediated Early Years '12 months to four years'; Entry "
            "to School 'three to six years of age', registered with the OAP and entering school for "
            "the first time; Urgent Response Services to 18, 'Provides time-limited services and "
            "supports intended to respond rapidly to a specific need'. ⚠ THREE OAP STREAMS, NOT "
            "FOUR — 'Core Clinical' returns zero hits on this page and must not be asserted from it."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "The money is the province's, not ErinoakKids' — see prog_oap_core in core for childhood "
            "budgets and the funding rules. Foundational Family Services are free and carry no "
            "limit on how many times a family can register."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.erinoakkids.ca/all-services/services/autism-services/service-offerings",
        "amount_url": "",
        "eligibility_url": "https://www.erinoakkids.ca/all-services/services/autism-services/service-offerings",
        "apply_url": "https://www.erinoakkids.ca/all-services/services/autism-services",
        "contact_url": "https://www.erinoakkids.ca/about-us/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-855-2690 / 1-877-374-6625. ⚠ URL CORRECTION MADE IN THIS BUILD: the shelf's path "
            "/all-services/services/autism/service-offerings is a soft-404 (HTTP 200, "
            "'<title>ErinoakKids - 404</title>'). The live path is "
            "/all-services/services/autism-services/service-offerings, confirmed by <title> "
            "'ErinoakKids - Ontario Autism Program' 2026-08-20. "
            "⚠ THE CATCHMENT SENTENCE IS NOT ON THIS PAGE. 'reside in', 'Dufferin' and 'Peel, "
            "Halton' all return zero. ErinoakKids' Peel/Halton/Dufferin catchment is real and is "
            "sourced from the organisation's own service-area pages (loc_erinoakkids) — never cite "
            "it to this URL. "
            "FOUNDATIONAL FAMILY SERVICES ARE NOT CATCHMENT-BOUND. The province's own words: 'You "
            "can access foundational family services from any of the providers listed below – "
            "regardless of where you live', 'Everyone registered in the Ontario Autism Program is "
            "eligible… at no cost', and 'There are no limits to the number of times you can register "
            "for these services.' ⚠ The province's eligibility sentence carries NO age qualifier — "
            "'under 18' returns zero on ontario.ca/page/ontario-autism-program-foundational-family-"
            "services. That provincial page belongs in CORE, not in Peel's slice, and is recorded "
            "in the build report as a core decision, not shipped here."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "",
        "program_mechanics": (
            "Register with the Ontario Autism Program first (prog_oap_core — the province's AccessOAP "
            "route), then choose ErinoakKids as a delivery agency. Foundational Family Services need "
            "no catchment match and can be taken from more than one provider at once."),
    },

    # ───────── KERRY'S PLACE — the one Peel-tagged safety programme the priced ladder was missing.
    {
        "program_id": "prog_kerrys_online_safety_gaming",
        "name": "Online Safety and Video Gaming — Kerry's Place",
        "short_name": "Kerry's Place Online Safety and Video Gaming",
        "plain_language_summary": (
            "A ten-week in-person group for autistic young people aged 10 to 17 who want to stay "
            "safe on social media, apps and video games — two hours a week, $220 for the ten weeks. "
            "An autism diagnosis is required. It is the online-world rung of the same safety ladder "
            "as My Safe Life and Home Safety, and it is the one that covers the risk most families "
            "worry about and least often find a programme for. Book through the Kerry's Place intake "
            "team, 1-833-775-3779."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Kerry's Place Autism Services",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "10", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "Verbatim from the programme page: 'This group session is for Autistic youth and teens "
            "ages 10-17 who want to stay safe while using social media, apps and video games.' Who "
            "is this for: 'Autistic Children/Youth 10-17'. Additional information: 'ASD diagnosis'. "
            "⚠ DO NOT WIDEN THE AGE BAND ON A DATA REFRESH. This one product's structured metadata "
            "has degraded — its wp-json record carries an EMPTY audience array and an age term of "
            "'Any Age', where every sibling product carries a proper band. The rendered page and the "
            "body text both say 10-17, and that is what is true."),
        "typical_annual_value_low": "220", "typical_annual_value_high": "220",
        "typical_annual_value_notes": (
            "Cost $220 for the full programme — 2 hours a week for 10 weeks, in person. Published on "
            "the programme's own page and re-checked 2026-08-20 for this build. Passport "
            "(prog_passport_baseline) and SSAH (prog_ssah) can both be spent on programmes of this "
            "kind for an eligible participant; ask the intake team what receipt they issue."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.kerrysplace.org/product/online-safety-and-video-gaming/",
        "amount_url": "https://www.kerrysplace.org/product/online-safety-and-video-gaming/",
        "eligibility_url": "https://www.kerrysplace.org/product/online-safety-and-video-gaming/",
        "apply_url": "https://www.kerrysplace.org/product/online-safety-and-video-gaming/",
        "contact_url": "https://www.kerrysplace.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "1-833-775-3779 (1-833-77-KERRY) · info@kerrysplace.org · Brampton office 178 John St, "
            "Suite 300, Brampton L6W 2A4, 905-457-8711. Page 200 LOADED-OK with a real body "
            "('<title>Online Safety and Video Gaming - Kerry's Place') and '$220' present, re-checked "
            "2026-08-20 for this build; WP `modified` 2026-01-15 at verification. Kerry's Place tags "
            "it for Durham, Halton, Peel, Toronto and Wellington. Route for everything at Kerry's "
            "Place: intake team first, then sessions through My Community Hub. "
            "SITS WITH prog_kerrys_my_safe_life (5-9), prog_kerrys_home_safety and "
            "prog_kerrys_peers_adolescents on loc_kerrys_place, whose notes carry the full priced "
            "enumeration of the Peel-tagged catalogue."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "10 weeks, 2 hours per week, in person. One-off enrolment per cohort.",
        "program_mechanics": "",
    },

    # ───────── §4 ITEM 10 — PIRS. Verified first-party in THIS pass, not carried from the shelf,
    # ───────── because §4 items are open research. The second hard gate is on the row.
    {
        "program_id": "prog_pirs",
        "name": "Peel Inclusion Resource Services (PIRS) — Region of Peel",
        "short_name": "PIRS (Peel Inclusion Resource Services)",
        "plain_language_summary": (
            "A free Region of Peel service that puts a resource consultant alongside your child's "
            "child-care staff to build a plan so your child can take part fully. No diagnosis is "
            "needed — the Region says so in as many words. ⚠ BUT THERE IS A SECOND GATE AND IT IS "
            "THE ONE THAT DECIDES: your child has to be 12 or younger AND already attending licensed "
            "child care in Peel (or have a confirmed start date within two weeks). If your child is "
            "at home, or waiting for a child-care space, PIRS is not open to you — the Region's own "
            "page routes those families to Infant and Child Development Services Peel instead. "
            "Referral online; a consultant contacts you within 20 days."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga|Brampton|Caledon",
        "administering_tier": "region",
        "administering_body": "Region of Peel — Early Years and Child Care Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "12", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Peel Inclusion Resource Services (PIRS) is a free service that helps children "
            "who need extra support to participate fully in licensed child care. Some children with "
            "cognitive, physical, social, emotional, communication, or behavioural needs may need "
            "extra support in child care to assist in their overall development.' And: 'A diagnosis "
            "is not needed.' ⚠ THE SECOND GATE, verbatim and hard: 'PIRS is available to children 12 "
            "years and younger who attend licensed child care in Peel.' NOT ENROLLED MEANS NOT "
            "ELIGIBLE, diagnosis or no diagnosis. The Region itself redirects those families, "
            "verbatim: 'If you're not planning to enroll your child in licensed child care and have "
            "concerns about your child's development — Contact Infant and Child Development Services "
            "Peel.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free. The Region's own first word for it is 'a free service'.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.peelregion.ca/services/children-who-need-extra-support-child-care",
        "amount_url": "",
        "eligibility_url": "https://www.peelregion.ca/services/children-who-need-extra-support-child-care",
        "apply_url": "https://regionofpeel.my.site.com/pirsconsent",
        "contact_url": "https://www.peelregion.ca/services/children-who-need-extra-support-child-care",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "PIRS@peelregion.ca · 905-451-4655 (the WhereToStart line) · Region of Peel general "
            "905-791-7800 / 1-888-919-7800. Help finding a licensed space: InfoPeel 905-890-9432 "
            "(Brampton and Mississauga) / 1-888-836-5550 (Caledon). "
            "VERIFIED IN THIS PASS, NOT CARRIED. §4 residue items are open research, so the Region's "
            "own page was re-read end to end 2026-08-20 for this build: eligibility, the second "
            "gate, the 20-day SLA, the two-week forward door, the before-and-after-school carve-out "
            "and the ICDSP redirect are all present today. "
            "⚠ URL: peelregion.ca/pirs is a vanity path that redirects — store the destination, "
            "/services/children-who-need-extra-support-child-care. The referral form lives on the "
            "Region's Salesforce instance at regionofpeel.my.site.com/pirsconsent (200, live consent "
            "flow, checked 2026-08-20). "
            "⚠ BEFORE-AND-AFTER-SCHOOL IS NOT A FAMILY REFERRAL ROUTE, verbatim: 'Ask the program "
            "supervisor or educator about short term PIRS resource consultation support.' The "
            "school-age half of the 0-12 band goes through the programme, not through you. "
            "The four-agency partnership (Region of Peel with Brampton Caledon Community Living, "
            "Community Living Mississauga, ErinoakKids and EveryMind) is a peel.cioc.ca fact "
            "(CDR0045), not restated on the Region's current page — attribute it that way."),
        "action_url": "https://regionofpeel.my.site.com/pirsconsent",
        "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "",
        "program_mechanics": (
            "Two doors. If your child attends a licensed infant, toddler or preschool programme — or "
            "has a confirmed start date within the next 2 weeks — you submit the PIRS referral "
            "yourself at regionofpeel.my.site.com/pirsconsent, and, verbatim, 'A resource consultant "
            "will contact you within 20 days of your referral submission.' If your child is in a "
            "before- or after-school programme, the route is through the programme supervisor and "
            "the support is short-term. The consultant then builds a plan with you and the child-care "
            "provider, shares strategies with the educators and supports the transition into school."),
    },

    # ───────── THE THREE LIBRARY HOME-DELIVERY SERVICES. All three Peel systems run one and
    # ───────── Layer 1 carried none. THEY WRITE ELIGIBILITY DIFFERENTLY, so a single "Peel
    # ───────── libraries" answer would be wrong — that is why these are three rows, not one.
    {
        "program_id": "prog_mississauga_library_homebound",
        "name": "Homebound service — Mississauga Library",
        "short_name": "Mississauga Library Homebound",
        "plain_language_summary": (
            "Free library delivery to your home or care facility every four weeks if you cannot get "
            "to a branch. Mississauga writes the widest health-and-access wording of Peel's three "
            "systems: 'unable to visit the library due to health' OR having 'accessibility concerns "
            "or considerations' — you do not need a disability label. Staff verify eligibility and "
            "arrange the delivery on a short call. The same accessible-services layer includes the "
            "CELA print-disability collection, borrowable DAISY players at Hazel McCallion Central, "
            "and sensory kits at every branch except South Common. "
            "Homebound.Library@mississauga.ca, 905-615-3500, TTY 905-896-5151."),
        "jurisdiction": "local_on", "serves_municipalities": "Mississauga",
        "administering_tier": "city",
        "administering_body": "Mississauga Library (City of Mississauga)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'If you are unable to visit the library due to health, have accessibility "
            "concerns or considerations, you can use our homebound services to receive a free "
            "monthly delivery.' CELA, verbatim: 'The Centre for Equitable Library Access (CELA) "
            "collection is designed for people who have difficulty reading print due to a visual, "
            "physical or learning disability.' Sensory kits, verbatim: 'Individuals on the autism "
            "spectrum, as well as people with anxiety, can find certain environments stressful… "
            "Available at all locations (exception: South Common Library).' Eligibility is verified "
            "by staff, verbatim: 'We'll verify your eligibility, ask you about your reading "
            "interests and make arrangements with you about delivery.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free with a Mississauga library card.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.mississauga.ca/library/using-the-library/accessibility/",
        "amount_url": "",
        "eligibility_url": "https://www.mississauga.ca/library/using-the-library/accessibility/homebound-service/",
        "apply_url": "https://www.mississauga.ca/library/using-the-library/accessibility/homebound-service/",
        "contact_url": "https://www.mississauga.ca/library/using-the-library/accessibility/homebound-service/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Homebound.Library@mississauga.ca · 905-615-3500 · TTY 905-896-5151. Both URLs 200 "
            "LOADED-OK 2026-08-20 and re-checked the same day for this build ('South Common' present "
            "on the parent). DELIVERY CADENCE IS PUBLISHED TWO WAYS — 'every four weeks' on the "
            "parent page and 'free monthly delivery' on the child page. Carry 'every four weeks'; it "
            "is the operational one. ALSO CONFIRMED: Victor Reader Stratus DAISY players borrowable "
            "from Hazel McCallion Central Library; accessibility-enhanced computers with large-print "
            "keyboards and magnifier software at ALL locations; Zoom text magnifier; handheld "
            "magnifiers at all locations; sign-language interpretation bookable. "
            "⚠ THE THREE PEEL LIBRARY SYSTEMS WRITE ELIGIBILITY DIFFERENTLY and a single 'Peel "
            "libraries' answer would be wrong. Mississauga names health and accessibility "
            "considerations; Brampton names age and physical/visual disability only "
            "(prog_brampton_library_vls); Caledon's is purely functional "
            "(prog_caledon_library_vls). Sensory kits: Mississauga all-but-one branch, Caledon "
            "in-library only, Brampton none."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_brampton_library_vls",
        "name": "Visiting Library Service — Brampton Library",
        "short_name": "Brampton Library VLS",
        "plain_language_summary": (
            "Volunteers deliver library material to homebound Brampton residents, free. ⚠ READ THE "
            "WORDING BEFORE YOU ASSUME YOU QUALIFY: Brampton names age, a physical or visual "
            "disability, or temporary immobilisation from illness or injury — and, as published, it "
            "does NOT name intellectual, developmental, psychiatric or hearing disability. If your "
            "situation is not on that list, call and ask rather than ruling yourself out. Separately, "
            "the CELA collection covers a learning disability as well as physical and visual. Apply "
            "online or hand a paper form to any branch. vls@bramptonlibrary.ca, 905-793-4636 "
            "ext. 74228, TTY 1-866-959-9994."),
        "jurisdiction": "local_on", "serves_municipalities": "Brampton",
        "administering_tier": "city",
        "administering_body": "Brampton Library (Brampton Public Library board)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|sensory",
        "diagnosis_gate_notes": (
            "Verbatim, and quote it rather than broadening it: 'The Visiting Library Service delivers "
            "library materials to homebound Brampton Residents through the help of volunteers. This "
            "free service is available to residents who cannot visit the library because of age, a "
            "physical or visual disability, or temporary immobilization due to illness or injury.' "
            "⚠ AS PUBLISHED THIS DOES NOT NAME intellectual, developmental, psychiatric or hearing "
            "disability. That is the City's wording, not an assessment — tell a family what it says "
            "and tell them to ask. CELA is wider, verbatim: 'The CELA collection is available to "
            "library customers with a print disability. A print disability is a learning, physical, "
            "or visual disability that prevents a person from reading conventional print.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free with a Brampton Library card.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.bramptonlibrary.ca/services/accessibility/services-for-people-with-disabilities",
        "amount_url": "",
        "eligibility_url": "https://www.bramptonlibrary.ca/services/accessibility/services-for-people-with-disabilities",
        "apply_url": "https://www.bramptonlibrary.ca/services/accessibility/services-for-people-with-disabilities",
        "contact_url": "https://www.bramptonlibrary.ca/services/accessibility/services-for-people-with-disabilities",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "vls@bramptonlibrary.ca · 905-793-4636 ext. 74228 · TTY 1-866-959-9994. Paper "
            "applications go, verbatim, 'to any Brampton Library branch to the attention of the "
            "Supervisor, Volunteer Services.' "
            "⚠ URL TRAP, and it is the one the channel findings warn about: "
            "bramptonlibrary.ca/PROGRAMS-AND-SERVICES/services/accessibility/services-for-people-"
            "with-disabilities returns HTTP 200 with a soft-404 body ('The page you have requested "
            "does not exist'). The live page drops the /programs-and-services prefix. Confirmed by "
            "<title> 'Services for People with Disabilities - Brampton Library' 2026-08-20 for this "
            "build, with 'Visiting Library Service' present in the body. "
            "SOFT ABSENCE, CONFIRMED BY GREP ACROSS FOUR ACCESSIBILITY PAGES: Brampton Library has "
            "NO sensory kits — unlike Mississauga (all branches but South Common) and Caledon "
            "(in-library use only). Its Library of Things carries Memory Care Kits, seasonal "
            "activity kits, ROM passes and more. Also: 'Brampton Library has a deposit collection of "
            "DAISY audiobooks on CD available for exclusive use by customers with a print "
            "disability.' Footer '©2026 Brampton Public Library'."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_caledon_library_vls",
        "name": "Visiting Library Service — Caledon Public Library",
        "short_name": "Caledon Library VLS",
        "plain_language_summary": (
            "The widest-open of Peel's three library home-delivery services, and the plainest: it is "
            "for 'members of the community who have difficulty visiting a library branch'. No "
            "diagnosis, no age test, no medical wording at all — free with a Caledon Public Library "
            "card. ⚠ ONE LIMIT WORTH KNOWING BEFORE YOU COUNT ON IT: the contactless doorstep "
            "drop-off and pick-up depends on volunteers, and the Library says it is currently only "
            "accepting volunteer applications for the Caledon East area — so ask what coverage looks "
            "like where you live. 905.857.1400, vls@caledon.library.on.ca."),
        "jurisdiction": "local_on", "serves_municipalities": "Caledon",
        "administering_tier": "city",
        "administering_body": "Caledon Public Library (seven branches)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim, and this is the whole gate: 'Our Visiting Library Service is designed to bring "
            "library materials to members of the community who have difficulty visiting a library "
            "branch. Our visiting library service has expanded to offer a contactless drop-off and "
            "pick-up service outside your home with the help of volunteers.' PURELY FUNCTIONAL — not "
            "diagnostic, not age-gated. Do not narrow it and do not broaden it. Cost, verbatim: 'The "
            "service is free to residents with your Caledon Public Library card.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free with a Caledon Public Library card.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://caledon.library.on.ca/visiting-library-service/",
        "amount_url": "",
        "eligibility_url": "https://caledon.library.on.ca/visiting-library-service/",
        "apply_url": "https://caledon.library.on.ca/visiting-library-service/",
        "contact_url": "https://caledon.library.on.ca/visiting-library-service/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905.857.1400 · vls@caledon.library.on.ca · CELA line 905-857-1400 x244 · "
            "reference@caledon.library.on.ca. Page 200 LOADED-OK with a real body "
            "('<title>Visiting Library Service - Caledon Library') 2026-08-20 and re-checked the "
            "same day for this build ('Caledon East' present). "
            "⚠ THE DOORSTEP COVERAGE CAVEAT, verbatim, on the same page: 'At this time, we are only "
            "accepting volunteer applications to drop-off and pick-up library materials for the "
            "Caledon East area.' Written here as a volunteer-supply limit rather than a service "
            "boundary, because that is what it says — but it is the difference between a service "
            "that exists and a service that reaches you. "
            "THE ACCESSIBILITY INVENTORY, all first-party: CELA (print disability, DAISY, braille, "
            "described video, Bookshare); sensory kits IN-LIBRARY USE ONLY; Victor Reader Classic on "
            "a 21-day loan, held at Albion Bolton; C-Pen scanning pens on a 7-day loan; decodable "
            "and dyslexia-friendly books; OpenDyslexic in Libby; Video Relay Service on all "
            "accessible stations; wheelchairs at the Alton and Margaret Dunn Valleywood branches; "
            "elevators at Albion Bolton and Caledon Village. "
            "Caledon Public Library also hosts Caledon Community Services in-branch service points."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

NEW_RESOURCES = [
    # ───────── §4 ITEM 11 — THE LAST DELIBERATELY-OPEN CELL IN THE COVERAGE-SYMMETRY AUDIT.
    # ───────── Peel is split across TWO Ontario Health atHome branches, and the Mississauga
    # ───────── Halton one also covers three of Halton's four towns — which had no row either.
    # ───────── ONE body, TRUE catchment; the renderer copies it into both areas' slices.
    {
        "resource_id": "loc_oh_athome_peel_halton",
        "name": "Ontario Health atHome — the two branches serving Peel and Halton",
        "short_name": "OH atHome (Mississauga Halton · Central West)",
        "plain_language_summary": (
            "Government-funded home care — nursing, personal support, therapy at home, school health "
            "support and long-term-care placement. Peel is SPLIT: Brampton and Caledon are Central "
            "West (Brampton office), most of Mississauga is Mississauga Halton, and Malton and "
            "north-east Mississauga are Central West even though they are in Mississauga. You never "
            "need to work this out — call 1-833-515-1234 and the line routes you to the nearest "
            "office, any day of the year."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "oh_athome_region",
        "serves_municipalities": "Mississauga|Brampton|Caledon|Oakville|Milton|Halton Hills",
        "service_system_region": "Mississauga Halton · Central West",
        "administers_programs": "",
        "parent_org": "Ontario Health atHome",
        "address": ("2655 North Sheridan Way, Suite 140, Mississauga, ON L5K 2P8 (Mississauga Halton) · "
                    "199 County Court Blvd., Brampton, ON L6W 4P3 (Central West)"),
        "phone": "1-833-515-1234",
        "overview_url": "https://ontariohealthathome.ca/region/mississauga-halton/",
        "intake_url": "https://ontariohealthathome.ca/find-my-local-office/",
        "contact_url": "https://ontariohealthathome.ca/region/central-west/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "CLOSES peel/oh_athome_branch, the last deliberately-open cell in "
            "scripts/audit_coverage_symmetry.py. VERIFIED IN THIS PASS, not carried: both region "
            "pages were loaded 2026-08-20 (200, real bodies) and the boundary was established from "
            "THE BODY'S OWN POSTAL-CODE API — the lookup behind ontariohealthathome.ca/"
            "find-my-local-office/, which is JS-only on the page and was queried directly at "
            "hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=. Fifty-nine Peel and "
            "Halton forward sortation areas were tested. "
            "⭐ THE FINDING THAT IS NOT IN THE CROSSWALK: L4T and L4V (MALTON and the airport belt) "
            "and L5S and L5T return CENTRAL WEST, not Mississauga Halton — five Mississauga FSAs "
            "served from the BRAMPTON office. A Malton family told 'Mississauga is Mississauga "
            "Halton' is being sent to the wrong office. Every other tested Mississauga FSA (L4W, "
            "L4X, L4Y, L4Z, L5A, L5B, L5C, L5E, L5G, L5H, L5J, L5K, L5L, L5M, L5N, L5R, L5V, L5W) "
            "returns Mississauga Halton. All Brampton (L6P, L6R, L6S, L6T, L6V, L6W, L6X, L6Y, L6Z, "
            "L7A) and Caledon (L7C, L7E, L7K, L0N) codes return Central West. "
            "MISSISSAUGA HALTON: information and referral 1-833-515-1234, toll-free 1-877-336-9090, "
            "fax 905-855-8989, TTY 711. Offices — Mississauga 2655 North Sheridan Way Suite 140 "
            "(L5K 2P8); Etobicoke 401 The West Mall Suite 900 (M9C 5J5); Milton 611 Holly Avenue "
            "Unit 203 (L9T 0K4). ⚠ THERE IS NO OAKVILLE OFFICE — Halton is served from Milton and "
            "Etobicoke. Patient relations mhpatient.relations@ontariohealthathome.ca / 416-780-7883. "
            "CENTRAL WEST: 1-833-515-1234, toll-free 1-888-733-1177, fax 1-866-465-9662, TTY 711. "
            "ONE office — Brampton, 199 County Court Blvd (L6W 4P3). Patient relations "
            "cw.patient.relations@ontariohealthathome.ca / 905-796-0040 ext. 7107. Central West's "
            "own School Health Support Services form names PDSB, DPCDSB, UGDSB, YRDSB, YRCDSB, TDSB "
            "and TCDSB — first-party corroboration that its catchment is Peel plus Dufferin with "
            "edges into York and Toronto. "
            "⚠ BURLINGTON IS NOT ON THIS ROW AND THAT IS DELIBERATE. All seven Burlington FSAs "
            "(L7L, L7M, L7N, L7P, L7R, L7S, L7T) return HAMILTON NIAGARA HALDIMAND BRANT from the "
            "same API, and the HNHB region page lists a Burlington office at 440 Elizabeth Street, "
            "4th Floor, Burlington L7R 2M1. loc_oh_athome_hnhb is RIGHT to carry Burlington; "
            "data/geography_crosswalk.csv is WRONG to put Burlington in Mississauga Halton. Both "
            "quotes are in the build report. That crosswalk row is NOT edited here. "
            "NAME DISCIPLINE: 'Ontario Health atHome', never HCCSS, LHIN or CCAC; healthcareathome.ca "
            "301s to ontariohealthathome.ca. Constituted under O. Reg. 187/22, Connecting Care Act, "
            "2019. FRENCH-LANGUAGE RIGHT: designated under O. Reg. 398/93 item 158, a bare entry "
            "with no scoping clause — home and community care can be requested in French anywhere in "
            "Ontario. THE SCHOOL-THERAPY CARVE-OUT APPLIES HERE TOO: in PUBLIC schools Ontario "
            "Health atHome provides nursing and coordination, not OT/PT/SLP — for Peel and Halton "
            "children that therapy is ErinoakKids (loc_erinoakkids) or the school board. CURRENCY: "
            "ontariohealthathome.ca publishes no date-modified; what is evidenced is a live site of "
            "current shape with a live first-party routing API, which is what carries the boundary."),
    },

    # ───────── DEVELOPMENTAL SERVICES — the day programme whose fee IS published.
    {
        "resource_id": "loc_snapso",
        "name": "SNAPSO — Special Needs Adult Program Services Organization",
        "short_name": "SNAPSO (Brampton day program)",
        "plain_language_summary": (
            "A Brampton day programme for adults 21+ with a developmental disability, $90 a day, "
            "attend one day a week or five. There IS a waitlist and capacity is 30 people a day, so "
            "call early. Anyone can refer — no professional gate. 905-458-6217."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Brampton|Caledon", "service_system_region": "Region of Peel",
        "administers_programs": "", "parent_org": "",
        "address": "c/o Ellen Mitchell Recreation Centre, 922 North Park Drive, Brampton, ON L6S 3Y5",
        "phone": "905-458-6217",
        "overview_url": "https://www.snapso.ca/",
        "intake_url": "https://www.snapso.ca/frequently-asked-questions",
        "contact_url": "https://www.snapso.ca/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Registered charity, BN 807647763 RR0001, founded 2005; the day programme opened 2009. "
            "Carmen Baker, Program Director, c.baker@snapso.ca · Erin Niarchos, Program Supervisor, "
            "e.niarchos@snapso.ca · Kathy Bell, Executive Director. Mon-Fri 8:30-4:30. "
            "⚠ ENTRANCE, verbatim and easy to miss: 'Entrance to SNAPSO is located at the back of "
            "Ellen Mitchell Recreation Centre.' It is inside a City of Brampton recreation centre, "
            "which matters for transit routing and is invisible from any directory record. "
            "⭐ THE FEE IS PUBLISHED and an earlier record's 'not published anywhere' is refuted. "
            "Own-site FAQ, verbatim: 'The cost to attend the program is $90/day.' Re-checked "
            "2026-08-20 for this build — '$90/day' present on /frequently-asked-questions. "
            "THE OPERATIONAL LAYER, all own-site verbatim: 'Unfortunately, we do have a wait list' · "
            "'We provide support to 30 participants on a daily basis' · 'Participation in the program "
            "is flexible. Attending 1 day a week or 5 days a week are both options' — decisive on a "
            "Passport budget at $90/day · 'Please call 905-458-6217 to make an appointment to come in "
            "with your family member to tour our facility and learn more about the SNAPSO program' · "
            "'Can anyone make a referral? Yes, absolutely!' · 'Who do I contact regarding funding? "
            "You should contact Developmental Services Ontario' — the Passport hook · 'Receipts are "
            "distributed by email on the first of the month', which matters for Passport claims · "
            "'we are open all year but close in December for a week during the holidays' and 'The "
            "program closes due to inclement weather when the Peel school board schools are closed.' "
            "Weekly schedules are emailed every Thursday. Eligibility, verbatim: 'SNAPSO is a "
            "community based organization dedicated to providing developmentally disabled adults "
            "with supported opportunities to be active, visible and included in community life' and "
            "'To participate in the program, participants must be 21 years of age and over.' "
            "⚠ CATCHMENT IS REGISTRY-ASSERTED ONLY. The 211 record (211central.ca/record/69807103, "
            "Last Updated 2026-03-25) gives Brampton and Caledon; SNAPSO's own site publishes no "
            "catchment on any page. Confirm on the intake call. ⚠ The site footer reads '© 2024', so "
            "undated body facts carry staleness risk even though a 2026 dated event is on the front "
            "page. PEEL'S THREE ADULT DAY PROGRAMMES: this one, prog_mississauga_nstal "
            "(Mississauga, acquired physical disability) and A.D.A.P.T. on "
            "prog_brampton_inclusion_integration."),
    },

    # ───────── CHILD AND YOUTH MENTAL HEALTH — the one number a Peel parent needs, its operator,
    # ───────── and the door for a child who is NOT in licensed child care.
    {
        "resource_id": "loc_wheretostart",
        "name": "WhereToStart.ca — Peel's coordinated access for child and youth mental health",
        "short_name": "WhereToStart.ca",
        "plain_language_summary": (
            "One number for free, confidential mental-health services for children, youth and "
            "families in Peel: 905-451-4655. It is a routing door, not a service — it listens and "
            "connects you to the right programme. Operated by EveryMind. Also the intake for the "
            "Peel Infant-Parent Program and for PIRS."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": "Mississauga|Brampton|Caledon", "service_system_region": "Region of Peel",
        "administers_programs": "prog_pirs",
        "parent_org": "EveryMind Mental Health Services",
        "address": "Peel Region (intake by phone and online)",
        "phone": "905-451-4655",
        "overview_url": "https://wheretostart.ca/",
        "intake_url": "https://wheretostart.ca/request-an-intake/",
        "contact_url": "https://wheretostart.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-451-4655 · info@wheretostart.ca. Own site, verbatim: 'Operated by EveryMind' — "
            "WhereToStart is NOT an independent body; it is EveryMind's coordinated-access front end "
            "for Peel's child-and-youth mental-health system, which is why it also answers for the "
            "Peel Infant-Parent Program and PIRS. Catchment, verbatim: 'children, youth and families "
            "who live in Peel Region'; 'Mississauga, Brampton or Caledon'; and an explicit out-of-area "
            "statement, 'If the child or youth lives outside the Region of Peel, click here for "
            "resources in other areas.' Response times, verbatim: 'We respond to messages Monday to "
            "Friday from 9am to 4.30pm' and 'within 5-10 business days' — so it is not a crisis line. "
            "⚠ THE CRISIS NUMBER IS A DIFFERENT ONE, and confusing them puts a family in the wrong "
            "queue in both directions: crisis is 905-278-9036, press 1 (EveryMind's 24/7 line, the "
            "same number CMHA Peel Dufferin publishes as its crisis line). Intake is 905-451-4655. "
            "⚠ URL CORRECTION MADE IN THIS BUILD: wheretostart.ca/infant-toddler-services/ now 301s "
            "to wheretostart.ca/infant-toddler/ (checked 2026-08-20). Both work today; store the "
            "destination. "
            "THE PEEL INFANT-PARENT PROGRAM (PIPP) IS CARRIED HERE AS ROUTING KNOWLEDGE AND HAS NO "
            "ROW, on purpose. Its own eligibility, verbatim: 'You may be eligible for PIPP if you "
            "have a child under 3 years of age and you're: Feeling sad, worried, or alone. Finding it "
            "hard to know what your child needs. Dealing with stressful life events.' That is "
            "caregiver distress with NO disability or developmental-delay gate anywhere on the page, "
            "so it fails the disability-relevance rule, not the six-test bar. It is real, free, live, "
            "a partnership of the Region of Peel, EarlyON and EveryMind, delivered at 3 EarlyON "
            "locations in Brampton and Mississauga; providers refer to info@wheretostart.ca or fax "
            "905-696-0352; Mirella DiSanto, Clinical Supervisor, mdisanto@everymind.ca / "
            "647-209-9206. Say it to a family that asks; do not model it as a benefit."),
    },
    {
        "resource_id": "loc_everymind",
        "name": "EveryMind Mental Health Services",
        "short_name": "EveryMind (formerly Peel Children's Centre)",
        "plain_language_summary": (
            "Peel's lead agency for child and youth mental health — free, confidential and voluntary, "
            "up to age 25. It runs the 24/7 Peel crisis line (905-278-9036, press 1), the "
            "WhereToStart intake door, and Tangerine single-session counselling. Routine intake is "
            "905-451-4655, NOT the crisis number."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": "Mississauga|Brampton|Caledon", "service_system_region": "Region of Peel",
        "administers_programs": "", "parent_org": "",
        "address": "85A Aventura Court, Mississauga, ON L5T 2Y6",
        "phone": "905-795-3500",
        "overview_url": "https://everymind.ca/",
        "intake_url": "https://wheretostart.ca/request-an-intake/",
        "contact_url": "https://everymind.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-795-3500 · info@everymind.ca · translation callback line 905-795-3530 (a DIFFERENT "
            "number from the main line). Own site, verbatim: 'As the lead agency for child and youth "
            "mental health in Peel, we are committed to making our communities healthier and happier "
            "for all' and 'We offer a range of free and confidential services, including assessment, "
            "treatment and education delivered by experienced mental health professionals.' "
            "Org-level band: 'Infants, children, youth and young adults (up to age 25) who live in "
            "Peel Region'; services are 'voluntary, free-of-charge and confidential'. Currency is "
            "strong — own-site news dated 2026-06-17 and 2026-05-28. "
            "⚠ CORRECTION THAT WOULD MIS-ROUTE A FAMILY: an earlier record gave 905-278-9036 as the "
            "WhereToStart 'centralised intake' number. IT IS THE 24/7 PEEL CRISIS LINE — EveryMind's "
            "and Tangerine's own pages, verbatim: 'IN CRISIS? CALL 905-278-9036 & PRESS 1 to speak to "
            "an EveryMind Crisis Worker.' Intake is 905-451-4655, verbatim: 'To access free mental "
            "health services for children & youth in Peel, visit WhereToStart.ca or call "
            "905-451-4655.' Publishing a crisis line as routine intake puts non-urgent families into "
            "a crisis queue and vice versa. "
            "⚠ TANGERINE HAS BEEN RENAMED, REDOMAINED, REHOURED AND ITS AGE CEILING IS LOWER THAN THE "
            "ORGANISATION'S. It is now 'Tangerine Single Session Counselling' at "
            "tangerinecounselling.ca (tangerinewalkin.com 301s there), verbatim: 'a free service for "
            "children and youth up to the age of 18 and their parents or caregivers who live in Peel "
            "Region… free 45-minute single-session mental health consultations… Appointments are "
            "available Monday to Thursday until 7pm and Fridays until 4pm' and 'no referrals "
            "required'. EIGHTEEN AND UNDER, not the org-level 25. "
            "SCOPE NOTE, and it is a deliberate limit: general child and youth counselling does not "
            "clear the disability bar. What earns EveryMind a row here is the crisis response, the "
            "single-session door, Peel Wraparound, and its position behind WhereToStart "
            "(loc_wheretostart), PIRS (prog_pirs) and the Peel Infant-Parent Program. Also a partner "
            "agency in the PIRS four-agency partnership and in Peel Crisis Capacity Network."),
    },
    {
        "resource_id": "loc_icds_peel",
        "name": "Infant and Child Development Services Peel (ICDSP)",
        "short_name": "ICDS Peel",
        "plain_language_summary": (
            "For children 6 and under with a developmental delay, or at risk of one — including "
            "premature birth, a diagnosed medical condition, prenatal substance exposure, having a "
            "sibling with autism, or needing feeding support. PARENTS CAN REFER THEMSELVES: call "
            "905-568-3806 ext. 3203 and leave a message. This is also where the Region sends you if "
            "your child is not in licensed child care and so cannot use PIRS."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": "Mississauga|Brampton|Caledon", "service_system_region": "Region of Peel",
        "administers_programs": "", "parent_org": "Trillium Health Partners",
        "address": "Mississauga, ON (Trillium Health Partners — Women's and Children's Health)",
        "phone": "905-568-3806",
        "overview_url": "https://www.icdspeel.ca/",
        "intake_url": "https://www.icdspeel.ca/how-to-refer",
        "contact_url": "https://www.icdspeel.ca/how-to-refer",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Own site, verbatim: 'Infant and Child Development Services Peel is funded by Ontario's "
            "Ministry of Children, Community and Social Services', 'is sponsored by Trillium Health "
            "Partners and is part of the Women's and Children's Health services', and 'is a member of "
            "the Ontario Association for Infant and Child Development'. Catchment: Peel — the parent "
            "or guardian must live in Mississauga, Brampton or Caledon. "
            "SELF-REFERRAL CONFIRMED FIRST-PARTY, verbatim: 'Parents: Parent(s) and Legal Guardian(s) "
            "can self-refer by calling our referral line at (905) 568-3806, extension 3203. Parents "
            "are encouraged to leave a voice message with their name and telephone number, and a team "
            "member will call back…' Professionals refer with parental consent by faxing the ICDSP "
            "form to Intake at 905-568-9295. Eligibility questions: Sherene Chaitoo, Clinical Team "
            "Leader, 437-993-8136. TTY through CDRCP 905-890-8089. "
            "Eligibility list is a peel.cioc.ca fact (CDR0063), not restated on the own site — "
            "attribute it: 'Ages: 6 year(s) and under. Services are offered to infants and children "
            "with a developmental delay, or to those who are at risk of having a developmental "
            "delay… premature birth, complications at birth, or a diagnosed medical condition · "
            "prenatal substance exposure · children who have a sibling with Autism Spectrum Disorder "
            "· children who require support with feeding skills.' "
            "⚠ CONFIDENCE IS MEDIUM FOR ONE STATED REASON: the operator's own site footer reads "
            "'© 2016' and carries no dated item, so own-surface currency is weak. What carries it is "
            "two live surfaces — the cioc record (2025-11-14) and, decisively, the Region of Peel's "
            "OWN CURRENT PIRS PAGE, which routes families to ICDSP by name today (verified for this "
            "build 2026-08-20). A live government page sending families to a service is real currency "
            "evidence; a © 2016 footer is a reason to say so on the row, not to withhold it. "
            "THE PAIRING THAT MATTERS: prog_pirs is for a child 12 and under WHO ATTENDS licensed "
            "child care in Peel. ICDSP is the door for the child 6 and under who does not. The Region "
            "makes that link itself, verbatim: 'If you're not planning to enroll your child in "
            "licensed child care and have concerns about your child's development — Contact Infant "
            "and Child Development Services Peel.'"),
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
    print("W0 Part 2 Peel batch (TIER 2) — new rows")
    append(ROOT / "data" / "programs.csv", NEW_PROGRAMS)
    append(ROOT / "data" / "local_resources.csv", NEW_RESOURCES)
