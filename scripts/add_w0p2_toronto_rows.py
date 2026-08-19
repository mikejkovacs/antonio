#!/usr/bin/env python3
"""
add_w0p2_toronto_rows.py — W0 Part 2's Toronto batch (one-shot).

The Toronto retro swept and converged 2026-08-18 (pool: notes/w0p2_pool/, dossier:
notes/dossiers/toronto.md). The corrections pass shipped separately (9717b93, gated $3.34).
This is the ROW BUILD: every row below was verified to the six-test bar on 2026-08-19 by
verifiers V1/V3 (notes/w0p2_pool/verify_toronto_V1.md, verify_toronto_V3.md) with the open
items re-fetched live by the build session the same day. Verification moved real facts again
(the governing discretionary-benefits quote is a closed door, not an extension; the
air-conditioner item was two different programmes; the Snoezelen room has been closed for a
year) — those went in as verified, not as swept.

Rows deliberately NOT added here, and why:
  · A-Way Express and Fresh Start — REJECTED on scope: their own eligibility prose carries
    no functional-impairment gate ("encourages applications from" / "mental health issues"
    with no severity qualifier). Real, live, MOH-funded; excluded on wording, flagged to the
    owner in verify_toronto_V3.md §D4/D5 like the Chai Lifeline cluster.
  · Air Conditioner Assistance Program — 65+/pregnancy streams only, no disability hook.
  · Special Diet Allowance, medication (ODB/Trillium), eyeglasses — already carried; the
    Toronto pages restate provincial rules. Shipped as DEPTH on existing rows instead.
  · TEP / P.L.U.S. (Broadview) — diagnosis-level gate, below the dx_severe_mental_illness
    bar; carried inside loc_broadview_village's notes, not as rows.
  · The V2 providers cluster (ARCH, Cota, WoodGreen, JVS, SAAAC, Strides, Bob Rumball,
    CILT, CHKC, Variety Village, PACE, the DSO-list triage) — verification was cut off by
    the monthly spend limit; ships in the follow-on batch, not half-verified here.

Run from project root:  python3 scripts/add_w0p2_toronto_rows.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-19"

NEW_PROGRAMS = [
    # ─────────────── THE CITY BENEFIT MENU (TESS) — mandatory + discretionary ───────────────
    {
        "program_id": "prog_toronto_guide_dog_benefit",
        "name": "Guide Dog Benefit (Toronto Ontario Works)",
        "short_name": "Toronto Guide Dog Benefit",
        "plain_language_summary": (
            "If someone in your household receives Ontario Works and has a specially trained guide, "
            "hearing or service dog, the City pays $84 a month toward the dog's care — no receipts "
            "required. This is a MANDATORY benefit, not a favour: if it is refused, the refusal can "
            "be appealed. You will need the dog's certificate from an accredited training facility, "
            "or a registration card from the Ministry of the Attorney General — that second route "
            "matters if your dog was owner-trained."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "city",
        "administering_body": "City of Toronto — Toronto Employment & Social Services",
        "program_type": "income_support", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "ontario_works_receipt",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Any client, spouse or dependant who, due to a disability, has a specially trained dog "
            "certified for use as a guide, hearing or service dog. NOT vision-only — hearing and "
            "service dogs are named. Documentation: certificate from an accredited training facility "
            "OR a registration card from the Ministry of the Attorney General."),
        "typical_annual_value_low": "1008", "typical_annual_value_high": "1008",
        "typical_annual_value_notes": "$84.00 per month, per dog, per benefit-unit member; reviewed every 12 months; no receipts required.",
        "application_lifecycle": "periodic", "renewal_interval_years": "1",
        "legislation_reference": "O. Reg. 134/98 s.55 (OW mandatory benefits)",
        "overview_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "amount_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "eligibility_url": "https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/assistance-through-ontario-works/policies-and-procedures/guide-dog-benefit/",
        "apply_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "contact_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Apply through the assigned OW caseworker; TESS 1-888-999-1142. Consumer page mod. "
            "2026-05-13 carries the live $84 figure; directive updated 2022-09-28. Accredited-facility "
            "definition published: Blind Person's Rights Act list, ADI or IGDF members (guide dogs); "
            "ADI members (hearing/service dogs). THE LITIGATION LAYER, verified: Ontario v. "
            "Robinson-Cooke, 2024 ONSC 3556 (Div. Ct., 2024-07-18) upheld the HRTO finding that the "
            "accreditation requirement discriminates against people with mental-health disabilities; "
            "leave to appeal denied 2025-02-28 (COA-24-OM-0263). That case was against ODSP's parallel "
            "benefit, not the City's OW one — but the City publishes the identical gate as of May 2026. "
            "For an owner-trained service dog: apply anyway, keep the refusal in writing, ask a legal "
            "clinic — live ground, not settled ground. Refusals appealable: Appeals Review Unit "
            "416-397-0292. Governing rule for the whole TESS menu: discretionary benefits 'can only be "
            "granted to persons in receipt of OW or Ontario Disability Support Program' — a low-income "
            "family NOT on OW/ODSP is routed to the Hardship Fund instead."),
        "action_url": "", "appeal_window": "Refusal appealable — Appeals Review Unit 416-397-0292.",
        "retroactive_window": "", "alt_action_urls": "", "funding_period_rules": "",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_toronto_medical_transportation",
        "name": "Medical Transportation Benefit (Toronto Ontario Works)",
        "short_name": "Toronto Medical Transportation",
        "plain_language_summary": (
            "If you receive Ontario Works in Toronto and your travel to medical appointments costs "
            "$15 or more in a month, the City pays those transportation costs — public transit, or a "
            "taxi if a health professional writes that you cannot take transit for medical reasons. "
            "Taxi money can be issued in advance of the appointments. This is a mandatory benefit: "
            "a refusal can be appealed."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "city",
        "administering_body": "City of Toronto — Toronto Employment & Social Services",
        "program_type": "reimbursement_funding", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "ontario_works_receipt",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Regular appointments with a doctor, dentist or other designated health professional "
            "(published list includes physician, optometrist, OT, physiotherapist, dentist, denturist, "
            "dietician, midwife, nurse, pharmacist, SLP, audiologist, psychologist, chiropractor, "
            "chiropodist, podiatrist), or attending an addiction treatment program; costs $15+/month "
            "and not otherwise covered."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Reimbursement with a $15/month floor. Public-transit claims are capped at the cost of a "
            "TTC monthly transit pass; the TTC retires the Monthly Pass on 2026-08-31 in favour of "
            "fare capping, and the City has not yet published a replacement ceiling — ask your "
            "caseworker what the current monthly maximum is. The taxi stream is written as an "
            "alternative to transit and is not obviously bound by that cap."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "O. Reg. 134/98 s.55(1)",
        "overview_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "amount_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "eligibility_url": "https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/assistance-through-ontario-works/policies-and-procedures/medical-transportation/",
        "apply_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "contact_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Route: caseworker + a note from the health professional stating appointment frequency. "
            "TAXI: ask the health professional to write that a taxi is needed for medical reasons; "
            "funds may be issued IN ADVANCE. Reviewed every six months or when appointment frequency "
            "changes. TRAP (directive verbatim): if transportation is already met another way (OW "
            "activity benefits, TTC tokens), no additional funds. REFRESH TRIGGER Sept 2026: the cap's "
            "denominator (TTC Monthly Pass) ceases to exist 2026-08-31 and the City has not "
            "re-denominated it — re-verify the ceiling and update this row and prog_toronto_fair_pass "
            "together. Confidence high except what the cap becomes after 2026-08-31 (medium). "
            "TESS 1-888-999-1142."),
        "action_url": "", "appeal_window": "Mandatory benefit — refusal appealable (Appeals Review Unit 416-397-0292).",
        "retroactive_window": "", "alt_action_urls": "", "funding_period_rules": "",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_toronto_ow_dental_dentures",
        "name": "Emergency Dental and Dentures (Toronto Ontario Works / Accerta)",
        "short_name": "Toronto OW Dental & Dentures",
        "plain_language_summary": (
            "Adults 18+ receiving Ontario Works or Emergency Assistance in Toronto — and, less "
            "obviously, adult dependants 18+ of someone on ODSP — get emergency dental treatment and "
            "dentures through the City's dental administrator, Accerta. Coverage is automatic once "
            "you are eligible; there is no application. The rule that catches people: the dentist or "
            "denturist must get pre-approval BEFORE the work — the City never reimburses dental costs "
            "you have already paid."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "city",
        "administering_body": "City of Toronto — TESS, delivered by AccertaClaim Servicorp Inc.",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "ontario_works_receipt",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: adults 18+ on OW/EA, 'as well as dependents 18 years and older whose parent is "
            "receiving Ontario Disability Support Program (ODSP)'. The surprise rule: 'Adult dependents "
            "(aged 18 and up) of people receiving ODSP are covered by Ontario Works for dental instead "
            "of by ODSP.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Emergency dental treatment, dentures, replacements/repairs/relines, lab fees and exams. "
            "Denture amounts: complete upper $469 · complete lower $577 · partial upper $482 · partial "
            "lower $506; replacement once per 5 years; repairs capped $88 per denture per 12 months; "
            "relines once per 36 months."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "amount_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/eligible-emergency-dental-procedures/",
        "eligibility_url": "https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/assistance-through-ontario-works/policies-and-procedures/dental-services/",
        "apply_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "contact_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "No application: 'Eligibility records for each OW, EA and ODSP clients and his/her "
            "dependents are provided to Accerta on a daily basis' — coverage is automatic. Tell the "
            "dentist you are on assistance; bring the Statement of Assistance and Health Card. HARD "
            "RULES verbatim: 'Employment and Social Services does not reimburse dental costs' and "
            "'Denture costs cannot be reimbursed' — pre-approval first, always. Children 0-17 go to "
            "Healthy Smiles Ontario (1-844-296-6306) instead. Appeals for dental/denture denials: "
            "416-397-0292 (named on the page). Distinct from prog_toronto_public_health_dental (TPH "
            "clinics / CDCP), which is the non-OW stream. TESS 1-888-999-1142."),
        "action_url": "", "appeal_window": "Dental/denture denials appealable — Appeals Review Unit 416-397-0292.",
        "retroactive_window": "", "alt_action_urls": "", "funding_period_rules": "",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_toronto_extended_health_benefit",
        "name": "Extended Health Coverage on Leaving Ontario Works (Toronto)",
        "short_name": "Toronto Extended Health Benefit",
        "plain_language_summary": (
            "When you leave Ontario Works — for a job, or because other income puts you over the "
            "limit — your health coverage does not have to stop with it. Toronto runs three "
            "continuation streams: up to 12 months of employment health benefits if you left for "
            "work, the Extended Health Benefit if you left for other income and your medical costs "
            "outweigh the excess, and coverage through Better Jobs Ontario training. The catch is "
            "timing: ask your caseworker BEFORE the file closes, because after one month the door "
            "moves to the Hardship Fund."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "city",
        "administering_body": "City of Toronto — Toronto Employment & Social Services",
        "program_type": "income_support", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "income_and_assets",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Directive: 'Eligible for social assistance in the month preceding application' and 'Cost "
            "of the requested health benefit exceeds the amount of excess income.' The disability hook "
            "is what it carries forward: medical supplies and special devices, ADP co-payments, "
            "mobility-device batteries and repairs, medical transportation, routine eye exams."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Extended Employment Health Benefit: six months, extendable by six more where ending it "
            "'may be harmful to the health of a member of the benefit unit or may jeopardize the "
            "employment' — up to 12 months; ODB for the first six, then Trillium, with the Trillium "
            "deductible payable by the City on request."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "O. Reg. 134/98 ss.58-59",
        "overview_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "amount_url": "",
        "eligibility_url": "https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/assistance-through-ontario-works/policies-and-procedures/extended-health-benefit/",
        "apply_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "contact_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Three streams on one page (mod. 2026-05-13; directive 2024-01-10): (1) Extended "
            "Employment Health Benefit — leaving OW for employment income; depends on whether the "
            "employer covers benefits. (2) Extended Health Benefit — leaving OW for other income; "
            "HARD TIMING RULE verbatim: a medical item needed 'within the first month of leaving "
            "Ontario Works' goes through the caseworker with proof; 'If your file has been closed for "
            "longer than one month, you can apply for coverage through Toronto's Hardship Fund.' "
            "(3) Employment Health Benefit during Better Jobs Ontario training; ends when training "
            "ends or is left early. ALSO CARRIED HERE (City routing list 'Other Health-Related "
            "Support'): the Ministry of Health provides some services free to people on OW — "
            "AMBULANCE FEES (families are surprised by the co-payment bill; it is waivable), "
            "children's dental, eye exams, OHIP-clinic physiotherapy. And the ODB-to-Trillium "
            "hand-off: 'Ask your caseworker if you need help paying the Trillium Drug Program "
            "deductible' — the City will cover it, unadvertised. Route for everything: the caseworker, "
            "BEFORE the file closes. TESS 1-888-999-1142."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_toronto_funeral_burial",
        "name": "Funeral and Burial Assistance (City of Toronto)",
        "short_name": "Toronto Funeral & Burial Assistance",
        "plain_language_summary": (
            "When someone dies in Toronto without enough money in their estate to pay for a basic "
            "funeral, burial or cremation, the City pays for it — including for anyone who was on "
            "Ontario Works or ODSP when they died. The one rule that cannot be undone: the City must "
            "authorize the services BEFORE you sign anything with a funeral home or cemetery. Call "
            "416-338-8888, option 4, first — or if the death happens after hours, tell the funeral "
            "provider you will be applying to the City on the next business day."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "city",
        "administering_body": "City of Toronto — TESS, Client Special Services Unit / Funeral Services Unit",
        "program_type": "income_support", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "estate_and_income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: available 'for those who pass away while receiving assistance from Ontario "
            "Works (OW) or Ontario Disability Support Program (ODSP), as well as for deceased Toronto "
            "residents who do not have enough money in their estate to cover funeral expenses.' Not "
            "restricted to social-assistance recipients."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Covers funeral services, burial including opening/closing the plot, and cremation "
            "including interment or scattering, 'in accordance with the established rates' — the "
            "dollar maximums are not published (phone ledger)."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "amount_url": "",
        "eligibility_url": "https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/assistance-through-ontario-works/policies-and-procedures/funerals-and-burials/",
        "apply_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "contact_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "416-338-8888 OPTION 4, Mon-Fri 8:30-16:30. ORDER OF OPERATIONS (verbatim): the City "
            "'must authorize services before you sign a contract with a funeral service provider or "
            "cemetery.' After hours/weekend: tell the Funeral Service Provider you plan to apply on "
            "the next business day. If the deceased WAS on OW/ODSP: go to the funeral provider "
            "directly and tell the Funeral Director, who contacts the Client Special Services Unit. "
            "TWO FACTS A GRIEVING FAMILY MUST NOT BE SURPRISED BY: the City 'is entitled to recover "
            "any money paid for funeral services from assets/income of the deceased person. For "
            "example, bank accounts, Canada Pension Death Benefit or Life Insurance', and 'The "
            "Funeral Services Unit will mail a Letter of Intent to all recovery sources.' Closes the "
            "Halton symmetry gap (prog_halton_funeral_burial); like Halton's, ships with no dollar "
            "figure — amounts are 'established rates', on the phone ledger. Page mod. 2026-05-13; "
            "directive 2024-01-25. The sweep's 'NEEDS BROWSER' on the funeral accordion was a wrong "
            "URL: content serves at ?accordion=funeral-expenses."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_toronto_cooling_device",
        "name": "Cooling Devices — Free Portable Air Conditioner (Toronto TESS)",
        "short_name": "Toronto Cooling Device",
        "plain_language_summary": (
            "The City gives out free portable air conditioners — purchased, delivered and installed "
            "at no cost — to Toronto residents whose doctor or nurse practitioner prescribes one for "
            "a medical condition. Requests are only taken in a summer window (May 1 to July 31 in "
            "2026) and a household can get one once every four years. The window is closed for this "
            "year; the City has run a May-to-July window each season, so plan to call in early May "
            "with the prescription ready."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "city",
        "administering_body": "City of Toronto — Toronto Employment & Social Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "household_income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "STRICTER than it looks (verbatim): 'A prescription from a physician or nurse practitioner "
            "with a diagnosis is required. The diagnosis must indicate that a cooling device is "
            "required to control the room temperature/humidity as part of a treatment plan, and "
            "failing to provide this care would result in a hospitalization or severe risk to life.' "
            "Conditions named: cancer, chronic heart/lung conditions incl. COPD, heart or neurological "
            "conditions, HIV, dialysis, chronic mental disorders on medication, severe asthma. Any age; "
            "OW/ODSP or low-income."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "A portable air conditioner unit purchased and installed by the City through its delivery "
            "partner, at no cost. Once per household every four years, without exception. Central AC "
            "and ceiling fans are excluded."),
        "application_lifecycle": "periodic", "renewal_interval_years": "4",
        "legislation_reference": "",
        "overview_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/medical-supplies-and-devices/",
        "amount_url": "",
        "eligibility_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/medical-supplies-and-devices/",
        "apply_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/medical-supplies-and-devices/",
        "contact_url": "https://www.toronto.ca/community-people/employment-social-support/health-support/medical-supplies-and-devices/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "OW/ODSP recipients apply via caseworker; everyone else 416-338-8888 OPTION 3. Page mod. "
            "2026-06-30 with 2026 window dates. REFRESH TRIGGER April 2027: confirm the next window's "
            "dates. DO NOT CONFUSE with the 'Air Conditioner Assistance Program' "
            "(air-conditioning-assistance-for-low-income-seniors page): that is a DIFFERENT programme "
            "gated 65+ or pregnancy/infant-under-1 in a 3+-storey apartment — no disability hook, out "
            "of scope, and rejected from this build; the two were conflated in the sweep."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Intake window May 1 - July 31 each year (2026 dates published; closed as of 2026-08).",
        "program_mechanics": "",
    },
    # ───────────────────────────── MUNICIPAL SERVICES BEYOND TESS ─────────────────────────────
    {
        "program_id": "prog_toronto_homemakers_nurses",
        "name": "Homemakers and Nurses Services (City of Toronto)",
        "short_name": "Toronto Homemakers Services",
        "plain_language_summary": (
            "The City pays for in-home homemaking — light housekeeping, laundry, shopping and meal "
            "preparation — for Toronto residents with limited income whose disability or health "
            "condition stops them doing those things. It is not a seniors-only programme, even though "
            "it lives on the City's seniors pages: an adult 18 or over qualifies if a physician "
            "confirms in writing that the condition is not expected to improve. Call 416-392-8579 to "
            "start; there is a phone screening, then a home visit for a financial and functional "
            "assessment. Seniors are given priority and there is a wait list, so call before the need "
            "is urgent."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "city",
        "administering_body": "City of Toronto — Seniors Services & Long-Term Care (delivered via contracted community agencies)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "income_and_assets",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 18+, 'Have a physical disability or mental condition that a physician confirms, "
            "in writing, is not expected to improve; OR are sixty-five years of age or over and have a "
            "sustained or periodic impairment.' The 65+ clause is an alternative route, not a gate. "
            "Also required: unable to carry out homemaking tasks; stable medical/mental health status, "
            "compliant with treatment plan, ABLE TO SELF-DIRECT CARE (a real gate for significant "
            "cognitive impairment); no other formal or informal supports available."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Subsidised homemaking; no fee schedule published — the subsidy is set at the financial "
            "assessment."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "Homemakers and Nurses Services Act",
        "overview_url": "https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-health-services/homemakers-and-nurses-services/",
        "amount_url": "",
        "eligibility_url": "https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-health-services/homemakers-and-nurses-services/",
        "apply_url": "https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-health-services/homemakers-and-nurses-services/",
        "contact_url": "https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-health-services/homemakers-and-nurses-services/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "416-392-8579; ltc-comm@toronto.ca; 311. Page mod. 2026-01-21. CAVEATS: the "
            "self-contained-unit rule excludes rooming houses, shelters and retirement homes; priority "
            "to seniors; wait list exists. Fills the homemaking_support coverage cell. THE REASON IT "
            "WAS NEVER FOUND: it sits under a /seniors-services/ URL — the URL-path twin of the title "
            "trap (runbook v1.13 item 5)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_toronto_every_child_belongs",
        "name": "Every Child Belongs (Toronto licensed child care inclusion support)",
        "short_name": "Every Child Belongs",
        "plain_language_summary": (
            "If your child has extra support needs and is in a licensed Toronto child care programme, "
            "the City puts a resource consultant into that programme — at no cost to you — to build "
            "an individual support plan with you and the staff, and to coach the centre. You do not "
            "apply directly: ask the centre supervisor, or your home child care agency's home visitor, "
            "to make a request for service. If your child is not in a programme yet, start with the "
            "Toronto SmartStart Hub at 1-833-575-KIDS."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "city",
        "administering_body": "City of Toronto — Children's Services (five contracted agencies)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "For 'children with extra support needs' in Toronto LICENSED child care (centre-based or "
            "licensed home child care); the page defines the term: 'The term \"extra support needs\" "
            "refers to \"special needs\".' No diagnosis requirement published. Ages not published — "
            "effectively the licensed-child-care range; recorded as not published, not invented."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No cost to the family; the resource consultant is funded by the City.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.toronto.ca/community-people/employment-social-support/child-family-support/child-care-support/licensed-child-care/services-for-children-with-extra-support-needs/",
        "amount_url": "",
        "eligibility_url": "https://www.toronto.ca/community-people/employment-social-support/child-family-support/child-care-support/licensed-child-care/services-for-children-with-extra-support-needs/",
        "apply_url": "https://www.toronto.ca/community-people/employment-social-support/child-family-support/child-care-support/licensed-child-care/services-for-children-with-extra-support-needs/",
        "contact_url": "https://www.toronto.ca/community-people/employment-social-support/child-family-support/child-care-support/licensed-child-care/services-for-children-with-extra-support-needs/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Page mod. 2026-05-14; five named delivering agencies. Request route: through the child "
            "care programme, not the family directly. SmartStart Hub (Surrey Place) 1-833-575-KIDS "
            "(5437) is the front door if the child is not yet in care. Three delivering agencies not "
            "yet carried as resources (Centennial Infant and Child Centre, Silver Creek Centre, Yes I "
            "Can Nursery School) — V2 backlog."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_ttc_travel_training",
        "name": "Wheel-Trans Travel Training (TTC)",
        "short_name": "TTC Travel Training",
        "plain_language_summary": (
            "A free, one-on-one TTC programme that teaches Wheel-Trans customers to use regular "
            "buses, streetcars and the subway — up to four sessions with a travel trainer on a route "
            "you choose, covering trip planning, wayfinding, PRESTO, boarding, and what to do when "
            "things go wrong. If Wheel-Trans has moved your trips to 'Family of Services' — partly on "
            "conventional transit — this is the support that makes that workable, and nobody tells "
            "you it exists."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "city",
        "administering_body": "Toronto Transit Commission — Wheel-Trans",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "prog_ttc_wheel_trans", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Wheel-Trans offers a free Travel Training program for all Wheel-Trans "
            "customers who are required to take conventional transit.' Eligibility is DERIVATIVE of "
            "Wheel-Trans registration (itself disability-tested) — the disability hook is inherited, "
            "not independently tested."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free. Up to four 1:1 sessions with a travel trainer on the route of your choice.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.ttc.ca/accessibility",
        "amount_url": "",
        "eligibility_url": "https://www.ttc.ca/wheel-trans/family-of-services/travel-training",
        "apply_url": "https://www.ttc.ca/wheel-trans/family-of-services/travel-training",
        "contact_url": "https://www.ttc.ca/wheel-trans/family-of-services/travel-training",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Book: traveltraining@ttc.ca · 416-472-2393. Covers PRESTO use — relevant to "
            "prog_toronto_fair_pass and the 2026-09-01 fare-capping change. CURRENCY CAVEAT: the "
            "programme page carries no date-modified and the strongest dated artefacts are the 2024 "
            "brochure (2024-11-03) and handbook (2024-06-25); live booking email and phone on the "
            "current page. Operation confidence medium-high; existence/eligibility/cost high."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_toronto_community_crisis_service",
        "name": "Toronto Community Crisis Service (TCCS)",
        "short_name": "Toronto Community Crisis Service",
        "plain_language_summary": (
            "If someone 16 or older is in a mental health crisis in Toronto and you do not want to "
            "call the police, dial 211 and ask for the Toronto Community Crisis Service. Trained "
            "crisis workers come to you — any hour, any day, anywhere in the city, free. They can "
            "also help afterwards: food, a shelter referral, a ride to hospital if that is what is "
            "needed, and a follow-up connection to ongoing support."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "city",
        "administering_body": "City of Toronto — Community Safety and Wellbeing (four community anchor partners; 211 dispatch)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'provides free, confidential, in-person mental health supports city-wide from "
            "mobile crisis worker teams. TCCS supports Toronto residents 16 years of age or older and "
            "is available 24 hours a day, seven days a week.' No upper age bound. Serves exactly the "
            "population a police response harms — autistic adults and people with intellectual "
            "disabilities in crisis."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/toronto-community-crisis-service/",
        "amount_url": "",
        "eligibility_url": "https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/toronto-community-crisis-service/",
        "apply_url": "https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/toronto-community-crisis-service/",
        "contact_url": "https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/toronto-community-crisis-service/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "DIAL 211, 24/7 · TTY 1-888-340-1001. Anchor partners: TAIBU Community Health Centre, "
            "2-Spirits, CMHA Toronto, Gerstein Crisis Centre. Dispatch: 211 Central (Findhelp). "
            "911/Toronto Paramedics call transfers implemented January 2025; live dashboard "
            "(published 2025-12-19) reports data through May 2026. City-wide is confirmed present "
            "fact; the expansion DATE is published nowhere — deliberately not stated. If someone is "
            "in immediate physical danger, 911 remains the right call — say so, do not talk a family "
            "out of it."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_toronto_habitat_subsidy",
        "name": "Habitat Services Boarding Home Subsidy (Toronto)",
        "short_name": "Habitat Services Housing",
        "plain_language_summary": (
            "Habitat Services funds and monitors supportive boarding homes across Toronto for adults "
            "16+ whose mental health challenges are seriously impacting their lives. Rent is room and "
            "board — meals, 24-hour staffing and housekeeping included — at a fixed rate: $543.30 a "
            "month on ODSP, $356.72 on Ontario Works. You cannot apply to Habitat directly: all "
            "referrals go through The Access Point (416-640-1934), and it is a vacancy match, not an "
            "entitlement — the home's operator has a say. This is the closest thing Toronto has to "
            "the residential care subsidy other municipalities run."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "city",
        "administering_body": "Habitat Services (under agreement with the City of Toronto; jointly funded with the Ministry of Health)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Habitat's own gate: 'Individuals 16 years and older with mental health challenges that "
            "are seriously impacting their lives'; must qualify for a housing subsidy under Ministry "
            "of Health criteria and be 'willing to accept some level of support from the housing "
            "provider'. The adjudicating gate is The Access Point's: 16+, 'living with serious and "
            "persistent mental health concerns' — the functional-severity threshold "
            "dx_severe_mental_illness requires. Some homes offer higher support and/or programs for "
            "addictions and/or managed alcohol."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Room and board at fixed rates read live 2026-08-19: ODSP tenants $543.30/month; Ontario "
            "Works tenants $356.72/month; other income pays a percentage of income; tenants ineligible "
            "for subsidy negotiate individually with the owner/operator."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://habitatservices.org/",
        "amount_url": "https://habitatservices.org/intake-and-referral/",
        "eligibility_url": "https://habitatservices.org/intake-and-referral/",
        "apply_url": "https://habitatservices.org/intake-and-referral/",
        "contact_url": "https://habitatservices.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "45 boarding homes + 31 apartment units, ~1,001 tenants, sites of 8-52, some female-only, "
            "two serving East and South Asian communities, most staffed 24h. Referral ONLY via The "
            "Access Point (416-640-1934; self-referral accepted); Habitat intake matches to a vacancy; "
            "the owner/operator may interview. Habitat 416-537-2721 · info@habitatservices.org · 2238 "
            "Dundas St W Suite 301. City funding term 2025-04-01 to 2028-03-31 (page mod. 2026-04-13); "
            "211 record updated 2026-05-14. UNSETTLED (phone ledger): whether a Personal Needs "
            "Allowance exists alongside the rent — absence of evidence, not evidence of absence. "
            "FETCHABILITY: habitatservices.org 403s plain curl (bot block, not link rot) — r.jina.ai "
            "clears it."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_hb_family_support_fund",
        "name": "Holland Bloorview Family Support Fund",
        "short_name": "HB Family Support Fund",
        "plain_language_summary": (
            "If your child under 19 receives OHIP-covered clinical care at Holland Bloorview, this "
            "fund can pay up to $1,000 a year toward equipment, respite, recreation or medication. "
            "The mechanic families get wrong: the annual limit counts what you REQUEST, not what you "
            "receive — an inflated ask burns the limit even if only part is approved. Ask for what "
            "you need. Applications need a letter of support from the care team and a cost estimate; "
            "decisions usually come within one to four weeks."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "",
        "administering_body": "Holland Bloorview Kids Rehabilitation Hospital",
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "18", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "family_need",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim gate: 'A child under the age of 19 who is receiving clinical care and/or therapy "
            "through an OHIP-covered service at Holland Bloorview.' EXCLUSIONS verbatim: fee-for-service "
            "programs only (aquatics, dental, Spiral Garden camp) do NOT qualify — 'The fee-for-service "
            "programs are not clinical services'; and 'Accessing care through Holland Bloorview after "
            "the age of 19 does not qualify.' The catchment is clinical, not geographic — a Peel family "
            "whose child is a Bloorview client IS eligible."),
        "typical_annual_value_low": "", "typical_annual_value_high": "1000",
        "typical_annual_value_notes": (
            "Total $1,000 per fiscal year across all categories; equipment $1,000/yr (up to $1,500 for "
            "a single piece on one invoice); respite $750/yr; recreation $500/yr; medication $500/yr. "
            "'For most families, a portion of the requested amount will be approved.'"),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://hollandbloorview.ca/our-services/family-workshops-resources/holland-bloorview-family-support-fund",
        "amount_url": "https://hollandbloorview.ca/our-services/family-workshops-resources/holland-bloorview-family-support-fund",
        "eligibility_url": "https://hollandbloorview.ca/our-services/family-workshops-resources/holland-bloorview-family-support-fund",
        "apply_url": "https://hollandbloorview.ca/our-services/family-workshops-resources/holland-bloorview-family-support-fund",
        "contact_url": "https://hollandbloorview.ca/our-services/family-workshops-resources/holland-bloorview-family-support-fund",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "416-425-6220 ext. 6303 · fsfdoc@hollandbloorview.ca. The 2026-27 cycle runs 2026-04-01 to "
            "2027-03-31 OR UNTIL THE FUND IS EXHAUSTED — phrased so it stays true if funds run out "
            "early. THE REQUESTED-NOT-APPROVED MECHANIC (verbatim): 'the Family Support Fund considers "
            "the total amount previously requested, not the amount approved or funded.' Deadlines: "
            "apply no more than six months before the item is needed; three months from approval to "
            "use the funds; money within eight weeks of receipt. Required: care-team Letter of "
            "Support + vendor cost estimate/invoice; prescription for medication; support-worker "
            "invoice claim form for non-agency respite; insurance balance document if insured. Once "
            "approved nothing can be changed — withdraw and re-apply. Application languages: Arabic, "
            "Chinese, English, Spanish, Tamil, Urdu. Store the hospital page, NOT the raw REDCap "
            "survey URL (rotates between cycles). REFRESH TRIGGER April 2027 (next cycle's dates and "
            "caps)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Fiscal-year fund (April-March); applications accepted until exhausted.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_toronto_accessible_parking",
        "name": "Accessible Parking — Municipal Exemptions and Designated On-Street Spaces (Toronto)",
        "short_name": "Toronto Accessible Parking",
        "plain_language_summary": (
            "In Toronto, a valid Accessible Parking Permit is worth real money and access on the "
            "street: permit holders park free at on-street meters and pay-machines during legal "
            "hours, and are exempt from signed permit-parking streets, 1- and 2-hour limits, and "
            "some prohibited-parking areas (10 a.m. to 3 p.m. only), up to a maximum of 24 hours. "
            "You can also ask the City for a designated accessible space in front of your home — "
            "free, via 311 — if you have a permanent permit, live at the address, and have no "
            "off-street parking. If you don't drive, a letter from the TTC confirming you are a "
            "regular Wheel-Trans user supports the request."),
        "jurisdiction": "local_on", "serves_municipalities": "Toronto",
        "administering_tier": "city",
        "administering_body": "City of Toronto — Transportation Services",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "prog_accessible_parking_permit", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Gated only on holding a valid Ontario Accessible Parking Permit. Designated on-street "
            "space (verbatim): 'Have a valid permanent Accessible Parking Permit', 'Live at the "
            "address where the space is requested', 'Have no available off-street parking'; non-drivers "
            "'must provide confirmation from the Toronto Transit Commission (TTC) that you are a "
            "regular Wheel-Trans user.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Free metered parking during legal hours plus exemptions (verbatim): 'may park at "
            "on-street parking meters, parking machines or mobile only zones without depositing a "
            "payment during the hours of legal operation'; exempt from signed prohibited parking "
            "(10:00-15:00 restrictions), signed permit-parking streets, and signed 1-2 hour limits — "
            "all 'for a period not to exceed a maximum of 24 hours'."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.toronto.ca/services-payments/streets-parking-transportation/sidewalk-tours-wayfinding/accessible-streets/accessible-parking-permits/",
        "amount_url": "",
        "eligibility_url": "https://www.toronto.ca/services-payments/streets-parking-transportation/sidewalk-tours-wayfinding/accessible-streets/accessible-parking-permits/",
        "apply_url": "https://www.toronto.ca/services-payments/streets-parking-transportation/sidewalk-tours-wayfinding/accessible-streets/accessible-parking-permits/",
        "contact_url": "https://www.toronto.ca/services-payments/streets-parking-transportation/sidewalk-tours-wayfinding/accessible-streets/accessible-parking-permits/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Re-verified live 2026-08-19; page mod. 2026-07-03. Request a designated space via 311; "
            "free. The PERMIT itself is provincial (see prog_accessible_parking_permit); this row is "
            "the municipal layer — exemptions, designation, enforcement. The exemptions are quoted "
            "from the City page; the issuer split is carried by the gateway link, not asserted as a "
            "City statement. Cross-area contrast worth serving: Burlington gives free municipal-lot "
            "parking; Oakville makes permit holders pay."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ───────────────────────────────── CORE ROW (federal charity) ─────────────────────────────
    {
        "program_id": "prog_smile_accessibility_fund",
        "name": "SMILE Canada Accessibility Fund",
        "short_name": "SMILE Accessibility Fund",
        "plain_language_summary": (
            "SMILE Canada helps families of children and youth with disabilities pay for therapies, "
            "adaptive equipment and respite — without requiring a formal diagnosis, which makes it "
            "one of the few funds a family stuck on an assessment waitlist can actually use. The "
            "child must be 30 or younger, live in Canada, and the household income must be $70,000 "
            "or less. You cannot apply cold: the family registers with SMILE first and a needs "
            "assessment (typically scheduled 4-8 weeks after intake) must be on file before the fund "
            "opens up — so register well before you need the money."),
        "jurisdiction": "federal", "serves_municipalities": "",
        "administering_tier": "",
        "administering_body": "SMILE Canada — Support Services",
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "30", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "household_income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Org registration gate (verbatim): 'Have a disability and/or long-term health condition "
            "(no formal diagnosis required)', 'Be under 30 years old', 'Live in Canada.' Fund gate "
            "(verbatim): registered with SMILE with a needs assessment on file; 30 or younger; 'In "
            "financial need — as determined by a total combined annual household income of $70,000 or "
            "under', with a published multi-child exception."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "No per-family cap is published — deliberately left empty. Covers: therapeutic activities "
            "(SLP, behavioural, OT, PT, aquatic, music), counselling/mental-health services for the "
            "child, respite, parent coaching, assistive technology and adaptive equipment (wheelchairs, "
            "walkers, standers, bath seats, hospital beds and mattresses, ceiling track/lifts). NOT "
            "covered: non-adaptive strollers; iPads or any electronic devices (with or without doctor "
            "recommendation); medications, dental, prescription glasses; household items; food; "
            "accessibility vehicles and modifications; tutoring."),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.smilecan.org/accessibility-fund",
        "amount_url": "https://www.smilecan.org/accessibility-fund",
        "eligibility_url": "https://www.smilecan.org/accessibility-fund",
        "apply_url": "https://www.smilecan.org/become-a-smile-family",
        "contact_url": "https://www.smilecan.org/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Registered charity 846663623 RR 0001. 2075 Kennedy Rd Unit 709, Scarborough ON M1T 3V3 · "
            "1-888-959-8344 · Info@smilecan.org. Current 2025/26 fund (Islamic Relief Canada credit on "
            "the live page); the covered-items FAQ is still labelled 2024 — categories shipped without "
            "the year. PRIORITY, NOT EXCLUSION (verbatim): 'Our priority is to support families from "
            "specific ethno-cultural backgrounds who need help navigating services in Urdu, Arabic, "
            "Farsi, Dari, or Somali. Requests from families outside these priority groups are reviewed "
            "individually, based on our capacity and operational needs.' Intake forms in English, "
            "Arabic, Somali, Farsi. Pipeline: intake form → needs assessment (typically 4-8 weeks "
            "later) → care plan → enrolment within 2 weeks — a family that needs money this month "
            "cannot use this fund this month. Separate Hospital Support Program serves SickKids and "
            "Holland Bloorview sites only — do not merge the two. /service-navigation 404s — not "
            "stored. Coded federal on the prog_pc_childrens_charity / prog_shine_foundation precedent."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

NEW_RESOURCES = [
    {
        "resource_id": "loc_habitat_services",
        "name": "Habitat Services (Toronto boarding home program)",
        "short_name": "Habitat Services",
        "plain_language_summary": (
            "The non-profit that funds and monitors Toronto's subsidized supportive boarding homes "
            "for adults with serious mental health challenges — 45 boarding homes and 31 apartment "
            "units across the city, most with 24-hour staffing and meals included. Referrals go "
            "through The Access Point, not to Habitat directly."),
        "resource_type": "program_administrator",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "prog_toronto_habitat_subsidy",
        "parent_org": "Mental Health Program Services of Metropolitan Toronto",
        "address": "2238 Dundas St W, Suite 301, Toronto, ON M6R 3A9",
        "phone": "416-537-2721",
        "overview_url": "https://habitatservices.org/",
        "intake_url": "https://habitatservices.org/intake-and-referral/",
        "contact_url": "https://habitatservices.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Under agreement with the City of Toronto, jointly funded with the Ministry of Health; "
            "City funding term 2025-04-01 to 2028-03-31. info@habitatservices.org, Mon-Fri 8:30-16:30. "
            "All referrals via The Access Point (416-640-1934). Site 403s plain curl (bot block, not "
            "link rot); r.jina.ai clears it. /for-tenants/ 404s — not stored."),
    },
    {
        "resource_id": "loc_broadview_village",
        "name": "The Salvation Army Broadview Village",
        "short_name": "Broadview Village",
        "plain_language_summary": (
            "A Salvation Army agency in Toronto running 14 residential group homes, supported "
            "independent living, day programs, respite and pre-employment programs for adults 18+ "
            "with developmental disabilities — plus a separate mental-health ladder (Booth Supportive "
            "Services) for adults with a mental health diagnosis who have experienced homelessness. "
            "Which door you use depends on which of the two you have."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "The Salvation Army",
        "address": "1132 Broadview Avenue, Toronto, ON M4K 2S5",
        "phone": "416-425-1052",
        "overview_url": "https://broadviewvillage.ca/",
        "intake_url": "https://broadviewvillage.ca/admission-information/",
        "contact_url": "https://broadviewvillage.ca/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "TWO ELIGIBILITY LADDERS, verbatim from the admission page (read 2026-08-19): "
            "developmental-disability streams (Residential & SIL · Respite · CEPE pre-employment) "
            "require 'Have a developmental disability' AND 'Are over 18 years old and receiving ODSP' "
            "— note the ODSP condition excludes an adult with a developmental disability not on ODSP. "
            "Funded residential/SIL vacancies go through the DSO process; RESPITE and CEPE are also "
            "FEE-FOR-SERVICE by phone (416-425-1052 ext. 277) — the door families miss. BVEP day "
            "program runs After Hours and Summer Respite. Mental-health ladder (Booth Supportive "
            "Services/CDSH, TEP, P.L.U.S.): 'a mental health diagnosis provided by a medical "
            "practitioner or a clinical psychologist', 18+; Booth/CDSH adds recent homelessness. "
            "TEP/P.L.U.S. are below the severe-mental-illness scope bar and are carried here as "
            "context, not as rows. Named contact: Sr. Day Program Manager 416-693-2116 ext. 214. "
            "Catchment 'Greater Toronto Area'; campuses at Broadview, Railside and Tycos (North York) "
            "+ Glencairn (outside GTA). Charitable reg. 10795 1618 RR0014; MCCSS compliance letter "
            "2025-02-28. ⚠ SITE CERTIFICATE EXPIRED 2026-06-18 (read live: notAfter Jun 18 2026) — a "
            "family's browser shows a full-page security warning; the site is live behind it. 211 "
            "records: residential /record/78271848/, Booth /record/97671915/. Confidence capped "
            "medium: Update Notices channel last touched 2023-03-01, and a 211-flagged OPSEU strike "
            "question is unresolved (phone ledger) — per the standing ruling, no strike claim ships "
            "in either direction."),
    },
    {
        "resource_id": "loc_the_access_point",
        "name": "The Access Point (Toronto Mental Health and Addictions Access Point)",
        "short_name": "The Access Point",
        "plain_language_summary": (
            "The single front door for Toronto's mental health supportive housing and intensive "
            "case management — one application reaches 50+ partner agencies, and none of them can "
            "be applied to directly. Free, self-referral accepted, also serves people in French. "
            "Be prepared for a wait: intake assessment can take several weeks, and Toronto's "
            "supportive-housing waitlist holds more than 14,000 people."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "LOFT Community Services (lead agency)",
        "address": "145 Front St East, Unit 301, Toronto, ON M5A 1E3",
        "phone": "416-640-1934",
        "overview_url": "https://theaccesspoint.ca/",
        "intake_url": "https://theaccesspoint.ca/",
        "contact_url": "https://theaccesspoint.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "1-888-640-1934 · info@theaccesspoint.ca · Mon-Fri 9-17. PUBLISHED GATES (brochure, "
            "2025-04-14): Mental Health Supportive Housing — 16+, 'Living with serious and persistent "
            "mental health concerns'; ICM — 16+, severe and persistent concerns, within Port Union Rd "
            "to Hwy 427, Lake Ontario to Steeles; ACTT — 16+, specific diagnosis with priority for "
            "psychosis, history of hospitalization (records required). These gates are what "
            "adjudicate Habitat Services, Neighbours and LOFT housing applications — quote The Access "
            "Point's criterion, not a partner's looser prose. 'We cannot offer immediate services'; "
            "assessment 'may take several weeks'; >14,000 on the supportive-housing waitlist (site's "
            "own figure). Partner list at /partners/ (60+ agencies incl. CAMH, CMHA Toronto, Cota, "
            "Habitat, LOFT, Lumenus, Neighbours, Reena-Chai Tikvah, WoodGreen)."),
    },
    {
        "resource_id": "loc_neighbours_community_homes",
        "name": "Neighbours Community Homes (formerly Houselink)",
        "short_name": "Neighbours (Houselink)",
        "plain_language_summary": (
            "One of Toronto's largest non-profit supportive housing providers for people living with "
            "mental health and substance use challenges — more than 50 properties across the city, "
            "rent geared to income. Applications go through The Access Point's centralized waitlist, "
            "not to Neighbours directly."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "805 Bloor St W, Toronto, ON",
        "phone": "416-703-9266",
        "overview_url": "https://neighbours.org/",
        "intake_url": "https://neighbours.org/supportive/",
        "contact_url": "https://neighbours.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Formerly HOUSELINK COMMUNITY HOMES — kept in the name because families and clinicians "
            "will say Houselink for years (same reasoning as Griffin on loc_lumenus_griffin). Own "
            "gates: 16+, citizenship/landed/refugee-claimant status, no arrears to non-profit housing "
            "(or repaying), no owned house (or agree to sell within 6 months), 'able to live on your "
            "own or with support'. The ADJUDICATING gate is The Access Point's ('serious and "
            "persistent mental health concerns') — quote that one. Rent geared to income. Charitable "
            "reg. 12310 9845 RR0001. 211 record updated 2026-04-19; The Queensway 38-unit build under "
            "construction (live project page)."),
    },
    {
        "resource_id": "loc_loft_community_services",
        "name": "LOFT Community Services",
        "short_name": "LOFT",
        "plain_language_summary": (
            "A large mental-health agency providing supportive housing and one-on-one support for "
            "people 16+ whose serious mental health issues or other complex challenges prevent them "
            "from living independently — over 30 residential locations, plus in-home supports in "
            "Toronto Community Housing buildings. LOFT is also the lead agency behind The Access "
            "Point, which is where housing applications actually go."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "municipal",
        "serves_municipalities": "Toronto", "service_system_region": "",
        "administers_programs": "",
        "parent_org": "",
        "address": "15 Toronto Street, 9th Floor, Toronto, ON M5C 2E3",
        "phone": "416-979-1994",
        "overview_url": "https://loftcs.org/",
        "intake_url": "https://loftcs.org/housing/",
        "contact_url": "https://loftcs.org/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "IN SCOPE ON ITS OWN PROSE: High Support housing serves 'individuals whose serious mental "
            "health issues or other complex challenges prevent them from living independently' — "
            "functional impairment stated by the source. Charitable no. 13058 6605 RR0001. Also "
            "delivers in YORK REGION and SIMCOE/MUSKOKA (Simcoe/Muskoka by referral only through "
            "hospital and shelter partners) — flagged for those areas' retro passes; extend this row "
            "rather than duplicating. Toronto/York applications route via The Access Point. "
            "FETCHABILITY: loftcs.org sits behind a Cloudflare bot challenge — plain curl 403s AND "
            "r.jina.ai fails; loads in a real browser. Real paths are /housing/ and /services/ "
            "(/what-we-do/ etc. 404)."),
    },
    {
        "resource_id": "loc_findhelp_211_central",
        "name": "Findhelp Information Services / 211 Central Region",
        "short_name": "211 Central (Findhelp)",
        "plain_language_summary": (
            "Toronto's 211 service — free, confidential information and referral to community, "
            "social, health and government services, 24 hours a day in 180+ languages. Findhelp runs "
            "the Central Region contact centre: when a Toronto caregiver dials 211, this is who "
            "answers. It is also the dispatch line for the Toronto Community Crisis Service."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "custom",
        "serves_municipalities": "Toronto", "service_system_region": "211 Central Region",
        "administers_programs": "",
        "parent_org": "Findhelp Information Services",
        "address": "1 St Clair Ave W, 10th Floor, Toronto, ON M4V 1K6",
        "phone": "211",
        "overview_url": "https://211central.ca/",
        "intake_url": "https://211central.ca/",
        "contact_url": "https://211central.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Findhelp is the OPERATOR; '211 Central' is the service brand. Office 416-392-4605 · "
            "1-800-836-3238 · TTY 1-888-340-1001. Confirmed three ways: 211toronto.ca and "
            "www.211toronto.ca both 301 to 211central.ca; the site footer; its own 211 record "
            "(updated 2026-07-21). CATCHMENT IS BROADER THAN THIS ROW: 211 Central also serves "
            "Durham, Peel and York — extend serves_municipalities when those areas' retro passes "
            "disposition their community_info_211 cells, rather than authoring duplicates. Settles "
            "Toronto's community_info_211 cell (Halton shipped the equivalent). The index platform is "
            "WordPress-over-Findhelp-data, NOT stock CIOC: /results/ needs lat/lng or it silently "
            "degrades province-wide; cap measured at 500 (runbook v1.13)."),
    },
    {
        "resource_id": "loc_oh_athome_toronto",
        "name": "Ontario Health atHome — Toronto (four branches)",
        "short_name": "OH atHome Toronto",
        "plain_language_summary": (
            "Government-funded home care — nursing, personal support, school health support services "
            "and therapy at home — for Toronto. One number reaches it: call 310-2222 (no area code) "
            "or 1-833-515-1234, any day of the year. Toronto is split across four regional branches "
            "and the dividing lines aren't published, but you never need to know them: the central "
            "number routes you."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "oh_athome_region",
        "serves_municipalities": "Toronto",
        "service_system_region": "Toronto (split: Toronto Central · Central · Central East · Mississauga Halton)",
        "administers_programs": "",
        "parent_org": "Ontario Health atHome",
        "address": "250 Dundas St W, Suite 305, Toronto, ON M5T 2Z5 (Toronto Central branch)",
        "phone": "310-2222",
        "overview_url": "https://ontariohealthathome.ca/",
        "intake_url": "https://ontariohealthathome.ca/",
        "contact_url": "https://ontariohealthathome.ca/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Common access: 310-2222 (no area code) or 1-833-515-1234, 7 days/365. FOUR BRANCHES "
            "SERVE TORONTO, boundary unpublished: Toronto Central (250 Dundas St W Suite 305, "
            "1-866-243-0061; publishes School Health Support Services referral forms for TDSB, TCDSB, "
            "Viamonde, MonAvenir + Mental Health & Addictions Nursing) · Central (45 Sheppard Ave E "
            "Suite 600, North York, 1-888-470-2222) · Central East (100 Consilium Pl Suite 801, "
            "Scarborough, 1-800-263-3877; MH&A Nurse referrals for students to 21) · Mississauga "
            "Halton (401 The West Mall Suite 900, Etobicoke, 1-877-336-9090). The find-my-hccss "
            "postal-code lookup is JS-only — resolve specific postal codes in a browser if ever "
            "needed; the central number makes the boundary non-load-bearing for families."),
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
    print("W0 Part 2 Toronto batch — new rows")
    append(ROOT / "data" / "programs.csv", NEW_PROGRAMS)
    append(ROOT / "data" / "local_resources.csv", NEW_RESOURCES)
