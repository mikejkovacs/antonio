# Durham W1 — centraleasthealthline.ca FINDER — hunt record

STATUS: IN PROGRESS (file written early per standing rule; re-saved as the sweep proceeds).

## Platform / backend verdict

**Genuinely SEPARATE backend — NOT a skin over the 211 backend.**

Evidence (record ids on `displayService.aspx?id=`):
- centraleasthealthline.ca Durham ids: `50453`, `50572`, `50661`, `50698`, `51494`, `14948`, `133291`, `189348`, `224276`, `12648`, `35417`, `170099`.
  → **5–6 digit**, dense low range (12k–225k).
- 211central.ca Durham ids (given by orchestrator): `97657350`, `69794503` → **8-digit**.
- **Zero collisions.** No id observed on the healthline is 8 digits; no 211 id falls in the healthline range.

Platform = `thehealthline.ca` ASP.NET WebForms (footer: "© 2026, thehealthline.ca"), operated for Ontario Health atHome / former Central East LHIN. French sibling `lignesantecentre-est.ca` mirrors the SAME ids → that one IS a skin (of the healthline, not of 211).

So corroboration between centraleasthealthline.ca and 211central.ca is **real independent corroboration**, unlike the 211ontario/211north/cneo-nceo/connectingottawa family.

## Region scoping — MECHANICS

- `?region=<Slug>` works as a **direct query param on every endpoint** (`index.aspx`, `listCategories.aspx`, `listServices.aspx`), not only on the homepage. No cookie/session juggling needed. (An `ASP.NET_SessionId` cookie is set but is not required for scoping.)
- Durham slugs: `DurhamWest`, `DurhamNorthEast`.

### ⚠ BOUNDARY CORRECTION — the orchestrator's municipality split is WRONG for Oshawa

The orchestrator's brief states Durham West = Ajax/Pickering/Whitby/**Oshawa**. The platform disagrees.
Evidence: on `listServices.aspx?id=10136&region=DurhamWest` ("Children and Youth with Disabilities"), **Durham Association For Family Resources and Support, 850 King St W, Oshawa** is rendered in the *`rptOtherServices`* run, under the literal heading:

> "These services are located outside of Durham West, but provide service to Durham West."

An Oshawa address cannot be "outside Durham West" if Oshawa is in Durham West. Oshawa sits in **DurhamNorthEast** on this platform. Treat the healthline's West/NorthEast line as a platform artifact, not as Durham's real municipal geography — **both slugs must be swept for every node**, which is what was done here.

## ⚠ RULE 4 — THE TWO-RUN SPLIT: found, and it is *labelled*, not silent

On this platform the split is **explicit and machine-detectable**, and it is NOT an in-region/irrelevant boundary:

- Run 1 — ASP.NET repeater **`rptRegionalServices`**, heading: *"These services are located in <Region>"*
- Run 2 — ASP.NET repeater **`rptOtherServices`**, heading: *"These services are located outside of <Region>, but provide service to <Region>."*

**Critical scope consequence:** run 2 is **IN SCOPE**, not discardable. The page asserts these bodies *serve* the region. Per the brief ("Bodies based outside Durham whose catchment includes Durham are IN"), run 2 is a catchment claim by the source. Reading run 2 as "elsewhere/broader" would have thrown away the majority of the index — run 2 outnumbers run 1 roughly 3:1 across the sweep.

Detection method used: mechanical — split the HTML on the `located outside of` heading, then parse `displayService.aspx?id=` anchors in each segment (`parse.py`). Alphabetical restart confirmed at the same point in every listing.

### Split counts, every listing enumerated (People with Disabilities tree, id 10014)

| Node | Region | IN-region (run 1) | OUTSIDE-serving (run 2) |
|---|---|---|---|
| Advocacy and Social Action (10471) | DurhamWest | 3 | 19 |
| Advocacy and Social Action (10471) | DurhamNorthEast | 3 | 18 |
| Assisted Living Adults Phys Dis (402596) | DurhamWest | 2 | 14 |
| Assisted Living Adults Phys Dis (402596) | DurhamNorthEast | 1 | 1 |
| Caregiver Support Services (10164) | DurhamWest | 7 | 11 |
| Caregiver Support Services (10164) | DurhamNorthEast | 1 | 7 |
| Children & Youth w Disabilities (10136) | DurhamWest | 11 | 33 |
| Children & Youth w Disabilities (10136) | DurhamNorthEast | 4 | 30 |
| Community Living Services (10882) | DurhamWest | 8 | 5 |
| Community Living Services (10882) | DurhamNorthEast | 7 | 5 |
| Community Support Services (10883) | DurhamWest | 12 | 12 |
| Community Support Services (10883) | DurhamNorthEast | 5 | 8 |
| Employment Assistance PWD (10707) | DurhamWest | 6 | 9 |
| Employment Assistance PWD (10707) | DurhamNorthEast | 1 | 8 |
| Financial Assistance PWD (10448) | DurhamWest | 8 | 27 |
| Financial Assistance PWD (10448) | DurhamNorthEast | 2 | 25 |
| Fitness/Rec/Social PWD (10428) | DurhamWest | 9 | 17 |
| Fitness/Rec/Social PWD (10428) | DurhamNorthEast | 0 | 19 |
| Home Modification (10116) | DurhamWest | 3 | 10 |
| Home Modification (10116) | DurhamNorthEast | 1 | 9 |
| Housing & Residential DD (10295) | DurhamWest | 5 | 12 |
| Housing & Residential DD (10295) | DurhamNorthEast | 2 | 7 |
| Independent Living Supports (10296) | DurhamWest | 3 | 4 |
| Independent Living Supports (10296) | DurhamNorthEast | 1 | 3 |
| Learning Disabilities (10728) | DurhamWest | 1 | 6 |
| Learning Disabilities (10728) | DurhamNorthEast | 0 | 4 |
| Life Skills PWD (10120) | DurhamWest | 6 | 14 |
| Life Skills PWD (10120) | DurhamNorthEast | 3 | 9 |
| Mental Health for DD (10273) | DurhamWest | 1 | 6 |
| Mental Health for DD (10273) | DurhamNorthEast | 0 | 3 |
| Respite Care Facilities Adults (10276) | DurhamWest | 2 | 9 |
| Respite Care Facilities Adults (10276) | DurhamNorthEast | 3 | 5 |
| Respite Care Children (10929) | DurhamWest | 2 | 10 |
| Respite Care Children (10929) | DurhamNorthEast | 7 | 4 |
| Service Animals (10977) | DurhamWest | 0 | 4 |
| Service Animals (10977) | DurhamNorthEast | 0 | 4 |
| Vehicle Modification (10942) | DurhamWest | 0 | 3 |
| Vehicle Modification (10942) | DurhamNorthEast | 0 | 3 |

(more nodes appended below as the sweep proceeds)

### Split counts, adjacent nodes (Home & Community Support / Basic Needs / Legal / Children / Youth trees)

| Node | Region | IN (run 1) | OUTSIDE-serving (run 2) |
|---|---|---|---|
| Adaptive Clothing (10626) | DW / DNE | 0 / 1 | 4 / 3 |
| Adult Day Programs (10347) | DW / DNE | 10 / 14 | 21 / 13 |
| Affordable Housing (10865) | DW / DNE | 8 / 3 | 13 / 12 |
| Assisted Living ABI (402594) | DW / DNE | 0 / 0 | 0 / 0 |
| Community Health Prog Child/Youth (10130) | DW / DNE | 2 / 2 | 2 / 2 |
| Community Legal Services (10459) | DW / DNE | 15 / 1 | 11 / 17 |
| Consent/Capacity/SDM (10639) | DW / DNE | 0 / 0 | 3 / 3 |
| Drop-In Centres Adults (10721) | DW / DNE | 14 / 3 | 25 / 15 |
| Drop-In Centres Youth (10490) | DW / DNE | 7 / 1 | 12 / 13 |
| EarlyON (10600) | DW / DNE | 11 / 6 | 8 / 7 |
| Employment Assistance (10715) | DW / DNE | 46 / 11 | 39 / 48 |
| Financial Assistance (10720) | DW / DNE | 9 / 2 | 17 / 19 |
| Friendly Visiting (10104) | DW / DNE | 8 / 3 | 4 / 5 |
| Govt Appeals & Complaints (11348) | DW / DNE | 1 / 0 | 19 / 19 |
| Hearing Aids & Comm Devices (10286) | DW / DNE | 6 / 7 | 11 / 8 |
| Housing Referral & Rights (10724) | DW / DNE | 17 / 2 | 20 / 22 |
| Info Svcs Children/Youth (10132) | DW / DNE | 3 / 2 | 4 / 4 |
| Legal Aid (10354) | DW / DNE | 4 / 0 | 4 / 5 |
| Legal Referral (10613) | DW / DNE | 2 / 0 | 4 / 6 |
| MH Children & Youth (10230) | DW / DNE | 7 / 3 | 44 / 27 |
| Medical Equipment Loans (10829) | DW / DNE | 0 / 0 | 1 / 1 |
| Medical Info Alerts (10361) | DW / DNE | 1 / 0 | 1 / 2 |
| Parent and Child Groups (11017) | DW / DNE | 0 / 5 | 5 / 1 |
| Personal Emergency Response (10108) | DW / DNE | 1 / 0 | 12 / 13 |
| Public Transportation (10510) | DW / DNE | 0 / 0 | 3 / 1 |
| Social Action Groups (10493) | DW / DNE | 6 / 1 | 28 / 25 |
| Speech and Language (10764) | DW / DNE | 10 / 4 | 16 / 14 |
| Transitional Housing (402587) | DW / DNE | 3 / 2 | 5 / 5 |
| Wish Granting (10252) | DW / DNE | 0 / 0 | 3 / 3 |
| Youth Centres (10689) | DW / DNE | 6 / 0 | 1 / 5 |

### Split counts, condition-specific / mental-health / crisis nodes

| Node | Region | IN (run 1) | OUTSIDE-serving (run 2) |
|---|---|---|---|
| ABI Rehabilitation (11475) | DW / DNE | 1 / 0 | 4 / 2 |
| Acquired Brain Injury (10385) | DW / DNE | 0 / 1 | 14 / 5 |
| Advocacy MH (402490) | DW / DNE | 1 / 1 | 6 / 5 |
| Autism Assessments & Clinical (402564) | DW / DNE | 2 / 2 | 5 / 3 |
| Autism Support Groups/Orgs (10195) | DW / DNE | 2 / 3 | 15 / 10 |
| Blindness & Vision Loss (10383) | DW / DNE | 2 / 1 | 12 / 12 |
| Cerebral Palsy (10370) | DW / DNE | 0 / 0 | 1 / 1 |
| Community MH Programs (10237) | DW / DNE | 9 / 2 | 65 / 26 |
| Community Resource Centres (10259) | DW / DNE | 33 / 3 | 13 / 24 |
| Deafness & Hearing Loss (10620) | DW / DNE | 0 / 1 | 25 / 14 |
| Developmental Disabilities Rehab (11481) | DW / DNE | 2 / 1 | 2 / 2 |
| Diseases/Conditions Support Groups (10892) | DW / DNE | 9 / 5 | 28 / 24 |
| Down Syndrome (10207) | DW / DNE | 0 / 0 | 2 / 2 |
| Epilepsy (10211) | DW / DNE | 1 / 1 | 2 / 2 |
| FASD (10212) | DW / DNE | 1 / 0 | 0 / 1 |
| Govt Services - Municipal (402559) | DW / DNE | 6 / 5 | 3 / 3 |
| Housing/Residential MH (10664) | DW / DNE | 3 / 1 | 51 / 10 |
| Hydrocephalus/Spina Bifida (10223) | DW / DNE | 0 / 0 | 1 / 1 |
| Information & Referral (10246) | DW / DNE | 28 / 1 | 61 / 72 |
| MH Courts & Diversion (11237) | DW / DNE | 3 / 2 | 18 / 4 |
| MH Crisis - Mobile (402600) | DW / DNE | 0 / 0 | 1 / 1 |
| MH Crisis - Walk-In (402599) | DW / DNE | 1 / 0 | 3 / 2 |
| MH Crisis Lines (10110) | DW / DNE | 12 / 4 | 17 / 22 |
| MH Peer & Family Programs (11238) | DW / DNE | 4 / 3 | 14 / 6 |
| Multiple Sclerosis (10530) | DW / DNE | 0 / 0 | 11 / 6 |
| Muscular Dystrophy (10740) | DW / DNE | 0 / 0 | 2 / 2 |
| Pediatric Rehabilitation (11486) | DW / DNE | 0 / 1 | 4 / 1 |
| Rec/Social for MH (10927) | DW / DNE | 0 / 1 | 3 / 1 |
| Residential Care Advocacy (10782) | DW / DNE | 0 / 0 | 9 / 9 |
| Spinal Cord Injuries (10539) | DW / DNE | 0 / 0 | 2 / 2 |
| Tourette Syndrome (10762) | DW / DNE | 0 / 0 | 2 / 2 |
| **Transportation - Accessible (10109)** | DW / DNE | **4 / 2** | 18 / 16 |

**Every listing above showed the two-run split.** Total: **81 leaf nodes × 2 region slugs = 162 listing pages, all parsed for the split, all counts recorded.**

## The result cap — MEASURED, and there isn't one

Method: look for a round number repeating across unrelated queries.

Observed run sizes across 162 listings include: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 30, 33, 39, 44, 46, 48, 51, 61, 65, **72**.

- The largest single run is **72** (Information & Referral 10246, DurhamNorthEast, run 2); the largest run-1 is **46** (Employment Assistance 10715, DurhamWest); the largest single page total is **85** (10715 DurhamWest: 46 + 39).
- **No round number repeats.** There is no 25/50/100 ceiling. Values 44, 46, 48, 51, 61, 65, 72 are all distinct and all non-round.
- **Verdict: `listServices.aspx` is UNCAPPED and returns the full node membership. These enumerations are true enumerations, not truncated result sets.**
- **No query hit a cap**, because no cap exists on this endpoint.

### Keyword search — NOT USED, and why
`advancedSearch.aspx` is a **POST form** (`<form name="aspnetForm" method="post" action="advancedSearch.aspx?region=DurhamWest">`) driven by ASP.NET `__VIEWSTATE`; the header search is `javascript:__doPostBack(...)`. There is **no GET keyword endpoint** — `search.aspx`, `searchResults.aspx` and `listSearch.aspx` all 302 to `/errors/404.aspx?aspxerrorpath=...`.
Consequence: **no cap could be measured for keyword search, because keyword search was never used.** This is compliant with rule 2 (drive the taxonomy; keyword search only to disambiguate) and costs nothing in recall, since the taxonomy endpoint is uncapped.

## ⚠ A SECOND silent-failure mode found on this platform (not in the brief)

**Run 1's heading is a claim about the record's *area-served map*, not about its address — and it is wrong often enough to matter.**

The heading says *"These services are located in Durham West."* But run 1 for node 10136 (DurhamWest) contains, among 11 records:
- `133291` Midaynta Community Services — **Toronto** — Jane Street Hub, 1541 Jane St, Toronto M9N 2R3
- `133315` Toronto Metropolitan University — **Toronto** — 379 Victoria St, Toronto M5B 2K3

Across the whole sweep, run 1 also surfaced Toronto-addressed records including Operation Springboard (Frank Drea House, North Beaches Residence), Society of Saint Vincent de Paul (three Toronto houses), Corbrook Awakening Abilities (two Toronto sites), Hospice Toronto, Miles Nadal JCC, West Scarborough Neighbourhood Community Centre, and four Toronto Employment and Social Services Ontario Works offices.

**Implication: you cannot filter to "in Durham" by trusting run 1. The address must be read off the record.** Conversely — and this is the more expensive direction — run 2 is NOT throwaway: it is an explicit catchment claim (*"provide service to <Region>"*), and it is where several genuinely Durham-serving bodies live, including **Durham Association For Family Resources and Support (Oshawa)** and **Community Networks of Specialized Care**. Discarding run 2 would have lost them.

## Rule 3 — eligibility read on every candidate; it failed in BOTH directions

Confirmed both failure modes on this surface:

**(a) In-scope despite no disability keyword in name/node placement:**
- `51134` **Oshawa (City of)** — a municipal snow-clearing record whose title carries the hook only via "Residents with Disabilities", and whose *real* gate is a household-composition test: *"Must have no able-bodied persons under the age of 65 years of age residing on the property."*
- `186936` **Alzheimer Society of Durham Region** — would be screened OUT as a 65+ body on the name alone; the **Young Onset Dementia** stream is squarely in the 0–65 bound.
- `50544` **DAFRS** — the operational fact (*"Children - no wait list"*) is only in the Application field.

**(b) OUT of scope despite sitting under a disability node — the reverse failure:**
- `159425` **Durham Region Paramedic Services** and `50568` **Durham Rapid Taxi**, `50123` **BlueLine Taxi**, `51250` **Rapid City Transportation** all sit under node **10109 "Transportation - Accessible"**. Paramedic services is not a disability service; the three taxi firms are private businesses. **4 of the 6 in-region records under an explicitly disability-titled transportation node are out of scope** — judging from the node would have been wrong two-thirds of the time here.
- `161159` **CanDo Support Services** sits in the disability tree but its eligibility reads *"Anyone"* — a general home-care vendor, no disability hook.
- `51265` **RFECY Durham** — structured `Area Served: Oshawa` **contradicted** by eligibility prose *"Families residing in Durham Region."* The prose is the filter.

## Verified absences (with grain + method + source)

- **Durham Region Transit Specialized Services is ABSENT from node 10510 "Public Transportation"** for both Durham slugs (`listServices.aspx?id=10510&region=DurhamWest` and `...=DurhamNorthEast`): run 1 = **0 records**, run 2 = GO Transit head office, TTC Wheel-Trans, TTC Yonge St only. It is present only under node **10109 "Transportation - Accessible"** (record `50583`). Grain: node-level. Method: full parse of both pages. **Lesson: a single-node sweep of "public transportation" would have missed Durham's paratransit entirely.**
- **Node 402594 "Assisted Living for Adults with Acquired Brain Injuries" is EMPTY for both Durham slugs** — 0 in run 1 *and* 0 in run 2. This is a genuine void in this index, not a filter artifact (the page renders with neither heading). Grain: node-level, both regions.
- **Node 10829 "Medical Equipment and Supplies - Loans": 0 in-region for both slugs**, 1 outside-serving record each. Durham has no equipment-loan cupboard indexed on this platform. Grain: node-level. Worth an independent check on another surface before recording as a real absence.
- **Nodes with 0 in-region records for BOTH Durham slugs:** 10942 Vehicle Modification, 10977 Service Animals, 10370 Cerebral Palsy, 10207 Down Syndrome, 10223 Hydrocephalus/Spina Bifida, 10530 Multiple Sclerosis, 10740 Muscular Dystrophy, 10539 Spinal Cord Injuries, 10762 Tourette Syndrome, 10252 Wish Granting, 10782 Residential Care Advocacy, 10639 Consent/Capacity/SDM, 402600 MH Crisis - Mobile, 10510 Public Transportation, 402594 Assisted Living ABI, 10829 Medical Equipment Loans. All of these are **condition-specific nodes populated only by provincial bodies in run 2** — i.e. the healthline models these conditions province-wide, not locally. Grain: node-level, both regions, fetch-and-parse method. **Per runbook v1.9, a fetch-only "not found" is not a verified absence** — these need a second modality before being recorded as real gaps.
- **Alzheimer Society of Durham Region's non-young-onset streams**: present in the index but excluded here on the 0–65 population bound, not absent.

## Blocks encountered

**None.** Every request succeeded on the first client. `curl --compressed` with no custom User-Agent returned real bodies (17,146 bytes for the DurhamWest homepage; 30,715 for a large listing) on all 200+ fetches. No 403, no bot-wall, no JS-only page, no rate limiting. The `r.jina.ai` fallback was never needed. One cosmetic artifact: pages carry a legacy "You need to upgrade your web browser… Internet Explorer 8 / Firefox 2.0 or greater" banner in the markup, which is inert boilerplate present on every page, **not** a block — content renders fully underneath it.

Non-existent endpoints returning 302 → `/errors/404.aspx` (`search.aspx`, `searchResults.aspx`, `listSearch.aspx`) are genuine 404s, not blocks; confirmed by reading the redirect body: `Object moved to /errors/404.aspx?aspxerrorpath=/search.aspx`.

## Currency evidence — the stamps

Every detail record carries *"This information was last completely updated on <date>"* plus a footer *"© 2026, Ontario Health atHome / Updated <date>"*. Extracted for all 53 detail records fetched (note: the date is split across tags and contains non-breaking spaces — naive `grep` on the raw HTML returns nothing; it must be extracted from rendered text with `\xa0` normalised).

Distribution: all 53 stamped. Range **August 26, 2025 → August 19, 2026**. Oldest five: Participation House Durham (Aug 26 2025), Rapha RCL (Sep 3 2025), **Grandview Children's Centre (Sep 23 2025)**, Community Care Durham (Oct 23 2025), CCD Clarington Transportation (Oct 28 2025). Freshest: Durham Region Social Services (Aug 19 2026), Grandview School Authority (Aug 7 2026), DRT Specialized (Aug 4 2026).

**These stamps are WEAK evidence of currency** — they attest that a directory reviewer touched the record, not that the program published anything. They are useful only as a staleness floor. Every candidate still needs operator-site verification.

## Backend/skin cross-check against 211 — restated

Because rule 1's warning is about *false corroboration*: this surface is safe to corroborate with. Its id space (5–6 digits, 12,648–224,832) is disjoint from 211central.ca's (8 digits, e.g. 97657350, 69794503), the record schema differs (healthline exposes `Eligibility / Target Population`, `Area Served`, `Accessibility` and a per-record update stamp as distinct fields), and the taxonomy is finer (81 disability-relevant leaves vs 211's coarser AIRS roll-ups). `lignesantecentre-est.ca` **is** a skin of this platform (same ids, French chrome) — do not treat it as a second source.

## Nodes / queries run — complete list including the empty ones

**Category (`listCategories.aspx`) nodes walked:** 10014 People with Disabilities · 402553 Respite Care · 10015 Children and Parenting · 10016 Youth · 10055 Basic Needs and Social Supports · 10029 Legal Services · 10012 Home Health and Community Supports · 10027 Mental Health · 10019 Seniors · 10021 Information Services · 11474 Rehabilitative Care · 10054 Residential Care · 10026 Diseases and Conditions.

**Service (`listServices.aspx`) leaf nodes enumerated — 81, each × DurhamWest and DurhamNorthEast:**
10471, 402596, 10164, 10136, 10882, 10883, 10707, 10448, 10428, 10116, 10295, 10296, 10728, 10120, 10273, 10276, 10929, 10977, 10942 *(the full People-with-Disabilities tree, minus 10121 Ontario Health atHome which is a duplicate node)*; 10347, 10230, 10764, 10600, 10132, 10252, 10689, 10490, 10510, 10829, 10286, 10626, 10459, 11348, 10639, 10354, 10715, 10720, 402594, 10721, 10104, 10493, 402587, 10865, 10724, 11017, 10613, 10108, 10361, 10130; 10109, 402564, 10195, 10385, 10370, 10207, 10211, 10212, 10223, 10383, 10620, 10530, 10740, 10539, 10762, 10892, 11238, 402600, 402599, 10110, 10927, 10237, 10664, 11237, 11481, 11486, 11475, 402490, 10259, 10246, 10782, 402559.

**Empty or near-empty results are all listed in the verified-absence section above** — 402594 returned 0/0 for both regions; 16 further nodes returned 0 in-region for both regions.

**Detail (`displayService.aspx`) records read in full: 53.** Ids: 146301, 146589, 154207, 161159, 164241, 164242, 166229, 166682, 170598, 171997, 172737, 176331, 176487, 179680, 186936, 188169, 189348, 191148, 192370, 193482, 200272, 207380, 216952, 224276, 224358, 224384, 224832, 50135, 50150, 50417, 50451, 50453, 50454, 50457, 50460, 50461, 50462, 50464, 50465, 50466, 50544, 50579, 50583, 50587, 50588, 50661, 50698, 50852, 51134, 51147, 51265, 51494, 51519.

**Failed / dead endpoint probes (recorded because rule 1 asks for the empties too):** `search.aspx?keywords=health|support|disability|community|services` → all 302→404 · `searchResults.aspx?keywords=respite` → 302→404 · `listSearch.aspx?keywords=respite` → 302→404.

## Enumeration totals

- **1,081 unique service records** observed across all 162 listing pages.
- **403** appeared in run 1 (in-region) for at least one Durham slug; **238** distinct organisations after collapsing site/program children onto their parent name.
- **89** in-region records came from the People-with-Disabilities tree specifically; **137** from the condition/mental-health tree; **232** from the adjacent home-support/basic-needs/legal tree.
- After the 0–65 population bound, the private-business exclusion and the generic-low-income exclusion, roughly **40 organisations** are live candidates; the ~35 strongest are written up in `02_211index_ceh_subagent.md`.

## Search budget

**I did NOT run out of search — I used ZERO of the 15 WebSearch calls.** The entire sweep was direct URL probing (`curl --compressed`) plus taxonomy enumeration and local parsing. No disambiguation required a web search, because the healthline's own `Area Served` and `Eligibility / Target Population` fields resolved every ambiguity that arose, and every municipality name came from a record's own address field rather than from a search. The full WebSearch budget remains available to sibling finders.

**This sweep is CONVERGED on its own surface** (uncapped endpoint, full taxonomy walk, both region slugs, every split counted) but is **single-modality**: it is one directory's view of Durham. Per runbook v1.9, fetch-only absences here are not verified absences, and the ~16 zero-in-region nodes need a second modality before being recorded as real gaps.

## Tool-call count

**32 tool calls** (all Bash; 1 Write-equivalent heredoc per findings file). Network requests issued within those calls: ~220 (162 listing pages + 53 detail pages + ~5 probe/error requests).
