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

**Why it drifts:** the program *rows* stay current via `regenerate_artifacts.sh`, but the **hand-written
coverage prose is manual and lives in ~7 spots** — and onboarding focuses on the data, so a spot gets forgotten.
(NB an earlier version of this memory wrongly claimed the generator "auto-describes the tiers correctly"; it does
NOT — `build_alpha_context.py`'s schema summary is itself hand-written prose, see below.)

**✅ FIXED WITH A MECHANISM (2026-06-26): `scripts/check_coverage_sync.py`.** Twice-burned → stop relying on
vigilance. The guard derives the canonical area set + counts from `data/` and fails (exit 1, precise message) if
any *anchored enumeration block* is missing an area or any live Scope count is stale. Wired into BOTH
`regenerate_artifacts.sh` (final step, `set -e`) AND CI (`validate` job in `.github/workflows/validate-data.yml`).
The 7 enumerating spots it guards: alpha_system_prompt.md ×3 (Scope counts line, the "onboarded local areas"
list, the Rule-6 grounding parenthetical) + the `**Schema target:**` header; build_alpha_context.py ×3 (the
`LOCAL TIER (...)` header, the geography_crosswalk municipality list, the `Covered local areas:` line). It does
NOT police the dated Version changelog (see the open item). Proven: it caught the line-13 `Schema target` miss I
made *during* the Simcoe sync before I fixed it. Mechanism over vigilance ([[pre-send-check-over-prose]],
[[data-integrity-guard]]).

**OPEN (golden-gated, owner's call): the served Version changelog carries stale counts.** The renderer embeds
the WHOLE `alpha_system_prompt.md` (incl. its growing top-of-file Version changelog) into the served context, so
the model is served OLD count-claims (e.g. the v0.9.0/AD-v1.1 "127 programs / 82 local resources" line) and even
the literal v0.7.4 phrase "Hamilton is the only municipality covered" — all contradicting the correct live Scope.
The live numbers are right; the changelog is historical noise + a self-contradiction surface. Fix = stop serving
the changelog (strip the Version/frontmatter block before embedding, or move it out of the served file) — a
SERVED change → golden-gated, so flagged for a future gated batch, not done unilaterally.

**Scoped + planned (2026-06-26): `notes/plan_coverage_prose_hardening.md`.** The full hardening ladder
(inject-from-data > guard > vigilance) with two implementable changes: SMALL = strip the changelog from served
(sentinel slice in the renderer; ~30min + 1 golden run); MEDIUM = inject the renderer's 3 area enumerations from
`geography_crosswalk` (output-preserving → aims gate-free). The "tiny fix" already landed (commit 3e408ff): the
runtime header is now data-derived via `_local_area_list()` — found + fixed an 8th stale served spot the guard
hadn't anchored, which is exactly why inject-from-data beats guard-every-spot.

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
