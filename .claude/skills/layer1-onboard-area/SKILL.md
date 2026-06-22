---
name: layer1-onboard-area
description: >-
  Onboard a NEW Ontario geography (a municipality / region / service-system area) into this project's Layer 1 —
  its local programs, providers, intake/routing bodies, and the geography crosswalk. USE THIS SKILL whenever the
  task is adding a new local area: "add Ottawa", "onboard Durham region", "let's cover Waterloo", "expand to the
  next municipality", "model London's local supports". It drives the established invariant onboarding method and
  applies the program rubric to each new local program. (For breadth across the whole landscape use
  layer1-census; for depth on one already-known program use layer1-program-deepdive; for re-verifying existing
  data use layer1-refresh.)
---

# Layer 1 — Onboard a New Area (geography)

Adding a new local area to the landscape. This skill is a **thin entry point over the detailed playbook** —
the full, validated method lives in `landscape_onboarding_runbook.md` (root). Don't duplicate it; follow it.

## Run it
1. **Follow `landscape_onboarding_runbook.md` §4 — the invariant method**, phase by phase:
   Phase A geography resolution (crosswalk first — nothing else is trustworthy without it) → B entity discovery
   (two sweeps; **reuse** province-wide + same-region bodies, don't re-author) → C classification & the
   six-test quality gate → D depth modelling → E storage binding → F rebuild artifacts → G validation →
   H register freshness. Use the per-jurisdiction parameter block (§6) and the worked examples
   (Hamilton/Peel/York) as templates.
2. **For every new LOCAL PROGRAM (Kind-1), model it to full depth with the rubric** — invoke
   `layer1-program-deepdive` (its `references/program-rubric.md` is the depth standard). A municipal program is
   not "done" just because it's a thin row; apply the 12-dimension grid to the extent the program exists.
3. **Per-region administering bodies:** remember the Passport agency note — we carry only the agencies covering
   onboarded regions; a new area in a different DSO/Passport region needs its agency added as a
   `program_administrator` `local_resources` row (runbook Phase B). Same for the area's DSO office, CTC, etc.

## Quality bar & discipline
- The runbook's **six-test quality bar** + **confidence/last_verified** on every row; trustworthy-but-small
  beats comprehensive-but-flaky ([[reliability-over-polish]]).
- **Verify-to-source**; record fetchability (WebFetch-OK / Chrome-needed / curl-PDF) for the refresh path.
- **Regenerate-as-final-step** + validate ([[data-integrity-guard]]).

## Gate-awareness
A new area adds **rows to served tables** (`programs` local rows, `local_resources`, `geography_crosswalk`) →
**golden-gated** ([[store-only-vs-served-gate]], [[gated-opus-run-approval]]). Plan an owner-approved golden run
for the area, or batch with the next gated change. Store-only fields (e.g. `program_mechanics`) on the new
local programs are free.
