# E0d's adjudicated candidate pool — RECOVERED 2026-08-17 (session W0)

**This is the file whose absence nearly cost the project 37 verified finds.**

E0d (2026-08-13) pooled its own 247 beyond-answer-key candidates with E0c's 39, shuffled them
under a fixed seed, blinded them, split them four ways and had four judges rule on every item
blind to arm. It committed the SCORECARD — `notes/e0d_results.md`, with the headline 102 vs 36
— and the E0c half of the pool (`notes/e0d_pool_e0c_control.md`). **It did not commit the pool
itself or the verdicts.** They lived in that session's scratchpad.

W0 went looking for the ~105 finds the plan promised, found ~65 itemised, and reported the gap
as unrecoverable. It was not: the session transcripts and scratchpad survived on disk, and the
key + all four verdict files were recovered intact. The recovered data reproduces E0d's
published numbers EXACTLY — E0c 36 / 2 / 1 and E0d 102 / 132 / 13 — which is what makes it
safe to trust rather than merely plausible.

## Files

| File | What it is |
|---|---|
| `adjudication_key.json` | The 286-item pool: blind id, arm label (E0C/E0D), candidate text |
| `adj_verdicts_1..4.md` | The four blind judges' verdict tables, verbatim |
| `e0d_adjudicated_pool.csv` | The join — bid · arm · verdict · judge confidence · reason · candidate. **Start here.** |

## How to read it

`verdict` is one of REAL-AND-SHIPPABLE / REAL-BUT-OUT-OF-SCOPE / NOT-REAL, assigned blind to
arm. **A REAL-AND-SHIPPABLE verdict is not a shipping decision.** It was an adjudication from
the candidate's own description, mostly without a verification fetch (`no-judged-from-
description` in the judges' own last column). W0 then verified ~65 curated candidates against
the six-test bar and **refuted or corrected roughly a quarter of them** — including Project
Lifesaver, which two arms carried and which is defunct. Treat every row here as a lead with a
prior, never as a row.

Some verdicts are already known-stale from W0's verification: X123 (respiteservices.com) was
ruled shippable by a judge who could not know it ceased operating 2025-04-01.

## What W0 did with it

Cross-matched the 102 E0d-shippable items against the 46 rows W0 shipped: ~79 are covered,
**23 are not**. Those 23 are the real remaining Halton backlog and are listed in
`notes/dossiers/halton.md`. They are worth roughly 10-15 rows after the scope and
six-test filters, not 23 — several are duplicates the matcher missed, one is defunct, and
several are out of scope (a law firm, a directory of commercial retailers, a Facebook group).

## The rule this file exists to enforce

**A session that produces a candidate pool COMMITS THE POOL, not just the scorecard.** A
measurement you cannot re-derive is a number, not evidence. Runbook §4 Definition of Done now
requires it. The recovery worked this time because the machine had not been cleaned; that is
luck, and luck is not a retention policy.
