---
name: phase3-rowbuild-and-gated-answer-design
description: "Phase-3: AD v1.1 VALIDATED on v0.9.0 (pushed) and the v0.9.1 voice/proactivity follow-on (A opening-register + B three-bucket proactivity + D RDSP-floor guard; NOT C) VALIDATED 2026-06-24 (full 41-suite, 36/5 — all 5 fails are the honest-tic F8 residual, zero content failures, A/B/D all landed). v0.9.1 committed locally; remaining = owner push decision."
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

**AD v1.1 review — DECIDED 2026-06-23 (all items closed; full ledger in `notes/answer_design.md` → "AD v1.1 — the
gated include/exclude review").** One combined implementation cycle (owner: do it all in one tier; risk is only
attribution, neutralized by **per-rule golden assertions** + **affected-subset run → full as the gate**).
- **INCLUDE:** all of Group 1 data-wiring (1.1–1.7, see below); **2.1** DTC true-cascade-vs-independent; **2.2**
  URL/action surfacing = two-criteria rule (important AND actionable) **on an enforced floor of ≥1 link** + ceiling
  ≤~5; **2.3** C1 literal wait-anchor ("5+ years") + grounded CRA/CPP-D figures; **2.4** C3 surface held salient
  figures; the **2.5 batch** D5/D6/D7/D8/D9/D11/D15/D17 (+ C4 = a Test-16 assertion, guided by D28); **2.6** D24
  ask-age + D4 education-not-gating guardrail (with an over-deflect check); **2.7** Value Preview — **range version
  only** (form-of-help buckets, fixed-statutory firm floor + conditional "up to" ceiling, **no grand total**,
  certainty-labeled, Discovery-STOP trigger, golden assertion vs any summed phased total; precise totals → F19);
  **2.8** C2 brevity = sharpen the discriminator + the **caseworker floor-then-invite-more lens** + Test-28 detector;
  **3.1/3.2** cleanups.
- **DEFERRED to roadmap parking lot (data-gated):** **2.9 Half 2** (capacity 3×3 grid + HCCA SDM hierarchy +
  microboards — `prog_sda_legal` thin; keep only the grounded capacity-question lead, already in Reasoning pattern 4);
  **2.10 Half B** (curated "common challenges" field — situation-grounded challenges already ship via wait/evidence/
  threshold rules). Both logged in `notes/roadmap.md` parking lot.
- Highest under-fire risk = **2.7 + 2.8** ([[prompt-iteration-ceiling]]); if prose doesn't land them → F8, don't
  block the rest.

**IMPLEMENTED 2026-06-23 — prompt v0.9.0 (= AD v1.1), DRAFTED, pending the owner-gated run.** Full ledger in
`answer_design.md` ("IMPLEMENTED 2026-06-23"). Data: 3 navigator local_resources rows (verified live) + 2 Passport
interaction rows (new `eligibility_rule` enum) + carryover fix; validation passes (95 interactions / 82 local / 82
catalog). Wiring: the 6 operational program fields + the fund_spend_catalog block (all 82) + data-derived schema
counts into `build_alpha_context.py`; served compact ~182K→~205K tok (under ~280K). Prompt v0.9.0: URL/action-source
strategy (floor ≥1 / ceiling ~5 / both-framing), held-figures + wait-anchor rules, "Surfacing the operational layer"
section, Value Preview, brevity-discriminator + caseworker floor-then-invite, DTC cascade-vs-independent fix,
education-not-gating guardrail, effects-not-diagnosis, positive gloss, coverage prose synced (95/82), stale header
fixed. Golden: 6 new scenarios (36–41) + tightened Tests 16 (≥1-link floor) & 30 (ban "several years"); harness
parses, 40 scenarios.

**VALIDATED 2026-06-24 — owner-approved full 40-suite golden run ($9.88, 98% cache, 0 errors; transient "model
overloaded" retry recovered).** Result **32 PASS / 8 FAIL** (evidence `golden_test_results_v090_full40_2026-06-24.json`).
After calibrating over-strict NEW assertions to the verified-good answers (read each by hand; the documented
calibrate-to-known-good workflow), the 8 fails = **7 honest-tic** (T4/15/25/27/29/30/33, ~17%, flat vs v0.8.1's 15%
— the F8 voice residual, incl. the mid-generation LEAK variant on T29; VC-4 log updated, guard gap "summary" closed)
+ **1 genuine finding** (T16: a long landscape answer dropped the RDSP grant/bond *threshold numbers* — brevity-vs-floor
tension; single instance). **All 6 new AD v1.1 scenarios pass; ZERO content regressions.** The new behaviors confirmed
in the actual answers: action-source T2201 linking + both-framing, Value Preview (ranges, no grand total), appeal
window, eligible-vs-excluded spend, payee rule, brevity floor-then-invite, C1 "5+ years", C4 ≥1-link floor,
cascade-vs-independent. v0.9.0 was **pushed to origin/main** (commits 309f75e/3bd41ed/a672c40).

**v0.9.1 follow-on (DRAFTED 2026-06-24, owner-directed A+B+D, NOT C; pending its own gated run).** On top of validated
v0.9.0: **(A) opening register** — Voice principle 2 recast to situation-and-pivot ("With [situation], this can be a
lot to navigate — let's help"); banned the emotional-mirror opener + 3rd pre-send scan + universal golden guard;
retuned exemplars (killed Exemplar B's "Straight answer:"). **(B) proactivity three-bucket** in Discovery→SURFACE
(applicable→state · inapplicable→silent/why-not · uncertain→don't name the speculative program, invite the gating
fact with an open non-leading question; invite-to-expand on narrow queries too) + new golden scenario 42. **(D)**
one-line RDSP-floor guardrail (ranges/brevity never compress away the grant/bond thresholds) — fixes the v0.9.0 T16
drop. **C (honest-tic) deliberately untouched** — it + the opening register are now logged as **F8 enforcement
targets** (roadmap F8 + VC-4); the rules + golden guards written now ARE the F8 spec/eval. Suite = 41 scenarios;
served compact carries v0.9.1. **Committed locally** (commit ff67016).

**v0.9.1 VALIDATED 2026-06-24 — owner-approved full 41-suite run ($10.21, 98% cache, 0 errors).** After calibrating
the recurring narrow-regex false-fails (read each answer first): **36 PASS / 5 FAIL, and all 5 fails are the
honest-tic** (T9/10/23/27/30, ~12%). **Zero content failures, zero regressions; A/B/D all landed:** A — 0/41
emotional-mirror openers, the situation-and-pivot shape verbatim (T28 opening); B — T42 passes (CDB surfaced, uncertain
bucket elicited openly, no OAP/autism presumption), T39/T40 model answers; D — T16 passes with RDSP thresholds inline.
Evidence `golden_test_results_v091_full41_2026-06-24.json`. The honest-tic (C) + the opening register are now both
logged as **F8 enforcement targets** (the opening-register scan WORKED first try — scan-beats-prose holds; the
honest-tic residual is a weights problem). **Remaining = owner push decision for v0.9.1.**

**Group 1 — store-only→served data wiring (DECIDED; golden-gated; the enabler).** The rich operational layer is
populated but NOT in the served prompt (live counts as of 2026-06-23: `action_url` 38, `appeal_window` 44,
`retroactive_window` 40, `alt_action_urls` 10, `funding_period_rules` 38, `program_mechanics` 42, `fund_spend_catalog`
**82 rows**). Decisions: **1.1** wire action_url + alt_action_urls; **1.2** appeal_window + retroactive_window;
**1.3** funding_period_rules + program_mechanics (truncated); **1.4** fund_spend_catalog **ALL 82 rows** (full-vs-scoped
delta only ~5K tok on a ~182K-tok compact prefix; scoping = a new hand-maintained drift surface; RAG handles
selection at F1, not hand-curation now); **1.5** make `schema_compact_summary()` counts **data-derived from
`len(rows)`** (it currently hardcodes stale "91/72/65" into *served* context — same drift class as the stale
manifest; [[prompt-coverage-sync]]); **1.6** navigator `local_resources` rows OIFN + Plan Institute + Pathway to
Benefits (**OIFN also gets a local_resources row** distinct from the IF *program* row); **1.7** the 2 Passport
`program_interactions` rows + carryover correction — `kind`: `calculation_rule` for respite-removal, **new
`eligibility_rule` enum value** for the payee-exclusion (one `validate_data.py` + `schema.md` edit; correctness over
reuse). All into `COMPACT_FIELDS` / a new catalog block in `build_alpha_context.py`. [[store-only-vs-served-gate]].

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
