---
name: model-programs-full-depth
description: "Working principle — every program (any tier) is modeled to our full depth target (purpose, typed URLs incl. parent+child, cross-deps, requirements, requirement→evidence joins) to the extent that depth exists in reality."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: d967130a-3f98-4133-b714-01603322c637
---

For **every** program we include — federal, provincial, or local — model it to our full depth target, **to the extent possible**:
- plain-language purpose / what it does,
- the typed URLs (overview/amount/eligibility/apply/contact) — and where a program genuinely has distinct **parent and child** pages, capture both, not just one repeated URL,
- cross-program dependencies (`gateway_program_id`, `program_interactions`),
- requirements,
- requirement→evidence joins (`program_requirement_evidence`) — the "what document do I need and what satisfies it" layer.

**Uniform depth is NOT the goal.** A program may genuinely have simple requirements, or no cross-program dependencies — leaving those thin is correct and expected. What is *not* acceptable is omitting depth that exists in reality for expedience. Ideal/target state = every program carries all layers; reality determines how much is populated. When a layer is left empty, it should be because the program lacks it, not because we skipped it.

**Why:** Established after the v0.13 confirmatory Hamilton sweep added 7 new municipal programs with only program-row eligibility + 3 interaction rows and **zero** requirement/evidence joins. The user flagged this as a gap: the document/evidence machinery is exactly what lets the model say "here's the form you need and your existing ODSP letter satisfies it" — the heart of the navigation value prop. A "completeness" pass that finds programs but defers their depth is half-finished.

**How to apply:**
- When adding ANY program, attempt all depth layers in the same effort. Don't ship a discovery/completeness pass that defers depth to "later" — backfill depth where feasible as part of the same work.
- For URLs specifically: actively check whether parent + child pages exist before defaulting to one-URL-repeated-across-slots. Capture distinct pages when they exist.
- Operational complement: every field we maintain is a field we've committed to keeping fresh on a cadence — see the per-field update-cadence + runbook item in notes/mvp_build_plan.md (Phase 3) and [[layer-one-freshness-commitment]]. Model deliberately; don't accumulate fields we can't commit to verifying.
