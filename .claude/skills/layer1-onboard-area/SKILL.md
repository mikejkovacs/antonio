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

## ⚠ First: is this ONE area, or the start of a sprint?
**One area → carry on below.** But if the ask is to onboard **many** areas — "add the rest of Ontario",
"onboard Durham, Waterloo and Niagara", a province-wide expansion — **stop and read
`notes/spec_ontario_expansion_prereqs.md`** ([[ontario-expansion-prereqs]]). Four prerequisites must be settled
first, and one of them can change the plan: at ~45 areas the shared regional bodies (DSO regions, CTCs, Passport
agencies, OH atHome) each span many *covered* areas, so they **migrate out of slices into core** — and core is
already 67.2% of the compact artifact against a 70% warn and a ~300K-token trigger that would reopen agentic
retrieval. **Do not start a multi-area sprint without that measurement.**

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
**Read `landscape_onboarding_runbook.md` §4A — the gate-scope rule lives there and only there.** Short version
for this skill: an onboarding **adds rows**, which rewrites the shared core, so it is **golden-gated** in full
by default ([[store-only-vs-served-gate]], [[gated-opus-run-approval]]); sharding did *not* narrow it. Gating on
a representative subset + the new area's scenarios is defensible as a **judgement about risk**, never as a
structural guarantee — put that scope in the owner's approval request. Store-only fields (e.g.
`program_mechanics`) on the new local programs stay free. Read the result per [[golden-suite-variance-floor]].

## Sharding — four things that now block the commit, and one that breaks another area
The classification rules are enforced by the pre-commit hook + CI; the authoritative source is the
`scripts/shard_classify.py` docstring, and the runbook flags each one in its phase. Don't start without
skimming them: `municipality_type`/`upper_tier` + the hand-maintained separated-city map (Phase A) · **one
service area per local program row** (Phase C) · **cross-area interactions** must be re-modelled or allowlisted
(Phase D) · the new `alpha_context_slice_<slug>.txt` must be committed at **both** paths (Phase F). And the
second-order one: a new area's names can collide with an existing area's and **both** lose the token — so read
the locale **exclusion-list diff** after regenerating (Phase A step 6 → Phase F step 3).
