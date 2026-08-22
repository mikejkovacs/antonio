# All five W1 areas breach the slice budget — and Waterloo is measured, not projected

Found 2026-08-22, while subset-selecting Ottawa.

## The measurement

Budget: **120,000 real tokens per slice** (the binding constraint; the 400,000 served-prefix
budget allows ~209 rows against core at 239,884, but the slice caps it at **157 rows**).

⚠ An earlier pass of this analysis said Ottawa fits ~212 rows. **That quoted the PREFIX allowance
and ignored the slice.** The slice is tighter and it binds. 157, not 212.

| area | basis | rows shipping | tokens | vs 120,000 |
|---|---|---:|---:|---|
| **waterloo** | **VERIFIED** — 161 SHIP-class verdicts | 161 | 122,843 | **over by 4 rows** |
| ottawa | eligible × measured 89% ship | ~286 | 218,218 | over by 129 |
| durham | ″ | ~258 | 196,854 | over by 101 |
| niagara | ″ | ~205 | 156,415 | over by 48 |
| london | ″ | ~188 | 143,444 | over by 31 |

## Why the earlier projection missed this

`w1_slice_budget_projection.md` used W0's measured **"32–64% of a pile moves"** as the ship rate,
and concluded only Ottawa was at risk. Verification then measured the real number: **11%
rejection, 89% ship.** The pools are far more shippable than the band predicted, because — as the
calibration established — the movement is *completion*, not rejection, and a completed row still
ships.

**So the assumption that made Ottawa look like the only problem is the same assumption the
calibration was run to test, and it was wrong in the direction that costs tokens.** The
projection was honest about this being its weakest input; it turned out to be the load-bearing one.

## What this is

This is the trigger R1 recorded. Budgets are permanently fixed — raise-and-gate is retired — and
the recorded consequence of the next binding budget is a **tier-3 within-slice shelf**
(`retrieval_design.md` §8). It has now arrived on **five areas at once**, not one.

## What it does NOT change

**Verification is still the right next step and the subset is still the right scope.** 157 rows
ship per area whichever way the budget question resolves, and choosing *which* 157 requires
knowing which rows survive verification. Subsetting to 176 per area (157 plus an 11% rejection
allowance) cuts the verification load from 1,257 rows to **704** — a 44% saving — and is correct
under every option below.

## The options, for the owner

1. **Ship 157 per area and defer the rest**, with each area labelled honestly about what it holds
   back. Cheapest, ships now, and ~380 verified rows across the wave never reach a family.
2. **Tier-3 within-slice retrieval** — the architecture R1 named. Removes the ceiling properly,
   and is a real piece of engineering before anything ships.
3. **Split the large areas into sub-slices** (Ottawa by district, Durham by lakeshore/north).
   Uses the existing sharding machinery, but multiplies the locale-matching surface.

Option 1 is the only one that ships this wave without new architecture. **It is also the one that
discards verified, evidenced rows to fit a number** — which is worth stating plainly, because
about 380 of them are rows a family would have been told about.
