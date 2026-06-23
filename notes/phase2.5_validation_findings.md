# Phase 2.5 — toolkit validation findings (SSAH + ODSP deep-dives)

**Status:** 2026-06-22. Two **report-only** validation runs of the `layer1-program-deepdive` skill (the first
real outputs of what will become the conviction sweep). **Nothing applied** — captured here so the verified work
isn't lost and feeds the eventual sweep / the Phase-3 golden batch. Full artifacts are in the session transcript.

## Skill verdict: PASS (both)
- **SSAH** — the skill *found a real bug*: a **fabricated `typical_annual_value` of $1,000–$7,000** in our
  served data (the authoritative source publishes NO SSAH amount — it's discretionary). Plus the expected #6/#9
  store-only gaps. Caught a fabrication on its first run — the exact failure mode the toolkit exists to kill.
- **ODSP** — confirmed our data is **strong (nothing wrong/stale)**; surfaced high-value *additive* gaps. It
  correctly anchored to the **policy directives**, not the landing page.

## SSAH (`prog_ssah`) — findings to action later

**SERVED (golden-gated — queue):**
- 🔴 **Remove the fabricated value.** `typical_annual_value_low/high` 0/7000 → blank (N/A);
  `typical_annual_value_notes` → "Amount NOT published; discretionary, per assessed need + available budget;
  not income-tested." Also strip the "$1,000–$7,000" from interaction `int_ssah_capped_no_means_test`. **High
  priority — it's a fabrication in the live prompt.**
- `notes`/`diagnosis_gate_notes`: add CAS-ineligibility, "lives separately w/o other gov-funded residential
  services," infant re-assessment ~age 6, the 1-year claim-deadline trap, therapy/psychoed/ADP excluded.
- `alt_action_urls` (verify gate): TPON portal `tpon.gov.on.ca/indiv/#/ssah` + `mydirectplan.com/ssah/`.

**STORE-ONLY (apply in the sweep, gate-free):**
- `program_mechanics`: self-managed vs agency-managed; SAO/direct-deposit (30 bd); receipts must show
  provider+dates+total; **debit/credit-card receipts NOT accepted**; respite worker signs the expense form.
- `funding_period_rules`: fiscal Apr 1–Mar 31; expense deadline = 1 year from Funding End Date; no carryover.
- `fund_spend_catalog`: expand `spend_ssah_pay_family_member` with the who-can't-be-paid list (parents/
  step-parents/spouses, under-18, grandparents-as-primary-caregiver + the signed respite-worker attestation).

## ODSP (`prog_odsp`) — findings to action later

**SERVED (golden-gated — queue):**
- `action_url` (online apply / SADA) + `alt_action_urls` (phone 1-888-999-1142). **GATE CORRECTION
  (2026-06-22):** `action_url`/`alt_action_urls` are **store-only** columns (not in `COMPACT_FIELDS` —
  confirmed against `scripts/build_alpha_context.py`), so these are NOT golden-gated and can be written
  gate-free. Deferred from the 2026-06-22 federal block only because the exact SADA apply URL wasn't captured
  as a verified string — apply store-only during the provincial sweep once the URL is confirmed on ontario.ca.
- **Extended Health Benefit + Transitional Health Benefit** as new `program_interactions` rows — "leaving ODSP
  for work doesn't instantly end drug/dental/vision coverage." **High value** (top live-query fear). Recommend
  top of the Phase-3 batch.
- New interaction rows: Mandatory Special Necessities (medical transport ≥$15/mo), Pregnancy/Breastfeeding
  Nutrition ($40/$50/mo), Guide Dog ($84/mo) — OR model as `fund_spend_catalog` (store-only). Pick one home.
- `program_requirement_evidence` notes: expand the DDP practitioner roster (HSR vs ADLI lists).
- `typical_annual_value_notes`: add double-disabled couple basic ($1,613) + shelter-by-size table.

**Honest N/As (don't re-chase):** DDP-completion practitioner fee (not in Directive 1.2); "who-can-be-paid"
N/A for ODSP (income support, not a fund); no published decision-turnaround SLA (the prose "15 bd / 90-day
decision" is soft — don't present as a guarantee).

**Refresh note:** ODSP policy-directive URL slugs are short-numbered (`/12-disability`, `/132-appeals`) —
navigate from the directives index; first-guess slugs 404.

## Cross-program data-quality flag
`legislation_reference = "Ministry of Children"` is a placeholder (not a statute) on SSAH, ACSD, OAP, Enhanced
Respite — a column-wide cleanup candidate for a future refresh pass.

---

# Federal deep-dive block (DTC / CDB / RDSP) + census-found rows — SERVED queue (2026-06-22)

Sourced via Chrome-MCP (canada.ca) in the Phase-2.5b federal block. Full review artifact:
`notes/phase2.5_federal_deepdive.md`. **Store-only findings already applied in the sweep batch** (see that
doc + the commit); the items below are the **SERVED (golden-gated)** findings for the single Phase-3 batch.

## DTC (`prog_dtc`) — SERVED

**WRONG/STALE → fix:**
- 🔴 **`requirements.csv` → `req_functional_impact_description.notes`:** replace "takes 3x longer" with the
  current Folio ¶2.13 standard: *"takes an inordinate amount of time — significantly more time than is usually
  required by people without the impairment; CRA treats it as a question of fact (no fixed multiplier)."* Keep
  the "all or substantially all of the time (≥90%)" and "12+ months" phrasing (those are correct).
- ⚠ **`programs.csv` → `prog_dtc.typical_annual_value_notes` + `notes`:** re-label the **$10,138 base /
  $5,914 supplement** as **2025 tax-year** amounts (canada.ca `claiming-dtc.html`), not "2026"; add "2026
  indexed amounts pending CRA publication." Value derivations (15% × amounts ≈ $1,521 adult / $2,408 under-18)
  stay.
- **`program_interactions.csv` → `int_dtc_re_verification_at_18.source_url`:** update stale slug
  `who-eligible-disability-tax-credit.html` → `eligible-dtc.html`.

**MISSING → add (eligibility facts; `prog_dtc.diagnosis_gate_notes`):** expand to include —
- **Two condition-deems-eligibility exceptions:** *blind* (vision) and *Type 1 diabetes mellitus* (deemed to
  meet life-sustaining therapy, 2021+ / T2201 filed after 2022-06-23, s.118.3(1.2)). Everything else is
  case-by-case on functional effect.
- **Life-sustaining therapy (2021+):** ≥**2×/week**, averaging ≥**14 hours/week** (was 3×/week pre-2021); for a
  child, a caregiver's administering/supervising time **counts** toward the 14 hours.
- **Expanded "mental functions" list (2021+):** attention, concentration, memory, judgement, perception of
  reality, problem solving, goal setting, regulation of behaviour & emotions, verbal & non-verbal comprehension,
  adaptive functioning.

**MISSING → new `program_interactions` rows:**
- `int_dtc_not_automatic_from_cppd_wcb_insurance` (`prog_dtc|prog_cpp_d`): being approved for a CPP-D / WCB /
  private-insurance disability benefit does **not** automatically grant the DTC (different tests) — and vice
  versa (Folio ¶2.17). Common misconception; surface as a snag.
- `int_dtc_attendant_care_metc_exclusion` (`prog_dtc|prog_metc`): in a year you generally **cannot claim both**
  the DTC **and** a METC for **attendant/nursing-home care** for the same person — sole exception is attendant
  care claimed under 118.2(2)(b.1), capped (~$10k living / $20k year of death). A real planning trap (Folio ¶2.24).

## CDB (`prog_cdb`) — SERVED (low priority)
- `prog_cdb.notes`: add eligibility nuances — Canadian resident for tax purposes; status = citizen / PR /
  registered (or entitled) under the Indian Act / protected person / temp-resident-present-≥18-months;
  **incarceration ≥2 yrs in a federal penitentiary → ineligible except first & last month** (re-apply on release).
- New `program_interactions` `int_rdsp_income_excluded_from_cdb` (`prog_rdsp|prog_cdb`): **RDSP income is
  excluded from CDB's adjusted-family-net-income** test (lines 11700/12500) — RDSP withdrawals don't reduce CDB.

## RDSP (`prog_rdsp`) — SERVED
- 🟢 **New `program_interactions` `int_rdsp_dtc_loss_plan_stays_open`** (`prog_rdsp|prog_dtc`): since 2021, if
  the beneficiary loses DTC approval the holder may **keep the plan open** (or close it); if kept open →
  **no new contributions, no new grants/bonds**, deceased-parent/grandparent RRSP/RRIF rollover only within
  **4 years** of the loss; **grants/bonds are NOT repaid solely because of the DTC loss**; regaining DTC resumes
  normal operation. **Directly answers the documented caregiver fear** in `int_dtc_re_verification_at_18`. HIGH
  value — top of the RDSP served batch.
- 🟡 Strengthen `int_rdsp_balances_exempt_odsp_specifically` (or a note): **RDSP withdrawals also don't reduce
  ODSP as income in Ontario** (live `withdraw.html` lists only QC/NB/PEI as provinces where withdrawals affect
  benefits — Ontario is not among them).

## Census-found federal — NEW `programs` rows (SERVED; full drafts in `phase2.5_federal_deepdive.md` §4)
1. **`prog_cpp_childrens_benefit`** — disabled-contributor's child's benefit; gateway `prog_cpp_d`; child <18 or
   18–25 in school; flat-rate monthly (confirm current rate); MSCA/ISP1402; 12-mo back-pay. + cascade
   interaction off CPP-D.
2. **`prog_rmes`** — Refundable Medical Expense Supplement (line 45200); refundable ~$1,500 (2025); 18+,
   AFNI < $63,374, working income ≥ $4,390; built on line 21500/33200.
3. **`prog_mhrtc`** — Multigenerational Home Renovation Tax Credit (line 45355); refundable up to $7,500;
   qualifying individual 65+ or 18–64 DTC-eligible; Schedule 12; no double-claim with METC/HATC.
4. **`prog_home_buyers_amount`** — Home Buyers' Amount (line 31270); $10,000; first-time requirement waived for
   a DTC-eligible person (self or related occupant). *(Row vs DTC-interaction — owner's call at Phase 3.)*
5. **`prog_excise_gas_refund`** — Excise Gasoline Tax Refund (Form XE8); permanent mobility impairment; small
   per-litre refund; disability-specific.

*(These also need their `gateway_program_id`, `requirements`/`evidence` joins, and DTC/CPP-D cascade
interactions filled at row-creation time — handle in the Phase-3 row-build, golden-gated.)*

---

# Provincial deep-dive block (DSO / Passport / ACSD / OAP / ADP) — SERVED queue (2026-06-22)

Phase 2.5b provincial Tier-1 sweep (`layer1-program-deepdive`, WebFetch sub-agents over the governing docs:
MCCSS Application-Entity directives, the Apr-2023 Passport Guidelines PDF, the ACSD application form,
the OAP Core Guidelines, the July-2023 ADP Manual). **Store-only findings ALREADY APPLIED + committed this
session** (gate-free; compact served prompt verified byte-identical): `program_mechanics` /
`funding_period_rules` / `appeal_window` / `retroactive_window` / `action_url` / `alt_action_urls` /
`notes` / `legislation_reference` on all 7 rows, plus **43 new `fund_spend_catalog` rows** (ACSD 18 cost
categories, ADP 16 device categories, OAP-Core 9 eligible/excluded). The items below are the **SERVED
(golden-gated)** findings for the single Phase-3 batch.

**Verdicts:** DSO + Passport re-verify **STRONG/clean** (Passport is the gold-standard template; its
fund_spend caps + full excluded list already present). ACSD/OAP/ADP were missing the operational layer
(now filled store-only). **Two agent findings were adjudicated and DROPPED — do not action:**
- ❌ *ACSD "5 stale 404 URLs"* — FALSE ALARM. The live `prog_acsd` row already carries the correct
  `…/page/assistance-children-severe-disabilities-program` URLs (verified against the CSV). No fix needed.
- ❌ *ACSD "correct int_adp_full_coverage — ADP doesn't waive co-pay for ACSD"* — REFUTED by the governing
  **ADP Manual §310.01**, which lists ACSD alongside OW/ODSP for **100% of the ADP-approved basis**. Our
  existing `int_adp_full_coverage_on_odsp_ow_acsd` is CORRECT. (The ACSD agent read the vaguer landing page;
  the ADP agent read the Manual. Manual governs.) Only an *optional* complementarity nuance remains (below).

## DSO (`prog_dso`) — SERVED (minimal; row already strong)
- 🟡 **`diagnosis_gate_notes`** (OPTIONAL, low priority): could add the three cognitive-gate pathways
  (≥2 SD on a full IQ test; OR ≥2 SD on 2+ subscales + habilitative-support history; OR psychologist clinical
  determination + habilitative-support history). **Caveat:** this field **truncates at 400 chars in compact**
  and the current value already ~fills it — front-load the autism-without-measured-ID trap rather than expand.
- DSO already carries 18 requirement-evidence joins + `int_dso_bypass_for_odsp` +
  `int_dso_eligibility_letter_unlocks_adult_side` — the agent's proposed psych-assessment/residency/age
  requirement rows are **likely duplicates; verify before adding, don't blindly create**.

## Passport (`prog_passport_baseline` / `prog_passport_full`) — SERVED
- 🟢 **Verify the 9-agency region crosswalk in `local_resources`** (served): the Passport agency administering
  each onboarded area — Toronto→Family Service Toronto; Hamilton→Contact Hamilton; **Peel/Halton→Central West
  Specialized Developmental Services (CWSDS)**; **York→Your Support Services Network (YSSN)**; Durham/
  Peterborough/Northumberland/Kawartha/Haliburton→Canopy Support Services. If missing/partial, add the
  agency-to-region `local_resources` rows. (Store-only mechanics already capture the who-can't-be-paid list,
  respite-removal-on-residential-move, and pre-approval limits.)

## ACSD (`prog_acsd`) — SERVED
- 🟢 **`diagnosis_gate_notes`** (append, fits 400): "Severe disability (ACSD form Appendix A): a mental,
  developmental or physical condition that severely limits the child's development and/or functional capacity
  for daily-life tasks — a major loss of ability, developmental-milestone delay, or inability to engage in
  age-appropriate activity (mobility, communication, social interaction, self-feeding, dressing, hygiene,
  learning). Functional, not diagnostic; verified via the form's Medical and Functional Questionnaire."
- 🟡 **`typical_annual_value_notes`** (append, field truncates at **350** — keep it SHORT, append only):
  "Paid as ONE capped monthly amount derived from household income + family size + total estimated
  extraordinary costs; the cost categories are inputs, not separate per-receipt cheques."
- 🟢 **New req/evidence rows** (verify against ACSD's existing 14 joins first): **CCB notice** — needs a new
  `evidence_types` row `et_ccb_notice` (Canada Child Benefit notice; defines the payee) joined to
  `req_financial_eligibility`; **proof of immigration/citizenship status** (applicant AND child);
  **child's Ontario health card**. (`et_ccb_notice` confirmed absent from `evidence_types.csv`.)
- 🟡 **OPTIONAL** complementarity note on `int_adp_full_coverage_on_odsp_ow_acsd` (interactions are served):
  "ADP's 100% is of the ADP-approved basis; ACSD can separately reimburse the family's residual portion for
  upgrades/accessories/non-ADP equipment." Low priority.

## OAP (`prog_oap_foundational` / `prog_oap_core`) — SERVED
- 🟢 **`diagnosis_gate_notes` correction (both rows) + `req_autism_diagnosis.description`** — our diagnoser
  list omits two: add **licensed nurse practitioner** and **Autism Spectrum Disorder Diagnostic Hub**. Exact:
  "Written diagnosis of ASD from a qualified professional: a licensed physician (family physician,
  paediatrician, developmental paediatrician, or psychiatrist), a **licensed nurse practitioner**, a licensed
  psychologist, or an **Autism Spectrum Disorder Diagnostic Hub**. Must include the child's name + DOB,
  assessment date, a statement that ASD criteria are met, and the professional's name + credentials." (Fits 400.)
- 🟡 **OPTIONAL new interaction row** `int_cmeyp_excluded_by_core_or_behaviour_plan` (mutual_exclusion):
  CMEYP ineligible if receiving Core **OR** with an active behaviour plan. The fact is now in `notes`
  (store-only); a served interaction row would make it reasoning-visible. Low priority.

## ADP (`prog_adp`) — SERVED (highest-value corrections this block)
- 🔴 **`program_type` is WRONG in the served prompt.** Currently `reimbursement_funding`; ADP is
  **vendor-billed-direct** (Manual §315.00 — "direct payment to the Client is not available"; §200.04 denies
  reimbursement). **Decide an enum** — e.g. `vendor_billed_direct` (a NEW value vs the current
  income_support/reimbursement_funding/tax_credit/savings_vehicle set — see `build_alpha_context.py` ~L198).
  High value: the model currently mis-frames how a family pays for a device.
- 🟡 **`application_lifecycle`**: `ongoing_reimbursement` → `per_device_authorization` (also a new enum value).
- 🟢 **`plain_language_summary`** (served, NOT truncated) — replace with: "Ontario's Assistive Devices Program
  (ADP) helps pay for approved equipment — wheelchairs, communication aids, hearing aids, prosthetics, and more
  — for people with a long-term physical disability. For most devices ADP pays 75% of an ADP-approved price and
  you pay the rest (at least 25%); if you're on ODSP, Ontario Works, or ACSD, ADP pays 100% of the approved
  amount. Important: ADP pays the vendor directly, so you only pay your share at the store — you don't pay full
  price and get reimbursed, and you can't buy the device first and claim later. A registered health
  professional (an 'authorizer' — often an OT, physiotherapist, audiologist, or physician depending on the
  device) must assess you and complete the application; you can't prescribe it yourself, and you must buy from
  a registered vendor."
- 🟢 **`diagnosis_gate_notes`** (truncates 400 — front-load): "Long-term physical disability requiring the
  device for 6+ months (Home Oxygen: 90+ days); valid Ontario Health number + permanent Ontario residency.
  Eligibility is by specific device category (each has its own clinical criteria), not general disability
  status. Excluded: a primary diagnosis of learning disability, and devices used exclusively for
  school/education, employment, recreation, or sports."
- 🟢 **`typical_annual_value_notes`** (truncates 350 — front-load the headline): "Varies by category. The 75%
  is of the ADP-APPROVED price, NOT retail — on a maximum-contribution device the client can pay more than 25%
  of retail. Four models: fixed price (75%/client ≥25%), maximum contribution, grants (paid to the client,
  e.g. ostomy), hybrid. On ODSP/OW/ACSD, ADP pays 100% of the approved basis (not upgrades/accessories)."
- 🟢 **New req/evidence rows** (verify against ADP's existing 9 joins): valid **Ontario Health number** (OHIP
  card); **authorizer assessment** = the completed device-category ADP Application Form by a registered
  Regulated Health Professional; **permanent Ontario residency**.

# LOCAL census-found rows (5 regions) — SERVED queue pointer (2026-06-23)

The local breadth census (Hamilton/Toronto/Peel/Halton/York) surfaced **~20 confirmed-IN new LOCAL program
rows + 2 flagged childcare candidates**, plus one served-field fix (`prog_halton_split` mislabel). **Full
triaged list with sources lives in [`layer1_census_grid.md`](layer1_census_grid.md) §5.3** (don't duplicate it
here — that's the maintained artifact). Headline: the gaps are **systematic** — Peel/Halton/York were
under-onboarded on the recurring "local disability bundle" (discretionary disability/health benefit · emergency
housing fund · accessibility home-modification · property-tax PWD relief) that Hamilton/Toronto already carry.
All are **served → golden-gated → build at the Phase-3 LOCAL row-build** alongside the federal/provincial
census-found rows. The `prog_halton_split` `plain_language_summary`/`program_type` correction is a served edit
for the same batch.

**➡ ROW-BUILD DRAFTED (2026-06-23):** all 30 new rows (5 federal + 7 provincial + 18 local) are modeled to
apply-ready field blocks in **[`phase3_row_build.md`](phase3_row_build.md)** — verified to live source, with new
`req_*`/`et_*`/interaction IDs, corrections (Halton HARP OUT; York Home-Repair ≠ Ontario Renovates; Halton
threshold $69,500; MSN 9.12; Toronto water/waste = EXTEND not a row; Peel Renovates low-confidence), and the
apply sequence. That doc + this queue + census grid §3/§5 are the complete Phase-3 input.

## Cross-block note
- `legislation_reference` placeholders "Ministry of Children" (ACSD, OAP×2, **+ Enhanced Respite → fixed to
  CYFSA 2017 in the Tier-2 block below**) **fixed store-only** (excluded from compact → gate-free). SSAH still
  carries the placeholder — column-wide cleanup candidate for a refresh pass (store-only).

---

# Provincial Tier-2 block (FMHC / Enhanced Respite / Trillium / HVMP / Residential) — SERVED queue (2026-06-22)

Phase 2.5b Tier-2 sweep (`layer1-program-deepdive`, WebFetch sub-agents over governing docs: OH atHome FMHC
fact-sheet/process/contract, the 2025-26 MCCSS service objectives, ontario.ca Trillium pages, the March of
Dimes HVMP 2025 application packages, the MCCSS Service-Agency directives incl. Host Family). **Store-only
findings APPLIED + committed this session** (compact verified byte-identical): `program_mechanics` /
`funding_period_rules` / `appeal_window` / `retroactive_window` / `action_url` / `alt_action_urls` / `notes` /
`legislation_reference` across all 5 rows + **4 new `fund_spend_catalog` rows** (HVMP eligible-home /
eligible-vehicle / excluded; FMHC who-can-be-paid, confidence medium) + de-staled the Enhanced-Respite spend
note. Items below are the **SERVED (golden-gated)** findings for the Phase-3 batch.

**Adjudications (applied, not re-litigate):**
- ✅ **`age_max=65` KEPT on FMHC/HVMP** — agents flagged it as "program-wrong" (home care + HVMP have no upper
  age cap), but 65 is the deliberate [[v1-population-bounds]] V1 ceiling. **Do NOT change the age.** The
  program-level no-cap is captured store-only in each `notes`.
- ✅ **FMHC family-pay exclusion + Trillium OHIP+ overlap** — partly contract-level/secondary or already
  carried (`int_ohip_plus_mutually_exclusive_private`, `int_hvmp_hatc_compatibility` already exist). Flagged
  below as optional/verify, not blindly added.

## FMHC (`prog_fmhc`) — SERVED
- 🟢 **`program_type`** is stale: `reimbursement_funding` → the Oct-2024 contract made it **pre-flowed monthly
  advance funding** (no out-of-pocket). Pick a truthful enum (e.g. `direct_funding`/`allocated_funding` — a new
  value vs the current set; see `build_alpha_context.py` ~L198) or nearest existing. Medium value.
- 🟡 **`application_lifecycle`**: `ongoing_reimbursement` → `ongoing_allocation` (advance-funded + monthly-reported).
- 🟢 **New `requirements` row** `req_fmhc_sdm_authority`: "The SDM must hold Power of Attorney for Property, be
  a court-appointed Guardian of Property, OR be the person managing the patient's MCCSS Passport / Ontario
  Works / ODSP funding. For a patient under 18, a parent or person with legal custody qualifies." (A real,
  source-confirmed eligibility gate we don't carry.)
- 🟡 **New `requirements` row** `req_fmhc_legal_agreement`: "Patient or SDM must sign a legal FMHC contract with
  Ontario Health atHome (care plan, monthly reporting, eligible expenses incl. pre-approval, accountability)."
- 🟢 **New `program_interactions` row** `int_fmhc_replaces_agency_care` (kind: mutual_exclusion): "FMHC and
  traditional agency-arranged OH atHome care deliver the same care plan two ways; you self-direct under FMHC.
  You can transfer back to traditional home care at any time; the FMHC contract may end or be terminated."
- 🟡 **`typical_annual_value_notes`** (append, ≤350): "Funding = $ value of the assessed OH atHome care plan
  (nursing + PSW + plan-allowed therapies). Pre-flowed on the 1st of each month since the Oct-2024 contract; no
  out-of-pocket. Capped at the care-plan ceiling; no fixed dollar cap."

## Enhanced Respite / MFTD (`prog_enhanced_respite`) — SERVED
- 🟢 **`diagnosis_gate_notes`** (edit, ≤400 — add the Group-4 named examples): "Child under 18, lives at home,
  medically fragile AND/OR technology-dependent, requires 24/7/365 care. Five groups: (1) mechanical
  ventilators; (2) prolonged IV nutrition/drugs; (3) prolonged device support (tracheostomy, suctioning,
  oxygen, tube feeding); (4) other vital-function devices w/ daily nursing — apnea monitors, renal dialysis,
  catheters/colostomy + substantial nursing; (5) medically fragile, no device."
- 🟡 **`typical_annual_value_notes`** (edit, ≤350): "Up to $4,130 annually per child (set 2023-24, carried
  forward in the 2025-26 MCCSS service objectives). Discretionary/budget-dependent grant, paid to the family by
  reimbursement for purchased respite." *(2026-27 amount not yet published.)*

## Trillium Drug (`prog_trillium_drug`) — SERVED (row was already strong)
- 🟡 **`plain_language_summary`** (optional): add a closing sentence "Your enrolment renews automatically each
  year as long as you file your taxes on time." (Avoids implying re-application.)
- 🟡 **OPTIONAL new/merged interaction** for the OHIP+ overlap: `int_ohip_plus_mutually_exclusive_private`
  already exists — consider adding to it that an under-25 with a private plan uses Trillium instead, and an
  under-25 OHIP+-eligible dependent is still counted in the Trillium household income/deductible calc. Low
  priority (most is now in `notes`, store-only).
- (`program_type` = `direct_service` is CORRECT — no change. `appeal_window` honestly N/A — no published route.)

## HVMP (`prog_hvmp`) — SERVED
- 🟡 **`application_lifecycle`**: `one_time` → `recurring` (home ~lifetime; **vehicle renewable every 10 yrs**;
  reapply-able once/30 days). `acquisition_model` = `discretionary_allocation` confirmed correct.
- 🟡 **`typical_annual_value_notes`** (append, ≤350): "Means test has two live representations (household-size
  tables vs. flat $35K-no-contribution/$60K-cutoff); call March of Dimes 1-877-369-4867 with a T1 for the exact
  figure." (The two-representation ambiguity is also captured in `notes`, store-only.)
- 🟡 **OPTIONAL new interaction** `int_adp_hvmp_complementary`: ADP funds portable/personal devices
  (wheelchairs/walkers/scooters); HVMP funds permanent installed modifications and refers those devices to ADP.
  (`int_hvmp_hatc_compatibility` already covers the HATC pairing — don't duplicate.)
- (`age` stays 0-65 = V1 bound; `legislation_reference` honest N/A — no enabling statute named.)

## Residential Supports (`prog_residential_supports`) — SERVED
- 🟢 **New `program_interactions` row** `int_residential_odsp_board_lodging` (high value — a real income shock
  caregivers don't expect): "When an adult is placed in a group home, host family, or room-and-board SIL, their
  ODSP is recalculated at the board-and-lodging maximum (~$1,065/mo single, July-2025 basis), most of which
  covers room and board; ~$71/mo special boarder allowance remains as personal needs. Host-family remuneration
  is set and paid by the service agency ON TOP of ODSP, and the agency may administer the person's ODSP."
  programs: `prog_residential_supports|prog_odsp`; source = ODSP directive 6.3 board-and-lodge.
- 🟢 **Edit `int_residential_supports_long_waitlists`**: bump confidence medium→high; tighten result to name the
  mechanism: "Placed in a regional priority pool; allocation set by a standardized risk-assessment score
  (living situation, behavioural/personal/medical needs, caregiver circumstances), not by time on list; vacancy
  filled by highest-priority match."
- 🟢 **`diagnosis_gate_notes`** (edit, ≤400): "Inherits DSO's diagnostic gate (SIPDDA 2008). Allocation is
  need-priority via a standardized regional risk-assessment score (current living situation,
  behavioural/personal/medical support needs, caregiver circumstances) — not wait length. Eligible does not
  equal placed; multi-year waits common. Crisis/urgent-response path for caregiver breakdown, homelessness or
  unsafe settings."
- 🟡 **`typical_annual_value_notes`** (edit, ≤350): "Service delivery, not cash. Resident contributes via ODSP,
  recalculated to the board-and-lodging maximum (~$1,065/mo single, 2025) when meals+lodging come from one
  source; ~$71/mo remains as personal needs. Host-family remuneration is agency-set and paid on top of ODSP."
- **Keep ONE collapsed row** (3 sub-types share gate/allocation/contribution; host-family specifics fit in
  `program_mechanics`). Don't split.
