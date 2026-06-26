---
name: prompt-coverage-sync
description: "The frozen prompt's hand-written coverage prose (program counts + which municipalities are covered) drifts from the live Layer 1 data as tiers are onboarded — keep it in sync, it's a real answer-quality bug, not cosmetic."
metadata: 
  node_type: memory
  type: project
  originSessionId: 7af409fa-c4a3-4d7a-a811-b0b94158b2c6
---

`alpha_system_prompt.md` contains **hand-written prose describing coverage** — the program/diagnosis/rule
counts in §Scope and the "which municipalities are covered" framing in Hard Rule 6. This prose **drifts from
the data** as local tiers are onboarded, and the drift is a **real answer-quality bug, not cosmetic**.

**What happened (v0.7.4, 2026-06-17):** the prose still said *"Hamilton is the only municipality covered / 54
programs"* long after the data grew to **5 local tiers (Hamilton/Toronto/Peel/Halton/York) / 94 programs**.
Because the served `alpha_context_compact.txt` = this prose **+** the generated Layer-1 data, the model was
handed a context that **contradicted itself** (data section: 5 tiers; prose: Hamilton-only). It rationally
distrusted the (correct, rich) Toronto data and borrowed Hamilton's "McMaster" autism program for a Toronto
family — the live [[usage-review-first-learnings]] slip. So a *prose-vs-data* contradiction degrades **every
non-Hamilton local answer**, not just one slip.

**Why it drifts:** the **generator** (`scripts/build_alpha_context.py`) auto-describes the tiers correctly
(its header already listed all 5), so the *data* stays current via `regenerate_artifacts.sh`. Only the
**hand-written prompt prose** is manual — and onboarding runbooks ([[landscape-onboarding-runbook-plan]]) focus
on the data, so the prose gets forgotten.

**Recurrence + a SECOND drift site (2026-06-26, Simcoe onboarding):** synced again for the County of Simcoe
(127→**137** programs / 67→**77** municipal / 95→**96** interactions / 82→**94** local resources; "five"→"six
onboarded local areas"). Caught a **second drift location beyond `alpha_system_prompt.md`**: the GENERATOR's own
hand-written schema-summary prose in `build_alpha_context.py` (the "Covered local areas:" line) had **silently
omitted York** since the York onboarding — so the generator is NOT fully self-describing; its prose blocks
(local-tier header, crosswalk municipality list, the two-tier bridging block, "Covered local areas") are also
manual and also drift. **Sync BOTH files when onboarding a tier.**

**How to apply:** when onboarding a new local tier (or any data growth the prompt narrates), **also update the
frozen prompt's coverage prose** — in BOTH `alpha_system_prompt.md` (§Scope counts + the Rule-6 in-the-local-tier
list) AND the `build_alpha_context.py` schema-summary prose blocks — and re-run the golden harness (it's a frozen-prompt change → owner-gated full run, [[answer-design-thread]]).
Better long-term: make the prose **defer to the served data** ("the local tier as listed in your context")
instead of hardcoding a city list, so it can't go stale. Counts to source from data, not memory: `programs.csv`
by `jurisdiction` (federal/provincial_on/local_on), `program_interactions.csv`, `local_resources.csv`,
distinct `serves_municipalities`. Related: [[data-integrity-guard]] (the regenerate step), [[prompt-iteration-ceiling]].
