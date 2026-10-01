# Windsor / Essex / Pelee — evidence dossier

**Wave:** W2 (the final onboarding wave) · **Slug:** `windsor` · **SSM:** City of Windsor (CMSM) ·
**Population:** 422,860 (2021, nine municipalities) · **Onboarded:** 2026-09-14 → 2026-09-15 ·
**Shipped + wire-verified:** 2026-10-01 · **Researcher:** session W2 (Opus orchestrator, Sonnet-5
finders and verifiers, Fable critic)

**This is the twelfth and last area in scope.** Coverage after it: §13.

---

## 1. Geography resolved (Phase A)

Nine municipalities. **The shape is London's twist, not London's shape:** the City of Windsor is a
single-tier city AND the service system manager for Essex County's seven lower-tier municipalities
and for the island Township of Pelee — but unlike London, **the City itself runs the Ontario Works
counter for all nine** (offices in Windsor and Leamington), the county-wide child-care subsidy and
social housing. London delegates nothing comparable. A family in Kingsville lives in **Essex
County**, not in Windsor, and the prose says so.

| Municipality | Type | Service system manager | Note |
|---|---|---|---|
| Windsor | Single Tier | itself | 229,660 |
| Amherstburg | Lower Tier | City of Windsor | policed by Windsor Police Service — the registry hook (scenario 86) |
| Essex | Lower Tier | City of Windsor | |
| Kingsville | Lower Tier | City of Windsor | |
| LaSalle | Lower Tier | City of Windsor | |
| Lakeshore | Lower Tier | City of Windsor | |
| Leamington | Lower Tier | City of Windsor | the City's second OW counter sits here |
| Tecumseh | Lower Tier | City of Windsor | |
| **Pelee** | **Single Tier** | City of Windsor | **230 people, and NOT part of the County of Essex** — County by-laws (tax relief) do not reach the island (scenario 85) |

- **Area-name aliases carried:** Essex, Essex County, Windsor-Essex, Windsor Essex.
- **Matcher rebuild — exclusion-list diff:** `riverside`, `roseland`, `mount carmel` dropped
  symmetrically (ambiguous against already-covered areas); `puce` admitted as risky-bare and
  cue-gated. 10 Windsor fixtures added (124 total; python == runtime == expected).
- **Non-coincident geographies:** DSO **South West Region (DSOSWR, operated by CSCN)** · Ontario
  Health atHome **Erie St. Clair — uniform across all nine**, which is unusual and worth stating ·
  CTC **John McGivney Children's Centre (JMCC)** · school boards GECDSB | WECDSB | CS Viamonde |
  CSC Providence.
- **First Nations check (the W1-inherited step):** **Caldwell First Nation** does not administer its
  own Ontario Works — so no spine exemption, unlike the three London-area Nations. Walpole Island
  sits outside this service area. Recorded rather than assumed.
- **Excluded as not-in-area:** Tilbury, Wheatley, Union, Oxley.

## 2. Sources swept (the modality register)

Nine parallel finder agents (pass 1), then two further passes. **211 was not swept** — the family
is disallowed for automated enumeration (owner, 2026-08-21), and the recall loss is stated, not
absorbed. The replacement that carried the most weight was the **healthline** family.

| # | Source | Modality | Fetchability | Candidates |
|---|---|---|---|---|
| 1 | City of Windsor programme pages (`citywindsor.ca`) | CMSM site | WebFetch | the OW/childcare/housing spine for all nine |
| 2 | Each of the eight lower-tier municipal sites | municipal | WebFetch | per-site recreation and tax-relief grain |
| 3 | **`eriestclairhealthline.ca`** | community index (the 211 replacement) | WebFetch — **`alphaListing` takes `filter=`, NOT `letter=`** (region `WindsorEssex`) | the single highest-yield index |
| 4 | JMCC recreation / respite guides | provider guide | WebFetch | a curated local directory; high precision |
| 5 | HDGH / Windsor Regional sitemaps | provider | WebFetch + sitemap snowball | |
| 6 | CHR-WEC (housing) incl. **RGI Verification Guidelines 2020 V2.0** | first-party PDF | curl + PDF | the additional-bedroom row, authored from §3 |
| 7 | Community legal clinic, advocacy orgs | advocacy | WebFetch | |
| 8 | SEAC minutes, Indigenous, francophone, registries/PSAP, volunteer transport, institutions, fiscal intermediaries | assigned blind-spot axes (a) | WebFetch | |
| 9 | Condition associations, national chapters, adapted sport, service dogs, MFRC, meals, food, camps, attendant services | axes (b) | WebFetch | |
| 10 | Sexuality, abuse prevention, justice, hospice <65, DTC/RDSP, fee-for-service, EarlyON, training layer | axes (c) | WebFetch | |
| 11 | **Non-official-language communities** | axis the critic proposed mid-wave | WebFetch | 5 candidates; **recommended as a STANDING axis** |
| 12 | Browser-only pages | Chrome MCP | in-browser | |

**⚠ The instrument finding that shaped the whole wave: the WebSearch 200-call ceiling is
SESSION-WIDE across every subagent, not per-agent.** All nine pass-1 finders shared it and it was
exhausted in 15 minutes. Passes 2 and 3, the critic and all six verifier batches ran **search-free**
— fetch, sitemap and index snowball only — and still converged. Plan for this, don't discover it.

## 3. Convergence — the dry-pass record

Measured **by organisation**, which is the unit that converges; blocks keep yielding depth after
bodies stop appearing.

| Pass | New candidates | New organisations | Note |
|---|---:|---:|---|
| 1 (nine finders) | 145 | 148 counted across modalities | |
| 2 (gapfill · angles · index-snowball) | +44 | 44 | search-free |
| 3 (thin axes · records) | +36 blocks | **+4** | organisations converged; depth did not |

**Converged on organisations** after pass 3 (148 → 44 → 4). Register frozen at **236** rows.

## 4. Candidates dispositioned

Register: `notes/w2_pool/windsor/windsor_pool_v2.csv` (236 rows, 21 columns, verdicts inline).
Amendments attached by `scripts/w2_attach_amendments.py` (177 correction blocks → 72 rows).

**Verification — 202 rows across six batches** (`w1_verdict_rollup.py --area windsor`):

| | n | share |
|---|---:|---:|
| clean as written (SHIP) | 57 | 28.2% |
| completion — row survives, changed (SHIP-WITH-CORRECTION 99 · SHIP-THIN 32 · EDIT 5) | 136 | 67.3% |
| rejection — does not ship as proposed | 9 | 4.5% |
| held (phone / absence) | 0 | 0.0% |
| **moved** | | **72%** |

**completion : rejection = 15.1 : 1 · ZERO rows refuted as non-existent.** That is the fourth
independent measurement of *verification is editing, not triage* (W1: 98.5% moved over 895 rows).
20 of the 236 were left unverified (below the batch cut, named in the rollup output).

**Shipped: 170 rows** — 81 programmes + 93 local bodies as rendered in the slice (174 renderings,
including cross-area duplicates). 204 rows were authored; **34 were held out of population** by
owner ruling (§10). 23 already-carried rows were edited.

## 5. Depth (Phase D)

Authored in seven batches with an EDITS pass applied over 23 rows. One row authored from a
first-party PDF rather than a web page: `prog_windsor_rgi_additional_bedroom`, from CHR-WEC's **RGI
Verification Guidelines 2020 V2.0 §3** — a grid gap that no landing page states.

Thin-flagged with reasons rather than silently shallow: the phone-tail row in §8; three sub-programmes
administered by OH atHome Erie St. Clair carried on the parent.

## 6. The coverage grid

**30/30 cells dispositioned** (`notes/w2_grid_resolutions.csv`). Two worth naming:
- **RGI additional bedroom** — authored from the operator's own guidelines (above).
- **Homemaking** — a *verified municipal absence* with the route recorded, not a blank.

Symmetry audit: **no Windsor X2 or X3 flags.** (`scripts/audit_coverage_symmetry.py`)

## 7. Adversarial critic report (Fable, ≤2 shippable finds)

- **Where it hunted:** organisation count against four independent frames; the loop itself.
- **Bar MET on organisation count** — 2 shippable finds (ACS, SECC), from a frame no finder had
  run and which then closed: there are **exactly four county community-support agencies**.
- **Six structural criticisms** → `notes/w2_structural_addenda.md` (12 rules), including: the City
  runs the counter for all nine · Pelee is not in the County · per-site south-county counters · FLSA
  covers six of nine · the PSAP three-way split · Erie St. Clair uniform with an N8L gap · the
  2021-05 tax-arrears repeal · Caldwell has no OW · service dogs closed.
- **⚠ The loop audit is the find that mattered most.** The critic checked the *process*, not the
  data, and found that **pass-2 and pass-3 corrections had never reached the register** — the
  extractor was suppressing `CORRECTION to Wnnn` blocks as duplicates. Verifiers had been reading
  pre-correction text. Fixed with an amendments attachment plus two ingest bugs with fixtures
  (bug 13: generic-token containment, then substring `ms` inside `programs` → whole-word for
  ≤3-char tokens; bug 14: a dash inside parentheses). **A critic aimed at the loop found more than
  a critic aimed at the rows.**

## 8. Phone ledger references

| Row | Missing fact | Ledger line |
|---|---|---|
| `loc_tvcc` × Windsor-Essex | Whether TVCC runs a Windsor site/intake line, and which programmes reach Windsor-Essex. A third-party listing gives "519-967-9214"; TVCC's own /about, /services and 283-URL sitemap contain no "Windsor" or "Essex" string. | `notes/phone_ledger.md` — Windsor, open (batch_3) |

## 9. Interactions modelled

Local gateway and auto-qualify edges within the area. One cross-area candidate was **refused on
purpose**: `prog_soahac_jordans_principle` + `Windsor|Leamington` failed validation (a `local_on`
programme must resolve to one slice); reverted to a note, and the sibling row
`prog_soahac_windsor_jordans_principle` is flagged, not authored (§12).

## 10. The scope ruling — 34 rows held

The merge landed the prefix at **417,366 tokens, over the 400,000 line.** The owner was given the
fork and ruled: **hold the out-of-population rows, keep the disability-relevant ones.**

My first list of 44 was wrong and the owner caught it by asking the right question — "of the 44, how
many meet the in-scope requirement of disability specific?" Reading the row text: **1 was
disability-specific, ~5 disability-relevant, 29 carried no disability wording at all.** Final: **34
held** (16 programmes, 18 local bodies, banked in
`notes/w2_pool/authoring/windsor_HELD_relevance_*.csv`), keeping Maryvale, In Honour ×3, the
neonatal follow-up, the Leamington hub, CMHA justice and the accessibility-word tier. After the
EDITs: Windsor 153,750 / prefix 394,599.

**Standing consequence:** the W1 and W0 areas were never screened this way, so they may carry
similar out-of-population rows. That is a refresh item for E2, not a W2 item.

## 11. Golden scenarios and fixtures added

- **83** Kingsville after the bus ended → SECC · **84** Essex C.A.R.E. at $350/week · **85** Pelee
  has no municipal tax relief, and why (outside the County) · **86** Amherstburg → the Windsor
  Police registries (**proactivity canary** — it must raise the registry before answering the
  respite question). Each ships a FAIL probe and a refusal control.
- 10 Windsor locale fixtures (124 total). **Petrolia replaces Amherstburg as the unserved probe** —
  onboarding an area invalidates every probe that used it as uncovered (§12).

## 12. Timings — the input to E2's capacity model

**⚠ Honest gap: per-activity hours were not tracked in W1 or W2.** Neither wave wrote per-activity
timings, and W1 wrote no dossiers at all, so **E2's capacity model has dossier timings for the six
W0 areas only.** E2 must either build the model from W0's six plus the wall-clock and spend figures
below, or say that it is extrapolating. Do not let the model read as measured when it isn't.

What W2 can state as measured:
- **Wall clock:** Phase A → merged artifacts in ~2 days (2026-09-14 → 09-15), ~20 agents at peak
  (concurrency cap 20, sub-agents ≤2, one level deep).
- **Verification:** 202 rows across 6 batches, Sonnet-5, ~7,600 tokens/row (W1's measured rate).
- **Research cost:** not separately metered this wave; W1's measured 71M effective tokens for one
  area is the standing figure.
- **Gate:** $59.46 measured, three gates, 12 arm files — §13.
- **Share of sources needing in-browser verification:** low; one finder of nine, plus spot checks.
- **Share of rows with a phone-only tail:** 1 of 170 shipped (0.6%).

## 13. Sizes and coverage after this area

From `scripts/measure_context_tokens.py` (the calibrated measurement, not the validator's estimate):

- **Core 240,953** tokens (budget: warn 280K / fail 300K)
- **This slice 153,749** — the deepest of the twelve (warn 120K / **fail 155K**; 1,251 tokens of room)
- **Served prefix, Windsor 394,719** — the binding line is the prefix: warn 360K / **fail 400K**
- **Wire-verified 2026-10-01:** the live Kingsville turn wrote **394,695** against 394,702 predicted
  — **7 tokens apart.**

**Final measured coverage — 12 of 47 service system managers:**

| | |
|---|---:|
| Covered population (2021) | **10,818,649** |
| **Share of ALL Ontarians** (14,211,681 = 444 municipalities + ~77,000 unorganized) | **76.1%** |
| Share of the municipal-only denominator (14,134,681) | 76.5% |
| Areas remaining | 35 (3,316,032 people) |

**Both numbers are right and the denominator is the whole difference** — state which one you mean.
**76.1% of all Ontarians** is the headline the plan has always carried, and it is the honest one: the
~77,000 people in unorganized territory are Ontarians, they all live in uncovered northern districts,
and they carry no municipal row. 76.5% is the same coverage measured against the 444 municipalities
alone. Recomputable from `scripts/fixtures/projected_ontario_crosswalk.csv`.

*(The plan's long-standing 10,820,587 and this measurement differ by 1,938 people — under 0.02%, a
boundary or vintage difference in one municipality, not a coverage change.)*
