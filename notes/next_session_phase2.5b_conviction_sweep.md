# Kickoff — Phase 2.5b: the Layer 1 conviction sweep + implementation

*Paste into a **fresh** session. Governed by [`plan_action_source_coverage.md`](plan_action_source_coverage.md)
(Phase 2.5) and the memory [[layer1-comprehensiveness-model]]. This is a **multi-session** effort — don't try
to do it all in one. The toolkit (2.5a) is built + validated; this runs it over Layer 1 to reach
**"world's-best Layer 1" conviction** — the explicit bar before Layer 2.*

---

## ⏱ CURRENT STATE (updated 2026-06-22 — resume here)

**✅ CENSUS COMPLETE + committed** — `notes/layer1_census_grid.md` (grid + triangulation + triaged gap list).
Triangulated vs Planning Network/Compass/beta logs/breadth-critic **and** the canonical canada.ca disability
hub + CRA PWD page (Chrome-MCP). **The remaining work is the DEEP-DIVE TIER (step 2 below).**

**Sweep-start decisions — RESOLVED (owner, 2026-06-22):**
- **Gap triage:** both provincial gaps come IN **as program rows** (SDA + early-childhood cluster).
- **Served-findings mechanic:** **exact-content queue** in `phase2.5_validation_findings.md` (NOT a staging
  branch). Store-only findings still written gate-free during the sweep.

**Prioritized deep-dive queue (next sessions).** "Clean over Tier 1–2" is the exit bar; the census-found
new programs are additive coverage to model alongside.

| # | Program | Tier / source | Chrome-MCP? | Notes |
|---|---|---|---|---|
| ✅ | SSAH, ODSP | Tier 1 | — | DONE (findings queued in `phase2.5_validation_findings.md`) |
| 1 | **DTC** | Tier 1 core (keystone gateway) | **yes** (canada.ca) | Highest leverage — CDB/RDSP/CWB-disab/child-DB/home-buyers all key off it |
| 2 | **CDB** (adult) | Tier 1 core | **yes** | Newer, simpler; DTC-gated |
| 3 | **RDSP** | Tier 1 core | **yes** | Grant/Bond mechanics, 10-yr clawback rule |
| 4 | **DSO** | Tier 1 core | no (ontario.ca) | Adult DS gateway → Passport |
| 5 | **Passport** (baseline+full) | Tier 1 core | no | Beta-surfaced depth gaps already known |
| 6 | **ACSD** | Tier 1 core | no | Child income support |
| 7 | **OAP** (foundational+core) | Tier 1 core | no | Watch sub-streams (Entry-to-School, Urgent Response) as depth |
| 8 | **ADP** | Tier 1 core | no | Devices; categories/co-pay mechanics |
| 9 | Tier 2: FMHC, Enhanced Respite, Trillium (+others) | Tier 2 | mixed | rich-mechanics |
| — | **Census-found NEW (model to row, batch Phase 3):** *fed* CPP Children's Benefit, Refundable Medical Expense Supplement, Excise Gasoline Tax Refund, MHRTC(thin), Home Buyers' Amount(thin) — **all Chrome-MCP**; *prov* Special Diet Allowance, Infant Hearing, Blind-Low Vision EI, Preschool Speech-Language, ICDP — WebFetch | new rows | See `layer1_census_grid.md` §3 |
| — | Already queued (don't re-discover): Independent Facilitation (OIFN), Mandatory Special Necessities (ODSP) | — | — | in queue / ODSP findings |

**Tip for the federal block:** bootstrap Chrome-MCP once (list_connected_browsers → select_browser →
tabs_context_mcp), then batch DTC+CDB+RDSP+the federal census-found programs in that one owner-in-the-loop
stretch. The two canonical federal pages already read this session:
`canada.ca/en/services/benefits/disability.html` + the CRA "Persons with disabilities" page.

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

1. **Census first (`layer1-census`).** ✅ **DONE 2026-06-22** → `notes/layer1_census_grid.md` (grid +
   triangulation + triaged gap list, committed). See CURRENT STATE block above.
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
