# 04 — HUNT RECORD — HAMILTON (provincial programme → LOCAL DELIVERY AGENT)
Finder 04, W0 Part 2 retro-completeness sweep. 2026-08-19.

## METHOD
Led with **provincial ministry designation tables on ontario.ca** and with **structured regional directory records (hnhbhealthline.ca)**, not with keyword search — per the modality brief. This paid off immediately: the three ontario.ca early-intervention lead-agency tables named Hamilton's agency in one fetch each, and hnhbhealthline records carry dated `Last Updated` stamps plus eligibility prose, address, phone and catchment in one record. Every web search was suffixed or qualified with "Ontario" per the measured Hamilton→UK-namesake collapse; no namesake contamination was observed in any result set.

## SOURCES WORKED — ontario.ca ministry designation tables
| URL | Result | Yield |
|---|---|---|
| https://www.ontario.ca/page/infant-hearing-program | LOADED-OK, "Updated: July 13, 2026" | ASCY = Hamilton/Niagara/Brant/Haldimand-Norfolk lead agency; full 12-agency province table |
| https://www.ontario.ca/page/blind-low-vision-early-intervention-program | LOADED-OK | ASCY again; full 11-agency table + verbatim eligibility |
| https://www.ontario.ca/page/preschool-speech-and-language-program | LOADED-OK | ASCY again; full 30-area table; PSL line 905-381-2828 x224 |
| https://www.ontario.ca/page/smartstart-hubs | **404** — URL moved, NOT a dead programme (guessed slug) | — |
| https://www.ontario.ca/page/smartstart-hubs-guidelines | reached via search index only | Parts 4 and 8 give the serve-population prose |
| https://www.ontario.ca/page/policy-guidelines-adult-protective-service-worker-program | indexed, NOT fetched (budget) | TO PROBE |
| https://www.ontario.ca/page/ontario-autism-program-entry-school-program | indexed, not fetched (the local HHS page was richer) | — |

## SOURCES WORKED — local delivery agents
| URL | Result |
|---|---|
| https://www.ascy.ca/ | LOADED-OK — 4 programmes confirmed; NO address/phone on the page |
| https://www.ascy.ca/contact-us/ | **404** (guessed slug) — ASCY street address STILL UNRESOLVED → NEEDS-BROWSER |
| https://www.earlywords.ca/ | **Socket closed** (fetch failure, not a 404) → NEEDS-BROWSER |
| https://www.hamiltonhealthsciences.ca/.../developmental-pediatrics-and-rehabilitation/ | LOADED-OK — 11-programme roster + address 325 Wellington St N + intake x77950 |
| .../smartstart-hub/ | LOADED-OK |
| .../infant-parent-program/ | LOADED-OK |
| .../school-based-rehabilitation-services/ | LOADED-OK — 4-school-board catchment |
| .../technology-access-clinic/ | LOADED-OK — ADP AAC authorizer + verbatim eligibility |
| .../childrens-developmental-rehabilitation-program/ | LOADED-OK |
| .../specialized-developmental-and-behavioural-services/ | **404** (guessed slug; the programme IS on the parent roster) → NEEDS-BROWSER |
| .../areas-of-care/autism-program/ | LOADED-OK — ETS + CMEY + FFS with verbatim eligibility and 3 distinct extensions |
| .../areas-of-care/mental-health/ | LOADED-OK but NO eligibility/ages/catchment/cost — 6 sub-programmes named only |
| https://www.lynwoodcharlton.ca/lead-agency | LOADED-OK — Lead Agency designation + the SEVEN core service providers |
| https://www.lynwoodcharlton.ca/coordinated-service-planning | LOADED-OK — CSP; Contact Hamilton named as designated Coordinating Agency |
| https://banyancommunityservices.org/what-we-do/helping-adults/developmental-services/ | LOADED-OK — APSW; DSO-gated route |
| https://dsohnr.ca/ | LOADED-OK — office 140 King St E Suite 4; 6-community catchment incl. two First Nations |
| https://passporthn.ca/ | LOADED-OK — same address as DSO; 1-866-288-9659 |
| https://www.fedcapcanada.org/news/ontario-adopting-process-to-better-connect-job-seekers-in-hamilton-niagara-with-good-jobs | LOADED-OK — SSM designation, Hamilton head office + phone |
| https://www.stjoes.ca/hospital-services/mental-health-addiction-services/ontario-structured-psychotherapy-program | LOADED-OK |
| https://www.stjoes.ca/hospital-services/.../coast-crisis-outreach-and-support-team | **404** — path moved |
| https://www.stjoes.ca/health-services/mental-health-addiction-services/mental-health-services/coast | LOADED-OK — the live path |
| https://www.ospwest.ca/locations | LOADED-OK — 3 Hamilton delivery sites |
| https://hamiltonjustice.ca/en/services/ontario-disability-support-program/ | LOADED-OK — SBT deadlines + 12-language self-help guides |
| https://hnhb.rehabcareontario.ca/Services/Display/179561/Homes_for_Special_Care_HSC | LOADED-OK, "Last Updated: 8/3/2026" |
| https://www.hnhbhealthline.ca/displayservice.aspx?id=180825 (SSAH) | LOADED-OK, "Last Updated: November 4, 2025" |
| https://www.hnhbhealthline.ca/displayservice.aspx?id=180837 (ACSD) | LOADED-OK, same date |
| https://www.hnhbhealthline.ca/displayservice.aspx?id=179879 (CSCHN Hamilton) | LOADED-OK, "Last Updated: June 9, 2026" |
| https://www.hnhbhealthline.ca/displayservice.aspx?id=180821 (MCCSS Hamilton office parent) | indexed, NOT fetched → TO PROBE |
| https://www.hnhbhealthline.ca/displayservice.aspx?id=179798 (City C&A Services) | indexed, NOT fetched → TO PROBE |
| https://informationhamilton.ca/redbook/record/HAM5500 | **404** — the Red Book has been re-pathed; `redbook.hpl.ca/node/NNNN` is the live form |

## BLOCKS AND WORKAROUNDS
- **City of Hamilton (hamilton.ca) is effectively JS-only for this modality.** WebFetch returned navigation menus for three separate pages (Healthy Pregnancy home-visiting, Prenatal/Family/Child referrals, Child & Adolescent Services, Early Years Programs & Services). The `r.jina.ai/https://…` workaround DID clear the fetch but returned the same nav-plus-footer shell — the substantive content is in JS accordions that neither renderer executes. Recovered what I could from the search index plus one live in-page event notice.
- **stjoes.ca reorganised `hospital-services/` → `health-services/`.** The old COAST path 404s. Per the brief this was treated as "URL moved", and the live path was found — the programme is very much running.
- **ontario.ca slug guessing is unreliable**: `/page/smartstart-hubs` 404s while `/page/smartstart-hubs-guidelines` exists. Sub-agent A independently hit four more ADP slug 404s. Guessed ontario.ca slugs should be avoided in favour of search-index confirmation.
- **earlywords.ca returned "Socket is closed"** — a transport failure, NOT a 404 and NOT evidence of absence.

## "ADMINISTERED CENTRALLY / NO LOCAL AGENT" — recorded as findings
1. **ADP (Assistive Devices Program)** — the programme itself is centrally administered by the Ministry of Health ADP branch in Toronto; **there is NO Hamilton ADP office**. The entire local layer consists of registered *authorizers* and *vendors*. (Sub-agent A, from ontario.ca + the ministry vendor registries.)
2. **SSAH and ACSD — the opposite of centrally administered.** There IS a real local office: MCCSS West Region, Hamilton Office, 119 King St W, 905-521-7318. Recording this explicitly because the natural assumption would have been central administration.
3. **Homes for Special Care — NOT centrally administered in Hamilton.** St. Joseph's Healthcare Hamilton's Schizophrenia and Community Integration Service holds it locally and operates nine homes plus two Skills Centres.
4. **Ontario Structured Psychotherapy — no Hamilton-only lead.** Hamilton sits inside the multi-region "OSP West" partnership co-led by St. Joseph's Healthcare Hamilton with St. Joseph's Health Care London. Hamilton's hospital is a co-lead, not merely a site. Intake is regional and centralised; "OSP West does not offer walk-in service."
5. **Passport and DSO share one address** — 140 King St E, Suite 4, Hamilton. Passport HN is a service OF Contact Hamilton; there is no separate Passport office.
6. **ODSP Employment Supports** — not re-opened; settled per the inventory. The in-scope question (who is the EO SSM) is answered: Fedcap Canada.

## VERIFIED ABSENCES — with METHOD
- **No separate Hamilton ADP ministry office.** METHOD: ontario.ca ADP parent + all 12 device child pages fetched (sub-agent A); the only address published anywhere is 5700 Yonge Street, Toronto. This is a source-stated absence, not a fetch-only null.
- **ASCY is the sole lead agency for all three early-intervention programmes in Hamilton** — no second agency appears for Hamilton in any of the three ministry tables. METHOD: whole-table read of three independent ontario.ca tables, not a keyword search.
- NOT claimed as absences: anything I merely failed to fetch. Those are in the NEEDS-BROWSER list.

## NEEDS-BROWSER LIST (named, for the orchestrator's real browser)
1. `https://www.ascy.ca/` — find the **street address and phone** for ASCY (its own site does not publish them in fetchable HTML); also the ASCY child pages for IHP/BLV/PSL local eligibility prose.
2. `https://www.earlywords.ca/` — fetch failed with "Socket is closed"; get the PSL local pages, service-area statement and referral form.
3. `https://www.hamilton.ca/people-programs/early-years-child-care/early-years-services/earlyon-child-and-family-centres` — **which EarlyON sites host the Resource Consultant**, and the full site list. (The specialized-EarlyON axis measured ZERO in Toronto and is still only PARTIALLY closed here.)
4. `https://www.hamilton.ca/build-invest-grow/operating-business/earlyon-child-and-family-centre-service-providers` — **who holds the Special Needs Resourcing contract** for Hamilton.
5. `https://www.hamilton.ca/people-programs/public-health/mental-health-services/child-adolescent-services` — walk-in hours, catchment and the partner-agency satellite clinic list.
6. `https://www.hamilton.ca/people-programs/public-health/healthy-pregnancy/home-visiting-programs` — **Healthy Babies Healthy Children** local eligibility prose, phone and referral route (only the org is confirmed: City of Hamilton, Healthy and Safe Communities Department).
7. `https://www.hamiltonhealthsciences.ca/.../specialized-developmental-and-behavioural-services/` — real slug + eligibility prose (programme is on the parent roster; my slug guess 404'd).
8. `https://www.hamiltonhealthsciences.ca/mcmaster-childrens-hospital/areas-of-care/mental-health/` — the SIX sub-pages; the parent carries no eligibility, ages, catchment or cost.
9. `https://ay.on.ca/` — Alternatives for Youth's own page, to replace index-sourced contact detail.
10. `https://goodshepherdcentres.ca/services/youth-services-mental-health-program/` — same, for Good Shepherd.

## UNSETTLED
- **Hamilton's Infant and Child Development Program (ICDP) designation.** The HHS Infant-Parent Program is the obvious candidate but its own page does NOT claim the ICDP designation, and ontario.ca's ICDP page was not reached. Ages also differ (IPP 0-30 months vs ICDP birth-to-school-entry). Do not assert the designation.
- **Whether Banyan is the SOLE APSW holder** in Hamilton — the source says "one agency providing APSW services in the Hamilton-Niagara region".
- **RJCHC address discrepancy:** RJCHC's own pages say **325 Wellington St N**; the ADP vendor registry lists Hamilton Health Sciences Corp "c/o RJCHC" at **237 Barton St E** (the Hamilton General campus). Both are real HHS addresses. A verifier must not silently merge them.
- **Fedcap's 2026 currency** as EO SSM — the designation source is dated 2020.
- Disability relevance of three CYMH core providers (Alternatives for Youth, Good Shepherd Youth Services, CSCHN) — their eligibility prose is addiction / homelessness / language, NOT disability. Flagged, not resolved.

## METHOD WIN INHERITED FROM SUB-AGENT A — the ADP registries are machine-readable open data
The Ontario open-data catalogue (data.ontario.ca CKAN API) publishes the **ADP vendor/authorizer registries as dated CSVs, all refreshed 2026-03-25**, filenames carrying the month (`*_march_2026.csv`). Schema: `Vendor, Device, Address, City, Postal Code, Telephone, E-mail`. This is the authoritative, downloadable answer to "who is the ADP delivery agent in Hamilton" — **no search required, and it is a whole-file ENUMERATION rather than a capped keyword query.**
- `https://data.ontario.ca/api/3/action/package_search?q=assistive+devices&rows=20` → 12 datasets, LOADED-OK
- `https://data.ontario.ca/api/3/action/package_show?id=<dataset-id>` → resource download URLs, LOADED-OK
Hamilton row counts after filtering City ∈ the post-2001-amalgamation set {Hamilton, Dundas, Ancaster, Stoney Creek, Flamborough, Glanbrook, Waterdown, Binbrook, Mount Hope, Carlisle, Freelton, Lynden, Copetown, Greensville, Troy, Hannon}: mobility 53 · hearing aids 45 · hearing implants **0** · telecommunication devices 2 · respiratory 49 · home oxygen 5 · communication aids 2 · visual aids 5.
**RECOMMENDATION TO THE ORCHESTRATOR:** these 12 datasets should become standing `layer1-refresh` sources. They are versioned by month in the filename, so drift is detectable simply by re-running `package_show`.

## LIVE CORRECTION FOUND (not just an addition)
`loc_oh_athome_hnhb` in Layer 1 carries **1-866-790-4642** as the phone number. On the current Ontario Health atHome site that number is the **patient relations** line (`patientrelations@ontariohealthathome.ca` / 1-866-790-4642 ext. 3883). The intake number is **1-833-515-1234** — "To contact Ontario Health atHome, seven (7) days a week, 365 days a year call 1-833-515-1234. This service will automatically direct your call to the nearest office from your calling location." A caregiver given the carried number reaches complaints, not care.

## SUB-AGENTS DECLARED
- **Sub-agent A (opus)** — ADP authorizers and vendors by device category; Home Oxygen and respiratory; Ontario Health atHome HNHB Hamilton office; School Health Professional Services; CNIB/Canadian Hearing Services/Deaf-serving bodies. Output: `/Users/michaelkovacs/Developer/Antonio/notes/w0p2_pool/hamilton/04_sub_adp_sensory.md`.
- **Sub-agent B — NOT SPAWNED.** Two attempts were refused by the harness with "Concurrent subagent limit reached. You can run 20 subagents at once." (the sweep's other finders held the slots). **Its entire brief was executed by me directly**: EO SSM, OSP, CYMH Lead Agency, COAST, APSW, Homes for Special Care are all covered above. No coverage was lost; only parallelism.

## SEARCH BUDGET
WebSearch calls used by this agent: 11. I did **NOT** run out of search. Search was used only where a designation list was not directly probeable; 21 of my 32 information-gathering calls were direct URL fetches.

## TOOL-CALL COUNT (this agent, excluding sub-agent's own)
34 (1 ToolSearch, 6 Bash, 16 WebFetch, 11 WebSearch, 2 Agent-spawn attempts — of which 1 succeeded).
