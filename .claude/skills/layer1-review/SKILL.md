---
name: layer1-review
description: >-
  The orchestrator for this project's Layer 1 Comprehensiveness Toolkit — routes between the four Layer 1 skills
  and describes how they compose. USE THIS SKILL when the task is broad or cross-cutting Layer 1 work where the
  right sub-skill isn't obvious: "improve Layer 1", "make our data comprehensive", "run the conviction sweep",
  "I want world's-best coverage of the Ontario disability landscape", "audit and fix Layer 1", "where are the
  holes in our data", or when several of breadth/depth/onboarding/refresh are in play at once. It picks and
  sequences layer1-census (breadth), layer1-program-deepdive (depth), layer1-onboard-area (new geography), and
  layer1-refresh (re-verify). If the task clearly maps to exactly one of those, you can invoke that one directly.
---

# Layer 1 Review — Orchestrator

The four Layer 1 skills are the tools; this is the map of **how they compose**. Layer 1 is the heart of the
product — the explicit goal is a **world's-best understanding of the Ontario disability landscape**, the bar
that must be met before Layer 2 is built ([[layer1-comprehensiveness-model]]). The toolkit exists because we
kept *finding holes*; these skills make comprehensiveness a **mechanism**, not vigilance.

**"Ontario disability landscape" = all three tiers, from the resident's perspective.** A person in Ontario
relies on **federal** (as it applies in Ontario), **provincial** (`provincial_on`), AND **local** (`local_on`)
programs — "provincial" only denotes *where they live*, it does not narrow scope to provincial programs.
World's-best means world's-best across all three tiers. *(The method is province-agnostic; the Ontario
specifics — sources, program set, geographies — are swappable parameters for a future multi-province expansion,
roadmap F11. Broadening = re-parameterize, not rewrite.)*

## The four levels (route by the question being asked)

| If the question is… | Use | What it answers |
|---|---|---|
| "Are we missing whole programs?" (breadth) | **`layer1-census`** | Is the program *set* complete? |
| "Add a new region/municipality" | **`layer1-onboard-area`** | Bring a new geography into the landscape (wraps the onboarding runbook). |
| "Model/review THIS program to depth" | **`layer1-program-deepdive`** | Is *this program* modelled to caseworker depth? (drives the shared rubric) |
| "Re-verify what we have" (cadence/trigger) | **`layer1-refresh`** | Is our *existing* data still true? (wraps the runbook refresh path) |

The shared **rubric** (`../layer1-program-deepdive/references/program-rubric.md`) is the depth spine — both the
deep-dive and onboarding use it; the census uses it to judge whether a cell is genuinely covered.

## How they compose

- **Conviction sweep (the headline composition):** `layer1-census` **first** (confirm the set, surface missing
  programs), **then** `layer1-program-deepdive` over the programs, **tiered** — Tier 1 high-stakes core
  (DTC, ODSP, DSO, Passport, CDB, RDSP, ACSD, OAP, ADP) → Tier 2 rich-mechanics (SSAH, FMHC, Enhanced Respite,
  Trillium) → Tier 3 simple municipal subsidies. **Exit criteria for "Layer 1 conviction":** census complete +
  deep-dive clean over Tier 1–2. That's the bar before Layer 2.
- **New geography:** `layer1-onboard-area`, which itself calls `layer1-program-deepdive` for each new local program.
- **Steady state:** `layer1-refresh` on cadence; when it finds a program needs more than field-level freshening,
  it escalates to `layer1-program-deepdive`. A refresh that uncovers a rename can re-trigger `layer1-census`
  (a rename often reveals a sibling program).
- **Invoke in part or in full:** run one skill for a scoped task, or chain them for a sweep. This orchestrator is
  the front door; the sub-skills also auto-trigger on their own descriptions and can be invoked directly.

## Cross-cutting disciplines (every sub-skill inherits these)
- **Source document, not landing page; verify every fact to the live source; `N/A` beats a confident guess**
  ([[reliability-over-polish]], [[model-programs-full-depth]]). **All 12 rubric dimensions clear the same bar
  and work in concert — a gap in any one breaks the program.** The two historically-*skipped* dimensions
  (#6 how-the-money-works, #9 who-can-be-paid) get extra **vigilance** so they aren't skipped again — that's
  attention, not higher priority; the others are never lightened to compensate.
- **Gate-awareness** ([[store-only-vs-served-gate]]): store-only additions (new non-`COMPACT_FIELDS` columns;
  `fund_spend_catalog`) are gate-free; **served** changes (new rows in `programs` / `program_interactions` /
  `requirements` / `evidence_types` / `program_requirement_evidence` / `local_resources` / `geography_crosswalk`,
  or edits to served fields) are **golden-gated** — owner-approved run, or batch into the answer-design (Phase 3)
  gate ([[gated-opus-run-approval]]). Tag every finding.
- **Data-integrity** ([[data-integrity-guard]]): `validate_data.py` → `regenerate_artifacts.sh` as the FINAL
  step → confirm store-only by construction (`git diff --quiet` the compact + web/prompt copy).

## Where the toolkit lives
All five skills are flat under `.claude/skills/` with the `layer1-` prefix (Claude Code doesn't discover nested
skills): `layer1-census`, `layer1-onboard-area`, `layer1-program-deepdive` (holds the shared `references/`),
`layer1-refresh`, `layer1-review`. The conceptual model is in memory [[layer1-comprehensiveness-model]]; the
phase plan is `notes/plan_action_source_coverage.md` (Phase 2.5) and roadmap **F20**.
