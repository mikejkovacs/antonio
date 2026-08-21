# 04_provlocal — hunt record (City of London service area: London + Middlesex County's eight)

Modality: **provincial/federal programme → its LOCAL DELIVERY AGENT.** Written early per the
brief and re-saved throughout. Lead agent: **Opus (claude-opus-5)**. Two sub-agents, both
**Opus**, both one level deep, neither permitted to spawn children — declared at the end.

---

## Repo pre-check (required before flagging anything as new)
`grep -i` against `data/local_resources.csv` and `data/programs.csv`:

| term | local_resources | programs | verdict |
|---|---|---|---|
| CSCN | 0 | 0 | new |
| Coordination Network | 1 | 0 | ⚠ false positive — the Toronto `loc_lumenus_griffin` row |
| Thames Valley / TVCC | 0 / 0 | 0 / 0 | new |
| Middlesex | 0 | 0 | new |
| Hutton | 0 | 0 | new |
| Dale Brain | 0 | 0 | new |
| McCormick | 0 | 0 | new |
| Cheshire | 1 | 1 | ⚠ **false positive** — both hits are a Hamilton-area note that names "Cheshire Independent Living Services" only to **reject** it as an alias of another org |
| Four Counties | 0 | 1 | ⚠ **false positive** — a Hamilton note using the English phrase "four counties" |
| Community Networks of Specialized Care | 2 | 0 | only `loc_cnsc_central_east` — a different region |
| CPRI / Child and Parent Resource | 0 | 0 | new |
| LEADS Employment / leadsservices | 0 | 0 | new |
| Youth Opportunities Unlimited | 0 | 0 | new |
| Community Employment Choices | 0 | 0 | new |
| empsol | 0 | 0 | new |
| London Regional Employment | 0 | 0 | new |
| acsdssah / 217 York | 0 | 0 | new |
| 519-433-2023 (REACH OUT) / 1-877-480-2726 (CSCN) | 0 | 0 | new |
| ODSP offices carried | `loc_odsp_burlington_office` only | — | no London office carried |
| Passport agencies carried | `loc_catulpa_passport`, `loc_cwsds_passport`, `loc_passport_hn`, `loc_yssn_passport` | — | **no South West / CSCN row** |
| DSO offices carried | `loc_dso_central_east`, `loc_dso_toronto`, `loc_dsocwr`, `loc_dsohnr` | — | **no DSO SWR row** |

⚠ **The one real duplicate risk I found: March of Dimes**, which is an Employment Ontario provider
in London AND is already carried in `data/` under other areas. Its **catchment field** must be
checked before anything is authored. Autism Ontario and AccessOAP are similarly already carried
(delegated to sub-agent 2, which was warned).

**Timestamp guard on the negative claims above:** `git log --oneline -- data/local_resources.csv`
head is the W0 Part-2 series (2026-08-18/19); the file I grepped is HEAD as of 2026-08-21.

---

## Sources loaded, in order, with what they returned

### data.ontario.ca CKAN (ADP vendor registries)
- `/api/3/action/package_search?q=assistive+devices&rows=50` → 200, **12 packages**; `q=vendors&rows=100`
  → 200, 34 packages; then targeted `q=` probes for ostomy · insulin+pump · enteral · orthotic ·
  visual+aid · hearing+aid · limb+prosthes · diabetic+supplies to be sure nothing was missed.
  **Empty results worth recording:** `ostomy` → 0 packages with resources; `limb+prosthes` → 0.
- `package_show` on all **9** ADP vendor packages → **13 English CSVs** (plus 13 French mirrors).
  Downloaded all 13 with `curl --compressed`; **4,908 data rows**, 230 distinct `City` values,
  every file `last_modified` **2026-03-25**.
- ⚠ `assistive-devices-application-management-adam-system` → **200 with ZERO resources.** That is
  the ADP's own application system, and it is the closest thing to an authorizer register. **There
  is no published ADP authorizer list, for any device class.** Recorded as a REAL ANSWER.
- ⚠ **A sibling agent had already written these CSVs into the shared session scratchpad** (12:39
  timestamps against my 14:03). I namespaced mine under `scratchpad/adp/` with my own filenames
  and re-downloaded rather than trusting the existing files — the brief's shared-`/tmp` warning
  firing in practice.

### Ontario Social Assistance Office Finder (ODSP · SSAH/ACSD · OW)
- `https://www.ontario.ca/page/social-assistance-office-locations` → **307 redirect** to
  `http://www.officelocator.mcss.gov.on.ca/`. The three obvious guesses **404**:
  `/locations/socialassistance`, `/locations/socialassistance/index.php`,
  `/page/find-your-local-odsp-office`. So does
  `/page/ministry-children-community-social-services-regional-offices`.
- Read the locator's page source → found `jx.load("connector.aspx?lang=en_CA&q=" + _search …)`.
  `/Offices.xml`, `/offices.xml`, `/App_Data/Offices.xml` and `/connector?q=` all **404**.
  `connector.aspx` is the endpoint.
- ⚠ **SILENT-FAILURE BUG, new to the brief's list:** the endpoint **requires a lower-cased term**.
  `q=Strathroy` returns *"The information entered has resulted in no match. Please ensure correct
  spelling…"* — a confident, polite absence. `q=strathroy` returns the full office table. 19 of my
  first 19 queries were wasted this way. **Case-sensitivity that manifests as a semantic "no
  match" is indistinguishable from a real absence.**
- Swept **41 terms**: `london` + 17 London FSAs + kerwood, napier, `n0m 2b0`, lucan, granton,
  clandeboye, ilderton, komoka, arva, delaware, coldstream, kilworth, newbury, `n0l 1z0`, parkhill,
  ailsa craig, nairn, glencoe, wardsville, appin, strathroy, mount brydges, melbourne, muncey,
  dorchester, thorndale, putnam, nilestown. **All returned results; none returned "no match".**
- ⚠ **The locator sorts by DISTANCE and returns the nearest few, not an exclusive catchment.**
  Evidence: downtown-London FSAs return the **Windsor** ACSD office; `muncey` returns the **Sarnia**
  ODSP office. Do not read a returned office as a catchment claim.

### CSCN / DSO South West Region / Passport
- `https://www.cscn.ca/sitemap.xml` → 200, Wix **sitemap index**; `pages-sitemap.xml` lastmod
  **2026-08-18**, `member-profiles_p_first-chunk-sitemap.xml` lastmod 2026-08-18. **35 pages
  enumerated** rather than guessed.
- ⚠ **A NEW BLOCKED-200 VARIANT (the sixth):** the first r.jina.ai read of
  `https://www.cscn.ca/passport-program-1` returned **HTTP 200** with the body
  *"Warning: This page maybe requiring CAPTCHA, please make sure you are authorized to access this
  page. Markdown Content:"* **and nothing else.** A second identical call returned the full 4.8 KB
  page. It is neither a hard block nor a stable one — **retry before concluding.**
- ⚠ **A second trap on the same host:** every CSCN page routed through r.jina.ai prepends ~2 KB of
  an **All-in-One Accessibility widget's own menu text** ("Blind profile activates features such
  as: Talk & Type…"). Truncating at 2,000 chars returns the widget and none of the page. Cut at the
  `top of page` / `Use tab to navigate` marker.
- Loaded: `/contact`, `/passport-program-1`, `/children-s-services`,
  `/developmental-services-ontario-1`, `/coordinated-services-planning`, `/need-help-now` — all
  full bodies.
- ⚠ **Live defect on `cscn.ca/passport-program-1`:** the *visible* phone text and the `tel:` href
  disagree — "519-438-4783" links to `tel:519.963.1891` and "1-877-480-2726" links to
  `tel:1.855.437.6797`. A mobile user tapping the Passport number reaches the DSO queue.

### TVCC
- `https://www.tvcc.on.ca/sitemap.xml` → 200, 8,538 b, Drupal Simple XML Sitemap, **272 URLs**
  enumerated. `robots.txt` → 200. **tvcc.on.ca never blocked me; plain curl with a browser UA
  worked on every path.**
- Loaded in full: `/maps-and-directions` (**the Strathroy site**), `/tvcc-referral-forms`,
  `/about-your-visit`, `/program/school-therapy-services`, `/program/seating-and-mobility`,
  `/program/adaptive-technology-ats`, `/smartstart-hub-tvcc`.

### Employment Ontario
- WebSearch (1 call) to identify the SSM → City of London.
- `https://london.ca/sitemap.xml` → 200 but **only 299 bytes: it is a sitemap INDEX.** Paginated
  `?page=1..3` → **3,570 URLs**. Grepped for `lres` → **19 LRES pages**, including
  `/lresnetwork/service-providers/county-middlesex` which I would never have guessed.
- ⚠ **THE london.ca RULE, retested and settled in the direction the task brief states.** Every
  london.ca path I loaded with a **browser User-Agent returned 200 first time** —
  `/newsroom/city-london-selected-service-system-manager-london-catchment-area`, `/lresnetwork`
  (35,581 b), `/lresnetwork/job-seekers` (40,934 b), `/lresnetwork/service-providers` (36,408 b),
  `/lresnetwork/service-providers/county-middlesex`, `/lresnetwork/service-providers/city-london`,
  `/sitemap.xml?page=1..3`. **Zero 403s across ~10 requests. Phase A's "the 403 is transient,
  retry it" is not what I observed; the task brief's UA rule is.**
- `https://london.ca/sites/default/files/2026-02/London Regional Employment Services Secured.pdf`
  via **r.jina.ai** → PDF rendered as text, carried the verbatim catchment sentence.
- **Dead ends recorded:** `eosearch.tcu.gov.on.ca` (http and https) → **connection failure, code
  000** — the old Employment Ontario provider locator host no longer resolves.
  `ontario.ca/page/find-employment-ontario-services` → **404**. `lres.ca` → 200 but it is an
  **unrelated "LRS" link portal**, not London Regional Employment Services.
  `londonregionalemploymentservices.ca` → does not resolve.

### southwesthealthline.ca (the Ontario Health atHome regional directory)
- `https://www.southwesthealthline.ca/` → 200, 13,707 b. Platform is a **custom ASP.NET index, NOT
  CIOC** — `listCategories.aspx?id=`, `listServices.aspx?id=`, `displayService.aspx?id=`,
  `alphaListing.aspx?filter=`, `advancedSearch.aspx`. Region parameter `?region=London`, whose
  label is literally "**London and Middlesex**".
- **Taxonomy driven, not keyword searched** (per the brief). Enumerated
  `listCategories.aspx?id=10014` (**People with Disabilities — 22 service nodes**) and `id=10012`
  (**Home Health and Community Supports — 61 nodes**). Full node lists are in the findings file's
  §F preamble and are a ready-made worklist for the remaining modalities.
- Enumerated in full: `listServices.aspx?id=10109` (Transportation – Accessible, **18 records**)
  and `id=10321` (Transportation – Non-Accessible and Volunteer, **10 records**).
- ⚠ **The brief's "two alphabetical runs" warning is exactly right, and this platform LABELS the
  break**: "These services are **located in** London and Middlesex" / "These services are **located
  outside of** London and Middlesex, **but provide service to** London and Middlesex." Reading the
  two runs as one list would have recorded **Four Counties Community Transit (Rodney, West Elgin)**
  as a Middlesex-based operator, and **Hope Air (Toronto)** and **MedEvac (Mississauga)** as local
  ones. **No result-set cap was hit** — no round number repeated across nodes.
- Individual records pulled in full: VON Middlesex-Strathroy (id=10862), VON Middlesex-Dorchester
  (id=164615), Four Counties Community Transit (id=11127), London Middlesex Community Support
  Services Network (id=192067). Each carries a dated "last **completely** updated" stamp —
  2025-09-24, **2026-06-15**, 2025-10-21, **2026-06-09** — which is first-party currency evidence,
  not registry-schedule evidence.
- **Blocked/odd:** `von.ca/en/locations/607/services` → **HTTP 400, 67-byte body**;
  `von.ca/en/locations/middlesex-elgin/services` and `/local-services` → **404**;
  `von.ca/sitemap.xml` → 200 but contains **no location sub-pages**. VON's per-location service
  list is not reachable by URL guessing — the healthline records substituted for it, and were
  better.
- `https://www.mhalliance.on.ca/sitemap.xml` → ⚠ **404 carrying a 268,510-byte WordPress theme
  body.** A very large body on a 404 reads like a successful read to any size-based heuristic.

### CPRI
- `https://cpri.ca` → **301** to `https://www.ontario.ca/page/child-and-parent-resource-institute-cpri`
  (200, 32,592 b). ⚠ `https://www.ontario.ca/page/child-and-parent-resource-institute` — the same
  path **without the `-cpri` suffix** — **404s**. Guessing the tidy slug loses the page.
- `https://www.ontario.ca/page/make-referral-child-and-parent-resource-institute-cpri` → 200,
  30,449 b, "Updated: April 20, 2026".

---

## Verified absences (grain · method · source)
1. **ELEVEN of thirteen ADP device classes have ZERO registered vendor anywhere in Middlesex
   County.** *Grain:* the province's complete vendor registry per device class, City column.
   *Method:* full enumeration of 4,908 rows across all 13 English CSVs. *Source:* data.ontario.ca
   CKAN, refreshed 2026-03-25.
2. **FOUR of the eight municipalities have ZERO ADP vendors of ANY class: Adelaide-Metcalfe ·
   Lucan Biddulph · Newbury · North Middlesex.** Same grain/method/source.
3. **No published ADP AUTHORIZER register exists, for any device class.** *Grain:* the whole of
   data.ontario.ca's ADP holdings. *Method:* CKAN package enumeration; the one package that would
   hold it (`assistive-devices-application-management-adam-system`) carries **zero resources**.
4. **No ODSP office anywhere in Middlesex County.** *Grain:* the province's per-address social
   assistance office register. *Method:* 41-term enumeration of `connector.aspx`. *Source:*
   officelocator.mcss.gov.on.ca, 2026-08-21.
5. **No county-tier alternative to the London MCCSS office for SSAH/ACSD.** Same grain/method.
6. **No accessible or volunteer transportation provider is located in, or names, Adelaide-Metcalfe,
   Lucan Biddulph, Middlesex Centre, Newbury, North Middlesex or Southwest Middlesex.** *Grain:*
   BOTH transportation taxonomy nodes of the Ontario Health atHome regional directory for the
   London-and-Middlesex region, both alphabetical runs. *Method:* taxonomy enumeration + each named
   operator's own record. *Source:* southwesthealthline.ca, records dated 2025-09 → 2026-06.
   ⚠ **Qualified deliberately:** this is an absence of a *named* service, not of service. VON
   Strathroy's own "Area Served" field says "Elgin and Middlesex" and VON Dorchester's says "Rural
   Middlesex and area". **"No provider names your town" and "no help available" are different
   findings** and the second is not what I found.
7. **CSCN has no office in Middlesex County.** *Grain:* CSCN's own `/contact` page, which lists all
   five of its locations (London, Owen Sound, Stratford, Windsor — the last three being DSO offices
   for other parts of the region). *Method:* first-party page, sitemap-enumerated.
8. **TVCC has no site in any Middlesex municipality except Strathroy.** *Grain:* TVCC's own
   "Maps and Directions" page listing all nine sites. *Method:* first-party page.

---

## What I could NOT settle
1. ⚠ **Which services actually run at the TVCC Strathroy site (114 Albert St, 519-245-0999).**
   The maps page gives address and phone only; no programme page names Strathroy. **This is the
   single highest-value open item in this modality** — a Strathroy-Caradoc or Southwest Middlesex
   family being told "London, 45 minutes" when the answer is "Strathroy, 10 minutes" is exactly the
   failure this product exists to prevent. One phone call to 519-245-0999 settles it.
2. **Whether VON will actually travel to Adelaide-Metcalfe, North Middlesex, Lucan Biddulph or
   Middlesex Centre.** The area-served field says yes (county-wide); the accessible-vehicle
   statement names only Strathroy-Caradoc, Thames Centre, Dorchester and Thorndale. One call to
   519-245-3170 settles it, per municipality.
3. **Whether `1-800-265-7058` and "Liz Dupuis, ext. 248" (Phase A's VON contacts) were ever right.**
   Both are absent from VON's own current pages and from the Ontario Health atHome record, which
   names **Kelly Noakes, 519-245-3170 ext 6410**. I could not find the Phase A source to compare,
   so I am recording a *do-not-ship*, not a *refutation*.
4. **Whether the Muncey → Sarnia ODSP result is a proximity artefact or a real First-Nations
   routing rule.** Chippewas of the Thames members may genuinely be served differently; the
   locator cannot distinguish.
5. **The ADP authorizer route for ADULTS.** TVCC/SAMS closes the paediatric seating question
   (0–18); I did not establish the adult equivalent (an ADP-registered OT/PT clinic, or Parkwood
   Institute's seating service). Flagged rather than guessed.
6. **Whether the London-Middlesex ADP vendor counts are stable.** The registry is five months old
   (2026-03-25) and I did not verify a single vendor's own currency. STRONG for existence and
   location, WEAK for currency, per the brief.

---

## Tool-call count and budget
- **Me (lead): ~55 tool calls** — roughly 30 Bash (each batching several curl/python operations;
  the ADP pull alone was 13 downloads inside one call and the office-locator sweep 41 HTTP requests
  inside one call), ~10 file writes/commits, 2 Read, 1 ToolSearch, **1 WebSearch**, 0 WebFetch.
- **WebSearch used by me: 1.** Direct URL probing, sitemap enumeration and register-driving did
  everything else, exactly as the brief advises.
- **I did NOT run out of search.** (Sub-agent WebSearch counts are in their own files and in the
  declaration below.)
- Wall time: roughly one working session, run concurrently with two sub-agents.

## Sub-agents declared
Both **Opus (claude-opus-5), named explicitly on the spawn**; both **one level deep**; both
**explicitly forbidden to spawn children**; both **instructed to write their file EARLY and re-save**
(the brief's rule that may not be briefed away).
1. **`04_provlocal_sub_mccss`** — MCCSS transfer-payment agencies (residential · respite · day ·
   community participation) as an explicit SEED SET, the dead `respiteservices.com` registry and
   its named host agency for this area, Community Networks of Specialized Care (South West) and the
   adult dual-diagnosis pathway, and the adult DD crisis/urgent-response door. Output:
   `notes/w1_pool/london/findings/04_provlocal_sub_mccss.md`.
2. **`04_provlocal_sub_children`** — Infant and Child Development, preschool speech (tykeTALK),
   Blind-Low Vision and Infant Hearing (three different lead agencies, three different catchments),
   the coordinated-access door and SmartStart Hub, children's mental-health lead agency, the
   Ontario Autism Program's LOCAL core-clinical-services providers, and the community legal clinic
   with an ODSP/appeals practice **including whether it holds satellite clinics in the county
   towns**. Output: `notes/w1_pool/london/findings/04_provlocal_sub_children.md`.

Returns from both are summarised at the end of this file once received.

---

## ⚠ SELF-CORRECTION LOGGED (added after the first pass)
I initially recorded, in §A of the findings file, that **"Ontario publishes no ADP authorizer list
— for any device class."** That is wrong for one class and I corrected it in place. The error came
from counting ROWS per file and reading the `City` column, without reading the `Device` column's
distinct values. **Twelve of the thirteen files carry device types; `communication_aids` carries
`Communication Aids (Clinics)` (43) and `Communication Aids (Individual Authorizers)` (45).**
Ontario therefore publishes an authorizer register for communication aids **inside a dataset titled
"vendors"**, and a keyword search for "authorizer" on data.ontario.ca would never find it.
**Method note for the next area: on any open-data register, enumerate the distinct values of EVERY
column, not just the one you came for.**

Corrected finding is in §A; the un-corrected claim survives nowhere in the findings file.

---

## Additional registers driven after the first save
- `southwesthealthline.ca/listServices.aspx?id=10448` (Financial Assistance for People with
  Disabilities) — **8 in-area, 24 outside-but-serving**, enumerated in full.
- `…id=10286` (Hearing Aids and Communication Devices) — **31 in-area, 1 outside**.
- `…id=10707` (Employment Assistance for People with Disabilities) — **14 in-area, 6 outside**.
- `…id=11020` (Prosthetics and Orthotics) — **6 in-area, 1 outside**.
- `…id=10321` (Transportation – Non-Accessible and Volunteer) — **9 in-area, 1 outside**.
- `alphaListing.aspx?filter=T&region=London` — used to find TVCC's own agency record (id 14803).
- Records pulled in full: 134727 (VON Passport), 14064 (MCCSS West Region), 11984 (Canadian Hearing
  Services London), 12903 (Easter Seals London), 13253 (ILCLA), 14630 (Parkwood Adult Wheelchair
  and Seating), 51926 (LEADS Strathroy), 14803 (TVCC agency), 191768 (TVCC Augmentative
  Communication).
- `sjhc.london.on.ca/areas-of-care/rehabilitation/wheelchair-and-seating-program/what-to-expect` —
  LOADED-OK, gave the "process takes several months" line.
- ⚠ `southwesthealthline.ca/searchResults.aspx?search=…` → **404.** The platform's keyword search is
  a **postback form** (`advancedSearch.aspx` with `__VIEWSTATE`, `__EVENTVALIDATION`,
  `ctl00$ContentPlaceHolder1$txtCommunityFilter` and `radCategories`), not a GET. **It also carries
  a per-COMMUNITY filter** which I did not exercise — noted as the cheapest next step for whoever
  wants a per-municipality enumeration of this index. **No result cap was observed on any node.**
- **WebSearch: 2 total** (the Employment Ontario SSM; the adult ADP seating authorizer). Both were
  used only to identify a body I then verified first-party. **I did not run out of search.**

## Second attempt at the TVCC-Strathroy question, and why it is still open
I re-checked the Strathroy site against a **second, independent index**: TVCC's own agency record on
the Ontario Health atHome directory (`displayService.aspx?id=14803`, last completely updated
**January 22, 2026**). It lists eleven named programmes (Adaptive Technology · Augmentative
Communication · Autism and Behavioural Services · Early Years · Family and Community Services ·
Foundational Family Services · PABICOP · School Therapy Services · Seating and Mobility ·
tykeTALK), gives the address as **779 Base Line Rd E only**, and states Area Served as
"Southwestern Ontario". **Neither TVCC's own site nor the regional directory attributes any
programme to the Strathroy site.** Two independent sources, same silence — so this is a genuine
publication gap, not a failed search, and it needs a phone call to **519-245-0999**.

---

## SUB-AGENT RETURN 1 of 2 — `04_provlocal_sub_children` (Opus, declared)
**File on disk and verified by me: `notes/w1_pool/london/findings/04_provlocal_sub_children.md`,
112 KB / 622 lines.** Reported **~58 tool calls, 4 WebSearch of its ~35 budget, ZERO sub-agents,
and "I did not run out of search."**

**What it returned (counts):** 12 HIGH · 3 MEDIUM-HIGH · 2 LOW + 11 leads from a stale register.

**The three things worth the orchestrator's attention:**
1. **⚠ SEVEN DIFFERENT CATCHMENTS, MOSTLY FROM ONE AGENCY.** TVCC's SmartStart Hub (7 counties),
   tykeTALK (3), Blind-Low Vision EIP (8, **including Lambton**), Infant Hearing (the same 8 but
   ages **birth–6**, not birth–school-entry), School Therapy (7 + two named First Nations schools),
   OAP Entry to School (7), OAP Caregiver-Mediated Early Years (**10**, including Windsor and
   Sarnia). And **OAP Foundational Family Services has NO catchment at all** — "regardless of where
   you live". This is the measured "three service areas, one row" defect, and here it is **seven**.
   It composes with my own §B finding that **CSCN also has three different catchments** (Passport 10
   counties · DSO SWR 10 · Children's Services 5). **No row in this area may inherit a sibling's
   catchment field.**
2. **The Infant and Child Development Program is NOT CALLED THAT HERE.** It is the **Home Visiting
   Program for Infants (HVPI)**, and it is sponsored by **CPRI** — not by TVCC and not by a
   community agency. ⚠ **Independently corroborated by me from the opposite direction:** I found
   HVPI on ontario.ca's CPRI page with its own catchment sentence ("children up to age 6 that have
   or are at risk of having a developmental delay in **London-Middlesex**, Oxford, Elgin, Huron and
   Perth counties") before seeing the sub-agent's return. **Two independent sources, same answer.**
   A place-name grep of the provincial ICDP register would have returned nothing for this area.
3. **The legal-clinic satellite question is ANSWERED, and the answer is NO — with a positive
   control.** **Neighbourhood Legal Services (London & Middlesex) Inc. ("NLSLM")** holds **no**
   satellite or outreach clinics in the county towns. The evidence is not a failed search: Legal
   Aid Ontario's register (62 records, enumerated in full via its RSS feed after the JS directory
   resisted) **carries satellite offices as separate records for seven other clinics**, and NLSLM
   appears **once**. Its own `/outreach/` page is a 2017 orphan with three lines of body.
   ⚠ **And the sub-agent correctly refused to turn that into "no help in Middlesex":** **Vanier
   DOES run in-person walk-in clinics in Strathroy, Parkhill, Glencoe, Dorchester and Lucan.**

**Other material it settled that bears on my own sections:**
- **Vanier Children's Mental Wellness is the MCCSS-designated CYMH Lead Agency for the
  London-Middlesex service area**, with the designation quoted from its own `/lead-agency` page,
  and it **enumerates the seven funded CYMH agencies** — which includes **CSCN**, the same body
  that runs DSO SWR and Passport (§B). **871 Trafalgar Street, London N5Z 1E6 · 519-433-3101.**
- **Tandem (519-433-0334, 24/7)** is both the children's crisis line and the **coordinated-access
  door for children's LIVE-IN treatment**, and the referral pathway it names covers **CPRI** —
  which links directly to my §G and to CSCN's "Access to Inpatient Services at CPRI".
  ⚠ Its live-in catchment (London-Middlesex + Huron Perth + Oxford Elgin) is **wider** than its
  crisis/intake catchment (London-Middlesex). Do not merge them.
- **Autism Ontario's London chapter no longer exists as a chapter** — checked before anything was
  authored.
- ⚠ **A flag against a SHIPPED row, correctly raised one-sided:** `prog_osp_west_hamilton`
  ("Ontario Structured Psychotherapy — West Region (Hamilton)") **names "St. Joseph's Health Care
  London" as a co-lead while being area-scoped to Hamilton.** The sub-agent had only one side and
  said so rather than asserting a correction. **I independently hit the same body from the ADP
  direction (§I, Parkwood Institute).** Cheap check for the verifier: does OSP West Region cover
  London-Middlesex? If yes, a London family is being denied an answer we already hold.
- ⚠ **Because OAP Foundational Family Services has no geography, six ALREADY-CARRIED OAP providers
  (Kerry's Place, Kinark, Catulpa, ErinoakKids, Woodview, Bethesda) are available to London
  families.** If any carried row scopes FFS to its own region, that is a catchment error against
  the province's own words. **This is a defect claim about shipped rows and it is one-sided —
  verify before acting.**

**What it could not settle:** TVCC's four unnamed C-MEY partner agencies · the Vanier Talk-In
schedule (which town, which day, which hours — the part a Glencoe family actually needs) · which of
TVCC / Western University / Woodstock Hospital delivers tykeTALK therapy locally · Tandem's "As of
April 1" has **no year** on the page · an 11-year-stale (2013) local autism directory whose 11
providers (including a Salvation Army Village overnight children's respite and a CSCN "Local
Respite Network") are identified but un-rechecked · specialty legal clinics.
⚠ It also flagged **"CSCN remains unworked — the most cross-referenced gap in the area."**
**That gap is CLOSED by my §B**, which was running concurrently.

---

## SUB-AGENT RETURN 2 of 2 — `04_provlocal_sub_mccss` (Opus, declared)
**File on disk and verified by me: `notes/w1_pool/london/findings/04_provlocal_sub_mccss.md`,
1,697 lines / 128 KB.** Reported **≈70 tool calls (~110 distinct URL fetches), 4 WebSearch of its
~35 budget, ZERO sub-agents, and "I did not run out of search."**

**What it returned:** **30 candidates — 22 HIGH, 6 MEDIUM, 2 LOW-on-catchment · 4 verified
absences · 3 duplicate-risk "extend, don't author" flags** (Karis — London is its *South* District,
with an address and phone our carried row lacks; Goodwill Ontario Great Lakes; Recreational
Respite).

**The three things worth the orchestrator's attention:**
1. ⚠ **THE TASK BRIEF'S PREMISE WAS WRONG — A TPA REGISTER IS PUBLISHED.** My spawn instruction
   repeated the measured finding that "no TPA register is published, all 21 relevant
   data.ontario.ca datasets carry zero resources," and told the sub-agent to treat its output as a
   seed set. It came back with **`https://www.dsontario.ca/funded-services` (revised 2026-03-23)**,
   which lists DSO's ministry-funded partner agencies **by county, under a literal
   `London– Middlesex:` heading, with 19 agencies.** It sits inside collapsed accordions — the
   measured trap from a past area — **but the text ships in the HTML and `curl` enumerates it.**
   **§1 of its file is an ENUMERATION, not a seed set.** ⚠ **This should be propagated to every
   other area in the wave.**
   It also corrects the agency names my own brief guessed: **there is no "Community Living
   Strathroy-Caradoc"** — the county body is **Middlesex Community Living** (that word order; six
   domain guesses failed before the register gave it).
2. ⚠ **THE RESPITE-REGISTRY STORY INVERTS TWICE, and the second inversion is the find.**
   `respiteservices.com`'s closure notice enumerates **16 successor host agencies and
   London/Middlesex is NOT among them** — which reads as "this area had no host". But **Wayback CDX
   proves a `LondonMiddlesex` sub-site ran from 2008-09-11 to 2024-07-19**, which **refuted the
   sub-agent's own first absence claim before it left the file.** The archived Contact Us and SSAH
   pages name the host: **VON Middlesex-Elgin** — which is alive in 2026, and which is **also the
   local SSAH application agent** (see my §K2). Its Family Supports suite includes a **Host Family
   Respite programme whose only location in Canada is Middlesex-Elgin**, plus **previously unknown
   Strathroy and Dorchester offices** — the **Strathroy one runs a day programme with THREE
   OVERNIGHT RESPITE BEDS and is the only source anywhere that names Adelaide-Metcalfe.**
   ⚠ That last point partially answers my own §F verified absence about Adelaide-Metcalfe.
   ⚠ **The asymmetry it measured is the finding a caregiver needs:** even at its fullest the
   registry listed **four provider organisations for London and two for Middlesex**, and the only
   Middlesex out-of-home respite option was **a summer camp for adolescents.**
3. ⚠ **DUAL DIAGNOSIS IS FULLY ANSWERED, AT THREE TIERS.** **Community Networks of Specialized Care
   — South West's accountability agency is Regional Support Associates** (genuinely a different
   body from our carried `loc_cnsc_central_east`, whose host is CLH Midland — **so no duplicate**).
   Its **Dual Diagnosis Justice Case Management** is **the one self-referral door in a
   DSO-gated sector.** Adults: **St. Joseph's Parkwood Dual Diagnosis Program — a 12-bed inpatient
   unit, ages 18–64, OHIP-covered, Coordinated Access 519-631-6568 ext 48000**, index record
   updated **2026-08-20**. Children: **CPRI's Dual Diagnosis Behaviour & Anxiety Clinic, ages
   2–18**, in London — which is the same CPRI I worked independently in §G. Plus **Crest Support
   Services (Lucan)** runs dual-diagnosis residential beds **accepting self-referrals**.

**Secondary findings that bear on my sections:** Crest names **four of the eight** municipalities it
serves (Ilderton, Ailsa Craig, Granton, Lucan) · **Quad County Support Services is based in
Wardsville** (Southwest Middlesex) · **Four Counties Health Services in Newbury** runs a **$13/day**
adult day programme — a funded service physically in the smallest municipality in the area, which is
a direct partial answer to my §A "Newbury has nothing" framing · **Middlesex Community Living
publishes a $40/day respite fee** · **Salvation Army London Village is the only body whose own
stated catchment is "London and Middlesex County"** · **Hutton House "Day Break" day-respite is
bought with Ontario Health atHome hours (up to 20/week), not Passport and not SSAH** — "a family
told 'respite comes from DSO' will never find it."

**Traps it recorded for the shared list:** "Forward House of London" is **not** forwardhouse.ca
(that is a men's shelter) · Salvation Army London Village has **two** adult day programmes and one
is dementia-only · **PHSS is aliased "Participation House London"** against our two existing,
unrelated Participation House rows · **three new blocked/empty-200 variants: a 114-byte parked 200
(`communitylivinglondon.ca`), a 111 KB *404*, and an HTTP 525.**

**What it could not settle (15 open items named in its file):** Crest's and Quad County's stated
catchments · first-party legs for St. Joseph's, CPRI and Dale Brain Injury Services · Regional
Support Associates' London satellite address · **what sits behind 519-673-6617** — ⚠ **I settled
that one independently: it is the London Middlesex Community Support Services Network central
intake, full record in §F** · whether "Michelle Palmer, Executive Director" appearing at both
Community Living London and New Frontiers is a shared executive or a stale record.

---

## FINAL BUDGET FOR THE WHOLE AGENT TREE
| | tool calls | WebSearch |
|---|---|---|
| Me (lead, Opus) | ~70 | **2** |
| `04_provlocal_sub_children` (Opus) | ~58 | 4 |
| `04_provlocal_sub_mccss` (Opus) | ~70 (~110 URL fetches) | 4 |
| **Total** | **~200** | **10** |

**Nobody ran out of search. The tree used 10 WebSearch calls of the ~200 shared ceiling — 5%.**
Registers, sitemaps, CKAN, AJAX endpoints, `wp-json`, RSS and Wayback CDX did everything else.
**Two sub-agents, the brief's cap, both one level deep, both Opus and named on the spawn, neither
permitted to spawn children and neither did.**
