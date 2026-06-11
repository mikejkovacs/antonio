---
name: region-structure-audit
description: "Layer 1 geographic-structure audit (2026-06-11) — verdict: multi-axis crosswalk is the right structure (affirm, don't rebuild); 6 Ontario Health regions do NOT bind any program (don't add as axis); oh_athome_region is NOT stale; one real gap = unstructured region-vs-city administering tier. Findings at notes/region_structure_audit.md. R1-R5 APPROVED + IMPLEMENTED (commit 5996ae8); R6 deferred."
metadata: 
  node_type: memory
  type: project
  originSessionId: d2211619-9678-4dfc-a397-da66206b04a9
---

Triggered by Lynn A.'s beta-call mention of "six Ontario Health regions" ([[beta-calls-first-learnings]]). Ran a source-grounded multi-agent pass (one agent per administrative geography, each adversarially verified). Findings + recommendation doc: **`notes/region_structure_audit.md`**.

**Implementation status (2026-06-11, commit 5996ae8):** owner approved R1-R5; all implemented. R1 = three-tier frame + multi-axis design documented in `schema.md` (new "Geography model" section). R2 = 6 OH regions documented as planning-only, NOT added as axis. R3 = `oh_athome_region` reworded (current, not stale), `last_verified_date` bumped to 2026-06-11. R4 = `administering_tier` enum (region/city/single_tier) added to all `local_on` `programs.csv` rows + surfaced to runtime via `build_alpha_context.py` (schema bumped to v0.14). R5 = IEP/CTC clarifications. `alpha_context_{compact,full}.txt` regenerated; v0.7 voice prompt untouched. **R6 (encode MCCSS-5 + OAP-9 office routing) = DEFERRED** — only a "where do I send the form" last-mile feature; SSAH/ACSD regional office is the lone generic spot today (everything else covered by `contact_url` + `local_resources`).

**Verdicts:**
- **Multi-axis crosswalk = correct structure.** Ontario has ~7 non-aligned regionalization schemes; a single nested hierarchy can't represent it. `geography_crosswalk.csv` already resolves each municipality into 5 parallel non-coincident axes (`cmsm`, `dso_region`, `oh_athome_region`, `ctc_name`, `school_boards`), all reaching runtime via `build_alpha_context.py` compact fields. Affirm it. The handoff's "single municipal layer in tension with health regions" worry was unfounded.
- **6 Ontario Health regions → DO NOT ADD.** They're a planning/funding/governance layer (province → OH → 6 offices → OHTs), no individual intake, gate no benefit. A rollup *above* the 14 atHome areas. Lynn described the funding flow correctly but conflated it with eligibility. Keep only as a documentation note (+ warn that 6-OH / 14-atHome / 9-DSO labels lexically collide — don't cross-wire).
- **`oh_athome_region` is NOT stale** (corrected a going-in hypothesis). The 14 legacy-LHIN branch names are still the *operative* home-care intake branches in 2026; only the legal entity consolidated into one Crown agency (Ontario Health atHome, 2024-06-28). Geography intact, postal-code routing into 14 branches. Fix = wording in `notes`, not data.
- **One real gap = `administering_tier`.** Region-vs-city delivery tier for `local_on` programs lives only in free-text; Peel keeps specialized transit *regional*, Halton keeps it *municipal* (inverted). Recommend a structured `region`/`city`/`single_tier` enum on `local_on` program rows (program table, not crosswalk). The only substantive change; rest are doc/wording.

**Three-tier binding frame (the real analytic lens):** Tier A eligibility/amount geography = none in scope (ODSP Remote Communities Allowance north of 50th parallel is the lone exception, out of scope). Tier B routing geography = `cmsm`/`dso_region`/`oh_athome_region`. Tier C provider geography = `ctc_name`/`school_boards` (IEP is province-uniform, board = delivery not gate). Tier D planning = the 6 OH regions (model nothing). Migration quarantined to crosswalk + renderer schema summary; v0.7 voice prompt untouched ([[landscape-onboarding-runbook-plan]]).

Related: [[cmsm-city-program-split]], [[model-programs-full-depth]], [[layer-one-freshness-commitment]], [[v1-population-bounds]].
