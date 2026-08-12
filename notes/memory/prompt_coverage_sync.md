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

**✅ DONE (2026-06-26) — the whole hardening ladder shipped.** Three changes, all live on main:
- **TINY** (3e408ff): the runtime-context header is data-derived (`_local_area_list`), killing an 8th stale
  served spot the guard hadn't anchored.
- **SMALL** (957b409): the human-only Version changelog is no longer served. A `<!-- SERVED-PROMPT-START -->`
  sentinel before `## Identity` + `read_served_prompt()` embed only content from the sentinel onward (whole-file
  fallback + warn if missing). Removed ~9.3K chars of self-contradicting noise (the stale "127 programs / 82
  local resources" + the literal "Hamilton is the only municipality covered") from the prefix. **Golden-gated:
  staged subset→full 44-suite, 32 PASS / 12 FAIL, $13.05, ZERO content regressions** (all fails = honest-tic F8
  residual + floor-regex noise; grounding/decline tests T11/T23/T32 all held). Evidence
  `golden_test_results_small_changelog_strip_full44_2026-06-26.json`.
- **MEDIUM** (153c130): the renderer's 3 area enumerations (LOCAL TIER header / geography_crosswalk list /
  "Covered local areas") are now computed from geography_crosswalk via `_area_groups` (single source) +
  `_local_area_breakdown()` — un-driftable; onboarding a region updates ONLY the CSV. Dropped the 3 computed
  blocks from the guard's `AREA_BLOCKS` (no literal names left). Served-output delta was purely cosmetic (naming
  consistency + reflow + a redundant 5→16 Simcoe-muni completeness bump) → owner-approved **gate-free** (same
  knowledge, no behavior content changed).

**Net state:** the data-derived facts (area lists + the runtime header) are now rung-1 (computed, can't drift);
the counts + 2 remaining `alpha_system_prompt.md` enumerations stay rung-2 (guarded by `check_coverage_sync.py`);
the hand-written-prose drift class is largely retired. FUTURE (deferred, see the plan): inject the `## Scope`
counts/area list too, to retire the data-fact surface almost entirely.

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

**⚠️ Sharding did NOT retire this (checked against the built artifact, 2026-08-11).** The coverage prose and
the derived COVERAGE INDEX both render into the shared **core** block, and none of it into any slice. Four
enumerations in `alpha_context_core.txt` changed when an area was onboarded: the §Scope counts, the "six
onboarded local areas" list, the `geography_crosswalk (34 rows — …)` municipality list, and the COVERAGE INDEX
itself (one line per area with its municipal counts).

**🔻 THE COUNTS ARE GONE (2026-08-11, session E0 Arm B — golden-gated, zero sustained regressions).** All three
derived-count classes left core: the schema-summary `programs (N rows)`-style counts (only for the four tables
a local change can move — the wholly-core tables keep theirs), the COVERAGE INDEX's per-area
`: 17 municipal programs, 24 local organizations` tail, and the hand-written Scope totals in
`alpha_system_prompt.md`. They were decoration — the model reads the rows themselves — and they were the last
thing making a local row add rewrite the shared core. Live per-area counts are now printed by
`validate_data.py` on every run, off the served path, which is where the wave tracker should read them.

**`check_coverage_sync.py` was INVERTED, not retired.** Its count check used to fail when a count went stale;
it now fails when a **derived count reappears** in the served prose. Nothing else would notice a re-widened
gate, and the failure would be silent — exactly this memory's failure mode, one rung up. Its
**area-completeness** check (the thing that caught the York omission) is untouched and still load-bearing.

**What this changed, and what it did not:** (a) **a local row add/remove in an already-covered area is now
slice-only** — core stays byte-identical, measured with a dummy Hamilton program and a dummy Toronto resource
— so its gate narrows structurally (see [[store-only-vs-served-gate]]); (b) **onboarding a new area still
rewrites core** and stays golden-gated, in three lines: the local-tier header list, the crosswalk municipality
enumeration, and that area's COVERAGE INDEX line. The AREA LIST cannot leave core — a family in an uncovered
area gets no slice, so that enumeration is the only thing that can answer "do you cover Ottawa?". So the
onboarding sync duty below still stands, minus the counts. The rung-1/rung-2 split below is what sharding
inherited, not something it changed.

**How to apply:** when onboarding a new local tier (or any data growth the prompt narrates), **also update the
frozen prompt's coverage prose** — the AREA lists in `alpha_system_prompt.md` (the "onboarded local areas"
enumeration + the Rule-6 in-the-local-tier list). **Do NOT add counts back** — `check_coverage_sync.py` now
fails on them. Then re-run the golden harness (it's a frozen-prompt change → owner-gated full run, [[answer-design-thread]]).
Better long-term: make the prose **defer to the served data** ("the local tier as listed in your context")
instead of hardcoding a city list, so it can't go stale. Counts to source from data, not memory: `programs.csv`
by `jurisdiction` (federal/provincial_on/local_on), `program_interactions.csv`, `local_resources.csv`,
distinct `serves_municipalities`. Related: [[data-integrity-guard]] (the regenerate step), [[prompt-iteration-ceiling]].
