---
name: future-roadmap-doc
description: "notes/roadmap.md is the single consolidated working list of post-MVP milestones in rough priority order. Each item = a scoping STARTING POINT (what / value / trigger), not a spec; 'when' + requirements defined when pulled forward. Distinct from mvp_build_plan.md (MVP phases) and the long-term idea-bank memory."
metadata: 
  node_type: memory
  type: project
  originSessionId: d2211619-9678-4dfc-a397-da66206b04a9
---

Created 2026-06-11. Before this, forward items were scattered across `mvp_build_plan.md` (Phases 2/3 + a one-line "deferred"), the `antonio-wedge-and-longterm-roadmap` idea bank, and individual memories. `notes/roadmap.md` consolidates them into one ordered list.

**Structure:** Near-horizon (F1 retrieval/RAG · F2 user auth & accounts · F3 freshness pipeline · F4 geographic expansion) → Mid-horizon (F5 external public data-source discovery · F6 Layer 2 activation · F7 answer-design · F8 voice-lock/fine-tuning · F9 shareability/attribution/rate-limiting · **F14 eval-harness upgrade** — low-cost regular evals, promoted from the parking lot 2026-06-11, the enabler for F7's tuning) → Longer-horizon idea bank (F10 V2 hypothetical engine · F11 population/scope expansion · F12 wedge→platform · F13 monetization) → a parking lot of smaller deferred items (R6 office-routing metadata, drug-formulary integration, beta-surfaced threads).

**Added since (mid-June 2026):** **F14** eval-harness upgrade (shipped V1), **F15** help-maturity ladder (surface → pull → populate forms → doctor-completion guide), **F16** legalize 50/50 draws for ODSP families (policy/advocacy, parked), **F17** dedicated vertical small language model (vSLM), **F18** JTBD-mapped UI affordances (NEAR-TERM; the first user-facing/product-surface item — one-click entry points for *some* jobs, e.g. "summary for a new caseworker" = E2/E1 and "help me understand this form" = N1 + the F15 ladder; pairs with F7 guided-tiles + F15; v1 off conversation context, richer with Layer 2). **F3** now explicitly includes building out the runbook's **§8 Refresh path** (refresh an existing area / the whole landscape, within `landscape_onboarding_runbook.md`) + the `amount_url`-gap re-check + the `re_verification_trigger` sweep.

**Model & serving architecture arc (recorded 2026-06-17, new "## staged arc" section + F17):** the doc now frames how Layer 1 reaches the model as ONE deliberate, user-validation-gated progression — **Phase 1 prompt-context (now, all of Layer 1 in a 1h-cached ~212K prefix) → Phase 2 RAG (= F1, + the "data trap" that logs the fine-tune dataset) → Phase 3 fine-tune a frontier model (= F8, voice+reasoning into weights) → Phase 4 dedicated vSLM (= F17, ≈3–8B open-weights + LoRA, self-hosted, near-zero marginal cost + IP moat)**. The vSLM is a **hypothesis, not a commitment**. Three guardrails recorded: use existing embedding APIs early; don't over-rely on synthetic data; **keep RAG alive even at Phase 4** (facts stay retrieved/citable, never trained into weights — matches [[feedback-clean-eval-loop]]).

**Added 2026-06-18 (from the answer-design value-preview ideation):** **F19** — **deterministic benefits-estimator service** (near-horizon): compute per-program eligibility + amount *in code*, the LLM *narrates* — moves benefit summing OUT of the LLM (same principle as the banned-arithmetic rule). It's the safe path to **precise** value totals; **follows answer-design v1.1** (which ships the safe *range* version first). Also extended **F18** with a **value / progress-bar** affordance (downstream of v1.1's Value Preview) — recorded *with* its criticisms (a bar implies a hard denominator we don't have; "waiting" must read as a *complete* state not failure; depends on Layer 2/accounts + F19). Context: `answer_design.md` → "AD v1.1 — the Value Preview"; [[answer-design-thread]].

**F5 = the external-data milestone** added per owner request: a bounded research pass surveying programmatic public data sources, aligning each to a Layer-1 job + user value, and prioritizing — outcome may be "none" or "some." Sits before the next expansion wave.

**F14 status (2026-06-12):** harness **V1 SHIPPED** (commit `ff0e307` — `scripts/grade_golden_tests.py` +
`scripts/golden_assertions.py`). The F14 row in `notes/roadmap.md` now carries the consolidated **"deferred
to harness V2 (fast-follow)"** list — that's the single home for everything left out of V1: LLM-judge,
structural/shape assertions (needed for backlog Test 31), single-source-of-truth for scenarios, run-to-run
regression diff, `max_chars` recalibration. (Test *cases* to add live separately in the `golden_test_scenarios.md`
"Backlog" section, e.g. Test 31 — a scenario is not a harness feature.)

**Ordering is a hypothesis, not a commitment.** When an item is pulled forward, that's when its real scope/acceptance criteria/requirements get written; the doc just keeps the map and rough sequence. Living doc — add/promote/re-order freely.

Related: [[antonio-wedge-and-longterm-roadmap]], [[mvp-definition]], [[region-structure-audit]] (source of R6 + F5 context).
