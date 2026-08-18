# W0 Part 2 — the Toronto retro sweep's raw pool (committed, not summarised)

**Committed because runbook v1.12 makes it a Definition-of-Done item**, and that item exists
because E0d published "102 adjudicated-shippable finds", committed its scorecard, and did not
commit its 247 candidates. W0 Part 1 could itemise ~65 of them and reported the rest lost; they
survived only because an uncleaned machine still had that session's scratchpad.
**A measurement you cannot re-derive is a number, not evidence.**

This directory is the sweep's complete work product, verbatim, before curation. 1.1 MB.

## What ran

Seven finder agents on the six E0d-measured modalities plus a gap-filler, each with sub-agents
(declared, one level deep), then a **Fable adversarial critic** over all of it.

| file | modality | measured precision that justified running it |
|---|---|---|
| `01_municipal*` | municipal sites | 100% (18/18) — never thinned |
| `02_211index*` | 211 / community index | 65%, the biggest single contributor |
| `03_cmsm*` | the CMSM / social-services administration layer | 54% |
| `04_provlocal*` | provincial programme → local delivery agent | 52% |
| `05_news*` | local news + council/staff reports | 50% |
| `06_snowball*` | agency snowball | 32% precision, highest volume |
| `07_gapfill*` | — | not a modality: the named list of work the others left unswept when they hit the search ceiling |
| `08_critic.md` | adversarial critic (Fable) | the convergence test |
| `00_*` | the briefs, the inventory at sweep time, the orchestrator's own verified corrections, and the City's own 41-programme enumeration read in a browser |

Funding aggregators were deliberately NOT swept (measured 4 shippable of 33; the province-wide
funder register is already built).

## How to read it

- The `*_hunt.md` files are the hunt records — **every query and URL including the empty ones**.
  They are what makes an absence in this sweep different from a silence.
- The candidates are inside the main files, structured per the shared brief. A **PARTIAL
  consolidated register** is committed as `toronto_pool_PARTIAL.csv` — **198 candidates** with
  proposed dispositions. It is partial in a specific, checkable way: the assembling agent was
  interrupted three times (twice by API limits, once by its own delegation) and got through
  modalities **01 municipal · 02 211index · 03 cmsm · 04 provlocal** before stopping at the start
  of 06 snowball. **05 news, 06 snowball, 07 gapfill and 08 critic are NOT represented in it** —
  their candidates are in their own files and still need folding in.

  | proposed disposition | n |
  |---|---:|
  | SHIP | 60 |
  | NEEDS-VERIFICATION | 53 |
  | DEPTH (enriches a row we already have) | 42 |
  | OUT-OF-SCOPE (recorded with a reason, never silently dropped) | 24 |
  | ABSENCE | 16 |
  | PHONE | 3 |

  **36 of the 198 were found independently by two or more modalities** — the `modality` column
  keeps every finder that surfaced a candidate, because independent rediscovery is a confidence
  signal and dedup is where it usually gets destroyed.
- Nothing here has been curated for scope. Read `08_critic.md` first: it corrects several finder
  claims, including two that reverse a finder's own correction.

### And the per-modality extracts — the richer artefact (`*_extract.md`)

**Six per-modality extracts, 731 records.** They are richer than the CSV: each record carries the
eligibility prose **quoted**, every URL with its load status, contacts, currency evidence, a
disposition and a rationale.

| extract | records |
|---|---:|
| `02_211index` | 196 |
| `05_news` | 155 |
| `03_cmsm` | 143 |
| `01_municipal` | 111 |
| `06_snowball` | 66 |
| `04_provlocal` | 60 |

Dispositions across all six: **198 NEEDS-VERIFICATION · 198 DEPTH · 166 SHIP · 125 OUT-OF-SCOPE ·
33 ABSENCE · 8 PHONE · 4 ALREADY-SHIPPED.** Records overlap between extracts and with the CSV; no
cross-family dedup was attempted, and each extract says so.

**⚠ The single most useful number in this directory: 508 records are flagged `NO-ELIGIBILITY-PROSE`.**
That is the verification queue, and it is why none of this is shippable as-is. This project's
most-repeated trap is a programme whose *title* implies our population while its *eligibility*
excludes it — measured twice already, on a "Developmental Disabilities Employment Skills" programme
that required working without a support worker, and an "Independent Living" programme that required
a permanent physical disability. **A record without quoted eligibility prose is a lead, not a row.**
Read against 166 SHIP, the honest reading is that the sweep found a great deal and verified a
fraction of it.

**A note on how these arrived, because it is a method finding.** The extracts landed over several
hours, long after the agent that requested them had given up and been restarted — three times on
this run, delegated work outlived the agent waiting for it, and each later arrival was FULLER than
the earlier one it replaced (`01_municipal` 32 → 111; `02_211index` 164 → 196). Anything that
reports "my sub-agent returned nothing" should be re-checked on disk before it is believed.

**Not extracted:** `05_news`, `07_gapfill`, `08_critic`. Those three are predominantly
CORRECTIONS rather than new candidates, and the orchestrator mined them directly into
`00_orchestrator_corrections.md` and `notes/dossiers/toronto.md` §2.

## The critic's verdict

**Converged on breadth: 0 evidence-complete new shippable rows, against a ≤2 threshold.** What the
sweep still needed was the correction pass — one finder correction was itself wrong, one warning
was inverted, and two evidentiary claims needed re-labelling before any row could be written.

**One structural criticism in `08_critic.md` §3.1 is itself stale**: it says finder 07 "delivered a
4-line stub with zero candidates". 07 was still writing when the critic read it and its final file
is 30 KB, including the recovered DSO Toronto Region agency list. The rest of §3 stands.

---

## The two scope questions that were blocking whole clusters — ANSWERED from our own schema

The 211 extract flagged that two unresolved scope questions each gated a whole cluster of
candidates, and that no finder or verifier had ruled on either. Both are answerable from
`data/diagnoses.csv` rather than by judgment, which is the same discipline the six-test bar
applies to a programme's eligibility prose — read the model, don't guess at the label.

**1. Is SERIOUS MENTAL ILLNESS a disability hook for us? YES, with the functional-impairment
qualifier our own model already carries.** `dx_severe_mental_illness` is one of the 26 diagnoses,
defined as *"Psychiatric conditions reaching the level of substantial functional impairment in work
and self-care. Distinct from common mental health conditions in functional severity."* So the test
for this cluster — Habitat Services, Neighbours, LOFT, A-Way, Fresh Start, and four Broadview
streams — is **not "is mental health in scope"** but **"does this programme's own eligibility
require functional impairment at that level?"** Habitat and the Broadview streams quote it
(Broadview: a diagnosis from a medical practitioner or clinical psychologist, plus, for its
residential/SIL/respite/CEPE lines, *"over 18 and receiving ODSP"*). A general counselling or
wellness service does not, and stays out.
Note also `dx_abi` maps to BOTH `physical_disability` and `mental_health`, so the ABI supportive
housing in this cluster (PACE's Edwards Manor) is unambiguously in scope.

**2. Is CHRONIC or LIFE-THREATENING CHILDHOOD ILLNESS a disability hook? NO, not on its own —
and the nearest thing in our model says why.** There is no diagnosis for serious childhood illness;
the closest is `dx_mfdt_general`, and it is deliberately not a diagnosis at all but a *status* —
*"requires 24/7 care + dependence on medical technology (ventilator / tracheostomy / feeding tubes
/ continuous IV)… May overlay any other diagnosis."* That is the line: a child who is
medically-fragile or technology-dependent is in population; a child with a serious illness who is
not disabled by it is not. So the **Chai Lifeline cluster is OUT unless a specific programme's own
eligibility names disability or medical fragility** — the standing rule that a generic programme
with no disability hook is routing knowledge, not a row. ⚠ Flagged for the owner as a check rather
than closed silently: this excludes a real and well-run set of services, and it excludes them on
scope, not on quality.

