# York candidate register — `york_pool.csv` summary

**242 candidates, `Y001`–`Y242`. COMPLETE: every modality is folded in.**

This is the artefact Toronto could not finish. That sweep shipped `toronto_pool_PARTIAL.csv` — 198
candidates covering modalities 01–04 only, with 05/06/07/08 left in their own files — because the
assembling agent was interrupted three times. **York's consolidator was interrupted too** (a host sleep
at ~16:09 and a session wall later), and the difference was a process change made on its first resume:
**commit one modality at a time.** The result is eight clean folds in the git history, each independently
recoverable:

| commit | fold |
|---|---|
| `f96f7d9` | 01_municipal — Y025–Y075 (51 rows) |
| `d8e754a` | 02_211index — Y076–Y133 (58 rows + 2 merges) |
| `b47e39e` | 03_cmsm — Y134–Y166 (33 rows + 6 merges) |
| `dadb3e5` | 04_provlocal — Y167–Y190 (24 rows + 11 merges) |
| `8c17a83` | 05_news — Y191–Y202 (12 rows + 20 merges) |
| `3076fdf` | 06_snowball — Y203–Y217 (15 rows + 8 merges) |
| `469ece4` | 07_blindspots — Y218–Y237 (20 rows + 6 merges) |
| `e723735` | 08_gapfill — Y238–Y242 (5 rows + 11 merges) |

`Y001`–`Y024` are the orchestrator's browser-lane candidates, written before the folds began.

---

## Dispositions

| proposed disposition | n |
|---|---:|
| SHIP | **89** |
| NEEDS-VERIFICATION | **72** |
| ABSENCE | **35** |
| DEPTH (enriches a row we already carry) | **24** |
| PHONE | **13** |
| OUT-OF-SCOPE (recorded with a reason, never silently dropped) | **9** |

`already_carried`: 198 `no` · 16 `yes` · 6 `partial` · the remainder qualified in prose.

## Modality attribution (a candidate found by N modalities counts in all N)

| modality | records |
|---|---:|
| 02_211index | 60 |
| 01_municipal | 51 |
| 03_cmsm | 39 |
| 04_provlocal | 35 |
| 05_news | 32 |
| 07_blindspots | 26 |
| 00_orchestrator_browser | 26 |
| 06_snowball | 23 |
| 08_gapfill | 15 |

## ⭐ Independent rediscovery — 42 of 242 candidates were found by two or more modalities

| modalities that found it | candidates |
|---|---:|
| 1 | 200 |
| 2 | 27 |
| 3 | 8 |
| 4 | 6 |
| **5** | **1** |

**These were merged, never dropped**, with every finder preserved in the `modality` column joined by `+`.
That is deliberate: independent rediscovery is a confidence signal, and deduplication is where it usually
gets destroyed. Toronto measured 36 of 198 (18%); York is **42 of 242 (17%)** — consistent, and it says
the modality set is genuinely overlapping rather than nine agents reading the same page.

Where two records disagreed on a fact, **both readings were kept in `rationale`** rather than one being
picked. The build should treat those as flagged conflicts, not resolved ones.

---

## ⚠ The most useful number here: **43 of 242 records (18%) are flagged `NO-ELIGIBILITY-PROSE`**

That is the verification queue, and it is why none of this is shippable as-is. **This project's
most-repeated trap is a programme whose *title* implies our population while its *eligibility* excludes
it** — measured twice already ("Developmental Disabilities Employment Skills" required working without a
support worker; "Independent Living" required a permanent PHYSICAL disability). **A record without quoted
eligibility prose is a lead, not a row.**

**Read against Toronto, this is the sweep's clearest quality improvement: Toronto flagged 508 of 731
records (70%); York flags 18%.** The gap is a direct result of the brief making quoted eligibility prose
mandatory per record rather than optional, and of the extracts being written per modality rather than
retrofitted.

---

## What is NOT in this register, stated so a gap is distinguishable from a silence

- **Axis 12 (A6 municipal service classes × A7)** — `12_axes_a6a7.md` (47 KB) and
  `12_sub_a_markham_aurora_king.md` (51 KB) are on disk and committed, but that agent never wrote its
  `_extract`, so **its candidates are not folded into the CSV.** They are recoverable from the two files.
- **Axes 10 and 11** wrote their extracts; whether the consolidator reached them before the session wall
  should be checked against the last fold commit before acting on the CSV as final.
- **Critic #1 (`09_critic.md`)** is predominantly corrections and structural criticism; its two shippable
  finds (Routes Connecting Communities, Down Syndrome Association of York Region) and its lead list were
  mined into `00_corrections.md` and the axis briefs rather than folded as rows.
- **Nothing here is curated for scope**, and no cross-family dedup beyond the modality merges was
  attempted.

**Read `00_corrections.md` before the register.** It adjudicates every correction claim against the rows
as they actually stand in `data/`, and it carries the build-blocking items — including the Kinark
discontinuation that makes candidate **Y080** unshippable as written.
