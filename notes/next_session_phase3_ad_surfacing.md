# Kickoff prompt — Phase 3: AD v1.1 answer-design surfacing (the action-source product half)

*Paste into a **fresh** session to start Phase 3. Governed by the master plan
[`plan_action_source_coverage.md`](plan_action_source_coverage.md) — read it first (Phase 3 section +
ratified decisions + baton-pass). Phase 2 carried the data; **Phase 3 surfaces it.** This is the
**owner-controlled, golden-gated** phase — nothing here ships without an owner-approved golden run + a spend
estimate up front ([[gated-opus-run-approval]]).*

---

You are running **Phase 3** of the action-source plan for **Antonio** (helps Ontario caregivers of people
with disabilities ≤65 discover + claim federal/provincial/local benefits). Ground yourself in:
[`plan_action_source_coverage.md`](plan_action_source_coverage.md),
[`planning_network_decisions.md`](planning_network_decisions.md) (bucket **P3**),
[`answer_design.md`](answer_design.md) (AD v1.1), the Phase 2 outputs
([`phase2_action_url_audit.md`](phase2_action_url_audit.md),
[`phase2_action_url_verification.md`](phase2_action_url_verification.md),
[`local_data_schema_decision.md`](local_data_schema_decision.md) §10), and the memories
[[gated-opus-run-approval]], [[prompt-coverage-sync]], [[data-integrity-guard]], [[caregiver-warm-nurse-tone]],
[[tone-language-habits]], [[reliability-over-polish]], [[golden-run-cost-forecasting]].

## ⚠ Phase 3 inputs manifest — walk this checklist; nothing gets missed

A lot accumulated across Phase 2 / 2.5a / 2.5b, spread across files. **This manifest is the no-miss mechanism:
before finalizing Phase 3, consult every SOURCE below and confirm every CATEGORY is either folded into the
served prompt + a golden scenario, or explicitly deferred with a reason.** (This prompt itself is *updated at the
end of Phase 2.5b* to inline the sweep's results — but keep this manifest as the audit checklist.)

**Sources to read (all of them):**
- [`planning_network_decisions.md`](planning_network_decisions.md) → bucket **P3** (the answer-design decisions).
- [`answer_design.md`](answer_design.md) → **AD v1.1** items.
- [`phase2_action_url_verification.md`](phase2_action_url_verification.md) → Phase 2 **deferred served items**.
- [`phase2.5_validation_findings.md`](phase2.5_validation_findings.md) → SSAH/ODSP **+ ALL Phase-2.5b sweep served findings** (this file accumulates them).
- The Layer 1 **store-only data** added in Phase 2/2.5 (the 6 `programs` columns + `fund_spend_catalog`) — to wire into the served context.
- Memory: [[layer1-comprehensiveness-model]], [[store-only-vs-served-gate]], [[prompt-coverage-sync]].

**Categories to fold in (tick each):**
1. **Wire store-only data → served** (`build_alpha_context.py`): `action_url`, `appeal_window`,
   `retroactive_window`, `alt_action_urls`, `funding_period_rules`, `program_mechanics`, `fund_spend_catalog`
   — plus the framing rules that use them.
2. **Deferred SERVED rows** (golden-gated, queued): IF + navigator `local_resources` (OIFN, Plan Institute,
   Pathway to Benefits); the 2 Passport `program_interactions` (payee exclusions, respite-removal); the **SSAH
   fabricated-value fix**; ODSP `action_url`/`alt` + **EHB/THB** rows + DDP roster + couple rates; the
   **carryover correction** to the served `typical_annual_value_notes`; **+ every served finding the 2.5b sweep
   queued** (new programs from the census, per-program deepdive served findings).
3. **Register P3 answer-design rules** (D3,D4,D5,D6,D7,D8,D9,D10,D11,D12,D13,D15,D17,D18,D20,D24; guided by D28)
   — each = a prompt rule + golden scenario.
4. **AD v1.1**: one-link-per-response budget; stop deferring actionable links into "go deeper"; surface the
   **action source** not just the explainer.
5. **Action-vs-explainer "BOTH" framing cases** (DTC T2201 + how-apply; Passport DSO + eClaim; OSAP rows; etc.).
6. **"Ontario landscape = federal + provincial + local, from the resident's view"** — make sure answers reason
   across all three tiers, not provincial-only.
7. **Loose ends:** King CAP `apply_url` repoint (king.ca/cap flaky → forms.king.ca); the cross-program
   `legislation_reference` placeholder cleanup (data-quality, SSAH/ACSD/OAP/Enhanced-Respite).
8. **Golden-gate discipline:** affected-subset first → full suite as final gate; owner approval + spend
   estimate up front ([[gated-opus-run-approval]], [[golden-run-cost-forecasting]]); [[prompt-coverage-sync]]
   if you touch the coverage prose.

## What Phase 2 left you (the data is now CARRIED, store-only)

Phase 2 added, additively + verified-to-source + **store-only** (not yet in the served prompt):
- **`action_url`** on `programs` — **29 programs** now carry the action source (the form/portal/registration
  page), distinct from the explainer `apply_url`. The flagship: `prog_dtc.action_url` = the **T2201 form**.
- **`appeal_window`** (10 programs) + **`retroactive_window`** (3 programs) on `programs` (D-data-6).
- **`fund_spend_catalog`** table (22 rows) — eligible/excluded/conditional spend for Passport / SSAH /
  Enhanced Respite / FMHC (D2/D9).
- *Confirmed clean:* legacy hosts (D-data-4), LHIN→Ontario Health atHome naming (D-data-5).

**None of this is in the served prompt yet.** Phase 3's job is to wire it in + add the framing rules, then
golden-validate.

### The action-vs-explainer "BOTH" cases (the core new answer-design need, ratified decision #2)

A program may carry `action_url`, `apply_url` (explainer), both, or neither. Where **both** exist, the answer
design must reason which to surface and how to frame the pair. The canonical case:
- **`prog_dtc`** — `apply_url` = how-apply-dtc.html (hosts the *digital* application + practitioner guidance);
  `action_url` = the **T2201 PDF** (what the practitioner fills in). A good answer points to *both* with the
  right framing ("here's how to apply; here's the form your doctor completes").
- **Other "both" rows to design for:** `prog_passport_full` (DSO to apply / **eClaim** to claim — two
  *different* actions at different lifecycle stages); `prog_bswd` + `prog_csg_*` (OSAP portal as the action /
  the A-Z page as explainer); the municipal rows where `apply_url` is the program page and `action_url` is the
  fillable form.
- **`action_url`-only-ish rows** (apply_url was the explainer, action_url is the real form): DSO, SSAH, ACSD,
  OAP, Healthy Smiles, + most Hamilton/Halton/York municipal forms.
- **Many rows have NO `action_url`** (correct): tax-return lines (METC/HATC/CCC/DSD/CWB), automatic enrolment
  (ODB/OHIP+), legal mechanisms (Henson/Inheritance/SDA), RDSP (opened at a bank), ADP (authorizer-submitted),
  assessment/phone-intake services. The answer design must NOT invent an action link where none exists.

## Milestones

- **M3.1 — Confirm scope + get the golden-run estimate approved (GATE).** Pull the exact P3 specs from the
  decision register. Give the owner a spend estimate (per [[golden-run-cost-forecasting]]: ~$1.09/question;
  affected-subset first, full 26-test suite only as the final gate). **No paid run without explicit go-ahead.**
- **M3.2 — Wire the data into the served context.** In `build_alpha_context.py`, add `action_url` (and
  `appeal_window`/`retroactive_window`, and the `fund_spend_catalog` table) to the **compact** assembly
  (the `COMPACT_FIELDS` allow-list / a new catalog block). This is the step that **changes the served prompt**
  → triggers the golden gate.
- **M3.3 — Add the answer-design rules** to `alpha_system_prompt.md` (pull exact specs from the register):
  - **action source surfacing** — surface the `action_url` (the form/portal), not just the explainer;
    **action-vs-explainer "both" framing**; keep the lead/one-next-thing **action link inline**; stop
    deferring actionable links into "want me to go deeper?"; revisit the one-link-per-response budget (the 3
    logged AD v1.1 items).
  - **D5** Impact-on-Other-Benefits module · **D6** effects-not-diagnosis · **D7** proactive appeal-window
    (from `appeal_window`) · **D8** retroactive/carry-forward window (from `retroactive_window`) · **D9**
    eligible-vs-excluded (from `fund_spend_catalog`) · **D10** wait/processing-time honesty (structural from
    `acquisition_model`; the CRA/DTC 8-week + CPP-D 120-day figures from
    [`external_wait_time_sources.md`](external_wait_time_sources.md) — never fabricate a duration) · **D11**
    plain-language glosses · **D12** Value-Preview ranges (merge into AD v1.1; banned-arithmetic discipline) ·
    **D13** challenges-you-may-hit (conditioned on the user's situation) · **D15** ODSP Determination Package ·
    **D17** what-you-do/what-they-do · **D18 + D20** cite gov source + light inline linked source, **NO**
    last-verified date in-answer · **D24** ask-age discovery rule · **D3** triage to free human help · **D4**
    education-not-gating guardrail (answer the explicit ask regardless of applicability; relevance/timing
    framing only) — all guided by **D28** (par is the floor; win by reasoning more accurately over the data).
  - **[[prompt-coverage-sync]]:** if you touch the prompt's hand-written coverage prose, keep it in sync with
    live Layer 1 (the count/coverage drift trap).
- **M3.4 — Fold in the deferred Phase-2 `local_resources` rows (they ride THIS golden gate — see below).**
- **M3.5 — Regenerate (FINAL step) → golden-validate (owner-gated, affected-subset first) → if clean, push.**

## ⚠ Carried-over GATE from Phase 2 — the IF + navigator `local_resources` rows

Phase 2 researched + verified **3 province-wide navigator rows** but **could not ship them** — `local_resources`
IS assembled into the served compact prompt, so adding them is a **golden-gated** change (it broke store-only).
They were pulled back out to keep Phase 2 clean. **They belong in Phase 3** (which is golden-gated anyway, so
they ride that gate at no extra cost). The exact verified rows are preserved in this session's
`/tmp/populate_phase2.py` `NEW_LOCAL` and in [`phase2_action_url_verification.md`](phase2_action_url_verification.md):
- **OIFN** (`oifn.ca`, `intake_routing`, province-wide) — how **D-data-1 Independent Facilitation** enters
  Layer 1: as **routing knowledge, not a program row** (IF is a Passport-fundable service delivered by member
  facilitators). Caveat for copy: OIFN does not endorse listed facilitators.
- **Plan Institute** (`planinstitute.ca`, `service_provider`, helpline **1-844-311-7526**) — free Disability
  Planning Helpline (DTC/CDB/RDSP), serves Ontarians directly.
- **Pathway to Benefits** (`benefitspathway.ca`, Mood Disorders Society, `service_provider`,
  **1-888-975-9990**) — free benefits navigation (DTC/CDB), Ontario covered.
- **SKIP (researched + rejected, do not re-litigate):** Inclusion Canada (national-only; redundant with the
  already-modeled Community Living Ontario) and Prosper Canada/Disability Benefits Compass (our competitor +
  a self-serve tool, not free human help — surfacing it undercuts positioning).
- These rows back **D3** (triage to free human help) — surface them when a caregiver needs a human.

## ⚠ Carried-over GATE from Phase 2 — two Passport `program_interactions` rows

`program_interactions` is **served** → adding rows is golden-gated, so two verified Passport rules were captured
store-only in `program_mechanics`/notes and **deferred here** for the Phase 3 golden batch. Add them as discrete
interaction rows (the owner-approved deterministic representation). **Exact content is in
[`phase2_action_url_verification.md`](phase2_action_url_verification.md)** ("DEFERRED to Phase 3" subsection):
1. **`int_passport_support_worker_payee_exclusions`** — who can/can't be paid as a Passport support worker
   (no spouse/parents/UPC/PMF/under-18/MCCSS-funded; other family/friends OK). Backs "can I pay my relative?"
   answers. *(Decide the `kind`: add an `eligibility_rule` enum value to `program_interactions.kind` +
   `validate_data.py`, or reuse `calculation_rule`.)*
2. **`int_passport_respite_removed_supportive_living`** — caregiver-respite portion removed from the allocation
   on a move to ministry-funded supportive living (`kind = calculation_rule`).
Also fold in the **Passport `program_mechanics`** (Service Options, PMF, MAA, advances, pre-approval) when
wiring the served prompt, and the **carryover correction** to the served `typical_annual_value_notes` (it still
says "carryover rules vary" — now known-wrong; no carryover).

## Definition of done

Action source + windows + spend catalog + navigator rows wired into the served prompt; the AD v1.1 +
register-P3 rules added; **golden-validated** (owner-approved run + spend estimate, affected-subset →
full as the final gate); if clean, pushed/deployed (owner push approval). Plan Status tracker updated; chain
complete.

## Check-ins (gates — do not blow through)

- **(GATE) Golden-run approval + spend estimate** before any paid run ([[gated-opus-run-approval]]).
- **(GATE) Push/deploy approval** per the session's push posture.
