#!/usr/bin/env python3
"""
add_w0p2_york_rows.py — W0 Part 2's York Region batch, TIER 1 (one-shot, idempotent).

Source of truth: notes/w0p2_pool/york/verify_york_build.md and its four cluster files
(_verify_york_part_V1..V4.md), all verified live 2026-08-20 to the six-test bar. Companion
edits: scripts/apply_w0p2_york_edits.py.

TIERED, not truncated. The York slice is budgeted at <=72,000 real tokens (it stood at
~25.4K before this batch), so the verified set was ranked and the tail was SHELVED, with
its reasons, at notes/w0p2_pool/york/tier2_shelf.md. Tier 1 = the correction/depth specs,
the four grid-cell closers, the unique-category rows no other York row covers, the money
rows, and the providers those rows depend on. Nothing shelved is shelved for being weak;
the shelf says which is which.

Rows deliberately NOT added here, and why (the full list is on the shelf):
  · The Extended Health Benefit (EHB) — open-ended, high-drug-cost, CPP/OAS/EI-triggered.
    Real and valuable, and PROVINCIAL: it renders into the shared core, not York's slice,
    so it belongs to a core batch with a core gate, not to an area build.
  · Kayla's Children Centre — facts verified (6 weeks to 21 years, CWELCC-capped camp,
    $50/night respite) but the verification files record NO domain, phone or address.
    Test 5 fails; a row with no door is not a row. Shelved with its facts intact.
  · Y080 Kinark York sites — stays NEEDS-VERIFICATION: its currency leg counted ~30
    clinicians at a site that closed. What ships instead is the DEPTH EDIT naming the
    2026-02-18 discontinuation on the carried Kinark row (see the edits script).
  · Vaughan Fire's own Vulnerable Persons Registry — no URL was captured (vaughan.ca is
    browser-lane-only again as of 2026-08-20). The load-bearing fact — a Vaughan family
    must register TWICE — ships as prose on the YRP registry row instead of as a row with
    an invented link.
  · The nine municipal windrow/snow services ship as ONE region-scoped row, not nine.
    Three of the nine have no verified URL today (Richmond Hill's page 404s and has moved
    within richmondhill.ca; Newmarket's was never loaded; Vaughan's own page is
    browser-lane-only). One row can carry each town's own sentence honestly; nine rows
    would have to publish three empty or guessed doors. The nine-row split is on the shelf.
  · PHONE and NV-HOLD items ship as neither rows nor facts, in either direction.

Run from project root:  python3 scripts/add_w0p2_york_rows.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-20"
YORK9 = ("Vaughan|Markham|Richmond Hill|Newmarket|Aurora|King|East Gwillimbury|"
         "Georgina|Whitchurch-Stouffville")

NEW_PROGRAMS = [
    # ───────────── GRID CELL 1: discretionary_health_benefits — York's door is OPEN ─────────────
    {
        "program_id": "prog_york_ow_adult_dental",
        "name": "Ontario Works Adult Dental Program (York Region)",
        "short_name": "York OW Adult Dental",
        "plain_language_summary": (
            "In York Region you do NOT have to be on Ontario Works or ODSP to get help with adult "
            "dental costs. The Region's own words: low income residents not receiving social "
            "assistance who are ineligible for the federal Canadian Dental Care Plan, or still "
            "waiting to be found eligible for it, may apply. That is the opposite of Toronto's "
            "rule, so anyone who has been told 'you must be on assistance' has been told Toronto's "
            "answer. It is a benefit paid to ordinary dental offices, not a clinic you attend. Two "
            "things decide whether it works for you: treatment must START within 60 days of the "
            "approval letter, and general anaesthetic, deep sedation and IV sedation are NOT "
            "covered — which matters enormously if sedation is the only way the person you care "
            "for can be treated. Call Access York at 1-877-464-9675."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services (Social Services); adjudicated by Accerta, delivered by private dental practitioners",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "64", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Three covered populations, verbatim from the December 2025 Handbook: 'Ontario Works "
            "adult participants (18 and over) - Ontario Disability Support Program (ODSP) dependent "
            "adults (18 and over) - Eligible non-Social Assistance recipients (Non-SARS)'. THE OPEN "
            "DOOR, verbatim from the Region's practitioner page, read live 2026-08-20 (quoted as "
            "published, with no hyphen in 'Low income'): 'Low income residents not receiving social "
            "assistance who are ineligible or waiting to be deemed eligible for CDCP may apply for "
            "coverage through the York Region Ontario Works Adult Dental Program.' No diagnosis "
            "gate. The disability-gated sub-benefit is the Dental Special Care Plan, which is "
            "'limited to Ontario Disability Support Program (ODSP) and Assistance for Children with "
            "Severe Disabilities (ACSD) clients'. Ages 18-64: children 0-17 go to Healthy Smiles "
            "Ontario, 65+ to the Ontario Seniors Dental Care Program."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Treatment billed against York's own fee schedules; no annual dollar cap is published. "
            "Dentures are authorized once every five years, 'if required', with prior approval "
            "needed to replace earlier. Lab caps: $250 per new denture, $150 for repairs, relines "
            "or rebase, $30 polishing. NOT COVERED, verbatim from the Handbook's exclusion list: "
            "'Anaesthesia services (General Anaesthetics, Deep Sedation or IV Sedation)'."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "Ontario Works Act, 1997",
        "overview_url": "https://www.york.ca/support/ontario-works/financial-assistance-and-other-benefits",
        "amount_url": "https://www.york.ca/media/83246/download?attachment=",
        "eligibility_url": "https://www.york.ca/media/83246/download?attachment=",
        "apply_url": "https://www.york.ca/support/ontario-works/financial-assistance-and-other-benefits",
        "contact_url": "https://www.york.ca/york-region/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Access York 1-877-464-9675 issues approval letters and denture authorization numbers. "
            "Accerta's 416-363-3377 / 1-877-258-2658 is a PROVIDER line — do not give it to a "
            "family. Accerta policy code YOR, BIN 311140. THE 60-DAY CLOCK, verbatim and stated "
            "twice in the Handbook: 'Please note treatment must begin within 60 days of the date of "
            "the approval letter.' NO BALANCE BILLING: 'Balance billing is not permitted for "
            "services covered under York Region's fee schedules' — if the office asks you to pay "
            "the difference, that is not allowed. CDCP coordination: see "
            "int_york_cdcp_primary_york_ow_dental_secondary. APPEALS, verbatim from york.ca: 'You "
            "have 30 days from the day the eligibility decision was made to file a request for an "
            "internal review'; and the sentence that decides whether fighting a refusal is worth "
            "it — 'You cannot appeal an eligibility decision for a benefit that is discretionary.' "
            "⚠ WHERE THE RULES LIVE: York's family-facing OW benefits page lists only four Other "
            "Benefits (dental, vision, special diet, breast pump); the eligibility prose above is "
            "published on a page written for DENTISTS and in a 15-page practitioner handbook. "
            "Nothing a family can find will tell them any of this. CURRENCY: the Handbook is "
            "first-party and dated — /CreationDate 2025-11-28, /ModDate 2025-12-03, p.1 'December "
            "2025'. It is application/pdf: WebFetch cannot see it; curl with a browser UA can. "
            "⚠ DO NOT GENERALISE THE OPEN DOOR ACROSS YORK'S BENEFIT SET — it is open for dental "
            "and for funerals (prog_york_funeral_burial) and SHUT for breast pumps "
            "(prog_york_breast_pump). CROSS-AREA: this is the sharpest divergence W0 Part 2 "
            "produced — Toronto's governing rule is that discretionary benefits 'can only be "
            "granted to persons in receipt of OW or Ontario Disability Support Program'."),
        "action_url": "", "appeal_window": "30 days to request an internal review of an eligibility decision; discretionary-benefit decisions cannot be appealed to the Social Benefits Tribunal.",
        "retroactive_window": "", "alt_action_urls": "", "funding_period_rules": "",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_york_funeral_burial",
        "name": "Funerals, Burials and Cremations Benefit (York Region)",
        "short_name": "York Funeral & Burial Benefit",
        "plain_language_summary": (
            "When someone dies in York Region and there is not enough money in their estate, the "
            "Region will help pay for the funeral, burial or cremation — and you do not have to "
            "have been on assistance to qualify. It also covers anyone who died while receiving "
            "Ontario Works, ODSP or Assistance for Children with Severe Disabilities. The rule that "
            "cannot be undone: call Access York at 1-877-464-9675 BEFORE anything is signed. If a "
            "contract is signed or the service is provided before the Region approves it, the "
            "Region will not pay. Two more things a grieving family should not learn afterwards: "
            "the Region can recover what it paid from the estate, including the CPP death benefit "
            "and life insurance; and if you claim through the Last Post Fund or Veterans Affairs "
            "first, the Region steps back."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services (Ontario Works)",
        "program_type": "income_support", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "estate_and_income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim from the Region's May 2025 handbook: 'This benefit is available for those who "
            "pass away while receiving assistance from Ontario Works (OW), Ontario Disability "
            "Support Program (ODSP) or/and Assistance for Children with Severe Disabilities (ACSD), "
            "as well as for deceased York Region residents who do not have enough money in their "
            "estate to cover funeral expenses and are determined eligible.' The second limb is an "
            "ESTATE test, not a benefit-receipt test — the same open door as York's adult dental "
            "benefit. ACSD is named explicitly, which matters for a family whose disabled child "
            "dies."),
        "typical_annual_value_low": "", "typical_annual_value_high": "4270",
        "typical_annual_value_notes": (
            "Rates published in the Region's May 2025 handbook, dated to that document: funeral up "
            "to $4,270; child 5-10 $2,120; 3-4 $1,505; 1-2 $1,095; 1-11 months $720; stillborn "
            "$170. Transportation $1.20/km beyond 40 km; oversize casket up to $100; Bereavement "
            "Authority of Ontario Consumer Protection Fee $30 (raised 2023-07-01). The figures are "
            "15 months old — confirm before relying on an exact number."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "Ontario Works Act, 1997; Funeral, Burial and Cremation Services Act, 2002",
        "overview_url": "https://www.york.ca/media/96421/download",
        "amount_url": "https://www.york.ca/media/96421/download",
        "eligibility_url": "https://www.york.ca/media/96421/download",
        "apply_url": "https://www.york.ca/york-region/contact-us",
        "contact_url": "https://www.york.ca/york-region/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Access York 1-877-464-9675, BEFORE signing anything. THREE TRAPS, all verbatim: "
            "(1) 'The service provider should not agree to a contract or provide service before "
            "advising the next of kin to contact York Region. York Region will not assist with the "
            "cost if a contract has been signed or service has been provided prior to approval.' "
            "(2) 'York Region is entitled to recover any money paid for funeral services from "
            "assets/income of the deceased person. For example, bank accounts, Canada Pension Death "
            "Benefit or Life Insurance.' (3) the one nobody carries — 'York Region will not assume "
            "financial responsibility when another source of funding such as Last Post Fund, "
            "Veterans Affairs, etc. has been determined': a veteran's family that applies there "
            "first has, by that act, taken York off the hook. Also published: assessment 'within 24 "
            "business hours'; an exceptional-circumstances window of 'up to 15 days after the "
            "service' (the handbook's own example is a weekend burial for religious observance); "
            "and MAID is covered — 'York Region may also assist with the cost of pre-arranged "
            "funeral services for Medical Assistance in Dying (MAID) customers if they meet the "
            "eligibility requirements'. CURRENCY: first-party and dated — /CreationDate 2025-05-19, "
            "/ModDate 2025-05-27, p.1 'MAY 2025' (the file's own /Title carries the Region's typo, "
            "'creamations'). Reached from /resource/funerals-burials-and-cremations-policy, which "
            "302s to the media path stored here; curl with a browser UA, not WebFetch. Toronto's "
            "equivalent is prog_toronto_funeral_burial; Halton's is prog_halton_funeral_burial."),
        "action_url": "", "appeal_window": "",
        "retroactive_window": "Up to 15 days after the service in exceptional circumstances; otherwise approval must precede the contract.",
        "alt_action_urls": "", "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_york_ow_unpublished_mandatory_benefits",
        "name": "Ontario Works benefits York does not publish — guide dog, medical transportation, ADP co-payment, mobility-device repairs",
        "short_name": "York OW unpublished benefits",
        "plain_language_summary": (
            "There are four Ontario Works benefits that York Region must provide and does not "
            "advertise anywhere. If you are on Ontario Works in York, ask your caseworker for them "
            "by name: $84 a month toward the care of a certified guide, hearing or service dog; "
            "your travel costs to medical appointments once they pass $15 in a month; the 25% you "
            "have to pay yourself on an Assistive Devices Program purchase; and batteries and "
            "repairs for a wheelchair or other mobility device. These are MANDATORY benefits under "
            "the province's own rules, which means a refusal can be appealed. That is different "
            "from an air conditioner, which the province allows York to fund at its discretion and "
            "York publishes nothing about — you can ask, but there is no appeal. And York has no "
            "Toronto-style hardship fund at all; the nearest thing is Emergency Assistance, which "
            "is only for people NOT already on assistance."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services (Ontario Works), under MCCSS directives",
        "program_type": "income_support", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "ontario_works_receipt",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Receipt of Ontario Works in York Region, plus each benefit's own trigger. GUIDE DOG "
            "(Directive 7.7, 'October 2018', Updated 2026-04-14), verbatim: 'Each member of the "
            "benefit unit who, due to a disability, has a specially trained dog certified for use "
            "as a guide, hearing or service dog by an accredited training facility is eligible for "
            "an amount of $84 per month to assist with the costs for the routine care of the dog' — "
            "note it is per MEMBER of the benefit unit, not per dog. Verification: 'a certificate "
            "from the training facility or a registration card from the Ministry of the Attorney "
            "General'. MEDICAL TRANSPORTATION (Directive 7.2 Health benefits, Updated 2026-04-14 — "
            "NOT 7.7), verbatim: costs 'exceed $15 per benefit unit in a given month'; personal "
            "vehicle '40 cents in the rest of Ontario' (York is rest-of-Ontario); 'A monthly "
            "payment equivalent to a transportation pass can be issued if the participant is "
            "required to attend on-going appointments'; costs 'may include the cost of meals and "
            "accommodation en route'. Also mandatory in 7.2 and equally unpublished by York: 'The "
            "25% consumer contribution for an assistive device is paid' and 'The costs for "
            "batteries and repairs for mobility devices such as wheelchairs are paid', in both "
            "cases 'if these costs are not otherwise reimbursed'."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Guide dog benefit $84/month per qualifying benefit-unit member ($1,008/year). Medical "
            "transportation is reimbursement above a $15/month floor, at 40 cents/km for a personal "
            "vehicle. The ADP 25% consumer contribution and mobility-device batteries and repairs "
            "are paid at cost. York publishes no figure for any of them."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "O. Reg. 134/98 (Ontario Works); MCCSS Directives 7.2 and 7.7",
        "overview_url": "https://www.york.ca/support/ontario-works/financial-assistance-and-other-benefits",
        "amount_url": "", "eligibility_url": "",
        "apply_url": "https://www.york.ca/york-region/contact-us",
        "contact_url": "https://www.york.ca/york-region/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⭐ THIS ROW IS AN ABSENCE OF PUBLICATION, NOT AN ABSENCE OF THE BENEFIT — and the two "
            "are different answers. The right sentence is 'York doesn't publish it; it is a "
            "mandatory Ontario Works benefit; ask, and a refusal is appealable', NOT 'York doesn't "
            "fund that.' Route: your OW caseworker, or Access York 1-877-464-9675 (TTY 711). "
            "Appeals: 30 days to request an internal review, then the Social Benefits Tribunal — "
            "but only for MANDATORY benefits. THE THIRD CLASS, kept separate on purpose: air "
            "conditioners are DISCRETIONARY province-wide — Directive 7.7 lists, verbatim, "
            "'electric beds to avoid bedsores for persons confined to a bed / air conditioners for "
            "severe asthmatics / electric breast pumps / layettes and baby supplies'. York "
            "implemented the breast-pump item (prog_york_breast_pump) and has published nothing "
            "about the air conditioner, so it is a benefit York COULD fund and has not; ask, but "
            "there is no appeal. AND THE FOURTH: York genuinely has no Toronto-style Hardship Fund. "
            "The nearest route is Emergency Assistance (Directive 2.3, 'April 2026', Updated "
            "2026-05-20) — 'not more than 48 days' per period, but 'Administrators may issue "
            "multiple, discrete periods of emergency assistance... in any six-month period'; "
            "'Emergency assistance may not be provided to social assistance recipients'; and "
            "decisions on it 'cannot be appealed'. The audience matches Toronto's Hardship Fund "
            "exactly — both serve people NOT on OW/ODSP. ⛔ THE FULL-TIME EMPLOYMENT BENEFIT DOES "
            "NOT SHIP AND MUST NOT BE OFFERED: Directive 7.1 (Updated 2026-05-20), footnote 3, "
            "verbatim — 'Effective March 1, 2025, the Full-time Employment Benefit is no longer "
            "available in Integrated Employment Services (IES) sites' — and York is an IES site. "
            "York's own Job Search Handbook, still linked today from a live York OW page, still "
            "offers it; that handbook is from 2014. Never quote a York handbook as a block."),
        "action_url": "", "appeal_window": "Mandatory benefits: 30-day internal review, then the Social Benefits Tribunal. Discretionary benefits and Emergency Assistance: no appeal.",
        "retroactive_window": "", "alt_action_urls": "", "funding_period_rules": "",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_york_ow_vision_care",
        "name": "Vision Care Benefit (York Region Ontario Works)",
        "short_name": "York OW Vision Care",
        "plain_language_summary": (
            "York Region's Ontario Works vision benefit helps pay for glasses — one of the four "
            "'other benefits' the Region actually lists. New lenses and frames are covered every "
            "three years, or sooner if a prescription changes by half a dioptre; for children, new "
            "lenses are covered any time the prescription changes. Worth knowing before you shop: "
            "the amounts York pays come from a 2014 provincial fee schedule that the Region still "
            "publishes — about $42 toward a frame and about $69 for a basic single-vision lens — so "
            "expect to pay a difference at most optical shops, and confirm the current amounts with "
            "Access York before you order."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services (Ontario Works)",
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "ontario_works_receipt",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "The schedule says only: 'The Ontario Works (OW) Vision Care Benefit provides assistance "
            "to eligible individuals.' ⚠ DO NOT LABEL IT MANDATORY OR DISCRETIONARY — York does not, "
            "and the distinction decides whether a refusal can be appealed. No diagnosis gate."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Caps dated to their document — the 2014 ministry maximums, which York still publishes "
            "as its schedule: frame $42.20 - case $2.00 - single-vision CR39 $68.50 - progressive "
            "(PAL) 1.67 $461.00. New lenses and frames every three years; earlier replacement on a "
            "0.5-dioptre change; verbatim, 'Children may receive new lenses anytime there is a "
            "change in prescription.' Never quote these as current dollars without the date."),
        "application_lifecycle": "periodic", "renewal_interval_years": "3",
        "legislation_reference": "Ontario Works Act, 1997",
        "overview_url": "https://www.york.ca/support/ontario-works/financial-assistance-and-other-benefits",
        "amount_url": "https://www.york.ca/media/108786/download",
        "eligibility_url": "https://www.york.ca/media/108786/download",
        "apply_url": "https://www.york.ca/york-region/contact-us",
        "contact_url": "https://www.york.ca/york-region/contact-us",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Access York 1-877-464-9675. ⚠ CURRENCY IS THE WEAK LEG AND IT IS WEAK IN A SPECIFIC "
            "WAY: the document is live and first-party, and its CONTENTS are eleven years old. "
            "pypdf metadata: /Author Regional Municipality of York, /Creator Microsoft Word 2010, "
            "/CreationDate 2016-01-19, /ModDate 2016-01-27; its own heading reads 'MCSS VISION CARE "
            "FEE SCHEDULE CODES/RATES (2014)' and its footer 'Ministry of Community and Social "
            "Services Vision Care Fee Schedule 2014' — MCSS being the ministry's pre-2018 name. "
            "So 'currently published' is true of the LINK and false of the DOCUMENT. Reached from "
            "/resource/vision-care-fee-schedule-0 (302). PHONE ITEM: are the 2014 amounts still "
            "what York pays in 2026? Confidence is medium on the amounts, high on the benefit's "
            "existence and its replacement cycle."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_york_breast_pump",
        "name": "Breast Pump Discretionary Benefit (York Region)",
        "short_name": "York Breast Pump Benefit",
        "plain_language_summary": (
            "If you receive Ontario Works or ODSP in York Region, the Region will fund the rental or "
            "purchase of a breast pump when one is needed. Unlike York's dental and funeral help, "
            "this one is only for people already on assistance. A health professional — a doctor, "
            "nurse, lactation consultant, midwife or registered social worker — fills in and faxes "
            "the application, and approval usually comes within two business days. Separately, a "
            "breastmilk collection kit is free to anyone at a York Region Public Health "
            "breastfeeding clinic."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services",
        "program_type": "reimbursement_funding", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "ontario_works_receipt",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim from the application form: 'If you receive Ontario Works (OW) or Ontario "
            "Disability Support Program (ODSP) benefits you may be eligible to receive funding to "
            "rent or purchase a breast pump, if needed.' ⚠ RECIPIENTS ONLY. This is the counter-"
            "example that stops 'York's door is open to non-recipients' being generalised across "
            "the benefit set — it is open for dental and funerals and shut here."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Rental or purchase of a breast pump. No maximum and no purchase-versus-rental rule is "
            "published anywhere — deliberately left empty rather than guessed. A breastmilk "
            "collection kit is free at a York Region Public Health breastfeeding clinic."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "MCCSS Directive 7.7 (discretionary benefits)",
        "overview_url": "https://www.york.ca/support/ontario-works/financial-assistance-and-other-benefits",
        "amount_url": "", "eligibility_url": "https://www.york.ca/media/113011/download?attachment=",
        "apply_url": "https://www.york.ca/media/113011/download?attachment=",
        "contact_url": "https://www.york.ca/york-region/contact-us",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Assessors named on the form: 'Medical Doctor, Nurse (NP, RN, RPN, PHN), International "
            "Board Certified Lactation Consultant, Midwife, Registered Social Worker'. The health "
            "professional faxes the application; approval 'usually in 2 business days'. Access York "
            "1-877-464-9675. CURRENCY: first-party and dated — pypdf /Author Regional Municipality "
            "of York, /Title 'Breast Pump Discretionary Benefit Application', /CreationDate "
            "2023-04-04, document code 23-5062. Thin by design: the cap is unpublished and is on "
            "the phone ledger. STRUCTURAL NOTE worth keeping: MCCSS Directive 7.7 lists 'electric "
            "breast pumps' in the same discretionary bullet list as 'air conditioners for severe "
            "asthmatics' — York implemented one and not the other, which is why the air-conditioner "
            "answer is 'a benefit York could fund and has not', not 'it doesn't exist'."),
        "action_url": "", "appeal_window": "Discretionary — an eligibility decision cannot be appealed to the Social Benefits Tribunal.",
        "retroactive_window": "", "alt_action_urls": "", "funding_period_rules": "",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_york_eehb",
        "name": "Extended Employment Health Benefit on leaving Ontario Works (York Region)",
        "short_name": "York Extended Employment Health Benefit",
        "plain_language_summary": (
            "If you leave Ontario Works in York because you started a job, your health coverage does "
            "not have to stop with it. The drug card continues for six months, and can be extended "
            "another six if ending it would harm someone's health or put the job at risk — but in "
            "that second six months the drug card itself stops and the help becomes payment of your "
            "Trillium Drug Program deductible instead. Tell your caseworker right away when you "
            "start work. One warning, because York's own 2014 handbook gets this wrong: 'dental and "
            "vision are covered for six months' is not accurate for adults. Adult dental and vision "
            "come through DISCRETIONARY benefits, which means a refusal cannot be appealed, while a "
            "refused drug card can be."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services (Ontario Works), under MCCSS Directive 7.3",
        "program_type": "income_support", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "income_and_assets",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Leaving Ontario Works because of employment earnings; asset limits continue to apply. "
            "Not disability-gated. It is disability-RELEVANT because of what it carries past the "
            "earnings cliff: prescription drug coverage, and, through the discretionary side, "
            "medical supplies and devices, ADP co-payments and mobility-device costs. Two extra "
            "streams in the same directive: 'If a recipient of EEHB is terminated from employment "
            "they may continue to receive this benefit for up to six months', and 'Extended health "
            "benefits may be provided to recipients awaiting ODSP determination... can only receive "
            "prescription drug coverage.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Six months of the mandatory extended health benefit list, which opens with "
            "'prescription drug coverage'. A second six months may follow where the Administrator "
            "is satisfied that not providing it 'may be harmful to the health of a member of the "
            "benefit unit / may jeopardize the employment... / the benefits are not provided under "
            "an employer health plan'. ⚠ 'During the second six-month period, recipients are no "
            "longer eligible for drug coverage' — help is then 'limited to assisting with the "
            "quarterly deductible costs of the Trillium Drug Program'. So the horizon is twelve "
            "months and the drug help changes shape at month seven."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "O. Reg. 134/98; MCCSS Directive 7.3 (Extended health benefits)",
        "overview_url": "https://www.york.ca/support/ontario-works/moving-towards-employment",
        "amount_url": "", "eligibility_url": "https://www.york.ca/support/ontario-works/moving-towards-employment",
        "apply_url": "https://www.york.ca/york-region/contact-us",
        "contact_url": "https://www.york.ca/york-region/contact-us",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Route, verbatim from York: 'Contact your case worker right away to let them know you "
            "have started a new job.' Access York 1-877-464-9675, TTY 711. ⚠ THE HANDBOOK SENTENCE "
            "THAT DOES NOT SURVIVE: York's Job Search Handbook (page 19) says you may keep 'a drug "
            "card, dental and vision care' for six months. Tested item by item against Directive "
            "7.3 (Updated 2026-04-14): 'up to six months' SURVIVES; 'a drug card' SURVIVES; 'only "
            "if your employer is not offering them' SURVIVES and is benefit-by-benefit, not "
            "all-or-nothing ('if a recipient is only eligible for dental coverage through their "
            "employer plan, they would be eligible for all benefits under the EEHB except for "
            "dental coverage'); 'dental and vision care' DOES NOT — the mandatory list reads 'vision "
            "care for dependent children' and 'dental care for children aged 17 years and under "
            "whose families are residing in a First Nation community', and adult dental/vision reach "
            "the EEHB only as health-related DISCRETIONARY benefits. Why that matters more than a "
            "dead benefit would: under York's own published rule, 'You cannot appeal an eligibility "
            "decision for a benefit that is discretionary' — a refused drug card goes to the Social "
            "Benefits Tribunal and a refused adult dental claim goes nowhere. ⚠ The handbook that "
            "carries this sentence is from 2014 (/CreationDate 2014-01-27) and is linked today from "
            "a live York page; it also still offers the Full-Time Employment Benefit, which ended "
            "2025-03-01. Test every handbook fact separately. Currency here rests on Directive 7.3, "
            "not on the handbook. RELATED: the provincial open-ended Extended Health Benefit (high "
            "drug costs, triggered by CPP/OAS/EI income) is NOT carried yet — it is a provincial "
            "row, not a York one."),
        "action_url": "", "appeal_window": "Mandatory items appealable (30-day internal review, then the Social Benefits Tribunal); discretionary items are not.",
        "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Six months from leaving OW for employment, extendable by a further six at the Administrator's discretion; drug coverage stops after month six.",
        "program_mechanics": "",
    },
    # ───────────── GRID CELL 2: public_health_dental — the clinic half ─────────────
    {
        "program_id": "prog_york_public_health_dental_clinics",
        "name": "York Region Public Health dental clinics (children 0-17)",
        "short_name": "York Public Health Dental Clinics",
        "plain_language_summary": (
            "York Region runs its own dental clinics for children 17 and under whose families find "
            "the cost of a dentist hard to manage. Screening is free; treatment can be free through "
            "Healthy Smiles Ontario, and a child on ACSD or in an ODSP household is enrolled in "
            "Healthy Smiles automatically. Call 1-877-464-9675 ext. 74388 to book. There are five "
            "clinics — Markham, Newmarket, Richmond Hill, Sutton and Vaughan — but the Region's own "
            "web page lists only four and leaves Sutton off, so if you are in Georgina or the north "
            "end, call before you drive. This is for children only; adults 18-64 use a different "
            "thing entirely (see the Ontario Works Adult Dental Program), and sending an adult to a "
            "clinic address sends them to a door that does not open for them."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services (Public Health), Dental Program",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "17", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "income",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Catchment is residency plus affordability, not residency alone: 'children from families "
            "in York Region who find the cost of dental services difficult to pay'. Gate, verbatim "
            "from the clinics page: 'They are 17 years of age or younger' and 'The cost of dental "
            "services is difficult to pay'. THE DISABILITY HOOK IS NOT THE CLINIC GATE — it is "
            "automatic enrolment in Healthy Smiles Ontario for children whose family receives ACSD "
            "or ODSP. Also published: 'Parental consent and a medical history are needed. Youth who "
            "come to a dental clinic without a parent have to complete a medical history and may be "
            "able to consent for themselves.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Screening at a Region clinic; treatment at no cost through Healthy Smiles Ontario for "
            "children 17 and under who meet the financial criteria."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.york.ca/health/dental/dental-care-clinics-children",
        "amount_url": "", "eligibility_url": "https://www.york.ca/health/dental/dental-care-clinics-children",
        "apply_url": "https://www.york.ca/health/dental/dental-care-clinics-children",
        "contact_url": "https://www.york.ca/health/dental/dental-care-clinics-children",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Book: 1-877-464-9675 ext. 74388, Mon-Fri 8:30-4:30. Health Connection 1-800-361-5653, "
            "TTY 1-866-512-6228. ⭐ THE FIVE-VERSUS-FOUR PROBLEM, carried as a fact rather than as a "
            "reason to withhold the row: York Region Public Health's own children's fact sheet "
            "26-PH2-060, 'ORAL HEALTH FOR BABIES AND CHILDREN' (/CreationDate 2026-04-15, /ModDate "
            "2026-05-12, york.ca/media/97741/download), states 'Clinic locations include Markham, "
            "Newmarket, Richmond Hill, Sutton and Vaughan.' The live clinics page says 'one of our "
            "five dental clinics' in prose and lists FOUR in its Locations block — Newmarket 17150 "
            "Yonge Street, Richmond Hill 50 High Tech Road, Markham 4261 Highway 7 East, Vaughan "
            "9060 Jane Street. Sutton (20849 Dalton Rd) appears nowhere on the page, and its postal "
            "code is published two different ways across the Region's estate, so no postal code is "
            "stored here. The count is right and the web estate is wrong; a family checking the page "
            "will not find the clinic nearest northern York. Sutton's days and hours are a phone "
            "confirm, not an open question. ⚠ /health/dental/preventive-dental-clinics 301s to the "
            "stored URL — they are one page, which is why two sweeps 'found two'. ⚠ METHOD NOTE "
            "GOVERNING EVERY york.ca CURRENCY CLAIM: york.ca returns Last-Modified: <now> on every "
            "HTML page — the header is the fetch time, not the edit time. York currency has to come "
            "from the /media/ PDFs, whose /CreationDate and /ModDate are real. ⚠ DO NOT MERGE WITH "
            "prog_york_ow_adult_dental: these are two different shapes of answer — a clinic network "
            "for children, and a benefit paid to private dentists for adults."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ───────────── GRID CELL 3: residential_care_subsidy ─────────────
    {
        "program_id": "prog_york_housing_with_supports",
        "name": "Housing with Supports (York Region)",
        "short_name": "York Housing with Supports",
        "plain_language_summary": (
            "Housing with Supports is York Region's subsidised room-and-board housing for adults who "
            "need help with daily living — meals, laundry, medication reminders and supervision in a "
            "small privately-run home. As listed on 2026-08-20 there are 21 homes, and where they "
            "are is the first thing to know: Aurora has one, East Gwillimbury seven, Georgina six "
            "and Newmarket seven, and there are NONE in Markham, Vaughan, Richmond Hill, King or "
            "Whitchurch-Stouffville. A family in Markham is looking at a placement 40 to 60 km from "
            "home. Two more things the Region's page does not tell you: CMHA, which runs the "
            "mental-health homes, says they cannot support wheelchairs; and there are three "
            "different published ways in. Call the home you are interested in first and ask which "
            "route it takes."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services (Housing Services), delivered by privately operated homes",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "income_and_assets",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "The public page says only 'Require financial help*' with the footnote 'This will be "
            "assessed by York Region staff'. What that footnote MEANS is in the Region's 51-page "
            "standards document, and exists nowhere public — verbatim: applicants must 'Be at least "
            "18 years of age - Require supervision in activities of daily living - Not be eligible "
            "for long-term care - Not have assets valued at greater than TEN THOUSAND DOLLARS "
            "($10,000.00) or exceed allowable asset limits under the Ontario Works Act or the "
            "Ontario Disability Support Program Act... - Not have an income that is greater than the "
            "amount determined in accordance with the following formula: Per Diem Rate x Number of "
            "Days in Month + Personal Allowance'; and either 'Have a physical, and/or developmental "
            "disability, and/or mental health diagnosis, documented by a medical doctor using the "
            "Medical Report (Appendix B-10)' or 'Be a frail and/or elderly person'. ⚠ THE $10,000 IS "
            "DATED, NOT CURRENT: it is the Region's 2021-22 standards figure (document served "
            "/CreationDate 2022-07-05, appendix forms EDOCS#9024697, December 2021). A family with "
            "$10,001 in savings is ineligible and nothing public says so. ⛔ NEVER SHIP A PER-DIEM "
            "OR PERSONAL-ALLOWANCE FIGURE — neither is published anywhere, and the income test is "
            "defined in terms of both."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "A subsidised room-and-board placement in one of the listed homes; the resident "
            "contributes from income and keeps a personal allowance. Neither the per diem the Region "
            "pays nor the personal allowance is published — both are on the phone ledger, and the "
            "income test cannot be worked out without them."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.york.ca/support/housing/housing-supports",
        "amount_url": "", "eligibility_url": "https://www.york.ca/media/107186/download?attachment=",
        "apply_url": "https://www.york.ca/support/housing/housing-supports",
        "contact_url": "https://www.york.ca/support/housing/housing-supports",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "21 HOMES AS LISTED 2026-08-20, counted mechanically off the Region's own Locations "
            "block (21 'Telephone:' occurrences, 21 name blocks). The Region publishes a LIST and no "
            "number, so the count is derived and can move without notice; a dossier said 22 and a "
            "sweep said 24, and both were transcription artefacts. By municipality: AURORA (1) "
            "Cobblestone Lodge Retirement Home. EAST GWILLIMBURY (7) Cedar Lane Residential, Country "
            "Living Retirement, MacDonald House Seniors, The Newmarket Residence, Queenview "
            "Residential, Valley View Rest Home, Westwood Manor. GEORGINA (6) Fairpark Manor, Halsey "
            "Lodge, Hilltop Manor, Pipe and Slipper, Sunnybrook Residential Care, Victoria House. "
            "NEWMARKET (7) Botsford Place, Brigitta's Residential, Brookside Lodge, Heritage Lodge "
            "York Region, Hillcrest Residential, Parkview Manor, Prospect House. ⭐ THE INTAKE "
            "CONTRADICTION IS STATED, NOT RESOLVED — three doors are published and no single source "
            "names all three: york.ca says 'Contact the home you are interested in and make an "
            "appointment to visit... When you choose a home, the home staff will contact York Region "
            "and set up an appointment for you'; Heritage Lodge's operator record says apply via "
            "'Community Homes for Opportunity (CHO) either calling 905-686-0159... or directly to "
            "home'; Halsey Lodge's names neither and says 'Hospitals and agencies'. The honest "
            "answer: call the home first and ask which route it takes; if it says CHO, call CHO. "
            "⛔ THE ACCESSIBILITY SENTENCE THAT DECIDES A PLACEMENT, from CMHA York Region and South "
            "Simcoe's Community Homes for Opportunity page and NOWHERE on york.ca, verbatim: "
            "'Ambulate independently; homes are not fully accessible and cannot support "
            "wheelchairs. Use of walkers will be assessed on a case-by-case basis' — alongside 'We "
            "ARE accepting referrals at this time.' Carry both. Access York 1-877-464-9675. "
            "Standards document: curl with a browser UA + pypdf (200, 51 pp); its /Title is a blank "
            "template string, so do not read a title off it. York's analogue of Toronto's "
            "prog_toronto_habitat_subsidy; Halton has no equivalent under this name."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ───────────── RESPITE / DAY SUPPORT / BEDS ─────────────
    {
        "program_id": "prog_york_short_stay_respite",
        "name": "Short Stay (Respite) beds in York Region long-term care homes",
        "short_name": "York Short Stay Respite Beds",
        "plain_language_summary": (
            "York Region's long-term care homes keep short-stay beds so that a person with a "
            "disability or an older adult can stay for a while when their regular caregiver is away "
            "or needs a rest. It costs $45.31 a day. You cannot book it directly — the referral goes "
            "through Ontario Health atHome at 1-888-470-2222 — and the Region says to book well "
            "ahead for the holiday season, when the beds go first. If the person you care for is on "
            "a long-stay bed and pays a reduced daily rate, note that the reduction has to be "
            "re-applied for every year from July 1; the home hands you the form."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services (Long-Term Care), with Ontario Health atHome as the referral route",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'Short stay beds are available for seniors and adults with disabilities to "
            "use while their regular caregivers are on vacation or need a rest.' Disability is named "
            "in the gate itself. ⚠ NOT SELF-REFERRAL — access is through Ontario Health atHome."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "$45.31 per day for a short-stay (respite) bed. For comparison on the same rate table: "
            "long-stay basic accommodation is $70.00/day ($2,129.17/month) since July 1, 2026. "
            "Source: a Ministry of Long-Term Care accommodation bulletin, SPRING 2026, republished "
            "by the Region (/CreationDate 2026-05-26, /ModDate 2026-06-09)."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "Fixing Long-Term Care Act, 2021",
        "overview_url": "https://www.york.ca/health/seniors-services/long-term-care-homes",
        "amount_url": "https://www.york.ca/media/130556/download?attachment=",
        "eligibility_url": "https://www.york.ca/health/seniors-services/long-term-care-homes",
        "apply_url": "https://www.york.ca/health/seniors-services/long-term-care-homes",
        "contact_url": "https://www.york.ca/health/seniors-services/long-term-care-homes",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Referral: Ontario Health atHome 1-888-470-2222; the homes' own line is 1-866-967-5582. "
            "Verbatim timing warning: 'if you wish to use these services during the peak holiday "
            "season you are encouraged to book well in advance'. ⭐ THE PRICE WAS RECORDED AS "
            "UNPUBLISHED AND IS PUBLISHED, one click away on the same page's 'Rates for Long Term "
            "Care' button: 'Short-Stay Resident (Respite Bed) $45.31'. Write it in the present "
            "tense — July 1, 2026 is in the past, so the bulletin's own future tense would be wrong "
            "today. ⭐ THE LTC RATE REDUCTION, from the same bulletin and surfaced by no sweep: 'If "
            "you are currently paying less than $68.56 per day because you are receiving a reduction "
            "in the basic co-payment, known as a Rate Reduction, then you should reapply... All "
            "residents receiving a rate reduction should re-apply... for the 2026-27 cycle, "
            "beginning on July 1, 2026. Staff at your LTC home will provide you with the application "
            "form', contact LTC.RateReduction@ontario.ca. A means-tested co-payment cut with an "
            "annual re-application is exactly what families lose by forgetting. Compare "
            "prog_york_convalescent_care on the same page: free, and capped at 90 days."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_york_convalescent_care",
        "name": "Convalescent Care Program (York Region long-term care homes)",
        "short_name": "York Convalescent Care",
        "plain_language_summary": (
            "If someone is recovering from an accident, a surgery or an illness and cannot yet "
            "manage at home, York Region's long-term care homes offer convalescent care — up to 90 "
            "days, at no cost. This is the answer nobody offers a family at hospital discharge, and "
            "it is worth asking for by name. Call 310-2222 (no area code needed). Extras like a "
            "telephone are billed separately."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services (Long-Term Care), with Ontario Health atHome as the referral route",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'This service is available to York Region residents while they recover from "
            "an accident or illness. Residents are entitled to a maximum of 90 days of convalescent "
            "care.' No disability gate at all — it is a discharge-crisis answer, and for a newly "
            "disabled adult it is often the only bridge between hospital and home."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Free, verbatim: 'This service is provided at no cost. Costs such as a telephone are "
            "extra.' Maximum 90 days. The contrast with the short-stay respite bed on the same page "
            "is the useful fact: respite costs $45.31/day and is not capped at 90 days; convalescent "
            "care is free and is."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "Fixing Long-Term Care Act, 2021",
        "overview_url": "https://www.york.ca/health/seniors-services/long-term-care-homes",
        "amount_url": "", "eligibility_url": "https://www.york.ca/health/seniors-services/long-term-care-homes",
        "apply_url": "https://www.york.ca/health/seniors-services/long-term-care-homes",
        "contact_url": "https://www.york.ca/health/seniors-services/long-term-care-homes",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "310-2222 (no area code required); the homes' line is 1-866-967-5582. Same page family "
            "as prog_york_short_stay_respite, and the two should be answered together: one page, two "
            "beds, opposite economics. ⚠ york.ca HTML cannot supply a currency date (Last-Modified "
            "is the fetch time); currency here rests on the Ministry of Long-Term Care accommodation "
            "bulletin linked from the same page, /CreationDate 2026-05-26."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_york_adult_day_programs",
        "name": "York Region Adult Day Programs (ABI, Aphasia, The Club)",
        "short_name": "York Adult Day Programs",
        "plain_language_summary": (
            "York Region runs three adult day programs of its own, and all three name our population "
            "directly: one for adults living with the effects of an acquired brain injury, one for "
            "adults living with aphasia or a related communication disorder, and one — The Club — "
            "for adults with significant cognitive impairment and physical disability. They are a "
            "real day of structured support, and for a caregiver they are a real day. Two things to "
            "know before you get your hopes up. There are only two sites, in Vaughan and Keswick, "
            "with nothing in Markham, Richmond Hill, Newmarket or Aurora. And you cannot refer "
            "yourself: the referral comes through Ontario Health atHome at 1-888-470-2222."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services (Seniors Services), referral through Ontario Health atHome",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "18", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|mental_health|any",
        "diagnosis_gate_notes": (
            "Three streams, verbatim: ABI Program — 'For adults 18 years and older, living with the "
            "effects of an acquired brain injury'; Aphasia Program — 'For adults 18 years and older "
            "living with aphasia or related communication disorders'; The Club — 'adults over the "
            "age of 18 who live with enhanced cognitive impairments and physical disabilities'. ⚠ "
            "THE EXCLUSIONS ARE THE REAL ELIGIBILITY, verbatim: 'Individuals are not eligible if "
            "they require the following: Two-person transfers - Extensive assistance with personal "
            "care (e.g., changing incontinence products, personal cleansing during toileting, "
            "consistent one-on-one support requirements, assistance with eating etc.) - Management "
            "of severe disinhibited behaviours or disruptive agitation - Management of any "
            "behaviours that are threatening to other clients or staff', plus 'The use of restraints "
            "and isolation are not allowed within the Adult Day Programs.' A family whose relative "
            "needs a two-person transfer or incontinence care will be refused, and should know that "
            "before the assessment."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Verbatim: 'Each program has a daily fee for service. Subsidies are available for "
            "qualified participants upon intake.' No figure and no subsidy criteria are published "
            "anywhere — the fee is on the phone ledger and is deliberately not guessed here."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.york.ca/health/seniors-services/adult-day-programs",
        "amount_url": "", "eligibility_url": "https://www.york.ca/health/seniors-services/adult-day-programs",
        "apply_url": "https://www.york.ca/health/seniors-services/adult-day-programs",
        "contact_url": "https://www.york.ca/health/seniors-services/adult-day-programs",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Two sites only: Maple Health Centre, 10424 Keele Street, Vaughan; and 43 The Queensway "
            "North, Keswick (Georgina). Nothing in Markham, Richmond Hill, Newmarket or Aurora — the "
            "geography is part of the answer. Program contact Christina Burns, 1-877-464-9675 ext. "
            "76079; referrals ONLY via Ontario Health atHome 1-888-470-2222 (see loc_oh_athome_york). "
            "CURRENCY: first-party dated — the Region's own brochure, /ModDate 2025-07-08 "
            "(york.ca/media/103871/download?attachment=). ⭐ Acquired brain injury and aphasia have "
            "almost no other York content in Layer 1; York-Simcoe Brain Injury Services (Mackenzie "
            "Health, 16+, 905-773-3038 / 1-800-362-7793, referral form not self-referral) is the "
            "clinical sibling and is not yet carried."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ───────────── ATTENDANT SERVICES — the delivery layer under the ASAC door ─────────────
    {
        "program_id": "prog_mod_attendant_outreach_york",
        "name": "Attendant Outreach Services — March of Dimes Canada (York Region and South Simcoe)",
        "short_name": "MoD Attendant Outreach (York)",
        "plain_language_summary": (
            "This is the attendant service that lets someone stay in their own home. March of Dimes "
            "Canada sends attendants to you, anywhere in York Region, for help with the physical "
            "tasks of daily living — free, for adults 16 and over with a permanent physical "
            "disability. The number that decides whether it is enough: a maximum of 90 hours a "
            "month, about three hours a day, and every visit must be booked in advance between 6am "
            "and midnight. There is no on-call. If someone needs 24-hour care, that exists too, but "
            "only by moving into one of the specific buildings where March of Dimes staffs the "
            "service — which is a completely different decision. You apply through one application "
            "for both: the Attendant Service Application Centre at CILT."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "March of Dimes Canada; intake through the Attendant Service Application Centre (ASAC) at the Centre for Independent Living in Toronto",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "16", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability",
        "diagnosis_gate_notes": (
            "Verbatim: 'Adults 16 years and older living with a permanent physical disability.' The "
            "ASAC gate applies on top and is the one that adjudicates: 16+, permanent physical "
            "disability, able to direct their own services, valid OHIP card. ⛔ NOT FOR RESPITE AND "
            "NOT FOR SUPERVISION — the 2026 ASAC guide excludes, verbatim, 'Professional Services "
            "such as nursing care, physiotherapy, occupational therapy, physician services; respite "
            "care; short term temporary services; supervision; care or taking responsibility for the "
            "person with a disability.' An adult whose disability is only developmental is not "
            "served by this stream."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Free. ⭐ THE CAP THAT DECIDES THE ANSWER, verbatim from the ASAC Application Guide "
            "'Revised: 2026 06': 'The monthly maximum number of Attendant Outreach Service hours "
            "available is 90 (Approximately 3 hours daily).' Pre-scheduled visits only, 6am to "
            "midnight; the service 'cannot provide service on an on-call basis'. The cap is new in "
            "the 2026 edition of the guide."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://cilt.ca/programs-and-services/asac/asac-application-and-guide/",
        "amount_url": "", "eligibility_url": "https://cilt.ca/programs-and-services/asac/asac-application-and-guide/",
        "apply_url": "https://cilt.ca/programs-and-services/asac/asac-application-and-guide/",
        "contact_url": "https://cilt.ca/programs-and-services/asac/asac-application-and-guide/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "⭐ OUTREACH VERSUS THE BUILDINGS IS THE WHOLE ANSWER AND IT IS ROUTINELY FLATTENED. "
            "Outreach: you keep your own housing anywhere in York, capped at ~3 hrs/day, no on-call. "
            "The building programmes give 'pre-scheduled and on-call 24-hour' care but ONLY if the "
            "person moves into that specific building. Those York sites, from the 2026 ASAC guide: "
            "25 Marshall Street, Richmond Hill - 65 Founders Way - 919 Clark Avenue West (the Lou "
            "Fruitman Reena Residence, Vaughan) - 49 Lebovic Campus Drive, Vaughan (Congregate Care) "
            "- plus Participation House Markham's four assisted-living buildings "
            "(loc_participation_house_markham). ⛔ MARCH OF DIMES IS NOT THE LANDLORD AT ANY OF "
            "THEM: its own Non-Profit Housing Corporation portfolio names no York site. Being "
            "accepted for the attendant service does NOT come with a rent subsidy — see "
            "int_york_attendant_service_is_not_a_rent_subsidy. CONTACT: March of Dimes Canada, 13311 "
            "Yonge Street, Suite 203, Richmond Hill, 905-773-7758; second site 351 Crowder Blvd, "
            "Suite 414, Newmarket; Community Services Navigator Lyndsy Moffitt ext. 6216, "
            "lmoffitt@marchofdimes.ca. ⚠ THE TOLL-FREE NUMBER IS IN CONFLICT INSIDE THE CURRENT "
            "GUIDE ITSELF — 1-800-537-0315 in the Attendant Outreach and Vaughan blocks, "
            "1-800-567-0315 in the York Region Program block, with 567 used throughout the 2021 "
            "guide and on marchofdimes.ca. It is not a registry typo. Dial the Richmond Hill number "
            "or try both; neither is published here as the number. CURRENCY: the guide is "
            "first-party and dated 2026-06; the service record corroborating catchment and fee is a "
            "directory record last updated 2026-05-19, used for existence and catchment only — hence "
            "medium. ⚠ FETCHABILITY: cilt.ca sits behind Cloudflare and refuses curl, WebFetch and "
            "r.jina.ai (a 403 today where a sweep measured a 200 of 482 bytes yesterday — treat "
            "either as blocked, never as dead); an ordinary browser clears it. Store the PAGE, never "
            "the version-stamped PDF. ⛔ Never store the retired Central LHIN URL the 2021 guide "
            "used."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ───────────── EMPLOYMENT TRANSITION ─────────────
    {
        "program_id": "prog_york_project_search",
        "name": "Project SEARCH — York Region",
        "short_name": "Project SEARCH (York)",
        "plain_language_summary": (
            "Project SEARCH is a one-year transition-to-work programme for young adults with "
            "intellectual and developmental disabilities, run in York Region as a partnership "
            "between the York Region District School Board, the YMCA and March of Dimes Canada. The "
            "year is spent on site at the Markham YMCA in three internship rotations, with a YRDSB "
            "job coach on site and career coaching from March of Dimes. Be warned that the board "
            "publishes no admission criteria, no age band and no application route anywhere — and "
            "the programme is not mentioned on the board's own special-education or transitions "
            "pages at all. Ask your school's Special Education department or Work Experience "
            "Transition Coordinator directly."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region District School Board, with the YMCA of Greater Toronto and March of Dimes Canada",
        "program_type": "education", "acquisition_model": "discretionary_allocation",
        "age_min": "", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "intellectual_disability|developmental_disability",
        "diagnosis_gate_notes": (
            "⚠ THIS IS A PURPOSE STATEMENT, NOT AN ELIGIBILITY GATE, and the difference matters. "
            "YRDSB's own words: 'a one-year transition-to-work program designed to provide young "
            "adults with intellectual and developmental disabilities the skills and experience "
            "necessary to achieve employment.' Searching both YRDSB pages for 'eligib' returns zero "
            "hits. NO ADMISSION CRITERIA, NO AGE BAND AND NO APPLICATION ROUTE ARE PUBLISHED by "
            "YRDSB, March of Dimes Canada, the YMCA or projectsearch.us. Ask the school's Special "
            "Education department or the Work Experience Transition Coordinator. ⛔ Halton's row "
            "(prog_halton_project_search) carries an 18-21 band sourced from HCDSB's own FAQ — do "
            "NOT copy it into York; mirror the sibling's SHAPE, never its VALUES."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "A school-year placement: three internship rotations at the host site, on-site YRDSB job "
            "coaching and March of Dimes career coaching. No fee is published."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www2.yrdsb.ca/project-search",
        "amount_url": "", "eligibility_url": "https://www2.yrdsb.ca/project-search",
        "apply_url": "https://www2.yrdsb.ca/project-search",
        "contact_url": "https://www2.yrdsb.ca/project-search",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Host site, in the board's own words: 'the YMCA of Greater Toronto's Markham YMCA'. "
            "(A store-locator record gives Markham Family YMCA, 101 YMCA Blvd, Unionville L6G 0A1 — "
            "compatible, since Unionville is in Markham, but the board says 'Markham YMCA'.) "
            "Partnership, verbatim: 'This program is a collaborative partnership between the YRDSB, "
            "YMCA, and March of Dimes.' ⚠ Do not quote 'competitive, integrated employment' — that "
            "is Project SEARCH's international boilerplate and does not appear on YRDSB's page. "
            "CONTACT: Special.Ed@yrdsb.ca, 905-727-0022 ext. 3235 — board level; there is no "
            "programme-level contact. ⭐ A REAL NAVIGATION GAP, verified by grepping five YRDSB "
            "special-education pages (~76,000 characters): 'Project SEARCH' appears ZERO times in "
            "the Special Education tree, the Transitions Hub, the Work Experience Program page or "
            "either Special Education Plan page, and the Special Education left-nav does not list "
            "it. The board runs the programme and its published family pathway does not mention it, "
            "which is exactly why 'no published application route' has to be said out loud. There is "
            "exactly ONE Project SEARCH site in York Region. CURRENCY: first-party dated board news "
            "plus a © 2026 board page. ⚠ The board site's chrome carries a link to yorkworks.ca, a "
            "dead employment service that still returns 200 with the placeholder phone "
            "1-888-888-8888 — never follow it into our data. RELATED YRDSB rungs, not yet carried: "
            "the Work Experience Program (ages 15-21, the entry rung) and PEAK (referral by teachers "
            "by November 15, three sites)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ───────────── POLICE REGISTRATION SERVICES ─────────────
    {
        "program_id": "prog_yrp_vulnerable_person_registry",
        "name": "Vulnerable Person Registry (York Regional Police)",
        "short_name": "YRP Vulnerable Person Registry",
        "plain_language_summary": (
            "A voluntary registry with York Regional Police for someone whose disability or medical "
            "condition affects how they behave, move or communicate — so that if police are ever "
            "involved, the officers arrive already knowing. You do not have to live in York to "
            "register: the registry covers anyone who works, goes to school or regularly spends time "
            "in the region. Two practical things: you need an up-to-date JPEG photo to finish the "
            "form, and registration expires — every year on the birthday for someone under 16, every "
            "two years for 16 and over. A lapsed registration fails silently, so diarise it. "
            "In Vaughan there is a second, separate registry run by the fire service, and "
            "registering with one does not register you with the other."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Regional Police",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim: 'A vulnerable person may include someone with a cognitive, developmental or "
            "physical disability, or a medical condition that affects their behaviour, mobility or "
            "communication.' CATCHMENT IS WIDER THAN RESIDENCY, in the page's own words (subject-verb "
            "slip and all): the person must 'reside, attends school, works or otherwise regularly "
            "visits York Region' — a shape a municipality list cannot express."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "⛔ NO FEE OR COST IS STATED ANYWHERE ON THE PAGE — checked specifically. Halton's "
            "equivalent is free; do NOT infer that York's is. One-line phone confirm."),
        "application_lifecycle": "periodic", "renewal_interval_years": "2",
        "legislation_reference": "",
        "overview_url": "https://www.yrp.ca/reports-and-services/registration-services/vulnerable-person-registry",
        "amount_url": "", "eligibility_url": "https://www.yrp.ca/reports-and-services/registration-services/vulnerable-person-registry",
        "apply_url": "https://www.yrp.ca/reports-and-services/registration-services/vulnerable-person-registry",
        "contact_url": "https://www.yrp.ca/reports-and-services/registration-services/vulnerable-person-registry",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "1-866-876-5423 ext. 6877, vpr@yrp.ca. RENEWAL, published: under 16 renew ANNUALLY on "
            "the birthdate; 16 and over every TWO years on the birthdate. The application requires "
            "an up-to-date JPEG photo — a small fact that stops a family part-way through the form. "
            "⚠ THE OLD PATH yrp.ca/en/community/vulnerable-person-registry.asp still circulates and "
            "Vaughan's own fire page links it; store the new path only. ⭐ THE VAUGHAN "
            "DOUBLE-REGISTRATION FACT, which exists nowhere else in our data: Vaughan Fire and "
            "Rescue Service runs its OWN Vulnerable Persons Registry, and the City's page says "
            "'Please note: the City's registry is separate from York Regional Police's registry' — "
            "so a Vaughan family must register TWICE for full coverage, and nothing on either side "
            "tells them so. The City also says to 'update this information annually as the list is "
            "retained for a period of one year from the date received', so an unrenewed Vaughan "
            "entry silently disappears. Route: Service Vaughan 905-832-2281 (vaughan.ca is "
            "browser-lane-only as of 2026-08-20, so no City URL is stored). Richmond Hill's fire "
            "service has no registry; the other seven municipalities have none either — but every "
            "York family has this regional one, which is why 'seven of nine have nothing' would be "
            "the wrong answer. CROSS-AREA: Halton's registry (prog_hrps_vulnerable_person_registry) "
            "expires every year for everyone; York's clock is age-differentiated. RELATED: York "
            "Region Paramedic Services distributes a free Personal Medical Information Kit (Access "
            "York 1-877-464-9675; pickup at 17150 Yonge Street or 50 High Tech Road, Richmond Hill; "
            "supplies may be limited) — the File-of-Life shape, run at the regional tier."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Registration expires on the registrant's birthdate — annually under 16, every two years at 16+. Renewal is the family's responsibility.",
        "program_mechanics": "",
    },
    {
        "program_id": "prog_yrp_project_lifesaver",
        "name": "Project Lifesaver (York Regional Police)",
        "short_name": "YRP Project Lifesaver",
        "plain_language_summary": (
            "Project Lifesaver is the radio-tracking bracelet programme, and York Regional Police "
            "runs it. It is for someone living with a cognitive, physical, intellectual or "
            "developmental disability — or another condition — that puts them at increased risk of "
            "wandering. Unlike the police vulnerable person registry, this one requires you to live "
            "in York Region. Before you apply, understand what it asks of you as a caregiver: the "
            "person must wear the device at all times, you are responsible for keeping it working "
            "including regular battery changes, you must test it regularly, and you must call police "
            "immediately if it goes missing or stops working. York publishes no fee; a directory "
            "record says only 'set fees', so ask what the equipment and batteries cost before you "
            "commit."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Regional Police",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Verbatim gate: 'Be living with a cognitive, physical, intellectual or developmental "
            "disability, or other condition which may place them at an increased risk of "
            "wandering.' Catchment, verbatim: 'Reside in York Region' — NARROWER than the same "
            "police service's Vulnerable Person Registry, which admits work, school and regular "
            "visits. Do not flatten the two into one 'YRP' answer. Three further gates, verbatim: "
            "'Be monitored by a caregiver' - 'Not be involved in unescorted activities that would "
            "increase the risk of wandering' - 'Not operate a motor vehicle.'"),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "⛔ NO FEE IS PUBLISHED. York Regional Police's page states none; a directory record says "
            "'set fees' with no amount. The recurring cost of batteries is what a family actually "
            "has to sustain, and it is unpublished. Do not import another operator's figures."),
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.yrp.ca/reports-and-services/registration-services/project-lifesaver",
        "amount_url": "", "eligibility_url": "https://www.yrp.ca/reports-and-services/registration-services/project-lifesaver",
        "apply_url": "https://event.yrp.ca/PLS/authorizationform",
        "contact_url": "https://www.yrp.ca/reports-and-services/registration-services/project-lifesaver",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "1-866-876-5423 ext. 6668, projectlifesaver@yrp.ca, TTY 1-800-668-0398. Live "
            "authorization form at event.yrp.ca/PLS/authorizationform; © 2026 footer. ⭐ THE "
            "CAREGIVER OBLIGATIONS ARE THE PART THAT DECIDES WHETHER A FAMILY CAN SUSTAIN IT, "
            "verbatim: 'Wear the equipment at all times and not remove the device' - 'Keeping the "
            "equipment in good working order, including regular battery changes' - 'Testing the "
            "equipment regularly to make sure it's working properly' - 'Contacting York Regional "
            "Police right away if the equipment is missing, not worn or not working.' ⛔ CROSS-AREA "
            "CORRECTION SHIPPED IN THE SAME COMMIT AS THIS ROW: the carried Halton registry row's "
            "'Project Lifesaver... is VERIFIED ABSENT' sentence was true about Halton and reads as a "
            "statement about the programme; it is now scoped to Halton delivery "
            "(prog_hrps_vulnerable_person_registry). Project Lifesaver also operates in Caledon and "
            "Dufferin County through Caledon Meals on Wheels with the OPP — a different operator "
            "with a different catchment and its own fees, which are NOT York's and must never be "
            "imported here. That Caledon programme is a Peel lead, not carried."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ───────────── MUNICIPAL SNOW / WINDROW — one row, nine towns, four shapes ─────────────
    {
        "program_id": "prog_york_windrow_snow_clearing",
        "name": "Snow windrow clearing and snow-removal assistance — York Region's nine municipalities",
        "short_name": "York windrow / snow assistance",
        "plain_language_summary": (
            "Every one of York's nine towns and cities does something about the ridge of snow the "
            "plough leaves across your driveway — but they do four different things, so what to do "
            "depends entirely on where you live. In Vaughan every driveway is cleared automatically "
            "and free, and there is nothing to apply for. In Richmond Hill it is automatic too, "
            "unless you opt out by November 15. In Aurora, Georgina, King, Markham, Newmarket and "
            "Whitchurch-Stouffville you have to apply and qualify. In East Gwillimbury the town "
            "clears nothing — it gives you $150 back after you hire and pay someone yourself. The "
            "gate most families are caught by is not about the disabled person at all: in several "
            "towns EVERY adult in the household has to be unable to shovel, so a disabled parent "
            "living with a healthy teenager does not qualify. Application windows are short, they do "
            "not overlap, and most open in late summer or early fall."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "city",
        "administering_body": "Each of York Region's nine lower-tier municipalities separately (there is no regional programme)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "physical_disability|any",
        "diagnosis_gate_notes": (
            "⚠ WHOLE-HOUSEHOLD GATES — each town's own sentence, because paraphrase loses the "
            "answer. GEORGINA: 'Households are eligible if each person over the age of 12 meets one "
            "of the following requirements: 65 years of age or older, or Under 65 years of age and "
            "have a formal doctor's note or Functional Abilities Form (FAF) identifying they are "
            "unable to shovel snow. Applicants must reapply every year to receive the service.' "
            "WHITCHURCH-STOUFFVILLE: 'The Town provides a windrow snow clearing service to seniors "
            "and physically challenged residents where there is no able-bodied person living in the "
            "household at no cost.' MARKHAM: 'To qualify for this program, all individual(s) "
            "residing in the household must be 60 years or older (proof of age is required)' and "
            "'If any members of the household are between the ages of 12 years and 60 years, a "
            "current and valid doctor's certificate confirming they are physically unable to clear "
            "snow must be provided' — Markham's floor is 60, the only York town using 60, and its "
            "disability route covers ages 12-60. AURORA: 'If you are under 65 years of age and all "
            "occupants of the address over the age of 16 are unable to remove snow'; '$200 "
            "non-refundable fee per household'; 'The applicant must provide a provincial disability "
            "permit or a note from a doctor (on doctors letterhead).' EAST GWILLIMBURY: 'Be 65 years "
            "of age or older at the date of application or be an applicant with a permanent physical "
            "disability' — note 'permanent physical': a developmental disability or serious mental "
            "illness does not obviously qualify, and the word must not be softened."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Free in every town that clears, EXCEPT Aurora, which charges a $200 non-refundable fee "
            "per household. East Gwillimbury pays a $150 grant instead of clearing, and 75 grants "
            "are available (the town's own page; a directory record saying 150 is stale)."),
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.georgina.ca/living-here/roads-and-sidewalks/winter-maintenance-and-snow-removal",
        "amount_url": "", "eligibility_url": "https://www.markham.ca/neighbourhood-services/roads-sidewalks/winter-road-services",
        "apply_url": "", "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "THE FOUR SHAPES, verified town by town 2026-08-20. (1) UNIVERSAL, AUTOMATIC, NO "
            "APPLICATION — VAUGHAN: 'Windrow-clearing service for all residential driveways', "
            "machines clear 'about 80 per cent' of the plough ridge 'within four hours after the "
            "plow has passed', 'Fees: None', 'Application: Not applicable'. A sweep recorded Vaughan "
            "as a verified absence because there is no programme KEYED TO DISABILITY — literally "
            "true and the wrong caregiver answer, because every driveway is already cleared. 'No "
            "programme keyed to disability' and 'no help available' are different findings and only "
            "one of them is an answer. (2) UNIVERSAL BY OPT-OUT — RICHMOND HILL: cleared unless you "
            "decline before November 15. ⚠ Its page has moved within richmondhill.ca (the old "
            "Windrow-Clearing-Program.aspx path 404s today) and the programme is still named in the "
            "site's live nav — a 404 is not a discontinuation, and no Richmond Hill URL is stored "
            "rather than storing a dead one. (3) APPLICATION-GATED — Aurora, Georgina, King, "
            "Markham, Newmarket, Whitchurch-Stouffville. (4) CASH REIMBURSEMENT, THE TOWN CLEARS "
            "NOTHING — EAST GWILLIMBURY: '$150 financial grant', '75 grants are available', paid "
            "after the resident hires and pays a contractor "
            "(eastgwillimbury.ca/en/municipal-services/snow-removal-financial-assistance-program.aspx). "
            "⚠ KING'S PAGE CONTRADICTS ITSELF and a caregiver reading top-down gives up: 'The "
            "Township does not have a windrow clearing program' sits above 'How do I sign up for the "
            "Senior Snow Removal Assistance Program? The Township of King can assist by providing "
            "services to senior citizens and persons with disabilities.' Lead with the second "
            "sentence (king.ca/SnowRemoval). ⏰ WINDOWS DO NOT OVERLAP and as of 2026-08-20 ZERO of "
            "the nine are open: King opens first, historically August 25 (Aug 25 - Oct 24), then "
            "Newmarket Sept 1-30, Aurora Oct 2 - Nov 1, Richmond Hill opt-out by Nov 15; Georgina "
            "and Whitchurch-Stouffville say to check back in the fall. Carry it as a diarisable "
            "sequence. OTHER LIVE PAGES: aurora.ca/town-services/roads-and-traffic/winter-"
            "maintenance/windrow-removal-pilot-program/ - townofws.ca/live/roads-parking-and-"
            "traffic/winter-roads/windrow-clearing/. ⚠ A regional directory record for Vaughan "
            "publishes 'Vaughan City Hall, 2141 Major Mackenzie Dr Newmarket, ON L6A 1T1' — right "
            "street, wrong city; the correct address is 2141 Major Mackenzie Dr, Vaughan ON L6A 1T1. "
            "Do not propagate the error. ⚠ WHY THIS IS ONE ROW AND NOT NINE: nine rows were verified "
            "and are the better shape, but three towns have no URL that could be stored today, so "
            "the split is deferred rather than faked (notes/w0p2_pool/york/tier2_shelf.md)."),
        "action_url": "", "appeal_window": "", "retroactive_window": "",
        "alt_action_urls": "https://www.king.ca/SnowRemoval|https://www.aurora.ca/town-services/roads-and-traffic/winter-maintenance/windrow-removal-pilot-program/|https://www.townofws.ca/live/roads-parking-and-traffic/winter-roads/windrow-clearing/|https://www.eastgwillimbury.ca/en/municipal-services/snow-removal-financial-assistance-program.aspx",
        "funding_period_rules": "Annual, per municipality, with non-overlapping application windows: King from ~Aug 25 to Oct 24 - Newmarket Sept 1-30 - Aurora Oct 2 to Nov 1 - Richmond Hill opt-out by Nov 15. Georgina requires re-application every year.",
        "program_mechanics": "",
    },
    # ───────────── EARLY INTERVENTION — a whole category the slice had none of ─────────────
    {
        "program_id": "prog_york_infant_child_development",
        "name": "Infant and Child Development Services (York Region Early Intervention Services)",
        "short_name": "York Infant & Child Development",
        "plain_language_summary": (
            "York Region employs its own early-intervention consultants who work with families of "
            "babies and young children whose development is delayed or at risk — at home, at no "
            "cost. The door that matters: YOU DO NOT NEED A DIAGNOSIS. A concern about your child's "
            "development is enough, and you can call yourself. The number is the KIDS Line, "
            "1-888-703-KIDS (5437)."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services, Early Intervention Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "6", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Three routes in, and the third is the one families do not expect: a diagnosed "
            "condition, an established risk, OR a suspected or observed developmental delay with no "
            "diagnosis at all. The no-diagnosis delay route is the door for a family stuck on an "
            "assessment waitlist. Delivered by Region-employed consultants."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Verbatim, and it applies to the whole Early Intervention Services suite: 'All early "
            "intervention services are provided at no cost Minimal cost for materials may apply.'"),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "amount_url": "", "eligibility_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "apply_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "contact_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "KIDS Line 1-888-703-KIDS (5437) is the single front door; parents can call directly. "
            "Delivered from the Region's own six Early Intervention Services offices "
            "(loc_york_eis). ⚠ York Region does NOT deliver preschool speech and language — its own "
            "page says families 'are referred to the York Region Preschool Speech and Language "
            "Program (YRPSLP)', which is a separate carried provincial row "
            "(prog_preschool_speech_language) whose lead agency is Oak Valley Health, not the "
            "Region. That programme has a hard deadline the Region's page does not carry: children "
            "may be referred 'until May 31, prior to school entry', and it 'does not provide "
            "services for children attending publicly funded school'. ⚠ 'Kinark' returns ZERO hits "
            "in 49,514 characters of the Region's children-special-needs page — nothing here routes "
            "a family to Kinark for an assessment, which matters because Kinark discontinued "
            "psychological assessment agency-wide on 2026-02-18."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_york_inclusion_support_services",
        "name": "Inclusion Support Services (York Region child care)",
        "short_name": "York Inclusion Support Services",
        "plain_language_summary": (
            "If your child needs extra support to take part in a York Region child care or EarlyON "
            "programme, the Region sends a resource consultant in to work with the staff and with "
            "you — free. The trap is who asks: the referral is made by the CHILD CARE PROGRAMME, "
            "not by you, so if the centre has not made one, nothing happens. You are not stuck "
            "though — the Region publishes a fallback in its own words: 'Families requiring support "
            "may call the KIDS Line at 1-888-703-KIDS (5437) for assistance.' Both halves matter."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services, Early Intervention Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "12", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Children with extra support needs attending a licensed child care or EarlyON programme "
            "in York Region. No diagnosis requirement is published. ⚠ THE REFERRAL IS MADE BY THE "
            "PROGRAMME, not by the family — that is the operational fact, and the KIDS Line "
            "fallback is what stops it becoming a dead end."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No cost to the family; the consultant is funded by the Region.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "amount_url": "", "eligibility_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "apply_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "contact_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "KIDS Line 1-888-703-KIDS (5437). York's counterpart to Toronto's Every Child Belongs "
            "(prog_toronto_every_child_belongs) and to the provincial Special Needs Resourcing row "
            "(prog_special_needs_resourcing) — same shape, different service manager; the Region "
            "delivers this one with its own staff. ⚠ Note for retrieval: the KIDS Line's OWN page "
            "describes it narrowly, as being for questions about 'early learning and child care', "
            "and never mentions special needs or disability; the disability-intake role is "
            "documented on the children-special-needs page instead. Do not source the routing claim "
            "to the KIDS Line page."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_york_neonatal_followup",
        "name": "Neonatal Follow-up Program (York Region)",
        "short_name": "York Neonatal Follow-up",
        "plain_language_summary": (
            "Babies who had a difficult start — premature birth, a NICU stay, or another medical "
            "risk — are followed at one of three York hospital clinics until they turn three, so "
            "that a developmental problem is caught early rather than late. Referrals come from the "
            "hospital, not from you, and the clinic does not replace your child's regular doctor."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region Early Intervention Services with Mackenzie Health, Oak Valley Health and Southlake Regional Health Centre",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "3", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Infants identified at medical or developmental risk, referred by the hospital. "
            "Participation ends, verbatim, 'when the child turns 36 months old (age three)'. "
            "Verbatim boundary: 'The clinic is not intended for primary medical care.' Hospital "
            "referral only — a family cannot self-refer."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No cost — part of the Region's no-cost early intervention suite.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "amount_url": "", "eligibility_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "apply_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "contact_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "THREE CLINICS, verified first-party on the Region's own page 2026-08-20: Mackenzie "
            "Richmond Hill Hospital, 10 Trench Street, Richmond Hill L4C 4Z3, 905-883-1212 ext. "
            "7576 - Oak Valley Health, 381 Church Street, Markham L3P 7P3, 905-472-7534 - Southlake "
            "Regional Health Centre, 596 Davis Drive, Newmarket L3Y 2P9, 905-895-4521 ext. 2288. "
            "⚠ Oak Valley Health publishes 1-888-703-KIDS (5437) for its three Child Development "
            "Programs — the same number as the Region's KIDS Line, so that is ONE door, not two, "
            "and nothing should create a second. Oak Valley Health is the former Markham Stouffville "
            "Hospital; carry the old name as an alias, because families and referral lists still use "
            "it."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_york_autism_sibling_monitoring",
        "name": "Autism Sibling Monitoring Program (York Region)",
        "short_name": "York Autism Sibling Monitoring",
        "plain_language_summary": (
            "If one of your children is autistic — or is only suspected of being autistic — the "
            "Region will monitor a younger sibling's development for free, because siblings are at "
            "higher risk. You do not need a diagnosis for either child, and you can call yourself: "
            "the KIDS Line at 1-888-703-KIDS (5437) will put you through to an intake worker who "
            "confirms eligibility. Very few things in the landscape let a family act on a "
            "suspicion; this is one."),
        "jurisdiction": "local_on", "serves_municipalities": YORK9,
        "administering_tier": "region",
        "administering_body": "York Region — Community and Health Services, Early Intervention Services",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "6", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "autism",
        "diagnosis_gate_notes": (
            "⭐ A SIBLING-OF GATE, and it needs only a SUSPICION — verbatim: children 'at higher "
            "risk of having developmental delays or Autism due to having a sibling with a suspicion "
            "of or diagnosis of Autism.' Neither child needs a confirmed diagnosis. Route, verbatim: "
            "'Parents may call the KIDS Line... and will be directed to an intake worker who will "
            "confirm eligibility' — parent self-referral, confirmed."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "No cost — part of the Region's no-cost early intervention suite.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "amount_url": "", "eligibility_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "apply_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "contact_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "KIDS Line 1-888-703-KIDS (5437), parent self-referral. Delivered from the Region's own "
            "Early Intervention Services offices (loc_york_eis). Worth surfacing proactively to any "
            "York family with one autistic child and a younger sibling — it is exactly the kind of "
            "thing nobody tells them about, and the suspicion-only gate means they can act before "
            "an assessment."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
]

NEW_RESOURCES = [
    {
        "resource_id": "loc_york_eis",
        "name": "York Region Early Intervention Services",
        "short_name": "York EIS",
        "plain_language_summary": (
            "York Region delivers children's disability services directly, with its own staff and "
            "its own offices — infant and child development, inclusion support in child care, "
            "neonatal follow-up and autism sibling monitoring, all at no cost. One number reaches "
            "all of it: the KIDS Line, 1-888-703-KIDS (5437), and you can call it yourself without "
            "a referral or a diagnosis. There are six offices, in Georgina, Markham, Newmarket, "
            "Vaughan and two in Richmond Hill — and none in Aurora, King, East Gwillimbury or "
            "Whitchurch-Stouffville, which is worth knowing before you plan a trip."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": YORK9, "service_system_region": "York Region",
        "administers_programs": ("prog_york_infant_child_development|prog_york_inclusion_support_services|"
                                 "prog_york_neonatal_followup|prog_york_autism_sibling_monitoring"),
        "parent_org": "York Region — Community and Health Services",
        "address": "17150 Yonge Street, Newmarket, ON L3Y 8V3",
        "phone": "1-888-703-5437",
        "overview_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "intake_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "contact_url": "https://www.york.ca/support/childrens-services/children-special-needs",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "⭐ THE REGION DELIVERS CHILDREN'S DISABILITY SERVICE ITSELF, with its own staff and six "
            "offices — a whole tier Layer 1 previously carried none of. SIX OFFICES, verbatim from "
            "the Region's own page under 'York Region Early Intervention Services Office "
            "Locations', read 2026-08-20: Town of Georgina 24262 Woodbine Avenue, L4P 3E9 - City of "
            "Markham 9275 Markham Road Unit 15, L6E 1A2 - Town of Newmarket 17150 Yonge Street, L3Y "
            "8V3 - City of Richmond Hill 50 High Tech Road 4th Floor, L4B 4N7 - City of Richmond "
            "Hill 13175 Yonge Street, L4E 0G6 - City of Vaughan 9060 Jane Street 2nd floor, L4K "
            "0G5. All six are L postal codes. ⚠ Two in Richmond Hill and NOTHING in Aurora, King, "
            "East Gwillimbury or Whitchurch-Stouffville — a real coverage shape, not to be smoothed "
            "into 'six offices across York Region'. ⚠ THREE DIFFERENT NEWMARKET ADDRESSES CIRCULATE "
            "and only one is the operator's: use 17150 Yonge Street. A school-board flyer prints "
            "'17250 Yonge Street P.O. Box 147, L3Y 6Z1' and a board SEAC roster prints 'Gates of "
            "York Plaza, 17320 Yonge Street, Unit 9' — do not carry either as an EIS office. COST, "
            "verbatim and covering the whole suite: 'All early intervention services are provided "
            "at no cost Minimal cost for materials may apply.' The KIDS Line is the single front "
            "door and parents can call it directly. ⚠ York Region does NOT deliver preschool speech "
            "and language — its own page treats the York Region Preschool Speech and Language "
            "Program as an external referral destination, twice; the lead agency is Oak Valley "
            "Health. ⚠ York has two plausible children's front doors — this one and the Children's "
            "Treatment Network's SmartStart Hub (loc_ctn_simcoe_york, 1-866-377-0286). Both are "
            "real; EIS is the Region's own direct-service intake, SmartStart is the network's "
            "single point of access for treatment and coordinated service planning."),
    },
    {
        "resource_id": "loc_oh_athome_york",
        "name": "Ontario Health atHome — Central (the branch serving York Region)",
        "short_name": "OH atHome York (Central)",
        "plain_language_summary": (
            "Government-funded home care for York Region — nursing, personal support, therapy at "
            "home, and school health support services. One branch covers York: Central, with offices "
            "in Markham and Newmarket. You never need to work out which office is yours; call "
            "1-833-515-1234 and the line routes you to the nearest one. Anyone can make a referral "
            "with your consent, including you. This is also the body a francophone family can ask "
            "for French service from — it is designated under the French Language Services Act with "
            "no limit on which of its services that covers."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "oh_athome_region",
        "serves_municipalities": YORK9, "service_system_region": "Central",
        "administers_programs": "",
        "parent_org": "Ontario Health atHome",
        "address": "11 Allstate Parkway, Suite 500, Markham, ON L3R 9T8 (corporate office)",
        "phone": "1-833-515-1234",
        "overview_url": "https://ontariohealthathome.ca/region/central/",
        "intake_url": "https://ontariohealthathome.ca/",
        "contact_url": "https://ontariohealthathome.ca/region/central/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "ONE branch serves York: Central. Offices, first-party from the Region page: Markham "
            "(corporate) 11 Allstate Parkway Suite 500, L3R 9T8; Newmarket 1100 Gorham Street Unit "
            "1, L3Y 8Y8 (fax 905-952-2404); North York 45 Sheppard Avenue East Suite 600, M2N 5W9 — "
            "⚠ an M postal code, a Toronto address that serves into York; keep it, never as 'a York "
            "office'. Main 1-833-515-1234, 7 days/365; Central toll-free 1-888-470-2222; TTY 711; "
            "central.patientexperience@ontariohealthathome.ca. ⛔ THE CATCHMENT SENTENCE DOES NOT "
            "SHIP AS A QUOTE. 'Residency Requirements: York Region, South Simcoe County, and parts "
            "of North Toronto and Etobicoke' rests only on a third-party registry record last "
            "updated 2025-09-02 — 11.5 months old, outside any trust window. What ships instead is "
            "the operator's own routing rule: the provincial line 'will automatically direct your "
            "call to the nearest office from your calling location'. Do NOT build a "
            "municipality-to-branch table; three sources put West Woodbridge in Central West while "
            "the Central directory claims York entire, and the phone number makes the boundary "
            "non-load-bearing for a family. NAME DISCIPLINE: 'Ontario Health atHome', never HCCSS, "
            "Central LHIN or Central CCAC; healthcareathome.ca 301s to ontariohealthathome.ca, which "
            "is the rename proof. Constituted under O. Reg. 187/22, Connecting Care Act, 2019. "
            "⭐ FRENCH-LANGUAGE SERVICES: Ontario Health atHome is a designated public service agency "
            "under O. Reg. 398/93, item 158 — and item 158 carries NO scoping clause at all, unlike "
            "every other designated agency serving York, which are scoped to named ministries or a "
            "named programme (e-Laws currency date 2026-08-17). SCHOOL HEALTH SUPPORT SERVICES, and "
            "the split families get wrong: the private-school and home-schooling baskets both "
            "include OT, physiotherapy and speech-language therapy; the PUBLIC-school basket does "
            "not, because OT/PT/SLP for public-school students are the school board's "
            "responsibility. A referral from the principal or special education representative is "
            "required for BOTH public and private schools — 'Parents may contact either the school "
            "or Ontario Health atHome to begin the process' — and only the home-schooling stream is "
            "parent-initiated. Student gate, verbatim: a valid Ontario health card, registered as a "
            "student under the Education Act, and would 'experience a significant disruption in "
            "school attendance, instruction or participation without the support of this program'. "
            "CURRENCY IS SITE-LEVEL ONLY (newsroom item 2026-04-07) — hence medium, deliberately, "
            "on a Crown agency's row: the rule is stated by evidence CLASS, not by how plausible "
            "the fact feels. Toronto's four-branch row is loc_oh_athome_toronto."),
    },
    {
        "resource_id": "loc_yssn_streamlined_access",
        "name": "YSSN Streamlined Access (York Region mental health, addictions and dual diagnosis)",
        "short_name": "YSSN Streamlined Access",
        "plain_language_summary": (
            "Streamlined Access is York Region's single door to adult mental health, addictions and "
            "dual-diagnosis services — one intake instead of applying to agency after agency. It "
            "serves people 16 and over in York Region and South Simcoe, and it names dual diagnosis "
            "(mental illness together with a developmental disability) explicitly, which very little "
            "else in York does. Call 289-340-0348 or 1-844-660-6602, weekdays 8:30am to 8:30pm."),
        "resource_type": "intake_routing",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": YORK9, "service_system_region": "York Region and South Simcoe",
        "administers_programs": "",
        "parent_org": "Your Support Services Network (YSSN)",
        "address": "240 Edward Street, Unit 3, Aurora, ON L4G 3S9",
        "phone": "289-340-0348",
        "overview_url": "https://yssn.ca/access-services/streamlined-access/",
        "intake_url": "https://yssn.ca/access-services/streamlined-access/",
        "contact_url": "https://yssn.ca/access-services/streamlined-access/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "York's analogue of Toronto's loc_the_access_point, and built the same shape. GATE, "
            "verbatim: '16 years and older living in York Region or South Simcoe' who 'Have a "
            "serious mental health concern, and/or addiction, and/or dual diagnosis (mental illness "
            "and developmental disability)'. CATCHMENT IS WIDER THAN YORK — South Simcoe is included "
            "by the operator's own words. Contacts: 289-340-0348, 1-844-660-6602, fax 905-898-6457, "
            "Mon-Fri 8:30am-8:30pm. ⭐ WHY IT MATTERS FOR A DEVELOPMENTAL-DISABILITY FAMILY: YSSN's "
            "crisis and safe beds are mental-health / justice-diversion beds, and there is no "
            "developmental-disability emergency safe bed in York at all. The dual-diagnosis limb "
            "here is the bridge, and it is the thing to tell the family. CURRENCY is site-level only "
            "(live site, © 2026 footer) — medium, not high. The eligibility prose is in the page "
            "body today; a sweep needed a browser for a collapsed accordion, but curl with a "
            "tolerant extractor reaches it. YSSN is also York's Passport agency "
            "(loc_yssn_passport) and runs the crisis line (loc_yssn_crisis) — three functions, one "
            "agency, and 'Streamlined Access' was carried by neither of the other rows. Note the "
            "shared address: the Alzheimer Society of York Region is in the same Aurora building."),
    },
    {
        "resource_id": "loc_mod_york",
        "name": "March of Dimes Canada — York Region",
        "short_name": "March of Dimes York",
        "plain_language_summary": (
            "March of Dimes Canada is one of only two organisations that actually deliver attendant "
            "services in York Region, and it is also a disability-designated employment services "
            "provider here. Its York base is on Yonge Street in Richmond Hill, with a second "
            "attendant-services site in Newmarket. Attendant services are not applied for here — "
            "they go through one application at CILT — but this is who shows up."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": YORK9, "service_system_region": "York Region and South Simcoe",
        "administers_programs": "prog_mod_attendant_outreach_york",
        "parent_org": "March of Dimes Canada",
        "address": "13311 Yonge Street, Richmond Hill, ON L4E 3L6 (Suite 203 attendant services; Suite 202 employment services)",
        "phone": "905-773-7758",
        "overview_url": "https://cilt.ca/programs-and-services/asac/asac-application-and-guide/",
        "intake_url": "https://cilt.ca/programs-and-services/asac/asac-application-and-guide/",
        "contact_url": "",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "ATTENDANT SERVICES: Attendant Outreach for York Region and South Simcoe "
            "(prog_mod_attendant_outreach_york) — 905-773-7758, 13311 Yonge St Suite 203, Richmond "
            "Hill; second site 351 Crowder Blvd Suite 414, Newmarket; Community Services Navigator "
            "Lyndsy Moffitt ext. 6216, lmoffitt@marchofdimes.ca. It also staffs attendant services "
            "at four York buildings it does NOT own — 25 Marshall Street Richmond Hill, 65 Founders "
            "Way, 919 Clark Avenue West (the Lou Fruitman Reena Residence) and 49 Lebovic Campus "
            "Drive Vaughan (Congregate Care). March of Dimes' own non-profit housing portfolio names "
            "no York property, so never tell a family to 'apply to March of Dimes for the "
            "apartment'. EMPLOYMENT: an Employment Ontario provider in the York catchment tagged "
            "both General and Disability, 13311 Yonge Street Suite 202, Richmond Hill, 905-895-7529. "
            "⚠ The employment address is in a three-way conflict with a Newmarket address (25 "
            "Millard Ave W) in other sources and is not settled — do not publish a single employment "
            "address as certain. ⚠ 'Paving the Path to Work' is delivered VIRTUALLY ONLY and is not "
            "an in-person York service (operator statement read 2026-08-19, not independently "
            "re-verified because the operator's site is bot-blocked); the qualifier is load-bearing "
            "— without it the record manufactures a local service. ⛔ FETCHABILITY: marchofdimes.ca "
            "is an Imperva challenge that wears an HTTP 200 — measured the same day at 212 bytes "
            "with an empty body to one agent and 847 bytes with an iframe to another. A block is "
            "not an absence; no March of Dimes fact may be recorded as unpublished on a fetch "
            "failure, and the site needs a browser lane. Because of that, no marchofdimes.ca URL is "
            "stored on this row. ⚠ The toll-free number conflicts inside CILT's own 2026 guide "
            "(1-800-537-0315 vs 1-800-567-0315) and is unresolved — use the Richmond Hill line. "
            "Hamilton's separate row is loc_modc_employment; do not widen it to York."),
    },
    {
        "resource_id": "loc_participation_house_markham",
        "name": "Participation House Markham",
        "short_name": "Participation House Markham",
        "plain_language_summary": (
            "Participation House Markham is home to more than 100 adults with disabilities in York "
            "Region — three group homes and four assisted-living buildings in Markham. The thing "
            "families get wrong is that there are two different doors: assisted living is applied "
            "for through the attendant-services application at CILT, and the group homes are not. "
            "Ask which one you are asking about before you fill anything in. Call 905-294-1008."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": YORK9, "service_system_region": "York Region",
        "administers_programs": "",
        "parent_org": "",
        "address": "379 Church Street, Suite 402, Markham, ON L6B 0T1",
        "phone": "905-294-1008",
        "overview_url": "https://participationhouse.net/",
        "intake_url": "https://cilt.ca/programs-and-services/asac/asac-application-and-guide/",
        "contact_url": "https://participationhouse.net/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "First-party, verbatim: 'Participation House Markham offers a home to more than 100 "
            "adults with disabilities in York Region. We have three group homes and four assisted "
            "living locations in Markham, Ontario.' Registered charity 118848738 RR0001; site "
            "sitemap lastmods through 2026-06-26. ⭐ THE TWO-DOOR INTAKE SPLIT, which the directory "
            "records do not carry: assisted living applies through ASAC — the organisation's own "
            "page says 'For more information, or to apply, please visit "
            "https://cilt.ca/programs-and-services/asac/asac-application-and-guide' — while the "
            "group homes do NOT. A family told 'apply through ASAC' for a group home has been sent "
            "to the wrong door. ⚑ SIBLING-NAME WARNING: Participation House Markham is a DIFFERENT "
            "registered charity from loc_participation_house_toronto, whose row says it has no "
            "website of its own — that sentence is correct for the Toronto body and would otherwise "
            "make a future agent dismiss participationhouse.net as a mis-hit. ⚠ ST LUKE'S LODGE "
            "ADDRESS CONFLICT, unresolved and stated: the operator publishes '205-49 Green Lane, "
            "Thornhill, Ontario L3T 7M9', 905-731-0792; CILT's 2026 guide publishes '49 Green Lane, "
            "Markham, ON L3T 5W4'. Thornhill straddles Markham and Vaughan so both municipality "
            "labels are defensible, but the postal codes cannot both be right — the operator's is "
            "primary. ⚠ TONY WONG PLACE: the age band moved from 55+ in CILT's 2021 guide to 30+ in "
            "the 2026 edition — a 25-year change in who is eligible, and the strongest single "
            "vindication of the registry-currency rule in the York record. Confirm with PHM "
            "905-513-9660 before relying on either. Attendant services at the assisted-living sites "
            "are delivered under the same ASAC application as "
            "prog_mod_attendant_outreach_york."),
    },
    {
        "resource_id": "loc_ldays",
        "name": "Learning Disabilities Association of York-Simcoe (LDAYS)",
        "short_name": "LDAYS (LDAYR)",
        "plain_language_summary": (
            "The Learning Disabilities Association serving York Region and Simcoe County — "
            "information, advocacy and programmes for children and adults with learning "
            "disabilities and ADHD, and for their families. It is one of the associations York's "
            "Catholic school board names as a resource for parents. ⛔ Its website is ldays.org. "
            "Do NOT use ldayr.org, the older address that still appears on school board pages: that "
            "domain now serves an online casino."),
        "resource_type": "advocacy_legal",
        "jurisdiction": "local_on", "geography_type": "custom",
        "serves_municipalities": YORK9, "service_system_region": "York Region and Simcoe County",
        "administers_programs": "",
        "parent_org": "",
        "address": "9040 Leslie Street, Suite 208, Richmond Hill, ON (as published in YRDSB's family directory; not confirmed on the organisation's own site)",
        "phone": "",
        "overview_url": "https://ldays.org/",
        "intake_url": "", "contact_url": "https://ldays.org/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "⛔⛔ SAFETY — THE DOMAIN IS THE WHOLE POINT OF THIS ROW. Measured twice on 2026-08-20 by "
            "two independent agents: ldayr.org returns HTTP 200, 11,338 bytes, <html lang=\"tr-TR\">, "
            "<title>Abebet Casino</title> — a Turkish online-casino page. The live organisation is "
            "ldays.org — HTTP 200, 100,937 bytes, 'Learning Disabilities Association of York-Simcoe "
            "- The right to learn, the power to achieve'. NEVER store ldayr.org anywhere, and carry "
            "LDAYR as an ALIAS only so that old referral lists resolve to the right place (the same "
            "treatment as Blue Hills to York Hills). ⚠ THE LIVE FAILURE MOMENT IS EXTERNAL AND "
            "CURRENT: York Catholic District School Board publishes http://ldayr.org/ as a live link "
            "on its SEAC page today, and YRDSB's directory publishes info@ldayr.org. A caregiver "
            "following their own school board's index reaches a casino. Flagging that to the boards "
            "is not ours to do — recorded as an external defect. ⚠ Two sibling domains in the same "
            "class, both confirmed the same day: dani.org returns a travel blog (the live "
            "organisation is dani-toronto.com), and yorkworks.ca is a dead employment service still "
            "returning 200 with the placeholder phone 1-888-888-8888 and still linked from live "
            "YRDSB pages. THE RULE: for any organisation whose only evidence is a domain, read the "
            "page BODY before recording the domain at all — a 200 is verified by its body, never by "
            "its status. CURRENCY: the site grew 778 bytes in a day between two measurements, which "
            "is itself a liveness signal; no dated first-party artifact was captured, hence medium. "
            "The address above is board-published, not operator-confirmed, and no phone was "
            "captured."),
    },
    {
        "resource_id": "loc_routes_cc",
        "name": "Routes Connecting Communities (York Region community transportation)",
        "short_name": "Routes CC",
        "plain_language_summary": (
            "Routes Connecting Communities drives York Region residents who cannot use a regular bus "
            "or a taxi because of money, a physical condition or a mental health condition — and, "
            "unusually for this kind of service, it publishes no age requirement at all, so it is "
            "not a seniors-only programme. It will travel up to a 160 km round trip, so out-of-"
            "region medical appointments are in scope, and fee help is available if money is the "
            "barrier. The catch is timing: rides have to be booked by 4pm on Wednesday for the "
            "following week. It is not a service you can use for an appointment booked at short "
            "notice. There is one accessible van, wheelchair passengers must bring a caregiver, and "
            "chairs wider than 28 inches cannot be carried."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": YORK9, "service_system_region": "York Region",
        "administers_programs": "",
        "parent_org": "",
        "address": "", "phone": "",
        "overview_url": "https://routescc.org/transportation",
        "intake_url": "https://routescc.org/transportation",
        "contact_url": "https://routescc.org/transportation",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "ELIGIBILITY, verbatim from the operator today: 'residents of York Region who cannot, "
            "because of their financial, physical or mental challenges, travel by conventional "
            "transit or taxi.' ⭐ NO AGE REQUIREMENT IS STATED ANYWHERE ON THE PAGE — in a service "
            "class where nearly everything else is gated at 55+ or 65+, an all-ages community "
            "transportation service is a materially different answer and must not be flattened into "
            "the seniors category by association. Destinations 'within 160km round trips'. FEES, and "
            "the rule a family will not expect: self-funded clients pay by distance and A ONE-WAY "
            "TRIP IS BILLED AT THE TWO-WAY DISTANCE; extra stops $2 each (maximum 2); an appointment "
            "running over 2 hours incurs double fare minus an admin fee; and 'fee subsidy assistance "
            "is available for those in financial need' — that last clause is the most useful "
            "sentence on the row. ⏰ BOOKING: by 4 PM Wednesday for the following week (dispatch "
            "Thursdays); last-minute requests may be accommodated with confirmation the day prior. "
            "⚠ ACCESSIBILITY SPECIFICS ARE REGISTRY-SOURCED, not on the operator's page, and are "
            "labelled as such because they are what turns a booking into a refusal at the door: ONE "
            "accessible van, 'up to 3 wheelchairs... and 3 walk-ons', 'all wheelchair clients must "
            "be accompanied by caregiver', and no wheelchairs wider than 28 inches. The operator's "
            "page mentions only an 'Accessibility Vehicle' option. CURRENCY: no explicit date or "
            "copyright year; the fee graphic is named NEWFEES2026, which is a first-party 2026 "
            "signal but a filename is thin — adequate for existence, NOT for the fee figures, which "
            "are on the phone ledger. Reads with loc_chats: Routes and CHATS occupy different gaps "
            "around York's own paratransit."),
    },
    {
        "resource_id": "loc_chats",
        "name": "CHATS — Community and Home Assistance to Seniors (York Region)",
        "short_name": "CHATS",
        "plain_language_summary": (
            "CHATS is York Region's community support agency — transportation, meals and in-home "
            "help. Two things a caregiver needs to know before counting on it. First, its own "
            "eligibility is not 'over 55': it is people over 55 AND adults who cannot use other "
            "publicly funded transportation because of physical or other barriers, so a younger "
            "disabled adult is not automatically excluded. Second, the wheelchair rule is the "
            "opposite of how it is usually reported: CHATS has no wheelchair service in York "
            "UNLESS the trip is going somewhere York's own paratransit does not serve. That "
            "exception is the whole answer — it makes CHATS the option for the out-of-region "
            "specialist appointment, which is exactly the hard trip."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "region",
        "serves_municipalities": YORK9, "service_system_region": "York Region and South Simcoe",
        "administers_programs": "",
        "parent_org": "",
        "address": "", "phone": "905-713-6596",
        "overview_url": "https://www.chats.on.ca/transportation",
        "intake_url": "", "contact_url": "https://www.chats.on.ca/transportation",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "905-713-6596 / 1-877-452-4287. ⛔ THE WHEELCHAIR SENTENCE MUST BE QUOTED IN FULL OR IT "
            "GIVES THE WRONG ANSWER IN THE HARD CASE. The version that circulates — 'CHATS is unable "
            "to provide wheelchair-accessible transportation to residents of York Region' — is a "
            "truncation. CHATS's own document says: 'CHATS has no service available for wheelchair "
            "dependent clients in York Region, unless the client is going to a location not serviced "
            "by Mobility Plus (YRT+).' The absolute version shuts the one door that was open. ⚠ AND "
            "THE QUOTE IS DATED: the document is /CreationDate 2020-10-15, /ModDate 2021-06-11, "
            "linked from a live path today — the Mobility Plus carve-out is exactly the kind of "
            "interagency arrangement that changes without a web edit, so date it to 2021 and confirm "
            "by phone. PERSONS SERVED, verbatim: 'Older adults, and persons over the age of 18 with "
            "a physical or cognitive condition needing a non-medical escort, who find it "
            "physically/financially difficult to use taxis, or are ineligible for municipal "
            "accessible transit.' ELIGIBILITY, and the conjunction is load-bearing: 'Persons over 55 "
            "AND adults who are ineligible for or unable to use other publicly funded transportation "
            "services due to physical or other barriers' — reading it as a 55+ programme excludes "
            "our whole population. FOUR GATES THAT DECIDE WHETHER SOMEONE CAN ACTUALLY USE IT: be "
            "able to 'enter and exit the agency vehicles with limited assistance'; 'not require "
            "continuous supervision, UNLESS AN ESCORT IS PRESENT' (the escort clause must always "
            "travel with the gate); 'meet CHATS guidelines for wheelchair transport'; and have a "
            "path from door to vehicle 'that is safe and free of obstacles'. Exclusions: behaviour "
            "putting others at risk, and people 'eligible for municipally funded accessible "
            "transportation services' — the mirror of the Mobility Plus carve-out, confirming that "
            "CHATS is designed to sit where the municipal service does not reach. ⚠ MEALS ON WHEELS "
            "IS NOT SHIPPED HERE: the disability limb of the CHATS meals gate exists only in a "
            "funder's registry record; the operator's own pages contain zero occurrences of "
            "'disabilit' or 'eligib' and its contact address is seniorshelp@chats.on.ca. Whether "
            "there is an age floor on the disability route is a phone question — do not promise "
            "meals to a 44-year-old on this row. ⚠ FETCH TRAP: chats.on.ca/transportation 301s from "
            "https to http AND serves application/pdf, not HTML, from a page-shaped path; an agent "
            "expecting a web page gets binary and may record it as empty."),
    },
    {
        "resource_id": "loc_csviamonde_specialed_york",
        "name": "Conseil scolaire Viamonde — Education specialisee (York Region)",
        "short_name": "CS Viamonde (York)",
        "plain_language_summary": (
            "CS Viamonde is the French-language PUBLIC school board, and its territory includes York "
            "Region — but its York footprint is small: two schools, both in Richmond Hill. Special "
            "education runs through the CIPR (the French equivalent of the IPRC) and a PEI (the "
            "individual education plan). There is no Viamonde office in York, so the school itself "
            "is your contact. If you are comparing the two French boards: Viamonde publishes nothing "
            "disability-specific for the transition to work, and MonAvenir does."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "school_board",
        "serves_municipalities": "Richmond Hill",
        "service_system_region": "York Region (within a region-wide board territory)",
        "administers_programs": "",
        "parent_org": "Conseil scolaire Viamonde",
        "address": "No York office — Academie de la Moraine, 13200 rue Yonge, Richmond Hill, ON L4E 2T2; Ecole secondaire Norval-Morrisseau, 51 rue Wright, Richmond Hill, ON L4C 4A2",
        "phone": "1-888-583-5383",
        "overview_url": "https://csviamonde.ca/services/enfance-en-difficulte",
        "intake_url": "", "contact_url": "https://csviamonde.ca/services/enfance-en-difficulte",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "A NEW YORK ROW, deliberately, NOT a widening of loc_csviamonde_specialed. Two "
            "independent reasons: widening serves_municipalities is a reclassifying edit and a full "
            "gate (the precedent is on loc_centre_diverse_learners), and the Hamilton row's address "
            "and phone facts are locally true and would be falsified by a catchment widening. TWO "
            "YORK SCHOOLS, both first-party from the board's own fiches, read 2026-08-20: Academie "
            "de la Moraine, 13200 rue Yonge, Richmond Hill L4E 2T2, 905-773-7616, "
            "academiedelamoraine@csviamonde.ca, Maternelle to 8e annee, 8h10-14h40, direction Rana "
            "Haj Hassan; Ecole secondaire Norval-Morrisseau, 51 rue Wright, Richmond Hill L4C 4A2, "
            "905-508-2516, norvalmorrisseau@csviamonde.ca, 9e-12e annee, 8h-14h. Both L4 postal "
            "codes, i.e. York Region, not Toronto. CURRENCY: the board's current 'Plan annuel "
            "2026-2027 du Conseil pour les eleves ayant des besoins particuliers en education "
            "specialisee'; students described as having 'besoins particuliers en apprentissage, en "
            "comportement ou en communication'. ⚠ The special-education page publishes NO contact "
            "name, NO phone and NO referral route — verified by loading it, not inferred; the "
            "board line 1-888-583-5383 or the school is the route. ⭐ VERIFIED ABSENCE, method "
            "stated: CS Viamonde publishes NO disability-specific transition-to-employment "
            "programming ON ITS BOARD SITE — the sitemap was enumerated (434 URLs), zero contain "
            "'transition', and the only work-placement offering is generic Ministry Coop/OYAP, which "
            "is age- and credit-based with no disability hook. Individual school subdomains were not "
            "enumerated, so the absence is scoped to the board site. THE ASYMMETRY IS THE ANSWER: a "
            "francophone family in the PUBLIC French system has no board-run disability "
            "transition-to-employment route in York; the Catholic board (loc_cscmonavenir_specialed_"
            "york) has seven schools and a disability-specific class. A single blanket 'French "
            "school board' answer is wrong for one of them."),
    },
    {
        "resource_id": "loc_cscmonavenir_specialed_york",
        "name": "Conseil scolaire catholique MonAvenir — Education specialisee (York Region)",
        "short_name": "CSC MonAvenir (York)",
        "plain_language_summary": (
            "CSC MonAvenir is the French-language CATHOLIC school board, and it has the larger "
            "French footprint in York: seven schools across five municipalities — Whitchurch-"
            "Stouffville, East Gwillimbury, Vaughan, Aurora and Markham. Special education runs "
            "through the CIPR (the French IPRC), and the board delivers a Classe d'apprentissage "
            "alternatif at Ecole catholique Pape-Francois in Stouffville. There is no MonAvenir "
            "office in York — call the school, or the board's toll-free line 1-877-646-9091."),
        "resource_type": "service_provider",
        "jurisdiction": "local_on", "geography_type": "school_board",
        "serves_municipalities": "Markham|Vaughan|Aurora|Whitchurch-Stouffville|East Gwillimbury",
        "service_system_region": "York Region (within a region-wide board territory)",
        "administers_programs": "",
        "parent_org": "Conseil scolaire catholique MonAvenir",
        "address": "No York office — head office Toronto (siege social); the York schools are the local contact",
        "phone": "1-877-646-9091",
        "overview_url": "https://cscmonavenir.ca/service-education-specialisee/",
        "intake_url": "", "contact_url": "https://cscmonavenir.ca/service-education-specialisee/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "A NEW YORK ROW, deliberately, NOT a widening of loc_cscmonavenir_specialed — same two "
            "reasons as the Viamonde York row, plus a third that is specific: MonAvenir's own office "
            "list reads 'Toronto Siege social' and 'Hamilton Point de service', so the Hamilton row's "
            "address and phone are locally true, and widening would carry a Hamilton street address "
            "and a Hamilton phone to a family in Georgina. ⛔ NEVER PUT 905-524-2503 ON A YORK ROW: "
            "it is the carried Hamilton row's number and 905-524 is a Hamilton exchange; a sweep "
            "candidate had already transcribed it into a York record, which is the widening failure "
            "happening in miniature before anyone widened anything. SEVEN YORK SCHOOLS, from the "
            "board's own directory read 2026-08-20: Ecole catholique Pape-Francois (Stouffville, "
            "M-12) - Ecole elementaire catholique Jean-Beliveau (East Gwillimbury) - Ecole "
            "elementaire catholique Le-Petit-Prince (Maple, Vaughan) - Ecole elementaire catholique "
            "Saint-Jean (Aurora) - Ecole elementaire catholique Sainte-Marguerite-Bourgeoys "
            "(Markham) - Ecole secondaire catholique de l'Ascension (Vaughan) - Ecole secondaire "
            "catholique Renaissance (Aurora). ⚠ A sweep record listed only six and missed "
            "de l'Ascension. DISABILITY-SPECIFIC PROGRAMMING: a Classe d'apprentissage alternatif "
            "(CAA) at Pape-Francois; access is via the CIPR, i.e. school-mediated identification and "
            "placement, NOT a family application — say so, or a family will look for a form that "
            "does not exist. CURRENCY: the board's Rapport ES, June 2026. FRANCOPHONE CONTEXT a York "
            "family needs alongside this row: Markham is York's ONLY area designated under the "
            "French Language Services Act (O. Reg. 272/25, Table item 6 — and item 6 is untouched by "
            "the 2029 amendments, so that is true in both windows); NO designated agency is based in "
            "York; three designated agencies serve into it — Ontario Health atHome (item 158, "
            "unscoped), Centre francophone du Grand Toronto (item 49, scoped to four ministries) and "
            "Autism Society Ontario (item 16, scoped to autism service navigation, delivered from "
            "Richmond Hill). ⚠ CFGT runs York's two French EarlyON sites, but EarlyON is Ministry of "
            "Education funded and Education is NOT in item 49's ministry list — so those sites may "
            "sit OUTSIDE the designation. Stated as an uncertainty, not resolved."),
    },
]

NEW_INTERACTIONS = [
    {
        "interaction_id": "int_york_cdcp_primary_york_ow_dental_secondary",
        "name": "The Canadian Dental Care Plan pays first; York's OW Adult Dental Program is always second",
        "description": (
            "For a York Region adult who has both, the coordination rule is fixed and the Region "
            "publishes it in its own words: claims go to the CDCP first, and York's Ontario Works "
            "Adult Dental Program is always the secondary payor. Two consequences a family cannot "
            "work out for themselves. If a procedure code is not on York's fee schedule, York pays "
            "nothing for it even if the CDCP covers it. And the office may not bill you the "
            "difference between the two: 'Balance billing between the CDCP and the York Region OW "
            "Adult Dental Program is not permitted and clients must not be charged for any "
            "remaining balances.' The sentence to give a family is: do not let the office bill you "
            "the difference - that is not allowed."),
        "programs_involved": "prog_york_ow_adult_dental|prog_cdcp",
        "kind": "cascade",
        "trigger": "A York Region adult is covered by both the Canadian Dental Care Plan and York's Ontario Works Adult Dental Program",
        "consequence": (
            "The CDCP is billed first and York pays second, topping up only on codes York's own fee "
            "schedule covers; no payment at all is made for a code York does not list, regardless of "
            "CDCP coverage; and the patient may not be charged the balance. Dentures need York's "
            "approval BEFORE treatment even when the CDCP is involved."),
        "applies_when_age_min": "18", "applies_when_age_max": "64",
        "applies_when_other_condition": "",
        "source_url": "https://www.york.ca/media/83246/download?attachment=",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Quoted live from York Region's dental practitioner page 2026-08-20: 'If a client has "
            "dental benefits under the Canadian Dental Care Plan (CDCP), claims must always be "
            "submitted to that plan (the primary payor) first. The York Region OW Adult Dental "
            "Program is always the secondary payor to the CDCP'; 'If a claim is submitted for a "
            "procedure code not listed in fee schedules for the York Region OW Adult Dental Program, "
            "no payment will be made, regardless of coverage under the CDCP'; and 'Eligible OW and "
            "ODSP clients must obtain approval from the York Region OW Adult Dental Program before "
            "receiving denture treatment.' Note the related eligibility fact on the same page: "
            "people who are ineligible for the CDCP, or still waiting on it, may apply to York's "
            "programme even if they are not on social assistance."),
    },
    {
        "interaction_id": "int_york_attendant_service_is_not_a_rent_subsidy",
        "name": "Being accepted for attendant services at a York supportive-housing site does not come with a rent subsidy",
        "description": (
            "The nine sites where attendant services are delivered in York are ordinary buildings "
            "with ordinary rent. Being approved through the attendant-services application does not "
            "subsidise it. Rent help is a separate York Region rent-geared-to-income application "
            "with its own waitlist, and the two waitlists are independent. The 2026 application "
            "guide is careful about this — 'Rent subsidies MAY be available through an application "
            "for Rent-Geared-to-Income (RGI) housing for York region' — where the 2021 edition said "
            "flatly that they are available. Two applications, not one."),
        "programs_involved": "prog_mod_attendant_outreach_york|prog_york_housing_subsidy",
        "kind": "eligibility_rule",
        "trigger": "A person is applying for, or has been accepted into, attendant services at a York Region supportive-housing site",
        "consequence": (
            "The attendant service is free, but the rent is not covered by it. A separate "
            "rent-geared-to-income application to York Region's Housing Access waitlist is required, "
            "and acceptance for one does not advance the other."),
        "applies_when_age_min": "16", "applies_when_age_max": "",
        "applies_when_other_condition": "",
        "source_url": "https://cilt.ca/programs-and-services/asac/asac-application-and-guide/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Also the reason not to write 'apply to March of Dimes for the apartment': at 25 "
            "Marshall Street, 65 Founders Way and 919 Clark Avenue West, March of Dimes delivers the "
            "attendant service and is not the landlord — its own non-profit housing portfolio names "
            "no York property. Source: CILT's ASAC Application Guide, 'Revised: 2026 06', read "
            "2026-08-20."),
    },
    {
        "interaction_id": "int_york_reena_lou_fruitman_attendant_allocation",
        "name": "Reena's Lou Fruitman Residence is one of the York buildings where March of Dimes delivers attendant services",
        "description": (
            "919 Clark Avenue West in Vaughan — Reena's Lou Fruitman Residence — is one of the York "
            "addresses where March of Dimes Canada staffs attendant services under the "
            "attendant-services application at CILT. It matters because it is the point where two "
            "different systems touch: Reena is a developmental-services organisation and the "
            "attendant-service stream is for people with a permanent physical disability who can "
            "direct their own care. A person can live in a Reena building and receive an attendant "
            "service that Reena does not provide, applied for somewhere else entirely."),
        "programs_involved": "prog_mod_attendant_outreach_york",
        "kind": "eligibility_rule",
        "trigger": "A person lives at, or is considering, Reena's Lou Fruitman Residence at 919 Clark Avenue West, Vaughan",
        "consequence": (
            "Attendant services at that address are delivered by March of Dimes Canada and applied "
            "for through the ASAC application at CILT, not through Reena. The ASAC gate (16+, "
            "permanent physical disability, able to direct one's own care, valid OHIP card) applies "
            "and is not the same as Reena's own developmental-services criteria."),
        "applies_when_age_min": "16", "applies_when_age_max": "",
        "applies_when_other_condition": "",
        "source_url": "https://cilt.ca/programs-and-services/asac/asac-application-and-guide/",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Source: CILT's ASAC Application Guide, 'Revised: 2026 06', which lists the site under "
            "the March of Dimes Canada York Region block. Recorded as an interaction rather than a "
            "second resource row, since loc_reena already carries the organisation. Confidence "
            "medium: the allocation is guide-published and was not confirmed against Reena's own "
            "estate."),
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
    print("W0 Part 2 York batch (tier 1) — new rows")
    append(ROOT / "data" / "programs.csv", NEW_PROGRAMS)
    append(ROOT / "data" / "local_resources.csv", NEW_RESOURCES)
    append(ROOT / "data" / "program_interactions.csv", NEW_INTERACTIONS)
