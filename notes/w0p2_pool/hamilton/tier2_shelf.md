# Hamilton — tier-2 shelf

**verified 2026-08-20; re-verify currency before authoring.**

Everything on this page was verified live to the six-test bar on 2026-08-20 and is **field-ready**
— it is deferred for **slice budget**, not for doubt. The owner's tiering ruling (decision "A",
2026-08-20) caps Hamilton's served slice at **72,000 real tokens**; it stood at 29,523 before this
batch and the tier-1 build takes it to **68,868** (calibrated estimate; `validate_data.py` reports
it on every commit). Tier 1 took, in the priority order the ruling set:

1. **every CORRECTION-EDIT and DEPTH-EDIT** — 23 rows edited (12 programmes, 11 resources)
2. **rows that close a coverage-grid cell or back a §G disposition line**
3. **unique-category rows** — the first of their kind anywhere in Layer 1
4. **money rows**, highest published dollar value first
5. **the three prerequisite provider rows**, which rode with their dependent programme rows

The spec is `notes/w0p2_pool/hamilton/verify_hamilton_build.md`. Every item below names its
candidate id, so its full six-test table and field-ready facts are one search away.

---

## Counts

| priority class | shelved | note |
|---|---:|---|
| 1 — corrections and depth edits | **0** | all 23 shipped; the class is empty by design |
| 2 — closes a grid cell or backs a §G line | **0** | all 28 Hamilton §G lines are row-backed and shipped |
| 3 — unique category (first of its kind in Layer 1) | **2** | ADP communication-aids authoriser · francophone health |
| 4 — money rows and other verified programme rows | **43** | the bulk of the shelf |
| 5 — prerequisite providers | **0** | all three shipped |
| **total programme + resource rows shelved** | **45** | |
| second DEPTH-EDITs deferred with their rows | **3** | `loc_rjchc` ADP registrations · `loc_dsohnr` (H136) · `prog_halton_housing_related_supports` |
| REJECTs (not shelved — they do not become rows) | 8 | recorded in the spec, listed at the end for completeness |
| PHONE (10 verdicts + 4 register items) | 14 | §P and the per-item entries; **held out per the brief** |
| BACKLOG (§L declared) | 37 | **held out per the brief** |

Two rows were authored, measured, and **pulled back to this shelf when the slice came in over
budget** — they are the last two lines of the priority-4 table below and are marked ⬅ **authored,
pulled for budget**. Their prose exists in this session's history; re-authoring is cheap.

---

## Priority 3 — unique categories still uncovered

| id | item | verdict | why it is worth taking first off this shelf |
|---|---|---|---|
| `H101` | **Technology Access Clinic (RJCHC)** — the ADP **augmentative and alternative communication** authoriser | `BUILD-PROGRAM` | AAC was a named gap axis and this is Hamilton's door. Serves the Greater Hamilton Area, Brant and Haldimand-Norfolk, **plus adults in Burlington** (an asymmetry — Burlington is adults-only). Eligibility, verbatim: "provides augmentative and alternative communication (AAC) services for children and adults whose speech does not meet their face-to-face communication needs. TAC also serves children and adults whose handwriting does not meet their written communication needs **due to a physical disability**." RJCHC, 325 Wellington St N Level 2 · **905-521-2100 ext. 77833** · fax 905-521-4964 · tacinfo@hhsc.ca · Mon–Fri 07:30–17:30. The spec records a **money trap stated twice on the page** and a **hard pediatric face-to-face gate**, plus a fact the pool missed that changes the answer a family gets — take the entry whole, not the summary. |
| `H131` `H234` | **Centre de santé communautaire Hamilton/Niagara** — Hamilton site, incl. **Services d'ergothérapie** (francophone OT) | `BUILD-RESOURCE` + `BUILD-PROGRAM` | Layer 1 carries **zero francophone health bodies** and zero Community Health Centres in any area (the CHC hole is opened, not closed, by `loc_hamilton_urban_core_chc`). H235 (CSCHN youth mental health) is **PHONE** and stays out. |

---

## Priority 4 — verified rows deferred for budget

### The hospital layer (Ron Joyce Children's Health Centre / HHS)

The `childrens_treatment_centre` §G line names these explicitly so they are not re-derived.

| id | item | verdict |
|---|---|---|
| `H102` | Children's Developmental Rehabilitation Program (RJCHC) | `BUILD-PROGRAM` |
| `H103` | Infant-Parent Program (RJCHC) — Hamilton's Infant and Child Development Program | `BUILD-PROGRAM` |
| `H123` | HHS Audiology Clinic (RJCHC) — IHP regional diagnostic centre | `BUILD-PROGRAM` |
| `H122` | Adult Complex Wheelchair and Seating Clinic — ADP mobility authoriser (carries two facts a family will not otherwise be told, both verbatim in the spec) | `BUILD-PROGRAM` |
| `H124` | HHS Corp — the **four ADP device-category registrations** | `DEPTH-EDIT loc_rjchc` (a second one, after the routing-rule edit that shipped) ⚠ **the spec attaches a do-not to this one — read it before authoring** |
| `H125` | St. Joseph's Healthcare Hearing Aid Clinic — ADP hearing authoriser | `BUILD-PROGRAM` |
| `H239` | McMaster Children's Hospital — Child & Youth Mental Health **Outpatient** Clinic | `BUILD-PROGRAM` ⚠ **TWO SITES, not one** — the pool had only RJCHC — plus a correction to the pool's contact block and a Hamilton-vs-regional service split quoted verbatim |
| `H240` | McMaster Children's Hospital — Child & Youth Mental Health **Day Treatment** | `BUILD-PROGRAM` (two facts a caregiver needs and cannot get elsewhere) |

### ASCY's other two provincial programmes

`loc_ascy` shipped; `prog_early_words` shipped. These two did not.

| id | item | verdict | note |
|---|---|---|---|
| — | **Blind-Low Vision Early Intervention Program** (ASCY) | `BUILD-PROGRAM` | 26 Arrowsmith Road Unit 1, 905-385-7927 ext. 221. Catchment **Hamilton, Niagara, Brant, Haldimand-Norfolk** — *not* Hamilton-only. Ministry leg: `ontario.ca/page/blind-low-vision-early-intervention-program`, **Updated 2025-10-15** |
| — | **Central South Infant Hearing Program** (ASCY) | `BUILD-PROGRAM` | Same site and phone. Its **own programme page carries the catchment** (unlike BLV): "serves the Brant, Haldimand-Norfolk, Hamilton and Niagara communities." Ministry leg **Updated 2026-07-13** |

⚠ **The catchment rule from `H095` binds both**: store BLV's catchment from `ascy.ca`'s About block,
IHP's from its own programme page, and never give all three ASCY programmes one service area.

### Community Living Hamilton's programme layer

The `developmental_services_agency` §G line names these so they are not re-derived. `H208`'s
mechanic is the highest-value single fact in the group.

| id | item | verdict |
|---|---|---|
| `H208` | Children's Inclusion Services / Special Needs Resourcing — **the CMSM's contract holder**. THE MECHANIC CORRECTS A NEAR-UNIVERSAL PARENTAL ASSUMPTION: it assigns an **inclusion facilitator to the whole classroom, not a 1:1 aide** | `DEPTH-EDIT` ⚠ the spec flags **one thing the register asserts that the page does not** |
| `H204` | Passport & SSAH Fund Management (CLH, 905-528-0281) | `BUILD-PROGRAM` |
| `H207` | Adult Respite + Child & Youth Respite, Charlton site — **one row, two streams** | `BUILD-PROGRAM` |
| `H205` | In The Know & On The Go | `BUILD-PROGRAM` |
| `H206` | Dragonfly Adventures | `BUILD-PROGRAM` |
| `H209` | Employment Access Program + Transitional Employment Program | `BUILD-PROGRAM` |

### Respite, day programmes and providers

| id | item | verdict | note |
|---|---|---|---|
| `H270` | Lynwood Charlton Centre — **Forest Avenue Program**: youth **dual-diagnosis out-of-home respite** | `BUILD-PROGRAM` | named in the `respite_provider` §G line |
| `H280` | Extend-A-Family — **Buddy / 1:1 Buddy / Virtual Buddy** (one row) **+ the Host Family Program** | `BUILD-PROGRAM` | the `CORRECTION-EDIT` half **shipped**; the rows did not. Free; Buddy is 6–8 hours a month, Host Family a minimum of 8 hours a month for at least a year |
| `H148` | Mishka Social Services — Twilight Connections Respite Program | `BUILD-PROGRAM` | |
| `H139` | **S.A.I.L. Special Needs Services** — settles the `respite_provider` cell's provider question | `BUILD-RESOURCE` | ⚠ **four things moved against the register**; funded-vs-private status must be flagged, and there is a PHONE rider |
| `H147` | respiteservices.com / supportyourway.ca — the platform is dead, Hamilton's door is not | `DEPTH-EDIT loc_rygiel_supports` | **SHIPPED** — listed here only so nobody re-opens it |
| `H132` | Above and Beyond Adult Day Program | `BUILD-PROGRAM` | |
| `H133` | Adults in Motion — Hamilton | `BUILD-PROGRAM` | |
| `H137` | Dundas Learning Centre and Civitan Place | `BUILD-PROGRAM` | |
| `H154` | Kemp Care Network — Adult Day Wellness Program | `BUILD-PROGRAM` | population fit ruled on explicitly in the spec; its own page says clients arrange their own transport, which chains to `prog_von_hamilton_transportation` |
| `H135` | Bloom Adult Day Program | **BACKLOG** — a named missing condition, not a budget deferral | |
| `H136` | CHOICES Association Inc. | `BUILD-RESOURCE` | ⚠ **the bigger find rides with it: a second `DEPTH-EDIT loc_dsohnr`** |
| `H138` | Unique Optimism Outdoor and Community Support Services | `BUILD-PROGRAM` | first-party prices, all read 2026-08-20 |
| `H146b` | AbleLiving — **Bethany Residence** detail | `DEPTH-EDIT prog_halton_housing_related_supports` | a **Halton** row; four facts the Halton row does not carry. Hand to Halton rather than authoring it here |
| `H274` | Salvation Army Lawson Ministries — **D.A.R.E.** | `BUILD-PROGRAM` + `DEPTH-EDIT loc_lawson_ministries` | |
| `H281` | L'Arche Hamilton — Creative Hands Art Studio | `DEPTH-EDIT loc_larche_hamilton` | **SHIPPED** — listed so nobody re-opens it |
| `H236` | Banyan — APSW Toolkits | `DEPTH-EDIT loc_banyan` | **SHIPPED inside the Grocer-Ease depth edit** |
| `H233` | Graceful Abilities Day Program — Grace Anglican Church, Waterdown | `BUILD-PROGRAM` | |
| `H200` | Beth Tikvah Foundation of Hamilton | `BUILD-RESOURCE` | one of Hamilton's **three Passport/SSAH fund managers**; the `passport_agency` §G line names all three and the fee comparison exists nowhere |

### Supportive housing, employment, brain injury

| id | item | verdict | note |
|---|---|---|---|
| `H038` | **Indwell Community Homes — Hamilton** | `BUILD-RESOURCE` | ⚠ **145 units turn on the Access to Housing household-type question**, which is the top-ranked phone rider in the whole batch |
| `H265` | Good Shepherd Non-Profit Homes (Hamilton) | `BUILD-RESOURCE` | three facts the register does not have, all from the July 2025 application form |
| `H162` | Head Injury Rehabilitation Ontario (HIRO) | `BUILD-RESOURCE`, three services | the sweep's three HTTP 500s were **transient and are resolved** — all five URLs 200 on 2026-08-20. Own-site catchment is **much wider** than the Red Book's and that is the correction |
| `H189` | Empowering Abilities Program — The Career Foundation (Hamilton) | `BUILD-PROGRAM` | |
| `H190` | Goodwill Pathways to Employment — Goodwill Industries, Ontario Great Lakes | `BUILD-PROGRAM` | catchment settled first-party |
| `H191` | Hamilton and District Injured Workers' Group | `BUILD-PROGRAM` | ⚠ **WSIB figures are a do-not-ship hold** — the row may exist, the figures may not |

### Mental health

| id | item | verdict | note |
|---|---|---|---|
| `H118` | **Ontario Structured Psychotherapy (OSP) West** | `BUILD-PROGRAM` | ⚠ the spec carries an **EXCLUSION LIST the pool did not have, and it is decision-changing** — plus the inclusion list verbatim |
| `H119` | **COAST** — Crisis Outreach and Support Team | `BUILD-PROGRAM` | ⚠ **a caveat must travel with the row**, still on the page verbatim. Halton's equivalent is already a golden-suite scenario; expect the same phone-line-vs-mobile-team distinction |
| `H120` | Homes for Special Care, via St. Joe's SCIS | `BUILD-PROGRAM` | ⚠ **three things the build must handle** |
| `H163` | IntAc — Intensive Case Management Access Coordination | `BUILD-PROGRAM` | |
| `H164` | **CMHA Hamilton — branch + six programmes** | `BUILD-RESOURCE` + row-vs-depth recommendation per programme, with quoted eligibility for each | the spec's own recommendation should be followed rather than re-derived |
| `H165` | Hamilton Program for Schizophrenia | `BUILD-PROGRAM` | currency graded honestly in the spec |
| `H167` | Barrett Centre for Crisis Support Services (Good Shepherd) | `BUILD-PROGRAM` | |
| `H169` | Hamilton Peer Support Chapter — Parents for Children's Mental Health | `BUILD-PROGRAM` | caregiver-facing |
| `H170` | Rainbow's End Community Development Corporation | `BUILD-PROGRAM` | |
| `H210` | Autism Ontario — Hamilton | `BUILD-PROGRAM` | |

### Sensory, deaf-serving, conditions, adapted recreation, community transport, Indigenous services

| id | item | verdict |
|---|---|---|
| `H155` | CNIB Deafblind Community Services — Intervenor Services (Hamilton) | `BUILD-PROGRAM` |
| `H156` + `H130` | Vision Loss Rehabilitation Canada — Hamilton (**relocated, and BY APPOINTMENT ONLY**) | `BUILD-PROGRAM` + `DEPTH-EDIT` folded in |
| `H157` | CNIB Card | `BUILD-PROGRAM` |
| `H158` | Canadian Hard of Hearing Association — Hamilton Branch | `BUILD-RESOURCE` |
| `H159` | Mohawk College — Deaf Empowerment Program | `BUILD-PROGRAM` |
| `H127` | Canadian Hearing Services — Hamilton | `BUILD-PROGRAM` |
| `H161` | Hamilton Brain Injury Association | `BUILD-RESOURCE` |
| `H177` `H178` `H176` | Down Syndrome Association of Hamilton · O.W.L.S. and Owlets · Club GAIN Dances | `BUILD-RESOURCE` + 2 × `BUILD-PROGRAM` |
| `H171` `H174` `H175` `H179` `H180` `H181` `H184` | Challenger Sports · TEAD Therapeutic Riding · Saltfleet Stoney Creek Soccer All Abilities · MacWheelers (McMaster PACE) · Royal Hamilton Yacht Club Able Sail · S.W.A.M. Hamilton · Tetra Society Hamilton/Halton | `BUILD-PROGRAM` ×7 |
| `H185` | Cancer Assistance Program — **Home Health Equipment Loans** | `BUILD-PROGRAM` — population ruling made in the spec; the own-site load materially upgraded the row |
| `H192` `H193` `H195` | Ancaster Assisted Volunteer Driving · Dundas Assisted Transportation · Glanbrook Volunteer-Assisted Transportation | `BUILD-PROGRAM` ×3 ⚠ **Glanbrook carries two corrections**: the fee is a published flat rate, not zone pricing, and the notice period is longer than the register says |
| `H197` | Hamilton Regional Indian Centre — **FASD and Nutrition Program** | ⚠ **DO NOT AUTHOR AS PUBLISHED.** The spec's §A verification found **no FASD programme on hric.ca at all** — "FASD" and "fetal alcohol" appear nowhere. What exists is the **Canada Prenatal Nutrition Program**. §D's `BUILD-PROGRAM` and §A's correction disagree; **§A's own-site grep governs** and this must be reconciled before anything ships |
| `H198` | HRIC — Indigenous Community Mental Health Program | `REJECT` as its own row in §D; **confirmed on the own site but with no eligibility gate and no age** — carried as depth inside `loc_hric`, which shipped |
| `H199` | De dwa da dehs nye>s Aboriginal Health Centre — Healthy Living Department | `BUILD-PROGRAM` (⚠ also a **CHC**, so it belongs with the census pass) |
| `H275` | De dwa da dehs nye>s — **Wheels for Seniors** (medical transportation) | `BUILD-PROGRAM` |
| `E1` | Spinal Cord Injury Ontario — Hamilton and Region | `BUILD-RESOURCE` — **SHIPPED** as `loc_sciontario_hamilton`; listed so nobody re-opens it |

### ⬅ Authored, then pulled for budget

Both were written to field-ready depth in this session and removed when the slice measured over the
72,000 cap. Re-authoring is cheap; the prose is recoverable from this session.

| id | item | verdict | why these two were the ones to cut |
|---|---|---|---|
| `E4` | **Arthritis Society Canada — AREP Hamilton** | `BUILD-PROGRAM`, medium | the weakest evidence in the tier-1 set: **no first-party page exists** (`arthritis.ca/support-education/find-support` **404s**), **no published Hamilton street address**, and the directory's `Eligibility` field is **GARBLED** — it contains the French translation of the *Application* field, mis-mapped. Free to anyone with a valid OHIP card; children and adults; self-referral, 1-800-321-1433 ext 3307. ⚠ **never machine-extract that Eligibility field** |
| `H257` `H258` | **Ancaster Community Services — Meals on Wheels + Frozen Meals** (one row) | `BUILD-PROGRAM` + `DEPTH-EDIT` folded in | the third of three meals rows. `prog_von_hamilton_meals_on_wheels` and `prog_glanbrook_cs_meals` already answer "meals delivered in Hamilton", and Glanbrook carries the unique **LICO fee subsidy**. Ancaster's hot line is $8.75/meal — not a high-dollar money row — and its **frozen page's own prose carries no disability clause** (that clause lives only in Red Book 2046). ⚠ **future-dated fact now in the past**: "Beginning the week of August 17, 2026, frozen meals will be ordered two week in advance" — that week has begun; write it in today's tense |

---

## Rejected in verification — these do **not** become rows

Recorded so a later pass does not re-derive them. Full reasoning is in the spec.

`H084` ACPD rename (true, verified, but a council-committee rename is not a Layer 1 row — it is a
runbook method note: query meeting type **227**, not **22**) · `H243` VON Meals duplicate (merged
into `H255`, which shipped) · `H244` Glanbrook Frozen Meals (merged into `H256`, which shipped) ·
`H253` adult acquired-communication thin spot (**CLOSED**, not absent — `prog_sam_aphasia` shipped)
· `H279` Heritage Green Seniors Apartments (out of population; **its by-product outranked it** and
shipped as the `prog_hamilton_access_to_housing` depth edit) · `H276` HART Hub **as a programme**
(homelessness/addictions, no disability hook — **the agency shipped instead** as
`loc_hamilton_urban_core_chc`) · `H225` Information Hamilton (dissolved 2019; **the domain is now a
gambling-affiliate site** — recorded in `loc_hpl_red_book`) · `H229` United Way merger (disk is
clean; the residual is a `notes/dossiers/halton.md` line the coordinator has repointed).

---

## Held out entirely, per the brief

- **PHONE — 4 register items (§P)**: `H080` Xperience Annex Youth Navigator · `H216` School
  Advocacy Hamilton (⚠ **do not store the URL until the body is confirmed live**) · the **new
  LIM-vintage question to the City** opened by §0 Dispute 1 (and flag their `$74.109` typo) ·
  `H224` Red Book export completeness (**this one decides whether an absence measured against the
  export counts as a verified absence at all**).
- **PHONE — 10 verdicts from this pass**: `H259` Dundas Community Services meals (the Red Book's
  disability clause is **not** on the operator's own, newer page) · `H262` St. Joseph's Home Care
  Home Maintenance (**age conflict on the same page**) · `H272` Stoney Creek Seniors Outreach (site
  untouched since 2016; **store the `http://` URL — `https://` fails TLS**) · `H111` Fedcap ·
  `H235` CSCHN Santé mentale enfance et jeunesse · `H173` Steel City Wheelers · `H194` Dundas
  Caregiver Support Group · `H196` Canadian Red Cross Hamilton Transportation · `E5`
  Hamilton-Wentworth Stroke Recovery (⚠ **`Fees: Membership fees` — not free**) · `E6` Parkinson
  Canada Hamilton Support Group (a directory stub: no local contact, no schedule).
  Plus §C's ranked riders, **the Access to Housing household-type question first**, because 145
  units of Indwell supportive housing turn on the answer.
- **BACKLOG — 37 declared candidates (§L)**, each with its URL and reason already in
  `hamilton_pool.csv`. The spec recommends two first off the queue: **`H115`** (Canada Disability
  Benefit outreach — the newest thing our whole population is trying to claim) and **`H203`** (the
  FASD diagnostic route at De dwa da dehs nye>s × MCH).
- **WSIB figures — do not ship in any form**, in any row, including `H191`.
- `H172` Hamilton and District Sledge Hockey — **BACKLOG**; its domain returns a **114-byte
  JS-redirect parking lander under a 200**, which is the response-size detector working.

---

## Two structural findings that outlive this shelf

1. **Community Health Centres are a category-wide hole.** `data/local_resources.csv` carried **zero
   CHCs, in any area**, before `loc_hamilton_urban_core_chc`. Compass Community Health (`H218`),
   CSCHN (`H131`) and De dwa da dehs nye>s (`H199`) are all Hamilton CHCs still unmodelled. This
   wants a **`layer1-census` pass, not one-off rows**.
2. **The coverage audit's silence is not evidence.** Running the detector against Hamilton exposed
   **three cells filled entirely by keyword false positives** and **two silent holes**, none of
   which the audit reports, because its k=4 threshold hides any cell filled in fewer than four
   covered areas. Every one is now recorded in `notes/coverage_grid_dispositions.csv`.
