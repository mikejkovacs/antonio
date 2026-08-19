# Hamilton — consolidated candidate register (`hamilton_pool.csv`)

Assembled 2026-08-19 from the Hamilton W0 Part 2 sweep. Header is byte-for-byte identical to
`notes/w0p2_pool/toronto_pool_PARTIAL.csv`. `cand_id` runs `H001`–`H254`. Written with Python's
`csv` module and verified to parse back with `csv.DictReader` at the full 17-field width on
every row.

## Totals

**254 rows.**

| `proposed_disposition` | rows |
|---|---:|
| SHIP | 127 |
| NEEDS-VERIFICATION | 48 |
| DEPTH | 47 |
| OUT-OF-SCOPE | 18 |
| ABSENCE | 11 |
| PHONE | 3 |

- **`NO-ELIGIBILITY-PROSE` rows: 62** (24%). Carried verbatim wherever the source record said it;
  no hook was paraphrased into existence.
- **Found independently by 2+ modalities: 98 rows** (39%). 48 of those were found by 3+, and the
  maximum is 6 (Early Words Preschool Speech and Language Program). Toronto measured 36 of 198
  (18%), so Hamilton's convergence is roughly double — driven by the municipal layer being read
  three times over (finder 01, the orchestrator's browser pass, and finder 03) and by the
  gap-filler and critic landing on entities the finders had already reached.

## Modality tokens and their frequency

Tokens beyond the six numbered modalities are defined here because the sweep's orchestrator work
lives in five separate files:

| token | source file | rows |
|---|---|---:|
| `01_municipal` | `01_municipal_extract.md` | 69 |
| `02_211index` | `02_211index_extract.md` | 76 |
| `03_cmsm` | `03_cmsm_extract.md` | 35 |
| `04_provlocal` | `04_provlocal_extract.md` | 39 |
| `05_news` | `05_news_extract.md` | 27 |
| `06_snowball` | `06_snowball_extract.md` | 25 |
| `08_gapfill` | `08_gapfill.md` + `08_gapfill_extract.md` | 25 |
| `09_critic` | `09_critic.md` | 16 |
| `00_browser` | `00_browser_orchestrator.md` (§B1–§B42) | 64 |
| `00_corrections` | `00_corrections.md` (C1–C15) | 24 |
| `00_orch` | `00_orchestrator_verifications.md` | 15 |
| `00_211cell` | `00_community_info_211_cell.md` | 9 |
| `00_thespec` | `00_thespec_orchestrator.md` | 1 |

## Sources folded in

All of them. Nothing was left unavailable at consolidation time:

- The six modality extracts (`01`–`06`).
- `00_corrections.md` — all 15 corrections. C1–C12 are merged into the candidate/correction rows
  they land on (they are the same records finder 01 and the browser pass already carry); C13
  (United Way), C14 (Ontario Health atHome phone) and C15 (ASCY's three catchments) have their
  own rows because no extract covers them. Each carries the corrections file's own statement of
  confidence-that-it-applies-to-us in `confidence`.
- `00_orchestrator_verifications.md` — Parts 1–5: the two verified Housing Emergency Fund intake
  doors, ASCY's four sites and three catchments, MedicAlert Connect Protect and the police-registry
  absence, the RCF FAQ layer, and the four-axis audit including the Centre francophone Hamilton
  OUT-OF-SCOPE ruling and the Entité² → CPSSF replacement.
- `00_community_info_211_cell.md` — both heads of the cell (HPL Red Book, 211 Central South), the
  Information Hamilton lineage, the export-is-a-subset caveat, and three live-index leads.
- `00_browser_orchestrator.md` — §B1–§B42. Merged into `01_municipal_extract.md` rather than
  duplicated; every row whose facts came from a browser read carries `00_browser` alongside
  `01_municipal`.
- `00_thespec_orchestrator.md` — the Residential Care Facility reform facts, merged with finder
  05's council-report record into one row.
- `08_gapfill.md` and `08_gapfill_extract.md` — **complete when read; all 13 punch-list items
  settled.** Re-read from disk immediately before finalising, per the brief. Eight new candidates
  (Graceful Abilities, two CSCHN programmes, Banyan's APSW toolkits, HPL CELA, HPL Accessibility
  Services, and two McMaster CYMH sub-programmes) plus eight punch-list answers that upgraded
  existing rows.
- `09_critic.md` — **complete when read.** Its two new finds (F1 Epilepsy South Central Ontario;
  F2 the two Meals on Wheels providers) are rows; its K1–K9 correction grades are nine rows
  carrying APPLIES / REFUTED-BY-ROW verdicts; its structural criticisms are folded into the
  rationales they bear on (S1 into K7, S2 into the VON meals row, S3 into the MyCommunityHub
  absence, S4 into K3 and K8, S6 into K4 and K9).

## Disposition changes made against a source record

The brief allows changing a source's disposition only where its own evidence plainly contradicts
it. Fourteen rows changed, each with the reason in `rationale`:

- Upgraded to **SHIP** because a later source supplied the one missing test: Emergency Repair
  Program, Hamilton Housing Help Centre, Hamilton Regional Indian Centre, Dental and Denture
  Services, Funerals/Burials/Cremations, Child and Adolescent Services, COAST, Canadian Hearing
  Services, Saltfleet Stoney Creek Soccer, Flamborough Connects Snow Angels, Indwell, Fedcap
  Canada, S.W.A.M. Hamilton.
- Changed to **ABSENCE**: the Hamilton Police vulnerable-person registry — finder 01 and the
  corrections tail both declined to assert because the police service had not been swept, and the
  orchestrator swept it on three independent legs.
- Changed to **OUT-OF-SCOPE**: Nurse-Family Partnership (finder 01's own deliberate disagreement
  with the browser pass — fully specified eligibility with no disability element) and Good
  Shepherd's Youth Services Mental Health Program (finder 02 proposed SHIP from a Red Book record;
  the gap-filler loaded the org's own four-condition eligibility, gated on housing status).
- Changed to **DEPTH**: the CNIB Mobile Hub, settled by the gap-filler from PHONE.

Two rows record an **unresolved disagreement** rather than picking a winner: the EarlyON "Ask A
Professional" sessions (finder 03 SHIP vs finders 01/04 NEEDS-VERIFICATION on
`NO-ELIGIBILITY-PROSE`; the stricter reading is taken) and Canada-Ontario Housing Benefit
(shipped as local-administration facts, which reconciles finder 03's SHIP with finder 01's
objection that it is not a standalone disability row).

## Records I could not turn into a row, and why

Four classes, all method findings rather than candidates. They carry no entity, catchment,
eligibility or disposition, so a row would have been an empty shell:

1. **`01_municipal_extract.md` Appendix A method findings** — hamilton.ca's block is
   User-Agent-based rather than a WAF; the sitemap (5,024 URLs) vs mega-menu (1,487 paths) split;
   same-origin `fetch()` defeating a WAF; site search returning 403; the collapsed-accordion trap
   measured at 2,199 chars of `innerText` against 32,246 of `innerHTML`; and the browser pass
   costing ~50 tool calls to obtain content a UA header would have served.
2. **`00_thespec_orchestrator.md` §2** — thespec.com's own search box is network-wide across the
   Torstar/Metroland chain rather than Hamilton-scoped, measured on eight queries. A local paper's
   search may be a chain-wide search; the reliable route is the section path, not the query
   string. Also §5: a months-long developmental-services strike, deliberately excluded per the
   standing owner ruling that a labour disruption never hedges a row.
3. **`01_municipal_extract.md` Appendix A path list** — roughly 25 hamilton.ca paths enumerated in
   the IA harvest but never fetched (LEAP, free menstrual products, the veteran homelessness
   programme, the tenant defence fund pilot, accessible pedestrian signals, the accessible taxicab
   owner licence, visual health, car seat support, and others). No fields exist for any of them.
4. **`09_critic.md` §3 structural criticisms S1, S5, S7** — the rule that a correction may not be
   filed without quoting the carried row; the observation that the sweep had not converged when
   the critic was invoked (the last scheduled pass still produced a new agency); and the
   former-municipality coverage audit. S3, S4 and S6 did attach to rows and are folded in there.

Two further things are recorded inside rows rather than as separate rows because they are
qualifications on a finding, not findings: the Red Book live-site Sucuri human-verification button
(**not clicked** — bypassing bot detection is out of bounds, so the live record count rests on
search-engine indexing) and the 211ontario.ca verification interstitial the critic hit on the VON
Meals on Wheels record (**not bypassed**).

## Two things a build session must read before editing `data/`

1. **The critic refutes five of the fifteen corrections against the rows we already carry** (K1,
   K2, K3, K4, K5, K6 headline claims), and one of them — C6 on the adult dental clinic — points
   the edit in the *wrong direction*: our row says three clinics, the City's live page says two,
   so a site must be **removed**, not added. Read **H245–H252** (the K-series) before acting on
   any `00_corrections.md` item. K7 (the Ontario Health atHome phone) is the one the critic
   confirms outright.
2. **Two live hamilton.ca pages publish two different LIM tables today** ($31,317 vs $30,255 for a
   one-person household). Store each programme's table against its own page and date; never
   synchronise a single Hamilton LIM.
