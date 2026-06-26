# NEXT SESSION — Add a new region to Layer 1 (full, structured onboarding pass)

**Mission:** Onboard the **correct Ontario service-system area** for where a new beta contact lives into
Layer 1 — the local equivalent of the units we've already added (Halton / Peel / Toronto / York / Hamilton).
Use the Layer 1 Comprehensiveness Toolkit skills. This is a **data-build** session. **Do a full,
comprehensive, structured pass** — model the new area to the same depth and quality as the existing units and
run the established method end-to-end; **depth and correctness are the bar, never speed.** (Following the
method keeps the work efficient as a by-product — but don't trade thoroughness for turnaround.)

This becomes the **6th local unit** (existing five: Hamilton · Toronto · Peel · Halton · York —
[[mvp-local-launch-set]]).

### What we actually know (do NOT assume more)
- The contact (**Andrew R.**, `notes/user_feedback/2026-06-25_caregiver_AndrewR.md`) said only **where he
  lives — Wasaga Beach** — and *guessed* the county is "Simcoe." **That guess is unconfirmed.**
- We do **not** yet know the right onboarding unit. Ontario service systems are messy: the area may be a
  two-tier county, a separate single-tier service manager, or named differently than the place-name. **The
  whole first job is to figure out the right region, then add that** — exactly as we did to land on Peel /
  Halton / York. Don't title or scope the work around "Simcoe" until research confirms it.

---

## STEP 1 — Identify and CONFIRM the right region FIRST (don't model before this is settled)
Start from the address (Wasaga Beach) and resolve the **actual administering bodies**, because the
onboarding unit is defined by who delivers the supports, not by the place-name:
- **Which CMSM / DSSAB** administers OW / childcare / housing + disability-relevant supports for that
  address? (Upper-tier county vs. a separate single-tier service manager — resolve the exact administering
  tier per [[cmsm-city-program-split]] and [[region-structure-audit]], the region-vs-city tier axis.)
- **Which DSO region** covers it (developmental-services intake — Passport, etc.)? **Verify** — do **not**
  assume it matches a neighbouring unit's DSO or that any existing unit's local providers carry over.
- **Which Ontario Health atHome** area, and the relevant local providers (CTN-equivalent, navigators,
  advocacy orgs).
**Output of Step 1:** a confirmed onboarding unit (the correct equivalent of "Peel" / "Halton") + its
administering bodies. **Bring this back to the owner to confirm the scope before modelling.**

## STEP 2 — Onboard via the skills
- **`layer1-review`** — the **orchestrator**; start here to route/sequence.
- **`layer1-onboard-area`** — primary skill for a NEW geography (local programs, providers, intake/routing
  bodies, geography crosswalk); drives the invariant onboarding method. The method is already written:
  **`landscape_onboarding_runbook.md`** (repo root, [[landscape-onboarding-runbook-plan]]) — use it.
- **`layer1-program-deepdive`** — apply the shared JTBD rubric to **each new local program** to expert-
  caseworker depth (fund mechanics, payee rules, deadlines, appeals, who-can-be-paid), not landing-page
  depth ([[model-programs-full-depth]]).
- **`layer1-census`** — quick breadth check the new area isn't missing whole local program types.
- **`layer1-refresh`** — only if onboarding surfaces a stale shared/provincial row.

**Inclusion rule:** only disability-specific or clearly disability-relevant programs/providers ship as rows
([[disability-relevance-inclusion-rule]]); generic low-income-only with no disability hook = routing
knowledge, not a row. Update the **geography crosswalk** for the new area.

## STEP 3 — Integrity + the gate (don't skip)
- **Regenerate + validate as the FINAL step:** run `scripts/regenerate_artifacts.sh` after ALL edits, then
  let `validate_data.py` / the pre-commit hook + CI run ([[data-integrity-guard]]). Verify artifacts-in-sync
  by construction (`git diff --quiet` the compact + the web/prompt copy after regen).
- **Sync the coverage prose:** update the frozen prompt's hand-written Scope/Rule-6 program counts +
  municipality list so served context doesn't self-contradict ([[prompt-coverage-sync]]).
- **GOLDEN-GATED — the trap to respect.** Adding **rows to already-served tables** (`local_resources`,
  `geography`, `interactions`, `programs`) **changes served context → it IS golden-gated**
  ([[store-only-vs-served-gate]]). End with a golden run: **affected-subset first, then full as the final
  gate**, and **only with explicit owner go-ahead + a spend estimate up front** ([[gated-opus-run-approval]],
  [[golden-run-cost-forecasting]] — warm full suite ≈ $6–10). Keep the cache **warmer OFF** unless a push
  window is planned ([[warmer-cost-discipline]]).

## DONE = region live in Layer 1
Right region identified + owner-confirmed; its local programs modeled to full depth + providers +
intake/routing + geography crosswalk; census-clean for the area; artifacts regenerated + validators green;
coverage prose updated; golden gate passed (owner-approved); committed in meaningful chunks
([[commit-by-default-on-meaningful-work]]), **pause before push**.

## VALIDATION-BY-USE
Per [[landscape-onboarding-runbook-plan]]: onboarding a real new area is also a test of the runbook — note
any friction and improve the runbook so the method gets cleaner and more reliable for the next region.
The aim is a consistently **thorough, repeatable** pass — process improvement, not corner-cutting.
