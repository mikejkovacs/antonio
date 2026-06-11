---
name: region-structure-audit
description: "Layer 1 geographic-structure audit (2026-06-11) — verdict: multi-axis crosswalk is the right structure (affirm, don't rebuild); 6 Ontario Health regions do NOT bind any program (don't add as axis); oh_athome_region is NOT stale; one real gap = unstructured region-vs-city administering tier. Findings at notes/region_structure_audit.md, AWAITING owner sign-off before any schema/data edit."
metadata: 
  node_type: memory
  type: project
  originSessionId: d2211619-9678-4dfc-a397-da66206b04a9
---

Triggered by Lynn A.'s beta-call mention of "six Ontario Health regions" ([[beta-calls-first-learnings]]). Ran a source-grounded multi-agent pass (one agent per administrative geography, each adversarially verified). Findings + recommendation doc: **`notes/region_structure_audit.md`**. **No `schema.md`/data edits made — owner must approve recommendations first.**

**Verdicts:**
- **Multi-axis crosswalk = correct structure.** Ontario has ~7 non-aligned regionalization schemes; a single nested hierarchy can't represent it. `geography_crosswalk.csv` already resolves each municipality into 5 parallel non-coincident axes (`cmsm`, `dso_region`, `oh_athome_region`, `ctc_name`, `school_boards`), all reaching runtime via `build_alpha_context.py` compact fields. Affirm it. The handoff's "single municipal layer in tension with health regions" worry was unfounded.
- **6 Ontario Health regions → DO NOT ADD.** They're a planning/funding/governance layer (province → OH → 6 offices → OHTs), no individual intake, gate no benefit. A rollup *above* the 14 atHome areas. Lynn described the funding flow correctly but conflated it with eligibility. Keep only as a documentation note (+ warn that 6-OH / 14-atHome / 9-DSO labels lexically collide — don't cross-wire).
- **`oh_athome_region` is NOT stale** (corrected a going-in hypothesis). The 14 legacy-LHIN branch names are still the *operative* home-care intake branches in 2026; only the legal entity consolidated into one Crown agency (Ontario Health atHome, 2024-06-28). Geography intact, postal-code routing into 14 branches. Fix = wording in `notes`, not data.
- **One real gap = `administering_tier`.** Region-vs-city delivery tier for `local_on` programs lives only in free-text; Peel keeps specialized transit *regional*, Halton keeps it *municipal* (inverted). Recommend a structured `region`/`city`/`single_tier` enum on `local_on` program rows (program table, not crosswalk). The only substantive change; rest are doc/wording.

**Three-tier binding frame (the real analytic lens):** Tier A eligibility/amount geography = none in scope (ODSP Remote Communities Allowance north of 50th parallel is the lone exception, out of scope). Tier B routing geography = `cmsm`/`dso_region`/`oh_athome_region`. Tier C provider geography = `ctc_name`/`school_boards` (IEP is province-uniform, board = delivery not gate). Tier D planning = the 6 OH regions (model nothing). Migration quarantined to crosswalk + renderer schema summary; v0.7 voice prompt untouched ([[landscape-onboarding-runbook-plan]]).

Related: [[cmsm-city-program-split]], [[model-programs-full-depth]], [[layer-one-freshness-commitment]], [[v1-population-bounds]].
