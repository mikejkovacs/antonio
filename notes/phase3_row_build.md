# Phase 3 — Census-found new-row build (federal + provincial + local)

**Status:** DRAFT, 2026-06-23. This is the apply-ready content for every census-found NEW program row across all
three tiers, assembled from the Phase-2.5b census + deep-dive holding pen. **Nothing here is written to `data/`
yet** — adding `programs` rows is **served → golden-gated** ([[store-only-vs-served-gate]], [[gated-opus-run-approval]]).
This doc IS the staging surface; the actual insert + `validate_data.py` + `regenerate_artifacts.sh` + the single
paid golden run happen in the **owner-controlled Phase-3 session**.

**Sourcing of the list:** federal 5 (`phase2.5_federal_deepdive.md` §4) · provincial new (`layer1_census_grid.md`
§3) · local ~20 (`layer1_census_grid.md` §5.3). All deep-dive served-field EDITS (DTC/ODSP/ADP/etc.) are in
`phase2.5_validation_findings.md` and apply in the **same golden batch** — this doc is the NEW-ROW half.

## Conventions
- `program_id`: `prog_<slug>`; municipal rows prefix the place (`prog_peel_housing_stability`). 
- `age_max = 65` is the deliberate [[v1-population-bounds]] ceiling for adult/all-ages rows (NOT a program rule);
  child-only rows use `age_max 17`.
- `gateway_program_id`: set when access REQUIRES another program (e.g. on ODSP). `last_verified_date` = the
  census/deep-dive verification date. `confidence`: `high` if every field was source-verified; `medium` if any
  $ figure / threshold is "set annually" or awaits a Chrome-MCP (canada.ca) confirm.
- **Joins:** reuse existing `req_*` / `et_*` IDs wherever they fit (see `data/requirements.csv`,
  `data/evidence_types.csv`); new IDs only where nothing fits.
- **Verify-by-construction at apply:** after inserting, `git diff` the compact prompt SHOULD change (these are
  served) — that's expected; the golden run validates the new served surface.

## Owner decisions folded in
- **Special-needs childcare → IN + MODELED (owner, 2026-06-23): consistent across all 5 regions via 2 PROVINCIAL
  rows** (not 10 local). Reversed the initial defer. Verified structure: **Special Needs Resourcing** (P8 — one
  province-wide CWELCC program, CMSM-delivered under 5 local brands → delivery agencies as `local_resources`) +
  **Ontario Child Care Fee Subsidy** (P9 — one provincial program; disability hook = the "extra-support-needs"
  door that waives the work/school test + extends the age cap to 18) + the `int_fee_subsidy_extra_support_needs_door`
  interaction. This covers all five regions at once (it IS province-wide) — no per-CMSM duplicate rows.
- **Toronto Water + Solid Waste rebate** → **EXTEND** `prog_toronto_property_tax_relief` (one combined
  application; a separate row would mis-route). Done as a served-field edit (Local §Toronto).
- **F4 Home Buyers' Amount → ROW (owner confirmed).** Keep as a `programs` row in the DTC home cluster.
- **Disability-proof evidence → DISTINCT types, joined many-to-one (owner confirmed).** Keep
  `et_odsp_eligibility_letter` / `et_dtc_eligibility_proof` / `et_cpp_disability_proof` separate (each has
  distinct downstream reuse); express "any of these satisfies the program" by attaching multiple evidence types to
  one requirement. Do NOT collapse to a generic `et_proof_of_disability_benefit_receipt`.

---

## TIER 1 — FEDERAL (5 rows) — drafted from `phase2.5_federal_deepdive.md` §4

> ⚠ Dollar figures below are from the federal deep-dive notes; **confirm the live amounts via Chrome-MCP
> (canada.ca 403s WebFetch) at the owner-controlled apply session** — flagged `confidence: medium` accordingly.

### F1. `prog_cpp_childrens_benefit` — CPP Children's Benefit (disabled-contributor's child)
- name: Canada Pension Plan Children's Benefit (Disabled Contributor's Child) · short_name: CPP Children's Benefit
- plain_language_summary: If you get CPP Disability, your dependent child can also receive a monthly payment — for kids under 18, or 18–25 in full-time school. It's a flat monthly amount paid on top of your own CPP-D. Many families with a CPP-D parent don't realize this exists and miss it.
- jurisdiction: federal · serves_municipalities: — · administering_tier: — · administering_body: Service Canada (ESDC)
- program_type: income_support · acquisition_model: entitlement
- age_min: 0 · age_max: 25 · gateway_program_id: prog_cpp_d · is_gateway: false
- is_means_tested: false · means_tested_on: — · eligible_diagnosis_categories: — (gate is the parent's CPP-D)
- diagnosis_gate_notes: Not gated on the child's health — eligibility flows from a parent receiving CPP Disability. Child must be under 18, OR 18–25 in full-time attendance at a recognized school/university. Natural/adopted/in-care child. Max two children's benefits per child.
- typical_annual_value_low: 3600 · high: 3600 · notes: Flat-rate monthly, indexed annually (full rate for under-18 & 18–25 full-time; half rate for 18–25 part-time). CONFIRM current monthly rate from the CPP payment-amounts table (~$300/mo range). [medium]
- application_lifecycle: periodic · renewal_interval_years: 1 (student re-attestation) · legislation_reference: Canada Pension Plan (R.S.C. 1985, c. C-8)
- overview/eligibility/apply_url: canada.ca CPP children's benefit page (`cpp-childrens-benefit.html`) · action_url: MSCA; ISP1400/ISP1402 (student) + proof of enrolment
- appeal_window: CPP reconsideration → Social Security Tribunal (same as CPP-D) · retroactive_window: up to 12 months back-pay (11 + month of application)
- notes: Apply WITH the parent's CPP-D application (don't wait for approval). Paid to the disabled contributor if child <18 & living with them; directly to the child if 18–25. Stops the month after 18 (if not in school) / 25 / death. confidence: medium
- JOINS: req_applicant_dob, req_proof_of_ontario_residency (or federal residency), req_caregiver_supports_dependant; gateway proof = CPP-D entitlement (new evidence `et_cpp_d_benefit_notice`? — or reuse et_cpp_d_application_package). Student: proof-of-enrolment (new `et_proof_of_full_time_enrolment`).

### F2. `prog_rmes` — Refundable Medical Expense Supplement (line 45200)
- name: Refundable Medical Expense Supplement · short_name: RMES
- plain_language_summary: A refundable tax credit that tops up the medical-expense deduction for lower-income working people with disability/medical costs — refundable means you get cash even if you owe no tax. Claimed on your return on top of the medical expenses or disability-supports you already deduct.
- jurisdiction: federal · administering_body: CRA
- program_type: tax_credit (refundable) · acquisition_model: entitlement
- age_min: 18 · age_max: 65 · gateway_program_id: — · is_means_tested: true · means_tested_on: family
- eligible_diagnosis_categories: — · diagnosis_gate_notes: Not diagnosis-gated; built on having claimed the disability-supports deduction (line 21500) OR medical expenses (line 33200). 18+, Canadian resident all year.
- typical_annual_value_low: 0 · high: 1500 · notes: Max ~$1,500 (2025); = lesser of $1,500 and 25% of eligible expenses, reduced by 5% of family net income over ~$32,000; phases out by AFNI ~$63,374. Requires working income ≥ ~$4,390. CONFIRM 2025/2026 figures on the Federal Worksheet. [medium]
- application_lifecycle: annual · legislation_reference: Income Tax Act s.122.51
- overview/eligibility_url: canada.ca line 45200 · apply_url: filed on the T1 return (Federal Worksheet)
- appeal_window: CRA Notice of Objection (90 days) · retroactive_window: via T1 adjustment (10-yr)
- notes: Refundable — real cash for low-income disabled workers with no tax owing. confidence: medium
- JOINS: req_tax_return_filed, req_financial_eligibility; evidence et_cra_notice_of_assessment, et_consumer_receipts_invoices.

### F3. `prog_mhrtc` — Multigenerational Home Renovation Tax Credit (line 45355)
- name: Multigenerational Home Renovation Tax Credit · short_name: MHRTC
- plain_language_summary: A refundable credit of up to $7,500 for building a self-contained secondary unit so a DTC-eligible adult (or a senior) can live with family. Claimed on your tax return for the year the renovation is finished. Sits beside HATC and the provincial/municipal home-modification programs.
- jurisdiction: federal · administering_body: CRA
- program_type: tax_credit (refundable) · acquisition_model: entitlement
- age_min: 18 · age_max: 65 · gateway_program_id: prog_dtc (DTC-eligible-adult path) · is_means_tested: false
- eligible_diagnosis_categories: — · diagnosis_gate_notes: Qualifying individual = 65+ OR 18–64 and DTC-eligible. Claimant = an "eligible individual" relative building the secondary unit. The unit must be for the qualifying individual to live in.
- typical_annual_value_low: 0 · high: 7500 · notes: 15% × up to $50,000 qualifying expenses = max $7,500 refundable (2023+ tax years). Expenses already claimed under METC or HATC cannot be double-claimed here. [medium]
- application_lifecycle: one_time · legislation_reference: Income Tax Act s.122.92 · forms: Schedule 12
- overview/eligibility_url: canada.ca line 45355 · apply_url: T1 + Schedule 12
- notes: thin-where-real; home-modification-adjacent (DTC home cluster with HATC/HVMP). confidence: medium
- JOINS: req_dtc_approval_status (or qualifying-individual age), req_tax_return_filed; evidence et_dtc_approval_notice, et_consumer_receipts_invoices. Interaction: `int_mhrtc_no_double_claim_metc_hatc`.

### F4. `prog_home_buyers_amount` — Home Buyers' Amount (line 31270)
- name: Home Buyers' Amount · short_name: Home Buyers' Amount
- plain_language_summary: A non-refundable tax credit worth up to ~$1,500 on a home purchase. The usual first-time-buyer rule is WAIVED for a person with a disability (DTC-eligible) — or for someone buying a more-accessible home for a DTC-eligible relative who will live in it.
- jurisdiction: federal · administering_body: CRA
- program_type: tax_credit · acquisition_model: entitlement
- age_min: 0 · age_max: 65 · gateway_program_id: prog_dtc · is_means_tested: false
- eligible_diagnosis_categories: — · diagnosis_gate_notes: First-time-buyer requirement waived where the buyer (or a related occupant) is DTC-eligible and the home is more accessible/suitable; principal residence within 1 year. Links Form T2201.
- typical_annual_value_low: 0 · high: 1500 · notes: $10,000 amount × 15% = ~$1,500 federal (2025). Splittable among eligible co-purchasers. [medium]
- application_lifecycle: one_time · legislation_reference: Income Tax Act s.118.05
- overview/eligibility_url: canada.ca line 31270 · apply_url: T1 return
- notes: DTC-cluster companion. **ROW (owner confirmed 2026-06-23)** — parallels HATC/MHRTC. confidence: medium
- JOINS: req_dtc_approval_status; evidence et_dtc_approval_notice. (If collapsed → interaction `int_dtc_waives_home_buyers_first_time_rule` instead of a row.)

### F5. `prog_excise_gas_refund` — Excise Gasoline Tax Refund (Form XE8)
- name: Federal Excise Gasoline Tax Refund Program · short_name: Excise Gas Refund
- plain_language_summary: A small refund of part of the federal excise tax on gasoline for a person with a permanent mobility impairment who can't safely use public transit. Niche and modest, but disability-specific — claimed with Form XE8.
- jurisdiction: federal · administering_body: CRA
- program_type: tax_credit (refund) · acquisition_model: entitlement
- age_min: 0 · age_max: 65 · gateway_program_id: — · is_means_tested: false
- eligible_diagnosis_categories: physical_disability · diagnosis_gate_notes: Permanent mobility impairment such that the person cannot safely use public transit (certified). Disability-specific.
- typical_annual_value_low: 0 · high: 0 · notes: Small per-litre refund (rate on Form XE8); value is modest. thin-where-real. [medium]
- application_lifecycle: periodic · legislation_reference: Excise Tax Act
- overview/eligibility/apply_url: canada.ca Form XE8 page · action_url: Form XE8
- notes: front-and-centre on the federal disability hub despite small $. confidence: medium
- JOINS: req_functional_impact_description (mobility); evidence et_health_professional_disability_letter.

---

## TIER 2 — PROVINCIAL new rows (9) — modeled + verified 2026-06-23 (WebFetch, ontario.ca/oifn.ca)

> Fields not shown follow conventions (jurisdiction provincial_on; last_verified 2026-06-23). "—" = blank/N/A.

### P1. `prog_special_diet_allowance` — Special Diet Allowance (SDA) [confidence high]
- name: Special Diet Allowance · short: Special Diet Allowance (SDA) · program_type: income_support · acquisition_model: entitlement (mandatory-if-qualify)
- age 0–65 · gateway_program_id: prog_odsp (also OW — note) · is_means_tested: true · means_tested_on: income_and_assets · eligible_diag: any
- diagnosis_gate_notes: Gated by a medical condition on the Special Diets Schedule (e.g. diabetes, hypertension, dialysis, celiac, malabsorption/wasting), confirmed by an approved health professional (MD/NP/RD/midwife). Products covered by ODB can't also be claimed. Add-on for people already on ODSP/OW.
- value: up to $250/mo per benefit-unit member; per-condition $ fixed by the Schedule (low double-digits common; stacks toward $250). low/high illustrative 300/3000 — notes say "illustrative, not published."
- application_lifecycle: periodic · renewal 1 · legislation: Ontario Disability Support Program Act, 1997 (O.Reg 222/98 ss.25,30(1)4,33); Ontario Works Act, 1997 (OW path)
- urls: ontario.ca ODSP directive **6.4 Special Diet** (`/document/ontario-disability-support-program-policy-directives-income-support/64-special-diet`); OW directive 6.6 (alt_action_urls)
- action_url: Form **3111E/3112F** (forms.mgcs.gov.on.ca) · appeal: Internal Review 30 days → SBT · retroactive: from 1st of month the form is received
- funding_period_rules: authorized 6/12 mo (or indefinite-with-review) per the professional; review begins 90 days pre-expiry · program_mechanics: ask the ODSP/OW caseworker to add it; approved health professional completes 3111E; added to monthly payment.

### P2. `prog_mandatory_special_necessities` — Mandatory Special Necessities (MSN) [confidence high]
- name: Mandatory Special Necessities · short: Mandatory Special Necessities (MSN) · program_type: reimbursement_funding · acquisition_model: entitlement (mandatory)
- age 0–65 · gateway_program_id: prog_odsp (also OW) · is_means_tested: true · means_tested_on: income_and_assets · eligible_diag: any
- diagnosis_gate_notes: No fixed diagnosis list. Covers, when verified by an approved health professional: (1) medical transport to recurring treatment ≥$15/mo; (2) diabetic supplies; (3) surgical/dressing supplies; (4) incontinence supplies. Cost must not be reimbursable from any other source.
- value: highly variable; **per-category $ maximums NOT published** (directive = "most economical cost") — left blank, not fabricated. Transport $15/mo floor; out-of-town meals $5/$8/$15, accommodation ~$180–290/night by region.
- application_lifecycle: ongoing_reimbursement · legislation: ODSP Act 1997 s.21(2)3 (O.Reg 222/98 s.44(1)1.iii)
- urls: ontario.ca ODSP directive **9.12** (`/912-mandatory-special`) — ⚠ NOT 6.2 (that 404s); MSN Schedule of benefits (alt) · action_url: Form **ON00646E/F**
- appeal: Internal Review 30 days → SBT · program_mechanics: approved professional verifies need on ON00646E; caseworker authorizes "pay direct" (supplier bills ODSP) or adds to monthly payment; transport claimed monthly ≥$15.

### P3–P6. Early-childhood cluster (all: provincial_on · direct_service · entitlement · free, $0 value · not means-tested · self-referral, no doctor referral · MCCSS · legislation CYFSA 2017 · last_verified 2026-06-23 · confidence high)
| program_id | name | age | eligible_diag | gate (≤400) | overview_url |
|---|---|---|---|---|---|
| `prog_infant_hearing` | Infant Hearing Program (IHP) | 0–6 | physical_disability;sensory | Universal newborn screening (no gate); audiology + language-development services for Refer/at-risk/hearing-loss. | ontario.ca/page/infant-hearing-program |
| `prog_blind_low_vision_ei` | Blind-Low Vision Early Intervention (BLV) | 0–6 | physical_disability;sensory | For children diagnosed blind / low vision (vision diagnosis is the gate; first eye exam ~6 mo). No doctor referral. | ontario.ca/page/blind-low-vision-early-intervention-program |
| `prog_preschool_speech_language` | Preschool Speech and Language Program (PSL) | 0–6 | any;communication | Concern-based, NO diagnosis: register if you have concerns about speech/language. No doctor referral. | ontario.ca/page/preschool-speech-and-language-program |
| `prog_icdp` | Infant and Child Development Program (ICDP) | 0–6 | developmental_disability | Children with/at risk of developmental delay; NO medical diagnosis or referral required; concern/functional-needs entry. | ontario.ca/page/infant-child-development-program  ⚠ (no "and"; the "infant-and-child" slug 404s) |
- mechanics (all): self-referral to the regional lead agency / SmartStart Hub (ICDP also via OAICD directory oaicd.ca); no fee. Delivery agencies (ErinoakKids/Surrey Place/Holland Bloorview/CTN + ~13 IHP/~12 BLV/~27 PSL leads) already modeled as local_resources — these are the PROGRAM rows.
- IHP-only proposed evidence: `et_newborn_hearing_screen_result` (pathway artifact, not an eligibility proof).

### P7. `prog_independent_facilitation` — Independent Facilitation (IndFac) [confidence medium]
- name: Independent Facilitation · short: IndFac · program_type: reimbursement_funding · acquisition_model: discretionary
- age 18–65 · gateway_program_id: prog_passport_full (FUNDING route, not a gate to exist) · is_means_tested: false · eligible_diag: developmental_disability
- diagnosis_gate_notes: No gate to engage a facilitator privately. To pay via Passport: must meet Passport eligibility (DD determined by a psychologist + DSO confirmation).
- value low/high 0/2500: facilitator rates vary / self-pay possible; Passport allocates up to ~$2,500 person-directed-planning (CONFIRM cap in live Passport guidelines — sourced via search, not line-by-line).
- legislation: — (Passport route = SIPDDA 2008) · overview_url: oifn.ca · amount_url: ontario.ca Passport guidelines · apply_url: oifn.ca "Find an Independent Facilitator"
- notes: ongoing relationship-based person-directed planning; OIFN maintains the facilitator directory; pay self or from Passport's person-directed-planning category. Interaction: `int_independent_facilitation_passport_funded`.

### P8. `prog_special_needs_resourcing` — Special Needs Resourcing (child-care inclusion support) [confidence high]
- name: Special Needs Resourcing (Child Care Inclusion Support) · short: SNR · program_type: direct_service · acquisition_model: discretionary_allocation
- age 0–12 · is_means_tested: false · eligible_diag: any · administering_tier: — (CMSM-administered; note in body) · administering_body: Ministry of Education (CWELCC), administered by each CMSM/DSSAB
- diagnosis_gate_notes: NO diagnosis required. Functional gate — a child enrolled in (or about to start) licensed child care who needs extra support to participate. Agencies serve children identified as needing extra support, not only those with a formal diagnosis.
- value: $0 to families — free in-kind service (resource consultant / inclusion facilitator, staff coaching, inclusion planning, sometimes enhanced staffing/equipment). CMSM-allocated from the CWELCC envelope; no per-family figure published.
- application_lifecycle: ongoing_reimbursement (service) · legislation: Child Care and Early Years Act, 2014 (CWELCC funding guidelines) · overview_url: ontario.ca/page/child-care-and-early-years
- action_url: — (the licensed child-care program refers the child to the local inclusion agency; NOT a family application) · appeal/retroactive: N/A
- **ONE province-wide row (NOT 5 per-CMSM).** Local delivery brands (→ local_resources): Hamilton = Community Living Hamilton (+ASCY); Toronto = "Every Child Belongs"; Peel = "PIRS" (ErinoakKids + BCCL + CLM + EveryMind); Halton = Children's Developmental Services + ErinoakKids; York = "Inclusion Support Services" delivered **directly by York Region C&HS** (in-house — the one different delivery model; York age cap birth–13).
- joins: req_proof_of_ontario_residency (non-mandatory); the child-care program's referral satisfies the application step. **NO disability-proof requirement** (no diagnosis needed). Not means-tested → no financial requirement.

### P9. `prog_child_care_fee_subsidy` — Ontario Child Care Fee Subsidy [confidence high]
- name: Ontario Child Care Fee Subsidy · short: Fee Subsidy · program_type: income_support · acquisition_model: entitlement
- age 0–17 · is_means_tested: true · means_tested_on: family · eligible_diag: any · administering_body: Ministry of Education, administered by each CMSM/DSSAB
- diagnosis_gate_notes: Income-tested; disability not required for the base subsidy. **The disability hook = the "extra-support-needs" door:** an extra support need of the CHILD or a PARENT is a qualifying activity that WAIVES the usual work/school requirement AND extends the age cap from <13 to <18. No formal diagnosis mandated (CMSM assesses the support need).
- value: fee minus the family contribution (provincial formula: $0 if adjusted family net income <$20k; 10% of income $20–40k; +20% above $40k). No fixed figure.
- application_lifecycle: annual · renewal 1 · legislation: Child Care and Early Years Act, 2014 (fee-subsidy regulation) · overview/apply_url: ontario.ca/page/child-care-subsidies (intake via each CMSM)
- appeal: set by each CMSM (local review) · retroactive: generally from approved start; CMSM-set
- joins: req_proof_of_ontario_residency, req_financial_eligibility (et_cra_notice_of_assessment), req_municipal_program_application; **disability door** = non-mandatory req_proof_of_child_disability_functional_needs ← et_health_professional_disability_letter (or et_iprc_statement_of_decision for an older child), `is_mandatory=false`, applies-when "qualifying via the extra-support-needs door."
- **New interaction** `int_fee_subsidy_extra_support_needs_door` (kind eligibility_door): the extra-support-needs door waives the work/school activity test + extends the age cap to 18 — the disability route into an otherwise income-and-activity-tested program. Pairs with SNR (SNR = "is the support funded", subsidy door = "is the fee covered").

**Provincial joins:** mostly reuse req_proof_of_ontario_residency, req_proof_of_substantial_disability (SDA/MSN via ODSP), req_financial_eligibility, req_proof_of_child_disability_functional_needs (BLV/ICDP/fee-subsidy-door — NOT IHP/PSL which are concern-based, NOT SNR which needs no diagnosis), req_proof_of_developmental_disability (IndFac). Evidence reuse et_odsp_eligibility_letter, et_health_professional_disability_letter, et_proof_of_residency_document, et_cra_notice_of_assessment, et_iprc_statement_of_decision. **New evidence proposed:** et_special_diet_schedule_form (3111E), et_msn_application_form (ON00646E), et_ow_eligibility_letter, et_newborn_hearing_screen_result. **New interaction rows:** SDA↔ACSD special-diet no-double-dip; SDA↔ODB exclusion; MSN↔ADP (ADP is primary payer); IndFac↔Passport (funding source); **int_fee_subsidy_extra_support_needs_door**.
**local_resources updates for SNR:** extend `administers_programs` on Community Living Hamilton + ErinoakKids to include `prog_special_needs_resourcing`; extend the York Region C&HS resource (in-house ISS/EIS delivery); add a Toronto "Every Child Belongs" anchor + a Halton Children's Developmental Services anchor if not present (thin-where-real — one anchor per region, not the full agency roster).

---

## TIER 3 — LOCAL new rows (18) + 1 EXTEND — modeled + verified 2026-06-23 (WebFetch, municipal)

> All: jurisdiction local_on · last_verified 2026-06-23 · age_max 65 (V1 bound). Most reuse
> req_proof_of_municipal_residency / req_financial_eligibility / req_municipal_program_application (+
> req_proof_of_disability_status_municipal where an ODSP/DTC gate applies; + req_proof_of_home_ownership_occupancy
> + req_accessibility_modification_need for the reno/tax rows). Evidence reuse et_cra_notice_of_assessment,
> et_proof_of_residency_document, et_odsp_eligibility_letter, et_health_professional_disability_letter,
> et_ot_assessment_hvmp.

### Hamilton (2) — single-tier city · administering_tier city
- `prog_hamilton_adult_dental_clinic` — Hamilton Public Health Adult Dental Clinic · direct_service · discretionary_allocation · age 18–64 · means-tested household_income · diag any (low-income uninsured hook). FREE service ($ blank). 3 clinics; apply via Public Health Dental Clinic form → clinic books. URL hamilton.ca/.../dental-health/adult-seniors-dental-health. **confidence medium** (city page JS-shell; corroborated via redbook/hnhbhealthline). New evidence: et_proof_of_no_dental_insurance.
- `prog_hamilton_housing_emergency_fund` — Hamilton Housing Emergency Fund · income_support · discretionary_allocation · age 18–64 · means-tested household_income · diag any (ODSP/OW named stream). One-time last-month-rent/arrears; cap by household size over rolling 24-mo (table on app sheet — $ blank). Eligibility: housing cost ≤95% income. ⚠ **URL correction:** live path `.../housing-shelter/housing-supports/housing-emergency-fund` (the `/housing/financial-help-housing/` path 404s). Intake via Hamilton Housing Help Centre. **confidence medium.** New evidence: et_arrears_or_eviction_proof.

### Toronto (3 new rows + 1 EXTEND) — single-tier city · administering_tier city
- `prog_toronto_hardship_fund` — Toronto Hardship Fund · reimbursement_funding · discretionary_allocation · age 18–64 · means-tested household_income · diag any. Discretionary eyeglasses/dental/meds/medical-items (walkers/hearing-aids/beds) for those **NOT on OW/ODSP/EA**, any immigration status. $ unpublished. Apply 416-338-8888 (TESS). confidence medium.
- `prog_toronto_tess_medical_items` — Toronto Medical Items, Devices & Supplies (TESS) · reimbursement_funding · discretionary_allocation · age 18–64 · means-tested household_income · diag physical_disability. Mobility/hearing/prosthetics/respiratory/incontinence/beds/communication aids; OW/ODSP + low-income non-recipients. **Covers the ADP 25% co-pay** (high-value join → prog_adp). Institutional residents excluded. application_lifecycle ongoing_reimbursement. confidence medium.
- `prog_toronto_rent_bank` — Toronto Rent Bank · income_support · discretionary_allocation · age 18–64 · means-tested household_income · diag any. **Grant** up to $5,000 arrears + deposit help, for renters **NOT on social assistance** (on-assistance → HSF). Delivered by Neighbourhood Information Post. apply applicant.torontorentbank.ca. **confidence high.** ⚠ ROUTING FORK: Rent Bank (not-on-assistance) vs HSF (on-assistance) — model both directions. New evidence: et_arrears_or_eviction_proof.
- **EXTEND `prog_toronto_property_tax_relief` (NOT a new row)** → rename to "Toronto Property Tax, Water & Solid Waste Relief Program"; one combined application covers tax cancellation/deferral + water rebate (2026 ≈30% off Block 1, ~$1.4589/m³, <400 m³) + solid-waste rebate (set with annual bin fees — $ blank). Combined income ≤ **$62,000** (eff 2026-01-01); under-65 disability path = ODSP/CPP-D/WSIB/private-disability; annual, deadline Nov 2; acquisition_model entitlement. ⚠ **URL fix:** `.../property-tax/property-tax-water-solid-waste-relief-and-rebate-programs/property-tax-and-utility-relief-program/` (bare `/property-tax-and-utility-relief-program/` 404s). *(This is a SERVED-field edit — batches with the deep-dive served edits.)*

### Peel (5) — two-tier (Region + cities)
- `prog_peel_housing_stability` — Peel Housing Stability · REGION · serves Mississauga|Brampton|Caledon · income_support · discretionary_allocation · means-tested family · diag — (income/need). One-time rent+utility arrears; "not guaranteed — based on need." $ unpublished. apply peelregion.ca/.../help-housing. confidence high. ⚠ peelregion.ca 301s https→http.
- `prog_peel_renovates` — Peel Renovates (Homeowner Renovation Assistance) · REGION · reimbursement_funding · discretionary_allocation · means-tested family · diag physical_disability|any (accessibility renos). ⚠ **confidence LOW — live Region page 404s on every path; $15K/$60K/home-value-cap figures are aggregator-sourced, UNVERIFIED, left blank.** Phone-verify 905-793-9200 before ship; layer1-refresh trigger.
- `prog_peel_property_tax_rebate_pwd` — Peel Property Tax Rebate (PWD/ODSP) · REGION (lower-tier tax depts administer) · reimbursement_funding · entitlement · age max 65 · gateway prog_odsp · means-tested income · diag any. Annual rebate; amount "set by Council" ($ blank); ≥1-yr ownership; deadline Dec 31; reapply yearly. confidence high.
- `prog_peel_disability_additional_benefits` — Peel Disability Additional Benefits · REGION · reimbursement_funding · discretionary_allocation · gateway prog_odsp · means-tested income · diag physical_disability|any. ODSP last-resort top-up: grab bars/lifts/commodes/hearing aids/helmets/dental/equipment; **exhaust ADP/March of Dimes/VON/CNIB first**. $ unpublished. confidence high. Join → prog_adp (primary payer).
- `prog_caledon_support_inclusion` — Caledon Recreation Support & Inclusion · CITY Caledon · direct_service · discretionary_allocation · not means-tested · diag any. Free PSW drop-in admission, on-request inclusion staff (2-wk notice), universal change rooms. **Caledon runs NO own fee-subsidy** (routes to Region/BCCL/CCS — routing knowledge). confidence high.

### Halton (3 new rows; HARP = OUT) — two-tier (all Region-tier)
- `prog_halton_lifa` — Halton Low-Income Financial Assistance (LIFA) · reimbursement_funding · discretionary_allocation · age max 65 · means-tested income · diag any. Halton's discretionary disability/health benefit. **Verified per-item maxes:** bath aids $500, orthotics $350, meds $500, custom footwear $2,000, hospital bed $3,000 (bariatric $3,600), car seat $150, booster $125, crib $250; eyeglasses/lifts/ADP-top-ups covered (amount unpublished). **Pre-approval mandatory — no reimbursement for pre-approval purchases.** Apply via Halton 311. confidence high.
- `prog_halton_housing_stability_fund` — Halton Housing Stability Fund · income_support · discretionary_allocation · means-tested family · diag — (general housing). One-time rent/utility arrears, last-month-rent, moving/storage, furniture (if unhoused) + case management. Asset caps $5K single/couple / $10K families; **LEAP-first for utilities**; 14-day doc-upload deadline. 2,234 households (2024). apply one.halton.ca/311. confidence high. New evidence: et_landlord_or_utility_arrears_notice.
- `prog_halton_property_tax_increase_deferral_pwd` — Halton Property Tax Increase Deferral (PWD) · income_support · entitlement · age max 65 · means-tested family · diag physical_disability|any. Interest-free deferral of the annual tax INCREASE; disability proof = ODSP/CPP-D/private-insurer **OR DTC-eligible**; ⚠ **income ≤ $69,500 (CORRECTED from the stale $43,200)**; apply to LOCAL municipal tax office within 45 days of final bill; annual; lien ≤75% CVA, repayable on sale. legislation: Halton By-law 21-26; Municipal Act 2001 s.319. confidence high.
- ⊘ **`prog_halton_harp` — NOT SHIPPED (OUT).** HARP / PWD Ontario Renovates is **discontinued** (live page 404s; absent from all halton.ca housing pages; partner org states "no longer running"). Carry as routing knowledge (route to HVMP/March of Dimes, HATC/MHRTC, ADP) + quarterly refresh trigger. Do NOT create a row.

### York (5) — two-tier (4 Region + 1 city)
- `prog_york_homemakers_services` — York Region Homemakers Services · REGION · direct_service · discretionary_allocation · age max 65 (no min) · means-tested income · diag any. In-home light housekeeping/meals/laundry for the "temporarily or permanently ill or disabled" + financial need. Fee scaled to income (schedule unpublished). Access York 1-877-464-9675. confidence high.
- `prog_york_home_repair_program` — York Region Home Repair Program · REGION · reimbursement_funding · discretionary_allocation · means-tested income · diag physical_disability. ⚠ **NOT "Ontario Renovates"** — York's OWN **grant** (not loan), base **$5,000**, accessibility mods + critical repairs; home-value cap ~$400k+5% / income ~2×LICO (indexed — current $ unpublished). Continuous intake; **pre-approval before work**. confidence medium. *(The $50k forgivable-loan figure online is the unrelated housing-PROVIDER stream — exclude.)*
- `prog_york_property_tax_deferral_pwd` — York Region Property Tax Deferral (PWD) · administering_tier city (lower-tier tax offices) · income_support · entitlement · age max 65 · gateway prog_odsp · means-tested family · diag any. Interest-free deferral of the annual increase; disability = **DTC-eligible** (ODSP slip accepted); **income ≤ $23,000 (1-person) / ≤ $40,000 (2+)**; deadline Sept 30; repaid on sale (spousal transfer exempt). confidence high.
- `prog_york_yrt_support_person_card` — YRT Support Person Assistance Card · REGION · direct_service · entitlement · not means-tested · diag any. Free fare for 1 support person (YRT/Viva + Mobility On-Request); Part B by a regulated health professional; valid 10 yr (16+)/5 yr (<16); mail-in. ⚠ URL fix `/en/schedules-and-maps/support-person-assistance-card.aspx`. confidence high.
- `prog_east_gwillimbury_fair_eg` — East Gwillimbury "FAIR EG" Fee Assistance · CITY East Gwillimbury · reimbursement_funding · discretionary_allocation · means-tested family · diag — (income; disability access hook via Specialized Swim). Sliding-scale rec/aquatics/older-adult subsidy (% unpublished). The 6th-of-9 York municipal subsidy. ⚠ URL fix `/en/living-in-eg/fee-assistance-program.aspx`. confidence high.

---

## New requirement / evidence IDs to create at apply (consolidated, deduped)
**Evidence (new `et_*`):** et_special_diet_schedule_form · et_msn_application_form · et_ow_eligibility_letter · et_newborn_hearing_screen_result · et_proof_of_no_dental_insurance · et_arrears_or_eviction_proof (reused by Hamilton HEF + Toronto Rent Bank + existing HSF) · et_landlord_or_utility_arrears_notice (Halton HSF — likely MERGE with et_arrears_or_eviction_proof; pick one) · et_dtc_eligibility_proof + et_cpp_disability_proof (or one generic `et_proof_of_disability_benefit_receipt` covering ODSP/CPP-D/private/DTC — **owner convention call**) · et_property_tax_bill_or_deed (optional — for req_proof_of_home_ownership_occupancy; or reuse et_proof_of_residency_document).
**Requirement (new `req_*`):** none required — existing reusable set covers all rows. (Possible future: a "transit-network eligibility (no residency proof)" requirement for the YRT card — deferred, don't create one-off.)
**New interaction rows (served):** SDA↔ACSD (special-diet no-double-dip) · SDA↔ODB (exclusion) · MSN↔ADP (ADP primary) · IndFac↔Passport (funding source) · Toronto TESS↔ADP (pays the 25% co-pay) · Toronto Rent Bank↔HSF (on/off-assistance fork) · Peel DAB↔ADP (exhaust-first) · MHRTC↔METC/HATC (no double-claim) · F4 Home Buyers'↔DTC (waiver) [if kept as interaction not row].

## Corrections captured (don't re-litigate)
1. **Halton HARP → OUT** (discontinued). 2. **York Home Repair ≠ Ontario Renovates** (own $5k grant; the $50k figure is the housing-provider stream). 3. **Halton tax-deferral income = $69,500**, not $43,200. 4. **MSN directive = 9.12**, not 6.2. 5. **Toronto water/solid-waste = EXTEND** the existing property-tax row, not a new row. 6. **Caledon has no own fee-subsidy** (the Support & Inclusion row is the real Caledon entry). 7. **Peel Renovates page 404s → confidence LOW**, $ figures unverified (phone-verify before ship). 8. Several **URL fixes** (Hamilton HEF, Toronto property-tax, YRT card, FAIR EG, ICDP slug).

## Final tally + apply plan
- **NEW program rows: 32** = 5 federal + **9 provincial** (incl. SNR + Fee Subsidy) + 18 local. **+1 served-field
  EXTEND** (Toronto property-tax→+water/waste). **+local_resources updates** (attach SNR delivery agencies). **1 OUT**
  (Halton HARP). **3 LOW/medium-confidence to phone-verify before ship:** Peel Renovates (low), York Home Repair
  (medium $), federal figures (Chrome-MCP confirm). Childcare deferral RESOLVED → IN (2 provincial rows).
- **Apply sequence (owner-controlled Phase-3 session, golden-gated):** (1) add the new `programs` rows + new `requirements`/`evidence_types`/`program_requirement_evidence`/`program_interactions` rows + the Toronto extend; (2) apply ALL queued deep-dive served-field edits from `phase2.5_validation_findings.md` in the same batch; (3) `validate_data.py` → `regenerate_artifacts.sh`; (4) update the frozen-prompt coverage prose (program counts + municipalities — see [[prompt-coverage-sync]]); (5) the single paid golden run validates answer-design against the final data ([[gated-opus-run-approval]] — owner go-ahead + spend estimate first).
- **Gate:** every row here is SERVED → nothing applied until that owner-controlled session. This doc + the findings queue + census grid §3/§5 are the complete input.
