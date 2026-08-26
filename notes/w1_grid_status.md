# W1 coverage grid — 30 cells × 5 areas, run BEFORE authoring

`python3 scripts/w1_grid_worklist.py` · worklist at `notes/w1_grid_worklist.csv`

## Why it ran now

The grid is a **completeness instrument, not a checkbox**. Run before the rows are authored it
names what is missing while there is still time to find it; run after, it can only confirm what
someone happened to write. The plan already records a case where the answer sat in
`coverage_grid_dispositions.csv` for days with nobody reading it.

## Two cells added — the grid was 28 and had a hole in it

- **`rgi_additional_bedroom`** — the request-only larger-unit entitlement under Housing Services
  Act s.43 / O. Reg. 367/11 s.42. Measured 2026-08-21 as present in **zero of 508 programs**
  across all six covered areas.
- **`child_care_fee_subsidy`** — CMSM-delivered, high-dollar, and **the grid had no cell for it at
  all**. The disabled-PARENT route varies locally: London names OW/ODSP as a qualifying category
  and the County of Middlesex does not, on one shared waitlist.

## Result: 140 of 150 covered

| disposition | n |
|---|---:|
| `row` — a verified pool row covers it | **140** |
| `GAP` — nothing in the pool at any verdict level | 6 |
| `DEFERRED` — found, then cut from the verified subset | 3 |
| `edit-covers-it` — folds into a carried row | 1 |

**Splitting "gap" into three kinds is the point.** Ten undifferentiated gaps reads like ten holes;
only six are, and the other four need completely different actions.

## The new cell validated itself

`rgi_additional_bedroom` came back **covered in three of five areas** by rows the verifiers found
independently — Durham's DASH publishes *"MEDICAL REQUEST FOR ADDITIONAL BEDROOM — a second,
separate form, also signed by a regulated health care provider"*; Niagara's is a November 2023
form reading *"Your patient has applied for housing and is requesting an extra bedroom"*; a
Waterloo verifier closed the finder's open question on it by opening the PDF.

So the mechanism absent from all 508 shipped programs is **findable, and three sweeps found it
without being asked to.** That it is a GAP in Ottawa and London is therefore a statement about
those two sweeps, not about those two areas — and a cheap, targeted hunt.

## The worklist

**Pull from the deferred pile (found already, just cut — and there is spare slice capacity):**
- durham — `residential_care_subsidy`, `community_legal_clinic` (D052 exists, unverified)
- niagara — `community_legal_clinic` (N148, N203 exist, unverified)

**Real gaps — a targeted hunt or a verified absence:**
- ottawa — `rgi_additional_bedroom`
- london — `rgi_additional_bedroom`, `housing_stability_fund`, `cohb_local_admin`
- durham — `home_accessibility_repair`, `homemaking_support`

**Disposition against an edit, not a new row:** ottawa `child_care_fee_subsidy` (O056, verdict EDIT).

**Waterloo is 30/30.** The only area with no action at all — and the only one verified without
subsetting, which is consistent rather than coincidental.

## What this is not

These are a worklist, not dispositions. `coverage_grid_dispositions.csv` takes `row_ids` that must
resolve in `data/`, and these are pool `cand_id`s which do not exist there yet. The dispositions
get written as the rows are authored; this says **what to author**.


---

# CLOSED — 150 of 150 cells, 2026-08-26

```
  row                        140   a verified pool row covers it
  resolved:row                 7   closed by a targeted pass
  resolved:verified-absence    2   closed as an evidenced absence
  resolved:edit                1   folds into a carried row
  GAP                          0
```

**Zero gaps in all five areas.** The ten cells the worklist opened were closed by four small
targeted passes — and every one of them changed something, which is the argument for running the
grid before authoring rather than after.

## What closing them produced

| cell | outcome |
|---|---|
| ottawa `rgi_additional_bedroom` | Service Manager Directive 25-01 + the Registry's own form. Routing depends on housing status: RGI recipients apply through their provider, others through the CWL Administrator. |
| london `rgi_additional_bedroom` | HDN 2026-278, the binding notice the pool did not carry — and a lever nobody had found: an adult dependent with a medically documented disability **counts as a household member in their own right**, so gets a bedroom as of right rather than by exception. |
| london `housing_stability_fund` | **Two mutually exclusive programmes** — City and County, nine of nine answers disjoint. |
| london `cohb_local_admin` | Invitation-only both sides; Middlesex publishes a door to the referring body and London publishes none. Accepting COHB means leaving the community-housing waitlist. |
| durham `home_accessibility_repair` | **Verified absence**, both tiers, on a 1,247-page budget, a full-text corpus and 4,435 municipal URLs. Plus a correction: Whitby's D004 grant is for non-profits and small businesses — a homeowner cannot apply, so it must not be indexed here. |
| durham `homemaking_support` | **Not absent** — a statutory service funded at 5,000 hours for "the frail, elderly **and** ill/disabled", with no page on a 2,420-URL sitemap and no published intake number. Its own careers pages are what proved the service line exists. |
| durham `community_legal_clinic` | D052 verified; the pool row never mentioned **ODSP**, which is both a named practice area and an automatic financial qualifier. |
| niagara `community_legal_clinic` | N148 verified, medium → high; five satellites by municipality, and a stale 2022 page still naming three towns the clinic no longer serves. |
| durham `residential_care_subsidy` | **Verified absence** — the programme ended, and its successor refuses the population the archived row would have sent to it. |
| ottawa `child_care_fee_subsidy` | Folds into a carried row. |

## The resolutions are recorded, not laundered

`notes/w1_grid_resolutions.csv`. These four passes wrote in **verifier** format — six tests and a
verdict — not finder-block format, so the candidate extractor's field gate does not fire on them
and never will. That is correct rather than a defect: **they are resolved conclusions, not raw
candidates**, and pushing them through the register would launder a verdict back into an
unverified row. The worklist reads the resolutions directly.

The grid dispositions proper still get written at authoring time, when `row_ids` exist in `data/`.
