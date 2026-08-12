---
name: layer1-comprehensiveness-model
description: "The four-level model + skills toolkit for making Layer 1 comprehensive; the path to \"world's-best Layer 1\" conviction before Layer 2."
metadata: 
  node_type: memory
  type: project
  originSessionId: 1c1a510c-9622-46e2-9ddc-c863c5ba4003
---

**Goal:** the explicit bar before Layer 2 (accounts/per-family) is ever built is a **world's-best understanding
of the Ontario disability landscape** in Layer 1. Layer 2 is deliberately deferred until that conviction exists.

**Why this exists:** we kept finding holes whenever we touched Layer 1 (the Phase-2 action-URL pass, then a beta
user's Passport materials, surfaced missing depth *and* whole-program risk). Root cause was **mechanism, not
effort**: narrow task framing, modeling from landing pages instead of source documents, no coverage rubric, no
completeness-critic. The fix is a reusable toolkit, not a persona prompt (a persona alone is persuasion and
risks confident fabrication — [[pre-send-check-over-prose]], [[reliability-over-polish]]).

**THE METHOD IS NOW MEASURED, NOT ASSERTED (2026-08-12, session E0c).** Halton — an area already built to the
six-test bar — was deleted from a history-less copy of the repo (mechanically, via
`scripts/strip_area_for_blind_validation.py`, so the answer key is the strip diff) and the onboarding method
was re-run against it blind. **Row recovery: 25/25 = 100%** — 14 programmes, 5 local resources, 2 interactions,
4 crosswalk rows — plus 6/6 cross-area catchment extensions and 28/28 alias tokens, with the coverage grid
28/28 dispositioned. **This is the sprint's quality constant.** Caveat declared, not buried: the geography
spine (municipality names, tier, designation, service area) was **assisted** by `validate_data.py`'s MMAH
check, which cannot be removed without the validator failing to run.

**But the sweep did NOT converge, and that is the more useful result.** Three passes, none dry; a
frontier-model critic then found 20 holes, 7 genuinely new. Pass 2's angles were not more of pass 1 — they
produced whole categories pass 1 could not structurally reach. **The modality table was what needed fixing,
not the diligence.** Runbook **v1.9** therefore adds three modalities — **agency snowball** (organisations
list each other; the small ones exist only on a bigger one's resource page — the highest-yield modality
measured), **provincial programme → local delivery agent**, and **local news + council/staff reports** (the
only modality that sees change) — and tightens the stopping rule to *two dry passes across the full table*.

**Three FALSE ABSENCES were measured**, which is what a blind run is for. A competent fetch-only agent wrote
that a town had no recreation subsidy; it had one, inside a collapsed JavaScript accordion. The community
index reported no Down syndrome association (the school boards' SEAC lists have one) and no adult
dual-diagnosis provider (there is one, on the *neighbouring region's* healthline). **So a fetch-only "not
found" is no longer a verified absence** — it must survive a browser check and the disposition names the
method. Full record: `notes/dossiers/halton.md`; see [[landscape-onboarding-runbook-plan]] and
[[url-freshness-bot-block-false-negatives]].

**STATUS (2026-06-23): ✅ PHASE 2.5b COMPLETE + the Phase-3 row-build DONE + DATA GATE PASSED.** The full
conviction sweep ran: census → federal Tier-1 (DTC/CDB/RDSP) → provincial Tier-1 (DSO/Passport/ACSD/OAP/ADP) →
Tier-2 (FMHC/Enhanced Respite/Trillium/HVMP/Residential) deep-dives → **local breadth census over all 5 regions**
(Hamilton/Toronto/Peel/Halton/York — headline: gaps were *systematic*; the newer regions were under-onboarded on
the "discretionary disability benefit / emergency housing fund / accessibility renovates / property-tax-PWD-relief"
bundle Hamilton/Toronto already had) → **row-build: 32 new programs applied** (5 fed + 9 prov [incl. 2 childcare:
Special Needs Resourcing + Child Care Fee Subsidy] + 18 local) + all queued served edits → **golden DATA-validation
run PASSED: 0 regressions** (29 pass / 1 transient glitch / 5 answer-design concerns; ~$10.69, 100% cache hit).
**Layer 1 = 127 programs; the "world's-best Layer 1" exit bar is MET.** Remaining for Phase 3: answer-design
(gated review→decide→implement) + wiring the store-only operational layer into the served prompt. See
[[phase3-rowbuild-and-gated-answer-design]]. The detail below is the pre-completion record.

**STATUS (2026-06-22):** **2.5a toolkit BUILT + validated + pushed.** Skills **flat under `.claude/skills/layer1-*`**.
**2.5b CENSUS ✅ COMPLETE** — `notes/layer1_census_grid.md` (grid + triangulation + triaged gap list, committed).
Triangulated vs Planning Network/Compass/beta logs/breadth-critic (no-browser) + canonical canada.ca disability
hub + CRA PWD page (Chrome-MCP). **~10–11 net-new in-scope programs** to deep-dive: *prov* — Special Diet
Allowance + early-childhood cluster (Infant Hearing, Blind-Low Vision EI, Preschool Speech-Language, ICDP);
*fed* — CPP Children's Benefit, Refundable Medical Expense Supplement, Excise Gasoline Tax Refund, MHRTC(thin),
Home Buyers' Amount(thin). **Owner triage:** both prov gaps IN as rows; served findings held as **exact-content
queue** in `phase2.5_validation_findings.md` (not a staging branch). Census = first of the two conviction exit criteria.

**DEEP-DIVE TIER PROGRESS:** DONE = SSAH, ODSP (prior, report-only) + **DTC, CDB, RDSP** (2026-06-22 federal
Chrome-MCP block; commits `e6321a8`/`63c12e5`; artifact `notes/phase2.5_federal_deepdive.md`). All 3 federal STRONG
vs source (DTC Folio S1-F1-C2 end-to-end); store-only `program_mechanics` applied gate-free (served compact
byte-identical, confirmed); served findings + 5 census-found federal rows queued. **Federal Tier-1 core = COMPLETE.**
**REMAINING Tier-1** (provincial, WebFetch — no Chrome-MCP): DSO, Passport, ACSD, OAP, ADP + provincial
census-found (SDA + early-childhood cluster); **then Tier 2** (FMHC, Enhanced Respite, Trillium…). A few programs
per session. **Gate-label note:** `action_url`/`appeal_window`/`retroactive_window`/`alt_action_urls`/
`funding_period_rules`/`program_mechanics` confirmed NOT in `COMPACT_FIELDS` → all store-only (the prior ODSP
findings mislabeled `action_url` as served — corrected in the queue).

**The four-level model → four skills + an orchestrator** (Phase 2.5 of the action-source plan
`plan_action_source_coverage.md`; roadmap **F20**):
- **A — Landscape Census (breadth):** "are we missing programs at all?" Coverage grid (category × jurisdiction
  × life-stage) + multi-source triangulation (federal Benefits Finder, Ontario benefit pages, Disability
  Benefits Compass, Planning Network, 211, MCCSS/AccessOAP lists, beta users) + a breadth-critic. *This is the
  level the per-program skill can't cover — it assumes the program is already known.*
- **B — Area Onboarding:** add a new geography (wraps `landscape_onboarding_runbook.md` §4).
- **C — Program Deep-Dive:** model/review ONE program to caseworker depth — the shared **rubric** (the
  ~12-dimension JTBD grid: what-it-is / eligibility / value / where-&-how-to-apply / what-you-need /
  how-the-money-works / what-it-covers / timing-appeal-retro / who-can-be-paid / interactions / common-snags /
  freshness) + **source-document anchoring** (read the full guidelines/policy doc, not the landing page) +
  verify-to-source + the **expert-caseworker completeness-critic** ("what would a real family still not know?")
  + **loop-until-dry**. The Passport deep-dive (2026-06-22) is the proof-of-method to validate C against.
- **D — Refresh:** periodic re-verify on cadence (wraps the runbook §8 freshness path).
- **Orchestrator — "Layer 1 Review":** the meta-description of how A/B/C/D compose; invokable **in part or in
  full** (e.g. census→deep-dive = the conviction sweep). Skills auto-trigger by description OR the owner invokes
  `/<skill>` explicitly.

**Conviction sweep (then, before Phase 3):** run **A first** (confirm the set, add missing programs), then **C
tiered** (Tier 1 core: DTC/ODSP/DSO/Passport/CDB/RDSP/ACSD/OAP/ADP → Tier 2 rich-mechanics → Tier 3 simple).
**Exit criteria for "Layer 1 conviction":** census complete + deep-dive clean over Tier 1–2.

**Gate-awareness ([[store-only-vs-served-gate]]):** store-only field additions need no golden gate, but the
sweep's **served** additions (new program rows, new requirements/evidence/interactions/local_resources rows)
ARE golden-gated → owner-approved run, or batch into Phase 3's gate.
