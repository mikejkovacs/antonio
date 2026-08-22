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
