# W1 — the candidate register schema, and why it is committed

One CSV per area at `notes/w1_pool/<area>/<area>_pool.csv`, same 17 columns as W0's, so the
two waves' pools are comparable without a translation step.

```
cand_id, name, kind, modality, catchment, disability_hook, ages, cost, route, urls,
contact, currency_evidence, confidence, already_carried, proposed_disposition, rationale,
provenance
```

**The register is a Definition-of-Done item, not a working file** (runbook v1.12). E0d
published "102 adjudicated-shippable finds" and committed its scorecard but not its 247
candidates; W0 went looking for them, itemised roughly 65, and reported the rest lost. They
were recovered only because that session's scratchpad happened to survive on an uncleaned
machine. **A measurement you cannot re-derive is a number, not evidence.**

## Column rules the wave has already had to learn

- **`cand_id`s are APPEND-ONLY and FROZEN before anything cites them.** Positional ids that
  re-pointed 274→288 mid-critique left every by-id citation in a critic's report dangling. Until
  the register is frozen, cite by NAME.
- **`proposed_disposition` is a PROPOSAL, never a shipping decision.** W0's judges' own column
  read `no-judged-from-description`, and of 23 finds adjudicated real-and-shippable only 14 were
  worth building and only 12 survived verification. Expect **32–64% of a curated SHIP pile to
  move under verification** — measured four times in W0, refuting the old ~25% constant upward.
- **`already_carried` is answered from `data/`, not from memory**, and it has THREE values, not
  two: `no` · `yes — <row_id>` · **`yes, but the catchment stops short — EDIT <row_id>`.** The
  third is the one that matters and it is invisible to a "do we carry this body?" check. W1 has
  already found two (`loc_cwsds_passport` omitting Waterloo; `loc_karis` explicitly deferring
  Ottawa until onboarding).
- **`currency_evidence` must be a DATED FIRST-PARTY ARTIFACT.** A provider registry is STRONG
  for existence and catchment and **WEAK for currency** — one registry listed ~95 clinicians at
  a site that had closed five months earlier. And a carried agency's own live page can itself be
  the stale source, so check a routing page's DESTINATION, not that it 200s.
- **`catchment` is per-municipality in a two-tier area.** "Niagara Region" is not a catchment for
  a programme that seven of twelve municipalities cannot use inside their own town.
- **Consume every enumeration.** When a source hands you a complete list, the register accounts
  for every item — held, dispositioned, or explicitly deferred — or the enumeration was
  decoration. (One area pulled 46 tagged programmes and its register held 3.)
- **Report NO-ELIGIBILITY-PROSE by KIND and DISPOSITION, never as one number.** Fourteen flagged
  records in one area decomposed to 5 corrections, 3 routing bodies where catchment is the right
  test, 2 income-only rows that ship *because* they have no disability gate, 2 verification
  threads, and absences, which have no prose by definition. The aggregate is alarming and wrong.

## The pipeline after the register exists

1. **FREEZE** the register. The critic's ≤2-new-finds test means nothing against a
   still-yielding sweep.
2. **CRITIC** (`model: fable`, fresh agent) per `00_critic_brief.md` — rows, structural
   criticisms, an audit of the loop's own work, and the category-axis coverage table.
3. **VERIFY** the SHIP pile to the six-test bar. Budget it as work: a third to two thirds of it
   will move.
4. **AUTHOR** rows via a one-shot script per area, in the repo's `add_*_rows.py` pattern.
