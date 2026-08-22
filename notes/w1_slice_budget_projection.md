# W1 slice-budget projection — Ottawa is the area that breaches

Measured 2026-08-21, **before** verification, deliberately: the point of this file is that the
wall is visible now and would otherwise be discovered *after* paying to verify 451 candidates.

## The rate

Tokens per shipped row, measured across all six live areas:

| area | rows | tokens | tok/row |
|---|---:|---:|---:|
| hamilton | 163 | 116,822 | 717 |
| toronto | 83 | 52,842 | 637 |
| peel | 103 | 90,778 | 881 |
| halton | 85 | 54,760 | 644 |
| york | 115 | 102,972 | 895 |
| simcoe | 147 | 118,208 | 804 |

**Mean 763 tok/row, range 637–895.** Tight enough to project with.

## The projection

Shippable pool = register rows minus `low` (never ships) minus amendments. Ship rate 32–64%,
the range W0 measured four times for verification moving a pile.

| area | pool | shippable | @32% | @64% | tok @32% | tok @64% | verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| **ottawa** | 451 | 381 | 122 | 244 | 93,096 | **186,191** | **OVER at the high end** |
| durham | 173 | 166 | 53 | 106 | 40,443 | 80,886 | fits |
| waterloo | 135 | 135 | 43 | 86 | 32,812 | 65,625 | fits |
| london | 107 | 106 | 34 | 68 | 25,945 | 51,889 | fits |
| niagara | 120 | 117 | 37 | 75 | 28,234 | 57,231 | fits |

Budget: slice **warn 90,000 / fail 120,000**.

**Ottawa breaches the fail budget above a ~41% ship rate, and passes the warn budget above ~31%.**
Even the low end of the range puts it at 78% of the fail trigger before pass 2's findings land —
and pass 2 is running now. The other four fit comfortably; durham is the only other one that
even approaches the warn line.

## Why this cannot be solved the way it was solved before

The budgets are **permanently fixed**. R1's review retired raise-and-gate, and recorded that the
next binding budget is the trigger for a **tier-3 shelf** — retrieval *within* a slice
(`retrieval_design.md` §8). Ottawa looks like that trigger arriving.

## Caveats, stated plainly

- **The 32–64% range comes from RETRO piles, not onboarding pools.** An onboarding pool has had
  no prior pass filtering it, so its ship rate could sit anywhere in or outside that band. This
  is the projection's weakest assumption and it is doing a lot of work.
- The rate is a mean over six areas that differ by 40% end to end; Ottawa's own rate is unknown
  until it ships rows.
- Ottawa's pool will **grow** — pass 2 is in flight and its 67 prose-only leads are being triaged.
- Nothing here is a reason to slow verification down. It is a reason to know, before the gate,
  that Ottawa may not fit, and to have decided what happens then rather than discovering it in
  a failing validate run after the money is spent.

## The decision this sets up

If Ottawa lands over 120,000, the options are: ship Ottawa on a tier-3 within-slice retrieval;
split Ottawa into sub-areas with their own slices; or ship Ottawa shallower than its evidence
supports. **The third is the one to refuse** — it would mean discarding verified receipts to fit
a budget, which inverts the entire bar this wave is held to. Owner's call, at the gate, on
measured numbers rather than these projected ones.

---

## Update: Ottawa breaches the SERVED PREFIX budget too

`python3 scripts/w1_gate_cost_estimate.py` computes the served prefix (core + slice) from the
live build. Projecting the five W1 areas at 64% ship and 763 tok/row:

| area | projected served prefix | budget |
|---|---:|---|
| **ottawa** | **423,912** | ⚠ over the **400,000** fail budget |
| simcoe | 355,948 | under |
| hamilton | 354,562 | under |
| york | 340,712 | under |
| peel | 328,518 | under |

So Ottawa breaches **two** budgets at the high end, not one: the 120,000 slice budget and the
400,000 served prefix. The prefix is the harder of the two — it is what a family in Ottawa is
actually served on **every turn**, and core being in budget and the slice being in budget does
not make their sum servable. Core is 237,740 and flat in geography by construction, so Ottawa
has roughly 162,000 tokens of slice before the prefix fails — call it ~212 rows.

**Ottawa fits under ~212 shipped rows and fails above it.** That is the number to watch as
verification lands, and it is a good deal tighter than the slice budget alone suggested.

## Gate cost — measured, and 4.5× the session brief's figure

From the last paid two-arm run (2026-08-11, 49 tests): sharded $0.124/test, full-context control
$0.186/test. For a 70-scenario suite at today's context sizes, **one two-arm gate ≈ $22.48**, so
**two gates ≈ $45**. Once the W1 areas hold rows and the suite grows to ~80 scenarios,
**one gate ≈ $27, two ≈ $54.**

The W1 session brief estimated **~$10** for the wave gate. That was low by roughly 4.5×, and the
gap is not inflation — it is that the brief predated both the suite growing to 70 scenarios and
the decision to run two full-coverage gates. **The control arm's rate is a FLOOR**: it is not
scaled here, because how thick each control is depends on how the two gates split the areas.
