# Kickoff — Phase 2.5b: the Layer 1 conviction sweep + implementation

*Paste into a **fresh** session. Governed by [`plan_action_source_coverage.md`](plan_action_source_coverage.md)
(Phase 2.5) and the memory [[layer1-comprehensiveness-model]]. This is a **multi-session** effort — don't try
to do it all in one. The toolkit (2.5a) is built + validated; this runs it over Layer 1 to reach
**"world's-best Layer 1" conviction** — the explicit bar before Layer 2.*

---

## ⏱ CURRENT STATE (updated 2026-06-22 after the PROVINCIAL Tier-1 block — resume at Tier 2)

**✅ CENSUS COMPLETE + committed** — `notes/layer1_census_grid.md` (grid + triangulation + triaged gap list).
**✅ FEDERAL Tier-1 core COMPLETE** — DTC + CDB + RDSP (Chrome-MCP block, 2026-06-22; commits
`e6321a8`/`63c12e5`/`109b465`; artifact `notes/phase2.5_federal_deepdive.md`).
**✅ PROVINCIAL Tier-1 core COMPLETE (2026-06-22)** — **DSO, Passport (baseline+full), ACSD, OAP
(foundational+core), ADP** all deep-dived via WebFetch sub-agents over the governing docs (MCCSS
Application-Entity directives, Apr-2023 Passport Guidelines PDF, ACSD form, OAP Core Guidelines, July-2023 ADP
Manual). **Store-only findings APPLIED + committed** (gate-free; compact served prompt verified byte-identical):
`program_mechanics`/`funding_period_rules`/`appeal_window`/`retroactive_window`/`notes`/`legislation_reference`
on all 7 rows + **43 new `fund_spend_catalog` rows** (ACSD 18, ADP 16, OAP-Core 9). DSO + Passport re-verified
STRONG/clean. **Served findings queued** in `phase2.5_validation_findings.md` (the ADP `program_type`
vendor-billed-direct correction is the headline; 2 agent false-alarms adjudicated + dropped). **The remaining
deep-dive work is Tier 2 + the census-found NEW provincial/federal rows.**

**Sweep-start decisions — RESOLVED (owner, 2026-06-22):**
- **Gap triage:** both provincial gaps come IN **as program rows** (SDA + early-childhood cluster).
- **Served-findings mechanic:** **exact-content queue** in `phase2.5_validation_findings.md` (NOT a staging
  branch). Store-only findings still written gate-free during the sweep.

**Prioritized deep-dive queue (resume at #6 below — Tier 1 core all ✅).** "Clean over Tier 1–2" is the exit
bar; the census-found new programs are additive coverage to model alongside. **This whole block is WebFetch
(ontario.ca/municipal) — you can run it solo; no owner-in-the-loop needed.**

| # | Program | Tier / source | Fetch | Notes |
|---|---|---|---|---|
| ✅ | SSAH, ODSP, **DTC, CDB, RDSP** (federal) | Tier 1 | — | DONE. Don't redo. |
| ✅ | **DSO, Passport (×2), ACSD, OAP (×2), ADP** (provincial) | Tier 1 core | — | **DONE 2026-06-22** — store-only applied, served queued. Don't redo. |
| ✅ | **FMHC, Enhanced Respite (MFTD), Trillium, HVMP, Residential Supports** | Tier 2 | — | **DONE 2026-06-22** — store-only applied, served queued. Don't redo. |

**✅ EXIT BAR MET (2026-06-22): deep-dive clean over Tier 1 + Tier 2** (federal + provincial). Combined with the
committed census, the **"Layer 1 conviction" exit criterion is now satisfied** ([[layer1-comprehensiveness-model]]).
Tier-2 found real fixes: FMHC funding model went pre-flowed-monthly (Oct-2024); HSARB appeal route; Residential
ODSP board-and-lodging shift + host-family-not-relative rule. Store-only applied; served queued in
`phase2.5_validation_findings.md`.

**Remaining (additive, NOT blocking Layer 2):**
- **Census-found NEW rows** (SDA, early-childhood cluster, the 5 federal rows) → built at the **Phase-3 row-build**
  (served, golden-gated). Not deep-dive work — they're queued/drafted already.
- **Tier 3 (optional):** simpler municipal subsidies — covered by `layer1-onboard-area` at onboarding +
  census + refresh; a full 12-dimension deep-dive on all ~49 local rows is NOT required for the conviction bar
  (see the local-tier note added to the plan).
- **Carryover:** ODSP `action_url`/`alt_action_urls` (store-only) once the exact SADA apply URL is confirmed.
| — | **Provincial census-found NEW (model to row, batch Phase 3):** Special Diet Allowance, Infant Hearing, Blind-Low Vision EI, Preschool Speech-Language, ICDP — **WebFetch** | new rows | See `layer1_census_grid.md` §3 |
| — | Already queued (don't re-discover): Independent Facilitation (OIFN), Mandatory Special Necessities (ODSP) | — | — | in queue / ODSP findings |
| — | **Federal census-found rows** (CPP Children's Benefit, Refundable Medical Expense Supplement, MHRTC, Home Buyers', Excise Gas Refund) — **SOURCED 2026-06-22**, drafts in `phase2.5_federal_deepdive.md` §4 | new rows | Build the rows at the Phase-3 row-build (golden-gated); no re-browsing needed |

**Tip for the provincial block:** these fan out via **WebFetch sub-agents** (ontario.ca is not blocked). For
policy-directive programs (DSO/ODSP/OW) the **directives ARE the governing doc** — navigate from the directives
index, don't guess slugs. For Passport/FMHC the **PDF guidelines** are the source (`curl` + `pypdf`, or the
Read-tool-on-PDF fallback). **One small carryover:** ODSP `action_url`/`alt_action_urls` were gate-corrected to
**store-only** but deferred — apply them gate-free once the exact SADA apply URL is confirmed on ontario.ca
(see the GATE CORRECTION note in `phase2.5_validation_findings.md`).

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
2. **Deep-dive, tiered (`layer1-program-deepdive`).** **Already done: SSAH, ODSP, DTC, CDB, RDSP** (don't redo —
   federal artifact `notes/phase2.5_federal_deepdive.md`; findings queued). Remaining **Tier 1 (all provincial,
   WebFetch):** DSO, Passport, ACSD, OAP, ADP + the provincial census-found rows. Then **Tier 2:** FMHC,
   Enhanced Respite, Trillium (+ any others). Then **Tier 3:** the simpler municipal subsidies. No Chrome-MCP
   needed from here — provincial/municipal fan out via WebFetch sub-agents. A few programs per session is realistic.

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
