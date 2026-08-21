# Hunt record — sub-agent B (pass 2): Angle 4 registers, Angle 5 institutions
Ottawa (single-tier). 2026-08-21. Model named on spawn: **opus**. **Sub-agents spawned: NONE** (forbidden by my task).
STATUS: IN PROGRESS — written early and re-saved as work proceeds, per the finder brief.

## "I ran out of search"
TBD (updated at the end).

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

