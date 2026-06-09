---
name: mvp-local-launch-set
description: "Committed MVP local-tier footprint = 4 service-delivery units: Hamilton (done) + Toronto + Peel + Halton. The runbook is a gating prerequisite — build it before populating the three new units."
metadata: 
  node_type: memory
  type: project
  originSessionId: d967130a-3f98-4133-b714-01603322c637
---

**Committed (2026-06-02):** the MVP local tier covers **4 service-delivery units** — **Hamilton** (already populated), **Toronto**, **Peel Region**, **Halton Region**.

**Why:** covers essentially every caregiver the user can realistically reach for concierge demos — his interviewees cluster in Toronto / Mississauga / Oakville and the GTHA corridor (rough box: London W, Collingwood N, Kingston E, lake S). Verified these 4 CMSMs cover all the named cities (North York/Scarborough/Etobicoke = Toronto aliases; Mississauga/Brampton/Caledon = Peel; Oakville/Burlington/Milton = Halton). Federal + provincial (40 programs) already apply to everyone in Ontario, so the local tier is the only geographic increment.

**Onboarding sequence (decided 2026-06-02):** the runbook is **done (M1 v1 complete)** ([[landscape-onboarding-runbook-plan]]). Population (M2) happens in a **dedicated new session** with this order: **Peel FIRST** (proves the runbook on a two-tier region) → **review/improve the runbook** into v1.1 → then **Toronto + Halton**. Goal: all three onboarded by end of that session.

**Provider top-up via MyCommunityHub cross-reference (2026-06-09):** `local_resources.csv` 65→**69** — added 4 Toronto disability-service providers (Corbrook Awakening Abilities, Pegasus Community Project, L'Arche Toronto, Springboard's Developmental Services arm) as `service_provider` rows, verified vs official sites + 211/healthline (real address/phone/parent+child URLs, confidence high). Source method: scanned **v2.mycommunityhub.ca** (a province-wide disability-service *registration* platform, ~1370 listings), filtered to our 4 regions → 13 distinct providers → applied 2 criteria (serves our area + delivers/accesses a real entitlement, not just a paid activity) → diffed vs existing rows. 5 were already in; excluded The Learning Place (fee-for-service youth program) + Epilepsy Toronto (condition support/advocacy, no benefit hook). **MCH is a useful provider cross-reference for future area onboarding** — but NOT a census (only orgs that register on it) and NOT a bulk source (membership ≠ entitlement hook). Extraction note: it's a gated Angular SPA that binds fetch at load + 504s direct API calls; the reliable path is owner applies the region filter, then scrape rendered cards via a paginating JS loop (provider name = 2 lines above each service-number). `administers_programs` stays blank for `service_provider` rows — provider-level eligibility doesn't exist in our schema; it lives in the funded programs (already modeled).

**M2 COMPLETE (2026-06-03):** 🎉 All four MVP local units onboarded — **Hamilton + Peel + Toronto + Halton**. Layer 1 local tier now: 9 crosswalk rows, ~33 local programs, ~35 local providers across the four units. Commits: Peel a4b001e, Toronto 94f1021, Toronto-trim 08957ed, Halton (this session). Onboarding runbook iterated to **v1.2** (two-tier modeling, split-is-a-default, alias-resolution §2.10, reuse-regional-bodies §2.11, disability-relevance §2.12). Two standing rules added this session: commit-by-default + disability-relevance inclusion. Original per-area progress notes below.

**(earlier) M2 progress (2026-06-03):** ✅ **Peel DONE** + ✅ **Toronto DONE** (single-tier; 13 programs incl. the OW/ODSP emergency-help routing split, 20 providers, 5-agent fan-out discovery + cross-check; commit 94f1021). ⏳ **Halton remaining** (last area; two-tier, reuses DSOCWR/ErinoakKids/CWSDS via §2.11; Halton's wrinkle is the OPPOSITE of Peel — specialized transit stays at the CITY, only the SPLIT fare subsidy + recreation-referral funding are regional). Earlier note below kept for context:

**(earlier) M2 progress:** ✅ **Peel DONE** (3 crosswalk rows Mississauga/Brampton/Caledon; 5 Kind-1 programs; 10 providers; 1 bypass; 12 joins; no new requirements/evidence minted). ✅ **Runbook revised to v1.1** (two-tier modeling, split-is-a-default, per-city geography subdivision, alias-resolution §2.10, reuse-regional-bodies §2.11, access-method probe, compact-survival caveat, Peel worked example). ⏳ **Toronto + Halton remaining.** Key Peel wrinkle: specialized transit (TransHelp) + the fare subsidy (Affordable Transit) are REGIONAL in Peel, not city. Reuse for Halton: DSOCWR + ErinoakKids + CWSDS all serve Central West (Peel+Halton) — extend serves_municipalities, don't re-author. Details: notes/peel_onboarding_research.md.

**How to apply:**
- The onboarding runbook is built ([[landscape-onboarding-runbook-plan]]) — it gates and guides population. Run §4 of the runbook against each area's §6 parameter block.
- Labor shape per the [[cmsm-city-program-split]]: **Toronto** = 1 single-tier combined sweep, heavier (~1.5–2× Hamilton); **Peel** = 1 regional sweep + light Mississauga city transit/rec; **Halton** = 1 regional sweep + light Oakville city transit/rec. Add Burlington/Brampton later only if interviewees land there.
- Everywhere outside these 4 units: the uncovered-locale graceful-degradation path (name program type + provincial handoff, say we lack city specifics) — Hard rule 6; negative path still needs a dedicated test.
- Two-tier user-facing framing requirement: never answer a Mississauga user with a bare "Peel" — bridge it ("Peel Region, which Mississauga is part of"). Crosswalk must carry the human-readable bridge, not just the machine mapping.

Related: [[mvp-definition]], [[v1-population-bounds]], [[v1-ontario-only-scope]].
