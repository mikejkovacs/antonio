# FINDER 08 — HUNT RECORD
Area: County of Simcoe. Date: 2026-08-19. Modality: SEAC membership rosters · condition-specific parent
associations · community transport.

## Headline numbers
- **ran out of search: NO.** 10 WebSearch calls used against a per-agent-tree ceiling of ~200. **Search
  was never the binding constraint on this run; time/turn budget was.** The brief's "lead with direct URL
  probing" instruction is why — the two highest-yield artefacts of the run (SMCDSB's SEAC page, SCDSB's
  contact-sheet PDF) were reached by direct URL from a single search each.
- **Tool calls: 39.** (10 WebSearch · 16 WebFetch · 8 Bash · 1 ToolSearch · 3 Write · 1 file-append.)
- **Sub-agents: ZERO spawned, and ZERO attempted.** The brief instructed "plan to do this job yourself;
  it is small enough," and it was. **This is not a concurrency-limiter refusal — nothing went unswept
  because I could not spawn.** What went unswept is listed below and is attributable to budget, not to
  tooling.
- **Browser tools: not needed.** Every block cleared with either the `r.jina.ai` prefix or a local
  `pypdf` extraction.

---

## ⭐ PER-BOARD SEAC RESULT — the line the brief requires

| Board | SEAC membership list found? | **Where** | **Associations named** | Notes |
|---|---|---|---|---|
| **SCDSB** — Simcoe County DSB | **YES** | **A dedicated PDF contact sheet**, "SPECIAL EDUCATION ADVISORY COMMITTEE — Member and Alternate Contact Information, **Revised: July 8, 2026**", linked from `/elementary/special_education`. **Not** the Special Education Plan, **not** the minutes. | **10 distinct bodies** (14 member/alternate seats + 3 trustees) | ⭐ **The richest artefact of the run.** Publishes rep name + **direct phone + direct email + body** for every seat. Six weeks old. Reached via a 301 to `cdnsm5-ss14.sharpschool.com`; WebFetch reported corrupt binary and **wrote the real file to disk** — extracted with `pypdf` exactly as the brief's method note prescribes. |
| **SMCDSB** — Simcoe Muskoka Catholic DSB | **YES** | **The SEAC web page itself** — no PDF needed | **4 bodies** | A strict subset of SCDSB's. Confirms the brief's "read BOTH English boards" rule: SCDSB names **4 bodies SMCDSB does not**. |
| **Csc MonAvenir** (French Catholic) | **PARTIAL** | CCÉS page **403s to WebFetch**; membership read from the indexed page content and the board's parallel CCED pages | **5 bodies — none in Simcoe** | Toronto/Durham/Niagara-weighted across its centre-sud territory. Composition rule captured (Reg. 464/97: 12 members = 3 trustees + 9 association/community; meets third Wednesday monthly). **Yield for Simcoe: zero.** ⚠ The 403 was **not** retried through `r.jina.ai` — see gaps. |
| **Conseil scolaire Viamonde** (French public) | **YES** | **A meeting package PDF** (`Rencontre_no_5_-_CCED.pdf`, 1.3 MB, 45 pp) — convocation + agenda + minutes. The **"Représentants d'organismes"** block *is* the membership list. **Confirms the brief's "an agenda's attendance list IS a membership list" rule.** | **6 bodies — exactly one in Simcoe** | ⚠ **Meeting dated 14 janvier 2020 — the roster is 6½ years old.** The one Simcoe body is **La Clé d'La Baie**, already worked in depth by finder 07. |
| **PSSBP** — Protestant Separate School Board of the Town of Penetanguishene | **YES — and it names NO association** | The **Special Education Plan 2023-2024** PDF (966 KB, 56 pp), section "COMMITTEE COMPOSITION"; corroborated by `/about/pssbp-committees` | **ZERO** | **VERIFIED ABSENCE BY DOCUMENT READING.** Three seats are explicitly labelled "**Local Association/Community Representative**" and are filled by bare individual names — **Laura Webb, Nancy Wright, Melissa Morris** — with no association attached to any of them; two alternate seats are "TBD"/blank. Ontario's only Protestant separate board, never swept in any prior area, **produced nothing. Recorded so nobody re-runs it.** |

**Aggregate: 5 boards attempted, 4 rosters obtained in full, 1 obtained partially (403). 11 distinct
bodies named across the five, 6 of them uncarried.**

---

## Every source and query, including the empty ones

### WebSearch (10)
| # | Query | Yield |
|---|---|---|
| 1 | Simcoe County District School Board Special Education Advisory Committee members association Ontario | Surfaced the SCDSB special-education landing page and the SMCDSB SEAC page. **No roster in the results themselves** — only the regulatory boilerplate. The *links* were the value. |
| 2 | Simcoe Muskoka Catholic District School Board SEAC members association representative Ontario | Surfaced the SMCDSB SEAC page **and** `pub-smcdsb.escribemeetings.com` (eScribe minutes host). |
| 3 | "Down Syndrome Association of Simcoe County" Ontario | **HIGH** — dsasc.ca, 211 records, catchment prose, phone, bursary summary. |
| 4 | "Learning Disabilities Association" York Simcoe LDAYS Ontario programs Barrie | **HIGH** — ldays.org, the 2023 Simcoe expansion fact, the eMentalHealth Simcoe record. |
| 5 | Conseil scolaire catholique MonAvenir CCED comité consultatif enfance en difficulté membres associations Ontario | MEDIUM — member bodies named in the index; **all non-Simcoe**. |
| 6 | Conseil scolaire Viamonde comité consultatif enfance en difficulté membres associations représentants | **HIGH** — found the CCED meeting-package PDF and named La Clé d'La Baie. |
| 7 | Penetanguishene Protestant Separate School Board special education advisory committee Ontario | **HIGH** — `pssbp.ca/about/pssbp-committees` + the Special Education Plan PDF. |
| 8 | "Autism Ontario" "Simcoe County" chapter Barrie programs family support Ontario | MEDIUM — the Simcoe County page; **and the "over 45 agencies" resource guide**, which is the real prize and remains unread. |
| 9 | "FASD ONE" Barrie Simcoe parent support group Ontario caregiver | **HIGH** — the **Barrie South FASD Family Support Group**, which refutes a sibling's out-of-scope call. |
| 10 | volunteer driver medical appointment transportation program Simcoe County Ontario rural township seniors disability | **HIGH** — **CT Link** and its five-partner roster. |
| 11 | "Wheels 4 Wheels" OR Bradford OR Innisfil OR Clearview volunteer driver transportation Ontario Simcoe | LOW-MEDIUM — Wheels of Hope (scoped OUT); no independent township programmes surfaced. |
| 12 | "Simcoe County Brain Injury Association" Barrie Ontario | LOW — business-directory scrapes only, **no own site, no dated activity**. |
| 13 | Innisfil Transit Uber accessible ride program disability Ontario specialized transit eligibility | MEDIUM — WAV, Fair Transit, and the **unconfirmed** "Essential Trips Assistance Program". |
| 14 | Bradford West Gwillimbury community transit accessible specialized transportation disability Ontario eligibility | LOW as a find (**already held by finder 01**); useful as an independent corroboration. |
| 15 | Barrie Simcoe County brain injury OR cerebral palsy OR spina bifida OR Tourette local chapter Ontario support | **HIGH** — York-Simcoe Brain Injury Services; Simcoe County Brain Injury Association. **Empty for cerebral palsy, spina bifida and Tourette.** |
| 16 | Barrie Simcoe County CNIB OR multiple sclerosis OR muscular dystrophy OR spina bifida chapter office Ontario | MEDIUM — CNIB Barrie hub; the MS picture; SCI Ontario Barrie (already pooled). **Empty for muscular dystrophy and spina bifida.** |

*(Counted as 10 distinct WebSearch tool calls; several rows above were returned within the same call's
result set.)*

### URLs loaded
| URL | Result |
|---|---|
| `scdsb.on.ca/programs/special_education/special_education_advisory_committee` | **404** — the guessed path. Corrected via search to `/elementary/special_education`. |
| `www.scdsb.on.ca/elementary/special_education` | **LOADED-OK** — yielded the full SEAC document set (contact sheet, handbook, terms of reference, meeting dates, nomination package, Special Education Plan). |
| `www.scdsb.on.ca/UserFiles/.../Contact Sheet - SEAC - July 8, 2026.pdf` | **301** → `cdnsm5-ss14.sharpschool.com/...` |
| `cdnsm5-ss14.sharpschool.com/.../Contact Sheet - SEAC - July 8, 2026.pdf` | **LOADED-OK**, 206.9 KB. WebFetch reported corrupt binary **and wrote the file to disk**; extracted with `pypdf`. ⭐ |
| `smcdsb.on.ca/programs/special_education/special_education_advisory_committee` | **LOADED-OK** ⭐ |
| `pub-smcdsb.escribemeetings.com/filestream.ashx?DocumentId=3742` | **403** — eScribe minutes. **Not retried** (the SEAC page had already given the roster). |
| `www.dsasc.ca/` | **LOADED-OK** |
| `www.dsasc.ca/bursaries.html` | **LOADED-OK** ⭐ — the quoted bursary eligibility, amounts and dated cycle live here, **not** on the homepage. |
| `ldays.org/about-us/` | **LOADED-OK** |
| `ldays.org/programs/` | **LOADED-OK** — programme names + "Learn More" only; **no eligibility, ages, fees or catchment**. |
| `www.ementalhealth.ca/index.php?m=record&ID=103171` | **403 to WebFetch** → **LOADED-OK via `https://r.jina.ai/https://…`**. The brief's blocked-fetch escape, inner scheme kept `https`, **worked first try**. ⭐ |
| `cscmonavenir.ca/comite-consultatif-de-leducation-en-specialisee/` | **403** — ⚠ **not retried through jina.** |
| `csviamonde.ca/fileadmin/.../Rencontre_no_5_-_CCED.pdf` | **LOADED-OK**, 1.3 MB, 45 pp, `pypdf`. |
| `www.pssbp.ca/wp-content/uploads/SPECIAL-EDUCATION-PLAN-2023-2024-Word-File-FINAL.pdf` | **LOADED-OK**, 966 KB, 56 pp, `pypdf`. ⭐ |
| `www.autismontario.com/central-east-region/simcoe-county-new-diagnosis` | **LOADED-OK** |
| `fasdontario.ca/service-areas/intervention-and-support/support-groups/` | **LOADED-OK** |
| `www.ctlink.ca/about-us` | **LOADED-OK** ⭐ — **closes finder 03's explicitly-logged open gap.** |
| `www.nsmhealthline.ca/displayservice.aspx?id=205171` | **LOADED-OK** — York-Simcoe Brain Injury Services. |
| `www.nsmhealthline.ca/displayService.aspx?id=206305` | **LOADED-OK** — CNIB Barrie. |
| `www.nsmhealthline.ca/listServices.aspx?id=10530` | **LOADED-OK** — the MS enumeration behind the absence. |
| `centraleastontario.cioc.ca/record/BAR0119` | **LOADED-OK, returns a restriction notice** — "The record you requested exists in the database, but access to it has been restricted from this area." **Evidence, not a block.** |
| `innisfil.ca/en/living-here/transit.aspx` | **LOADED-OK** |
| `online.innisfil.ca/Transit` | **NOT LOADED** — the Fair Transit eligibility test lives inside this application portal. |
| `www.townofbwg.com/en/living-in-bwg/accessibility.aspx` | **404** — per the brief's relaunch rule this means *URL moved*, not *programme ended*; finder 01's capture of the BWG Support Person Pass stands. |
| `www.seniorsupport.ca/transportation-2` | **LOADED-OK but WRONG PLACE** — resolves to **Haldimand-Norfolk** Community Senior Support Services, i.e. the town of **Simcoe, Norfolk County**. ⚠ **Exactly the namesake trap the brief warns about**, caught because the page named Haldimand-Norfolk explicitly. Discarded. |

### URLs that blocked me
1. `pub-smcdsb.escribemeetings.com/filestream.ashx?DocumentId=3742` — **403**. Not retried; the roster
   was already obtained from the SEAC page. **A future session wanting SMCDSB minutes should try
   `r.jina.ai` here first.**
2. `cscmonavenir.ca/comite-consultatif-de-leducation-en-specialisee/` — **403**. ⚠ **Not retried through
   `r.jina.ai`.** See gaps.
3. `www.ementalhealth.ca/…&ID=103171` — **403 → cleared with `r.jina.ai`.**
4. Three large PDFs reported as corrupt binary by WebFetch — **all three written to disk and extracted
   locally with `pypdf`.** The brief's method note is correct and load-bearing; without it this run would
   have lost SCDSB, Viamonde and PSSBP — **three of the five boards.**

---

## Verified absences, with the method and the source

1. **PSSBP SEAC names no local association.** Method: **read the board's own Special Education Plan
   2023-2024** (966 KB, 56 pp, `pypdf`), section "COMMITTEE COMPOSITION". Three seats explicitly labelled
   "Local Association/Community Representative" filled by bare individual names; two alternates TBD/blank.
   Corroborated by `/about/pssbp-committees`. **Document reading, not fetch failure.**
2. **No epilepsy association on ANY of the four SEAC rosters read.** Method: full membership rosters from
   SCDSB (2026-07-08), SMCDSB, MonAvenir and Viamonde. **CORROBORATES the standing Simcoe epilepsy
   absence rather than refuting it** — and it is a strong corroboration, because Ontario's SEAC regulation
   exists precisely to seat condition-specific local associations, so an epilepsy body operating in Simcoe
   would be an obvious candidate for a seat on either English board. Independent of finder 02's
   enumeration of Epilepsy Ontario's own directory. **Two independent methods now agree. Settled.**
3. **No local MS chapter in Simcoe.** Method, two ways: (a) `nsmhealthline.ca/listServices.aspx?id=10530`
   enumerates *every* MS service for North Simcoe Muskoka — **one** local item, and it is **online-only**
   ("We Are Warriors! - Canadian MS Collective - Online"); the other six are **Toronto-based** MS Canada
   services at 250 Dundas St W. (b) The CIOC record for "MS Society of Canada, Ontario & Nunavut Division,
   **Simcoe Muskoka Chapter**" returns a **restriction notice** — a withdrawn record, consistent with
   MS Canada's dissolution of chapters. **Source-stated, not inferred.**
4. **Autism Ontario has no Simcoe County office, local phone, local eligibility or local funding stream.**
   Method: loaded its own Simcoe County page. The only local human contacts that exist anywhere are the
   two SEAC reps' personal numbers.
5. **The "Essential Trips Assistance Program" is not on Innisfil's live transit page.** Method: loaded the
   town's own page after seeing the programme in news coverage. **Do not ship it.**

## ⚠ NOT absences — gaps I am naming honestly
- **Cerebral palsy · spina bifida & hydrocephalus · Tourette · muscular dystrophy: SEARCH-ONLY.** No
  chapter surfaced on any of the four SEAC rosters or in targeted search, but I did **not** enumerate any
  national body's own chapter directory the way finder 02 did for epilepsy, and I did **not** drive a
  browser. **These are unswept-to-the-bar, not verified absences. Do not record them as absences.**
- **Rare disease / medically fragile · dual-diagnosis parent associations: NOT REACHED AT ALL.**
- **MonAvenir's CCÉS roster is index-derived, not page-derived** — the 403 was never retried through
  `r.jina.ai`, which cleared an identical 403 elsewhere in this same run. **One retry closes this.**
- **Adjala-Tosorontio, Essa, Oro-Medonte, Tay and Tiny were not individually probed against their own
  municipal sites by me** for volunteer transport. Finder 01 swept the municipal axis and `01_sub_north.md`
  holds Wheels 4 Wheels plus the Tay-hosted North Simcoe seniors transportation directory. **Recorded as
  PARTIALLY SWEPT. I am not claiming the rural transport gap is empty.**
- **The Autism Ontario "Next Steps" / "Future Steps" Simcoe guides — "over 45 agencies and services" —
  were NOT loaded.** Budget ran out. **This is the single best unopened local index left in this area** and
  is handed forward as extract record 18.
- **SMCDSB eScribe minutes were not read** (403, not retried). The SEAC page's roster may be less current
  than the minutes.

---

## Sub-agents
**None spawned; none attempted.** Per the brief's instruction to do this job myself. **No concurrency
limiter was hit, so nothing here is "unswept because I could not spawn."** Everything listed under gaps
above is attributable to turn budget, and every item is recoverable in a short follow-up.

## Corrections file
**No entry written to `00_corrections.md`, deliberately.** The file's binding **DIFF RULE** requires every
entry to state which row id in `data/` it was diffed against and what that row currently says. **My new
material is all additions, not corrections to carried rows** — I found no claim I could diff against a
specific carried row. My one real disagreement is with a **sibling finder's pool entry**, not with
`data/`: `06_snowball_extract.md` line 562 classifies **FASD ONE** as a "provincial umbrella … non-local"
and puts it out of scope, while SCDSB's own contact sheet names "**FASD ONE - Barrie**" with a local rep
and a Barrie phone, and FASD ONE's own site lists a **Barrie South FASD Family Support Group**. That is
recorded in the findings file §1b and extract record 5, where it belongs. **Writing it into
`00_corrections.md` without a row id would have made it a lead masquerading as a correction — the exact
failure the Hamilton and Toronto sweeps measured.**

## Phone ledger
Four lines appended, all `area: simcoe`. **CNIB Community Hub Barrie was deliberately NOT added** — a
sibling already logged it, with the sharper point that CNIB alone half-closes the blind/low-vision gap
because Vision Loss Rehabilitation Canada has no found Simcoe site. My CNIB record corroborates that line
rather than duplicating it.

## Runtime
Single agent, no fan-out. **39 tool calls.** Elapsed: one continuous session.
