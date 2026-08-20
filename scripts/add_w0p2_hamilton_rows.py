#!/usr/bin/env python3
"""
add_w0p2_hamilton_rows.py — W0 Part 2's Hamilton batch, TIER 1 (one-shot, idempotent).

Source: notes/w0p2_pool/hamilton/verify_hamilton_build.md — 162 items verified live to the
six-test bar on 2026-08-20 (43% of them MOVED against the sweep's disposition, nearly double
the ~25% this wave expects). Companion edits: scripts/apply_w0p2_hamilton_edits.py.

TIERED, not truncated. The owner's ruling (decision "A", 2026-08-20) caps Hamilton's served
slice at 72,000 real tokens; it stood at 29,523 before this batch. So this file ships the
priority-ordered head of the verified set and notes/w0p2_pool/hamilton/tier2_shelf.md holds
every deferred item with its spec pointer and verdict. Priority order used:
  1. every CORRECTION-EDIT and DEPTH-EDIT (they fix live wrongness at ~zero token cost)
     -> apply_w0p2_hamilton_edits.py
  2. rows that close a coverage-grid cell or back a §G disposition line
  3. unique-category rows — the first of their kind anywhere in Layer 1
  4. money rows, highest published dollar value first
  5. the three prerequisite provider rows, which ride with their dependent programme rows

THE THREE PREREQUISITES ARE NOT EXTRAS (§S build order). Twelve of this pass's programme rows
point at organisations Layer 1 cannot currently describe, and VON Hamilton is entirely absent
from Layer 1 as of 2026-08-20. loc_ableliving_services, loc_von_hamilton and
loc_capability_support_services are written here so those rows do not hang off names the
answer cannot explain.

HOLDS APPLIED EXACTLY, per the spec:
  · WSIB figures — not shipped in any form.
  · Everything marked PHONE or BACKLOG stays out: §P's four register items (H080, H216, the
    new LIM-vintage question, H224), the ten PHONE verdicts (H259 Dundas meals, H262 St
    Joseph's Home Maintenance, H272 Stoney Creek Seniors Outreach, H111 Fedcap, H235 CSCHN
    youth mental health, H173, H194, H196, E5 Hamilton-Wentworth Stroke Recovery, E6 Parkinson
    Hamilton), and §L's 37 declared backlog candidates.
  · NO SINGLE "HAMILTON LIM" EXISTS ANYWHERE IN THIS BUILD (§0 Dispute 1 ruling). Four City
    pages publish four different income tables; each row stores its OWN page's figures against
    that page's own Date modified, and every affected row carries the shared no-normalisation
    sentence. See apply_w0p2_hamilton_edits.py.
  · Future-dated facts are phrased true in both windows with a refresh trigger named.

Run from project root:  python3 scripts/add_w0p2_hamilton_rows.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"

# The sentence §0 Dispute 1 requires verbatim on every row that publishes a Hamilton income
# table. Imported by apply_w0p2_hamilton_edits.py too — one string, one place.
NO_NORMALISE = (
    "Hamilton publishes different LIM vintages on different pages (its HEF page cites 2022 LIM "
    "above a table headed 2023 LIM) — this row stores its OWN page's figures; do not normalise "
    "across programmes."
)

NEW_PROGRAMS = [
    # ═══════════ THE CITY'S OWN PROGRAMME LAYER ═══════════
    {
        "program_id": "prog_hsr_sunflower",
        "name": "Hidden Disabilities Sunflower on HSR",
        "short_name": "HSR Sunflower",
        "plain_language_summary": (
            "A free lanyard or wristband that tells HSR drivers and staff you may need extra time, "
            "patience or help — without you having to explain why. Walk into HSR Customer Service at "
            "the Hamilton GO Centre, 36 Hunter Street East, and ask. There is no application and no "
            "proof of disability required. Be clear about what it is not: it changes nothing about "
            "your fare, and wearing it is entirely your choice."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "City of Hamilton — Hamilton Street Railway (HSR)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Non-visible disability, defined broadly by the City: \"A non-visible disability can "
            "include, but is not limited to, autism, anxiety, chronic pain, hearing or vision loss, "
            "dementia, epilepsy, learning difficulties, and mental health conditions.\" No proof, no "
            "assessment, no age gate published. \"You do not need to explain your disability to wear "
            "the Sunflower.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Free item, no cash value. The City states the limit itself: \"The Sunflower program is "
            "not a fare program and regular HSR fares still apply.\""),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamilton.ca/home-neighbourhood/hsr/riding-hsr/hidden-disabilities-sunflower-hsr",
        "amount_url": "",
        "eligibility_url": "https://www.hamilton.ca/home-neighbourhood/hsr/riding-hsr/hidden-disabilities-sunflower-hsr",
        "apply_url": "https://www.hamilton.ca/home-neighbourhood/hsr/riding-hsr/hidden-disabilities-sunflower-hsr",
        "contact_url": "https://www.hamilton.ca/home-neighbourhood/hsr/riding-hsr/hidden-disabilities-sunflower-hsr",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "City page Date modified 2026-01-02, loaded 2026-08-20. HSR Customer Service 905-528-4200, "
            "Hamilton GO Centre, 36 Hunter Street East. What it does, verbatim: \"The Sunflower symbol "
            "lets HSR Operators and staff know you may need extra time, patience or help... HSR staff "
            "will understand what it means and be ready to ask, 'How can I help you?'\" Hamilton runs "
            "the international Hidden Disabilities Sunflower scheme (hdsunflower.com), named by the "
            "City. THREE SEPARATE HSR THINGS AND A FAMILY CAN HOLD ALL THREE — this lanyard (no fare "
            "effect, no proof), prog_hsr_support_person (a certified ID card letting a support person "
            "ride free) and prog_hsr_fare_assist (a 50% income-tested discount). A family reading one "
            "page will not learn the other two exist. CAVEAT: wearing it is voluntary and confers no "
            "entitlement — do not let an answer imply it gets you anything priced."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_hamilton_mto_parking_exemptions",
        "name": "Municipal parking payment and time-limit exemptions (MTO Accessible Parking Permit holders)",
        "short_name": "Hamilton parking exemptions",
        "plain_language_summary": (
            "If you hold a provincial Accessible Parking Permit, Hamilton waives what you would "
            "otherwise pay to park: free in City-operated municipal car parks up to the posted limit "
            "or 8 hours, whichever is less; free at on-street meters and pay machines for up to three "
            "hours; and up to 12 hours where a 1, 2 or 3-hour time limit is posted. There is nothing "
            "to apply for — the exemption follows the permit. Two things to watch: it does not apply "
            "at Municipal Car Park 37, the Summers Lane garage at 80 Main Street West, and it never "
            "overrides a posted no-parking or rush-hour restriction."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "City of Hamilton — Parking / Parking Enforcement",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "",
        "gateway_program_id": "prog_accessible_parking_permit", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No municipal disability test at all — every exemption is conditioned on holding a valid "
            "provincial permit: \"Only vehicles displaying a valid MTO Accessible Parking Permit are "
            "authorized to park in designated accessible parking spaces.\" The disability assessment "
            "happens once, at ServiceOntario, for prog_accessible_parking_permit."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "No published dollar figure, but the cash value is real and recurring for anyone with "
            "frequent downtown appointments — municipal car parks and on-street meters are both waived."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamilton.ca/home-neighbourhood/getting-around/parking/mto-accessible-parking-permit-exemptions-hamilton",
        "amount_url": "",
        "eligibility_url": "https://www.hamilton.ca/home-neighbourhood/getting-around/parking/mto-accessible-parking-permit-exemptions-hamilton",
        "apply_url": "",
        "contact_url": "https://www.hamilton.ca/home-neighbourhood/getting-around/parking/mto-accessible-parking-permit-exemptions-hamilton",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "City page Date modified 2025-12-16, loaded 2026-08-20. Parking Enforcement 905-540-6000. "
            "All four rules verbatim: municipal car parks — \"exempt from payment in City of Hamilton "
            "operated municipal car parks for up to the posted time limit or a maximum of 8 hours, "
            "whichever is less. This exemption does not apply to Municipal Car Park 37 (Summers Lane "
            "Parking Garage), located at 80 Main Street West.\"; meters — \"exempt from payment at on "
            "street parking meters and payment machines up to a maximum of three hours.\"; posted "
            "time limits — \"exempt from the posted time limit up to a maximum of 12-hours.\"; and the "
            "limit that gets people ticketed — \"Regardless of Accessible Permit status, all vehicles "
            "are subject to posted and unposted parking prohibitions in the City of Hamilton including "
            "at on-street parking meters where a rush hour restriction is in effect.\" Fine for misuse: "
            "\"The starting fine amount for parking in an Accessible Parking Space without a valid "
            "permit or obstructing an access isle is $350\" (the City's own typo, \"isle\"). CAR PARK "
            "37 IS THE ONE EXCEPTION AND IT IS DOWNTOWN beside the arena and theatre district — exactly "
            "where a family would use it. DISTINCT from carried prog_hamilton_accessible_parking_permit, "
            "which is a reserved on-street space near a residence; ship and answer both."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_hamilton_emergency_repair",
        "name": "Emergency Repair Program (City of Hamilton)",
        "short_name": "Hamilton ERP",
        "plain_language_summary": (
            "A grant of up to $5,000 — not a loan — for urgent repairs to a home you own and live in, "
            "if you receive Ontario Works or ODSP and the MPAC assessment is $330,000 or less. The "
            "accessibility rule is the part that catches people out: ERP will repair an accessibility "
            "modification you already have, but it will not build a new one. For a new ramp or lift, "
            "the answer is Ontario Renovates, same Loans Officer, same phone extension. Money runs out "
            "— it is first come, first served — and any work you start before approval is not covered."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "City of Hamilton — Housing Services Division",
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "ontario_works_or_odsp_receipt",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "A hard social-assistance gate, not a general income test, verbatim: \"The Emergency Repair "
            "Program (ERP) is open to Ontario Works (OW) and Ontario Disability Support Program (ODSP) "
            "homeowners...\" and \"You must be current recipients of Ontario Works (OW) or Ontario "
            "Disability Support Program (ODSP)\". Disability relevance is the ODSP door plus the "
            "accessibility-repair line in the eligible-works list."),
        "typical_annual_value_low": "0", "typical_annual_value_high": "5000",
        "typical_annual_value_notes": (
            "\"provided in the form of a grant up to the amount of $5,000\" — a grant, nothing to repay. "
            "Hard cap: \"the portion of costs exceeding $5000\" is ineligible and the family pays it."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamilton.ca/people-programs/housing-shelter/housing-support-programs/emergency-repair-program",
        "amount_url": "https://www.hamilton.ca/people-programs/housing-shelter/housing-support-programs/emergency-repair-program",
        "eligibility_url": "https://www.hamilton.ca/people-programs/housing-shelter/housing-support-programs/emergency-repair-program",
        "apply_url": "https://www.hamilton.ca/sites/default/files/2023-01/supportedhousing-emergency-repair-program-application-october-2022.pdf",
        "contact_url": "https://www.hamilton.ca/people-programs/housing-shelter/housing-support-programs/emergency-repair-program",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Housing Loans Officer 905-546-2424 ext. 2758; Housing Services Division, 350 King Street "
            "East, Suite 110, Hamilton ON L8N 3Y3, ATTENTION: Loans Officer. THE ACCESSIBILITY SPLIT IS "
            "THE MOST ANSWER-CHANGING FACT ON THE ROW: eligible repairs include \"accessibility (repairs "
            "to existing accessibility modifications only)\" while the INELIGIBLE list explicitly "
            "includes \"accessibility modifications\". ERP fixes a broken ramp or lift; it will not build "
            "a new one. New modifications are prog_hamilton_ontario_renovates_pwd — same Loans Officer, "
            "same extension, different instrument ($25,000 ten-year forgivable loan vs a $5,000 grant) "
            "and a DIFFERENT PROPERTY CEILING ($300,000 assessed value there vs $330,000 MPAC here). "
            "Other hard conditions: home insurance confirmed AND exhausted as a remedy first; mortgage, "
            "property taxes and utilities up to date; property registered in the applicant's name. "
            "Route in order: two written detailed quotes from licensed and unrelated contractors -> "
            "submit application + documents to Housing Services -> if eligible, meet the administrator "
            "for a promissory/eligibility letter, liability waiver and Letter of Work Satisfaction -> "
            "contact the contractor -> on completion return the signed Letter of Satisfaction and a "
            "detailed invoice WITHIN THREE BUSINESS DAYS to be paid. Caveats verbatim: \"Funding for the "
            "program is limited and applications will be reviewed on a 'first come, first serve basis' "
            "until funding is exhausted\"; \"Incomplete applications will not be considered\"; work done "
            "before approval is ineligible; all work by a City-licensed contractor. CURRENCY CAVEAT, and "
            "confidence is medium for it: the City page's own Date modified is 2024-02-21 and the "
            "application form is an October-2022 PDF. Both loaded 200 OK 2026-08-20 and the programme is "
            "in the current nav, but the row must not imply 2026 currency and the $5,000 / $330,000 "
            "figures may be frozen. CROSS-JURISDICTION ASYMMETRY: Toronto has NO home-accessibility "
            "repair programme (verified absence, four legs) while Hamilton and Halton both still run "
            "Ontario Renovates."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_hamilton_social_housing_review",
        "name": "Social Housing Review Panel (City of Hamilton)",
        "short_name": "Hamilton Social Housing Review",
        "plain_language_summary": (
            "If Hamilton or a housing provider decides against you on social housing — including a "
            "decision about eligibility for special needs housing, or the size or type of unit — you "
            "can ask an independent panel to review it. It is free. Two things decide whether you get "
            "heard at all: you must have tried the housing provider's own internal review first, and "
            "you have ten business days from the Notice of Decision to file. The panel's decision is "
            "final — there is no appeal after it."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "City of Hamilton — Housing Services Division, Social Housing Review Panel",
        "program_type": "legal_mechanism", "acquisition_model": "entitlement",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Open to City of Hamilton social housing applicants and tenants. Reviewable grounds "
            "explicitly include, verbatim, \"Eligibility for special needs housing.\" alongside the "
            "size or type of RGI unit and building mandate — which is what makes it a disability route "
            "rather than a generic appeal."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free. The value is the decision, not a payment.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "Housing Services Act, 2011 (social housing review)",
        "overview_url": "https://www.hamilton.ca/people-programs/housing-shelter/housing-services/applicant-and-tenant-review",
        "amount_url": "",
        "eligibility_url": "https://www.hamilton.ca/people-programs/housing-shelter/housing-services/applicant-and-tenant-review",
        "apply_url": "https://www.hamilton.ca/sites/default/files/2024-12/supportedhousing-request-for-social-housing-review-form-nov-2024.pdf",
        "contact_url": "https://www.hamilton.ca/people-programs/housing-shelter/housing-services/applicant-and-tenant-review",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "City page Date modified 2026-02-03, loaded 2026-08-20; request form (Nov 2024 PDF) 200 OK. "
            "905-546-2424 ext. 6719; fax 905-546-3271; Housing Services Division, 350 King Street East "
            "Suite 110, Hamilton ON L8N 3Y3. THE PRECONDITION, verbatim: \"The Social Housing Review "
            "Panel requires that both parties have made attempts to resolve the matter before a review "
            "is required. Tenants must complete an internal review with their housing provider before "
            "requesting a review from the Social Housing Review Panel.\" Go straight to the Panel and "
            "you are turned away. THE CLOCK, verbatim: \"Submit your completed, signed Social Housing "
            "Review Panel Information Sheet and supporting documents by fax, mail or in person within "
            "10 business days of receipt of the Notice of Decision / Internal Review you want "
            "reviewed.\" Then: review scheduled within 10 business days of the request, written result "
            "within five business days of the review. TWO 10-BUSINESS-DAY WINDOWS ARE EASY TO CONFLATE "
            "— the applicant's deadline is the first one. THE END OF THE ROAD, verbatim: \"Decisions of "
            "the Social Housing Review Panel are final. There is no further opportunity to appeal final "
            "decisions.\" Accessibility provision published: \"For more information, alternative format "
            "form or if you require accessible services for the review please call 905-546-2424 ext. "
            "6719\". This is the appeal layer above carried prog_hamilton_access_to_housing."),
        "action_url": "", "appeal_window": "10 business days from receipt of the Notice of Decision or Internal Review result. Panel decisions are final — no further appeal.",
        "retroactive_window": "", "alt_action_urls": "", "funding_period_rules": "",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_hamilton_cohb",
        "name": "Canada-Ontario Housing Benefit — Hamilton local administration",
        "short_name": "Hamilton COHB",
        "plain_language_summary": (
            "A portable monthly rent benefit paid by the Province — but in Hamilton you cannot apply "
            "for it. The City selects who is referred, and only from three priority groups: people "
            "experiencing chronic homelessness, victims of abuse, and households whose housing "
            "allowance is ending. If you are offered it there is a real trade to weigh: accepting COHB "
            "means agreeing to come off the Access to Housing waiting list for subsidized housing. And "
            "the renewal is unforgiving — the Province mails renewals each May, they are due by "
            "September 1, and missing that date ends the benefit permanently."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Province of Ontario (Ministry of Finance), referred by the City of Hamilton",
        "program_type": "income_support", "acquisition_model": "discretionary_allocation",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "household_income_and_rent",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No disability stream and no disability test. The reason to carry it for our population is "
            "the ODSP interaction, verbatim: \"All payments under the COHB program are exempt as income "
            "for the purposes of social assistance and will not affect benefits from Ontario Works or "
            "Ontario Disability Support Program.\" Applicants must be on, or eligible for, the Access to "
            "Housing centralized waiting list."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Amount is set provincially from the gap between 30% of household income and average market "
            "rent for the area and household size; the City's Hamilton page publishes no local figure."),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.hamilton.ca/people-programs/housing-shelter/housing-support-programs/canada-ontario-housing-benefit",
        "amount_url": "",
        "eligibility_url": "https://www.hamilton.ca/people-programs/housing-shelter/housing-support-programs/canada-ontario-housing-benefit",
        "apply_url": "",
        "contact_url": "https://www.hamilton.ca/people-programs/housing-shelter/housing-support-programs/canada-ontario-housing-benefit",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Province's Information Centre 1-888-544-5101, TTY 1-800-263-7776. City page loaded 200 OK "
            "2026-08-20; its own Date modified is 2024-02-21 — stale-dated, which is why confidence is "
            "medium. As of 2026-08-20 data/programs.csv carried NO Hamilton COHB row (only "
            "prog_toronto_cohb), so this cell was empty and the coverage audit's k=4 threshold never "
            "flagged it. THREE THINGS THAT MAKE A GENERIC COHB ANSWER WRONG IN HAMILTON. (1) THE DOOR IS "
            "CLOSED, verbatim: \"In Hamilton, the application process is not open to the public. Persons "
            "experiencing chronic homelessness, victims of abuse and households whose housing allowances "
            "are ending have been identified as a priority group to receive this benefit.\" Telling a "
            "Hamilton family to \"apply for COHB\" is telling them to do something that does not exist. "
            "(2) THE TRADE-OFF, verbatim: \"To receive the COHB, applicants must agree to be removed from "
            "the Centralized Waiting List for social housing.\" That is a decision, not a form. (3) THE "
            "ONE-STRIKE RENEWAL, verbatim: \"Annual renewal applications are issued from the Province "
            "each May and must be returned by September 1st.\" and \"Clients who do not return their "
            "annual renewal by the deadline will no longer be eligible... Reinstatement into the program "
            "is not permitted.\" REFRESH TRIGGER 2026-09-01 and every May/September thereafter; as of "
            "2026-08-20 the 2026 renewal deadline was twelve days away and missing it is irreversible. "
            "Records the Access-to-Housing dependency and the mutual exclusivity with RGI."),
        "action_url": "", "appeal_window": "",
        "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": (
            "Provincial renewals issue each May and are due September 1. A missed deadline ends "
            "eligibility permanently — reinstatement is not permitted."),
        "program_mechanics": "",
    },
    # ═══════════ THE DISCRETIONARY DENTAL / DENTURE PAIR ═══════════
    # Hamilton runs TWO separate dental systems for the same population and each page routes to
    # the other: Special Supports (an approval-based payer, 905-546-2590) and the Public Health
    # dental clinics (a direct service, ext. 3789 — carried as prog_hamilton_adult_dental_clinic).
    {
        "program_id": "prog_hamilton_discretionary_emergency_dental",
        "name": "Discretionary Adult Emergency Dental Treatment Plan (City of Hamilton)",
        "short_name": "Hamilton emergency dental",
        "plain_language_summary": (
            "Free emergency dental treatment for adults 18 to 64 on Ontario Works, ODSP or Assistance "
            "for Children with Severe Disabilities, and for low-income residents — paid by the City at "
            "its own fee schedule, at a dentist of your choosing. It covers exams, x-rays, fillings, "
            "extractions and root canals on front teeth only, with a limit of four symptomatic teeth "
            "per visit and four visits a calendar year. It does not cover cleaning and scaling — for "
            "that you call the Public Health dental clinic on 905-546-2424 ext. 3789 — and it does not "
            "cover crowns, bridges, orthodontics or sedation."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "City of Hamilton — Special Supports Program",
        "program_type": "reimbursement_funding", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "64", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "social_assistance_receipt_or_low_income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: \"Mandatory and discretionary dental services are available to those receiving "
            "Ontario Works, Ontario Disability Support Program (ODSP), Assistance for Children with "
            "Severe Disabilities (ACSD).\" ODSP and ACSD are both disability doors. The fee guide's own "
            "title bounds the age: \"Ontario Works Adult; Ontario Disability Support Program Dependent "
            "Adult and Low Income (18 to 64 years)\"."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Free to the client at the City-set schedule. No dollar cap is published; the limits are "
            "clinical — a maximum of 4 symptomatic teeth per visit and 4 visits per Jan-Dec year."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/dental-denture-services",
        "amount_url": "https://www.hamilton.ca/sites/default/files/2026-07/supportprograms-Discretionary-Adult-Emergency-Treatment-Dental-Services-and-Fee-Guide-July2026-accessible.pdf",
        "eligibility_url": "https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/dental-denture-services",
        "apply_url": "https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/dental-denture-services",
        "contact_url": "https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/dental-denture-services",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "City page Date modified 2026-07-02; fee guide titled \"effective July 1, 2026\", 401 KB "
            "PDF — both loaded 200 OK 2026-08-20. Special Supports 905-546-2590, fax 905-546-2476, "
            "1550 Upper James Street Unit 14A, Hamilton ON L9B 2L6. LIMITS VERBATIM: \"Dentist can "
            "treat the maximum 4 symptomatic teeth per emergency or treatment visit (any combination of "
            "fillings, root canals on the anterior front teeth (1.3-2.3, 3.3-4.3) and/or extractions).\" "
            "and \"4 emergency or treatment visits per 12-month calendar period Jan-Dec.\" COVERED: "
            "examinations, x-rays, silver and white fillings, restorations, root canals on FRONT TEETH "
            "ONLY, extractions and surgery, nitrous oxide with limits. NOT COVERED: cleaning and "
            "scaling, root canals on back teeth, crowns and bridges, primary (baby) teeth, orthodontics "
            "of any kind, night guards, sedation. Do not collapse nitrous oxide (covered, with limits) "
            "and sedation (not covered) into one line. THE PRE-AUTHORISATION REGIME CHANGED and the "
            "sweep missed it, verbatim: \"Pre-authorizations are no longer being accepted, EXCEPT in "
            "cases where full mouth clearance is required prior to the patient obtaining dentures... a "
            "copy of the pre-approval form is now required with each claim submitted for payment.\" and "
            "\"Pre-approvals will be honoured for 6 months from the date of approval.\" — which is the "
            "chain into prog_hamilton_discretionary_denture. ROUTING, verbatim: \"If you require "
            "cleaning and scaling treatment, contact the Public Health Dental Clinic Program at "
            "905-546-2424 ext. 3789 or email dentalclinic@hamilton.ca\" — links to carried "
            "prog_hamilton_adult_dental_clinic. 65+ routes to the Ontario Seniors Dental Care Program at "
            "905-546-2424 ext. 3789. THE ODSP DEPENDENT-ADULT TRAP applies here too and is the highest- "
            "value fact in the cluster: an adult child on a parent's ODSP is NOT covered by the ODSP "
            "dental card and must call Special Supports on 905-546-2590."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": (
            "4 emergency/treatment visits per Jan-Dec calendar period; max 4 symptomatic teeth per "
            "visit. Pre-approvals, where still accepted, are honoured 6 months from approval."),
        "program_mechanics": "",
    },
    {
        "program_id": "prog_hamilton_discretionary_denture",
        "name": "Discretionary Denture Program (City of Hamilton)",
        "short_name": "Hamilton dentures",
        "plain_language_summary": (
            "The City pays for dentures for adults on Ontario Works, ODSP or a low income, at its own "
            "fee schedule. You do not apply — your denturist or dentist sends a predetermination to "
            "the Special Supports Program by fax or mail, and when it is approved the City mails you "
            "an approval letter to take back to them. If you already have Canadian Dental Care Plan "
            "coverage you must claim there first and bring the Sun Life Explanation of Benefits: "
            "Ontario Works pays second, not first."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "City of Hamilton — Special Supports Program",
        "program_type": "reimbursement_funding", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "social_assistance_receipt_or_low_income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Fee guide title, verbatim: \"Ontario Works Adult; Ontario Disability Support Program and "
            "Low Income Denture Program Schedule of Services and Fees\". The ODSP door is the disability "
            "hook; the low-income door has none."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Free to the client at the City-set schedule; the published fee guide is the schedule the "
            "denturist is paid against, not a cap on the family."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/dental-denture-services",
        "amount_url": "https://www.hamilton.ca/sites/default/files/2026-07/supportprograms_DentureFeeGuide-July2026-accessible.pdf",
        "eligibility_url": "https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/dental-denture-services",
        "apply_url": "https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/dental-denture-services",
        "contact_url": "https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/dental-denture-services",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Fee guide \"Effective: July 1, 2026\", 270 KB PDF; City page Date modified 2026-07-02 — "
            "both loaded 200 OK 2026-08-20. Special Supports 905-546-2590, fax 905-546-2476, 1550 Upper "
            "James St Unit 14A. THE ROUTE IS THE DIFFERENCE FROM THE EMERGENCY DENTAL ROW, verbatim: "
            "\"At the participant's request the dental/denturist office can send the predetermination to "
            "the Special Supports Program either by fax or mail. When the predetermination is approved, "
            "the Special Supports Program will mail the applicant an approval letter to take to the "
            "denturist/dentist.\" The family does not apply — the denturist does, and the letter comes "
            "to the family. THE COORDINATION RULE, verbatim: \"Ontario Works is the second payor if the "
            "client has Canadian Dental Care Plan (CDCP) coverage. The Explanation of Benefits from Sun "
            "Life (CDCP) must be submitted with the Dental Claim form.\" CHAIN: full-mouth clearance "
            "before dentures is the one surviving pre-authorisation under "
            "prog_hamilton_discretionary_emergency_dental — the two programmes link."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_hamilton_funerals",
        "name": "Funerals, Burials and Cremations assistance (City of Hamilton)",
        "short_name": "Hamilton funeral assistance",
        "plain_language_summary": (
            "If someone dies in Hamilton and their estate cannot cover a basic funeral, burial or "
            "cremation, the City will pay at its approved rates. There is one thing you must do first "
            "and it is easy to miss in the hours after a death: call Special Supports on 905-546-2590 "
            "BEFORE anyone signs anything with a funeral home. The City will not reimburse a funeral "
            "once a contract is signed, and it will not pre-approve arrangements for someone who is "
            "still alive. If the person was receiving Ontario Works or ODSP, no application is needed "
            "— but eligibility is still reviewed."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "City of Hamilton — Special Supports Program",
        "program_type": "reimbursement_funding", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "estate_assets",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Estate-tested, not disability-tested. The disability relevance is the automatic route, "
            "verbatim: \"Applications are not required for deceased persons who were in receipt of "
            "Ontario Works (OW) or Ontario Disability Support Program (ODSP) benefits at their time of "
            "death, however, eligibility must be reviewed.\" Carried for the caregiver of an ODSP "
            "recipient, for whom this is the answer at the worst possible moment."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "KNOWN GAP, stated rather than estimated: the package rates are NOT published anywhere on "
            "the City's page — the raw HTML and extracted text were searched for '$' and 'rate' on "
            "2026-08-20 and neither appears. Two packages exist, \"two funeral packages according to "
            "rates approved\": Full Service (one visitation and service plus cremation and burial) and "
            "Immediate Disposition (no visitation or service). Call 905-546-2590 for the current "
            "schedule. Do not estimate an amount."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "Anatomy Act (unclaimed bodies, via the Regional Supervising Coroner)",
        "overview_url": "https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/funerals-burials-cremations",
        "amount_url": "",
        "eligibility_url": "https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/funerals-burials-cremations",
        "apply_url": "",
        "contact_url": "https://www.hamilton.ca/people-programs/financial-stability-supports/support-programs/funerals-burials-cremations",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Special Supports 905-546-2590, Mon-Fri 08:30-16:30. City page loaded 200 OK 2026-08-20; "
            "its own Date modified is 2022-06-25 — the oldest page in the batch, which is why "
            "confidence is medium and the standing frozen-rate caveat applies. The phone number matches "
            "the current Special Supports line published on three other 2026-dated City pages. THE TWO "
            "TRAPS, VERBATIM, AND THEY ARE THE REASON TO CARRY THE ROW: (1) \"City of Hamilton, Special "
            "Supports must authorize services before a contract is signed by next of kin, any relative "
            "or bona fide friend with a funeral home or cemetery. Special Supports will not reimburse "
            "the cost of a funeral, burial or cremation after a contract is signed.\" (2) \"Special "
            "Supports will not accept an application to pre-approve arrangements for a person which is "
            "not deceased.\" Together there is exactly one window and it opens at death and closes at "
            "signature — \"Contact can be made with the Special Supports Program immediately following "
            "a death.\" WHO CAN APPLY: next of kin, any relative, or a bona fide friend who has assumed "
            "responsibility; where there is no family or friend, \"arrangements can be made by a "
            "professional associated with the person (e.g. nursing home administrator, representative "
            "of a hospital, etc.).\" UNCLAIMED BODIES: \"The Regional Supervising Coroner will issue a "
            "written order to the Special Supports, under the Anatomy Act, to proceed with funeral "
            "arrangements.\" NOT COVERED: prayer cards, pallbearers, obituary notices, flowers, "
            "organist, clergy, headstones, urns where interment is not required, transfer of cremated "
            "remains out of province or country."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_flamborough_snow_angels",
        "name": "Snow Angels (Flamborough Connects) — Waterdown",
        "short_name": "Snow Angels Waterdown",
        "plain_language_summary": (
            "Free volunteer snow clearing in Waterdown for people on a low income who are 65 or older "
            "or identify as having a disability — sidewalk, windrow and the path to your main door, "
            "within 24 hours of a snowfall. Runs November 1 to March 31. One thing you have to decide "
            "before you apply: you cannot have this AND the City of Hamilton's Snow Clearing Subsidy. "
            "It is one or the other — $450 in cash from the City, or free labour here. If finding and "
            "managing a contractor is the hard part, the labour may be worth more than the money."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Flamborough Connects",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "household_income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Eligibility criterion verbatim: \"Be a senior (65+) or identify as a person with a "
            "disability\". NOTE THE CONTRAST WITH THE CITY SUBSIDY, and it is a real routing answer: "
            "Snow Angels says \"identify as a person with a disability\" — NOT \"physical disability\", "
            "which is what prog_hamilton_snow_clearing_subsidy requires. A Waterdown resident with a "
            "developmental or psychiatric disability plausibly fits Snow Angels where the City "
            "subsidy's wording is doubtful. Also required: \"Have no one in the household physically "
            "able to remove snow\"."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Free — volunteer labour, no cash. Verbatim: \"The Snow Angels program in Flamborough is "
            "free and runs from November 1 to March 31.\""),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "City of Hamilton Sidewalk Snow Clearing By-law (the compliance purpose)",
        "overview_url": "https://flamboroughconnects.ca/our-services/snow-angels/",
        "amount_url": "",
        "eligibility_url": "https://flamboroughconnects.ca/our-services/snow-angels/",
        "apply_url": "https://flamboroughconnects.ca/our-services/snow-angels/",
        "contact_url": "https://flamboroughconnects.ca/our-services/snow-angels/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "905-689-7880, admin@flamboroughconnects.ca, 163 Dundas St E, Hamilton ON L8N 2Z7. Own page "
            "loaded 200 OK 2026-08-20 (the own-site leg the sweep never load-checked); Red Book node "
            "41151 Last Full Update 2026-02-09; independently named on hamilton.ca's snow-clearing page "
            "(modified 2026-07-02). Own page returns no Last-Modified header — hence medium. "
            "** THE MUTUAL EXCLUSION, AND THE SWEEP HAD IT BACKWARDS. ** Flamborough Connects' own "
            "eligibility list says verbatim: \"Not be receiving the City of Hamilton Snow Clearing "
            "Subsidy\". A FAMILY CANNOT HOLD BOTH. The pool's build instruction read \"a Waterdown "
            "caregiver should get both\" — acting on that would send a family to apply for two things "
            "that disqualify each other. The honest answer is a choice: $450 cash from "
            "prog_hamilton_snow_clearing_subsidy, or free volunteer labour here. Recorded once as "
            "int_hamilton_snow_angels_subsidy_exclusive and quoted on both rows. CATCHMENT IS WATERDOWN "
            "ONLY, verbatim: \"Snow Angels is a volunteer-driven snow removal service for low-income "
            "seniors and/or individuals with disabilities living in the City of Hamilton. Flamborough "
            "Connects delivers this program for Waterdown residents only.\" ITS OWN INCOME TEST IS A "
            "FIFTH HAMILTON THRESHOLD and matches none of the City's tables, verbatim: \"Live on a low "
            "income (annual income of $40,000 or less for an individual or $50,000 or less for a "
            "couple)\". " + NO_NORMALISE + " PROOF: \"Flamborough Connects may request proof of "
            "eligibility, such as a Notice of Assessment, ODSP or CPP Disability statement, or "
            "Disability Tax Credit approval.\" SCOPE OF WORK: \"Volunteer Snow Angels remove snow from a "
            "resident's sidewalk, windrow and path leading to their main access door within 24-hours of "
            "a snowfall\" — matching the by-law's 24-hour requirement. ROUTE: call 905-689-7880 or email "
            "admin@flamboroughconnects.ca. SEASONAL, PHRASED TRUE IN BOTH WINDOWS: the programme runs "
            "November 1 to March 31, so it is between seasons in late August; refresh trigger 2026-11-01."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Runs each snow season, November 1 to March 31. Mutually exclusive with the City of Hamilton Snow Clearing Subsidy.",
        "program_mechanics": "",
    },
    # ═══════════ CHILD CARE, CHILDREN'S MENTAL HEALTH, FIRE, EMERGENCY ACCESS ═══════════
    {
        "program_id": "prog_hamilton_child_care_referral",
        "name": "Child Care Services Referral (City of Hamilton)",
        "short_name": "Hamilton child care referral",
        "plain_language_summary": (
            "The route into subsidized child care in Hamilton when the usual work-or-school "
            "requirement does not fit — because your child has special needs, or because you cannot "
            "care for your child due to your own illness or disability. It is the gate: therapeutic "
            "coordinators review the referral before a fee-subsidy application can even be made. You "
            "cannot refer yourself. Call 905-546-2424 ext. 7133 or email childcaresubsidy@hamilton.ca "
            "with the name and fax number of the professional who will refer you — a family doctor, "
            "paediatrician, specialist, public health nurse, resource teacher, support facilitator, "
            "speech-language pathologist, shelter or CAS worker."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "City of Hamilton — Child Care Subsidy Program (CMSM for child care)",
        "program_type": "service_eligibility_gateway", "acquisition_model": "gateway",
        "age_min": "0", "age_max": "4", "gateway_program_id": "", "is_gateway": "true",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "A disability hook on BOTH sides — the child's and the caregiver's — verbatim: \"A child "
            "care services referral is required if: If child care is required due to the special needs "
            "of a child or If the parent/guardian is unable to care for the child due to illness or "
            "disability or There is a high-risk family situation.\" No diagnosis list; the referring "
            "professional makes the case."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "The referral itself is free; its value is unlocking the fee subsidy behind it. CWELCC has "
            "cut participating providers' rates 52.75% below March 2022 and subsidised families' fees a "
            "further 50% since 2022-12-31."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamilton.ca/build-invest-grow/operating-business/child-care-licensees/child-care-fee-assistance",
        "amount_url": "",
        "eligibility_url": "https://www.hamilton.ca/build-invest-grow/operating-business/child-care-licensees/child-care-fee-assistance",
        "apply_url": "https://www.hamilton.ca/sites/default/files/2026-01/child-care-referral-form-dec2025.pdf",
        "contact_url": "https://www.hamilton.ca/build-invest-grow/operating-business/child-care-licensees/child-care-fee-assistance",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "City page Date modified 2025-04-01; referral form dated Dec 2025 in a 2026-01 upload "
            "directory — both loaded 200 OK 2026-08-20. Referral packages 905-546-2424 ext. 7133; "
            "subsidy line 905-546-4870 / childcaresubsidy@hamilton.ca; Child Care Subsidy Program, "
            "Lister Block, 28 James St N, 6th Floor, Hamilton ON L8R 2K1. WHAT IT DOES: it substitutes "
            "a professional's referral for the normal work-or-school requirement, and it is the gate — "
            "\"Referrals must be submitted for review by the therapeutic coordinators to determine "
            "eligibility prior to an application for child care fee subsidy being completed.\" THE "
            "FAMILY CANNOT SELF-REFER, verbatim: \"The referral must be completed by one of these "
            "approved professionals:\" Family Physician, Pediatrician, Specialist, Public Health, "
            "Shelters, Resource Teachers, Support Facilitator, Children's Aid Society workers, Speech "
            "and Language Pathologist. ROUTE CORRECTION: the page does NOT link the referral PDF today; "
            "its published route is \"To request a child care referral package Call 905-546-2424 ext. "
            "7133 or email childcaresubsidy@hamilton.ca with the name and fax number of the referring "
            "agent.\" The PDF still resolves and is stored, but phone/email is the primary route. AGES: "
            "from birth until the child is eligible for full-day kindergarten. A CAREGIVER-ILLNESS "
            "BRIDGE the sweep did not have, verbatim: \"In the event a parent/guardian needs to take a "
            "medical leave from their work or school, eligibility for child care fee subsidy can be "
            "extended for up to three months. A doctor's note must be provided...\" and if the leave "
            "outlasts three months, the parent \"may consider having a child care services referral "
            "submitted for review.\" THE ATTENDANCE RULE THAT ENDS A SUBSIDY, and it is a live risk for "
            "a medically fragile child: \"When a child is sick or absent for five or more days in a "
            "month operators are to make a comment on the Record of Attendance... Child care fee "
            "subsidy may be terminated or the number of approved days per week reduced if a child fails "
            "to attend on a regular basis.\" The protection is the \"break in service\" provision, which "
            "\"permits the parents/guardians to keep their eligibility... while not actively receiving "
            "it.\" DISCOVERY TRAP, confirmed: this family-facing route lives under "
            "/build-invest-grow/operating-business/child-care-licensees/ — the for-businesses tree — "
            "and is NOT on the family-facing Financial Support for Child Care page. Any benefits-shaped "
            "or family-shaped crawl misses it."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": (
            "Fee-subsidy eligibility can be extended up to three months during a parent's medical "
            "leave with a doctor's note; beyond that a services referral is the route."),
        "program_mechanics": "",
    },
    {
        "program_id": "prog_hamilton_child_adolescent_services",
        "name": "Child and Adolescent Services (City of Hamilton Public Health)",
        "short_name": "Hamilton Child & Adolescent Services",
        "plain_language_summary": (
            "A free children's mental health clinic run by the City. The walk-in is the part worth "
            "knowing: a 90-minute single session with a qualified therapist, no referral and no health "
            "card needed, at 100 Main Street East Suite 220 — Monday 9-12, Tuesday 1-7, Wednesday 9-7, "
            "Thursday 1-4, with the last walk-in taken 90 minutes before closing. There are a limited "
            "number of sessions each day, so \"walk in\" can still mean coming back tomorrow. Ongoing "
            "counselling is different: that needs a referral from Lynwood Charlton Centre. Call "
            "905-546-2424 ext. 3678."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "City of Hamilton — Public Health Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "mental_health",
        "diagnosis_gate_notes": (
            "Verbatim: \"Child and Adolescent Services is a community-based children's mental health "
            "clinic. It is part of Public Health Services in the City of Hamilton. We provide mental "
            "health counselling and treatment for children and youth, under 18, and their families. Our "
            "services are confidential and free.\" No diagnosis required. Presenting issues named on the "
            "page: social/emotional/behavioural difficulties, self-harm, suicidal thoughts, anxiety, "
            "depression, grief, gender and sexuality, trauma, fire setting, school difficulties. Team "
            "includes Occupational Therapy and Psychological Services."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free. No health card required for the walk-in.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamilton.ca/people-programs/public-health/mental-health/child-adolescent-services",
        "amount_url": "",
        "eligibility_url": "https://www.hamilton.ca/people-programs/public-health/mental-health/child-adolescent-services",
        "apply_url": "https://www.hamilton.ca/people-programs/public-health/mental-health/child-adolescent-services",
        "contact_url": "https://www.hamilton.ca/people-programs/public-health/mental-health/child-adolescent-services",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "City page Date modified 2026-08-07 — a first-party dated artifact thirteen days old when "
            "loaded 200 OK on 2026-08-20. 905-546-2424 ext. 3678; 100 Main St. East, Suite 220 (2nd "
            "floor, use the Commercial Entrance); Mon-Fri 08:30-16:30. Second site: Eva Rothwell "
            "Centre, 460 Wentworth St. N — call ext. 3678 for current availability and other community "
            "sites. THREE DOORS AND ONLY THE FIRST IS SELF-SERVE. (1) Walk-in single-session therapy, "
            "verbatim: \"single session therapy with a qualified therapist, typically lasting 90 "
            "minutes. This service is free, confidential with no referral and no health card needed.\" "
            "Hours at 100 Main St E Suite 220: Mon 9-12, Tue 13-19, Wed 9-19, Thu 13-16. \"The last "
            "walk-in accepted 90 mins before closing time.\" \"Walk-in sessions are available on a "
            "first-come, first-serve basis. There are a limited number of sessions every day.\" (2) "
            "Ongoing counselling is NOT self-referral, verbatim: \"To request ongoing counselling and "
            "therapy services, you will need a referral from Lynwood Charlton Centre (LCC).\" That gives "
            "carried loc_lynwood_charlton its actual function — it is the intake body behind the City's "
            "walk-in clinic. (3) Virtual: One Stop Talk / Parlons maintenant, for children and youth "
            "under 18 anywhere in Ontario, Mon-Fri 12:00-20:00 — \"Immediate access to free therapy; no "
            "prior booking or appointment required.\" (carried as loc_one_stop_talk). Live on the page: "
            "\"NEW: Mental health workshops are now available. Call 905-546-2424 ext. 3678.\" CAVEAT the "
            "answer must carry: the daily cap means \"walk in\" can still mean \"come back tomorrow\" — "
            "the page says so and the answer should too."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_hamilton_alarmed_and_ready",
        "name": "Alarmed and Ready Program (Hamilton Fire Department)",
        "short_name": "Alarmed and Ready",
        "plain_language_summary": (
            "Hamilton firefighters will come to your home and install or replace smoke and carbon "
            "monoxide alarms, free of charge, if you own your home and are a senior, have a physical "
            "disability, or are on a low income. Appointments run 8am to 8pm Monday to Friday — call "
            "905-546-2424 ext. 1380 or email fire.prevention@hamilton.ca. If you rent, this visit is "
            "not for you: your landlord is legally responsible for your alarms. But the same number is "
            "still your route — Fire Prevention will follow up with a landlord who is not maintaining "
            "them."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "City of Hamilton — Hamilton Fire Department, Fire Prevention",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "low_income_or_senior_or_physical_disability",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "\"PHYSICAL disability\" — the City's own narrowing, verbatim: \"If you own your home and "
            "are a senior, have a physical disability or are running your household on a low income, "
            "firefighters will come to your home and either replace your batteries or fully install the "
            "correct number of smoke and/or carbon monoxide alarms for your home, free of charge.\" DO "
            "NOT WRITE \"a disability\": this is the second City programme gated on physical disability "
            "specifically (the other is prog_hamilton_snow_clearing_subsidy). A developmental or "
            "psychiatric disability alone is not obviously covered — though the low-income door is open "
            "to anyone. The companion smoke-alarm page does add a design point worth surfacing: \"Make "
            "sure your smoke and CO alarms meet the needs of all your family members, including those "
            "with sensory or physical disabilities.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free — alarms and installation both, \"free of charge\".",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "Ontario Fire Code (landlord responsibility for alarms in rental units)",
        "overview_url": "https://www.hamilton.ca/home-neighbourhood/emergency-services/fire-department/fire-safety-education-public-events-and",
        "amount_url": "",
        "eligibility_url": "https://www.hamilton.ca/home-neighbourhood/emergency-services/fire-department/fire-safety-education-public-events-and",
        "apply_url": "",
        "contact_url": "https://www.hamilton.ca/home-neighbourhood/emergency-services/fire-department/fire-safety-education-public-events-and",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-546-2424 ext. 1380, fire.prevention@hamilton.ca, 55 King William St. City page Date "
            "modified 2025-09-02, loaded 200 OK 2026-08-20; companion smoke-alarms/CO page modified "
            "2026-02-02; corroborated off-site by Red Book node 41450, Last Full Update 2026-04-20. "
            "URL MOVED — the pool's stored path under /city-council/news-notices/emergency-services/ "
            "404s; the City moved the whole fire tree to /home-neighbourhood/emergency-services/. Store "
            "only the new path. APPOINTMENT HOURS: \"Appointments are available between 8 am and 8 pm, "
            "Monday to Friday.\" CO ALARMS TOO, not just smoke: \"install the correct number of smoke "
            "and/or carbon monoxide alarms\". THE EXCLUSION AND ITS ALTERNATIVE, verbatim, and this is "
            "the answer for the larger half of our population: \"This program is only available to "
            "eligible homeowners. If you live in a rental unit (house or apartment), your landlord is "
            "responsible for installing and maintaining your smoke and carbon monoxide alarms. If you "
            "live in a rental property, and have concerns with smoke or CO alarm operation, maintenance "
            "or installation, call the Fire Prevention at 905-546-2424 x1380.\" A renter is not eligible "
            "for the visit but has a real enforcement route at the same number."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_hamilton_t911",
        "name": "Text with 911 (T9-1-1) — Hamilton Police Service",
        "short_name": "Hamilton T9-1-1",
        "plain_language_summary": (
            "Emergency access by text for people who are Deaf, deafened, hard of hearing or "
            "speech-impaired. The mechanism is the opposite of what the name suggests, and getting it "
            "wrong in an emergency is dangerous: you still CALL 9-1-1. Texting the digits 9-1-1 does "
            "not reach anyone. When you call, the operator sees that your phone is registered and, if "
            "nobody answers their voice question, starts texting you. So: place the call, leave the "
            "line open, say nothing, and wait for the text. The other half matters just as much — you "
            "have to register with your own wireless carrier in advance. A phone that was never "
            "registered will not work when you need it."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Hamilton Police Service (delivering the national T9-1-1 service)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory",
        "diagnosis_gate_notes": (
            "Verbatim, Hamilton Police: \"persons who are Deaf, Deafened, Hard of Hearing or Speech "
            "Impaired (DHHSI)\". National site: \"T9-1-1 is a service available to you if you are part "
            "of the deaf, deafened, hard of hearing or speech impaired (DHHSI) community.\" No "
            "assessment or certification — registration is with the wireless carrier."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No fee for the service; an active wireless subscription is required.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://hamiltonpolice.on.ca/report-crime/text-9-1-1",
        "amount_url": "",
        "eligibility_url": "https://hamiltonpolice.on.ca/report-crime/text-9-1-1",
        "apply_url": "https://www.textwith911.ca/",
        "contact_url": "https://hamiltonpolice.on.ca/report-crime/text-9-1-1",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Hamilton Police Service, Central Station, 155 King William St, Hamilton ON L8R 1A7. Both "
            "the Service's own page and textwith911.ca loaded 200 OK 2026-08-20 — neither had been "
            "loaded by the sweep. Red Book node 6306 Last Full Update 2026-03-13 corroborates the "
            "service is current. ** THE MECHANISM CORRECTION IS WHY THIS ROW EXISTS. ** The directory "
            "record the sweep relied on reads like \"you can text 911\". The Service's own page says the "
            "opposite, verbatim: \"Users will continue to call 9-1-1. A text sent to the digits 9-1-1 "
            "will not be delivered to emergency services.\" \"As the 9-1-1 operator answers the call "
            "normally, they will also receive a notification that this caller's phone is registered "
            "with the Text with 9-1-1 service.\" \"If no answer to the operator's voice question is "
            "received, the operator will then begin sending text messages to the registered phone.\" A "
            "row that said \"text 911\" would be actively dangerous. THE PREREQUISITE, and the reason to "
            "surface this unasked: \"Register with their wireless service provider to enable this "
            "service.\" Registration happens BEFORE an emergency, at the carrier — a family that has not "
            "registered cannot use it when they need it. DEVICE: \"Have a compatible cell phone and "
            "active wireless subscription. Generally, 3G, 4G and GSM phones will support Text with "
            "9-1-1. It is recommended that users contact their wireless provider to confirm their cell "
            "model is supported.\" textwith911.ca publishes instructional videos in American Sign "
            "Language and a \"current service availability\" section — \"T9-1-1 will be made available "
            "in specific areas when the appropriate network upgrades have been completed\" — so "
            "availability is area-by-area; Hamilton Police say they offer it. CONFIDENCE IS MEDIUM ON "
            "CURRENCY: the police page's own Date modified is 2020-03-09. The Red Book's 2026-03-13 "
            "update is the corroborating leg; set a refresh trigger. COVERAGE: \"text with 911\" / "
            "\"T9-1-1\" returned 0 rows across data/programs.csv and data/local_resources.csv as of "
            "2026-08-20 — emergency access for deaf and speech-impaired people was a zero-coverage axis."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ═══════════ HAMILTON PUBLIC LIBRARY ═══════════
    {
        "program_id": "prog_hpl_home_library_service",
        "name": "Home Library Service (Hamilton Public Library)",
        "short_name": "HPL Home Library Service",
        "plain_language_summary": (
            "Hamilton Public Library brings books, audiobooks and other materials to your door if you "
            "cannot get to a branch. The eligibility line is unusually generous and worth reading "
            "twice: it covers being housebound \"because of age, illness, frailty, or caregiver "
            "responsibilities\" — so a caregiver who cannot leave the house qualifies in their own "
            "right, not just the person they care for. Free, no late fines, postage-paid returns. "
            "Call 905-546-3200 x 3222 or email HLS@hpl.ca. Expect four to six weeks from applying to "
            "the first delivery."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Hamilton Public Library (a City of Hamilton board)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "HPL's own page, verbatim: \"Homebound or institutionalized for three months or more "
            "because of age, illness, frailty, or caregiver responsibilities.\" THE CAREGIVER CLAUSE IS "
            "LOAD-BEARING AND IT IS ON THE OWN SITE, not just in a directory: a person housebound "
            "BECAUSE THEY ARE CARING FOR SOMEONE qualifies independently. That is genuinely rare across "
            "Layer 1 and it is directly ours. Catchment, verbatim: \"The Home Library Service provides "
            "library materials to Hamilton residents unable to get to any of our 23 branches or "
            "Bookmobile sites.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free — no charge, no late fines, postage-paid returns.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hpl.ca/Home-Library-Service",
        "amount_url": "",
        "eligibility_url": "https://www.hpl.ca/Home-Library-Service",
        "apply_url": "https://www.hpl.ca/Home-Library-Service",
        "contact_url": "https://www.hpl.ca/Home-Library-Service",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-546-3200 x 3222, HLS@hpl.ca, chat at hpl.ca. Own page loaded 200 OK 2026-08-20 (the "
            "own-site leg the sweep never load-checked); corroborated off-site by Red Book node 10091, "
            "Last Full Update 2026-06-29. Currency: HPL publishes live service alerts, newest "
            "2026-08-13. CONTACT CORRECTION: the pool carried 905-546-3200 ext 1001 from the Red Book; "
            "HPL's own page today publishes x 3222. Own-site leg wins — ship 3222. ROUTE: apply online, "
            "or \"ask a caregiver to pick up a form in-Branch\"; the Red Book adds \"Online application "
            "form may be submitted by a family member, friend, or caregiver on behalf of an "
            "individual.\" THE WAIT, new and not in the pool: \"it may take 4-6 weeks from the time of "
            "application to the first delivery.\" A SECOND, FEDERAL ACCOMMODATION NESTED INSIDE A "
            "MUNICIPAL SERVICE, verbatim: \"Canada Post offers a Delivery Accommodation Program to help "
            "you post packages to the library due to physical limitations. For more information about "
            "this program, please call Canada Post at 1-844-454-3009.\" RETURNS: postage-paid envelope, "
            "or family and friends can return items at any branch — \"return them at your convenience.\" "
            "PAIRS WITH prog_hpl_cela for someone who is both housebound and print-disabled. Parent "
            "organisation row: loc_hamilton_public_library."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_hpl_cela",
        "name": "CELA — Centre for Equitable Library Access (via Hamilton Public Library)",
        "short_name": "HPL CELA",
        "plain_language_summary": (
            "More than 85,000 books, magazines and newspapers in audio, e-text and braille, free, "
            "through your Hamilton library card. The eligibility test is broader than most people "
            "expect: it is difficulty reading print \"because of a visual, physical or learning "
            "disability\" — so it reaches dyslexia and physical conditions that make holding or turning "
            "a book hard, not only blindness and low vision. You register yourself on CELA's website; "
            "there is no assessment and no gatekeeper."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Centre for Equitable Library Access, accessed through Hamilton Public Library",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory|physical_disability",
        "diagnosis_gate_notes": (
            "HPL's own page, verbatim: \"Do you have difficulty reading print? If you have trouble "
            "reading print because of a visual, physical or learning disability the Hamilton Public "
            "Library offers lots of other ways to read.\" The test is PRINT DISABILITY BROADLY — visual, "
            "physical AND learning — which reaches far more people than a blind-and-low-vision row "
            "would, and it is stated in the source's own words. Access is via an HPL card, which is "
            "free to Hamilton residents."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free with a Hamilton Public Library card.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hpl.ca/articles/cela-centre-equitable-library-access",
        "amount_url": "",
        "eligibility_url": "https://www.hpl.ca/articles/cela-centre-equitable-library-access",
        "apply_url": "https://www.hpl.ca/articles/cela-centre-equitable-library-access",
        "contact_url": "https://www.hpl.ca/access",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "askhpl@hpl.ca, or any HPL branch. Both the CELA article and the parent hpl.ca/access page "
            "loaded 200 OK 2026-08-20; the parent Accessibility Services page carries live alerts to "
            "2026-08-13. OFFER, verbatim: \"Titles for all ages in audio, e-text and braille; More than "
            "85,000 books, magazines and newspapers; Materials in English and French, with expanding "
            "access to other languages.\" ROUTE, verbatim including HPL's own doubled article: "
            "\"Register for CELA service using the new self-registration form found at the the CELA "
            "website.\" Self-registration — no gatekeeper, no assessment. Antonio carries loc_cela as "
            "the national body; this row is the Hamilton door into it through HPL membership. PAIRS "
            "with prog_hpl_home_library_service for someone who is both housebound and print-disabled. "
            "Parent organisation row: loc_hamilton_public_library."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ═══════════ EARLY IDENTIFICATION, SMARTSTART, SCHOOL THERAPY ═══════════
    {
        "program_id": "prog_early_words",
        "name": "Early Words Preschool Speech and Language Program (Hamilton)",
        "short_name": "Early Words",
        "plain_language_summary": (
            "Free speech and language assessment and therapy for Hamilton children from birth to "
            "school entry, funded by the Province and run by ASCY with Ron Joyce Children's Health "
            "Centre. Parents refer their own child — no doctor's note needed — through the online "
            "intake form at ascy.ca/intake or by calling 905-381-2828 ext. 224. Assessment and "
            "intervention are also available in French. There is a routing rule worth knowing before "
            "you call: if speech and language is the only concern, Early Words is the right door; if "
            "there are also behavioural or developmental concerns, or a suspected or confirmed "
            "diagnosis like autism or cerebral palsy, the right door is RJCHC on 905-521-7950. The "
            "wrong door costs months on the wrong waitlist."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Affiliated Services for Children and Youth (ASCY), with HHS Ron Joyce Children's Health Centre",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "4", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "developmental_disability",
        "diagnosis_gate_notes": (
            "The hard age gate is on the intake form itself, verbatim: \"Child's Date of Birth — Child "
            "must be under 5 years of age.\" Programme scope, verbatim: \"Children with speech and "
            "language only needs are seen at Early Words.\" No diagnosis required — a parent's concern "
            "is enough. NB the pool's quote beginning \"You can register for the program if you have "
            "concerns about your child's speech or language development...\" is NOT on ASCY's programme "
            "page as of 2026-08-20; source it from ontario.ca or leave it out."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free — \"Funded by the Government of Ontario.\"",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://ascy.ca/families/preschool-speech-language/early-words-preschool-speech-and-language-program/",
        "amount_url": "",
        "eligibility_url": "https://ascy.ca/families/preschool-speech-language/early-words-preschool-speech-and-language-program/",
        "apply_url": "https://ascy.ca/intake/",
        "contact_url": "https://ascy.ca/contact/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "1425 Cormorant Road, Suite 101, Ancaster ON L9G 4V5; 905-381-2828; waitlist status ext. "
            "245; the ministry publishes ext. 224 for referrals; fax 905-385-2778; "
            "earlywrd@earlywords.ca. ASCY pages and the live 4-step intake form all loaded 200 OK "
            "2026-08-20. CURRENCY LEG IS THE MINISTRY, not ASCY: ontario.ca/page/preschool-speech-and-"
            "language-program \"Updated: January 20, 2026\" lists \"Hamilton Preschool Speech and "
            "Language / Affiliated Services for Children and Youth / Tel: 905-381-2828 ext. 224\". "
            "ASCY's own site carries only a © 2025 footer. ** CATCHMENT IS HAMILTON ONLY, and this is "
            "the one thing a builder must not blur. ** ASCY runs three provincial programmes with THREE "
            "DIFFERENT catchments: Blind-Low Vision and Infant Hearing serve Hamilton, Niagara, Brant "
            "and Haldimand-Norfolk; Early Words serves \"Hamilton families\" only, and the ministry's "
            "own heading for it is the bare word \"Hamilton\". A Niagara or Brant family sent here is "
            "sent to the wrong door. Store the catchment source as ascy.ca's About block, NOT the "
            "programme page — the programme page carries no catchment prose at all. ** THE ROUTING "
            "RULE, verbatim and confirmed on the live page: \"Children with speech and language only "
            "needs are seen at Early Words.\" / \"Children with additional rehabilitation needs, "
            "including behavioural, developmental, or those with a suspected or confirmed diagnosis of "
            "autism, cerebral palsy or other diagnosis are seen at RJCHC. Please contact 905-521-7950.\" "
            "(905-521-7950 is a different line from the 905-521-2100 main number on carried loc_rjchc — "
            "carry both, do not reconcile them.) ** DO NOT STORE earlywords.ca AS A URL, and the reason "
            "matters because the next freshness pass will re-litigate it: the domain is NOT dead. "
            "Tested 2026-08-20 — http:// 302s to ascy.ca, https:// fails at the TLS layer with no HTTP "
            "status, DNS resolves, and a live Microsoft 365 MX record exists. The failure is TLS-only. "
            "earlywrd@earlywords.ca IS safe to publish (live MX, and ASCY publishes the mailto itself). "
            "Refresh trigger: re-test https://earlywords.ca/ specifically; if a certificate appears the "
            "domain becomes storable. ALSO IN FRENCH: \"Assessment and intervention is also available in "
            "French.\" DISCHARGE RULE, verbatim: \"Children are discharged from Early Words when they "
            "have reached age-appropriate skills, transitioned to school, moved to another community or "
            "at the family's request\" and \"Preschool Speech and Language services and those offered by "
            "your School Board are coordinated to make the transition from preschool to school-based "
            "services as easy as possible.\" A SERVICE FAMILIES MISS: \"Ask A Professional Drop-In - "
            "Drop-ins are scheduled once monthly at EarlyON Centres throughout Hamilton. There is a "
            "Speech-Language Pathologist and an Early Childhood Resource Consultant available to answer "
            "questions...\" ONWARD REFERRALS the SLP can make: \"These may include: RJCHC, Contact "
            "Hamilton, a hearing assessment or other community resources\" — Contact Hamilton is carried "
            "as loc_contact_hamilton. Parent organisation row: loc_ascy."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_hamilton_smartstart_hub",
        "name": "SmartStart Hub — Hamilton (Hamilton Health Sciences)",
        "short_name": "Hamilton SmartStart Hub",
        "plain_language_summary": (
            "Hamilton's designated front door for any concern about a child's development, from birth "
            "to 19 (or 21 if still in school). You do not need a diagnosis and you do not need a "
            "referral — families can refer themselves using the Family Referral Form, or call the "
            "intake office on 905-521-2100 ext. 77950. It sits with the Developmental Rehabilitation "
            "Program at Ron Joyce Children's Health Centre. One honest gap: the page does not say "
            "whether there is any charge, so ask when you call."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Hamilton Health Sciences — Developmental Rehabilitation Program, Ron Joyce Children's Health Centre",
        "program_type": "service_eligibility_gateway", "acquisition_model": "gateway",
        "age_min": "0", "age_max": "21", "gateway_program_id": "", "is_gateway": "true",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "NO DIAGNOSIS GATE IS STATED — that is the point of a SmartStart Hub. Verbatim: "
            "\"SmartStart Hubs serve children and youth from birth until the age of 19, or up to age 21 "
            "if they are in school and living in Ontario.\" The trigger, verbatim: \"Do you have "
            "concerns about your child's development? Are you unsure what your child's developmental "
            "support needs are? Are you unsure what services to seek or how to access them?\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "COST IS NOT STATED on the page and the row must not say \"free\". A phone-ledger question "
            "is open on the cost field alone: 905-521-2100 ext. 77950, \"Is there any charge to a "
            "family for SmartStart Hub intake?\""),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/developmental-pediatrics-and-rehabilitation/smartstart-hub/",
        "amount_url": "",
        "eligibility_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/developmental-pediatrics-and-rehabilitation/smartstart-hub/",
        "apply_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/developmental-pediatrics-and-rehabilitation/smartstart-hub/",
        "contact_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/developmental-pediatrics-and-rehabilitation/smartstart-hub/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Intake Office 905-521-2100 ext. 77950; RJCHC, 325 Wellington St N. Page loaded 200 OK "
            "2026-08-20; per-URL sitemap lastmod 2025-10-29. Self-designation, verbatim: \"Our "
            "Developmental Rehabilitation Program is proud to serve as the SmartStart Hub for "
            "Hamilton.\" and \"In Hamilton, we're here to support you and your family in getting the "
            "help you need.\" ROUTE: families can self-refer — the page publishes both a Professional "
            "Referral Form and a Family Referral Form. URL CORRECTION: the pool's "
            "ontario.ca/page/smartstart-hubs slug is not what the live page points to; it points to "
            "www.ontario.ca/page/childrens-rehabilitation-services. Store that, not the 404 slug. "
            "CAVEAT: ext. 77950 is SHARED with School Based Rehabilitation Services and the Children's "
            "Developmental Rehabilitation Program — it is the Developmental Rehabilitation intake line, "
            "not a SmartStart-specific number. Do not imply a dedicated line. ** THE COVERAGE-AUDIT "
            "FACT WORTH RECORDING: the symmetry detector reports Hamilton's smartstart_or_child_access "
            "cell as filled by TEN rows and every one of them is a keyword false positive (Contact "
            "Hamilton, DSOHNR, Passport HN, OH atHome, CLH, YWCA, Karis, Bethesda, Lynwood Charlton and "
            "Special Olympics all match on generic access/start wording). A cell can be filled by "
            "noise. ** COMPLEMENTARY, NOT DUPLICATE: carried loc_contact_hamilton (905-570-8888) remains "
            "the children's and developmental single front door and the child/youth respite route."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_rjchc_school_based_rehab",
        "name": "School Based Rehabilitation Services (Ron Joyce Children's Health Centre)",
        "short_name": "SBRS Hamilton",
        "plain_language_summary": (
            "Occupational therapy, physiotherapy and speech-language pathology delivered inside "
            "publicly funded Hamilton schools by Ron Joyce Children's Health Centre. The rule that "
            "surprises most parents: you cannot refer your own child. The school refers, through the "
            "RJCHC intake team — so the conversation you need is with your child's teacher or "
            "principal, not with the hospital. Which school your child attends decides where the "
            "therapy comes from: publicly funded schools get it here, while private school and home "
            "schooling get OT, PT and speech from Ontario Health atHome instead."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Hamilton Health Sciences — McMaster Children's Hospital / Ron Joyce Children's Health Centre",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "4", "age_max": "21", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: \"provides access to occupational therapy, physiotherapy, and speech-language "
            "pathology services for students with rehabilitation/habilitation needs. These services are "
            "provided in-school help students attend school, participate in school routines, and "
            "receive instruction in publicly funded education settings.\" (HHS's own grammar, "
            "reproduced.) Functional need, not diagnosis."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Cost is not stated on the page. Do not write \"free\".",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/developmental-pediatrics-and-rehabilitation/school-based-rehabilitation-services/",
        "amount_url": "",
        "eligibility_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/developmental-pediatrics-and-rehabilitation/school-based-rehabilitation-services/",
        "apply_url": "",
        "contact_url": "https://www.hamiltonhealthsciences.ca/areas-of-care/developmental-pediatrics-and-rehabilitation/school-based-rehabilitation-services/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "905-521-2100 ext. 77950, fax 905-577-8029; RJCHC, 325 Wellington St N. Hours Mon and Fri "
            "08:00-18:00, Tue/Wed/Thu 08:00-19:30. Page loaded 200 OK 2026-08-20. ** NOT "
            "SELF-REFERABLE — the single most important routing fact on the row: \"All new referrals for "
            "School Based Rehabilitation Services will continue to be done by the child's home school "
            "through the Intake team at RJCHC. Please talk to your child's teacher or principal about "
            "referrals.\" ** CURRENCY IS THE WEAK LEG AND CONFIDENCE IS MEDIUM FOR IT: the page still "
            "carries its January-2020 launch prose verbatim (\"Beginning in January 2020, McMaster "
            "Children's Hospital - Ron Joyce Children's Health Centre staff will commence delivery of "
            "School-Based Rehabilitation Services (SBRS) in publically funded schools...\" — HHS's own "
            "typo \"publically\") and its only timestamp is a per-URL sitemap lastmod of 2025-01-15 "
            "shared with three other pages, i.e. a bulk migration date, not a review. What reads as "
            "maintained is the present-tense FAQ block. The service plainly runs; the row must not "
            "imply a fresh page. ** THE DECISION-CHANGING SPLIT, confirmed from both sides: PUBLICLY "
            "FUNDED SCHOOL -> OT/PT/SLP comes from SBRS here, and Ontario Health atHome delivers only "
            "Nursing, Diet and nutrition counseling, Information and referral, and Coordination of "
            "services (its own words: \"Therapy services are not offered through Ontario Health atHome. "
            "If you are looking for school-based therapy services in public schools, you can find the "
            "information through the provincial Children's Treatment Centres.\"). PRIVATE SCHOOL OR HOME "
            "SCHOOLING -> OH atHome DOES deliver OT, PT and speech, plus personal support. See "
            "prog_oh_athome_school_health. ** THE FOUR BOARDS ARE NAMED BY RETIRED NAMES ON HHS'S PAGE "
            "and a builder must map them, never publish them: HHS writes \"Conseil Scolaire De District "
            "Catholique Centre-Sud\" (renamed Conseil scolaire catholique MonAvenir in 2017, carried as "
            "loc_cscmonavenir_specialed) and \"Conseil Scolaire De District\" (a truncation of Conseil "
            "scolaire Viamonde, carried as loc_csviamonde_specialed), alongside HWDSB and HWCDSB."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_oh_athome_school_health",
        "name": "School Health Support Services (Ontario Health atHome)",
        "short_name": "OH atHome school supports",
        "plain_language_summary": (
            "Health supports delivered at school — and what you get depends on the kind of school. In a "
            "publicly funded school, Ontario Health atHome provides nursing, dietitian input, and "
            "referral and coordination; therapy comes from the children's treatment centre instead. In "
            "a private school or home schooling, Ontario Health atHome provides occupational therapy, "
            "physiotherapy, speech and language therapy and personal support as well. In every case "
            "except home schooling, the school principal or special education representative has to "
            "make the referral — nothing starts until that arrives. Home-schooling families are the one "
            "group who can refer directly: call 1-833-515-1234."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Ontario Health atHome — Hamilton Niagara Haldimand Brant",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "4", "age_max": "21", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "A three-part test, identical for public and private school, verbatim: \"Has a valid "
            "Ontario health card * Is registered as a student at a school as defined under the "
            "Education Act * Would experience a significant disruption in school attendance, "
            "instruction or participation without the support of this program\". Home schooling adds: "
            "\"Has a valid letter of satisfactory instruction from their local school or local school "
            "board.\" Functional, not diagnostic — the third clause is the disability hook."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Publicly funded; no fee to the family.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "Education Act (definition of a school)",
        "overview_url": "https://ontariohealthathome.ca/community-care/school-supports/school-support-services/",
        "amount_url": "",
        "eligibility_url": "https://ontariohealthathome.ca/community-care/school-supports/school-support-services/",
        "apply_url": "",
        "contact_url": "https://ontariohealthathome.ca/contact/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "1-833-515-1234, seven days a week, 365 days a year — published on this page too, which is "
            "a THIRD independent corroboration of the intake-number correction on loc_oh_athome_hnhb "
            "(the carried 1-866-790-4642 is the HNHB patient-relations/complaints line). Page loaded "
            "200 OK 2026-08-20; ontariohealthathome.ca publishes no date-modified, so confidence is "
            "medium on currency. Delivered locally through the HNHB region and its Hamilton office at "
            "211 Pritchard Road Unit 1, Hamilton ON L8J 0G5. THE THREE SERVICE MENUS DIFFER BY SCHOOL "
            "TYPE AND THAT IS THE WHOLE POINT OF THE ROW — Public: Nursing, Diet and nutrition "
            "counseling, Information and referral services, Coordination of services. Private: Nursing, "
            "OCCUPATIONAL THERAPY, PHYSIOTHERAPY, SPEECH AND LANGUAGE THERAPY, Diet and nutrition "
            "counseling, Information and referral, Coordination of services, PERSONAL SUPPORT SERVICES. "
            "Home school: same as private. \"Private school\" is defined on the page: \"Schools that do "
            "not receive public funding such as Montessori, faith-based schools, etc.\" THE REFERRAL "
            "GATE APPLIES TO PRIVATE SCHOOL TOO — identical wording for both: \"A referral from the "
            "student's school principal or special education representative is required. Parents may "
            "contact either the school or Ontario Health atHome to begin the process. Eligible services "
            "will not be initiated until a referral is received from the school and an assessment and "
            "care plan have been completed by a care coordinator.\" HOME SCHOOLING IS THE ONLY "
            "DIRECT-REFERRAL ROUTE, verbatim: \"Parents and families can refer directly to Ontario "
            "Health atHome. Please contact 1-833-515-1234 for more information.\" THE PRIORITY RULE, "
            "verbatim: \"These supports are provided on a priority-needs basis and children with "
            "complex needs requiring assistance in order to safely attend school are the top priority. "
            "A care coordinator will assess the student's needs and create a supportive care plan for "
            "the individual.\" Pairs with prog_rjchc_school_based_rehab: same child, different school "
            "type, different provider."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ═══════════ ABLELIVING SERVICES (prerequisite provider: loc_ableliving_services) ═══════════
    {
        "program_id": "prog_ableliving_community_outreach",
        "name": "Community Outreach Services — attendant care (AbleLiving Services)",
        "short_name": "AbleLiving Community Outreach",
        "plain_language_summary": (
            "Free, scheduled personal support at home in the Hamilton area — bathing, toileting, range "
            "of motion, daily living activities and light housekeeping, in your own home. There is a "
            "gate that matters more than the diagnosis wording and it is easy to miss: you must be able "
            "to direct your own care, or have someone who can do it for you as backup. Call "
            "905-692-4465."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "AbleLiving Services (a Thrive Group organisation)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "TWO LEGS THAT DISAGREE, and both are carried rather than one being silently picked. Red "
            "Book, verbatim: \"Open to all adults with a permanent physical disability.\" AbleLiving's "
            "OWN site is broader and does NOT say permanent: \"Community Outreach Services is designed "
            "to support individuals to live at home safely by providing essential, non-medical, "
            "personal support services for older adults and persons with disabilities on a scheduled "
            "basis.\" ** THE REAL GATE IS SELF-DIRECTION and it appears only on the own site: \"Clients "
            "living in their own home, living in the community, must be able to direct their care needs "
            "and/or have an alternative support person or resource as a backup support if needed.\" A "
            "person who cannot direct their own care and has nobody to do it for them is not eligible. "
            "That sentence matters more than \"permanent physical disability\" and the Red Book does not "
            "carry it."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Red Book Fee: None — no charge for the funded stream. AbleLiving's directory record adds "
            "\"Varies per program\" at the organisation level, and a separate fee-for-service option "
            "exists; confirm which stream you are being offered."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://ableliving.org/programs/",
        "amount_url": "",
        "eligibility_url": "https://ableliving.org/programs/",
        "apply_url": "",
        "contact_url": "https://ableliving.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-692-4465, info@ableliving.org, fax 905-692-4622, 565 Sanatorium Rd, Hamilton ON L9C "
            "7N4, Mon-Fri 9-5. Legs loaded 200 OK 2026-08-20: ableliving.org/ and /programs/, Red Book "
            "node 27906 (Last Full Update 2025-10-06), HNHB Healthline 178878 (\"last completely updated "
            "on August 11, 2026\"). Own site names the stream \"Hamilton Community Outreach — Services "
            "in the greater Hamilton area.\" WHAT YOU GET, Red Book verbatim: \"essential, non-medical "
            "personal support services for activities of daily living such as bathing and toileting, "
            "range of motion exercises, daily living activities, and light housekeeping. All services "
            "are provided in the client's own home.\" ROUTE: \"Contact for more information.\" Scheduled "
            "service, not on-demand. Specialised tasks can be delegated: \"Specialized services can be "
            "transferred to a personal attendant staff by a regulated health professional arranged "
            "through H&CCSS deemed appropriate after assessment\" (the record's legacy name for Ontario "
            "Health atHome). ⚠ SITE DEFECT a builder must know: only ableliving.org/ and /programs/ are "
            "safe to store — /our-story/, /recharge/ and /publications/ all 404 while still being linked "
            "from the live menu. RELATED STREAMS on the same page, Hamilton-relevant but not modelled "
            "as rows: Falls Prevention Programs, Let's Go Home Program, Community Connector Programs, "
            "Community Navigation Services. Provider row: loc_ableliving_services."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_ableliving_homemaking",
        "name": "Homemaking Program (AbleLiving Services)",
        "short_name": "AbleLiving Homemaking",
        "plain_language_summary": (
            "Free light housekeeping, meal preparation and laundry at home in Hamilton for adults 18 "
            "and over living with a disability — you direct what gets done. This is Hamilton's actual "
            "homemaking answer. It has a ceiling worth knowing: it is described as low-acuity care, so "
            "it is not personal care. If what you need is help with bathing or toileting, ask about "
            "Community Outreach Services instead. Same number: 905-692-4465."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "AbleLiving Services (a Thrive Group organisation)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "BROADER than the attendant-care programme beside it. Red Book, verbatim: \"Open to all "
            "adults with a disability.\" Age Range: \"ages 18 and older\". Own site, verbatim: "
            "\"Community Home Support ... Client directed light housekeeping services for adults living "
            "with disabilities in their own homes in Hamilton. Low acuity care.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Red Book Fee: None.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://ableliving.org/programs/",
        "amount_url": "",
        "eligibility_url": "https://ableliving.org/programs/",
        "apply_url": "",
        "contact_url": "https://ableliving.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-692-4465, info@ableliving.org, 565 Sanatorium Rd, Hamilton ON L9C 7N4. Red Book node "
            "27901 (LFU 2025-10-06) and ableliving.org/programs/ both loaded 200 OK 2026-08-20; HNHB "
            "record 178878 (updated 2026-08-11) names \"Homemaking Program\" explicitly. WHAT YOU GET: "
            "Red Book — \"light housekeeping, meal preparation, and laundry services.\" Own site — \"Our "
            "Homemaking Services include in-home essential housekeeping, laundry services and meal "
            "preparation support in accordance with the individuals service plan.\" ACUITY CEILING, "
            "first-party: \"Low acuity care.\" That is the practical limit — not a personal-care "
            "service. A family needing bathing or toileting help wants "
            "prog_ableliving_community_outreach. ** DO NOT MERGE WITH prog_hamilton_home_management, "
            "and both sides are quoted so nobody re-litigates it: the carried City row is a SHORT-TERM "
            "LIFE-SKILLS TEACHING programme (\"It is a short-term life skills program that works with "
            "people who have the capacity and ability to perform the tasks independently\") teaching "
            "budgeting, routines, system navigation and time management — it does NOT do housework or "
            "personal care. Same words, different things. Keep them apart and cross-reference them so a "
            "caregiver who lands on one sees the other. ** THIS ROW FILLS HAMILTON'S homemaking_support "
            "CELL FROM THE NON-MUNICIPAL SIDE, which is the only way it gets filled; the coverage "
            "detector was filling that cell with prog_hamilton_home_management, which is the wrong "
            "programme. Provider row: loc_ableliving_services."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_ableliving_shared_living",
        "name": "Shared Living Services (AbleLiving Services)",
        "short_name": "AbleLiving Shared Living",
        "plain_language_summary": (
            "Congregate accessible living with 24-hour personal support and life-skills help, across "
            "several Hamilton-area sites. Room and board is charged; no rate is published, so ask. The "
            "thing to check before you get hopeful about any one address is that the sites do not all "
            "take the same people: Roxanne in east Hamilton admits only people being discharged from "
            "hospital or transferred from another programme, and both Roxanne and Binbrook require "
            "nursing as well as personal support. Ask which site, not just whether the programme takes "
            "you."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "AbleLiving Services (a Thrive Group organisation)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "Red Book, verbatim: \"Open to all adults with a physical disability or traumatic brain "
            "injury who have their other needs met and are willing and able to direct their own "
            "services.\" Self-direction is a real gate here as across the AbleLiving cluster. PER-SITE "
            "GATES ARE NOT UNIFORM — see notes."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Red Book Fee/Service, verbatim: \"Room and board charges for congregate living.\" NO DOLLAR "
            "FIGURE IS PUBLISHED on either leg — do not estimate one. The Red Book's own description "
            "calls the Mistywood townhouse \"geared-to-income\"."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://ableliving.org/programs/",
        "amount_url": "",
        "eligibility_url": "https://ableliving.org/programs/",
        "apply_url": "",
        "contact_url": "https://ableliving.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-692-4465, 565 Sanatorium Rd, Hamilton ON L9C 7N4. Open Mon-Sun, 24 hours. Red Book "
            "node 27891 (LFU 2025-10-06) and ableliving.org/programs/ both loaded 200 OK 2026-08-20. "
            "THE SITES AND THEIR GATES, first-party and verbatim — this is what the Red Book does not "
            "have, and a caregiver told \"AbleLiving Shared Living takes people like your son\" and then "
            "turned away at Roxanne has been failed by the row. BINBROOK: \"Owned and operated by "
            "Ableliving Services, Binbrook offers private and shared bedroom accommodations with ensuite "
            "privilege washrooms. Common dining in a large congregate setting and recreational and "
            "therapeutic exercise are available. Criteria for Binbrook includes the requirement for "
            "nursing and personal support services.\" MISTYWOOD: \"Located in Stoney Creek, shared "
            "townhomes are owned by Stoney Creek Non-Profit Housing Corporation where private bedrooms "
            "with a shared washroom and a common dining area in a large congregate setting is offered.\" "
            "YORK PROJECT: \"Located in downtown Hamilton, York is a city owned social housing apartment "
            "building and offers private bedrooms with a shared washroom and a common dining area in a "
            "large congregate setting.\" ROXANNE: \"A City of Hamilton social housing building located in "
            "East Hamilton offering a private bedroom in a shared apartment setting. Admission to "
            "Roxanne is specific to individuals discharged from the hospital or transferred from "
            "another program that creates a discharge from hospital. Criteria for Roxanne includes the "
            "requirement for nursing and personal support services.\" Bethany Residence is Burlington "
            "(Halton) — owned by Halton Region, operated by AbleLiving, admission coordinated with the "
            "Region; carried on prog_halton_housing_related_supports. NOTE the York Project appears "
            "under BOTH Supportive Housing and Shared Living on the org's own page — that is the org's "
            "own overlap, not our error; say so rather than deduplicating it away. Provider row: "
            "loc_ableliving_services."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_ableliving_supportive_housing",
        "name": "Supportive Housing — 24-hour attendant care, rent-geared-to-income (AbleLiving Services)",
        "short_name": "AbleLiving Supportive Housing",
        "plain_language_summary": (
            "A rent-geared-to-income, fully accessible one-bedroom apartment with 24-hour access to "
            "attendant and life-skills support — meal prep and eating, bathing, dressing, transferring, "
            "continence, medication, housekeeping, communication, arranging transportation and "
            "shopping. Three conditions all have to hold, and the third is the one that stops people: "
            "you must be able to live safely at home, direct your own services, and qualify to lease "
            "your own apartment. That last one is a tenancy and credit screen, not a disability "
            "screen — AbleLiving provides the support, not the tenancy, and rent is set by the "
            "landlord."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "AbleLiving Services (a Thrive Group organisation)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "rent_geared_to_income",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "Red Book, verbatim: \"Open to all individuals with a physical disability or traumatic "
            "brain injury. Clients must be able to live safely in their home, direct their own "
            "services, and qualify to lease their own apartment.\" Own site is near-identical: \"Clients "
            "must be able to live safely in their home, direct their own services and qualify to lease "
            "their own apartment.\" All three conditions must hold."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Red Book Fee/Service, verbatim: \"Rent is geared to income and determined by the "
            "landlord\". That last clause is the one that matters — AbleLiving provides the attendant "
            "service, NOT the tenancy, so rent is negotiated with a third-party landlord."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://ableliving.org/programs/",
        "amount_url": "",
        "eligibility_url": "https://ableliving.org/programs/",
        "apply_url": "",
        "contact_url": "https://ableliving.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-692-4465, 565 Sanatorium Rd, Hamilton ON L9C 7N4. Mon-Sun 24 hours. Red Book node 7101 "
            "(LFU 2025-10-06, Areas Served \"Hamilton\" and \"Hamilton Downtown\") and "
            "ableliving.org/programs/ both loaded 200 OK 2026-08-20; HNHB 178878 (updated 2026-08-11) "
            "names Supportive Housing - York, Palmer Place, Queenston Heights and Bethany Residence as "
            "live programmes. WHAT YOU GET, Red Book verbatim: \"a geared-to-income, fully accessible, "
            "one bedroom apartment, with 24-hour access to essential non-medical attendant and life "
            "skill support services, including meal prep and eating, bathing, dressing, transferring, "
            "continence, medication, housekeeping, essential communication, arranging transportation, "
            "and shopping.\" HAMILTON-AREA SITES on the evidence held: Palmer Place (\"in a seniors' "
            "apartment setting\"), Queenston Heights, York Project — plus Roxanne, Mistywood and "
            "Binbrook under Shared Living. ⚠ DO NOT ASSERT Aghabi Place or Lakeside Court are Hamilton "
            "sites: the own /programs/ page is a single national page covering Hamilton, Burlington, "
            "Stoney Creek, Binbrook, Paris, Hagersville AND Mississauga without partitioning by city, "
            "and HNHB record 110094 places both in Mississauga. ⚠ PARTNER NAME IS STALE ON THE OWN "
            "SITE: AbleLiving still writes \"PHDABIS\"; the current name is Mind Forward Brain Injury "
            "Services (HNHB records the rename, updated 2025-12-10). Print Mind Forward. ⚠ THE "
            "ASSERTED RENAME DOES NOT SHIP: the register claimed \"Participation House - Hamilton and "
            "District\" as a former name. Four independent legs found nothing — the org's own WordPress "
            "search API returns an empty array, the Red Book org record has no former-name field, HNHB "
            "has none either (and the same registry DOES record renames when they happen: its sibling "
            "record says \"formerly PHDABIS\"), and a web search surfaces only Participation House "
            "Markham, a separate operating charity. An asserted rename with no dated record behind it "
            "does not ship. Build as AbleLiving Services with no alias. ROUTE: \"Contact for "
            "information.\" No online application. Provider row: loc_ableliving_services."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_capability_vis_able",
        "name": "Vis-Able Program (Capability Support Services)",
        "short_name": "Vis-Able",
        "plain_language_summary": (
            "Free attendant care plus orientation-and-mobility training for people 16 and over living "
            "with BOTH vision loss and a permanent physical condition, in Hamilton and Burlington. The "
            "double gate is the whole programme: vision loss on its own does not qualify, and a "
            "physical disability on its own does not qualify. If it is vision loss alone, Vision Loss "
            "Rehabilitation Ontario is the right door. Self-referrals are accepted — no DSO, no Ontario "
            "Health atHome, no doctor's note. Call 289-408-8000."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Capability Support Services Inc. (a Thrive Group organisation), with Vision Loss Rehabilitation Ontario",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "sensory|physical_disability",
        "diagnosis_gate_notes": (
            "A DOUBLE GATE, and a third clause in the directory leg. Red Book, verbatim: \"Must have "
            "both vision loss and a physical disability to qualify for service and require personal "
            "care.\" Own site, verbatim: \"Vis-Able is an alliance between Capability Support Services "
            "and Vision Loss Rehabilitation Ontario. It is a goal-based program that fosters and "
            "promotes independence for adults experiencing difficulties with daily living as a result "
            "of vision loss and a permanent physical condition.\" Age Range: \"Ages 16 and older\" — the "
            "only row in this cluster starting at 16, not 18."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Fee: None.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://capabilitysupport.ca/programs/",
        "amount_url": "",
        "eligibility_url": "https://capabilitysupport.ca/programs/",
        "apply_url": "",
        "contact_url": "https://capabilitysupport.ca/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "289-408-8000, info@capabilitysupport.ca, 565 Sanatorium Rd, Hamilton ON L9C 7N4. Red Book "
            "node 6766 (LFU 2025-10-06), capabilitysupport.ca/ and /programs/ all loaded 200 OK "
            "2026-08-20. CATCHMENT CORRECTED: the register recorded a \"Burlington area\" field; the Red "
            "Book's Areas Served block lists three — Burlington, Halton, Hamilton — and the own page "
            "settles it: \"Vis-Able: Hamilton and Burlington\". WHAT YOU GET, Red Book verbatim: "
            "\"personal care with the aid of an attendant * vision loss specific training in the areas "
            "of orientation and mobility * home and personal management * communication skills\". "
            "ROUTE: \"Self referrals are accepted.\" Unusual in this cluster and worth saying plainly. "
            "⚠ FUNDER NAME CONFLICTS ON THE ORG'S OWN SITE — home page says \"funded by the Ministry of "
            "Health\", /programs/ says \"funded by Ontario Health West\". Both loaded today; Ontario "
            "Health West is the current structure and the home page is stale. Do not present the "
            "Ministry line as current. ⚠ ENTITY NAME: print \"Capability Support Services Inc.\" and "
            "describe it as a Thrive Group organisation. \"Thrive Group\" is the PARENT, not an alias — "
            "Capability and AbleLiving are SIBLINGS sharing the 565 Sanatorium Rd address and a website "
            "template (there is a live copy-paste bug proving it: Capability's own page reads "
            "\"Capability Support Services is CARF Accredited. ... AbleLiving has met the rigorous "
            "standards\"). Printing \"Thrive Group\" as the name collapses the two siblings and a "
            "caregiver cannot tell which agency to call. \"Cheshire Independent Living Services\" is NOT "
            "evidenced — the org's own WordPress search API returns an empty array for it — and \"CNIB "
            "Outreach Program\" is superseded by the live partner name, Vision Loss Rehabilitation "
            "Ontario. CONFIDENCE MEDIUM: currency rests on a \"Copyright 2026 © Capability Support "
            "Services Inc.\" line and a live news banner, with the Red Book (2025-10-06) as the dated "
            "leg — weaker than the AbleLiving side of the cluster. Provider row: "
            "loc_capability_support_services."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ═══════════ VON HAMILTON (prerequisite provider: loc_von_hamilton) ═══════════
    # PRICE PROVENANCE, established once for the whole cluster: the $6/hr, $48/night and
    # $14/round-trip figures are each confirmed on the Red Book record and NOWHERE ELSE.
    # von.ca publishes no prices; HNHB says only "Varies per program"; VON's own brochure PDF is
    # image-only and not text-extractable. All three ship ATTRIBUTED to the Red Book (HPL),
    # record updated 2026-04-23, with "confirm the current rate when you register".
    {
        "program_id": "prog_von_hamilton_adult_respite",
        "name": "In-Home Adult Respite (VON Hamilton)",
        "short_name": "VON in-home adult respite",
        "plain_language_summary": (
            "A VON worker comes to your home so you can leave it. They provide company, personal care, "
            "supervision, light housekeeping, meal prep, laundry, medication assistance, and can go "
            "with your person to a medical appointment. A visit typically happens once a week for a few "
            "hours, and can also be booked occasionally to cover an appointment or event — so set your "
            "expectations there rather than on a big block of hours. VON visits first to meet you both "
            "and build a plan. Self-referral is fine; call 905-523-1055 ext. 405."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "VON Hamilton (Victorian Order of Nurses for Canada)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Red Book, verbatim: \"Open to caregivers of individuals with Alzheimer's disease, "
            "dementia, and physical disabilities who need a respite break from their caregiver role.\" "
            "Age Range: \"18 years and older\". VON's own page is broader and says \"a disability\", not "
            "\"physical disabilities\": \"Our in-home adult respite program provides temporary relief to "
            "caregivers of adults with a disability, dementia or other chronic illness.\" Carry both; do "
            "not silently pick one."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "$6 per hour — REGISTRY-SOURCED, attributed to Red Book (HPL), record updated 2026-04-23. "
            "von.ca publishes no price for this programme and HNHB says only \"Varies per program\". "
            "Confirm the current rate when you register."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://von.ca/en/von-care/home-adult-respite",
        "amount_url": "",
        "eligibility_url": "https://von.ca/en/von-care/home-adult-respite",
        "apply_url": "",
        "contact_url": "https://von.ca/en/locations/hamilton",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "905-523-1055 ext. 405 for this programme; branch main 905-529-0700, fax 905-527-1919, "
            "vonhamilton@von.ca, 414 Victoria Ave N, Hamilton ON L8L 5G8, Mon-Fri 8:30-16:30. All legs "
            "loaded 200 OK 2026-08-20. ROUTE, verbatim: \"Contact to register. Self-referral or referral "
            "by health professional.\" WHAT ACTUALLY HAPPENS, first-party verbatim: \"We will visit you "
            "in your home to meet with you and your loved one to assess your respite needs and develop "
            "a suitable plan of care.\" / \"In-home respite visits typically occur once a week, for a "
            "few hours at a time.\" / \"Visits may also be scheduled on an occasional basis for coverage "
            "during medical appointments or other events.\" WHAT THE WORKER DOES, Red Book verbatim: "
            "\"social engagement, personal care, monitoring, supervision, activation, light "
            "housekeeping (meal prep, laundry), medication assistance, and attendant care (support "
            "travel to medical appointments).\" ⚠ CAVEAT the answer must carry: \"once a week, for a few "
            "hours\" is the realistic shape. A caregiver reading \"$6/hr in-home respite\" may expect to "
            "buy twenty hours; the first-party page does not promise that. ⚠ THE REGISTER'S NAME IS NOT "
            "VON'S NAME: \"Take-A-Break\" appears nowhere on von.ca or on the Red Book record today. The "
            "record title is \"VON Hamilton In-Home Adult Respite\" and the page title is \"In-home "
            "Adult Respite\". Print the real name. CONFIDENCE MEDIUM on the price attribution. Provider "
            "row: loc_von_hamilton."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_von_hamilton_overnight_respite",
        "name": "Overnight / Weekend Respite (VON Hamilton)",
        "short_name": "VON overnight respite",
        "plain_language_summary": (
            "Out-of-home overnight respite in a home-like centre — meals, help with daily activities, "
            "and recreational and therapeutic activities, with a multi-disciplinary team. The "
            "\"overnight\" is worth reading carefully: it is a 24-hour block starting at 4pm, available "
            "seven days a week, not a bedtime-to-morning stay. One honest gap: neither VON's own page "
            "nor the directory says where the Hamilton beds actually are, so ask when you call "
            "905-523-1055 ext. 6266."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "VON Hamilton (Victorian Order of Nurses for Canada)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "TWO LEGS THAT DIFFER IN A WAY WORTH CARRYING. Red Book Eligibility field, verbatim: \"Open "
            "to seniors, people with disabilities, or people with a chronic illness.\" von.ca, "
            "first-party: \"We operate several centres where seniors, people with intellectual or "
            "cognitive challenges or people with chronic conditions can receive overnight respite care "
            "in a home-like setting.\" VON's own wording is narrower on the disability axis and broader "
            "on the cognitive one. NB the register's claim that the record has NO eligibility prose is "
            "wrong — it does, and it is quoted here."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "$48.00 per overnight — REGISTRY-SOURCED, attributed to Red Book (HPL), record updated "
            "2026-04-23. von.ca publishes no price. Confirm the current rate when you register."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://von.ca/en/von-care/overnight-weekend-respite",
        "amount_url": "",
        "eligibility_url": "https://von.ca/en/von-care/overnight-weekend-respite",
        "apply_url": "",
        "contact_url": "https://von.ca/en/locations/hamilton",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "905-523-1055 ext. 6266; branch 905-529-0700, 414 Victoria Ave N, Hamilton ON L8L 5G8. All "
            "legs loaded 200 OK 2026-08-20; Red Book node 25766. HOURS, Red Book verbatim and this is "
            "the operationally useful fact: \"Overnight stay is available for 24 hours starting at 4pm, "
            "seven days per week.\" The \"night\" is a 24-hour block from 4pm. WHAT YOU GET, verbatim: "
            "\"Clients receive nutritious meals and help with activities of daily living and enjoy "
            "recreational and therapeutic activities. Clients are assisted by a multi-disciplinary team "
            "that monitors their progress.\" ROUTE: \"Contact to register.\" ⚠ WHERE THE BEDS ARE IS NOT "
            "PUBLISHED ON EITHER LEG — von.ca does not name the Hamilton centre or its address and the "
            "Red Book gives only the branch office at 414 Victoria Ave N. A family must ask. Provider "
            "row: loc_von_hamilton."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_von_hamilton_caregiver_supports",
        "name": "Caregiver Supports / Stress to Strength (VON Hamilton)",
        "short_name": "VON caregiver supports",
        "plain_language_summary": (
            "Free education and one-to-one support for family caregivers — by phone, at home, in peer "
            "support groups, or as a three-part education series on managing stressful caregiving, "
            "building self-care, regaining a sense of control and finding community resources. The "
            "eligibility is genuinely open: anyone caring for anyone can call. There is no diagnosis "
            "test, no income test and no age test beyond \"adults\". This one is for you, not for the "
            "person you care for. Call 905-523-1055 ext. 6261."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "VON Hamilton (Victorian Order of Nurses for Canada)",
        "program_type": "education", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "** THERE IS NO DISABILITY-SPECIFIC ELIGIBILITY ON EITHER LEG AND THE ROW MUST NOT IMPLY "
            "ONE. ** Red Book Eligibility field, verbatim and in full: \"Program open to adults, "
            "seniors, and family caregivers.\" von.ca describes the audience only as \"caregivers\" and "
            "\"family caregivers\". No diagnosis, no disability, no income test. IT SHIPS ANYWAY, and "
            "the reasoning is stated so a reviewer can disagree with it: the project's inclusion rule "
            "requires a disability hook for INCOME-BASED programmes; this is not income-based, it is "
            "CAREGIVER-GATED, and Antonio's user IS the caregiver. Write it from the caregiver's side "
            "and say the eligibility is open — never as though it serves people with disabilities."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Fee: None.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://von.ca/en/von-care/caregiver-supports",
        "amount_url": "",
        "eligibility_url": "https://von.ca/en/von-care/caregiver-supports",
        "apply_url": "",
        "contact_url": "https://von.ca/en/locations/hamilton",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-523-1055 ext. 6261; branch 905-529-0700, 414 Victoria Ave N, Hamilton ON L8L 5G8. All "
            "legs loaded 200 OK 2026-08-20. WHAT YOU GET, Red Book verbatim: \"Skilled and compassionate "
            "VON professionals provide information, education, and emotional support to family "
            "caregivers. Caregiver Support groups are available virtually and in-person. Educational "
            "classes teach skills for managing stressful caregiving situations, developing self-care, "
            "regaining control, and linking with community resources. Services are offered either by "
            "telephone or an in-home visit, or as a three-part education series scheduled at different "
            "times and locations throughout the area.\" First-party: \"Our caregiver peer support groups "
            "allow you to share feelings, problems, ideas and information with other caregivers who are "
            "in similar circumstances.\" ⚠ THE NAME: the HNHB record calls the local product \"Caregiver "
            "Education Series 'Stress to Strength'\" — the registry name has NO \"From\". Print \"Stress "
            "to Strength\" or just \"Caregiver Supports\"; do not print \"From Stress to Strength\" as "
            "though VON uses it. LIVE DATED HOOK, phrased true in both windows: there is a virtual "
            "caregiver support group running on a recurring Wednesday schedule; the next dated "
            "occurrence on the HNHB record is 2026-09-02. Refresh trigger: re-read the HNHB events "
            "block quarterly. Provider row: loc_von_hamilton."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_von_hamilton_transportation",
        "name": "Transportation Services (VON Hamilton)",
        "short_name": "VON Hamilton transportation",
        "plain_language_summary": (
            "Volunteer and paid drivers take Hamilton adults with disabilities to medical appointments, "
            "grocery shopping, adult day programs, errands and social outings. Two limits decide "
            "whether this is your answer, and both are absolute: they cannot take a wheelchair, and "
            "they cannot take a child who needs a car seat. If a wheelchair is involved, DARTS is the "
            "service. Book at least five business days ahead — this is not for anything urgent. "
            "$14 per round trip plus parking. Call 905-529-0700 ext. 3."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "VON Hamilton (Victorian Order of Nurses for Canada)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Catchment and population in one sentence, Red Book verbatim: \"Older adults and adults "
            "with disabilities living in the City of Hamilton who are unable to use other forms of "
            "transportation, such as public transit. Walkers and canes accepted, cannot accommodate "
            "wheelchairs or children requiring car seats.\" First-party corroboration on von.ca: \"Our "
            "transportation services help seniors and adults with disabilities who have no access to "
            "transportation, so they can stay independent at home.\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "$14 per round trip, plus parking if applicable — REGISTRY-SOURCED, attributed to Red Book "
            "(HPL), record updated 2026-04-23. von.ca publishes no price. Confirm on registration."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://von.ca/en/von-care/transportation",
        "amount_url": "",
        "eligibility_url": "https://von.ca/en/von-care/transportation",
        "apply_url": "",
        "contact_url": "https://von.ca/en/locations/hamilton",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "905-529-0700 ext. 3; 414 Victoria Ave N, Hamilton ON L8L 5G8. All legs loaded 200 OK "
            "2026-08-20. WHAT THE DRIVERS DO, first-party verbatim: \"They may take clients to medical "
            "appointments, grocery shopping, adult day programs, to run errands or to other "
            "appointments or social outings.\" ROUTE, verbatim: \"Contact to complete an intake "
            "questionnaire and register; minimum 5 business days notice required to book "
            "transportation.\" First come, first served. ** THE TWO EXCLUSIONS ARE THE ENTIRE REASON TO "
            "CARRY THIS ROW AND BOTH MUST TRAVEL WITH IT VERBATIM: no wheelchairs, and no children "
            "needing car seats. A caregiver who books this for a wheelchair user loses a medical "
            "appointment. ** INTERACTIONS: this is the complement to carried prog_hamilton_ats_darts — "
            "DARTS is the wheelchair-accessible option and this is not. Also relevant to carried "
            "prog_hamilton_taxi_scrip. CAVEAT: five business days' notice makes this useless for "
            "anything urgent; say so. Provider row: loc_von_hamilton."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_von_hamilton_meals_on_wheels",
        "name": "Meals on Wheels — hot and frozen (VON Hamilton)",
        "short_name": "VON Meals on Wheels",
        "plain_language_summary": (
            "Hot meals delivered to the door, and frozen meals you can stock up on — for adults with "
            "disabilities as well as older adults and people recovering from illness or surgery. The "
            "delivery is a safety check as well as a meal, which is often the reason a family starts. "
            "Frozen delivery is free; hot meals are around $8 including soup and dessert, invoiced "
            "monthly. Call 905-522-1022 ext 1 to register and confirm the current price."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "VON Hamilton (Victorian Order of Nurses for Canada)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "VON's own hot-meals page, verbatim: \"provides affordable, hot and nutritious meals to a "
            "range of clients, including older adults, adults with disabilities or those recovering "
            "from illness or surgery.\" VON's own frozen page, verbatim: \"We deliver frozen meals to "
            "seniors, people with disabilities or those who aren't able to do their own grocery "
            "shopping and/or cook for themselves.\" Both are own-site, not directory."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "$8 per hot meal including dessert and soup — DIRECTORY-SOURCED, attributed to HNHB "
            "Healthline record 180887, \"last completely updated on March 31, 2026\". VON's own pages "
            "publish NO figure (hot says nothing; frozen says only \"There is a small fee per meal\"); "
            "Red Book node 2091 says \"Contact for meal pricing. Recipients are invoiced monthly.\" "
            "Frozen delivery is free: \"Meals can be picked up or delivered free of charge.\" Confirm "
            "on registration."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://von.ca/en/von-care/Meals-on-Wheels-Hot",
        "amount_url": "",
        "eligibility_url": "https://von.ca/en/von-care/meals-wheels-frozen",
        "apply_url": "",
        "contact_url": "https://von.ca/en/locations/hamilton",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "905-522-1022 ext 1 (meals line, per HNHB); office 905-529-0700, fax 905-527-1919, "
            "voncsshamilton@von.ca, 414 Victoria Ave N, Hamilton ON L8L 5G8. All legs loaded 200 OK "
            "2026-08-20; von.ca/en/site/hamilton HTTP Last-Modified 2026-08-14; Red Book node 2091 LFU "
            "2026-04-23; HNHB 180887 updated 2026-03-31. ONE ROW, TWO LINES — Hamilton runs both hot "
            "and frozen, and the Red Book covers them under one node. THE SAFETY CHECK IS PART OF THE "
            "SERVICE, verbatim: \"Delivery service allows us to provide both nutrition and a safety "
            "check at the client's doorstep.\" ROUTE: \"Contact to register.\" Invoiced monthly. "
            "⚠ CATCHMENT AMBIGUITY — DO NOT SMOOTH IT OVER: VON's own Hamilton page lists only the "
            "former municipalities (Ancaster, Flamborough, Binbrook, Stoney Creek, Dundas, Waterdown) "
            "and does NOT list the old city of Hamilton, yet the office is at 414 Victoria Ave N in the "
            "lower city and the Red Book says Areas Served = Hamilton. Record both; do not write \"all "
            "of Hamilton\". COVERAGE NOTE: \"meals on wheels\" returned 0 program rows in "
            "data/programs.csv as of 2026-08-20 — home-delivered meals was a zero-coverage service "
            "class, at an organisation the pool already enumerated four times. The standing lesson: "
            "walk the FULL service list of every multi-service agency already carried. Provider row: "
            "loc_von_hamilton."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ═══════════ THE FORMER-MUNICIPALITY COMMUNITY-SUPPORT LAYER ═══════════
    {
        "program_id": "prog_glanbrook_cs_meals",
        "name": "Meals on Wheels with LICO fee subsidy (Glanbrook Community Services)",
        "short_name": "Glanbrook Meals on Wheels",
        "plain_language_summary": (
            "Hot and frozen meals delivered in Binbrook, Mount Hope and Glanbrook — and, unusually, a "
            "fee subsidy if the price is the barrier. Glanbrook's eligibility names physical "
            "disabilities and cognitive impairments explicitly, not just seniors. Hot meals are $8.00 "
            "with delivery included; frozen is $7.50 an entrée, $3.00 soup, $2.50 dessert. If you "
            "cannot afford it, apply for the subsidy: the Executive Director reviews each application "
            "against the federal Low-Income Cut-Off. Call 905-692-3464. The delivery zones for hot and "
            "frozen are different — frozen reaches Stoney Creek and Hamilton Mountain, hot does not."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Glanbrook Community Services",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "household_income_lico",
        "eligible_diagnosis_categories": "physical_disability|intellectual_disability",
        "diagnosis_gate_notes": (
            "Own page, on BOTH the hot and frozen lines, word-for-word identical and verbatim: \"Meals "
            "on Wheels (MOW) delivers nutritious, delicious and affordable meals to seniors, people "
            "living with physical disabilities and cognitive impairments, individuals suffering from "
            "illnesses and recovering from surgeries, and those who need special dietary planning and "
            "assistance.\" Red Book node 2061 is broader still: \"seniors and other adults with physical "
            "or developmental disabilities, cognitive impairments...\""),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Hot: \"$8.00 (Delivery included)*\" with \"*Prices subject to change without written "
            "notice\" — three courses (salad or soup, main, dessert). Frozen: \"$ 7.50 - ENTRÉE / $ 3.00 "
            "- SOUP / $ 2.50 - DESSERT\". THE SUBSIDY IS THE SHIPPABLE BENEFIT and its threshold is NOT "
            "published — see notes; do not invent or infer a LICO figure."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://glanbrookcommunityservices.ca/services/meals-on-wheels-hot/",
        "amount_url": "https://glanbrookcommunityservices.ca/services/meals-on-wheels-frozen/",
        "eligibility_url": "https://glanbrookcommunityservices.ca/services/meals-on-wheels-hot/",
        "apply_url": "",
        "contact_url": "https://glanbrookcommunityservices.ca/services/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-692-3464, carole@glanbrookcommunityservices.ca, 4280 Binbrook Rd, Binbrook ON L0R 1C0; "
            "office Mon-Thu 8:30-15:00, Fri 8:30-12:30; Carole Taylor, Program Coordinator. Own pages "
            "and Red Book node 2061 (LFU 2026-02-12) all loaded 200 OK 2026-08-20; currency from a "
            "named current supplier change (\"Now supplied by Fortinos Stoney Creek Upper Centennial\") "
            "and current weekly delivery routes. ⚠ THE TWO DELIVERY ZONES DIFFER AND A MUNICIPALITY "
            "LIST CANNOT EXPRESS THEM: hot — \"Residents of this program must reside in the Binbrook / "
            "Mt. Hope / Glanbrook Areas\"; frozen — \"Delivery Restricted to Glanbrook, Stoney Creek, "
            "Hamilton Mountain\". ** THE SUBSIDY, verbatim: \"Glanbrook Community Services (GCS), is "
            "committed to ensuring that our Meals on Wheels program remains accessible to all who may "
            "benefit from it... we have streamlined the application process... All applications will be "
            "reviewed by our Executive Director, utilizing a formula based on the Government of Canada's "
            "Low-Income Cut-Off (LICO) guidelines.\" ** ⚠ BLOCK RECORDED, NOT AN ABSENCE: the three "
            "subsidy documents are Adobe Acrobat cloud-viewer links. A plain fetch returns a Next.js "
            "application shell (200 text/html, 740 KB), which is not a load; opened in a real browser "
            "the tab title resolves to \"Subsidy Application Process Guide - Adobe cloud storage\", "
            "confirming the document exists, but Acrobat renders the PDF to canvas and no text is "
            "extractable. SHIP THE SUBSIDY WITHOUT A PUBLISHED INCOME THRESHOLD — route plus phone "
            "number only. FROZEN DETAIL: supplied by Ina Grafton Village (St. Catharines) and Zarky's "
            "(Hamilton); 35 entrées/soups/desserts on a five-week rotation; sugar-free desserts "
            "available; delivery or pickup at the GCS office; orders by Wednesday 15:00. HOT ROUTES: "
            "Thursday Binbrook/Hamilton, Friday Mount Hope. ROUTE: new clients complete a New Client "
            "Form — call 905-692-3464 or email carole@ — then \"There is a 3-day wait period before "
            "receiving meals.\" ⚠ INTERACTION: \"Meals are delivered in the morning to your door - "
            "Please ensure pathways & driveways are clear\" — for a client who cannot clear snow this "
            "chains to prog_hamilton_snow_clearing_subsidy and prog_flamborough_snow_angels."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_banyan_grocer_ease",
        "name": "Grocer-Ease grocery shopping and delivery (Banyan Community Services)",
        "short_name": "Grocer-Ease",
        "plain_language_summary": (
            "Someone takes your grocery list, shops at the store you choose anywhere in Hamilton, "
            "delivers, and will put the groceries away. You pay for the groceries plus a service charge "
            "that scales with the bill — $12 on an order up to $100, rising in $2.50 steps to $62 at "
            "$575-$600. It has run since 1986. Two things families miss: mental health problems are on "
            "the qualifying list, not just physical ones; and if the person is under trusteeship, "
            "Banyan will take the list from them or their caregiver and invoice the trustee directly "
            "(an extra $5 per order). Call 905-545-1175."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Banyan Community Services — Senior Services",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Catchment and population in one sentence, verbatim: \"Grocer-Ease is a community support "
            "service for eligible seniors and adults with disabilities who live within the City of "
            "Hamilton.\" THE QUALIFYING LIST IS BROADER THAN THE STREAM'S MISSION LINE and any one of "
            "these qualifies, verbatim: \"Physical health problems * Mental health problems * "
            "Mobility/balance problems * Medically frail * Unable or struggling to carry heavy/bulky "
            "items * Uses a walker, cane or wheelchair * Does not have access to a car * Does not have "
            "a reliable support network * Recovering from acute or chronic hospital says [sic] * Other "
            "circumstances deemed appropriate by the Program Manager\". Note MENTAL HEALTH is named, "
            "where the stream's mission line says only \"physical disabilities\"."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "A published service-charge chart by grocery amount, rising $2.50 per $25 bracket: $0-$100 "
            "= $12.00; $100-$125 = $14.50; $125-$150 = $17.00; $150-$175 = $19.50; $175-$200 = $22.00; "
            "$200-$225 = $24.50; $225-$250 = $27.00; $250-$275 = $29.50; $275-$300 = $32.00; $300-$325 "
            "= $34.50; $325-$350 = $37.00; $350-$375 = $39.50; $375-$400 = $42.00; $400-$425 = $44.50; "
            "$425-$450 = $47.00; $450-$475 = $49.50; $475-$500 = $52.00; then $54.50 up to $62.00 at "
            "$575-$600. Trustee accounts are charged an extra $5.00 per order. (The Red Book says only "
            "\"Service fee chart available online\" — the chart IS on the page and is reproduced here.)"),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://banyancommunityservices.org/what-we-do/helping-adults/grocery-shopping-program-grocer-ease/",
        "amount_url": "https://banyancommunityservices.org/what-we-do/helping-adults/grocery-shopping-program-grocer-ease/",
        "eligibility_url": "https://banyancommunityservices.org/what-we-do/helping-adults/grocery-shopping-program-grocer-ease/",
        "apply_url": "",
        "contact_url": "https://banyancommunityservices.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "905-545-1175, 688 Queensdale Ave E, Hamilton ON L8V 1M1. Own page and page-sitemap.xml "
            "(lastmod to 2026-08-12) loaded 200 OK 2026-08-20; Red Book node 401 LFU 2025-08-12. "
            "Programme running since 1986. ** THE CAREGIVER / TRUSTEE PROVISION, verbatim — a named, "
            "priced route for a person under trusteeship, and directly ours: \"If a client is in need "
            "of service, but is not in control of their own finances we obtain a list from them or "
            "their caregiver, shop for them and deliver. However, instead of collecting payment "
            "directly from the client, an invoice will be sent out by our finance department to their "
            "trustee on a monthly basis. Trustee accounts are charged an extra $5.00 per order.\" ** "
            "HOURS: Mon-Fri 8:30-16:30, no weekends or statutory holidays; \"Services may be provided "
            "outside these parameters on a case-by-case basis.\" STORES: Fortinos, Metro, Sobeys, No "
            "Frills, Food Basics, Freshco, Shoppers Drug Mart. ⚠ \"If you shop at two separate stores "
            "and the orders are significant you will be charged for two full deliveries.\" SHOPPERS "
            "\"take individualized grocery lists from the clients, shop in the store of the client's "
            "choice and if required put the groceries away upon delivery.\" ROUTE: \"Contact to "
            "register\", 905-545-1175. ⚠ THE PAGE'S FUNDER LINE IS STALE TWICE, confirmed today: \"Banyan's "
            "Senior Services is funded by Home and Community Care Support Services, the City of "
            "Hamilton, and the United Way Halton & Hamilton.\" HCCSS is now Ontario Health atHome; UWHH "
            "merged into United Way Golden Horseshoe (uwgh.ca). DO NOT REPRODUCE EITHER NAME AS "
            "CURRENT. COVERAGE: grocery ordering and delivery was a zero-coverage service class in "
            "data/programs.csv as of 2026-08-20 — a silent-truncation textbook case, since the page "
            "title is \"Grocery Shopping Program\" and the disability hook is in the first sentence of "
            "the body. Organisation row: carried loc_banyan."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ═══════════ THE ACQUIRED-COMMUNICATION / STROKE / ARTHRITIS AXIS ═══════════
    {
        "program_id": "prog_sam_aphasia",
        "name": "SAM Aphasia Program (Good Shepherd Centres)",
        "short_name": "SAM Aphasia",
        "plain_language_summary": (
            "Supported conversation groups for adults 18 and over living with aphasia, apraxia of "
            "speech or dysarthria after a stroke, brain injury or brain illness — run by a "
            "speech-language pathologist with a communicative disorders assistant, social worker and "
            "trained volunteers. It works on the partner as well as the person: the programme trains "
            "family and friends in how to have a conversation, and provides caregiver support "
            "directly. One in-person site, at 194 Gage Avenue South, basement level, Monday, Tuesday "
            "and Thursday — plus three virtual programmes. Fees vary, so ask. Call 905-525-5632."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "Good Shepherd Centres",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|sensory",
        "diagnosis_gate_notes": (
            "Verbatim, in full: \"Adults 18 years and older who have an acquired communication disorder "
            "such as aphasia, apraxia of speech, and/or dysarthria due to stroke, brain injury, or "
            "brain illness * must be medically stable and live in the community * must be willing to "
            "participate in supported conversation groups to improve communication * must be able to "
            "participate in a group setting\". ** 18+, NO UPPER BOUND — the age question is settled. ** "
            "The register flagged SAM as possibly seniors-scoped because Good Shepherd files it under "
            "a website heading reading \"Seniors at Risk in Hamilton\". That heading is Good Shepherd's "
            "site taxonomy, not the programme's eligibility. A classic title-trap, resolved in the "
            "row's favour."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "\"Varies per program.\" ⚠ NOT FREE — do not render it as free. No rate is published."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.goodshepherdcentres.ca/services/sam-aphasia-program/",
        "amount_url": "",
        "eligibility_url": "https://www.goodshepherdcentres.ca/services/sam-aphasia-program/",
        "apply_url": "",
        "contact_url": "https://www.goodshepherdcentres.ca/services/sam-aphasia-program/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "SAM Program Office 905-525-5632, sameastsite@gsch.ca, fax 905-528-6565; Taras Shevchenko "
            "Home, 194 Gage Ave S, Hamilton ON L8M 3E2 (Basement Level); Mon, Tue, Thu; WHEELCHAIR "
            "ACCESSIBLE. Own page and HNHB Healthline 189495 both loaded 200 OK 2026-08-20. CURRENCY IS "
            "FIRST-PARTY: the Good Shepherd page carries machine-readable modified_time "
            "content=\"2026-04-22\" and a \"© 2026 Good Shepherd\" footer; HNHB record 2025-10-01 is the "
            "corroborating leg. ⚠ FOUR STREAMS, NOT ONE, AND ONLY ONE IS IN PERSON, verbatim: \"The SAM "
            "Aphasia Program is offered at one in-person location and three virtual programs\" — the "
            "in-person one being \"SAM Aphasia East Program\" at 194 Gage Ave South, Basement Level. The "
            "\"Basement Level\" detail is on the own site only and matters for wayfinding. SERVICE, "
            "verbatim: \"Conversation groups (in-person and virtual) using Supported Conversation "
            "Technique (SCA) * run by a speech-language pathologist, communicative disorders assistant, "
            "social worker, trained staff, and volunteers... services include: aphasia education and "
            "support; conversation training for partner, caregiver, friends, and family members; "
            "community education and conversation training; ongoing social worker access; caregiver "
            "support\". ⚠ CAREGIVER-FACING TWICE OVER — it trains the partner to converse AND provides "
            "caregiver support directly. Strongly on the value prop. ⚠ REGIONAL CONTEXT THAT PREVENTS A "
            "MIS-ROUTE: SAM is one site of the Hamilton Niagara Haldimand Brant Regional Aphasia "
            "Programs network. Its siblings are ARTC (Brantford and Simcoe) and H-PCAP "
            "(Burlington/Brampton). THE NETWORK HAS EXACTLY ONE HAMILTON SITE AND THIS IS IT — do not "
            "offer ARTC or H-PCAP to a Hamilton family. THIS ROW CLOSES A NAMED THIN SPOT: adult "
            "acquired-communication support had no Hamilton answer in Layer 1. Pairs with "
            "prog_modc_hamilton_young_stroke on the stroke axis and with the brain-injury axis, since "
            "the eligibility explicitly admits brain injury as a cause."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_modc_hamilton_young_stroke",
        "name": "Hamilton Young Stroke Survivors (March of Dimes Canada)",
        "short_name": "Hamilton Young Stroke Survivors",
        "plain_language_summary": (
            "A free peer support group for stroke survivors AND their caregivers, meeting the first "
            "Wednesday of the month from 1pm to 3pm at Chartwell Deerview Crossing, 460 Rymal Road "
            "West. Despite the name there is no age rule published anywhere — \"Young\" is what the "
            "group calls itself, not who it will admit. Call 1-888-540-6666 or email "
            "afterstroke@marchofdimes.ca."),
        "jurisdiction": "local_on", "serves_municipalities": "Hamilton",
        "administering_tier": "single_tier",
        "administering_body": "March of Dimes Canada — Hamilton Office (After Stroke)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "The eligibility field reads, in full: \"Stroke survivors and their caregivers\" — and "
            "nothing else. ⚠ THERE IS NO AGE RULE ANYWHERE ON THE RECORD. \"Young\" in the group's name "
            "is the group's framing, not an eligibility criterion. A row claiming under-65 or \"for "
            "younger survivors\" would be inventing a gate. Ages are deliberately left unset."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://afterstroke.ca/",
        "amount_url": "",
        "eligibility_url": "https://www.hnhbhealthline.ca/displayService.aspx?id=181070",
        "apply_url": "",
        "contact_url": "https://afterstroke.ca/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Meets at Chartwell Deerview Crossing, 460 Rymal Rd W, Hamilton ON L9B 0B2, first Wednesday "
            "of the month 1pm-3pm. 1-888-540-6666, afterstroke@marchofdimes.ca. Area Served: \"Hamilton "
            "and area\". HNHB Healthline 181070 and parent record 180964, plus afterstroke.ca, all "
            "loaded 200 OK 2026-08-20. ⚠ CURRENCY IS MEDIUM AND THE REASON IS WORTH STATING: the "
            "programme record is dated 2025-11-26 and afterstroke.ca's support-group directory is a "
            "JS-only map that serves no rows to a fetch — a fake-200 for evidence purposes. The "
            "strongest currency signal is the PARENT record (2026-07-06), which lists this group among "
            "the Hamilton Office's active programmes. No first-party dated artifact exists. THE PARENT "
            "OFFICE, worth carrying in its own right: March of Dimes Canada - Hamilton Office, 20 "
            "Emerald St N Unit 309, Hamilton L8L 8A4, 905-527-6653; Area Served Brant, Brantford, "
            "Burlington, Haldimand, Hamilton, Norfolk; programmes listed include Aphasia Peer Connect, "
            "Halton Stroke Fellowship Stroke Recovery Chapter, Hamilton Young Stroke Survivors, Stroke "
            "Recovery Burlington, Attendant Care Services - South Central Ontario, Central Place / St "
            "John's Place / Villa Verdi Supportive Housing, Jason's House and Employment Services. That "
            "office address and phone are added to carried loc_modc_employment, whose notes previously "
            "asked for them. ONE RESIDUAL, NAMED SO IT IS NOT RE-DERIVED: March of Dimes' \"Aphasia "
            "Peer Connect\" is listed under the Hamilton Office record but has no separate directory "
            "record, so whether it is Hamilton-delivered or virtual/national is unresolved — a phone "
            "question, not a row. Pairs with prog_sam_aphasia."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

NEW_RESOURCES = [
    # ─────── THE THREE PREREQUISITES (§S: "Build those three first") ───────
    {
        "resource_id": "loc_ableliving_services",
        "name": "AbleLiving Services",
        "short_name": "AbleLiving",
        "plain_language_summary": (
            "A non-profit that has supported adults with physical disabilities in the Hamilton area for "
            "more than thirty-five years — attendant care at home, homemaking, congregate shared "
            "living, and rent-geared-to-income apartments with 24-hour attendant support. It is part of "
            "Thrive Group, alongside Capability Support Services. One number reaches all of it: "
            "905-692-4465."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": (
            "prog_ableliving_community_outreach|prog_ableliving_homemaking|"
            "prog_ableliving_shared_living|prog_ableliving_supportive_housing"),
        "parent_org": "Thrive Group",
        "address": "565 Sanatorium Rd, Hamilton, ON L9C 7N4",
        "phone": "905-692-4465",
        "overview_url": "https://ableliving.org/",
        "intake_url": "https://ableliving.org/programs/",
        "contact_url": "https://ableliving.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "PREREQUISITE PROVIDER ROW — four programme rows in this batch point here and Layer 1 could "
            "not describe the organisation before it (grep \"AbleLiving\" over data/local_resources.csv "
            "returned 0 as of 2026-08-20; the single hit in data/programs.csv was a parenthetical "
            "inside prog_halton_housing_related_supports' notes). info@ableliving.org, fax 905-692-4622, "
            "Mon-Fri 9-5. Self-description, verbatim: \"AbleLiving is a non-profit charity that has been "
            "serving adults with physical disabilities for more than thirty-five years.\" Corroborated "
            "off-site twice: Red Book org record node 7051 (\"Provides client-centered support services "
            "to adults with long term physical disabilities. Member of Thrive Group.\", Last Full Update "
            "2025-10-06) and HNHB Healthline 178878 (\"AbleLiving Services - Thrive Group\", \"last "
            "completely updated on August 11, 2026\"). CATCHMENT IS BROADER THAN THIS ROW, own site "
            "verbatim: \"These programs operate in Hamilton, Burlington, Stoney Creek, Binbrook, Paris, "
            "Hagersville and Mississauga.\" HNHB Area Served: \"Hamilton and Burlington\". Red Book Areas "
            "Served on all four service records: \"Hamilton\". serves_municipalities is set to Hamilton "
            "for this pass; extend it when Halton and Peel disposition their own cells rather than "
            "authoring duplicates. NAMED STAFF, first-party via HNHB: Andrea Evershed, Senior Director "
            "Community Services, 289-408-8000 ext 150, aevershed@thrivegroup.ca; Krista Sheppard, "
            "Senior Director Community Services, ext 181, ksheppard@thrivegroup.ca. ⚠ SITE DEFECT: "
            "only ableliving.org/ and /programs/ are safe to store — /our-story/, /recharge/ and "
            "/publications/ all 404 while still being linked from the live menu. ⚠ NO \"PARTICIPATION "
            "HOUSE\" ALIAS SHIPS: the asserted rename from \"Participation House - Hamilton and "
            "District\" failed four independent checks (own-site search API empty, no former-name field "
            "on the Red Book org record, none on HNHB — which DOES record renames when they happen — "
            "and web search surfaces only the separate, still-operating Participation House Markham). "
            "SIBLING ORG: Capability Support Services Inc. shares this address and a website template; "
            "they are two different agencies and a caregiver needs to know which to call."),
    },
    {
        "resource_id": "loc_von_hamilton",
        "name": "VON Hamilton (Victorian Order of Nurses for Canada)",
        "short_name": "VON Hamilton",
        "plain_language_summary": (
            "The Hamilton branch of VON — in-home adult respite, overnight and weekend respite, "
            "caregiver education and support, volunteer-driver transportation, and Meals on Wheels hot "
            "and frozen. Reach the branch on 905-529-0700; the meals line is 905-522-1022 ext 1 and "
            "most programmes have their own extension on 905-523-1055. No referral is needed — you can "
            "call yourself."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": (
            "prog_von_hamilton_adult_respite|prog_von_hamilton_overnight_respite|"
            "prog_von_hamilton_caregiver_supports|prog_von_hamilton_transportation|"
            "prog_von_hamilton_meals_on_wheels"),
        "parent_org": "Victorian Order of Nurses for Canada",
        "address": "414 Victoria Ave N, Hamilton, ON L8L 5G8",
        "phone": "905-529-0700",
        "overview_url": "https://von.ca/en/locations/hamilton",
        "intake_url": "https://von.ca/en/locations/hamilton",
        "contact_url": "https://von.ca/en/locations/hamilton",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "PREREQUISITE PROVIDER ROW — VON HAMILTON WAS ENTIRELY ABSENT FROM LAYER 1 as of 2026-08-20 "
            "(zero rows in data/local_resources.csv; the three hits across data/programs.csv were all "
            "inside ADP/assistive-device routing notes), and five programme rows in this batch point "
            "here. Charitable Number 129 482 493 RR0001, published on von.ca's own footer. fax "
            "905-527-1919; vonhamilton@von.ca (first-party via HNHB — the Red Book records no email for "
            "VON); voncsshamilton@von.ca for meals; office Mon-Fri 8:30-16:30. Programme extensions: "
            "in-home adult respite 905-523-1055 ext. 405; overnight/weekend respite ext. 6266; "
            "caregiver supports ext. 6261; transportation 905-529-0700 ext. 3; meals 905-522-1022 ext "
            "1. HNHB Application field, verbatim: \"Call * no referral required\". CATCHMENT, "
            "first-party from von.ca's own Hamilton location page and it enumerates the amalgamated "
            "municipalities: \"VON services are available in these cities; Ancaster / Flamborough / "
            "Binbrook / Stoney Creek / Dundas / Waterdown\". Each service page additionally lists "
            "Hamilton by name in its Service Locations block; HNHB Area Served is \"Hamilton and area\". "
            "URLs loaded 200 OK 2026-08-20: von.ca/en/locations/hamilton (via a 301 from "
            "/en/site/hamilton), the four programme pages, and hnhbhealthline 180381. CURRENCY: HNHB's "
            "VON Hamilton record carries dated upcoming events (\"Caregiver Support Group - Virtual / "
            "Wednesday, September 02, 2026\") and dated VON Hamilton job postings (2026-07-29, "
            "2026-07-17); the record itself \"last completely updated on December 2, 2025\"; Red Book "
            "records all updated 2026-04-23. ** PRICE PROVENANCE FOR THE WHOLE CLUSTER: von.ca "
            "publishes NO prices — all four programme pages are national service descriptions whose "
            "only date is a stale \"© 2022\" footer. HNHB says only \"Fees: Varies per program\". The "
            "one artifact that would carry the numbers, HNHB's VON Hamilton Community Support Services "
            "brochure PDF, is IMAGE-ONLY and not text-extractable. So the $6/hr, $48/night and $14/round "
            "trip figures are all REGISTRY-SOURCED (Red Book, updated 2026-04-23) and must be shipped "
            "attributed, with \"confirm the current rate when you register\". A call to 905-523-1055 "
            "would upgrade all three at once. **"),
    },
    {
        "resource_id": "loc_capability_support_services",
        "name": "Capability Support Services Inc.",
        "short_name": "Capability Support Services",
        "plain_language_summary": (
            "A Thrive Group non-profit in Hamilton providing attendant care and independence supports "
            "— including Vis-Able, for adults living with both vision loss and a permanent physical "
            "condition, and Helen Homes, a nine-person congregate residence with 24-hour attendant "
            "care. Self-referrals are accepted. Call 289-408-8000."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "prog_capability_vis_able",
        "parent_org": "Thrive Group",
        "address": "565 Sanatorium Rd, Hamilton, ON L9C 7N4",
        "phone": "289-408-8000",
        "overview_url": "https://capabilitysupport.ca/",
        "intake_url": "https://capabilitysupport.ca/programs/",
        "contact_url": "https://capabilitysupport.ca/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "PREREQUISITE PROVIDER ROW — prog_capability_vis_able points here. info@capabilitysupport.ca. "
            "capabilitysupport.ca/ and /programs/ and Red Book node 6766 (LFU 2025-10-06) all loaded 200 "
            "OK 2026-08-20. ** PRINT \"Capability Support Services Inc.\" AND DESCRIBE IT AS A THRIVE "
            "GROUP ORGANISATION. \"Thrive Group\" is the PARENT, not an alias — own site verbatim: "
            "\"Thrive Group is a non-profit, charitable organization that acts as the umbrella "
            "organization for charities with a health care focus by sharing best practices and back "
            "office resources.\" Its four members are Capability, AbleLiving, Idlewyld Manor and a "
            "221-bed Chedoke long-term-care residence. Capability and AbleLiving are SIBLINGS sharing "
            "565 Sanatorium Rd and a website template — there is a live copy-paste bug on Capability's "
            "own page proving it (\"Capability Support Services is CARF Accredited. ... AbleLiving has "
            "met the rigorous standards\"). Printing \"Thrive Group\" as the name collapses the two and "
            "a caregiver cannot tell which agency to call. ** \"Cheshire Independent Living Services\" "
            "is NOT an alias — the org's own WordPress search API returns an empty array for it, tested "
            "2026-08-20; treat it the way the Participation House claim was treated. \"CNIB Outreach "
            "Program\" is superseded by the live partner name, Vision Loss Rehabilitation Ontario. "
            "CATCHMENT, own site: \"These services are delivered in Hamilton, Burlington and Haldimand "
            "County\"; Vis-Able specifically is \"Hamilton and Burlington\"; Red Book Areas Served lists "
            "Burlington, Halton and Hamilton. serves_municipalities is Hamilton for this pass; extend "
            "when Halton dispositions its own cell. HAMILTON CONGREGATE SITE, verbatim: \"Helen Homes is "
            "located in Hamilton and offers 24-hour attendant care to 9 individuals with physical "
            "disabilities in a congregate residential setting. Owned and operated by Capability Support "
            "Services.\" ALSO PUBLISHED but deliberately NOT modelled as a row because it is outside "
            "the population bound: Aspen Apartments, \"a social housing building, single floor apartment "
            "dwelling with 14 accessible units geared to housing low-income seniors, 60 years and "
            "older\". ⚠ FUNDER NAME CONFLICTS ON THE OWN SITE — home page \"funded by the Ministry of "
            "Health\", /programs/ \"funded by Ontario Health West\"; Ontario Health West is current. "
            "CONFIDENCE MEDIUM: currency rests on a \"Copyright 2026 ©\" line and a live news banner "
            "with the Red Book as the dated leg — no date-modified and no dated post."),
    },
    # ─────── THE DIRECTORY LAYER — Hamilton's community_info_211 cell has TWO heads ───────
    {
        "resource_id": "loc_hpl_red_book",
        "name": "The Red Book of Community Information (Hamilton Public Library)",
        "short_name": "Red Book (HPL)",
        "plain_language_summary": (
            "Hamilton's community services directory, run by Hamilton Public Library — not by a United "
            "Way, not by 211, not by Findhelp. It is where Hamilton's own records live, and 211 Central "
            "South gets its Hamilton data from it. Search it at redbook.hpl.ca, or email "
            "redbook@hpl.ca. The library's own line on the front page: call 211 or email redbook@hpl.ca "
            "for community information."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Hamilton Public Library",
        "address": "HPL Central Library, 55 York Blvd, Hamilton, ON L8R 3K1",
        "phone": "905-546-3200",
        "overview_url": "https://redbook.hpl.ca/",
        "intake_url": "https://redbook.hpl.ca/",
        "contact_url": "https://redbook.hpl.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "redbook@hpl.ca. HEAD ONE OF TWO for Hamilton's community_info_211 cell; the other is "
            "loc_211_central_south, and the two name each other first-party. PLATFORM: Drupal 8 on "
            "Pantheon with Acquia Search (Solr) — NEITHER OpenCIOC NOR the Findhelp/WordPress stack. "
            "Both platform guesses in the shared brief were wrong for Hamilton; identify the platform, "
            "never assume it. RECORD URL FORMS: redbook.hpl.ca/node/<id> is canonical; the legacy "
            ".../redbook/record/HAM#### form still resolves on the new host. CURRENCY, measured rather "
            "than asserted: the open-data mirror was last modified 2026-08-17, and 28 of 28 records "
            "loaded on 2026-08-20 carried a human-readable \"Last Full Update\" date, the freshest "
            "2026-07-13. redbook.hpl.ca/search?search= returns a 403 Sucuri bot-check, NOT bypassed — "
            "and it does not matter, see the method finding below. LINEAGE: Information Hamilton, a "
            "non-profit that \"has connected Hamilton residents to community services since 1970\", "
            "wound down in early 2019; HPL took over, announced 2018-12-07. ** NEVER CITE "
            "informationhamilton.ca: as of 2026-08-20 the root is no longer a dormant 403 but a LIVE "
            "GAMBLING-AFFILIATE SITE (title \"Best Interac Casinos Canada 2026\", ©2026 kwsiskins.ca), "
            "domain re-registered 2025-06-18. The deep /redbook/ paths still 403, which is why a fetch "
            "only ever saw a 403 — the ROOT is what changed. A 200 from that host is a red flag, not a "
            "source. (Disk check, timestamped: 0 hits across all of data/*.csv as of 2026-08-20 — "
            "nothing is exposed; recorded so no refresh pass re-derives it.) ** FEDERATION, measured "
            "from the raw data: MAINTAINED_BY is Red Book by HPL 1,501 records, Findhelp Information "
            "Services 39, Community Navigation of Eastern Ontario 16, ON211 3, Contact Brant 2. 333 of "
            "1,564 records (21%) are disability-relevant. ** BOUNDED, NOT UNKNOWN: HPL's 2018 "
            "announcement said \"more than 4,000 records\" and the open-data export holds 1,563, and "
            "Rygiel Supports is in the live index (node/36466) but absent from the export. THE EXPORT "
            "IS A SUBSET, so an absence measured only against it is NOT a verified absence. ** METHOD "
            "FINDING: the Red Book publishes its whole database as open data (5,508 raw rows, paged, "
            "nothing truncated, exploding to 1,564 distinct records). Before establishing a community "
            "index's search cap, check whether it publishes open data. OPERATIONAL: redbook@hpl.ca "
            "accepts \"Suggest an Update\" — node 34576 still reads \"United Way Halton and Hamilton "
            "Office\" with a uwhh.ca URL (LFU 2026-07-15, three and a half months after the merger into "
            "United Way Golden Horseshoe) and node 36711 points at a parked domain."),
    },
    {
        "resource_id": "loc_211_central_south",
        "name": "211 Central South",
        "short_name": "211 Central South",
        "plain_language_summary": (
            "Dial 2-1-1 from Hamilton and this is who answers — free, confidential help finding "
            "community, social, health and government services, 24 hours a day, 365 days a year, in "
            "more than 150 languages. If you cannot dial 211, use 905-682-6611 or 1-800-263-3695. Its "
            "Hamilton records come from the Red Book at Hamilton Public Library."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "custom",
        "serves_municipalities": "Hamilton", "service_system_region": "211 Central South",
        "administers_programs": "",
        "parent_org": "",
        "address": "",
        "phone": "211",
        "overview_url": "https://211centralsouth.ca/",
        "intake_url": "https://211centralsouth.ca/",
        "contact_url": "https://211centralsouth.ca/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "ROUTE: dial 2-1-1. If you cannot dial 211: 905-682-6611 or 1-800-263-3695. Free, "
            "confidential, \"24 hours a day, 7 days a week, in over 150 languages\" and \"available "
            "24/7, 365 days a year\". HEAD TWO OF TWO for Hamilton's community_info_211 cell. ** THE TWO "
            "HEADS NAME EACH OTHER, FIRST-PARTY: 211 Central South's homepage carries a Central South "
            "Map whose authored region labels include \"Hamilton-Wentworth\", and an \"Our Data "
            "Partners\" row naming \"RedBook - Hamilton Public Library\" alongside Halton Community "
            "Services Directory, Contact Brant and 211 Ontario. So 211 Central South covers "
            "Hamilton-Wentworth and gets its Hamilton records from the Red Book. ** ⚠ SHIP THE PHONE "
            "ROUTE, NOT THE SITE, AND DO NOT PRINT AN OPERATOR NAME. (1) The site fails first-party "
            "dated currency: its wp-json pages endpoint returns 8 pages whose newest modified value "
            "anywhere is 2023-05-15, the homepage stamps itself 2023-04-17, and /contact-us/ 404s. "
            "Dialling 2-1-1 is a live utility and is not in doubt; the SITE is in doubt as a citation. "
            "(2) The \"operated by INCommunities\" attribution has NO first-party evidence today — "
            "211centralsouth.ca never names INCommunities (zero occurrences across the homepage and "
            "/about-us/), incommunities.ca is a CASINO-AFFILIATE SQUAT (re-registered 2024-07-10, "
            "serving \"Best Payout Online Casinos Canada (2026)\"), and the CIOC record a search index "
            "promised is a FAKE 200 returning the generic \"About CIOC\" landing page. The attribution "
            "IS corroborated on InformOntario, an independent third party — \"Also manages the Central "
            "South area for 211 which includes Niagara Region, Hamilton, Brantford / Brant County, "
            "Haldimand / Norfolk Counties, Waterloo County, Guelph / Wellington County, and Halton\" — "
            "but that page carries no date and still links the squatted domain. A registry proves "
            "existence and catchment, never currency. Name the service brand, which is what the "
            "operating site itself publishes. ** ⚠ THERE IS NO HAMILTON SUBSITE: "
            "hamilton.211centralsouth.ca returns NO DNS A RECORD (verified 2026-08-20). Never construct "
            "that URL. Regional subsites that DO exist, in the site's own nav: niagara., waterloo. and "
            "guelph-wellington.211centralsouth.ca. ** ⚠ CROSS-AREA FACT THAT WOULD DO REAL DAMAGE: "
            "211central.ca — the Findhelp instance carried as loc_findhelp_211_central — serves "
            "Toronto, Durham, Peel and York, and NOT Hamilton. Naming the wrong regional operator sends "
            "a Hamilton family to a body that does not hold their records. Ontario has at least three "
            "distinct 211 regional operators across our covered areas, on at least two platforms, plus "
            "a library-run local directory that is not 211 at all. A single \"call 211\" answer is fine; "
            "a single DIRECTORY answer is wrong. ** CATCHMENT is broader than this row (Niagara, "
            "Haldimand-Norfolk, Brant, Waterloo, Wellington, Halton); extend serves_municipalities when "
            "those areas disposition their own cells. Worth a separate look: the same operator runs "
            "\"Interpreters Niagara/Hamilton\", a disability-adjacent access service."),
    },
    {
        "resource_id": "loc_hamilton_public_library",
        "name": "Hamilton Public Library",
        "short_name": "HPL",
        "plain_language_summary": (
            "Hamilton's library board — 23 branches and a Bookmobile — with a genuinely maintained "
            "accessibility layer: service animals welcome, automatic doors, elevators, a hearing loop, "
            "wheelchair-accessible catalogue and checkout stations, magnifiers, text enlargers and "
            "C-Pen reading pens. Any library document can be provided in large print or another "
            "accessible format on request. It also publishes branch-level accessibility outages as "
            "dated alerts, so you can check before you travel. Two things you can apply for sit "
            "underneath it: the Home Library Service and CELA."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "prog_hpl_home_library_service|prog_hpl_cela",
        "parent_org": "City of Hamilton (library board)",
        "address": "Central Library, 55 York Blvd, Hamilton, ON L8R 3K1",
        "phone": "905-546-3200",
        "overview_url": "https://www.hpl.ca/access",
        "intake_url": "https://www.hpl.ca/access",
        "contact_url": "https://www.hpl.ca/access",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "askhpl@hpl.ca; per branch; ACCESSIBILITY FEEDBACK LINE 289-779-7588. Six HPL URLs loaded "
            "200 OK 2026-08-20 with real bodies: /access, /articles/cela-centre-equitable-library-access, "
            "/articles/accessibility-tools, /articles/accessible-collections, "
            "/articles/aoda-accessibility-ontarians-disabilities and /Home-Library-Service. Negative "
            "disk claim, timestamped: \"Hamilton Public Library\" and \"HPL\" returned 0 rows in "
            "data/local_resources.csv and 0 HPL rows in data/programs.csv as of 2026-08-20. "
            "COMMITMENT, verbatim: \"The Hamilton Public Library is committed to accessibility when "
            "developing services for people with disabilities, their families and their caregivers.\" "
            "PHYSICAL AND ASSISTIVE, verbatim: \"Service animals and service animals in-training are "
            "welcome; Wheelchair accessibility; Automatic doors at entrances; Elevators; Hearing Loop; "
            "Accessible Catalogue Only computers; Accessible Checkout stations; Computer workstations "
            "are wheelchair accessible; Headphone accessibility for all Internet workstations; "
            "Magnifying sheets and handheld magnifiers.\" NAMED EQUIPMENT AND WHERE: the Aroga Merlin "
            "Text Enlarger is named at Central, Red Hill and Dundas; C-Pen Readers — \"a small, compact "
            "pen-like device that scans text and reads it out loud. (Available at Central Library.)\"; "
            "Windows Magnifier, Narrator and On-Screen Keyboard in a desktop accessibility folder on "
            "all public computers. ⚠ AN INCONSISTENCY ON HPL'S OWN PAGE — DO NOT SMOOTH IT: the Tools "
            "page opens \"In addition to text enlargers at five branches\" and then names three. Say "
            "\"text enlargers at several branches; the Aroga Merlin is named at Central, Red Hill and "
            "Dundas.\" ACCESSIBLE COLLECTIONS: audio-described DVDs, books on CD, closed-captioned "
            "DVDs, Daisy books, eAudioBooks, eBooks, large print. AODA: \"Upon request all documents "
            "published by the Library can be made available in large print or in alternate accessible "
            "formats\", plus a published Multi-Year Accessibility Plan 2022-2026, a 2023 Accessibility "
            "Compliance Report, and four feedback channels including the 289-779-7588 line and comment "
            "forms at all locations. CURRENCY, first-party and dated: live service alerts, newest "
            "\"Published: Thursday, August 13, 2026 - 10:00am\", INCLUDING BRANCH-LEVEL ACCESSIBILITY "
            "OUTAGES (e.g. \"Kenilworth Branch Accessible Washroom Out of Order... Published: Thursday, "
            "July 30, 2026\"). That outage feed is itself a fact worth surfacing — a caregiver can "
            "check before travelling. REFRESH TRIGGER: the Multi-Year Accessibility Plan expires at the "
            "end of 2026; a successor is due. ROW SHAPE: Accessibility Tools, Accessible Collections "
            "and the AODA page are standing features of a place, not things you apply for — they are "
            "carried here rather than as overlapping programme rows, which would answer the wrong "
            "question. HPL also operates the Red Book (loc_hpl_red_book)."),
    },
    # ─────── THE HOUSING EMERGENCY FUND'S OTHER TWO DOORS ───────
    {
        "resource_id": "loc_hamilton_housing_help_centre",
        "name": "Hamilton Housing Help Centre",
        "short_name": "Housing Help Centre",
        "plain_language_summary": (
            "119 Main Street East, 905-526-8100. This is where the City sends low-income and ODSP "
            "recipients living in the community to apply for the Housing Emergency Fund — rent arrears, "
            "last month's rent, utility arrears. It also does tenant and landlord support, the Ontario "
            "Electricity Support Program, a bed bug portal, rental listings and newcomer support, and "
            "it hands out Access to Housing application forms. One exception to know: if you are on "
            "ODSP and staying in an emergency shelter, the City routes you to Housing Services at 350 "
            "King Street East instead, not here."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "119 Main Street East, Hamilton, ON L8N 3Z3",
        "phone": "905-526-8100",
        "overview_url": "https://housinghelpcentre.ca/",
        "intake_url": "https://housinghelpcentre.ca/",
        "contact_url": "https://housinghelpcentre.ca/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "fax 905-528-1448, info@housinghelpcentre.ca. Negative disk claim, timestamped: not present "
            "in data/local_resources.csv as of 2026-08-20. ENTITY: the site's page title is \"Hamilton "
            "Housing Help Centre\"; its own land acknowledgement calls it \"The Housing Help Centre - "
            "Hamilton & Area\". Carry the first, note the second. ⚠ THE DISABILITY HOOK IS THE CITY'S, "
            "NOT THE AGENCY'S — quote the City, never the agency: there is NO disability eligibility "
            "prose on the organisation's own site, and hamilton.ca's Housing Emergency Fund page (mod "
            "2026-07-24) routes \"Low-income and ODSP recipients (living in community) can receive "
            "support at: Hamilton Housing Help Centre, 119 Main St. E, Call 905-526-8100\". WHAT IT "
            "DOES, published on its own site: Tenant Support, Landlord Support, Financial Assistance "
            "Programs, Utility Arrears Support, Ontario Electricity Support, Bed Bug Portal, Rental "
            "Listings, Newcomer to Hamilton, a Virtual Centre — \"Services are available via telephone, "
            "email, and scheduled appointment.\" Also a pick-up point for Access to Housing application "
            "forms; the City names it on its eviction-prevention page as \"Hamilton's Tenant "
            "Helpline\". INTERACTION: intake for prog_hamilton_housing_emergency_fund for low-income "
            "and ODSP recipients LIVING IN COMMUNITY — and NOT for ODSP recipients in an emergency "
            "shelter, who go to the Housing Services Division office at 350 King St E Suite 110. That "
            "fourth door is new to the record and is the mis-routing correction on the HEF row. ⚠ "
            "CONFIDENCE MEDIUM ON CURRENCY, honestly: housinghelpcentre.ca returns Last-Modified "
            "\"Fri, 21 Nov 2025 20:37:02 GMT\" on a static IIS/ASP.NET site — a real first-party dated "
            "artifact, but it means the site has not changed in nine months; sitemap_index.xml 404s; "
            "there is no WordPress API; and the logo carries a 2018 mark. Currency really rests on the "
            "City's 2026-07-24 page naming it as a live intake point. Set a refresh trigger. ⚠ "
            "CORRECTION FOR THE HALTON FILE: the sweep suspected a shared operator because HHHC's nav "
            "links Halton Housing Help. It does not — the link in the raw HTML today is an OUTBOUND "
            "link to halton.ca's own page. Do not carry a cross-area operator claim."),
    },
    {
        "resource_id": "loc_hric",
        "name": "Hamilton Regional Indian Centre",
        "short_name": "HRIC",
        "plain_language_summary": (
            "An urban Indigenous centre in Hamilton since 1972, at 34 Ottawa Street North, "
            "905-548-9593. For Indigenous community members it is a formal door into the City's Housing "
            "Emergency Fund — the City routes people here by name. It also runs housing and outreach "
            "programs, children's and family programs, and an Indigenous Community Mental Health "
            "Program offering individual sessions and virtual sharing circles; you can self-refer for "
            "the healing and wellness stream by calling and asking for a Healing and Wellness "
            "Coordinator."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "34 Ottawa St N, Hamilton, ON L8H 3Y7",
        "phone": "905-548-9593",
        "overview_url": "https://hric.ca/",
        "intake_url": "https://hric.ca/supports-and-services/",
        "contact_url": "https://hric.ca/contact-us/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "fax 905-545-4077. Founded 1972. Negative disk claim, timestamped: not present in "
            "data/local_resources.csv as of 2026-08-20 — the only mention anywhere in data/ was inside "
            "prog_hamilton_housing_emergency_fund's notes. Six hric.ca URLs plus its Yoast sitemaps all "
            "loaded 200 OK 2026-08-20. CURRENCY: the sweep's evidence was a copyright line; the "
            "page-sitemap.xml gives real per-page lastmod values — supports-and-services 2026-04-28, "
            "children-and-families 2026-05-08, board-of-directors 2026-05-13, volunteer form "
            "2026-06-03, home and contact 2026-02-03. ⚠ CATCHMENT: a precise geographic catchment is "
            "NOT published by the organisation. Record that limitation rather than inventing one. ⚠ "
            "THE USABLE DISABILITY HOOK IS THE CITY'S, verbatim from hamilton.ca: \"Indigenous community "
            "members can receive support at: Hamilton Regional Indian Centre, 34 Ottawa St. N, Call "
            "905-548-9593\" — a formal delivery channel for a municipal benefit, which is a stronger "
            "fact than any directory listing. ** TWO CORRECTIONS THE BUILD MUST HOLD. (1) NO HRIC FASD "
            "PROGRAMME ROW SHIPS: the string \"FASD\" and the phrase \"fetal alcohol\" appear NOWHERE on "
            "hric.ca (raw HTML of the home, supports-and-services, children-and-families, "
            "health-and-wellness and contact pages all grepped 2026-08-20). What the site actually "
            "carries is the Canada Prenatal Nutrition Program — prenatal nutrition, not FASD (contact "
            "cpnp@hric.ca, ext. 227). Do not ship an HRIC FASD programme on a directory record alone. "
            "(2) THE INDIGENOUS COMMUNITY MENTAL HEALTH PROGRAM IS CONFIRMED on the own site — a "
            "section headed \"INDIGENOUS COMMUNITY MENTAL HEALTH PROGRAM\" describing \"supportive "
            "responses to the intellectual wellbeing of Urban Indigenous Community members... "
            "trauma-informed and strength based approaches to those seeking to address their mental "
            "health concerns... individual sessions and virtual Sharing Circles\" — BUT it publishes no "
            "eligibility gate and no age. The claim that it is 18+ is not on the own site; drop it or "
            "attribute it explicitly to the Red Book record. ** ⚠ THE SITE'S \"marginalized and "
            "at-risk youth (12-25) and families\" line IS NOT A DISABILITY HOOK. Do not let it become "
            "one. PROGRAMMES NAMED ON THE OWN SITE, useful for routing though not all in-population: "
            "Urban Indigenous Homeward Bound (published eligibility criteria, four phases), Endaayaang "
            "Housing First 4 Youth, Housing Support Worker, Youth Outreach Worker Program (with Wesley "
            "Centre), Akwe:go (7-12), Wasa-Nabin, SHAE alternative education, Healthy Babies/Healthy "
            "Children, Community Action Program for Children (capc2@hric.ca ext. 238), Canada Prenatal "
            "Nutrition Program, Aboriginal Alcohol and Drug Worker Program, Kizhaay Anishinaabe Niin, "
            "Indigenous Community Mental Health Program, cultural capacity training. SELF-REFERRAL IS "
            "PUBLISHED for the healing and wellness stream: \"Community members can self-refer by "
            "calling the Hamilton Regional Indian Centre and asking for one of the Healing and Wellness "
            "Coordinators.\" CONFIDENCE MEDIUM: hub pages were refreshed April-June 2026 but several "
            "programme pages were last touched 2022-05-20. Ship the org; be conservative about "
            "programme detail."),
    },
    # ─────── UNIQUE CATEGORIES: the first of their kind in Layer 1 ───────
    {
        "resource_id": "loc_epilepsy_sco",
        "name": "Epilepsy South Central Ontario",
        "short_name": "Epilepsy SCO",
        "plain_language_summary": (
            "The epilepsy organisation that serves Hamilton — free education, seizure first aid "
            "training, counselling and peer groups for adults, child and youth support including "
            "training for teachers and camp leaders, a Youth Empowerment Program, day camps for "
            "children with epilepsy, and HOBSCOTCH, an eight-week memory and attention course. There "
            "is a dedicated Hamilton phone line: 289-639-8393. It has no Hamilton office — the "
            "offices are elsewhere — so call the Hamilton line rather than travelling anywhere."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "custom",
        "serves_municipalities": "Hamilton",
        "service_system_region": "South Central Ontario (regional catchment, no Hamilton site)",
        "administers_programs": "",
        "parent_org": "",
        "address": "",
        "phone": "289-639-8393",
        "overview_url": "https://epilepsysco.org/",
        "intake_url": "https://epilepsysco.org/programs-services/",
        "contact_url": "https://epilepsysco.org/contact/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "** REGIONAL-NOT-SITED — THE FLAG IS MANDATORY AND THE ADDRESS FIELD IS DELIBERATELY EMPTY. "
            "** There is no Hamilton street address; the office is 250A Lakeshore Rd E, Mississauga ON "
            "L5G 1G9, with a K-W/Guelph line as well. STORE CATCHMENT, NEVER ADDRESS, as the Hamilton "
            "match — the same shape Layer 1 already uses for loc_bethesda (Niagara-HQ'd) and loc_karis "
            "(Toronto-addressed). Route a Hamilton family to 289-639-8393, never to Mississauga. "
            "Hamilton is one of THREE parallel regional lines (Halton 289-627-1855, Hamilton "
            "289-639-8393, Brantford 226-227-2193) — a deliberate per-region routing structure, not a "
            "staff desk. Main 905-450-1900, toll-free 1-855-734-2111, info@epilepsysco.org, CEO David "
            "Charchalis ext 203. Charitable # 80288 6218 RR0001. SUCCESSOR TO \"EPILEPSY HALTON PEEL "
            "HAMILTON\" — Hamilton was in the legal name; the rename post is on its own site. CATCHMENT, "
            "quoted twice on its own site: \"Halton, Peel, Hamilton, Brantford, Haldimand/Norfolk, "
            "Kitchener/Waterloo, Guelph, Cambridge, and surrounding areas.\" Third-party structured "
            "field (hnhbhealthline 60584) agrees and adds \"Eligibility / Target Population: People "
            "with epilepsy and their families\" and \"Fees: None\". serves_municipalities is Hamilton "
            "for this pass; extend when Halton and Peel disposition their own cells. ** CURRENCY — AND "
            "THE LESSON IS REUSABLE: the sweep dispositioned this PHONE because its /contact/ page "
            "carries a \"© 2022\" footer and no dated own-site artifact could be found. The evidence "
            "that settles it is a third leg neither file had — ESCO's own WordPress REST API "
            "(/wp-json/wp/v2/posts) returns first-party publication AND modification timestamps running "
            "to 2026-06-01. A COPYRIGHT-YEAR FOOTER IS NOT A CURRENCY SIGNAL IN EITHER DIRECTION (the "
            "same lesson uwhh.ca teaches from the opposite side, where a \"© 2024\" footer sits on an "
            "organisation that merged away). ** AGES: cradle to grave — day camps for children through "
            "a seniors stream; within our population the doors are child and youth services, the Youth "
            "Empowerment Program, and adult counselling and peer groups. PROGRAMMES: educational "
            "workshops (epilepsy education and seizure first aid), Clinic to Community (C2C), HOBSCOTCH "
            "(8-week memory and attention training), adult individual support/counselling/peer groups, "
            "child and youth support including training for teachers and camp leaders, Youth "
            "Empowerment Program, Sunny Days Camp, seniors programme. Cost: None. ** WHY IT MATTERS: "
            "\"epilep\" returned 0 rows in data/programs.csv and 0 in data/local_resources.csv as of "
            "2026-08-20, and Hamilton's own community index carries ZERO epilepsy records (a complete "
            "enumeration of all 1,563 grouped Red Book records, not a capped search). ESCO IS THE ONLY "
            "EPILEPSY BODY A HAMILTON RESIDENT IS ROUTED TO; omitting it would leave the condition "
            "unanswered. \"Training for teachers\" connects to carried loc_hwdsb_specialed and "
            "loc_hwcdsb_specialed."),
    },
    {
        "resource_id": "loc_hamilton_urban_core_chc",
        "name": "Hamilton Urban Core Community Health Centre",
        "short_name": "Hamilton Urban Core CHC",
        "plain_language_summary": (
            "A community health centre at 430 Cannon Street East, 905-522-3233 — primary care with "
            "wrap-around supports, and no roster requirement. Its HART Hub is a walk-in access point "
            "for mental health, substance use and social supports: no appointment, no ID, no referral. "
            "That is the door at 430 Cannon Street East. The Residential Treatment and Recovery Program "
            "at 276 Aberdeen Avenue is part of the same hub but has no walk-in access — do not turn up "
            "there."),
        "resource_type": "community_hub",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "430 Cannon St E, Hamilton, ON L8L 2C8",
        "phone": "905-522-3233",
        "overview_url": "https://hucchc.com/",
        "intake_url": "https://hucchc.com/hart-hub",
        "contact_url": "https://hucchc.com/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "mhathub@hucchc.com. hucchc.com/hart-hub loaded 200 OK 2026-08-20 (269 KB, first load on "
            "the wave); Red Book node 41328 Last Full Update 2026-07-23 — one of the freshest records "
            "in the whole export. Areas Served: Hamilton; \"Partner organizations across Hamilton's "
            "mental health and addictions sector\". ** WHY THIS ROW EXISTS AND WHAT IT IS NOT. The HART "
            "Hub PROGRAMME does NOT ship as a disability row: its eligibility, verbatim, is \"Adults 18+ "
            "who are navigating complex and overlapping challenges such as homelessness, substance use, "
            "mental health concerns, and the need for social service supports.\" A HART Hub is the "
            "province's Homelessness and Addiction Recovery Treatment programme; its defining "
            "population is homelessness and substance use, and \"mental health concerns\" appears as one "
            "undifferentiated term in a list with no diagnosis or functional criterion. Under the "
            "disability-relevance inclusion rule that is routing knowledge, not a row — shipping it as "
            "a disability programme would make it matchable against any care receiver, which is the "
            "title-trap the six-test bar exists to stop. The AGENCY ships instead. ** ⚠ A TWO-SITE "
            "STRUCTURE, AND GETTING IT WRONG SENDS A FAMILY TO THE WRONG DOOR, verbatim: \"The Hub at "
            "430 Cannon Street East operates as the walk-in access point: no appointment, no ID, and no "
            "referral required. The Residential Treatment and Recovery Program at 276 Aberdeen Avenue "
            "is part of the broader HART Hub, but there is no direct walk-in access at Aberdeen.\" ** "
            "SERVICES NAMED: \"substance use health, mental health care, primary care, case management, "
            "housing supports, systems navigation, health promotion, and wraparound social supports\"; "
            "self-described as \"a low-barrier, trauma-informed, and culturally responsive health and "
            "recovery hub\". \"No appointment, no ID, no referral\" is exactly what a family in crisis "
            "needs to hear — surface it as context inside this row, not as a matchable benefit. ** "
            "STRUCTURAL FINDING THAT OUTLIVES HAMILTON: as of 2026-08-20 data/local_resources.csv "
            "carried ZERO Community Health Centres, in any area — \"hamilton urban core\"/\"hucchc\", "
            "\"compass community health\", \"CSCHN\", \"community health centre\" and \"de dwa da\"/"
            "\"aboriginal health\" all returned 0. A CHC is a primary-care door with wrap-around "
            "supports and no roster requirement, which is structurally important for our population. "
            "THIS IS A LAYER 1 BREADTH GAP, NOT A HAMILTON ONE — it wants a layer1-census pass, not "
            "one-off rows. This row opens the category."),
    },
    {
        "resource_id": "loc_ascy",
        "name": "Affiliated Services for Children and Youth (ASCY)",
        "short_name": "ASCY",
        "plain_language_summary": (
            "The agency that delivers three provincial early-identification programmes for Hamilton "
            "children: Early Words preschool speech and language, the Blind-Low Vision Early "
            "Intervention Program, and the Central South Infant Hearing Program. Parents can refer "
            "their own child through ascy.ca/intake. Their catchments are NOT the same — Early Words "
            "is Hamilton only, while Blind-Low Vision and Infant Hearing also serve Niagara, Brant and "
            "Haldimand-Norfolk. Main office 905-574-6876."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "prog_early_words",
        "parent_org": "",
        "address": "526 Upper Paradise Road, Unit A, Hamilton, ON L9C 5E3",
        "phone": "905-574-6876",
        "overview_url": "https://ascy.ca/",
        "intake_url": "https://ascy.ca/intake/",
        "contact_url": "https://ascy.ca/contact/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "info@ascy.ca, Mon-Fri 08:30-16:30, closed statutory holidays. Founded 1994; own About "
            "block verbatim: \"Founded in 1994, ASCY is a non-profit agency funded through The City of "
            "Hamilton and The Ministry of Children, Community and Social Services and the County of "
            "Haldimand Norfolk.\" Nine URLs loaded 200 OK 2026-08-20 including a live multi-step intake "
            "form. ** THREE PUBLISHED SITES: Administrative Offices, 526 Upper Paradise Road Unit A, "
            "905-574-6876, info@ascy.ca · Early Words Preschool Speech & Language, 1425 Cormorant Road "
            "Suite 101, Ancaster ON L9G 4V5, 905-381-2828, waitlist status ext. 245, fax 905-385-2778, "
            "earlywrd@earlywords.ca · Blind-Low Vision and Central-South Infant Hearing, 26 Arrowsmith "
            "Road Unit 1, Hamilton ON L8E 4H8, 905-385-7927 ext. 221, fax 905-385-3244. Plus a "
            "Professional Resource Library at 526 Upper Paradise Rd Unit A, 905-574-6017, "
            "library@ascy.ca — FOR PROFESSIONALS, not families; do not surface it to a caregiver as a "
            "service. ** THREE PROGRAMMES, THREE DIFFERENT CATCHMENTS, and any row that gives them one "
            "service area is wrong on Early Words. Own homepage About block, verbatim: Blind Low Vision "
            "\"offered in Hamilton, Niagara, Brant, and Haldimand Norfolk\"; Infant Hearing \"offered in "
            "Hamilton, Niagara, Brant, and Haldimand Norfolk\"; \"Early Words Preschool Speech and "
            "Language Program, offered in Hamilton\". Corroborated independently on three "
            "separately-dated ontario.ca agency tables whose headings over ASCY's entry read \"Hamilton, "
            "Niagara, Brant and Haldimand-Norfolk\" for BLV (Updated 2025-10-15) and IHP (Updated "
            "2026-07-13) but the bare word \"Hamilton\" for PSL (Updated 2026-01-20). Two independent "
            "publishers agreeing on a split. STORE THE CATCHMENT SOURCE AS ascy.ca's About block for "
            "BLV and Early Words, and the IHP programme page for IHP — the BLV and Early Words "
            "PROGRAMME pages contain no catchment prose at all, and storing them would reproduce the "
            "live-200-that-does-not-evidence-the-fact failure. ** CAVEATS A BUILDER MUST NOT SMOOTH "
            "OVER: only three mailto addresses exist on ASCY's contact page today — earlywrd@earlywords.ca, "
            "info@ascy.ca, library@ascy.ca. The pool's ihp@earlywords.ca is NOT published; do not store "
            "it. The 905-385-7927 / 1-866-826-4327 pair is right but the toll-free half comes from "
            "ontario.ca, not from ASCY — source it there. ASCY's own site has NO dated artifact (footer "
            "reads © 2025); ALL THREE CURRENCY LEGS ARE MINISTRY PAGES, and the row should say so "
            "rather than implying ASCY's site is dated. Reproduce ASCY's typo rather than correcting it "
            "silently, but do not quote it as prose: the homepage IHP card's region label reads "
            "\"Hamilton - Brant - Haldimand-Norolk - Niagara\"; use the About block wording instead. "
            "** CROSS-REFERENCE, NOT A DATA ERROR: 526 Upper Paradise Road is also the address on "
            "carried loc_lynwood_charlton. Same building; ASCY's own site names an \"ASCY/Lynwood "
            "Partnership\"."),
    },
    {
        "resource_id": "loc_sciontario_hamilton",
        "name": "Spinal Cord Injury Ontario — Hamilton and Region",
        "short_name": "SCIO Hamilton",
        "plain_language_summary": (
            "A real regional office inside the Regional Rehabilitation Centre at 300 Wellington Street "
            "North, for adults 16 and over with a spinal cord injury. Free. Service navigation "
            "(practical help and advocacy from injury through rehab into the community), peer support, "
            "and employment services. The peer program explicitly matches FAMILY MEMBERS as well as the "
            "person who was injured — so it is a door for the caregiver too. Medical and self-referrals "
            "both accepted: hamilton@sciontario.org or 1-877-422-1112."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Hamilton", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "Spinal Cord Injury Ontario",
        "address": "300 Wellington St North, Regional Rehabilitation Centre Rm B1-3, Hamilton, ON L8L 0A4",
        "phone": "1-877-422-1112",
        "overview_url": "https://sciontario.org/contact-us/regions/",
        "intake_url": "https://sciontario.org/referral",
        "contact_url": "https://sciontario.org/contact-us/regions/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "hamilton@sciontario.org, fax 905-383-5021, Mon-Fri 9am-5pm, WHEELCHAIR ACCESSIBLE. Free. "
            "Charitable reg. #118835081 RR 0002. Corroborated off-site on hnhbhealthline 181015 "
            "(Ontario Health atHome's directory, which is not SCIO). Area Served, verbatim: \"Brant, "
            "Brantford, Burlington, Haldimand, Hamilton, and Niagara Region\" — serves_municipalities is "
            "Hamilton for this pass; extend when Halton dispositions its own cell. Eligibility, "
            "verbatim: \"Adults 16 years and older with a spinal cord injury\". CURRENCY IS FIRST-PARTY "
            "AND FRESH: sciontario.org's own posts are dated 2026-08-19, 2026-08-18 and 2026-08-14 "
            "(read 2026-08-20); the third-party record is 2026-02-03. SERVICES, quoted: \"Service "
            "Navigation - Providing practical help, advocacy and assistance from injury to "
            "rehabilitation to the community * Peer Support - SCIO Peer Program matches people who are "
            "newly injured and their family members to people who have lived experience with a spinal "
            "cord injury * Employment Services * Cortree\". ROUTE, verbatim: \"Call or visit website * "
            "accepts medical and self referral * referral form available here: sciontario.org/referral\". "
            "⚠ THE STRENGTHENER, re-confirmed 2026-08-20 and it is the distinction that decides whether "
            "a regional listing becomes a local row: on the SAME SCIO regions page, Kingston reads "
            "\"c/o 520 Sutherland Drive, Toronto\" while Hamilton has a genuine street address inside "
            "the Regional Rehabilitation Centre. This is a real office, not a mail drop. INTERACTIONS: "
            "peer support is EXPLICITLY open to family members — caregiver-facing, directly on the "
            "value prop. The venue, 300 Wellington St N, is the same Regional Rehabilitation Centre "
            "complex as carried loc_rjchc (325 Wellington St N)."),
    },
]
NEW_INTERACTIONS = [
    {
        "interaction_id": "int_hamilton_snow_angels_subsidy_exclusive",
        "name": "Hamilton Snow Clearing Subsidy and Flamborough Snow Angels are mutually exclusive",
        "description": (
            "A Waterdown household cannot hold both the City of Hamilton Snow Clearing Subsidy and "
            "Flamborough Connects' Snow Angels. Snow Angels publishes the exclusion from its side, in "
            "its own eligibility list: \"Not be receiving the City of Hamilton Snow Clearing Subsidy\". "
            "The City's page does not mention Snow Angels' condition, so the family reading the City's "
            "page is the one who will not otherwise see it — which is why the rule is carried on both "
            "rows. The honest answer is a choice, not a stack: $450 in two $225 instalments from the "
            "City (with a snow-removal expense log required for the second), or free volunteer labour "
            "from Flamborough Connects. For a household that cannot find or manage a contractor, the "
            "labour may be worth more than the money. There is also a real eligibility difference "
            "pointing the other way: the City subsidy requires a PHYSICAL disability, while Snow Angels "
            "says \"identify as a person with a disability\" — so a Waterdown resident with a "
            "developmental or psychiatric disability plausibly fits Snow Angels where the City "
            "subsidy's wording is doubtful."),
        "programs_involved": "prog_hamilton_snow_clearing_subsidy|prog_flamborough_snow_angels",
        "kind": "eligibility_rule",
        "trigger": "A Waterdown resident is eligible for, or already receiving, the City of Hamilton Snow Clearing Subsidy",
        "consequence": (
            "They are disqualified from Snow Angels, and vice versa. Applying for both wastes the "
            "family's effort on two things that cancel each other; the household must choose."),
        "applies_when_age_min": "", "applies_when_age_max": "",
        "applies_when_other_condition": "Waterdown residents only — Flamborough Connects delivers Snow Angels for Waterdown, not the rest of Hamilton",
        "source_url": "https://flamboroughconnects.ca/our-services/snow-angels/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "VERIFIED 2026-08-20 on Flamborough Connects' own page (200 LOADED-OK) — the own-site leg "
            "the sweep never load-checked. ** THE SWEEP'S BUILD INSTRUCTION WAS EXACTLY BACKWARDS: it "
            "read \"DO NOT merge with the City subsidy — a Waterdown caregiver should get both.\" "
            "Building on that would send a family to apply for two things that disqualify each other. "
            "** Both programmes run the same season, November 1 to March 31, so the choice is made "
            "once a year; refresh trigger 2026-11-01. Both also require that no other adult in the "
            "household is physically able to remove snow."),
    },
    {
        "interaction_id": "int_hamilton_medicalert_connect_protect_chain",
        "name": "Ontario Works clients in Hamilton can have a MedicAlert bracelet funded, which activates police Connect Protect",
        "description": (
            "Hamilton's Special Supports Program lists a MedicAlert bracelet among the medical devices "
            "it funds — and a MedicAlert ID is what activates Hamilton Police's MedicAlert Connect "
            "Protect, which gives officers 24-hour access to a registered member's photo, identity, "
            "medical information and caregiver contacts. For a person prone to wandering, at any age, "
            "that chain is the closest thing Hamilton has to a vulnerable-person registry — Hamilton "
            "Police runs no such registry. ** THE DOOR IS ONTARIO WORKS ONLY. ** The bracelet appears "
            "in the Ontario Works Clients list on the Special Supports page and NOT in the ODSP "
            "Clients list or the Low Income Residents list. A family on ODSP — far more likely for our "
            "population — or low-income but not on OW pays MedicAlert themselves. Writing this without "
            "the OW gate would send most caregivers to ask for something they cannot get."),
        "programs_involved": "prog_hamilton_special_supports",
        "kind": "cascade",
        "trigger": "A Hamilton household receiving Ontario Works has a member prone to wandering — a child or adult with autism, a cognitive disorder, or dementia",
        "consequence": (
            "Special Supports can fund a MedicAlert bracelet (OW stream only), and the bracelet gives "
            "Hamilton Police 24-hour access to the wearer's photo, identity, medical information and "
            "caregiver contacts through MedicAlert Connect Protect."),
        "applies_when_age_min": "", "applies_when_age_max": "",
        "applies_when_other_condition": "Ontario Works recipients only; ODSP and low-income-non-recipient households are not on that funded-item list",
        "source_url": "https://hamiltonpolice.on.ca/how-to/file-missing-person-report",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "BOTH SIDES VERIFIED 2026-08-20 and neither page mentions the other, so the chain is real "
            "but undocumented by either body. Side A — the Special Supports page (mod 2026-08-12): the "
            "string \"Medicalert\" occurs EXACTLY ONCE in the raw HTML, under Ontario Works Clients -> "
            "Medical Devices, as \"TENS Machine and Supplieso Medicalert bracelet\" (the run-together "
            "\"Supplieso\" is the City's own broken list markup). Side B — hamiltonpolice.on.ca's "
            "missing-person page, section headed \"Medic Alert Connect Protect\", verbatim: \"This "
            "partnership provides Hamilton police officers with direct access to personal and caregiver "
            "information relating to some of Hamilton's most vulnerable citizens through their "
            "MedicAlert ID bracelets. This benefits citizens who are prone to wandering away from their "
            "environment regardless of age - children and adults living with autism, seniors affected "
            "by dementia, and others living with cognitive disorders.\" and \"In an emergency, MedicAlert "
            "Connect Protect gives police officers direct 24-hour access to a registered MedicAlert "
            "member's photo, identity and medical information through their MedicAlert ID.\" ** THE "
            "COST HALF IS NOT EVIDENCED AND THE ROW SAYS SO: MedicAlert publishes NO server-rendered "
            "subscription price. medicalert.ca/connect-protect is a first-responder-facing page with no "
            "consumer price and no consumer sign-up route; the subscription page renders its price "
            "client-side (the server HTML contains a bare '$' with no figure); /pricing, /plans, "
            "/protection-plans and /how-it-works all 404; and the marketing shell served to a plain "
            "fetch still carries Black Friday 2024 and September 2025 promo copy. So: the bracelet "
            "requires a paid MedicAlert subscription whose current price is not published in a form we "
            "can quote, and Ontario Works clients in Hamilton may be able to have it funded. Confidence "
            "medium for that gap. MedicAlert also volunteers that \"Any first responder can access "
            "MedicAlert's subscribers health information by calling MedicAlert's 24/7 Emergency "
            "Hotline, even if they are not a Connect Protect partner\" — partnership speeds access "
            "rather than creating it. ⚠ The police page's own link text reads \"Media Alert Connect "
            "Protect\" (their typo). ALSO ON THAT PAGE and worth carrying: Senior Support Officers at "
            "Central 905-540-5351, East End 905-546-2945 and Mountain 905-546-8917, and the Missing "
            "Persons Act, 2018 (in force July 2019). ⚠ HAMILTON POLICE RUNS NO VULNERABLE PERSON "
            "REGISTRY — verified three ways (its own site and community-programme list; a targeted "
            "search returning Halton's and Peterborough's but not Hamilton's; and "
            "vulnerablepersonsregistry.ca publishing a coverage area that excludes Hamilton). And the "
            "Paramedic Service's Medical Emergency Information Program is NOT a vulnerable persons "
            "registry — both sources say so, and conflating them would be worse than omitting it."),
    },
]


def append(path: Path, rows: list):
    if not rows:
        return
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
    print("W0 Part 2 Hamilton batch (tier 1) — new rows")
    append(ROOT / "data" / "local_resources.csv", NEW_RESOURCES)
    append(ROOT / "data" / "programs.csv", NEW_PROGRAMS)
    append(ROOT / "data" / "program_interactions.csv", NEW_INTERACTIONS)
