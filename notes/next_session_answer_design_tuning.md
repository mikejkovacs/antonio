# Next session — Answer-design tuning: the 3 narrow items (harness-first)

*Copy this **entire document** and paste it as your first message in a fresh session — that's the whole
prompt, nothing else needed. Goal: make three narrow, high-confidence answer-design improvements to the
v0.7 prompt, the disciplined way — build a minimal eval harness first, baseline, iterate cheaply,
validate. This session **deliberately unfreezes v0.7** for these three changes only, with golden
re-validation as the guardrail.*

---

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

1. **Build the minimal F14 harness** — reuse `scripts/run_golden_tests.py`. Add: a scenario format with
   **deterministic machine-checkable assertions** (must-include / must-not / regex), a runner that can
   target a **subset** of scenarios, and a pass/fail report. **LLM-judge grader is EXCLUDED from V1**
   (fast-follow later). Keep it genuinely minimal.
2. **Encode the existing 27** as assertions where they're machine-checkable (keep human judgment for
   the tone-graded ones), **and author the 3 new scenarios** with assertions that define "good" — e.g.
   item 1: input *"My son is 3 and autistic — what can we get?"* → assert the answer mentions the
   diagnosis/assessment requirement AND asks if he has it, *briefly*. Do this **before** tuning (define
   good first). The 3 new ones should go **red on baseline** — that proves they capture a real gap.
3. **Opus baseline run (full suite, owner-gated).** Establishes current 27 health (incl. **Test 27**,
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
