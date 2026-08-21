# Hunt record — sub-agent B (pass 2): Angle 4 registers, Angle 5 institutions
Ottawa (single-tier). 2026-08-21. Model named on spawn: **opus**. **Sub-agents spawned: NONE** (forbidden by my task).
STATUS: COMPLETE.

## "I ran out of search"
NO — see the full statement at the end of this file. 7 of ~200 WebSearch calls used.

## Preliminaries
- Read `/notes/w1_pool/00_finder_brief.md` in full.
- Read all **396** names in `ottawa_pool.csv` (printed the whole `name` column via csv.DictReader, not a grep).
- Read the headings of pass 1's `_subagent_axis6_institutions.md` so as not to redo it: it covered Algonquin (Horizons LIFE), La Cité (ICEC), Carleton (READ), uOttawa (CPSR), CHEO (FFS), TOHRC (**only** Driving / Chronic Pain / RCAC), Perley (ADP, Guest House, ASVLC, Frailty CoE). Everything I report below is outside that set.

## ANGLE 5 — method and per-institution log

### The Ottawa Hospital Rehabilitation Centre (TOHRC) — ENUMERATED, not searched
- Client behaviour: bare `curl` on `…/rehabilitation-centre/` and `…/specialty-services-care-stream/` (trailing slash) → **301**. Adding `-L` + a Chrome User-Agent + `--compressed` → **200, 141,013 bytes**. So the "block" was a trailing-slash redirect, not a WAF. I did **not** need `r.jina.ai` on this host (pass 1 recorded r.jina.ai as returning only chrome here — consistent).
- Enumeration: regex-extracted every `href` under `/en/departments-and-services/rehabilitation-centre` from the `programs` page. That is the hospital's own care-stream tree, **20 child URLs** across four streams (ABI, Locomotor, Neuromuscular, Specialty Services) plus discharge-planning / facilities / inpatient-referrals / our-team / research.
- Pages fetched and BODY-READ (all 200, byte counts recorded): programs 166,569 · augmentative-communication-and-writing-service 143,396 · rehabilitation-engineering 145,981 · prosthetics-services 142,935 · orthotic-services 147,739 · chiropody-and-pedorthics 150,507 · abi-care-stream/abi-outpatient-services 150,627 · abi-care-stream/behavioural-rehabilitation-service 153,131 · abi-care-stream/robin-easey-centre 168,442 · neuromuscular-care-stream/als-clinic 152,558 · neuromuscular-care-stream 144,729 · locomotor-care-stream/locomotor-outpatient-services 155,140.
- Note: the same services are reachable under TWO path shapes (`/rehabilitation-centre/<svc>` and `/rehabilitation-centre/specialty-services-care-stream/<svc>`); both 200. Worth recording so a future URL check does not read one as dead.
- **Unretrieved artefact (flagged, not claimed):** the ALS page names an "ALS Integrated Care Pathway for the Champlain District" containing "a list of local resources… at different stages of the disease." The link target was not in the HTML I extracted. Not chased this pass.

### The Royal — ENUMERATED from its own sitemap (zero WebSearch)
- `https://www.theroyal.ca/sitemap.xml` → 200, Yoast index, 12 child sitemaps. `directory-sitemap.xml` (`lastmod 2026-08-20`) → **24 URLs = the complete programs/clinics/services directory**:
  interventional-psychiatry-program · ontario-structured-psychotherapy-osp-program · spiritual-cultural-health-program · prompt-care-clinic · retail-pharmacy · raam-clinic · integrated-forensic-program *(= pool O337)* · frontline-wellness-program · operational-stress-injury-osi-clinic · substance-use-concurrent-disorders-program · sexual-behaviours-clinic · schizophrenia-recovery-program · ozerdinc-grimes-family-regional-psychosis-clinic · community-mental-health-program *(parent of pool O073 FACT-DD)* · adult-general-psychiatry · telemedicine · geriatric-psychiatry-program *(65+, OUT of scope)* · youth-psychiatry-program · long-term-care · lab-diagnostic-services · urgent-care-clinic · neuromodulation-rtms-clinic · sleep-disorders-clinic · (+ the directory index page).
- Fetched and body-read: ontario-structured-psychotherapy-osp-program (315,969 b), youth-psychiatry-program (327,311 b), prompt-care-clinic (315,052 b, fetched), community-mental-health-program (336,923 b, fetched). The last two were fetched but not fully written up — see residual gaps.
- **This enumeration is what produced AccessMHA, 1Call1Click, PLEO and the OSP-East correction.** None of them was reachable by searching for "Ottawa disability"; they surfaced as the *referral route* named at the bottom of two hospital programme pages.

### Client-variation log (the "vary the client before recording a block" rule)
| URL | curl bare | curl + Chrome UA + `--compressed -L` | r.jina.ai | verdict |
|---|---|---|---|---|
| `ottawahospital.on.ca/…/rehabilitation-centre/` | 301 | **200** | (not needed; pass 1 says chrome-only) | trailing-slash redirect, NOT a block |
| `accessmha.ca` (apex) | **exit 000, connection failure** | exit 000 | **403** | apex does not serve; `www.` does |
| `www.accessmha.ca` | — | **200, 172,807 b** | — | canonical |
| `bruyere.org/sitemap.xml` | — | **404** | — | no sitemap at root |
| `hopitalmontfort.com/sitemap.xml` | — | **403, 5,741 b** | see below | blocked |
| `qch.on.ca/sitemap.xml` | — | **200, 52,264 b, 358 URLs** | — | fine |
| `theroyal.ca/sitemap.xml` | — | **200** | — | fine |
| `1call1click.ca` | — | **200, 91,023 b but JS-only shell** ("Loading News Feed…") | — | 200 verified by body = NOT a real read |

## Greps run against the repo (required before flagging anything new)
`grep -i` over `data/local_resources.csv` + `data/programs.csv`:
- "Robin Easey" 0 · "Rehabilitation Engineering" 0 · "Behavioural Rehabilitation" 0 · "Ottawa Hospital" 0 · "Bruyère"/"Bruyere" 0 · "Montfort" 0 · "AccessMHA" 0 · "1Call1Click" 0 · "Young Minds" 0 · "BounceBack" 0 · "Parents' Lifeline"/"Parents Lifeline"/"PLEO" 0 · "Psychiatric Survivors" 0 · "CAPSA" 0 · "Peer Support South East" 0.
- "Augmentative Communication" → **1**, and it is `loc_ctn_simcoe_york` (Children's Treatment Network of Simcoe York) — a different body in a different area, not a duplicate.
- "Queensway" → 1 in each file, both false positives (`loc_neighbours_community_homes` Toronto; `prog_york_adult_day_programs` York).
- "Section 23" → **2**, both York (`prog_yrdsb_ctep`, `prog_ycdsb_home_instruction`) — concept carried elsewhere, Ottawa route not carried.
- "Structured Psychotherapy" → **1 program row, `prog_osp_west_hamilton`** — see the OSP-East correction in the findings file (both sides quoted).
And `grep -ic` over `ottawa_pool.csv` for each new name → 0, except "1Call1Click" which appears once only as incidental prose inside row O383.


## ANGLE 4 — register log

### data.ontario.ca CKAN — the Durham claim, verified and QUALIFIED
Queries run against `https://data.ontario.ca/api/3/action/package_search`:
| query | `count` | result |
|---|---|---|
| `q=transfer+payment` | 67 | every TPA-named dataset in the top 25 has **`res: 0`** |
| `q=transfer+payment+recipients` | 73 | same; two exceptions with resources: `inclusive-community-grants-project-recipients` (8) and `public-accounts-detailed-schedule-of-payments` (**23**) |
| `q=public+accounts` | 44 | `public-accounts-ministry-statements-and-schedules` (**76 res**), `public-accounts-detailed-schedule-of-payments` (**23**), `public-accounts-annual-report` (6), `public-accounts-financial-statements-of-government-organizations…` (12) |
| `q=children+community+social+services` | 416 | surfaced **`licensed-childrens-residences-in-ontario` (2 res)** — the MCCSS licence register the task asked for |
| `q="salary disclosure"` (sorted by modified desc) | 25 | 1996–2020 only; **nothing 2021–2025** |

`package_show` run on: `licensed-childrens-residences-in-ontario`, `public-accounts-ministry-statements-and-schedules`, `public-accounts-detailed-schedule-of-payments`, `public-sector-salary-disclosure-2020`; `package_show` for `…-2024` and `…-2025` → **`success: false`, NOT FOUND.**

**VERDICT on the Durham measurement — it is right about what it looked at and wrong as a general claim.**
- ✅ **Confirmed:** the fifteen-plus datasets whose *titles* contain "transfer payment" are all inventory stubs with **zero resources**. Nobody should spend time on them again.
- ❌ **Qualified:** the MCCSS transfer-payment **recipient list IS published** — as **`public-accounts-detailed-schedule-of-payments`**, described on the dataset itself as "(_Formerly Public Accounts: Volume 3_)… payments made by ministries to vendors… **and transfer payment recipients**." **Search the phrase "Detailed Schedule of Payments", not "transfer payment".** ⭐ Propagate to every other area.
- ❌ **Also qualified:** `public-accounts-ministry-statements-and-schedules` (76 resources) is **not** the recipient list — it is vote/item-level aggregates (spending / revenue / capital assets / operating assets by ministry, 2014-15 → 2024-25). Do not download it expecting agency names.

### Files downloaded and enumerated
| File | Bytes | Rows | Enumeration performed |
|---|---|---|---|
| `childrens_residences_opendata_-_oct_10.csv` | 31,008 | 423 | grouped by the register's own `Region` (East 125 / Central 102 / West 95 / Toronto 80 / North 21), then by `Civ_City`; 28 licences → 16 distinct Ottawa licensees |
| `…detailed-schedules-payments 2024-25 EN` | 1,931,765 | 15,571 | counted by `Ministry` (MCCSS = 1,367; of which `Category = Transfer Payments` = **1,187**); enumerated all 1,187 recipients; name-scanned → 40 |
| `en-2020-pssd-compendium.csv` | 25,710,457 | 205,855 | counted by `Sector`; `Other Public Sector Employers` = 8,162 rows / **1,226 distinct employers**; name-scanned → 47 |

### The cross-check that only an enumeration could produce
I cross-referenced the **16 residence licensees** against the **1,187 MCCSS transfer-payment recipients**. Only four matched: Roberts/Smart Centre ($1,207,800), St Mary's Home ($1,026,311), The Ottawa Rotary Home ($3,986,274), Youth Services Bureau ($15,003,999), plus Karis province-wide ($188,233,672). **Twelve licensed Ottawa children's residences hold an MCCSS licence but no direct MCCSS transfer-payment agreement** — they are funded per-diem through a CAS or another agency. That is a structural fact about where these bodies sit, and it means **neither register alone enumerates them**. It is also why I state a seed set rather than a census.

## ⚠ SEED SET, NOT A CENSUS — stated again for the record
No register I found lists MCCSS-funded agencies in Ottawa by municipality with a current date. The licence register is enumerable but **2016-vintage** (every `Ex_Date` in 2016–17). The Public Accounts schedule is current (2024-25, `last-modified 2025-11-14`) but has **no geography column**, so Ottawa bodies can only be picked out by name and any body without a place token in its corporate name is invisible to that scan. The Sunshine List is **6 years stale**. **I assert no absence about "MCCSS-funded agencies in Ottawa" and none should be inferred from this file.**

### Registers named in my task that I did NOT reach
- **Grants Ontario** — not attempted.
- **CRA charity registry / T3010 city=Ottawa with a program-area filter** — **not attempted.** This is the highest-value unrun item on Angle 4: it is enumerable, gives operating names plus revenue-from-government, and would settle Terrace Youth, Main Street Community Services and Genesis Residential (all three of which failed a domain probe, which is not a liveness finding).
- **Developmental Services Ontario / SCS published service-provider lists** — not attempted this pass (pass 1 worked SCS from a different direction).
- **O. Reg. 398/93** — deliberately not redone; pass 1 enumerated it (pool O028, O282).

## ANGLE 5 — remaining per-institution log

### Queensway Carleton Hospital
Sitemap-driven, 358 URLs. Geriatric cluster (GDH, GEM, BERT, ACE, SubAcuteGeriatrics, Dementia, InpatientGeriatricConsultService, BehaviourSupportClinicalService, FallPreventionforSeniors) read as **65+ and OUT of scope** — recorded so nobody re-sweeps it. Fetched but not written up: `QueenswayCarletonRehabilitationCentre` (100,108 b), `departmentsServices` (103,699 b), and (not fetched) `AmbulatoryCareClinics`, `OutpatientResources`, `SpeechLanguagePathology`, `OccupationalTherapy`, `Physiotherapy`, `SocialWork`, `UsefulWeblinksSocialWork`, `ChamplainMSKCareProgram`, `InterpretationServices`. **Residual gap.**

### Two inter-source discrepancies I could not resolve (flagged, both sides quoted)
1. **Ottawa mental-health crisis line, out-of-town number.** QCH publishes "1-866-**966**-0991"; Hôpital Montfort publishes "1-866-**996**-0991". Same line, one transposed digit. **Do not ship either until phoned.**
2. **AccessMHA phone.** accessmha.ca publishes "**1-833**-527-8207"; Montfort's OSP entry publishes "Royal Ottawa Mental Health Centre: +1 (**877**) 527-8207". Same last seven digits, different toll-free prefix.

### Private career colleges — CLOSED WEAK, and I say so
One search (`Willis College Herzing Ottawa Ontario accessibility supports students with disabilities program community`). Willis College's `/admissions/accessibility/` is an **AODA compliance statement** — "a legal obligation on organizations to achieve accessibility", a feedback mechanism, and the student complaint procedure. **No family-facing disability service.** Ottawa address 1200 Laurent Boulevard, Suite 20, K1K 3B8.
**This is a WEAK absence and must not be recorded as verified:** it is fetch-and-search only, at the grain of *one* college's *one* accessibility page. **Herzing, Trillium College and Ottawa Business College were NOT checked at all.** Grain = "Willis College's own accessibility page names no community-facing disability programme." Method = WebSearch + result-snippet reading; I did not do an own-site sitemap leg. Same shape as pass 1's finding on Algonquin's CAL (O375, INTERNAL-ONLY) — the expected result, but not evidenced to the bar.

### The cancellation-controversy hunt — RAN, RETURNED NOTHING, and that is probably a failed search rather than a real absence
Query: `Ottawa Ontario disability program cancelled ended 2026 college university adults intellectual disabilities`. Returned only generic ODSP/university-accessibility/LDAO pages — **no news item at all**. Given that this exact modality is what produced pass 1's best find (Algonquin AAADD → Horizons LIFE, O374), a null here reads as a **bad query, not a settled question**. One thing did surface that a future finder should use: **`ementalhealth.ca/Ottawa-Carleton/`** runs a topic-indexed Ottawa-Carleton directory including a "Developmental, Intellectual Delay and Disabilities" node — an index the pool does not appear to have enumerated. **Recorded as an unworked modality.**
**I found the "quiet ending" shape somewhere else instead:** Carleton's Adaptive Dance page, 200 in Wayback through 2025-08-18 and **404 today**, still surfacing in search. Dated but unresolved — see the findings file.

## Verified absences asserted in this file (grain + method + source)
1. **Bruyère Health has no 0–65 disability programme beyond Physical Medicine & Rehabilitation and Complex Care.** *Grain:* Bruyère's own complete A–Z Programs and Services index (37 service links, extracted from the page, not searched). *Method:* browser-UA curl, body read, every link title read. *Caveat:* index-level only — I did not open the 30 geriatric/LTC pages to check for a hidden under-65 stream, and `bruyere.org/sitemap.xml` 404s so I could not cross-check the index against a sitemap. **Medium-strength absence.**
2. **Queensway Carleton Hospital's Geriatrics cluster is 65+ and out of scope.** *Grain:* the nine geriatric URLs in QCH's own 358-URL sitemap. *Method:* sitemap enumeration + reading the Mental Health page's own age gate ("over the age of 18"). Not an absence claim about QCH as a whole — see residual gap above.
3. **Ontario publishes no public-sector salary disclosure for 2021–2025 on data.ontario.ca.** *Grain:* the CKAN catalogue. *Method:* `package_search "salary disclosure"` (25 results, 1996–2020) plus `package_show` for 2024 and 2025 both returning `success: false`. **Strong** — this is an absence about a catalogue, verified against the catalogue's own API.
4. **The datasets titled "transfer payment …" on data.ontario.ca carry no downloadable resources.** *Grain:* the CKAN catalogue. *Method:* `package_search` × 2, reading `len(resources)` per package. **Strong**, and it confirms the Durham measurement at that grain — but see the qualification above, which is the load-bearing part.

**NOT absences, explicitly:** Montfort (Cloudflare-blocked to two clients, opened with a third — no absence claimed); Terrace Youth (HTTP 526); Main Street Community Services and Genesis Residential (curl exit 000 on *guessed* domains — a failed domain probe is not a liveness finding, and per the brief the next step is a registry, which I did not run); Maryhomes (live domain, JS-only body, scope unestablished); 1call1click.ca (200 but JS-only shell).

## Sub-agents spawned
**NONE.** My task forbade it.

## Tool-call count and run length
Approximately **80 tool calls** (≈60 Bash, 7 WebSearch, 4 WebFetch, plus reads and file writes). Single continuous run.

## "I ran out of search"
**NO — I did not run out of WebSearch.** I used **7** WebSearch calls against a ~200-per-agent-tree ceiling, all with "Ontario" appended, all for disambiguation only (finding `ocl.ca` and `ottawafoyerspartage.org`, which are not guessable from the corporate names; opening Montfort behind Cloudflare; and the two Angle-5 sweeps). **Everything of value in this file came from direct URL probing, sitemap/wp-json/CKAN enumeration and Wayback CDX, not from search.** The sweep is bounded by the residual gaps listed above, not by search budget.
