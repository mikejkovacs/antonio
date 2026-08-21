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

## GAP 2 — OCAPDD read IN FULL: **CLOSED**, by enumerating the ID space

OCAPDD does not run WordPress. `wp-json` **404s**, `sitemap.xml` / `sitemap_index.xml` /
`sitemap-index.xml` all **404**. It is an older ASP-style CMS whose entire content lives at
`?ID=<n>&Language=ENG`. So the own-site leg here is an **enumeration of the ID space, not a
crawl** — the brief's "enumerate a register, never grep it", applied to a website.

**Method:** `curl --compressed` with a browser UA over **IDs 1–170**, 25 at a time. All 170
returned 200. Empty IDs return a **1,147-byte navigation-chrome-only body** — a fifth variant of
the blocked-200 worth naming: *the site's own empty-page template*. Diffing every body against a
known-empty one (ID 50) isolates real content: **50 content pages**, IDs 1–5, 14, 15, 17–21,
23–25, 31–33, 36, 38–41, 55, 56, 58–68, 70, 71, 73, 74, 78, 79, 83, 93, 104–107, 113, 115.
Saved to `ocapdd_all.txt`. That is the "read IN FULL" the gap asked for, and it is reproducible.

### CORRECTION to O169 — OCAPDD's contact is now FIRST-PARTY, and the 404s were guessed paths

- **What we carry (O169):** urls include "`https://www.ocapdd.on.ca/contact-us/` (404)" and
  "`https://www.ocapdd.on.ca/contact/` (404)"; contact recorded as "229 Colonnade Rd. S…
  613-569-8993 (**third-party aggregate listing, NOT first-party-confirmed — contact page
  404'd**)"; the site called "LOADED-OK but **thin — no address/phone on the page as fetched**".
- **What the source says:** `https://ocapdd.on.ca/?ID=5&Language=ENG` — LOADED-OK —
  > "Telephone **(613) 569-8993** · Fax (613) 569-9865 · Mail **229 Colonnade Road South Ottawa
  > ON K2E 7K3** · E-mail ocapdd@ocapdd.on.ca · **Charity Registration 107 806 010 RR 0001**"
  plus a **ten-person named director list with direct extensions and emails** (CEO David
  Ferguson x223; four Directors of Supports and Services; note Josée Poirier's address is
  `@open-hands.ca`, corroborating the OCAPDD/Open Hands dual identity).

The 404s were real but they were **WordPress-shaped guesses at a non-WordPress site**. Nothing
was missing; the path convention was. O169's contact can be upgraded to first-party and the
charity registration number is new.

### O348's justice gap is now a VERIFIED ABSENCE, not a gap

- **What we carry (O348):** "OCAPDD's own site not directly navigated for a justice/court/dual-
  diagnosis program page this pass — **a gap, not a confirmed absence**… Own-site leg NOT
  completed."
- **Now:** own-site leg completed. **GRAIN:** a justice, court-diversion, or dual-diagnosis
  programme published by OCAPDD on its own site. **METHOD:** full enumeration of ID 1–170, 50
  content pages diffed and read. **RESULT:** none exists. The complete supports-and-services set
  is Residential Services (31) · Community Support Services / SIL (32) · Recreational services
  (33) with four sites — Loeb (40), CTC (39), Silver Spring Studio (38), The Rec Hub (41) — plus
  Action! (60) · Homeshare / Lifeshare (36) · Employment Services (59) with EmployAbility, PODD
  (61) and Horticultural Plant Maintenance (62) · Passport/fee-for-service (66) · Silver Spring
  Farm (63). That is the whole of it.

### A trap this pass walked into and out of — the "Atlas of Resources in ID"

ID 73 is titled **"Atlas of Resources in ID"** and reads like an Ottawa intellectual-disability
resource directory. Two things went wrong and both are worth recording:
1. The anchor is **absent from the raw HTML my regex saw but present in the DOM** — the inverse
   of the measured "commented-out dead code" trap. The browser gave the path in one call:
   `/Content/Publications/Atlas of Resources in ID/Atlas of Resources in ID.pdf`. My guessed
   `/Content/…` path 404'd.
2. Downloaded (LOADED-OK, **5,861,552 b, 108 pp**, extracted with pypdf) it is
   **"Atlas: global resources for persons with intellectual disabilities: **2007**", © World
   Health Organization**, a global epidemiology report. **Not an Ottawa resource list, and 19
   years old.** Recorded so nobody spends the same hour. "A page that exists is not evidence."

## GAP 7 (part) — DSOER's disputed direct line: **RESOLVED. Do not ship 613-748-5899.**

Both sides, quoted:
- **The disputed source (as O153 records it):** champlainhealthline record for L'Arche Ottawa
  `displayservice.aspx?id=212436` — **LOADED-OK, 17,204 b** — "Application: **Call Developmental
  Services Ontario (DSO) at 613-748-5899 to apply**", page footer "**Updated September 24, 2025**".
- **The operator's own site:** `https://scsonline.ca/services/dsoer/` — **LOADED-OK, 19,901 b,
  plain curl, no block** — publishes "Email: **admin@dsoer.ca** · Telephone: **1-855-376-3737** ·
  TTY: Bell TTY Relay service · Fax: 1-855-858-3737", and for the operator "**Service
  Coordination Support/Soutien (SCS)**, 507 - 1400 boul. St. Laurent Blvd. Ottawa, ON, K1K 4H4 ·
  Main office phone number: **613-748-1788** · Fax: **613-748-1018** · admin@scsonline.ca".

**613-748-5899 appears nowhere on the operator's own site.** The 613-748 exchange *is* SCS's
(-1788 main, -1018 fax), which is why the number looks plausible — but it is published only by a
third-party directory, and a registry is STRONG for existence, **WEAK for currency**.

**Independent corroboration of the toll-free number from a third agency**, found while reading
OCAPDD: `ocapdd.on.ca/?ID=58` — "register with Developmental Services Ontario Eastern Ontario by
**calling 1-855-376-3737**".

**Ship 1-855-376-3737 (+ admin@dsoer.ca), with SCS main office 613-748-1788 as the operator
line. O153's PHONE disposition can be closed without phoning.** Note also: `dsontario.ca/regions/eastern`
and `dsontario.ca/find-your-dso/eastern-region` both **404** — pass-1 URL guesses, not blocks.

**Bonus, not in the register:** DSOER runs a **Housing Navigation** service — "Housing
Navigation in Ottawa · Need help finding local housing resources? Contact: admin@dsoer.ca ·
1-855-376-3737", with a brochure and a "Housing Navigation Video for adults with developmental
disabilities". `grep -i 'housing navigation'` → **0** in the register.

## GAP 8 — the "2022 threshold" LICO reference: **RESOLVED. The THRESHOLD is stale; the page's REFERENCE to it is CURRENT and accurate.**

Read in a browser (`ottawa.ca` is an Incapsula blocked-200 to curl). The eligibility text is in a
collapsed wizard step — `document.body.innerText` returns **1,098 chars** and contains no LICO
string at all, while `main.textContent` returns **4,205 chars** and contains **10** matches. A
finder reading only rendered text would have concluded the page says nothing about LICO.

Verbatim:
> "Financial eligibility is based on maximum asset levels and low-income cut-offs (LICOs) …
> **LICO is an income threshold set by the Government of Canada and changes yearly. Currently,
> the 2022 threshold is used to determine eligibility.**"

The sentence is **not stale prose left behind on a live page** — it is a correctly-tensed,
present-tense statement ("Currently") that the City is applying a **2022-vintage LICO in 2026**,
and it says in the preceding clause that LICO changes yearly. The page distinguishes the two
things itself.

**So the two candidate findings resolve as: threshold = stale (by ~4 years); reference = accurate.**
And the consequence points the *unhelpful* way for families: an unindexed 2022 income ceiling
admits **fewer** households in 2026 than the current LICO would. **Carry it as published — do not
"correct" the year.** O035's currency flag should be reclassified from a documentation defect to
a live policy fact. Same template wording appears on EHSS (O033), so the same reading applies there.

Asset table captured while I was in it (Table 1, maximum asset levels): applicant alone $5,000 →
$8,500 at 7 dependants; applicant + spouse $7,500 → $11,000.

## GAP 10 — spot-check of the four thin `10_axes_c` extractions

The register's own caveat was right about the *shape* of the thinness — of 19 `10_axes_c` rows,
**13 carry `urls: not stated`**, including six at `SHIP`. But the thinness is **missing
provenance, not fabricated content**. Two checks, opposite results:

**PASSED — O370 Canadian Guide Dogs for the Blind, Autism Service Dog Program.** All three
load-bearing quotes reproduce verbatim on the live page (`guidedogs.ca/autism-service-dogs/`,
**LOADED-OK 36,749 b, plain curl**): "Autism Service Dogs support children **aged 2 to 5 (at time
of application)** who are on the Autism Spectrum"; "as this is currently a pilot project, we are
**only accepting applicants from the greater Ottawa area** at this time"; "the Autism Service Dog
program waitlist is **now open**". The extraction is sound; it just needed its URL.

**FAILED — O394's absence is refuted from inside the register itself.**
- **What we carry (O394, `ABSENCE`, confidence high):** "**No local nonprofit door in Ottawa that
  helps a family complete a DTC (T2201) application** or open an RDSP", grain "a local agency in
  Ottawa that actively helps complete a DTC application… as distinct from an organisation that
  merely mentions these programs exist", method "an ENUMERATED seven-body provider set".
- **What the register ALSO carries (O197, same pass):** the **GAIN Program** at Vision Loss
  Rehabilitation Canada — free, ESDC-funded, DTC and CDB application help **including appeals**,
  and explicitly not vision-gated.
- **What I verified this pass:** `visionlossrehab.ca/en/disability-benefits-navigation`
  **LOADED-OK 14,374 b** — the GAIN page is live, and its FAQ carries the item "**I do not have
  vision loss; can I still access the GAIN Program?**". And
  `visionlossrehab.ca/en/locations` **LOADED-OK 10,535 b** — "**Ottawa · 1385 Bank St, Suite 315,
  Ottawa ON, K1H 8N4 · Telephone: 1-844-887-8572 · Fax: 613-563-1898 · Hours: Services by
  Appointment, Monday to Friday, 8:30 - 4:30**".

O394's seven-body enumerated set **did not include VLRC**. A physical Ottawa clinic, staffed by
appointment, doing exactly the thing the absence says nobody does. **O394 must be downgraded**;
at most it survives at a much narrower grain — "no Ottawa-*headquartered* nonprofit whose
*primary* purpose is DTC/RDSP completion". As published it would make Antonio tell an Ottawa
family that no local help exists for the DTC, which is false and is exactly the failure mode the
proactivity rule exists to prevent.

## The two RULINGS' outstanding conditions

### PPRC (O167) — condition **MET**. It is a genuinely contracted provider.
- **Independent source (test 1):** `eoworks.ca/about-us/service-providers/` — **LOADED-OK,
  62,150 b, plain curl** — lists "**Performance Plus Rehabilitative Care Inc. – Ottawa (Head
  Office)** · Ottawa · Address: **150 Elgin Street, Ottawa, Ontario K2P 1L4**". `eoworks.ca` is
  **WCG's** site (its own `wp-json` carries a "WCG Disability Inclusion Guide" page), and WCG is
  the **Employment Ontario Service System Manager for Ottawa** per register row O164 — so this is
  the *contracting body's own* provider list, not a directory.
- **First-party corroboration:** `pprc.ca` — **LOADED-OK, 22,889 b** — "**As an approved service
  provider for the Ministry of Labour, Immigration, Training and Skill Development (MLITSD),
  Integrated Employment Services Delivery (IESD)**, we've been helping clients in **Ottawa and
  the surrounding areas** with employment planning…"
- **The carried condition holds:** the employer-facing side is out of scope. `pprc.ca`'s page
  enumeration (25 pages via `wp-json`) shows a **WooCommerce shop** (`/shop/`, `/cart/`,
  `/checkout/`, `/my-account/`) selling Courses, and a "How We Help Employers" tree. Those are
  fee-based and OUT. The job-seeker side is the in-scope half.
- **05_news's exclusion argument is answered:** it said "no government contract comparable to
  Lifemark's Para Transpo assessor role was found tying it to a public program." One was found.

### ANCHOR (O186) — condition **MET, and the register is now out of date on both halves.**
- **Ward boundary — superseded.** *What we carry:* "Somerset and Kitchissippi wards as of this
  sweep". *What the source says*, `…/anchor/anchors-boundaries` **LOADED-OK in a browser**:
  ANCHOR's boundary is published in **streets, not wards** —
  > "North: Ottawa River, Beechwood Avenue/Hemlock Road · East: **St-Laurent Boulevard** ·
  > South: Carling Avenue, ON-417, Lees Avenue · West: Island Park Drive"
  with a live address-lookup map. Any ward-based answer is the wrong shape.
- **"Expanding east at end of Q2 2026" — IT HAPPENED.** Two dated first-party memos, both
  reached by same-origin `fetch` from inside the browser after `ottawa.ca` served curl an
  Incapsula blocked-200 (**1,053 b**) on `/en/node/3044001`:
  - **March 12, 2026** memo, Clara Freire, GM Community and Social Services: "In December 2025,
    City Council approved **$700,000** through the 2026 budget process to accelerate the
    expansion… **The expanded boundaries will go into effect at the end of Q2 2026** with a move
    eastward to St-Laurent Boulevard (East), Trans-Canada Hwy/ON-417 (South), Rideau Canal
    (West), and Beechwood Avenue (North). This will cover the areas of Byward Market, Lowertown,
    Sandy Hill, Lees Towers, Vanier, and Overbrook."
  - **June 15, 2026** memo — the one that settles it: "**June 15, 2026, ANCHOR will begin
    providing service eastward to include the Byward Market, Lowertown, Sandy Hill, Lees Towers,
    Vanier and Overbrook.** The ANCHOR boundaries now include: North: Ottawa River, Beechwood
    Avenue, and Hemlock Road · East: St-Laurent Boulevard · South: Carling Avenue, Trans-Canada
    Highway/ON-417, and Lees Avenue · West: Island Park Drive."
  The June memo's boundary **matches the live boundaries page exactly**, which is the
  corroboration that the change shipped rather than merely being announced.
- Register O186's warning "⚠ imminent but NOT confirmed complete as of 2026-08-21" is now
  **confirmed complete since 2026-06-15** — two months before the sweep, not after it.

## GAP 9 — CISS's age ceiling: **CLOSED as UNQUOTABLE.** The last untested page confirms it.

Sub-agent B downgraded the "0 to 12 years" ceiling after loading five pages on two domains
including a dedicated `/eligibility-criteria/` page, none of which states an age. It flagged one
page it could not open: the City's **"Applying for child care for a child with special needs"**,
recorded by pass 1 as **JS-only with no text**. I loaded it in the browser.

`document.body.innerText` = **1,967 chars**; `main.textContent` = **2,313 chars**. A regex for
every `N to M years` pattern returns **zero matches**. There is **no age anywhere on the page.**
What it does publish is the gate:
> "**Children's Inclusion Support Services can support a child in any licensed child care
> program.** Families can complete an application on the **Child Care Registry and Waitlist
> (CCRAW)**… Included in this application is a section about special needs."

**Verdict: "0 to 12 years of age" is not quotable from any first-party page, including the one
nobody had opened.** It came from a City search-index description. The operative eligibility gate
is **enrolment in a licensed child care program**, not an age number — and since licensed child
care in Ontario runs to age 12, the "0–12" figure is a *consequence* of the real gate, not the
gate itself. Carry the gate; drop the number, or mark it derived.

## Method note worth promoting to the runbook — `search.ottawa.ca/svc/v1/Search`

`ottawa.ca` is protected by **Incapsula**, which serves `curl` a **1,053–1,160-byte 200** carrying
an interstitial and an incident ID. `r.jina.ai` clears it but **rate-limits per IP** (a 429 with
`RateLimitTriggeredError`, which is a *client* limit and must not be logged as a host block). The
City's own site search is a **Vue SPA** rendering ~320 chars to any text extractor.

Its backing REST service answers plain `curl --compressed` with JSON and is not behind the WAF:
```
https://search.ottawa.ca/svc/v1/Search?keywords=<terms>&sort=&language=en&start=0&number=<n>
```
`{"totalResults":N,"results":[{title,url,displayUrl,description,date}]}`. `start`/`number`
paginate. Descriptions carry **PDF titles and sizes** that never appear in page text — that is how
"2022 Sustainability Fund Recipients [ 192 KB ]" surfaced. Three things this bought in one pass:
the CFF recipient PDFs, the City's 22-org CRC partner table, and the ANCHOR expansion memos.
**Zero WebSearch budget.** No cap was observed (`totalResults` 345 / 1,660 / 39 / 6 — no repeating
round number), but I did not push it hard enough to assert one.

The complementary trick for the pages themselves: **same-origin `fetch()` from inside the
browser**. A WAF that blocks the shell filters on client fingerprint, not path — `fetch()` from a
loaded `ottawa.ca` tab returns full HTML for URLs that Incapsula-block `curl`. Same pattern
cleared `nrocrc.org`'s Cloudflare on `wp-json`. **This is the brief's WordPress rule generalising
beyond WordPress.**

## Sub-agents — DECLARED

**Both named `opus` explicitly on the spawn.** Both were briefed to write files early, to avoid
the browser (I owned it), and not to commit.

### Sub-agent B — "snippet-only candidates + CISS" (gaps 6, 7-part, 9). COMPLETED and reported.
Asked: load-or-downgrade the six snippet-only rows (O287/O288/O289 ABA clinics, O018/O300 EORC,
O301 JFS Kosher MOW, O294 Tourette Ottawa Connection), plus O013 Glebe Centre, O205
Orléans-Cumberland CRC, and O046's CISS age ceiling. Returned **~40 tool calls, 2 of 35
WebSearch, no sub-agents, no browser, nothing committed, did not run out of search.** Files on
disk and verified: `_subagent_p2_snippets.md` (62,050 b) + `_subagent_p2_snippets_hunt.md`
(24,427 b). Headline results, in its words: all three ABA clinics **resolved and promoted** via
the Ontario **OAP Provider List at `oapproviderlist.ca`** (AccessOAP's own `/service-provider-list`
404s) — which it establishes **indexes clinicians, not organisations, and is voluntary to join**,
so "is this clinic OAP-registered?" has no answer and absence there is non-evidence; O289's age
band **corrected 2–18 → "children aged 2-7"** from the practitioner's own registry words; O287's
domain found (`mcbehaviourservices.com`, no "al"); **EORC resolved** — the register's
`portfolio-items` URL now **301s**, and current eligibility repeated verbatim on every child page
is "**Seniors (60+) and adults with a physical disability**" with **no age gate on the disability
limb**, so a 40-year-old qualifies and "55+" appears nowhere; **O205 refutes pass 1's hypothesis** —
Orléans-Cumberland does **not** run the CSS bundle, it refers to EORC, removing a would-be
duplicate row; **Glebe Centre resolved** at `/programs/community-support-services/` (pass 1
guessed the path; `r.jina.ai` cleared the Cloudflare interstitial) and the gate is **physical**
disability with a **privately-paid broker/matching** model, not a subsidy; **Tourette: two
different bodies** — Tourette Canada has **no** Ottawa chapter (36-page `wp-json` enumeration,
Wayback CDX dates `chapters.php` 200→404 between 2009 and 2011) and Tourette Ottawa Connection is
the live successor, ⚠ **its published phone (613) 555-0123 is a reserved fictional number — do
not ship it**. It also flagged a funder-vs-operator contradiction on CISS: the City says "does not
require a diagnosis", Andrew Fleck says "verification from objective psychological and/or medical
findings".

### Sub-agent A — "OAC orgs, FASD/rare disease, EarlyON" (gaps 3, 4, 5). ⚠ TWO DEVIATIONS, declared.
**It had not returned a completion report when I finished.** Per the brief's rule that delegated
work outlives the agent, I checked disk rather than believing a silence, and found **three file
pairs where I commissioned one**:
`_subagent_p2_oac_earlyon.md` (18,019 b) + `_hunt` · `_subagent_p2_catalogue_french.md` (19,667 b)
+ `_hunt` · `_subagent_p2_registers_institutions.md` (**75,138 b**) + `_hunt`.
The extra files are organised as "Angle 3", "Angle 5", "Angle 6" — a shape strongly suggesting it
**fanned out to sub-agents of its own, which I explicitly forbade** ("You may NOT spawn sub-agents
of your own"). I cannot confirm that from the files alone, so I state what I observed rather than
what I infer. **Two consequences the orchestrator should weigh:** the tree's WebSearch spend is
larger than my accounting, and the depth is uneven — I verified two of its claims myself (below),
not all of them.

**Its commissioned gaps, from the files:** GAP 5 (EarlyON) produced the enumerated-operator work
asked for and found new specialised partnerships — a **CHEO playgroup at CSC Vanier's "ON y va"
EarlyON**, a **Clinique Bien grandir** developmental follow-up clinic at CSC Vanier for children
with no family doctor, **child development screening inside SEOCHC's EarlyON**, and a currency
finding worth more than any of them: **two Ottawa EarlyON centres closed and the City re-let their
service by Expression of Interest in May 2026.** GAP 3 and GAP 4 results are in the same files.

### The single biggest claim in the tree, and my independent check of it
Sub-agent A reports **`https://search.scsonline.ca/`** — a public, taxonomy-driven **Ottawa
disability resource index run by SCS (the DSO Eastern Region host)** that pass 1 never reached —
and claims **229 organisations across 44 taxonomy nodes, 116 of them not matching any of the 396
frozen pool names**. A claim that size gets checked, so I checked it:

- **CONFIRMED, taxonomy layer, by plain `curl --compressed`:**
  `POST https://search.scsonline.ca/wp-content/plugins/dataportal/ajax-topics.php` with
  `id=<n>&dpid=0&lang=en` returns real subtopic markup. Topic 3 = **Health**, 1,512 b, ten
  subtopics each with a plain-language definition — Addiction · **Autism** · Behaviour Services ·
  Life Skills · Mental Health · Nursing Care / PSW Care · OT / Physiotherapy · Sexual Health ·
  Speech Language / Communication · Support Groups / Counselling — emitted as
  `searchByTopic('6', 'Health|Autism')`. Ids are **numeric**; the pipe string is the label.
- **CONFIRMED, records layer, but ONLY in a browser.** Driving `searchByTopic('6','Health|Autism')`
  navigates to
  `search.scsonline.ca/search-results/?searchTerms=&exct=0&topicPath=6&searchLocation=Ottawa&…&l=&age=&sd=100&ss=Name&agency=1`
  and the DOM holds **60 `/record/?id=` links** — Coeur Ouvert Pour L'intégration Sociale
  d'Ottawa, ACT Learning Centre, Aspen Inc., ABA/IBI Therapy, Health Care Connect… Real Ottawa
  disability records, and the index is as valuable as claimed.
- **NOT REPRODUCED: the curl recipe as written in its file.** `ajax-results.php` returned
  **"No Resources Found"** (160 b) for me on every parameter form I tried — `topicPath=<id>`,
  `topicPath=Health|Autism`, GET and POST, with and without a cookie jar and
  `X-Requested-With`/`Referer`. And `curl` on the real `/search-results/` URL returns a
  **757-byte shell with zero records** while the browser shows 60. **The results layer is
  JS-only.**

**So: the index is real and is the highest-value structural find of this pass — but the "116 new"
count rests on the sub-agent's own run and I could not reproduce the call that produced it. The
verifier must re-derive the results call from the browser network tab, or drive the taxonomy in a
browser, before that number is trusted.** It is a strong lead at index grade, not a settled count.

## Tooling ledger

- **WebSearch: 4 calls by me.** I did **NOT** run out of search — nowhere near it. Almost
  everything came from direct URL probing, `wp-json`, sitemaps, PDF extraction, ID-space
  enumeration and the `search.ottawa.ca` REST service. Sub-agent B reported 2 of its 35. Sub-agent
  A's spend is unaccounted for and, given the suspected fan-out, may be material.
- **Blocks, and which client cleared each:** `ottawa.ca` → **Incapsula blocked-200** to curl
  (1,053–1,160 b with an incident id); cleared by **browser**, and by **same-origin `fetch()` from
  a loaded ottawa.ca tab** for pages the top-level browser wouldn't route to.
  `r.jina.ai` cleared some ottawa.ca pages but **429s per-IP under load** (client limit, not a host
  block). `nrocrc.org` → **Cloudflare "Just a moment…" 403** to curl-with-UA; cleared by browser,
  and its `wp-json` only same-origin. `ontario.ca` e-Laws → **19,557-byte JS shell** to curl on
  `/lois/`, `/laws/`, `/fr/lois/` and the `/v39` versioned form alike; cleared by **browser only**
  — the pass-1 note that French e-Laws serves static HTML **did not reproduce**.
  `crcbv.ca`, `pprc.ca`, `eoworks.ca`, `scsonline.ca`, `guidedogs.ca`, `visionlossrehab.ca`,
  `documents.ottawa.ca`, `ocapdd.on.ca`, `champlainhealthline.ca` → **plain curl, no block.**
- **Guessed-path 404s that were NOT deaths** (four this pass): `ocapdd.on.ca/contact-us/` and
  `/contact/`, `dsontario.ca/regions/eastern` and `/find-your-dso/eastern-region`,
  `ottawa.ca/en/search?search_api_fulltext=…`, `ocapdd.on.ca/Content/<file>.pdf`. Every one was a
  wrong convention, not a missing thing. **After a 404, check the site's URL convention before
  concluding anything.**
- **Tool calls: ~75** by me over roughly 55 minutes, plus sub-agent B's ~40.
