# URL de-duplication — measured, 2026-08-22

R1 recorded a lossless renderer lever and never pulled it: *"49% of program URL bytes are repeats
(322 of 337 rows repeat a URL across `overview` / `eligibility` / `apply` / `contact`)."* Re-measured
now that W1's rows have landed, and against the slice budget that is actually binding.

## The duplication

| table | rows | URL bytes | repeated | rows repeating ≥1 URL |
|---|---:|---:|---:|---:|
| programs | 510 | 137,124 | **76,676 (56%)** | 446 (87%) |
| local_resources | 244 | 24,382 | 8,645 (35%) | 182 (74%) |

**56%, up from R1's 49%** — the newer rows repeat URLs more, not less.

## What it recovers, per shipped row

Measured on the six live areas (the five W1 slices hold no rows yet, so they measure zero and
cannot be read directly):

| slice | rows | recoverable | per row |
|---|---:|---:|---:|
| hamilton | 163 | 5,632 | 34.6 |
| toronto | 83 | 3,555 | 42.8 |
| peel | 103 | 5,949 | 57.8 |
| halton | 85 | 4,150 | 48.8 |
| york | 115 | 5,623 | 48.9 |
| simcoe | 147 | 4,430 | 30.1 |

**Mean 43.8 tokens per row.** Effective row cost falls **763 → 719**. Core recovers a further
**6,230** tokens (239,884 → 233,654), which lifts the prefix allowance for every user.

## Against the budget

| | rows that fit |
|---|---:|
| today | **157** |
| after de-duplication | **166** (+9) |

**Waterloo — the only area with a MEASURED ship count (161 SHIP-class verdicts):**

```
now    161 × 763 = 122,843  vs 120,000   OVER by 2,843
after  161 × 719 = 115,786  vs 120,000   CLEARS, 4,214 to spare
```

## What this does and does not do

**Does:** completely solves the one area whose overshoot is measured rather than projected, buys
~9 rows in every other area, shrinks core for everyone, and is **information-preserving** — no fact
is lost, a repeated URL is simply emitted once.

**Does not:** change Ottawa. Ottawa's eligible pool is 322 rows and 166 still is not 286. The
subset decision stands for the large areas; this makes the cut shallower, not unnecessary.

## ⚠ Sequencing — do not bundle it with W1's data

R1 deliberately kept this out of its treatment arm, and the reason applies with more force now:
**it is a RENDERER change, and bundling it with a data batch makes any regression unattributable.**
If it ships in the same deploy as five new areas and the gate moves, nothing tells you which change
moved it.

Ship it as its own change against a stable corpus, or accept that W1's gate answers one question
less. It is a served change either way → full gate.
