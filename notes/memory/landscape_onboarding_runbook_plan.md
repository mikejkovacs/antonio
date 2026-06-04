---
name: landscape-onboarding-runbook-plan
description: "M1 COMPLETE (v1) — landscape_onboarding_runbook.md (root). Repeatable method for bringing a new portion of the landscape (new local area in full; province + refresh stubbed) to depth. Validation plan: use it to onboard PEEL FIRST, review/improve the runbook, then Toronto + Halton."
metadata: 
  node_type: memory
  type: project
  originSessionId: d967130a-3f98-4133-b714-01603322c637
---

**STATUS: M1 + M2 COMPLETE (2026-06-03).** Runbook iterated by validation-by-use to **v1.2**: Peel onboarded → folded lessons into v1.1 (two-tier modeling, split-is-a-default, per-city geography subdivision, alias-resolution §2.10, reuse-regional-bodies §2.11, access-method probe, compact-survival caveat) → Toronto + Halton onboarded → v1.2 added the disability-relevance scope rule (§2.12) after trimming three generic Toronto funds. All four MVP local units now live (Hamilton + Peel + Toronto + Halton). See [[mvp-local-launch-set]] (M2 COMPLETE) and [[disability-relevance-inclusion-rule]]. The runbook is now a proven, repeatable artifact for the remaining ~43 Ontario Service System Managers (10 big ones ≈ most of the population). Original M1 record below.

**(M1 record) M1 v1 COMPLETE (signed off 2026-06-02)** — `landscape_onboarding_runbook.md` at project root. The owner reviewed it and called it good. Decisions taken at draft time: new-local-area path written **in full**; new-province + refresh paths left as **stubs** (§7/§8); lives at **project root** (not notes/); validation step allows **inline spot-checks** but keeps **full golden-test runs gated** on owner go-ahead. Structure: §2 principles, §3 roles/tools, §4 invariant method (Phases A–H), §5 Definition of Done (six-test bar + depth checklist), §6 per-jurisdiction parameter block (Hamilton worked example), Appendix A storage binding (the only file-naming / storage-coupled section).

**Validation-by-use plan (owner's chosen approach):** treat v1 as a hypothesis. **Onboard PEEL first using the runbook**, then **review how the runbook performed as a guiding document** and fold improvements into a v1.1, **then onboard Toronto + Halton** with the improved version. All three (Peel + Toronto + Halton) to be onboarded in a **dedicated new session** (handoff prompt written 2026-06-02). This is M2.

The user wanted a runbook / operating document that makes explicit every step, what to look for, and the required checks to bring an existing or new part of the landscape (another local area, another province, or a refresh pass) to our desired depth *to the extent it exists in reality* ([[model-programs-full-depth]]). Motivation: each landscape pass so far (federal, provincial ON, Hamilton local) took several iterative discovery/verify/retry passes; he wants the method captured once so it isn't reconstructed from memory each time.

**Why:** repeatability — avoid re-deriving the method (six-test bar, three-kinds model, discovery→depth→verify sequencing, depth patterns, integrity discipline) on every new jurisdiction. Most raw material already exists but is scattered across notes/local_data_pilot_findings.md (has a "Generalization checklist for the next municipality"), notes/local_data_schema_decision.md, schema.md status sections, and memory. Work is consolidation, not invention.

**How to apply — two affirmed design constraints when we DO draft it:**
1. **Separate invariant method from per-jurisdiction parameters.** The portable core (six-test bar, three-kinds, depth patterns, "model to depth to the extent it exists", URL/integrity discipline) is the body; Ontario/Hamilton-specific bits (URL-authority allowlist, which sites WAF-block, the specific region systems a crosswalk resolves) go in an isolated per-jurisdiction "profile" section/template. Otherwise the doc reads universal but quietly bakes in Ontario assumptions.
2. **Quarantine storage mechanics into one isolated section.** The method is storage-agnostic; only a thin layer is CSV-coupled (authoring mechanics like CRLF/csv-module/round-trip, integrity *enforcement* via grep-script vs DB constraints, and "rebuild context" = run build script vs ingest/index). When we migrate CSV→DB (a format migration, not a model migration — schema.md's logical model is the durable contract), only that one section + the validation tail change. Goal: never redo the 80% that is hard-won domain judgment.

Open question for draft time: one document, or portable runbook + short per-jurisdiction profile template. Refresh mode (re-verifying an existing area on cadence) ties into the deferred per-field update-cadence/runbook item already in notes/mvp_build_plan.md Phase 3 and [[layer-one-freshness-commitment]].
