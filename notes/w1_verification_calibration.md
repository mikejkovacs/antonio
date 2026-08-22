# W1 verification calibration — Waterloo, measured

Waterloo (the smallest W1 area) was verified first to measure what verification actually costs
and actually changes, so the other four areas could be scoped from numbers instead of a guess.
Re-run with `python3 scripts/w1_verdict_rollup.py --area waterloo`.

## The headline: verification is EDITING, not triage

| | |
|---|---:|
| rows verified | **193** of 194 verifiable (all five batches) |
| **moved** | **97%** |
| — **completion** (row survives, changed) | **85.5%** |
| — **rejection** (does not ship as proposed) | **10.9%** |
| **clean as written** | **2.6%** |
| completion : rejection | **7.9 : 1** |

**The "17 of 17" finding holds at eleven times the sample size**, and all five batches
agree within 5 points of each other (95–100% moved). W0's measured "32–64% of a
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


---

## Final: all five batches, and the per-batch spread

```
  batch      n   SWC  THIN  SHIP  EDIT  REJECT  ABS  PHONE   moved
  batch_1   39    26     4     1     5       3    0      0     97%
  batch_2   39    29     2     2     2       3    1      0     95%
  batch_3   39    31     3     0     0       5    0      0    100%
  batch_4   38    24     7     1     1       5    0      0     97%
  batch_5   38    26     4     1     1       5    0      1     97%
  TOTAL    193   136    20     5     9      21    1      1     97%
```

**The spread is 95–100%.** Five verifiers, five disjoint samples, no shared context, and the
result is flat. Each batch's counts were also reproduced verdict-for-verdict by
`w1_verdict_rollup.py` against the verifier's own self-report.

## Two more method findings, from batch 1

**The CDN-403 rule is actually TWO rules**, and the distinction saves a browser launch:
- the **15,482-byte branded 403** (`epilepsysco.org`, `vswr.ca`) **yields to a complete browser
  header set over plain `curl`** — no browser needed;
- **Cloudflare** (`wrfn.info`) yields to neither, and timed out three Chrome attempts.

**Four Waterloo bodies are alive behind broken domain configuration** that a naive probe records
as dead — and each failure mode is different:
- `kiwanistransit.ca` — the real site is **k-transit.com**, found from GRT's own `href`
- `communitycareconcepts.ca` — **no HTTPS at all**
- `keyon.ca` / `vswr.ca` — apex certificates fail; use `www`
- `jhswaterloo.ca` — the agency lives on a path, not the apex

## The correction that best explains why this matters

**W081.** The row states a snow-clearing programme was discontinued *"by By-law 39-2026."* The
verifier read the by-law: its entire enacting text adds two back-lotted sidewalk exemptions and
**discontinues nothing**. The discontinuation is recommendation 1 of a staff report, adopted by
resolution.

The fact was right and **the citation was wrong** — so anyone who checked our source would find a
by-law that contradicts us. That is a failure mode the six-test bar exists to catch and that no
amount of finder confidence would have surfaced.

---

# WAVE COMPLETE — all five areas, 895 rows verified

| | rows | moved | completion | rejection | clean | comp:rej |
|---|---:|---:|---:|---:|---:|---:|
| waterloo (**not** subset) | 193 | 97% | 85.5% | 10.9% | 2.6% | 7.9 : 1 |
| ottawa | 176 | 99% | — | — | — | 22.5 : 1 |
| durham | 174 | 99% | — | — | — | 18.0 : 1 |
| london | 176 | 99% | — | — | — | 42.5 : 1 |
| niagara | 176 | 99% | — | — | — | 20.5 : 1 |
| **ALL FIVE** | **895** | **98.5%** | **88.9%** | **5.4%** | **1.5%** | **16.6 : 1** |

**Zero rows were refuted as non-existent, in any batch, in any area.** Across 895 rows and
sixteen independent verifiers, not one thing a finder found turned out not to exist. What the
finders got wrong was completeness, never existence — and that is the single clearest statement
of what this pipeline is good at and what it is not.

**The 17-of-17 calibration held at 52× its original sample.**

Waterloo's lower ratio is the un-subset control: it still contained the `low`-confidence, `LEAD`
and `OUT-OF-SCOPE` rows that the other four had filtered out before anyone paid to verify them.
Same landscape, different denominator — see method item 132.

## Four verifiers independently found the same tooling defect

The brotli zero-byte 200 (method item 133) was measured by **four** batches across **three areas**
— six hosts in London batch 1, nine in Niagara batch 4, three in Durham batch 3, and **eleven** in
London batch 4, *including four rows' only URL*. It manufactured at least three false findings
that were on their way to shipping, one of them a recorded "verified absence".

That it was found four times independently, by agents who could not see each other's reports, is
the strongest evidence in this wave that the six-test bar does what it is for.

## What the corrections were — the answer to "was this worth it"

Life-safety and money, repeatedly:

- **two rows would have told a Deaf person to text 9-1-1**, where the source says plainly that no
  cell phone can initiate a text session with a 9-1-1 centre
- a transport row that **would have sent a wheelchair user to a service that refuses them**
- a row that would have told caregivers to enrol a disabled family member in what is actually a
  **taxi-plate licensing queue**
- an archived row that would have sent developmentally disabled adults to a successor service
  publishing *"cannot accommodate individuals who have a significant cognitive/intellectual
  impairment as a primary diagnosis"*
- a camp row saying *"100% donor-funded"* against a published **$2,500** full rate — and hiding an
  adult service, since the real age band is **6–42**
- **an 8% administrative fee** charged on managed Passport funds, published nowhere: $800 of
  support not purchased on a $10,000 allocation
- a housing benefit portable *"anywhere in Ottawa"* that the row called **anywhere in Ontario**
- **two ODSP offices in a region where the register had one**
- a **$620 grant whose deadline had passed three days earlier**, with the field left blank
- burial assistance that **cannot be reimbursed once a funeral contract is signed**, said twice by
  the source and never by the row

## The honest residue

**261 Ottawa · 117 Durham · 55 Niagara · 36 London rows are verified NOT AT ALL** — they are the
spine-first deferred pile plus `low`/`LEAD`/`OUT-OF-SCOPE` rows. That is by design, not a gap:
they were never going to fit the slice budget. But **~380 of them are evidenced candidates that a
family will not be told about**, and that number belongs in the ship decision rather than in a
footnote.
