# FINDER 07 — hunt record (York, W0 Part 2)

Written early per brief v1.13; re-saved as the sweep proceeded. **The early write paid off: a host
sleep killed this agent mid-response at ~16:09 and `07_blindspots.md` (48 KB at that point) survived
on disk. This hunt file and the extract were completed after the resume.**

---

## 0. HOW THIS RUN WENT — the honest frame

- **SUB-AGENTS: 2 ATTEMPTED, 0 SPAWNED.** Both `Agent` calls were **refused by the session's
  concurrency ceiling**: *"Concurrent subagent limit reached. You can run 20 subagents at once. Do
  not retry."* I did not retry, per the instruction. **All four axes were run single-threaded by me.**
  - Sub-agent A would have taken **Axis 2 (meals)** — full prompt written, 9 municipalities, verbatim
    eligibility, an out-of-scope register, output to `07_sub_a_meals.md`.
  - Sub-agent B would have taken **Axis 3 (MyCommunityHub + DSO CER)** — output to
    `07_sub_b_mych_dso.md`.
  - **Neither file exists.** Anyone looking for them should not go hunting.
- **WebSearch budget: NOT exhausted.** I used **2 WebSearch calls in total** (paediatric neurology;
  the Housing with Supports per diem). Everything else was direct URL probing, sitemap enumeration,
  directory taxonomy and one REST API. **The line "I ran out of WebSearch budget" does NOT apply to
  this finder.**
- **Tool calls: ~78** over roughly two hours including the resume.
- **⚠ Two axes were narrowed on purpose after reading the prior files**, and this is the single most
  important thing for the consolidator to know:
  - **Axis 4 was NOT open.** My task said *"the cell nobody has closed."* Finder 03's housing
    sub-pass had already **filled it** (Housing with Supports, 24 homes, eligibility quoted, Lodging
    Bylaw read), and finder 05 filled it independently (22 homes, all northern). I therefore scoped
    to what was genuinely open — **the operator-side who-pays prose and the per-diem rate**.
  - **Axis 3's DSO half turned out to be an absence**, already established by finder 04 via a
    different route. I confirmed it three more ways rather than re-deriving it.

---

## 1. FILES READ OFF DISK BEFORE STARTING (per task)
- `notes/w0p2_pool/00_finder_brief.md` (v1.13) — read in full
- `notes/w0p2_pool/00_inventory_york.md` — read in full
- `notes/w0p2_pool/york/00_orchestrator_browser.md` — read in full (B1–B12)
- `notes/w0p2_pool/york/02_211index.md` + `02_211index_extract.md` — grepped + read the relevant
  records (epilepsy record 32; CHATS record 31; the "still unswept" note at `02_211index.md:261`)
- `notes/w0p2_pool/york/03_cmsm.md` (grep) · `03_sub_housing.md` (read §HEADLINE, §1b, §method) ·
  `03_cmsm_hunt.md` (grep) · `04_provlocal_extract.md` (grep) · `06_snowball.md` (grep)
- `notes/w0p2_pool/01_municipal_extract.md` — read the first 60 lines to copy the extract shape
- `data/local_resources.csv`, `data/*.csv` — grepped directly, per the peer instruction to diff
  claims against the row as carried

### What the prior files already established on my axes (so I extended, not repeated)
- **AXIS 1:** finder 02 found *"Epilepsy York Region (6 records)"* in 211Central, dispositioned SHIP,
  but flagged the hook as *"open-access prose… not an eligibility gate"* and captured **no
  organisational identity, no catchment in the org's own words, no phone, no service list, no
  currency beyond the 211 record date**.
- **AXIS 2: zero prior coverage.** `grep -rin "meals on wheels|meal delivery|home-delivered
  meal|congregate din|frozen meal"` over the whole `york/` pool → **NO MATCHES AT ALL.** The Hamilton
  critic's finding replicates exactly: nobody on this York sweep looked.
- **AXIS 3:** `02_211index.md:261` — *"Still unswept on this axis: MyCommunityHub and the DSO Central
  East agency list. The dead sub-agent claimed to have enumerated MyCommunityHub (37 agencies) but
  saved nothing, and I did not reach either source."* Confirmed unswept.
- **AXIS 4:** filled by finder 03 (and again by 05); the open item was the money —
  `03_cmsm_hunt.md:109` *"NOT ESTABLISHED — the Housing with Supports per diem / personal-needs
  allowance."*

---

## 2. QUERY / SOURCE LOG — everything, including the empty results

### AXIS 1 — epilepsy
| Source / query | Result |
|---|---|
| Domain probe `epilepsyyork.org` | **200** |
| `www.epilepsyyork.org` | 200 → redirects to apex |
| `epilepsyyorkregion.ca` | **000 (does not resolve)** — guessed, wrong |
| `www.epilepsyyorkregion.com` | **000** — guessed, wrong |
| `epilepsysimcoe.ca` | **000** — guessed, wrong; and the province's register later confirmed **no Simcoe epilepsy agency exists** |
| `epilepsyontario.org` | **200** |
| `211central.ca/record/97166110/` | **200** — the EYR Resource Centre record; gave the website link that started the chain |
| `epilepsyyork.org/sitemap.xml` → `sitemap.website.xml` | **200, 31 URLs — full site enumerated** |
| `/our-agency`, `/social-programming`, `/education-%26-training`, `/goh-summer-camp`, `/support-groups`, `/community-outreach`, `/contact-us-1`, `/webinars`, `/links`, `/spark-sheets` | **all 200** |
| `epilepsyontario.org/sitemap_index.xml` | **not XML** — returned the HTML home page |
| `epilepsyontario.org/agency/?region=ontario` (page 1) and `/agency/page/2/?region=ontario` | **200 + 200 — complete 15-record enumeration, both pages read** |
| `epilepsyontario.org/agency/epilepsy-york-region/` · `/agency/epilepsy-toronto/` | **200 + 200** — the AREAS SERVED fields that settled the catchment boundary |
| `dogguides.com/programs/seizure-response/` | **200 — and it carries the closure notice** |
| `dogguides.com/programs/` | **404** (guessed) |
| `dogguides.com/dog-guide-programs/` | **404** (guessed; the nav label is "Dog Guide Programs" but the slug differs) |
| **WebSearch #1** — `"paediatric neurology" OR "pediatric neurology" clinic York Region Ontario Mackenzie Health Southlake epilepsy children` | **thin/negative** — returned SickKids, McMaster Children's and several US hospitals; **no dedicated paediatric neurology or epilepsy clinic page for any York hospital**; the only York-based paediatric neurology surfaced was private practice (Maplekidz, Vaughan), which is OUT of scope |
| `grep -ri "lions foundation\|dog guides\|seizure response\|epilepsy" data/` | **hits ONLY in `data/diagnoses.csv`** (Dravet, Tuberous Sclerosis) — **epilepsy is a zero-service diagnosis in Antonio today** |

### AXIS 2 — meals
| Source / query | Result |
|---|---|
| `grep -rin "meals on wheels\|meal delivery\|home-delivered meal\|congregate din\|frozen meal" notes/w0p2_pool/york/` | **ZERO MATCHES** — the measured blind spot, confirmed on this sweep |
| `centralhealthline.ca/` | **200**; nav yielded only two category entries, so I went to the category tree |
| `centralhealthline.ca/listCategories.aspx?id=10012` (Home Health and Community Supports) | **200 — 70 service categories enumerated**, and it exposed the **`&region=` query parameter** (Central / NorthYork / Etobicoke / YorkToronto / **YorkRegion** / SouthSimcoe) |
| `listServices.aspx?id=10107&region=YorkRegion` (**Meal Delivery Services**) | **200 — 6 records.** ⚠ Not a round number ⇒ **no cap hit** |
| `listServices.aspx?id=10887&region=YorkRegion` (**Congregate Dining**) | **200 — 1 record**, and it is a *virtual* programme ⇒ recorded as a source-scoped absence |
| `listServices.aspx?id=10883&region=YorkRegion` (Community Support Services) | **200 — 14 records**; used to catch operators filed outside the meals node (Carefirst, Social Services Network, CANES, Elizz, Arthritis Society) |
| `displayService.aspx?id=` 142456, 225151, 142408, 142441, 166572, 143509, 132244, 50230, 131660 | **all 200** — the nine records behind the SHIP / OUT-OF-SCOPE tables |
| `chats.on.ca/` | **200** (note: `www.chats.on.ca` 301s to the apex) |
| `chats.on.ca/in-home-services/meals-on-wheels/` | **200 — and it publishes NO eligibility section at all** |
| `chats.on.ca/getting-started/` | **200 — "older adults and their caregivers", no disability anywhere** |
| `www.chats.on.ca/sitemap_index.xml` | **301, no sitemap served** |
| `langarseva.ca` | ⚠ **NOT PROBED** — a gap; the record cites it and I did not load it |
| `circleofcare.com/meals-on-wheels` | ⚠ **NOT PROBED** — a gap |

### AXIS 3 — MyCommunityHub
| Source / query | Result |
|---|---|
| `https://www.mycommunityhub.ca` | **000 — DNS failure. The `www` host does not resolve.** A finder probing only `www.` would call this site dead |
| `https://mycommunityhub.ca/` | **200** |
| `mycommunityhub.ca/sitemap.xml` · `/robots.txt` | **both empty** |
| `v2.mycommunityhub.ca/` | **200 — Angular SPA shell only**; routes are hash fragments (`#/list?f={…}`), invisible to crawlers and to WebFetch |
| `v2.mycommunityhub.ca/assets/config/config.js` | **200 — gave up `window.apiUrl` and `window.mdpLoginUrl`** (the MyDirectPlan link) |
| `api.v2.mycommunityhub.ca/api/agency` · `/Agency` · `/agency/list` · `/agency/all` · `/organization` · `/organizations` · `/lookup/agency` · `/public/agency` · `/event` · `/events` · `/program` · `/offerings` · `/courses` · `/classes` · `/items` · `/catalog` | **all 404** |
| `api.v2.mycommunityhub.ca/api/activities` | **401** (authenticated) |
| **`api.v2.mycommunityhub.ca/api/agencies`** | **200 — `totalCount: 42`.** ⚠ Default page size 25; `?pageSize=100` returned all 42. **The front page's accordion shows 37 — the API has 42** |
| **`api.v2.mycommunityhub.ca/api/programs?pageSize=500&pageNumber=1..3`** | **200 — `totalCount: 1132`, all retrieved** |
| Pagination probes: `&skip=500`, `&offset=500`, `&cursor=500`, `&start=500`, `&pageIndex=1` | ⚠ **ALL SILENTLY IGNORED** — each returned the identical first record (id 55925). **Only `pageNumber` paginates.** A finder using `skip=` would have reported 500 programmes and believed it had them all |

### AXIS 3 — DSO Central East
| Source / query | Result |
|---|---|
| `dsontario.ca/` | **200**, full anchor graph extracted |
| `dsontario.ca/sitemap.xml` · `/sitemap_index.xml` · `/wp-sitemap.xml` | **all 404** |
| `dsontario.ca/agencies/dso-central-east` | **200 — catchment, offices, phone, TTY, compliance status. NO agency list** |
| `dsontario.ca/resources/community-resources` | **200 — a list of ~13 PROVINCIAL bodies, not a regional directory** |
| `dsontario.ca/find-your-area-dso` | **200, "Revised June 17, 2026" — a geography index, not an agency index** |
| `connectability.ca` · `iflibrary.ca` | ⚠ **NOT PROBED** — named by DSO, not loaded by me |
| `dsontario.ca/agencies/dso-toronto` | ⚠ **NOT LOADED** — the front page carries a live *"Important DSO Toronto Service Interruption Notice"* banner. **Flagged to the Toronto dossier** |

### AXIS 4 — residential care, operator side
| Source / query | Result |
|---|---|
| `centralhealthline.ca/listCategories.aspx?id=10054&region=YorkRegion` (**Residential Care**) | **200 — 13 subcategories** |
| `listServices.aspx?id=10664&region=YorkRegion` (**Housing and Residential Care for People with Mental Illness**) | **200 — 26 records** (16 York, 10 out-of-area false positives) |
| `listServices.aspx?id=10158&region=YorkRegion` (**Retirement Homes**) | **200 — 48 records.** Scanned, **not worked up**: overwhelmingly commercial seniors residences (Amica ×4, Chartwell ×6, Sunrise ×4, Delmanor, Aspira, V!VA…) which the brief puts out of scope |
| `displayService.aspx?id=` 130747 (Halsey), 130787 (Heritage), 130227 (Brown's), 130727 (Gordon's), 130877 (Jay-Kare), 130440 (Palmer Home) | **all 200** — the eligibility and fee prose |
| `cmha-yr.on.ca/get-support/community-homes-for-opportunity-16` | **200 — the CHO page, the biggest find on this axis** |
| **WebSearch #2** — `York Region "Housing with Supports" per diem rate domiciliary hostel personal needs allowance Ontario 2026` | **no rate returned**, but it surfaced the **Standards of Care PDF (`york.ca/media/107186`)**, which finder 03 did not have |
| `york.ca/media/107186/download?attachment=` | **HTTP 200, `application/pdf`, 1,062,886 bytes, 51 pages.** Extracted locally with `pypdf` per the brief's big-PDF recipe |
| Regex for every dollar figure across all 51 pages | **exactly three hits** — the $10,000 asset limit and two $200 equipment thresholds. **No per-diem figure. No Personal Allowance figure** |
| `grep -ri "Community Homes for Opportunity\|Housing with Supports\|Langar\|Circle of Care\|Dog Guides" data/` | **ZERO hits for all five** |
| Individual records for YSSN Crisis Beds (218934, 207506), CMHA Support Within Housing (195539), LOFT Crosslinks (199829) | ⚠ **NOT OPENED** — titles captured from the enumeration only |

---

## 3. BLOCKS, AND HOW I GOT ROUND THEM (or didn't)

| Block | Route round it |
|---|---|
| `www.mycommunityhub.ca` **DNS failure** | Dropped the `www.` — the apex resolves. **A finder probing only `www.` reports this platform dead** |
| MyCommunityHub is a **JS SPA with hash-fragment routes** — no sitemap, no robots, nothing for a crawler | Read the SPA's own `assets/config/config.js` for `window.apiUrl`, then drove the **REST API directly**. Got a complete 42-agency and 1132-programme enumeration a browser pass could not have produced |
| MyCommunityHub programmes endpoint **caps at 500** and ignores `skip`/`offset`/`cursor` **silently** | Found `pageNumber` by differential testing (comparing the first record id across parameter spellings) |
| `dsontario.ca` has **no sitemap at any of three conventional paths** | Extracted the full anchor graph from the rendered home page instead; the `/agencies/dso-central-east` slug was inferred from the `/agencies/dso-toronto` banner link |
| `epilepsyontario.org/sitemap_index.xml` returns HTML, not XML | Used the agency-list plugin's own `?region=` query parameter and its pagination instead — which produced a *complete* enumeration, better than a sitemap |
| CHATS's own site publishes **no eligibility** for Meals on Wheels | Went to the **funder's registry** (`centralhealthline.ca`, maintained by Ontario Health atHome), which publishes an explicit "Eligibility / Target Population" field per service. **This is the whole reason the Hamilton trap works** |
| `york.ca/media/107186` is a **1 MB PDF** | curl with a browser UA to disk, then `pypdf` locally — the brief's recipe, and it was needed |
| **Internet Archive / Wayback CDX** | ⚠ **NOT USED ON THIS RUN.** No source needed dating: every domain I probed either resolved (200) or was a guessed URL I could abandon. **I did not hit the "temporarily offline" condition because I never called CDX.** Recorded so nobody reads its absence as a failure |

---

## 4. VERIFIED ABSENCES — with the METHOD named

1. **No DSO Central East (or any DSO) per-region agency list exists.** *Method:* four loaded pages on
   `dsontario.ca` — home anchor graph (sitemaps 404 at three paths), the DSO CER agency page, the
   Community Resources page (which is provincial, not regional), and the Find-Your-Area-DSO page
   (geography, not agencies). **Independently corroborated by finder 04** via a different route
   (`04_provlocal_extract.md:418`). **Two finders, two methods, same answer.**
2. **The Housing with Supports per-diem rate and Personal Allowance amount are not published
   anywhere.** *Method:* full-text extraction of the **51-page governing Standards of Care document**
   — the document that *defines the rate's role in the income formula* — plus a regex for every
   dollar figure in it (three hits, none of them the rate), plus one targeted web search.
   **Corroborated by finder 03's independent negative** over budget documents and annual reports
   (`03_cmsm_hunt.md:109`). **Stop looking; phone.**
3. **No in-person congregate dining programme is listed for York Region in Ontario Health atHome's
   directory.** *Method:* **taxonomy enumeration**, not keyword search — `listServices.aspx?id=10887`
   filtered `&region=YorkRegion`, returning one record which is virtual. ⚠ **Scoped to this source**;
   municipal seniors-centre lunches would sit outside it and would be seniors-scoped anyway.
4. **No paediatric epilepsy / neurology clinic with a York catchment was established.**
   *Method:* the province's epilepsy-agency register enumerated in full (no clinic in it); EYR's
   complete 31-URL site (no clinic partner, no medical service); one web search (no York hospital
   clinic page). ⚠ **PROVISIONAL — MEDIUM strength.** I did **not** drive centralhealthline's clinic
   taxonomy, did not exhaust the hospitals' own programme indexes and did not phone. **Do not close
   the cell on this.**
5. **The "Penmore Financial Child and Youth with Epilepsy Awards" is absent from EYR's own website.**
   *Method:* full sitemap enumeration — all 31 URLs of `epilepsyyork.org`. It appears **only** on
   Epilepsy Ontario's agency record. ⚠ This is an absence *on the operator's site*, not evidence the
   award has ended. → PHONE.
6. **Carefirst runs no meal programme.** *Method:* its centralhealthline org record enumerates 17
   named services and not one is a meal service. Recorded so nobody sweeps it again for meals.

---

## 5. WHAT I COULD NOT SETTLE

- **The under-65 door on CHATS Meals on Wheels.** The funder's registry says *"and adults with
  disabilities"*; the operator's own site never mentions disability. One source each way. → PHONE.
- **Why four operators (Brown's, Gordon's, Jay-Kare, Palmer Home) appear in the funder's directory
  but not on York Region's published Housing with Supports list.** Either they are unsubsidised, or
  the Region's list is incomplete. I could not tell which.
- **The 24-vs-22 home-count discrepancy** between finder 03 (24, from york.ca) and finder 05 (22).
  The Region's page is the authority and should be re-counted once.
- **Contact details for Langar Seva** — I never extracted the phone block from its record, and never
  loaded `langarseva.ca`.
- **Circle of Care's meal pricing** — *"Call Circle of Care for list of pricing"*, and I did not load
  `circleofcare.com/meals-on-wheels`.
- **Lions Foundation Dog Guides cost** — widely described as free; I loaded no page saying so.
- **The four leads I named but did not open:** YSSN Crisis Beds ×2, CMHA Support Within Housing,
  LOFT Crosslinks — titles only, from the enumeration.
- **ConnectABILITY and IF Library** — named by the DSO, not loaded by me.
- **Reena's own site** (`reena.org`) — I have the API record and the carried row, but did not load
  the org's own pages to confirm its York service catchment in its own words.

---

## 6. HOW EACH ASSIGNED AXIS LANDED

| Axis | Verdict | One line |
|---|---|---|
| **1 — Epilepsy-specific services** | ✅ **SETTLED** | **Epilepsy York Region** worked up to the full six-test bar; catchment read municipality-by-municipality off the province's own register; **no York family routes to Toronto or Simcoe**; **Seizure Response Dog Guides intake is CLOSED** and EYR still refers families there. Only the paediatric-clinic sub-question is provisional. |
| **2 — Home-delivered meals with disability eligibility prose** | ✅ **SETTLED** | The Hamilton blind spot **replicates exactly**, and the mechanism is now demonstrated rather than assumed — **CHATS's own site never mentions disability; the funder's registry does.** Three shippable operators, five recorded out-of-scope with their excluding quotes, all nine municipalities covered. |
| **3 — MyCommunityHub + DSO CER agency list** | ✅ **SETTLED (both halves)** | MyCommunityHub swept **completely via its REST API** (42 agencies, 1132 programmes) — it yields **almost no new York agency** (one: Reena) but it yields **published support-ratio pricing**, the fee-for-service axis. The DSO CER agency list is a **verified absence**, corroborated by finder 04. |
| **4 — `residential_care_subsidy`, operator side** | ⚠ **PARTLY SETTLED — and the cell was already filled before I started** | **My operator-side work AGREES with finders 03 and 05**: Housing with Supports is real, and the northern skew is real (Gordon's is in Holland Landing; the whole set is northern). New from me: **Community Homes for Opportunity** as a contradicting intake route, four operators missing from York's list, the dual subsidised/private-pay model in the operators' own words, and the **Standards of Care PDF** with its $10,000 asset limit and income formula. **Unsettled: the per-diem rate — now a two-source verified absence.** |

---

## 7. TOOL-CALL COUNT AND SUB-AGENTS

- **Own tool calls: ~78** (≈40 Bash/curl-and-parse, 2 WebSearch, 2 refused Agent calls, the rest
  Read/Write/Edit and file greps).
- **Sub-agents: 2 attempted, 0 spawned** — both refused by the session concurrency ceiling, not
  retried. **No `07_sub_a_*.md` or `07_sub_b_*.md` file exists.**
- **WebSearch budget: NOT exhausted (2 calls used).**
- Roughly two hours wall clock, including a host-sleep interruption at ~16:09 and a resume.
