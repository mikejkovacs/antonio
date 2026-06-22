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
- `action_url` (online apply / SADA) + `alt_action_urls` (phone 1-888-999-1142).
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
