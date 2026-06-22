# Kickoff — Phase 2.5b: the Layer 1 conviction sweep + implementation

*Paste into a **fresh** session. Governed by [`plan_action_source_coverage.md`](plan_action_source_coverage.md)
(Phase 2.5) and the memory [[layer1-comprehensiveness-model]]. This is a **multi-session** effort — don't try
to do it all in one. The toolkit (2.5a) is built + validated; this runs it over Layer 1 to reach
**"world's-best Layer 1" conviction** — the explicit bar before Layer 2.*

---

You are running **Phase 2.5b** for **Antonio** (helps Ontario caregivers of people with disabilities ≤65
discover + claim federal/provincial/local benefits). Ground yourself in: the plan above, the memories
[[layer1-comprehensiveness-model]], [[store-only-vs-served-gate]], [[gated-opus-run-approval]],
[[data-integrity-guard]], [[chrome-mcp-for-canada-ca]], [[reliability-over-polish]],
[[disability-relevance-inclusion-rule]], and the validation findings already captured in
[`phase2.5_validation_findings.md`](phase2.5_validation_findings.md).

## The toolkit you're running (built + validated in 2.5a)
Five flat skills under `.claude/skills/layer1-*` — invoke the **orchestrator `layer1-review`** for the model,
then use **`layer1-census`** (breadth) and **`layer1-program-deepdive`** (depth). The shared rubric is
`.claude/skills/layer1-program-deepdive/references/program-rubric.md`. **`layer1-program-deepdive` is validated**
(it caught a fabricated SSAH value + ODSP gaps). Scope = all three tiers (federal + provincial + local).

## The sweep (run in this order; expect to span sessions)

1. **Census first (`layer1-census`).** Build the coverage grid (category × jurisdiction × life-stage) +
   triangulate against independent maps; surface missing programs; triage in/out. **Likely its own session**
   (the canada.ca Benefits Finder needs Chrome-MCP — owner-in-the-loop). Output: the committed coverage grid +
   the gap list (in-scope → deep-dive; out → recorded with reason).
2. **Deep-dive, tiered (`layer1-program-deepdive`).** **Already done: SSAH + ODSP** (don't redo — their findings
   are queued). Remaining **Tier 1:** DTC, DSO, Passport, CDB, RDSP, ACSD, OAP, ADP. Then **Tier 2:** FMHC,
   Enhanced Respite, Trillium (+ any others). Then **Tier 3:** the simpler municipal subsidies. **Federal
   programs (DTC/CDB/RDSP/CPP-D) need Chrome-MCP** (canada.ca) — batch them in an owner-in-the-loop stretch;
   provincial/municipal fan out via WebFetch sub-agents. A few programs per session is realistic.

## Implementation (this is sweep + IMPLEMENTATION, not just discovery)
- **Store-only findings → WRITE them into Layer 1 during the sweep** (gate-free): new non-`COMPACT_FIELDS`
  columns (`program_mechanics`, `funding_period_rules`, etc.) + `fund_spend_catalog` rows. Run
  `validate_data.py` → `regenerate_artifacts.sh` (final step) → confirm byte-identical served prompt → commit.
- **Served findings → QUEUE with exact content** (append to `phase2.5_validation_findings.md`): new program
  rows, new `program_interactions`/`requirements`/`evidence`/`local_resources` rows, edits to served fields
  (e.g. the SSAH fabricated-value fix). **Do NOT write/ship these** — they bulk into the **single Phase 3 golden
  gate** ([[store-only-vs-served-gate]], [[gated-opus-run-approval]]). *(Optional mechanic: stage served writes
  on a branch instead of a notes-queue — owner's call at sweep start.)*

## Gates & coordination
- **Chrome-MCP for canada.ca / `.gc.ca`** needs the owner's browser; it's **canada.ca-only at the tool level**
  (the "On all sites" toggle doesn't extend it — see [[chrome-mcp-for-canada-ca]]). Plan federal work as one
  owner-in-the-loop block; use `curl`+`pypdf` (or the Read-tool fallback) for gov PDFs.
- **No golden run in 2.5b** — served changes are queued, not shipped. The one paid run is Phase 3's.

## Definition of done (Phase 2.5 overall)
Census complete (grid + gap list committed); `layer1-program-deepdive` run clean over **Tier 1 + Tier 2**;
store-only findings implemented + committed; all served findings queued with exact content; the plan tracker
updated. **Then write the Phase 3 prompt update** — fold the queued served findings + the new comprehensive
Layer 1 into [`next_session_phase3_ad_surfacing.md`](next_session_phase3_ad_surfacing.md) so Phase 3's golden
run validates answer-design against the final data. Then Phase 3 (fresh session, owner-controlled, golden-gated).

## Exit criterion for "Layer 1 conviction"
Census complete + deep-dive clean over Tier 1–2 → the bar to consider Layer 2 is met.
