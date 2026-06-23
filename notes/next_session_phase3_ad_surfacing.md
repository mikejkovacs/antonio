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

## ⏱ CURRENT STATE (updated 2026-06-23 — read FIRST; supersedes stale parts of the manifest below)

**The DATA is done and validated.** Phase 2.5 + 2.5b (the Layer 1 conviction sweep) + the census-found
row-build all landed:
- **127 programs** in Layer 1 (was 95): the 32 census-found rows (5 federal + 9 provincial + 18 local, incl.
  the 2 childcare rows — Special Needs Resourcing + Child Care Fee Subsidy) added, with joins/interactions/evidence.
- **The queued deep-dive served edits are APPLIED** — including several this manifest still lists as "deferred":
  the **SSAH fabricated-value fix** (done), **ODSP Extended/Transitional Health Benefit** interaction rows
  (done), the **ADP vendor-billed-direct reframe**, DTC/OAP/ACSD corrections, the coverage-prose sync.
- **The Phase-3 DATA-validation golden run PASSED (2026-06-23): 0 data regressions** (29 pass / 1
  transient-glitch fail / 5 answer-design concerns; full 34-suite, two LLM-judge passes; ~$10.69, 100% cache
  hit on a ~280K-token prefix). Data is clean to ship. (`golden_test_results.json` + commit `84b3eb0`.)

**So Phase 3 is now the ANSWER-DESIGN + remaining-data-wiring half — and it runs GATED, not auto-implement.**

### The gated answer-design flow (owner-directed 2026-06-23)
Do **NOT** take "AD v1.1" as a spec to implement wholesale. The session runs in three parts:
1. **REVIEW** the candidate V1.1 items (below) — present each crisply.
2. **OWNER DECIDES each: INCLUDE or EXCLUDE**, plus the **exact surfacing detail** (how it shows up in an
   answer). A deliberate per-item gate — decide each correctly, don't inherit a batch.
3. **IMPLEMENT** the included items (prompt rule + golden scenario/assertion each) + the final golden run — all
   in that same session, owner-gated.

### Candidate V1.1 items for the REVIEW (include/exclude each — not pre-decided)
*From `answer_design.md` (AD v1.1) + the 5 concerns the 2026-06-23 data-gate surfaced.*
- **Value Preview** (the planned lead item) — bucketed "what's at stake" at the Discovery STOP; ranges-not-
  computed; certainty-surfacing. (answer_design.md §AD v1.1.)
- **DTC cascade vs applicable-independent surfacing** — true DTC cascade as a dependency; CCC etc. as
  applicable-but-independent (NOT a false cascade).
- **Capacity decision aid (JTBD D4)** — POA/guardianship 3×3 grid when the age-18 capacity fork is implied.
- **URL / action-surfacing (3 items + data dep)** — revisit the one-link budget; stop deferring actionable
  links; surface the action source not just the explainer; reason action-vs-explainer "both."
- **C1 — wait-time-anchor reliability** ("5+ years," not "several years") — *existing rule under-firing* (Test 30).
- **C2 — brevity / progressive-disclosure reliability** (lead-with-one-thing under broad queries) — *existing
  rule under-firing* (Test 28).
- **C3 — surface held salient figures** (use Layer 1's concrete counts) — *new* (Tests 1/9).
- **C4 — landscape-answer completeness/citation** (keep the lead link; adjacent applicable credit; retroactivity
  window) — overlaps URL-budget + D8 (Test 16).
- The **register-P3 rules** (D5–D24, M3.3 below) — each is also an include/exclude candidate.

### Remaining DATA work for Phase 3 (still golden-gated; distinct from answer-design)
The data ROWS are done, but the rich **store-only operational layer is still NOT in the served prompt**:
- **M3.2 — wire store-only → served:** `action_url` / `appeal_window` / `retroactive_window` / `alt_action_urls`
  / `funding_period_rules` / `program_mechanics` / `fund_spend_catalog` into the compact assembly
  (`COMPACT_FIELDS`). This is what *enables* the action-source / spend / window answer-design rules. High value;
  changes the served prompt → rides the golden gate.
- **Navigator `local_resources` rows** (OIFN, Plan Institute, Pathway to Benefits) — still deferred (see below).
  NOTE: Independent Facilitation is now a **program row** (`prog_independent_facilitation`); decide whether OIFN
  *also* needs a `local_resources` row.
- **The 2 Passport `program_interactions` rows** (payee exclusions, respite-removal) — currently captured
  store-only in `program_mechanics`; decide whether to *also* add as discrete interaction rows.

### ✅ Prompt version — RECONCILED (2026-06-23): the live prompt is v0.8.1
*(Earlier this doc flagged a "v0.7.4 vs v0.8.0 blurring" — that was a misread of the changelog. The version
block in `alpha_system_prompt.md` is a changelog, newest at top.)* The **live prompt = v0.8.1**:
- **v0.8.0** — Answer Design v1.0 wired (FORM + Discovery foundation). **VALIDATED 32/34** (Jun-17; evidence
  `golden_test_results_v080_full34_2026-06-17.json`).
- **v0.8.1** — v0.8.0 + the VC-4 "honest-tic" second pre-send scan. **VALIDATED** (tic 32%→15%, Jun-17, per
  `voice_calibration_log.md` VC-4). This is what the **Phase-3 data gate (2026-06-23) ran against** (compact
  embeds v0.8.1). So the answer-design baseline is **v0.8.1**, and AD is at **v1.0** — the next cycle is AD v1.1.
- Two small residuals (not blockers): the v0.8.1 **header text still says "verification pending"** (stale — it
  was done; clean up when you next rev the version); and **scenario #7's "…and the honest / Let me start again."
  artifact** is plausibly the honest-tic pre-send scan self-correcting mid-generation — worth a look during the
  voice/AD work (intermittent: non-reproducible on re-run).

---

## ⚠ Phase 3 inputs manifest — walk this checklist; nothing gets missed
*(Partially superseded by CURRENT STATE above — the SSAH fix, ODSP EHB/THB, and census rows are now DONE +
validated. Keep the manifest as the audit checklist for what REMAINS: the store-only→served wiring, the
navigator + Passport rows, and the answer-design rules.)*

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
