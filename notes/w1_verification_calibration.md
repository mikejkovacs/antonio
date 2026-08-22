# W1 verification calibration — Waterloo, measured

Waterloo (the smallest W1 area) was verified first to measure what verification actually costs
and actually changes, so the other four areas could be scoped from numbers instead of a guess.
Re-run with `python3 scripts/w1_verdict_rollup.py --area waterloo`.

## The headline: verification is EDITING, not triage

| | |
|---|---:|
| rows verified | **188** of 194 verifiable |
| **moved** | **97%** |
| — **completion** (row survives, changed) | **85.1%** |
| — **rejection** (does not ship as proposed) | **11.2%** |
| **clean as written** | **2.7%** |
| completion : rejection | **7.6 : 1** |

**The "17 of 17" finding holds at eleven times the sample size.** W0's measured "32–64% of a
curated SHIP pile moves" must NOT be read as rejection: movement here is overwhelmingly
*completion* — a missing second office, an unstated eligibility clause, a closed deadline, a
wrong-labelled number.

**Across all five batches, ZERO rows were refuted as non-existent.** The 11% rejections were
out-of-scope rows, duplicates and extractor artifacts. Nothing the finders found turned out not
to exist.

Each batch's counts were reproduced independently by `w1_verdict_rollup.py`, verdict for verdict,
against the verifier's own self-report — which is what makes the aggregate worth trusting.

## The cost

| batch | rows | agent tokens | tok/row | tool calls | minutes |
|---|---:|---:|---:|---:|---:|
| 2 | 39 | 273,913 | 7,023 | 131 | 26 |
| 3 | 39 | 328,813 | 8,431 | 119 | 34 |
| 4 | 38 | 340,072 | 8,949 | 155 | 39 |
| 5 | 38 | 232,060 | 6,106 | 110 | 23 |
| **mean** | **154** | **1,174,858** | **7,629** | | |

**7,629 agent tokens per verified row.** Batch 3 hit 1.3 tool calls/row by fetching all 54 typed
URLs in one pass and grepping locally, rather than fetching per row — the cheapest method
measured, and worth making standard.

## Projection for the remaining four areas

| area | rows | tokens |
|---|---:|---:|
| ottawa | 508 | 3,875,506 |
| durham | 298 | 2,273,427 |
| niagara | 236 | 1,800,432 |
| london | 215 | 1,640,224 |
| **total** | **1,257** | **~9.6M** |

**Subset-selecting Ottawa to its ~212 shippable rows BEFORE verifying saves ~24% (~2.3M tokens).**
Ottawa cannot ship more than ~212 rows against the 400K served-prefix budget, so verifying all
508 pays twice for less than half.

## ⚠ The projection's biggest caveat, stated because it cuts the number down

Batch 3 decomposed its own movement, and the split matters more than the headline:

- **~33% — register-extraction defects.** The row could not ship whatever the finder did:
  truncated fields, a name that was a section heading, and in one case (**W103**) `route` and
  `contact` carrying a *different organisation's* content. **Fixed by opening the finder file,
  not by re-verifying.**
- **~62% — substantive first-party corrections**, requiring the page to be loaded. Eleven of
  those would have shipped a wrong instruction to a family.

**A third of the measured "movement" was this pipeline's damage, not the landscape's** — and
1,667 of those fields have since been reconciled across 559 rows. So the other four areas should
move *less* than 97%. **How much less is not known**, and it is not being discounted from the
projection: the honest position is that ~9.6M is a ceiling that the reconcile has probably
already lowered.

## What the corrections actually were — the case for doing this at all

- a **property-tax deferral whose trigger has not fired since 2016** (no general reassessment;
  postponed by regulation every year through 2026) and which becomes **a debt payable on sale,
  and immediately payable the moment you stop receiving ODSP** — neither fact in the row
- a housing benefit whose own page says **"The application process is by invitation only"**,
  carried as though a family could apply
- **two ODSP offices in Waterloo Region and the register had one** — Cambridge families were
  being sent across the region
- a transit pass the row said was not age-gated, which excludes a disabled 16-year-old **and** a
  disabled 19-year-old in full-time college
- emergency dental accessible **"once per lifetime"**, stated nowhere in the row
- a bursary requiring **a year's membership and 10 volunteer hours** — a family that finds it the
  month they need it is already ineligible
- a support group **"cancelled until further notice"** in its own words, against an index record
  refreshed October 2025 still describing it as running

## Method findings worth carrying to every future verification

- **A body is not a status, in both directions.** Measured this batch: a **61,772-byte 404**, a
  **72,035-byte 404**, a **2-byte 200**, and a **20,544-byte for-sale parking page at 200**.
- **Two organisations serve no TLS at all** (`communitycareconcepts.ca`, `wwmea.ca`) — HTTP-only,
  200. **Any `https://`-only freshness check records a live agency as dead.**
- **Corroboration is by BACKEND, not hostname**, and record-id shape is the cheap test: healthline
  5–6 digits, 211 exactly 8. Eight rows' "two witnesses" collapsed to one backend published twice,
  including EN/FR skins of the same record.
- A regulator's public JSON API settled a registration question the browser automation hung on.
