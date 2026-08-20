# R1 — the retrieval decision, measured before building

**Written 2026-08-20, session R1, before any build and before any paid run.**
Everything below is MEASURED with the model's own tokenizer (`count_tokens`, the number
that reproduces the Neon cache rows to ~5 tokens) against today's `data/`, except where a
line says ASSUMED or PROJECTED.

**Status: this is a stop-point brief.** The R1 block authorises me to decide *among*
retrieval approaches ("deterministic filter vs join-traversal vs hybrid… decide it against
the measured constraint, not by preference"). It does not authorise deciding *whether* to
build retrieval — that is the owner's 2026-08-20 decision. The measurement below points
somewhere the block does not, so it goes to the owner rather than into a commit.

---

## 1. What is actually binding today

| artifact | tokens | budget | |
|---|---:|---|---|
| core | 236,038 | warn 280K / fail 300K | 79% |
| slice peel | 67,306 | warn 60K / fail 80K | **WARN**, 84% |
| slice hamilton | 65,840 | | **WARN**, 82% |
| slice simcoe | 65,290 | | **WARN**, 82% |
| slice york | 55,396 | | 69% |
| slice halton | 52,311 | | 65% |
| slice toronto | 49,441 | | 62% |
| **served prefix** (core + deepest slice) | **303,344** (peel) | warn 320K / fail 350K | 87% |
| compact / full arm (unserved; the golden ground-truth arm) | **576,019** | not budgeted | — |

**The forcing function for R1 is the 80K slice / 350K prefix pair.** Both numbers are
*chosen constants*. They were set in W0 (2026-08-17) as a declared REASONED raise from
45K/50K, on the first measurement of one completed area (Halton at 54K), and the raise
recorded its own caveat: *"what it protects is whether the model can still USE a slice that
size, and only a gate answers that."* **No gate has ever answered it.** Nothing has been
measured to degrade at any size we have served.

That matters because the tier-2 shelf exists *only* because those constants bound. Fork A
(2026-08-20) shelved ~193 verified items to stay inside them.

## 2. What retrieval can actually buy, measured

Any retrieval shape that survives [[proactivity-is-the-product]] has to keep the *whole*
index in context — the model cannot surface the unasked thing it cannot see. So the only
mass that can move behind a fetch is **operational depth**, not row identity. Measured, per
slice, index-class fields (identity, plain-language summary, who it serves, every
eligibility gate, value band, front door) against the full rendering:

| area | full slice | index-only slice | ratio |
|---|---:|---:|---:|
| hamilton | 65,840 | 44,257 | 0.67 |
| toronto | 49,441 | 32,536 | 0.66 |
| peel | 67,306 | 39,565 | 0.59 |
| halton | 52,311 | 35,136 | 0.67 |
| york | 55,396 | 36,468 | 0.66 |
| simcoe | 65,290 | 41,558 | 0.64 |

**An index/depth split buys 33–41% of a slice — 11–17% of the served prefix.**

The same question asked of core (236,038 tokens):

| core section | tokens | share | deferrable behind a fetch? |
|---|---:|---:|---|
| behaviour + decline map + schema overview | 44,192 | 19% | no |
| programs — federal/provincial (73) | 72,989 | 31% | index/depth only |
| requirements (73) + evidence_types (77) + joins (314) | **59,014** | **25%** | **yes — "what documents" is needed once a program is in play, not to notice it** |
| interactions (82) | 37,932 | 16% | no — this is the multi-hop surface proactivity runs on |
| fund_spend_catalog (82) + diagnoses (26) | 19,086 | 8% | partly |
| provincial resources + coverage index | 2,776 | 1% | no |

Best honest case for a full index-in-context + fetch-depth design: prefix 303K → ~220K,
**a 27% reduction**.

## 3. What it costs — and this is the part that kills the cost case

Sonnet-5, intro pricing ($2/M in, cache read $0.20/M, cache write $2.50/M; sticker $3/M
from 2026-08-31).

| | prefix | warm turn (intro) | warm turn (sticker) |
|---|---:|---:|---:|
| today, deepest area | 303,344 | $0.061 | $0.091 |
| **shelf shipped raw** (worst: simcoe, PROJECTED 353K) | ~353,000 | $0.071 | $0.106 |
| full arm | 576,019 | $0.115 | $0.173 |
| index+fetch design | ~220,000 **+ a second model pass** | $0.044 + $0.044 = **$0.088** | $0.132 |

**Retrieval as designed does not save money — it costs more.** The second pass re-reads the
cached prefix, and that read is larger than everything the split removed. This is
[[retrieval-cache-interaction]] re-measured at today's sizes, and it lands the same way it
did in 2026-08-07: the win only exists for a *small variable tail on a large stable core*,
and here the tail is not small and the core does not shrink.

Shipping the shelf raw costs **+16% per turn for the four affected areas** and nothing for
anyone else — sharding already made cost flat in coverage, so W1's five new areas cost
existing families zero either way.

Two second-order notes, both real but neither decisive:
- **URL duplication is 49% of program URL bytes** (322 of 337 rows repeat a URL across
  `overview`/`eligibility`/`apply`/`contact`); collapsing repeats is lossless and worth
  ~2–3K per slice (~4%). Worth doing regardless of this decision.
- **Municipality sub-sharding** is lossless for two-tier areas (Halton 33/47 programs are
  municipality-specific, Simcoe 18/34, Peel 25/62) but **zero for Hamilton and Toronto**,
  which are single-tier — and Hamilton is the worst slice. It cannot be the general answer.

## 4. The thing that makes this decidable cheaply

**The golden suite's full-context arm is 576,019 tokens and is designated ground-truth
recall.** R1's own mandated gate runs it. That arm is a context **63% larger** than the
worst prefix the entire tier-2 shelf could produce (~353K), carrying five *other* areas'
local rows as distractors on top.

So the experiment that decides whether the 80K/350K constants protect anything is an
experiment R1 has to run anyway. If the model reasons at ground-truth quality over 576K,
then 353K is safe a fortiori, and the shelf can ship by *declaring* the budget raise —
which is exactly what R1 step 4 contemplates ("when the diff IS green, retiring/raising
them is its own declared change").

## 5. Options, with what each costs and what it buys

**A — Gate first, then ship the shelf. (RECOMMENDED.)**
Author the ~193 shelf items behind a re-verification pass, raise the budgets as the declared
change in the same batch, and run **one three-arm gate**: control (today's shipping build,
303K) · treatment (shelf shipped, ~353K) · full (576K, ground truth). Estimated **$25–30**.
That gate answers all three live questions at once — does the shelf regress anything, does
the extra 50K of context degrade recall or proactivity, and is the sharded serving path
still at parity with full. It also carries the two watch items R1 owes (#52 at n≥5, the
F8 tic rates).
Buys: the shelf's value shipped, the budget question settled with a number, W1 unblocked.
Does not buy: any reduction in served bytes.

**B — Build retrieval first, as decided 2026-08-20.**
Build index-in-context + fetch-depth (the only shape that survives proactivity), then gate
full-vs-retrieval, then ship the shelf behind it. Buys ~27% off the served prefix and
headroom for depth growth. Costs: a substantial build in the chat route (tool loop,
streaming, the 60s Vercel ceiling on a second pass), **no cost saving — a small increase**,
and depth recall becomes probabilistic where it is deterministic today. The measured upside
is 27%; the shelf's own overrun is 5% of the prefix cap.

**C — Lossless byte work only, then A.**
URL de-duplication + per-municipality sub-attach for the two-tier areas. ~4–8% off a slice,
no new failure modes, does nothing for Hamilton. Not sufficient alone; worth folding into A.

## 6. The recommendation, stated plainly

**A, with C folded in.** The reasoning that changed since 2026-08-20, and it is measurement,
not preference:

1. The retrieval upside is **27% of served bytes and zero dollars** — smaller than it looked
   when the shelf forced the decision, because the deferrable mass is depth, and depth is
   only a third of a slice.
2. The constraint forcing the shelf is a constant we chose and have never tested, and the
   gate that tests it is already on R1's required list.
3. Fork B ("raise the budgets") was rightly rejected on 2026-08-20 *because it was proposed
   without evidence*. This is not that: this is measure-then-raise, with the raise declared
   and gated, which is what R1 step 4 already describes.
4. Retrieval stays plan-of-record for its real trigger — `retrieval_design.md` §8 names it:
   when the **core** outgrows ~300K (fed/prov depth, not geography). Core is at 236K and
   grows only with federal/provincial depth, so that trigger is the honest one. The
   requirements/evidence/joins layer (59K, 25% of core) is where that build should aim when
   it comes.

**What I am NOT claiming:** that a bigger context is free. It is +16% per turn on the
affected areas and it consumes headroom. If the three-arm gate shows the 353K treatment
degrading against either control or full, that is the measured trigger for B, and B gets
built with a number behind it instead of an assumption.
