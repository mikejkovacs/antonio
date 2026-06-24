---
name: answer-design-thread
description: "New strategic thread (2026-06-11): 'what makes a good answer' for our users. Problem is validated by early betas; answer QUALITY is now the open frontier. Living doc at notes/answer_design.md."
metadata: 
  node_type: memory
  type: project
  originSessionId: 2486f328-9bbf-4965-83c3-e9191ea5710f
---

After the first 3–4 beta calls, the **problem** is clearly validated and instantly legible — so the
sharpening focus shifts to **answer quality**: what a *good* Antonio answer looks like for someone
caring for a person with a disability.

**Living strategy doc: `notes/answer_design.md`.** Tracks the core tension (too long = overwhelming
vs too short = not valuable) and the dimensions to decide: length, level of detail, where to place
links (we can't do it all for them), and when an answer should be a narrative vs. a set of
instructions vs. a checkable task list vs. just *the one next thing*. Carries per-persona hypotheses
(caregiver = one-next-thing + checkable step; adjacent = forwardable/short; professional = source
links + checklist), v0 working principles, and an evidence log fed by calls + golden tests.

**LENGTH/ORDER/STRUCTURE LOGIC (2026-06-16, owner-endorsed "fantastic"):** the first real answer to the
core length tension, derived by pairing the resource teardown ([[leah-resource-teardown]],
`notes/resource_teardown_leah.md`) with all 8 beta notes. Five parts: (1) **applicable length, set by
the person asking** — short-vs-overwhelming is mostly an artifact of *genericness*; personalization
dissolves it (filter to the person, don't truncate; brevity is a consequence, not the goal); (2)
**completeness lives in the structure, not the surface** (surfaced answer + progressive disclosure + a
background to-do list the *service* holds, not the user); (3) **default shape** = orient → one next thing
→ the rest ordered → depth/deep-links; (4) **ordering** = dependency → time-sensitivity/value → proactive
surfacing (lead with most-important, then as comprehensive as applies — *not a rule of three*); (5)
**right length is a function of who's asking** (persona/moment calibrates). Full derivation +
when-to-use *Format & structure patterns* catalogue (orientation line, question-as-heading, comparison
table, grouped list, jargon sidebars, worked examples, deep links, non-obvious surfacing) in
`notes/answer_design.md`. **Committed to the source-of-truth too:** `v1_brief_internal.md` → Design
principles → "Applicable length, set by the person asking" (5-part compact version).

**Capture also flows through the beta calls:** `notes/beta_call_guide.md` now has an "On what makes a
good answer" `[Answer design]` question cluster in all three persona sheets (best asked while looking
at a real answer).

**PROACTIVITY PRINCIPLE (owner-stated 2026-06-11, core to Answer Design):** the goal is **not** to
answer only what was asked, and **not** precision for its own sake — it is to help the caregiver **gain
understanding and capture every benefit valuable to them, including ones they didn't know existed.**
Most people **don't know what they don't know**, so proactivity matters *more* than initially assumed.
Answer Design must get the model to **infer from the situation behind the question what else is
relevant** (not stay in the literal question's lane), and to *teach*. **Reconciles with the existing
"precision over volume / don't-over-apply" principle:** the dividing line is **applicability to this
person, not whether they asked** — *precision* = never surface the inapplicable; *proactivity* = always
surface the applicable-but-unrequested. The hard problem F7 must solve is doing the second without the first.

**Canonical case = CCC (from the 2026-06-11 LLM comparison, golden Test 3):** asked "what does DTC
unlock?", Antonio correctly *excluded* the Canada Caregiver Credit (CCC is modeled DTC-*independent*) —
literally precise, but CCC *applies* to the caregiver and they likely don't know it, so proactivity says
surface it anyway. **Not a data bug** (CCC + the independence rule are in Layer 1); the lever is answer
*behavior* (frozen v0.7 prompt → golden re-validation), and the golden Test-3 CCC must-have may itself
need rewording (it's not a DTC unlock). Confirm systematic across runs before tuning. Full writeup:
`notes/answer_design.md` (proactivity principle + CCC case) + `notes/llm_comparison.md`. Roadmap = F7.

**DISCOVERY / QUESTION DESIGN (owner-stated 2026-06-11, sibling of proactivity):** a good answer is
often **not one answer** — like a skilled caseworker, Antonio should ask, clarify, prod, and raise
things the user didn't know to consider. The hard muscle = knowing **when to ask a clarifying question
vs. when to just answer** (a 20-yr caseworker knows when a situation clearly means "do X" and when it
needs more questions). **Pairs with proactivity:** discovery *pulls* (ask), proactivity *pushes*
(surface unasked). Far more powerful in **Layer 2** (persistent profile + `question_map.md`; F6) but
start the muscle in **Layer 1**: ask the *one* question that would change the answer. This is also the
axis the single-turn LLM comparison couldn't test (discovery is inherently multi-turn). Affordance idea
logged: Gemini's shorter-answer-then-two-clickable-next-step-tiles ("where to from here?") — a UI lever
for guided progressive disclosure. Name TBD (discovery / question / progress / understanding design).
Full writeup in `notes/answer_design.md`.

**FIRST PRODUCT TEST (Gabe B., 2026-06-11 — caregiver + tech PM):** validated the live answer
experience (not overwhelming, warm, good direction, actionable quick-win; the **discovery muscle
visibly worked** — asked for age on partial info). Surfaced the gaps that define the **first focused
tuning cycle = 3 narrow items**: (1) **surface evidence/document requirements** when a condition is
named — *2nd canonical proactivity case, confirmed PURE BEHAVIOR not data:* `req_autism_diagnosis` /
`et_autism_diagnosis_letter` are mandatory on OAP and 42/79 programs carry a proof/assessment req, so
the data was there and the answer just didn't surface it; (2) **tactful income question** (ask early
but gently — "often these relate to your income; do you know last year's approx?"); (3) **wait-time
clarity** (surface the qualitative waits we hold). Also: he found it occasionally **too verbose**
(personal proclivity) → reinforces brevity + the table/format direction. These three push answers
*longer*, in tension with "not overwhelming" → resolve via progressive disclosure / table, not more
text. Full notes: `notes/user_feedback/2026-06-01_caregiver_GabeB.md`.

**EXECUTION = a focused F7 cycle, gated behind the F14 eval harness.** Sequence (next-session prompt
`notes/next_session_answer_design_tuning.md`): build minimal harness (deterministic assertions;
**LLM-judge EXCLUDED from V1**, fast-follow) → encode the 27 + author the 3 new scenarios → Opus
baseline → cheap iteration on *affected scenarios only* → **owner-gated** Opus validation. **Cost
strategy** ([[golden-run-cost-forecasting]]): iterate on affected scenarios on the *real* model
(~$1 each, confound-free), full ~$30 suite is the occasional regression gate; caching does NOT help a
tuning run by default (prompt change = cold prefix); cheap-model / trimmed-context dropped as
confounded. General proactivity/discovery stays the F7/F6 long game; these 3 are the narrow first slice.

**STATUS 2026-06-12 — harness V1 BUILT (steps 1–2 done, commit `ff0e307`); gated at step 3, owner HELD.**
`scripts/grade_golden_tests.py` (deterministic grader, PASS/FAIL/HUMAN-ONLY/NOT-RUN, `--ids` subset) +
`scripts/golden_assertions.py` (must-include / must-not / `max_chars` per id + universal ID-leak/banned-idiom
guards). Tests 28–30 authored (= the 3 items), each with a `max_chars` guard so progressive disclosure is
enforced, not just the new behavior; `golden_test_scenarios.md` now v0.4 (30 scenarios). Validated **free**
against the historical results: 26/26 PASS, 0 false-fails. Two durable gotchas for resuming: **(1)** the runner
reads `alpha_context_compact.txt`, so after editing v0.7 you MUST rerun `build_alpha_context.py --mode=compact`
or the change isn't in the run; **(2)** the free 1–26 baseline is slightly stale (data regenerated Jun 9–11
after that run), so a clean regression baseline wants a fresh full run. **Calibration principle baked in:**
machine assertions encode the correctness *floor* the known-good run actually met, never the wish-list ceiling
— if a human would pass differently-phrased output, broaden the assertion or move it to `human` (caught 5
false-fails this way: Test 1 needn't print "88,175"; Test 21 may name Rent Bank to explain the household split).
This principle should govern the eventual LLM-judge fast-follow too.

**Test 31 flagged for the NEXT batch (NOT this cycle):** "task-list overwhelm" — overwhelmed caregiver gets
the ONE next step, not a to-do dump (cross-persona: Gabe + Sophie P.). Recorded as a backlog entry in
`golden_test_scenarios.md` ("Backlog — planned scenarios"); deliberately NOT wired into the runner/grader.
Needs its OWN assertion type (lead-with-one-action / not-an-enumerated-list) — the `max_chars` guard bounds
length only, and a short answer can still be an overwhelming list.

**TUNING CYCLE RAN 2026-06-12 (targeted, ~$9 total Opus spend; owner approved targeted-only).** Baseline 27–30,
then tuned, then re-ran.
- **Tests 28 + 29 behaviors LANDED (v0.7.1, commit `ca3bfe5`).** One new prompt subsection ("Surface the two
  gating facts early"): when a condition is named → name the documentation requirement AND *ask if it's in hand*
  (T28, the discovery miss Gabe flagged); ask income *early + gently* with a soft "approximate income from last
  year's tax return" preface + skip option (T29). Verified: both now lead with the questions and defer detail
  (real progressive disclosure). **Test 30 (wait-time) already passed at baseline — no tuning needed.**
- **OPEN — owner's call, NOT resolved:** both tuned answers grew (~3.4–4.0K chars), so the *provisional* `max_chars`
  guard still fails on length. Fork: (A) accept + recalibrate the guard (behaviors done; ~600 words is short for
  landscape queries) vs (B) one more iteration for brevity. Behaviors are green either way. T29 is the longer/more
  bloat-prone (METC-for-accountant + CDCP could move to on-request).
- **Test 27 (65+ age-out) FIXED as a SEPARATE effort (v0.7.2, commit `c9dc4f9`).** Baseline failed (improvised
  ungrounded OAS/GIS/ODSP mechanics); added a warm age-out template (`decline_language_map.md` §6B) + prompt
  boundary discipline (name OAS/GIS/CPP as the *reason*, don't improvise the mechanics, pivot to in-scope
  future-planning). Now green. Residual: model surfaced a correct-but-ungrounded Service Canada number → logged
  as a VC-2 strike (`voice_calibration_log.md`), not tuned; fix is data-side (ground the standing handoff orgs).
- **STILL PENDING: the owner-gated FULL regression run (all 30 on Opus, ~$31).** Two prompt deltas (v0.7.1 +
  v0.7.2) since the last full run; a full pass confirms Tests 1–26 didn't regress. The income-early rule is the
  main regression-risk to watch (could over-trigger income questions in definition/decline queries).

**STATUS 2026-06-17 — SECOND F7 batch shipped as v0.7.4 (the usage-review fixes) + the pending full run, DONE.**
Three fixes from [[usage-review-first-learnings]], all **prompt, not data**: (a) **coverage refresh** (the
Toronto→McMaster slip was *stale prose* — "Hamilton-only / 54 programs" vs. the live 5-tier / 94-program data;
fixed counts + reframed Rule 6 + a never-name-out-of-locale rule; see [[prompt-coverage-sync]]); (b) **length**
→ a progressive-disclosure nudge **with a correctness-floor carve-out** (RDSP grant/bond thresholds stay inline —
caught a real regression mid-iteration where the first nudge dropped them, Test 16, fixed); (c) **alpha caveat
REMOVED** + a universal golden guard (owner: never appears). New **Test 32** (Toronto autism routing) regression-
locks the McMaster fix. **Full 31-scenario Opus gate (the long-pending full run): 25/31, ZERO regressions** —
v0.7.4 *fixed* baseline Tests 14/18 (caveat) + the McMaster slip; caveat 0/31. The 6 fails are pre-existing
residuals (honest-tic 10/23, DSO-timing-figure 2/25) + calibration (11, 29). The earlier-OPEN `max_chars` fork
on 28/29 is moot — both within guard now. **Commits `4c0d8ed` (prompt) + harness; pushed.**
**Harness calibration DONE same day (commit `fb2febe`, free re-grade, no API):** broadened over-literal regexes
that were failing *correct* answers — Tests **2, 11, 25, 29 now PASS** (DSO-timing nudge phrasings; federal-follows
phrasings; income "why" + a narrowed blunt-demand guard backstopped by the must-include soft-preface; London
search-term vs. fabricated-contact). Suite now **29/31**; the **lone remaining item is the VC-4 "honest"-framing
tic** (Tests 10, 23) — *deferred by owner* as a later voice pass (the ban already exists, it's a model-adherence
residual, three-strikes governed; per [[prompt-iteration-ceiling]] more prose has diminishing returns). **Test 31**
(task-list-overwhelm) still a backlog scenario — my new Toronto test took **id 32** to avoid the collision.

**STATUS 2026-06-17 — FORM+Discovery cycle KICKED OFF + executed through B3 (no model spend yet).** The seed
`notes/next_session_answer_design_form_discovery.md` was expanded into a full kickoff (three tracks: **A FORM**,
**B Discovery** [name crystallized], **C content-selection deferred to L2**) + owner clarifications folded in
(elicitation = LLM-reasoned guidance over the join graph, *not* a deterministic router; 3-band conviction stop-rule
+ stakes overlay; data-object single-source for scenarios). Then executed the no-spend tracks:
- **B0 DONE → `notes/question_priority_ranking.md`:** question priority *derived from the join graph* (74
  interactions: 18 cascade / 9 bypass / 22 calc-rule; 498 req-evidence joins). Findings: existing-enrollment facts
  rank P1 (DTC heads the federal cascade, DSO heads Passport+ODSP-bypass, **ODSP/OW is the biggest bypass head** —
  ~11 local programs auto-qualify off it). **"Documented disability" > "diagnosis category"** (79/94 accept *any*
  disability; only 15 narrow by category). **Income decision RESOLVED: ask-early/P1-tactful** (real eligibility
  gate for ACSD/CDCP/Trillium/Healthy Smiles + ~35 local) **but ask ODSP/OW status first** (bypasses income for 11).
- **B1 DONE → `notes/question_map_audit.md`:** `question_map.md` (v0.1) audited vs live Layer 1 + B0. Spine holds;
  **2 real gaps to ADD** (post-secondary enrollment for BSWD/CSG; housing need for the ~24 means-tested local
  housing/rec programs incl. York Housing Stability); **3 revisions** (diagnosis→"disability+documentation"; elevate
  ODSP/OW to P1 + add OW; income→P1-tactful); prune Category 10 as L2 profile-enrichment.
- **B3 DONE (harness V2 plumbing, free) → commits this session:** single-source `scripts/golden_scenarios.py`
  (runner imports; `golden_test_scenarios.md` now GENERATED by `gen_scenarios_doc.py`, `--check` in CI); multi-turn
  threading + per-turn grading; heuristic structural assertions (`max_questions`/`min_questions`/`must_not_reask`);
  **Test 33** (Batten/POA 4-turn, seeded from [[usage-review-first-learnings]]'s `training_references.md` #3) +
  **Test 34** (restraint/STOP-rule). Verified bidirectionally on mock data; existing 1–32 grades unaffected. Closes
  F14 V2 items **#2/#3/#6** (see [[future-roadmap-doc]]).
- **B2 + A DRAFTED & owner-reviewed → `notes/answer_design_b2_a_proposal.md`** (drop-in prompt language, NOT yet
  wired). Owner-reviewed edits folded: A1 table trigger = *grid-shaped*, not an option count (+ ragged-data "not
  specified" honesty); A2 = "match the unit the family **experiences** it in" (monthly-paid benefits → monthly;
  annual allocations + income thresholds → annual) — *not* a blanket "lead monthly"; stop-rule has **no default
  move** (reason the band from the situation; under uncertainty lean ask/confirm — a fast wrong answer erodes
  trust, and a question compounds once persistence exists); link last-verified dates skipped; Discovery = its own
  `##` section. Data-side figure-unit extraction (quote-not-compute) logged under roadmap **F1** (potential).
- **ANSWER DESIGN IS NOW A VERSIONED DISCIPLINE (decided 2026-06-17).** Canonical timeline = a **Version history**
  table at the top of `notes/answer_design.md`; convention **AD vMAJOR.MINOR**, status lifecycle DRAFTED → WIRED →
  VALIDATED, cross-linking the prompt version + golden tests. **This whole cycle = AD v1.0 (FORM+Discovery
  foundation)**, status DRAFTED+reviewed → becomes VALIDATED after the gated run.
- **WIRED + VALIDATED 2026-06-17 → prompt v0.8.0 = AD v1.0.** New top-level `## Discovery — ask, answer, or
  surface` section + FORM rules (grid tables, experienced-unit figures, plain-words-first, form-of-help). An
  **independent review pass** (agent + data checks) before the run caught 3 real issues, all fixed (DTC/HATC were
  miscalled "tax refund" — they're non-refundable; "nearly every"→"most"; a unit-rule self-contradiction). **Runner
  now CACHES** the 245K prefix (94–97% hit). **Gated run (owner-approved, ~$11 total): Scope B 11/12, Scope C full
  34-scenario gate 32/34.** Discovery + FORM validated positively (ODSP/OW-before-income, doc-surfacing, multi-turn
  POA, restraint, tables all fired). No v0.8.0 regression in Tests 1–32. Calibrated a handful of before-known-good
  assertions against real answers. Results: `golden_test_results_v080_full34_2026-06-17.json`.
- **⚠️ KEY FINDING — the VC-4 "honest"-tic is systematic (~29%, ~10/34) and the v0.7.3 prose ban is NOT holding**
  (UP from 12% pre-ban). The machine guard under-detects (catches ~2 of ~7 forms). A textbook
  [[prompt-iteration-ceiling]] case → needs a non-prose lever (fine-tune down-weight / hard self-check / accept till
  vSLM) + a strengthened guard. Full writeup: `voice_calibration_log.md` VC-4. **Owner decision pending.** This was
  the deferred A7 voice item; the run shows it's bigger than thought. *(Not a v1.0 behavior issue — separate voice
  residual.)*
- **Test-3 CCC reframing DONE 2026-06-18:** must-have reworded to reward proactively surfacing CCC as a
  *separately*-applicable, DTC-independent credit + a bounded machine must-not penalizing the false "DTC unlocks
  CCC" cascade. A1 comparison-table scenario shipped as **Test 35**.
- **NEXT UP = AD v1.1, lead item: the VALUE PREVIEW** (ideated + spec'd 2026-06-17/18; `answer_design.md` →
  "AD v1.1 — the Value Preview"). A bucketed "what's at stake" summary at the Discovery STOP point: 3 buckets
  (form-of-help) × certainty tiers (guaranteed/allocated/waitlisted/means-tested) as **orthogonal axes** →
  firm-floor + conditional-ceiling per bucket; tier-by-certainty (include all, label it; **surface the certainty,
  don't just use it internally**); **ranges-quoted-not-computed** (summing conditional figures collides with the
  banned-arithmetic rule). Precise totals gated on the new **F19 deterministic benefits-estimator service** (LLM
  narrates a code-computed result). Downstream: an **F18 value/progress-bar** (with its criticisms logged).

**Free-form generation + tone (Christine A., 2026-06-15):** a candidate answer-design capability —
Antonio *drafts* the open-ended narrative answers forms demand ("describe how your child struggles")
knowing the family, with **tone that avoids the deficit negative-spiral** (a real emotional harm — see
positioning §3/§9). Drafting = help-maturity ladder (populate forms); the **tone judgment = answer
design**. Christine also reinforced **proactivity** (surface changes on moves / age transitions —
she'd learned things reactively, too late) and a **fill-once source of truth** (Layer 2). In
`notes/answer_design.md` (evidence + open question). **The same generation capability extends to handoff
documents** — Leah B. (2026-06-15) wants a brief to bring a *new government care worker* up to speed
(they change/move; the family is the only constant; = JTBD E2). Both sit on the help-maturity ladder
(populate forms), with the **tone judgment** as the answer-design part.

**UPDATE 2026-06-23 — Phase 3 is the next answer-design session, and it's GATED.** The Phase-3 data-gate golden
run (full 34-suite, 0 data regressions) surfaced **5 answer-design concerns**, cross-filed in
`notes/answer_design.md` Evidence log (C1–C4) + `notes/next_session_answer_design_tuning.md`: **C1** wait-time
anchor not firing ("several years" vs the held "5+ years"), **C2** brevity/progressive-disclosure slipping under
broad queries, **C3** held salient figures dropped (OAP 88,175/67,509), **C4** landscape-answer completeness
(lead link + adjacent METC + DTC retroactivity). Theme: **C1/C2/C4 are *existing* rules under-firing** — a
[[prompt-iteration-ceiling]] signal (some need a golden assertion or a fine-tune, not more prose). **Owner-set
Phase-3 flow: REVIEW the candidate V1.1 items (Value Preview + DTC-cascade + capacity-aid + URL/action-surfacing
+ C1–C4) → owner gives each INCLUDE/EXCLUDE + the exact surfacing detail → IMPLEMENT + golden run, all gated.**
Do NOT implement AD v1.1 wholesale. **Version state RECONCILED (2026-06-23):** live prompt = **v0.8.1** (AD v1.0
at v0.8.0 VALIDATED 32/34; + VC-4 honest-tic scan at v0.8.1 VALIDATED, tic 32%→15%) — the earlier "v0.7.4" flag
was a changelog misread; the AD baseline is v0.8.1, next cycle = AD v1.1. Kickoff:
`notes/next_session_phase3_ad_surfacing.md`. See [[phase3-rowbuild-and-gated-answer-design]].

**Important:** this informs **future** prompt tuning + the golden rubric — it is NOT a change to the
frozen v0.7 prompt now. Capture and decide first. Relates to [[reliability-over-polish]],
[[mvp-validation-criteria]] (Trust/precision), [[caregiver-warm-nurse-tone]], [[beta-calls-first-learnings]],
[[future-roadmap-doc]] (F7).

---

**AD v1.1 SHIPPED & VALIDATED + the v0.9.1 voice/proactivity follow-on (2026-06-23/24).** The gated Phase-3 cycle
ran end-to-end: review → owner include/exclude → implement → owner-gated golden run → push. Two prompt versions
landed and are **live on origin/main**:
- **v0.9.0 (= AD v1.1):** store-only→served data wiring (action_url/windows/funding-rules/mechanics + the 82-row
  fund_spend_catalog + data-derived schema counts), navigator local_resources rows, 2 Passport interaction rows
  (new `eligibility_rule` enum), and the answer-design rules — URL/action-source surfacing (≥1-link floor + ~5
  ceiling + action-vs-explainer both-framing), wait-anchor (C1), held-figures (C3), the operational-layer batch
  (D5/7/8/9/15/17), the **Value Preview** (range-only, no grand total, no computed phased $), DTC cascade-vs-
  independent, education-not-gating (D4). Full 40-suite: 32/8, all 8 fails = honest-tic + 1 RDSP drop. Validated.
- **v0.9.1 (voice/proactivity tuning, owner A+B+D, NOT C):** **(A)** the opening register — situation-and-pivot,
  not emotional mirror ([[caregiver-warm-nurse-tone]]; banned opener + a 3rd pre-send scan). **(B)** the
  **proactivity THREE-BUCKET model** (the durable principle from this cycle): each adjacent benefit is *applicable*
  (state it) / *inapplicable* (silent, or why-not) / **uncertain** (hinges on a fact we lack → **DON'T name the
  speculative program; invite the gating fact with an open, non-leading question** — e.g. "tell me more about her
  situation / any diagnoses," never "have you looked at OAP?" or "does she have autism?"). Resolves the
  precision-vs-proactivity tension by *eliciting* the missing fact rather than guessing; applies invite-to-expand
  even on narrow queries. New scenario 42. **(D)** RDSP-floor guardrail (ranges/brevity never compress away the
  grant/bond thresholds). Full 41-suite: **36/5, all 5 fails = honest-tic; zero content failures/regressions; A/B/D
  all landed.** Validated + pushed.
- **Two deferred items now logged (don't lose):** **(1) honest-tic + opening register → F8 enforcement targets**
  (prose/scan only partially land deep voice tics — the honest-tic plateaus ~12-17%; the golden guards we wrote ARE
  the F8 spec/eval; see roadmap F8 + `voice_calibration_log.md` VC-4 + [[pre-send-check-over-prose]]). **(2) AD v1.2
  CANDIDATE:** broaden in-answer discovery to reason against the **full audit gate-set** (`question_map_audit.md` —
  e.g. post-secondary enrollment, housing-need), not just the top-tier priority shortlist now wired. Buildable
  without accounts; logged in `answer_design.md`.
- **2.9 capacity 3×3+HCCA grid + 2.10 curated "common challenges" field stay DEFERRED to the roadmap parking lot**
  (data-thin / needs a knowledge field). Ledger: `answer_design.md` → "AD v1.1 — the gated include/exclude review."
- **Question-priority mechanism today:** the live prompt does NOT consult `question_priority_ranking.md` at runtime
  (it's a design artifact, not served); its top-tier *conclusion* is distilled into the Discovery section as prose,
  and that guides per-turn asking via in-context reasoning (top-tier only, hand-synced snapshot). The long-term
  mechanism = [[question-design-architecture]].
