---
name: phase3-rowbuild-and-gated-answer-design
description: "Phase-3 state (2026-06-23): the census-found row-build is APPLIED + data-gate PASSED (Layer 1 = 127 programs); Phase 3 remaining = a GATED answer-design cycle + store-only→served wiring. Plus the prompt-version blurring to reconcile."
metadata:
  node_type: memory
  type: project
---

**Where we are (2026-06-23).** Phase 2.5b is complete and the **census-found row-build is APPLIED + validated**.
Layer 1 = **127 programs** (was 95): 32 new rows (5 federal + 9 provincial [incl. 2 childcare: Special Needs
Resourcing + Child Care Fee Subsidy] + 18 local) + all queued deep-dive served edits (SSAH fabricated-value fix,
ODSP Extended/Transitional Health Benefit, ADP vendor-billed-direct reframe, DTC/OAP/ACSD corrections). The
**Phase-3 DATA-validation golden run PASSED: 0 data regressions** (29 pass / 1 transient-glitch fail / 5
answer-design concerns; full 34-suite; ~$10.69). Commit `84b3eb0`. The full apply-ready spec lives in
`notes/phase3_row_build.md`; the served-edit queue in `notes/phase2.5_validation_findings.md`; the census
rationale in `notes/layer1_census_grid.md` (§5 = the local census). See [[layer1-comprehensiveness-model]].

**Phase 3 = answer-design + remaining data-wiring, and it runs GATED (owner-directed 2026-06-23).** Do NOT
implement "AD v1.1" wholesale. The next session runs in three parts:
1. **REVIEW** the candidate V1.1 items (below).
2. **OWNER DECIDES each: INCLUDE/EXCLUDE + the exact surfacing detail.**
3. **IMPLEMENT** the included items (prompt rule + golden scenario each) + the final golden run — same session.

**Candidate V1.1 items (not pre-decided):** the **Value Preview** (planned lead item — bucketed "what's at
stake," ranges-not-computed); **DTC cascade vs applicable-independent** surfacing; **capacity decision aid**
(POA/guardianship 3×3 at the age-18 fork); **URL/action-surfacing** (one-link budget, surface the action source,
action-vs-explainer "both"); and the **5 concerns** from the data-gate run — **C1** wait-time anchor ("5+ years"
not "several years"), **C2** brevity/progressive-disclosure, **C3** surface held salient figures, **C4**
landscape completeness (lead link + adjacent credit + retroactivity). C1/C2/C4 are *existing rules under-firing*
→ a [[prompt-iteration-ceiling]] signal (golden assertion or fine-tune, not just prose). Full detail:
`notes/answer_design.md` (AD v1.1 + Evidence log C1–C4), `notes/next_session_answer_design_tuning.md`.

**Remaining DATA work (still golden-gated, distinct from answer-design):** the data ROWS are done, but the rich
**store-only operational layer is NOT yet in the served prompt** — wiring `action_url` / `appeal_window` /
`retroactive_window` / `alt_action_urls` / `funding_period_rules` / `program_mechanics` / `fund_spend_catalog`
into `COMPACT_FIELDS` is what *enables* the action-source/spend/window answer-design rules. Plus the deferred
navigator `local_resources` rows (OIFN/Plan Institute/Pathway to Benefits — note Independent Facilitation is now
a *program* row) and the 2 Passport interaction rows (payee exclusions, respite-removal).

**Prompt version — RECONCILED 2026-06-23 (no contradiction; the earlier "v0.7.4 blurring" was a changelog
misread).** The `alpha_system_prompt.md` version block is a changelog (newest at top); the **live prompt is
v0.8.1** = AD v1.0 (wired at **v0.8.0, VALIDATED 32/34**, evidence `golden_test_results_v080_full34_2026-06-17.json`)
+ the **VC-4 honest-tic second pre-send scan (v0.8.1, VALIDATED, tic 32%→15%)**. The Phase-3 data gate (2026-06-23)
ran against v0.8.1. So the AD baseline is v0.8.1 / AD v1.0; the next cycle is **AD v1.1**. Minor residual: the
v0.8.1 header text still reads "verification pending" (stale — it was done; clean up on the next version rev), and
scenario #7's leaked "…and the honest / Let me start again." artifact is plausibly the honest-tic scan firing
mid-generation (intermittent). Kickoff doc:
`notes/next_session_phase3_ad_surfacing.md` (CURRENT STATE section, updated 2026-06-23). Gate discipline:
[[gated-opus-run-approval]], [[store-only-vs-served-gate]], [[prompt-coverage-sync]].
