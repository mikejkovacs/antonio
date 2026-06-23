# Next session — Answer-design tuning: the 3 narrow items (harness-first)

*Copy this **entire document** and paste it as your first message in a fresh session — that's the whole
prompt, nothing else needed. Goal: make three narrow, high-confidence answer-design improvements to the
v0.7 prompt, the disciplined way — build a minimal eval harness first, baseline, iterate cheaply,
validate. This session **deliberately unfreezes v0.7** for these three changes only, with golden
re-validation as the guardrail.*

---

## STATUS (updated 2026-06-12) — harness built; gated at step 3

**Steps 1–2 are DONE and committed** (commit `ff0e307`), all zero-cost:
- **F14 harness V1 exists.** `scripts/grade_golden_tests.py` (deterministic grader: PASS/FAIL/HUMAN-ONLY/
  NOT-RUN, `--results` + `--ids` subset, exits nonzero on machine fail) reads
  `scripts/golden_assertions.py` (must-include / must-not / `max_chars` per scenario id + universal
  guards: no `int_*`/`prog_`/`req_`/`et_` ID leaks, no banned idioms). **No LLM-judge** (excluded per plan).
- **All 30 scenarios** are in `run_golden_tests.py`; **Tests 28–30 authored** (the 3 items) and documented
  in `golden_test_scenarios.md` v0.4, each with a `max_chars` guard so the progressive-disclosure target
  is enforced, not just the new behavior.
- **Validated free** against the historical `golden_test_results.json`: **26/26 PASS, 0 false-fails**
  (fixed 5 over-strict assertions during calibration), 27–30 correctly NOT-RUN.

**Resume at step 3.** Owner **HELD** the baseline run on 2026-06-12 (chose not to spend yet). Two gotchas a
resuming session MUST know:
1. **The runner reads `alpha_context_compact.txt`, NOT `alpha_system_prompt.md` directly.** After editing
   the v0.7 prompt (step 4), you MUST regenerate it: `python3 scripts/build_alpha_context.py --mode=compact
   > alpha_context_compact.txt` — or the tuning change won't be in the run at all.
2. **The free 1–26 baseline is slightly stale.** Those historical responses were generated from an older
   compact context — the data files (`programs.csv`, `local_resources.csv`, `geography_crosswalk.csv`) were
   regenerated Jun 9–11 after that run. v0.7 prompt is unchanged, but local-tier answers (18–26) may have
   shifted. So a clean regression baseline wants a fresh full run on the current context (the reason the
   full 30-scenario baseline ~$31 is the cleaner step-3 option vs leaning on the historical grade).

To iterate (step 4, confound-free): `python3 scripts/run_golden_tests.py --ids 28,29,30` →
`python3 scripts/grade_golden_tests.py --results golden_test_results_subset.json`.

**Calibration principle baked into the harness (keep it):** machine assertions encode the correctness
*floor* the known-good run actually met — NOT the wish-list ceiling. If a future answer phrases a must-have
differently but a human would pass it, broaden the assertion or move it to `human`; never let the harness
throw a red on output a human would accept. (This is why Test 1 doesn't require the literal "88,175," and
Test 21 doesn't ban naming Rent Bank — it legitimately explains the household split.)

---

## UPDATE 2026-06-23 — 5 concerns from the Phase-3 data-gate run (cross-filed here too)

The Phase-3 data-validation golden run (full 34-scenario suite against the live prompt + the new 127-program
data) passed clean on data (0 regressions) but surfaced **5 answer-design concerns** — cross-filed in
[`answer_design.md`](answer_design.md) Evidence log (C1–C4) and queued for the gated V1.1 include/exclude review
(see [`next_session_phase3_ad_surfacing.md`](next_session_phase3_ad_surfacing.md)). **Two of this doc's three
items recur on the live model:**
- **Item 3 (wait-time clarity) is NOT firing reliably** — Test 30: the model said "typically several years"
  instead of the held "5+ years" for OAP Core. The v0.7.1 rule landed in the prompt but doesn't produce the
  specific anchor under a real query.
- **The brevity / progressive-disclosure tension recurs** — Test 28: a broad query still produced a full
  program survey rather than lead-with-one-thing + offer-to-expand.
- **New (not in the original 3):** surface held salient figures (OAP 88,175 registered / 67,509 waiting were
  dropped, Tests 1/9); and landscape-answer completeness (a broad answer dropped the inline action link, an
  adjacent METC credit, and the DTC 10-yr retroactivity, Test 16).

**Implication for resuming this doc:** the F14 harness + the 3 items are still valid, but the headline lesson is
that *shipped rules under-fire* — so the next cycle should lean on **golden assertions that enforce the specific
behavior** (e.g. the literal wait anchor), and treat persistent under-firing as a [[prompt-iteration-ceiling]]
signal (candidate for fine-tune, roadmap F8). **Version state (RECONCILED 2026-06-23):** the live prompt is
**v0.8.1** (AD v1.0 wired at v0.8.0, VALIDATED 32/34; + the VC-4 honest-tic second pre-send scan at v0.8.1,
VALIDATED, tic 32%→15%) — the earlier "v0.7.4" flag was a changelog misread. So the tuning baseline is v0.8.1
and the next cycle is **AD v1.1**.

## Read first (load the context)

`memory/MEMORY.md` index, then especially: [[answer-design-thread]] (the spec + proactivity/discovery
principles + these 3 items), [[golden-run-cost-forecasting]] (**the cost strategy — read closely**),
[[future-roadmap-doc]] (F7 answer-design, F14 eval harness), [[prompt-iteration-ceiling]] (what
prompt-only can/can't do), [[feedback-clean-eval-loop]] (same-model principle), [[reliability-over-polish]],
[[caregiver-warm-nurse-tone]], [[tone-language-habits]]. In the repo: `notes/answer_design.md` (the
living spec — the 3 items are in the evidence log + open questions), `notes/user_feedback/2026-06-01_caregiver_GabeB.md`
(the product test that surfaced them), `alpha_system_prompt.md` (v0.7 — the thing we're tuning),
`scripts/run_golden_tests.py` (the runner to extend), and the golden-test scenario doc/results it uses.

## The 3 narrow items (the whole scope of this session)

All three came from Gabe B.'s product test; all are **answer-behavior** (data already supports them):

1. **Surface evidence / document requirements.** When a user names a condition, the answer should
   note the documentation/assessment the relevant programs require and ask if they have it. *Confirmed
   pure-behavior:* `req_autism_diagnosis` → `et_autism_diagnosis_letter` is `mandatory, primary` on
   OAP-Core & OAP-Foundational (latter also mandates `et_psychoed_assessment`); 42/79 programs carry a
   proof/assessment requirement (`data/program_requirement_evidence.csv`).
2. **Tactful income question.** Income gates many programs, so ask early — but gently, never a blunt
   "what's your income." Use a soft preface: *"Often these benefits relate to your income — do you know
   your approximate income from last year's tax return?"*
3. **Wait-time clarity.** For allocated/waitlisted programs, state the typical wait plainly so parents
   can set expectations (the qualitative waits are already in the program summaries — e.g. OAP-core
   "5+ years," full Passport "several years," residential "5–10").

**Hold the tension:** all three push answers *longer*, which collides with Gabe's own "not overwhelming"
(and "too verbose sometimes"). Resolve via **progressive disclosure** (mention briefly, expand on
request) — not more text. This balance is exactly what the golden scenarios must pin down.

**Out of scope:** general proactivity/discovery (the F6/F7 long game), the CCC case, any data changes,
the table/UI format idea (front-end). These 3 narrow items only.

## The sequence (this is the plan the owner approved)

1. ~~**Build the minimal F14 harness.**~~ ✅ DONE (commit `ff0e307`) — see STATUS above.
2. ~~**Encode the existing 27 + author the 3 new scenarios.**~~ ✅ DONE — Tests 28–30 authored, the 3 new
   ones carry `max_chars` brevity guards, and the existing 26 are calibrated to pass on the known-good run.
3. **Opus baseline run (full suite, owner-gated).** ← **RESUME HERE.** Establishes current 27 health (incl. **Test 27**,
   the 65+ age-out, which has never been run) and shows the 3 new scenarios red. ~$30.
4. **Tune v0.7** for the 3 items, iterating by running **only the affected scenarios on the REAL model**
   (~$1 each) — confound-free. **Do NOT use a cheaper model or trimmed context** — both are confounded
   (different capability optimizes for the wrong target; trimming removes the breadth answers need).
   See [[golden-run-cost-forecasting]].
5. **Decide whether a final full Opus validation run is needed** (owner + judgment). The point is to get
   the 3 items green without regressing the 27; if the targeted runs + a read of the diff give
   confidence, a second full run may be optional — but it's the clean way to confirm no regressions.
   **Any full Opus run is owner-gated.**

## Cost strategy (so we tune without paying ~$30/idea)

- **Iteration ≠ validation.** Iterate on the **affected scenarios only, on the real model** (~$1 each).
  Reserve the **full ~$30 suite** for the occasional **regression gate** (baseline + maybe final).
- **Caching does NOT help a tuning run by default** — changing the prompt makes the edited portion a
  cold prefix. (Conditional lever: order the prompt so the stable Layer 1 bulk sits behind a
  `cache_control` breakpoint and edits land in the tail — verify ordering before relying on it.)
- **Cheap-model / trimmed-context: do not use** for real tuning (confounded; violates the clean-eval
  principle).

## Standing constraints

- This session unfreezes v0.7 **only** for these 3 narrow items; everything else stays frozen.
- **Every full Opus run is gated on the owner** — never trigger one without explicit go-ahead.
- Caregiver-warm tone; reliability-over-polish; the [[tone-language-habits]] do-not-use list applies to
  any copy in prompts/scenarios too.
- Commit meaningful chunks; pause before pushing if it would trigger a pointless redeploy.
