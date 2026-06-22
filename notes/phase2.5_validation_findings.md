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
