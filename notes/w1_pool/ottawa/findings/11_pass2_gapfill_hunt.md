# Ottawa — pass 2 gap-fill, HUNT RECORD

**Model: Opus.** Fresh WebSearch budget (pass 1's index finder burned 200/200).

## Method
Register read first (`ottawa_pool.csv`, 396 rows). Named gap list worked item by item.

_(in progress — written early, re-saved as the sweep runs)_

## GAP 1 — the Community Funding Framework recipient list: **CLOSED**

**The pass-1 dead end, reproduced first.** `curl --compressed -A '<browser UA>'` on
`ottawa.ca/en/city-hall/funding-and-grants/community-funding/overview` returned **HTTP 200,
1,160 bytes** — a textbook blocked-200: an **Incapsula** interstitial (`Request unsuccessful.
Incapsula incident ID: 1022000051926900326-…`), not the page. `r.jina.ai` on the same URL
returned a 200 carrying a **404 page** ("we must have a broken link") — the pass-1 URL is stale;
the live path is under `/budget-finance-and-corporate-planning/funding/community-and-social-support-funding/`.
So the pass-1 "blocked" reading was TWO different failures stacked: a WAF and a dead URL.

**What the ArcGIS lead was, and was not.** I checked it and it is a dead end, on the record:
- `open.ottawa.ca/api/feed/dcat-us/1.1.json` — **LOADED-OK, 266,741 b, 685 datasets enumerated
  in full** (not grepped). **No grants/contributions/recipient dataset exists.** Verified absence,
  grain: the complete Open Ottawa DCAT-US catalogue as published 2026-08-21.
- `arcgis.com/sharing/rest/search` for Ottawa + community funding — 31 hits, **none** a funding
  dashboard (Long Term Care Homes, budget explorers, student StoryMaps).
- The CFF overview page itself, read **in a real browser**: `iframes: 0`, zero `arcgis` strings.

**What the JS-only widget actually is, and its REST endpoint.** `ottawa.ca`'s site search is a
Vue SPA at `search.ottawa.ca` that renders **320 characters of chrome** to a text extractor and
nothing else. Reading the browser network tab gave its underlying REST API:

```
https://search.ottawa.ca/svc/v1/Search?keywords=<terms>&sort=&language=en&start=0&number=10
```

**It answers plain `curl --compressed` with JSON** (`{"totalResults":345,"results":[…]}`) — the
WAF that Incapsula-blocks the HTML pages does not guard the search service. This is a free,
un-capped, budget-free enumeration surface for the whole of `ottawa.ca`, and it is the single
most reusable thing found this pass. **Recommend it be added to the runbook.**

**The chain to the recipient list**, each link loaded and quoted:
1. `svc/v1/Search?keywords=community funding recipients` → result description contains the literal
   string **"2022 Sustainability Fund Recipients [ 192 KB ]"**.
2. → `…/community-funding/sustainability-funding` (r.jina.ai, LOADED-OK 1,935 b) → two PDF links.
3. → `documents.ottawa.ca/sites/documents/files/2022 Sustainability Fund Results_0.pdf`
   (**LOADED-OK, 196,822 b, 8 pp, extracted with pypdf**) — **the name-and-amount table, all 95
   organisations, English pp.1–4 and French pp.5–8, TOTAL $25,817,751.**
4. → `documents.ottawa.ca/sites/documents/files/CF_Renewable 2021 Amount Funded_eng.pdf`
   (LOADED-OK, 80,116 b, 4 pp) — the 2021 renewable list.

**The aggregate report confirmed nameless, by reading it.** `cf_annual_report_2024_en_0.pdf`
(LOADED-OK, 2,301,763 b, 35 pp, extracted): the strings `recipient`, `appendix` and `annex`
appear **zero** times against an organisation list; `disabilit*` appears 4 times, all as a
priority-group label. It corroborates the **$34M / 140 organisations / six streams** headline and
that the Sustainability Fund alone is **84% of CFF dollars** — so the 95-name list below is the
load-bearing majority of the pile, not a fragment.

**Dedupe method.** All 95 names checked against the frozen register (name + rationale +
provenance fields) and against `data/local_resources.csv` + `data/programs.csv`. Substring
matching under-matched on abbreviations (register carries "Carlington CHC", PDF says "Carlington
Community Health Centre"), so hits were confirmed by hand against the id list.

### The CRC enumeration the recipient list led to (own-site leg over an enumerated set)

`svc/v1/Search` surfaced a page no pass-1 finder reached: **"Community resource centres and
social services — Partners and community organizations"**
(`ottawa.ca/en/recreation-and-parks/jobs-and-community-involvement/partners-and-community-organizations/community-resource-centres-and-social-services`,
**LOADED-OK in a browser**; `r.jina.ai` 429'd on per-IP rate limit at this point — a client
limit, not a host block). It is the City's own **22-organisation CRC table with phone numbers**,
i.e. the enumerated provider set the absence rules ask for. Against the frozen register:

| On the City's list | In the register? |
|---|---|
| Eastern Ottawa RC · Olde Forge · Orleans-Cumberland · Rideau-Rockcliffe · Western Ottawa · Vanier CSC · Shelter Movers | yes (O018 / O014 / O205 / O252 / O019 / O109 / — ) |
| **Nepean Rideau Osgoode CRC** 613-596-5626 | **NO** |
| **Lowertown CRC** 613-789-3930 | **NO** |
| **Barrhaven Family Resource Centre** 613-825-9385 x14 | **NO** |
| **Centre communautaire Franc-Ouest** 613-722-1819 | **NO** |
| **Parents for Diversity** 438-377-0328 | **NO** |
| **Childcare Providers Resource Network of Ottawa Carleton** 613-749-5211 x23 | **NO** |
| Cumberland CRC 613-830-4357 | same number as Orleans-Cumberland → one body, not two |
| Gloucester Centre for Community Resources 613-741-6025 | same number as EORC → EORC's other name |
| **Overbrook Forbes CRC 613-745-0073** | **= Rideau-Rockcliffe CRC's number — see the O199 correction below** |

### CORRECTION to O199 — Overbrook-Forbes CRC is not dead, it is absorbed

Both sides, as the rule requires:
- **What we carry (O199):** "Overbrook-Forbes CRC (ofcrc.org) — domain dead since ~2002-2003,
  squatted…"
- **What the source says:** the City's live partner table, read 2026-08-21, lists **"Overbrook
  Forbes Community Resource Centre — Office/Bureau — 613-745-0073"**, which is the **identical
  number** it lists for **Rideau-Rockcliffe CRC**.

The dead domain is real; the inference from it is not. This is the brief's "before recording a
dissolution, look for a live SUCCESSOR" case — the successor is Rideau-Rockcliffe CRC (O252),
same office line. A family googling Overbrook-Forbes should be routed to Rideau-Rockcliffe, which
is a materially different answer from "that organisation no longer exists".

## FLSA — VERDICT: **both finders were right, about different instruments. Neither supersedes the other.**

The contradiction dissolves once both are actually read. I read both **in a real browser** —
`curl --compressed` with a browser UA gets **19,557 bytes of JavaScript shell** from
`ontario.ca/fr/lois/…`, `/lois/…` and the `/v39` versioned form alike, so the pass-1 note that
"French e-Laws renders as static HTML" **did not reproduce for my client**; whoever read it read
it in a browser, and the difference was never French-vs-English.

**O. Reg. 272/25 DESIGNATION OF AREAS** — LOADED-OK.
> "CURRENT · Consolidation period: **January 1, 2026** – e-Laws currency date (August 18, 2026) ·
> **No amendments.**" · "**Designated areas 1.** The areas listed in the following Table are
> designated for the purposes of **clause 5 (1) (b) of the Act**" · TABLE item **2. City of
> Ottawa — All**.

**O. Reg. 398/93 DESIGNATION OF PUBLIC SERVICE AGENCIES** — LOADED-OK, 64,450 chars.
> "CURRENT · Consolidation period: **January 1, 2026** – e-Laws currency date (August 18, 2026) ·
> **Last amendment: 332/25.**" · "1. The following are designated as public service agencies for
> the purpose of the definition of '**government agency**' in section 1 of the Act".

**Both are CURRENT on the same consolidation date. There is no conflict to resolve** — they do
different jobs, and the pass-1 warning that "fully designated" and "designated for these
programmes" are different claims is exactly right:

- **272/25 answers:** *can a francophone family insist on French from a **provincial government
  office** in Ottawa?* → **Yes, anywhere in the city** ("All", no sub-area carve-out). That is
  s.5(1)(b) — the right to services from a government agency in a designated area.
- **398/93 answers:** *which **named third-party agencies** are themselves "government agencies"
  and so owe French service in their own right?* → the schedule, agency by agency, and **each is
  scoped to named ministries' programmes**, not to everything the agency does.

So the answer to a family is two-part and neither half substitutes for the other. **Register rows
O194 and O282 both stand; O028 (the LEAD asking which instrument names Ottawa's designated area)
is CLOSED — it is O. Reg. 272/25, Table item 2, "All".**

### But O282's ABSENCE is refuted, on the same read

- **What we carry (O282, disposition ABSENCE, confidence high):** "the complete set of Ottawa-area
  FLSA-designated agencies with a disability-programmatic hook is **exactly** L'Arche Ottawa,
  AISO, OCAPDD (scoped), OCTC/CHEO (unresolved), SCS, and Centre psychosocial/CAP."
- **What the source says**, O. Reg. 398/93 as read 2026-08-21, item **7**:
  > "**Andrew Fleck Child Care Services** in respect of the programs carried out on behalf of the
  > Ministry of Children and Youth Services."

**Andrew Fleck is the operator of CISS (O046)** — Ottawa's special-needs-resourcing delivery
agent — and of Partners in Parenting (O065/O286). It is a seventh designated agency with a
disability-programmatic hook and it is not in O282's "exactly" list. Also present and Ottawa-area:
item **23 Canadian Mothercraft of Ottawa-Carleton** (scoped to the Ontario Early Years Centre
programmes — directly relevant to the EarlyON gap), item **44 Centre des services communautaires
de Vanier**, item **20 CMHA Champlain East**, item **33 Centre de jour Séraphin-Marion d'Orléans**,
items **15 / 43** francophone child-care centres.

The consequence is concrete: a francophone Ottawa family can insist, **by statute**, on French
service from CISS's operator.

