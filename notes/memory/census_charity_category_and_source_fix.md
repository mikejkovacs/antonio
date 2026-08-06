---
name: census-charity-category-and-source-fix
description: Gov program maps miss charity/non-cash disability programs — add funding aggregators as standing census sources. Charity/companion census batch shipped + live 2026-08-06.
metadata: 
  node_type: memory
  type: project
  originSessionId: e48f31bc-5eac-4da4-bd34-14933591e0e9
  modified: 2026-08-06T15:06:20.687Z
---

**The blind spot.** `layer1-census` triangulates against **government** program maps (ontario.ca, canada.ca Benefits Finder, municipal sites). Those **systematically miss charity-run, non-cash, quality-of-life / recreation / companion-access programs** — they aren't government benefits, so they appear on no government map. This category went uncovered until the **Access 2 Card** add exposed it (2026-08-06).

**Why:** three biases in how the census searched — (1) *source bias* (only gov maps); (2) *value-shape bias* (we prioritised funded/dollar-value programs; small non-cash discounts rank low); (3) *JTBD bias* (recreation/companion-access isn't a top-tier modelled job). Some of the category is also *caregiver-facing* (the benefit accrues to the support person's admission), which our care-receiver-centred model doesn't foreground.

**The fix (method — not yet wired; parked in the roadmap parking lot):** add the family-facing **funding aggregators** as standing census sources so the next sweep catches this category by construction, not luck — e.g. childrensupportsolutions.com/sources-of-funding, mobilitybasics.ca/onfund ("Ontario Medical Equipment Funding Sources"), and disease-org resource lists. **Also honour the CRA charity registration** (registered charity + BN) as the strong corroboration signal for these (the six-test bar's "governmental/registry/federation").

**A recurring multi-hop worth surfacing:** the **Accessible Parking Permit + CNIB card** are *credentials* that unlock several of these (Ontario Parks discount, fishing-licence exemption, Access 2's CNIB substitution, the GO support-person designation) — modelled as `int_accessible_parking_permit_unlocks_recreation`; surface proactively.

**The batch that shipped** (golden-gated, live 2026-08-06; full 44-scenario run: 0 content regressions, ~$11.95, evidence `notes/golden_test_results_census_batch_2026-08-06.json`): **14 programs + 2 providers + 4 interactions** — Access 2 Card; 5 transit support-person cards (HSR/Oakville/Barrie/Simcoe-LINX/GO) + the provincial AODA-universal rule (as an interaction, not a program); 5 charities (Easter Seals ON equipment, President's Choice, Jennifer Ashleigh, Variety [`medium` conf], Shine/fmr Sunshine); Ontario Parks discount + fishing exemption + Parks Canada support-person; CELA + Special Olympics providers. **New `discount_access` `program_type` enum** (in `validate_data.py` + `schema.md`). Full gap list: `notes/census_charity_recreation_companion.md`. The verify-then-decide **tail** (Smile Canada, Noah's Clubhouse, OFCP ADFP/LEAF, disease-org funds; unconfirmed Burlington/Milton transit) + the per-row **refresh caveats** are in the roadmap parking lot.

See [[layer1-comprehensiveness-model]], [[layer1-onboarding-runbook-plan]].
