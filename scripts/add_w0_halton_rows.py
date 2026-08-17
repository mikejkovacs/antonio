#!/usr/bin/env python3
"""
add_w0_halton_rows.py — session W0's Halton batch (one-shot).

Halton was a SHIPPING job, not a research job: three sweeps (the June 2026 build, E0c's
blind re-run, E0d) had already found this material and it sat unshipped, so W0 verified it
to the six-test bar and wrote the rows. Every row below carries a fact that was verified
against a live source on 2026-08-17, not carried over on the backlog's say-so — which
mattered more than expected: verification REFUTED or corrected roughly a quarter of the
backlog's claims. Those are recorded in notes/dossiers/halton.md §11 so the next session
inherits the corrections rather than the originals.

Rows deliberately NOT added here, and why:
  · HARP — third sweep to land in the same place. No live Halton-owned page exists; ships
    only after a phone call. Phone ledger, not a row.
  · Project Lifesaver Halton — VERIFIED ABSENT (four independent checks converge: the
    halton.ca URL dissolves into its parent, the HRPS URL 404s, the fully-enumerated HRPS
    services menu omits it, and the community-index record carries the directory's own
    retirement disclaimer). The live replacement is the Vulnerable Person Registry, which
    IS here. Shipping a Lifesaver row would have sent families to a dead programme.
  · KidSport Halton — purely income-based (LICO+30%), no disability hook. Routing
    knowledge, not a row, under the disability-relevance rule.
  · "Rec Partners" (Halton Hills) and "Rec Connections" (Burlington) — neither name exists.
    The real Burlington programme is "Accessible Recreation"; "Recreation Connection" is
    Halton Region's fee-assistance stream administered through Oakville. The backlog had
    conflated two different things.
  · Karis Disability Services' Halton catchment, and Darling Home for Kids' province-wide
    reach — both would be `serves_municipalities` edits on existing/other-area rows, which
    is a RECLASSIFYING edit and a FULL gate under runbook §4A. This batch is deliberately
    slice-only so it can ship on a narrow gate. Deferred, declared, not forgotten.

Run from project root:  python3 scripts/add_w0_halton_rows.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIED = "2026-08-17"

HALTON_ALL = "Oakville|Burlington|Milton|Halton Hills"

NEW_PROGRAMS = [
    # ───────────────────────── MUNICIPAL — adapted / inclusive recreation ──────────────
    # The symmetry audit's `adapted_inclusive_recreation` flag for Halton, closed with four
    # rows rather than one. Verified: the four municipalities diverge enough that a single
    # "Halton adapted recreation" row would be wrong four times over.
    {
        "program_id": "prog_oakville_inclusion_support",
        "name": "Inclusion and Support Services (Town of Oakville Recreation)",
        "short_name": "Oakville Inclusion & Support",
        "plain_language_summary": (
            "Oakville's recreation department will put support in place so your family member can "
            "actually take part in a regular Town program — including one-on-one Aquadapt swimming "
            "lessons for participants with disabilities. The part most families don't know: a "
            "personal support worker who comes along is admitted free and does not need to register. "
            "The one exception is the Healing Waters non-instructional drop-in swim, where both the "
            "therapist and the client pay admission. A support worker attending a child or youth "
            "program needs a vulnerable-sector police check and valid First Aid/CPR-C."),
        "jurisdiction": "local_on", "serves_municipalities": "Oakville",
        "administering_tier": "city", "administering_body": "Town of Oakville (Recreation and Culture)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No income test and no diagnosis gate. Support is arranged to match the participant's "
            "need; 1:1 Aquadapt swim lessons are specifically for participants with disabilities."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "Regular program fees apply to the participant. The support person / PSW is free — "
            "except at the Healing Waters drop-in swim, where both pay."),
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.oakville.ca/parks-recreation-culture/programs-activities/inclusion-support/",
        "amount_url": "", "eligibility_url": "https://www.oakville.ca/parks-recreation-culture/programs-activities/inclusion-support/",
        "apply_url": "https://www.oakville.ca/parks-recreation-culture/programs-activities/inclusion-support/",
        "contact_url": "https://www.oakville.ca/parks-recreation-culture/programs-activities/inclusion-support/",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Contact 905-815-2000 / recreation@oakville.ca, Mon-Fri 8:30-16:30. Verified live "
            "2026-08-17 (W0). The free-PSW-admission rule is real but NOT universal — do not "
            "generalise it past the Healing Waters exception."),
        "action_url": "https://www.oakville.ca/parks-recreation-culture/programs-activities/inclusion-support/",
        "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_burlington_accessible_recreation",
        "name": "Accessible Recreation (City of Burlington)",
        "short_name": "Burlington Accessible Recreation",
        "plain_language_summary": (
            "Burlington runs two different kinds of support so someone with a disability can take "
            "part in city recreation: specialized programming staffed at one worker to four "
            "participants, and integrated programs where extra staff are added to a regular class. "
            "It is open to ages 4 and up with no disability-type restriction. If cost is the "
            "barrier as well, the City's separate Recreation Fee Assistance program is the one to "
            "apply for alongside this."),
        "jurisdiction": "local_on", "serves_municipalities": "Burlington",
        "administering_tier": "city", "administering_body": "City of Burlington (Recreation, Community and Culture)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "4", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Stated as for all ages and abilities, with no disability-type gate — unlike the "
            "physical-disability-only gates on several charitable equipment programs."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Regular program fees apply; fee assistance is a separate application.",
        "application_lifecycle": "ongoing_reimbursement", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://burlington.ca/en/recreation/accessible-recreation.aspx",
        "amount_url": "", "eligibility_url": "https://burlington.ca/en/recreation/accessible-recreation.aspx",
        "apply_url": "https://www.burlington.ca/en/live-and-play/Registration-Information.asp",
        "contact_url": "https://burlington.ca/en/recreation/accessible-recreation.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Contact Recreation Supervisor - Inclusion, lukas.newhouse@burlington.ca; general "
            "905-335-7738 / 1-877-213-3609. W0 verification correction: the programme is NOT called "
            "'Rec Connections' (that name belongs to Halton Region's Recreation Connection fee "
            "assistance, administered via Oakville) and no Burlington source states that 1:1 support "
            "is unavailable — the pages are simply silent on 1:1, which is a different claim. Do not "
            "reintroduce either assertion without a source."),
        "action_url": "https://www.burlington.ca/en/live-and-play/Registration-Information.asp",
        "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_milton_ican",
        "name": "ICAN Inclusion Supports (Town of Milton)",
        "short_name": "Milton ICAN",
        "plain_language_summary": (
            "Milton pays for the inclusion worker — ICAN support costs nothing on top of the regular "
            "program fee. You register for 'ICAN Seasonal Program Support' at $0, fill in an "
            "'All About Me' form once, and staff confirm the placement. Workers help with "
            "diapering, bathroom prompting and feeding, but do not provide g-tube feeding or other "
            "specialized medical care. ICAN support also covers KidsCAN CAMP, Milton's shorter-day "
            "summer camp. Free sensory kits — noise-cancelling ear covers, fidget toys, weighted lap "
            "pads, textured seat cushions — can be borrowed at Milton Sports Centre, Milton Leisure "
            "Centre and Sherwood Community Centre. Spaces are limited, so register early: this is "
            "free but it is not guaranteed."),
        "jurisdiction": "local_on", "serves_municipalities": "Milton",
        "administering_tier": "city", "administering_body": "Town of Milton (Recreation Services)",
        "program_type": "direct_service", "acquisition_model": "discretionary_allocation",
        "age_min": "0", "age_max": "", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "No diagnosis gate, but there is a real functioning-level expectation: ICAN serves "
            "participants who can manage in larger group settings of 15-30 people with staff "
            "assistance and can handle transitions in a faster-paced environment. Milton does not "
            "publish a staffing ratio. It is not a 1:1 programme."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Inclusion support is provided by paid Town staff at no extra cost; regular program fees still apply.",
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.milton.ca/en/arts-and-recreation/inclusion.aspx",
        "amount_url": "", "eligibility_url": "https://www.milton.ca/en/arts-and-recreation/inclusion.aspx",
        "apply_url": "https://www.milton.ca/en/arts-and-recreation/town-of-milton-summer-camp-inclusion-supports.aspx",
        "contact_url": "https://forms.milton.ca/ContactUs/Recreation",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "General Milton Recreation 1-800-418-5494 ext 3408. Capacity-constrained: 'limited "
            "number of spaces available for year round programs and camps'. Verified live 2026-08-17 (W0)."),
        "action_url": "https://www.milton.ca/en/arts-and-recreation/inclusion.aspx",
        "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    {
        "program_id": "prog_halton_hills_friday_activity_night",
        "name": "Friday Activity Night (Town of Halton Hills)",
        "short_name": "Halton Hills Friday Activity Night",
        "plain_language_summary": (
            "A 12-week Friday evening social program for adults aged 20 to 35 with an "
            "intellectual or developmental disability, run at the Acton Youth Centre from 19:30 to "
            "21:00. The participant needs to be able to toilet independently and to work in a group "
            "at one staff to ten participants. A support worker may attend at no additional charge. "
            "There is a free TRY IT! preview session before registration opens, which is the "
            "low-risk way to find out whether it fits."),
        "jurisdiction": "local_on", "serves_municipalities": "Halton Hills",
        "administering_tier": "city", "administering_body": "Town of Halton Hills (Recreation and Parks)",
        "program_type": "direct_service", "acquisition_model": "entitlement",
        "age_min": "20", "age_max": "35", "gateway_program_id": "", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "intellectual_disability|developmental_disability",
        "diagnosis_gate_notes": (
            "Participant must have an intellectual/developmental disability, be able to toilet "
            "independently, and be able to work with a 1:10 group ratio. The age band is 20-35 — "
            "there is an upper bound, so this is not an answer for someone older."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": (
            "12-week registered session. Fall 2026: residents $152.28, non-residents $182.73. "
            "Support workers attend at no additional charge."),
        "application_lifecycle": "periodic", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.haltonhills.ca/play/recreation/programs/youth-programs-services",
        "amount_url": "", "eligibility_url": "https://www.haltonhills.ca/play/recreation/programs/youth-programs-services",
        "apply_url": "https://www.haltonhills.ca/play/recreation/programs/youth-programs-services",
        "contact_url": "https://www.haltonhills.ca/play/recreation/programs/youth-programs-services",
        "last_verified_date": VERIFIED, "confidence": "medium",
        "notes": (
            "Acton Youth Centre, 19 Willow St N, Acton — 905-873-2600 ext. 2285. It is sited in "
            "Acton, so a Georgetown family has to travel. Fall 2026 session Sept 25-Dec 11 2026; "
            "registration opens Sept 1 at 07:00; free TRY IT! session Sept 18 2026. W0 verification "
            "corrections: ages are 20-35 (not '20+') and the ratio is 1:10. The 'Rec Partners' "
            "umbrella name in the E0c backlog could not be found in any Halton Hills source and is "
            "NOT shipped — see the dossier."),
        "action_url": "https://www.haltonhills.ca/play/recreation/programs/youth-programs-services",
        "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
    },
    # ───────────────────────── MUNICIPAL — property tax and parking ────────────────────
    {
        "program_id": "prog_burlington_low_income_property_tax",
        "name": "Low-Income Property Tax Reduction for Persons with Disabilities (City of Burlington)",
        "short_name": "Burlington $575 Tax Reduction",
        "plain_language_summary": (
            "A $575 reduction on your Burlington property taxes if you receive ODSP income support. "
            "Read that gate carefully, because it is narrower than people expect: receiving the "
            "Canada Pension Plan disability benefit or holding the Disability Tax Credit does NOT "
            "qualify you on its own — it has to be ODSP monthly payments. Apply by December 31 of "
            "the tax year, with your most recent T5007 Statement of Benefits showing payments in "
            "Box 11. The reduction is applied to the tax account after the September instalment."),
        "jurisdiction": "local_on", "serves_municipalities": "Burlington",
        "administering_tier": "city", "administering_body": "City of Burlington (Finance — Tax Section)",
        "program_type": "income_support", "acquisition_model": "entitlement",
        "age_min": "18", "age_max": "", "gateway_program_id": "prog_odsp", "is_gateway": "false",
        "is_means_tested": "true", "means_tested_on": "odsp_receipt",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Must be a low-income person with a disability receiving ODSP INCOME SUPPORT (monthly "
            "payments). Burlington states explicitly that CPP-D or the DTC alone do not qualify. "
            "Note the divergence from the REGIONAL deferral, whose gate is broader and does accept "
            "CPP-D — a family reading 'Halton disability property tax help' can easily assume one "
            "gate applies to both."),
        "typical_annual_value_low": "575", "typical_annual_value_high": "575",
        "typical_annual_value_notes": "$575 reduction on the current year's property taxes.",
        "application_lifecycle": "annual", "renewal_interval_years": "1",
        "legislation_reference": "",
        "overview_url": "https://www.burlington.ca/en/property-taxes/low-income-seniors-property-tax-rebate.aspx",
        "amount_url": "https://www.burlington.ca/en/property-taxes/low-income-seniors-property-tax-rebate.aspx",
        "eligibility_url": "https://www.burlington.ca/en/property-taxes/low-income-seniors-property-tax-rebate.aspx",
        "apply_url": "https://webforms.burlington.ca/Finance/Low-Income-Property-Tax-Program",
        "contact_url": "https://www.burlington.ca/en/property-taxes/low-income-seniors-property-tax-rebate.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "propertytaxprograms@burlington.ca; City of Burlington Tax Section, PO Box 5080, "
            "Burlington ON L7R 4G4; in person at Service Burlington, 426 Brant St. Stacks with the "
            "regional deferral (prog_halton_property_tax_increase_deferral_pwd) — they are different "
            "instruments: a municipal reduction off current taxes vs a regional deferral of future "
            "increases. The page also carries a separate low-income-seniors stream. Verified live "
            "2026-08-17 (W0); applications for 2026 are being accepted."),
        "action_url": "https://webforms.burlington.ca/Finance/Low-Income-Property-Tax-Program",
        "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "Deadline: December 31 of the current tax year.",
        "program_mechanics": (
            "Documentation: most recent (one year prior) T5007 Statement of Benefits with payments in "
            "Box 11, plus confirmation from the Ministry of Children, Community and Social Services "
            "of ODSP income support."),
    },
    {
        "program_id": "prog_burlington_accessible_parking_free",
        "name": "Free Municipal Parking for Accessible Permit Holders (City of Burlington)",
        "short_name": "Burlington Free Accessible Parking",
        "plain_language_summary": (
            "In Burlington's municipal lots and garages, a valid accessible parking permit gets you "
            "free parking for the maximum time allowed. This is worth knowing precisely because the "
            "neighbouring town does the opposite — in Oakville, accessible permit holders still have "
            "to pay in paid areas, including at Oakville Trafalgar Memorial Hospital."),
        "jurisdiction": "local_on", "serves_municipalities": "Burlington",
        "administering_tier": "city", "administering_body": "City of Burlington",
        "program_type": "discount_access", "acquisition_model": "entitlement",
        "age_min": "0", "age_max": "", "gateway_program_id": "prog_accessible_parking_permit", "is_gateway": "false",
        "is_means_tested": "false", "means_tested_on": "",
        "eligible_diagnosis_categories": "any",
        "diagnosis_gate_notes": (
            "Gated only on holding a valid Ontario Accessible Parking Permit (free to obtain, renew "
            "or replace from ServiceOntario) or a City-issued veteran permit."),
        "typical_annual_value_low": "", "typical_annual_value_high": "",
        "typical_annual_value_notes": "Free parking for the maximum time allowed, in municipal lots and garages.",
        "application_lifecycle": "one_time", "renewal_interval_years": "",
        "legislation_reference": "",
        "overview_url": "https://www.burlington.ca/en/roads-parking-and-traffic/parking-exemptions.aspx",
        "amount_url": "", "eligibility_url": "https://www.burlington.ca/en/roads-parking-and-traffic/parking-exemptions.aspx",
        "apply_url": "", "contact_url": "https://www.burlington.ca/en/roads-parking-and-traffic/parking-exemptions.aspx",
        "last_verified_date": VERIFIED, "confidence": "high",
        "notes": (
            "Burlington 905-335-7777. SOURCING TRAP found in W0 verification: this fact is stated "
            "ONLY on burlington.ca's Parking Exemptions page. The more obvious 'Parking Permits' and "
            "'Accessible Parking Permits' pages are live but do NOT carry it, so a spot-check against "
            "either would wrongly flag this row as unverifiable. Documented for municipal lots and "
            "garages; not confirmed either way for on-street meters. Oakville contrast verified: "
            "'accessible parking permit holders must still pay to park' in paid areas including "
            "downtown Oakville, Kerr Village, Bronte Village and Oakville Trafalgar Memorial Hospital."),
        "action_url": "", "appeal_window": "", "retroactive_window": "", "alt_action_urls": "",
        "funding_period_rules": "", "program_mechanics": "",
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
    print("W0 Halton batch — part 1 (municipal recreation, tax, parking)")
    append(ROOT / "data" / "programs.csv", NEW_PROGRAMS)
