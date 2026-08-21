# Ottawa — Modality 04 hunt record (provincial/federal → local delivery agent)

Model running this modality: **Sonnet 5** (Claude Code CLI, model id `claude-sonnet-5`).

## Baseline dedup grep (ran before any new research)
```
grep -il "march of dimes\|dso eastern\|scsonline\|service coordination\|dsoer" data/local_resources.csv data/programs.csv
grep -il "accessoap\|ontario autism program" data/local_resources.csv data/programs.csv
grep -il "community networks of specialized care\|cnsc" data/local_resources.csv data/programs.csv
grep -il "wcg\|employment ontario\|service system manager" data/local_resources.csv data/programs.csv
grep -il "respiteservices\|respite services" data/local_resources.csv data/programs.csv
grep -i "cheo\b" data/local_resources.csv data/programs.csv
```
Result: no Ottawa-specific delivery agent for any of these programmes already carried.
March of Dimes appears under Hamilton (employment services, `loc_modc_employment`) and York
(attendant services, `loc_mod_york`) rows — different offices/programmes, not duplicates of
the Eastern Region Passport Office. Re-checked individually later for CLSO, CJFO, UOCLC,
ILSO, ARCH, ABLE2/Reach, OCAPDD, Tamir, L'Arche Ottawa, ODSP office, WCG, and each of the 6
Employment Ontario providers — all clean.

## Sub-agents declared

**Sub-agent 1 — "ADP Ottawa vendor authorizers pull."** Spawned via the Agent tool,
`subagent_type: general-purpose`, **model explicitly declared: sonnet**. Task: locate the
ADP vendor CKAN datasets on data.ontario.ca, download all CSVs, filter to Ottawa by device
class, and confirm the vendor-vs-authorizer distinction. Reported back: 9 CKAN dataset pages
/ 13 English CSVs (matching French counterparts not pulled), all refreshed 2026-03-25,
4,908 rows province-wide, 177 Ottawa rows across all 13 classes (none zero), full name/
address/phone listings for the 10 smaller classes, business-name summaries for the 3
largest (hearing aids 38 rows/24 businesses, mobility 44 rows/11 businesses, respiratory 53
rows/8 businesses), and confirmation that "authorizer" and "vendor" are distinct roles with
only vendor data published as open data (one narrow exception: the Communication Aids CSV
folds 3 "Individual Authorizer" rows in alongside its clinic rows — the only authorizer-
labeled data found anywhere). ~20 tool calls (2 ToolSearch + ~11 curl calls + 3 WebSearch +
3 WebFetch + local parsing). Raw CSVs left at
`/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/d1561fb5-769a-42df-af39-e6cc319f4b70/scratchpad/adp/`
for a future session to re-extract the full mobility/respiratory/hearing-aid row detail
verbatim if needed for shipping (I only captured business-name summaries for those three in
the findings file, not every row).

Full URL list from sub-agent 1 (all LOADED-OK unless noted):
- `data.ontario.ca/dataset?q=assistive+devices+program` (200, 119,037 b)
- `data.ontario.ca/api/3/action/package_search?q=assistive%20devices%20vendors&rows=50` (200, 95,163 b) — surfaced the 9 real datasets
- `data.ontario.ca/api/3/action/package_search?q=vendors&fq=organization:health&rows=100` (200) — cross-confirmed
- `data.ontario.ca/api/3/action/package_search?q=ostomy&rows=20` (200, count=0 — **verified absence: no ADP ostomy vendor dataset exists**)
- `data.ontario.ca/api/3/action/package_search?q=insulin+pump+vendor&rows=20` (200, count=2, both false-positives — **verified absence: no ADP diabetes-equipment vendor dataset**)
- 13 individual CSV download URLs under `data.ontario.ca/dataset/<uuid>/resource/<uuid>/download/<file>_en_march_2026.csv` — all 200, sizes 6.9 KB–382 KB
- `data.ontario.ca/api/3/action/package_show?id=assistive-devices-application-management-adam-system` (200 — confirmed 0 downloadable resources; metadata explicitly distinguishes "vendor contact information" from "authorizer personal information," the authorizer data staying internal/unpublished)
- `data.ontario.ca/api/3/action/package_show?id=mobility-aid-vendors` (200 — refresh-date basis)
- `ontario.ca/page/assistive-devices-program` (WebFetch success — vendor-only language)
- `ontario.ca/page/assistive-devices-program-mobility-aids` — **404**
- `ontario.ca/document/assistive-devices-program-health-care-professionals` (WebFetch success — the authorizer/"gatekeeper" definition)

## Sub-agent 2 — "Employment Ontario SSM Ottawa research"

Spawned via the Agent tool, `subagent_type: general-purpose`, **model explicitly declared:
sonnet**. Task: determine the current Employment Ontario Service System Manager for Ottawa
(verifying whether WCG still holds it, per the brief's lead) and find local disability-
stream providers. Reported back: WCG International Consultants Ltd. confirmed as SSM via 3
independent sources (government EOPG table dated 2024-09-10; Ottawa Business Journal
2023-08-01; WCG's own current site) — no 2025/2026-dated re-confirmation found, flagged as
a gap rather than resolved. 6 local disability-stream providers verified (Acclaim Ability
Management, CVE Inc., LiveWorkPlay, March of Dimes Canada Employment Services, PPRC, City
of Ottawa Employment & Social Services), each with address/phone/quoted disability
language. One entry ("Deaf Services" on eoworks.ca, 251 Bank St Suite 606) explicitly
flagged unresolved/unverifiable — address matches the Canadian Association of the Deaf, not
an obvious employment-service operator, and NOT recorded as a candidate. Confirmed no single
Ottawa intake point exists — multi-provider network model via eoworks.ca/ottawa.eoworks.ca.
~23 tool calls (1 ToolSearch + ~13 WebFetch/curl + ~9 WebSearch).

Full URL list from sub-agent 2, with outcomes:
1. `eopg.labour.gov.on.ca/en/programs/integrated-employment-services/service-system-manager-selection/` — loaded, only a 2022 procurement doc, no SSM names
2. `wcgservices.com/our-programs/employment-ontario` — loaded, confirmed Ottawa catchment
3. `wcgservices.com/our-programs/employment-ontario-service-system-manager/` — loaded, catchments + disability mention
4. `wcgservices.com/about-wcg/history/` — loaded, confirmed role
5. `eopg.labour.gov.on.ca/en/programs/integrated-employment-services/questions-and-answers/province-wide-rollout/` — loaded twice, **key dated source** (2024-09-10)
6. `pub-ottawa.escribemeetings.com/filestream.ashx?DocumentId=158734` — **403 Forbidden**
7. `carolinemulroneympp.ca/ontario-expands-employment-services-to-help-more-people-find-good-jobs/` — **DNS failure**
8. `odenetwork.com/employment-transformation-update/` — loaded, superseded 2021 doc
9. `firstwork.org/ontarios-employment-services-transformation/` — loaded, no catchment table
10. `obj.ca/employment-experts-fear-new-model-leaves-people-behind/` — loaded, **key corroborating source** (2023-08-01)
11. `ottawa.ca/en/family-and-social-services/employment-ontario/employment-and-people-disabilities` — **WebFetch returned empty content both times** (JS-rendered — matches the project's known Canada.ca/ottawa.ca fetch friction pattern); recovered via WebSearch snippet instead
12. `ottawa.eoworks.ca/` and its Acclaim sub-page — **SSL handshake failure** both times
13. `pprc.ca/finding-your-new-career/` — loaded, address/phone/2026-copyright
14. `eoworks.ca/about-us/service-providers/` — loaded, **key source**, full provider list with disability tags
15. `eoworks.ca/jobseekers/locations/` — loaded, corroborated list, no address for "Deaf Services"
16. `deafservices.ca/support/employment-services/` — loaded, but Toronto address mismatch vs eoworks.ca's Bank St listing — the flagged discrepancy
17. `acclaimability.com/workability` — loaded, address/phone/disability language
18. `ontario.ca/locations/employment-training/68973388-ottawa-370-catherine-st/` — loaded, City of Ottawa location confirmed, "2012–26" footer
19. `ottawa.ca/en/family-and-social-services/financial-and-social-assistance/employment-and-social-service-centres` — **empty content**, same ottawa.ca JS issue

Recommendation the sub-agent left, worth carrying forward: if ottawa.ca content is needed
verbatim rather than via search snippets, the project's own known pattern ("Chrome MCP for
Canada.ca") likely applies to ottawa.ca too — WebFetch could not render it twice on this
task.

## Sources run (my own direct research, outside the two sub-agents)

| query/URL | result |
|---|---|
| `grep -il` baseline dedup (6 patterns, listed above) | all clean — logged above |
| WebFetch `scsonline.ca/` | 200 — full program list for Service Coordination Support incl. DSOER, respiteservices.com note, case management streams |
| WebFetch `dsontario.ca/agencies/dso-eastern` | 200 — address/phone/intake confirmed |
| WebSearch "Special Services at Home SSAH Ottawa apply Eastern Region Ontario" | returned 211central/211ontario/peel.cioc records + scsonline instructional video page — found the MCCSS Eastern Regional Office (347 Preston St) as SSAH's real administering office, distinct from DSO |
| WebSearch "AccessOAP Ontario Autism Program care coordination Ottawa" | returned accessoap.ca, endthewaitontario.com — confirmed AccessOAP is province-wide/centralized, toll-free 1-833-425-2445 |
| WebFetch `211central.ca/record/72359463/` | 200 — full SSAH Eastern Region record, address K1S 3H8, eligibility/catchment verbatim, updated 2025-09-10 |
| WebFetch `ontario.ca/page/special-services-home` | 200 — confirmed SSAH is processed by MCCSS regional offices directly, NOT through DSO |
| Bash `curl --compressed r.jina.ai/https://accessoap.ca/providers/` | 200 via jina (direct WebFetch failed with a TLS cert error — see below) — confirmed the OAP core-clinical-services model: open market, voluntary `oapproviderlist.ca` directory, no assigned local agency |
| WebSearch `"ministry regional office" contact list Ontario MCCSS Eastern Region` | returned 211north, dsontario, cneo-nceo, ontario.ca regional-offices page — corroborated 347 Preston St |
| WebSearch `"Special Services at Home" Ottawa MCCSS "613" contact site:ontario.ca OR site:211ontario.ca` | surfaced a partially-stale phone number set (613-788-2399, 613-787-3959) later superseded by the two independently-dated primary sources below |
| WebFetch `champlainhealthline.ca/displayService.aspx?id=212545` | 200 — MCCSS Eastern Regional Office full record, phone 613-234-1188, last updated 2026-07-02 |
| WebFetch `ontario.ca/page/regional-offices-ministry-children-community-and-social-services` | 200 — independent corroboration of 347 Preston St + 613-234-1188 + SSAH/ACSD fax |
| WebSearch "ODSP office Ottawa address phone Ontario Disability Support Program locations" | returned ottawa.ca, 211north, yellowpages, ontario.ca office locator — found 351 Preston St |
| WebSearch "respiteservices.com Ottawa closed 2025 replacement respite registry Ontario" | confirmed 2025-04-01 closure via scsonline.ca; no clean successor found in results |
| WebSearch "Community Networks of Specialized Care Eastern Region Ottawa dual diagnosis" | found community-networks.ca Eastern page + a Valor Solutions staff contact (Daniel Fukumoto) |
| WebSearch "Ottawa community legal clinic ODSP appeals disability" | found CLSO, the Nov-2025 connectingottawa.com infosheet PDF, and other clinics' pages |
| WebFetch `clsottawa.ca/how-we-can-help/` | 200 — CLSO practice areas + 3 addresses + phone |
| WebFetch `connectingottawa.com/.../INFOSHEET-LAO-and-Community-Legal-Clinics-in-Ottawa-November-2025.pdf` | WebFetch reported it as unreadable raw PDF stream **but saved the real file to disk** — see local extraction below (per the brief's big-gov-PDF tooling note, exactly as predicted) |
| Bash `python3 -c "import pypdf..."` on the saved PDF | succeeded — full 3-page text extracted: LAO overview, ILSO, CLSO, CJFO, UOCLC, all addresses/phones/practice areas, dated "Updated: November 2025" |
| WebFetch `community-networks.ca/about-us/eastern-network-of-specialized-care/` | 200 — catchment counties verbatim, service list, referral-from-DSO-only rule; NO Ottawa address/phone on the page itself |
| WebFetch `scsonline.ca/services/respiteservices-com/` | 200 — closure date/reason confirmed verbatim, 6 informal alternatives named, no clean successor |
| WebSearch "CHEO Infant and Child Development Program Ottawa preschool speech language coordinated access" | found the CHEO Access Team page as the single door for ICDP/First Words/CSP/CTC |
| WebSearch "DSO Eastern Region developmental services agencies list Ottawa residential respite day program" | found Tamir + confirmed DSO's funded-services page has no dynamic Ottawa filter |
| WebFetch `dsontario.ca/funded-services` | 200 — confirmed the page structure: static regional headers, no dropdown/filter; Ottawa Area section links only to "Service Coordination Support" and an unlabelled "For other community services" |
| WebFetch `cheo.on.ca/en/clinics-services-programs/access-team.aspx` | 200 — full Access Team detail: programs bundled, phone, self-referral confirmed, catchment, no explicit French-language note found on this specific page |
| WebSearch "Tamir Ottawa developmental disability residential respite day program contact" | found cneo-nceo.ca record + jewishottawa.com corroboration |
| WebFetch `cneo-nceo.ca/record/70720622/` | 200 — Tamir Residential Services full record, address/phone/eligibility/last-updated |
| WebSearch `"Ottawa-Carleton Association for Persons with Developmental Disabilities" OR "OCAPDD" residential day program` | found OCAPDD's scale (26 sites) + champlainhealthline record |
| WebFetch `ocapdd.on.ca/` | 200 but thin — no address/phone found on the fetched content; program list only |
| WebFetch `champlainhealthline.ca/displayservice.aspx?id=212272` | 200 — OCAPDD Adult Residential Program full record, address 229 Colonnade Rd S, phone, eligibility verbatim, updated 2026-04-13 |
| WebSearch `community-networks.ca "Eastern" contact staff coordinator email Ottawa 2450 Lancaster` | inconclusive on its own; corroborated the Valor Solutions/2450 Lancaster Rd lead from the prior search |
| WebFetch `community-networks.ca/contact/` | 200 but generic — listed 3 staff contacts without regional labels; only inferred Patricia Lamarche (613 area code) as Eastern-region-adjacent |
| WebSearch "March of Dimes Eastern Region Passport Office Ottawa wait list wait time intake process 2026" | confirmed the DSO→MoDC transfer + unpredictable wait per MoDC's own quoted language (via passportfunding.ca snippet) |
| WebSearch "ARCH Disability Law Centre Ottawa referral local office" | confirmed no Ottawa ARCH office; **surfaced Reach Canada as the local route** — the key find for this section |
| WebFetch `ontariohealthathome.ca/region/champlain` | 200 — confirmed both Ottawa offices, 3 intake numbers, named services list including caregiver respite |
| WebFetch `reach.ca/` | **FAILED — TLS cert mismatch**, the domain's certificate covers unrelated third-party sites (a live domain-ownership/hosting problem, not a "site is dead" signal) |
| Bash `curl r.jina.ai/https://reach.ca/` | also **FAILED** — same underlying cert error surfaces through the proxy (`net::ERR_CERT_COMMON_NAME_INVALID`) |
| Bash `curl -o /dev/null -w ... http://www.reach.ca/` | 301 redirect confirmed the domain is alive and forwards somewhere — did not chase further since ABLE2's own page was already the better source |
| WebSearch `"Reach Canada" disability legal referral Ottawa "reachcanada.org" OR "reach-canada"` | found the ABLE2 merger (2023-01-03) via a WebSearch-snippet-only source (CLEO Connect / Wikipedia-adjacent) — NOT independently loaded from a primary source, flagged medium confidence on the exact date |
| WebFetch `able2.org/programs/reach-legal-services/` | 200 — the authoritative current source: address, phone, eligibility, referral process; did not itself state the merger date |
| WebSearch "Ontario Autism Program core clinical services provider agency Ottawa ABA speech occupational therapy" | found The Speech Associates + Nexus ABA Therapy as sample local providers (single-source, not independently browser-verified — recorded at low-medium confidence) |
| WebSearch `"Dynamite Respite" Ottawa OR "Spark Life Care" Ottawa respite disability` | corroborated the two names as real entities via idealist.org (Spark Lifecare address found) and general search (Dynamite Respite existence only, no independent load) |
| WebSearch `"L'Arche Ottawa" developmental disability residential support DSO` | found L'Arche Ottawa + confirmed the DSO-referral application route + surfaced the 613-748-5899 number |
| WebFetch `champlainhealthline.ca/mobile/displayservice.aspx?id=212436` | 200 — L'Arche Ottawa full record incl. the genuine FLSA designation language and the 613-748-5899 DSO number |
| WebSearch `"613-748-5899" DSO Eastern Region Ottawa` | corroborated the number as a DSO Eastern Region Ottawa contact via a cneo-nceo.ca search snippet — **the underlying cneo-nceo.ca page itself was not independently loaded**, so this stays flagged as a discrepancy against scsonline.ca's "no separate direct line" statement rather than a resolved fact |
| WebFetch `scsonline.ca/services/dsoer/` | 200 — full intake steps (Resource Room, online referral, 2×3-hour assessment meetings), confirmed only the 1-855 toll-free number appears on the org's own page |
| WebFetch `211central.ca/record/68972585/` | 200 — ODSP Income Support Ottawa full record, address 351 Preston St 2nd Fl, phone, updated 2026-01-14 |
| WebFetch `211north.ca/record/68972587/` | 200 — ODSP Employment Supports Ottawa record, same address, but **updated 2025-08-20** (stale relative to Income Support) — cross-checked against the project's standing rule that ODSP Employment Supports is now First-Nations-only and flagged as likely superseded by Employment Ontario/WCG rather than treated as current |
| WebFetch `champlainhealthline.ca/displayService.aspx?id=212680` | 200 — March of Dimes Passport Ottawa record, hours added, updated 2025-10-30 |

## Verified absences

1. **ADP has no public authorizer directory** (beyond the one narrow Communication-Aids
   exception noted in the findings file). Grain: all 13 ADP device classes, province-wide
   open data. Method: CKAN dataset enumeration (not a keyword grep) + the ministry's own
   `assistive-devices-program-health-care-professionals` page defining the authorizer role
   without linking any public list, + the ADAM-system dataset's own metadata confirming
   authorizer data is collected internally but has zero published resources.
2. **ADP has no open-data vendor registry for ostomy supplies or diabetes/insulin-pump
   equipment.** Grain: CKAN's own search index, queried directly (`q=ostomy` → 0 results;
   `q=insulin+pump+vendor` → 2 false-positives). This may mean those aren't current ADP
   device categories at all, not merely an unpublished registry — not settled which, but
   the absence of open data either way is confirmed.
3. **AccessOAP has no Ottawa (or any local) office** — care coordination is delivered from
   one province-wide toll-free line. Grain: accessoap.ca's own site, read in full (via
   r.jina.ai after a direct-fetch TLS failure), which names no office locations anywhere.
4. **ARCH Disability Law Centre has no Ottawa branch.** Grain: ARCH's own contact page +
   multiple independent directory listings, none showing an Ottawa address; the province-
   wide Summary Advice and Referral phone line is the only channel. A live local
   alternative (Reach Legal Services/ABLE2) exists and is recorded instead.
5. **respiteservices.com's closure (2025-04-01) has no single clean successor in Ottawa.**
   Grain: the whole city, at the "one centralized public registry" level (not "is there any
   respite information anywhere," which would be a universal-service false absence per the
   brief's warning — six informal/private alternatives DO exist and are named). Method:
   own-site read of scsonline.ca, the agency that used to administer local access to the
   registry.
6. **ODSP Employment Supports at 351 Preston St is likely no longer the live route** for
   non-First-Nations applicants, though I could not fully confirm this — the 211 record is
   simply older (2025-08-20) than its Income Support sibling (2026-01-14) and than the
   Employment Ontario/WCG sourcing (which the project's own standing rule points to as the
   correct current channel). Recorded as a flag, not a hard-verified absence, since I have
   no dated statement that the ODSP Employment Supports door at that address has actually
   closed.

## What I could not settle

1. **DSOER's direct Ottawa phone line.** scsonline.ca's own DSOER page states no separate
   direct line exists beyond the 1-855 toll-free number; a champlainhealthline record for
   L'Arche Ottawa and a WebSearch-snippet-corroborated cneo-nceo.ca record both point to
   613-748-5899 as a working DSO Ottawa number. Both sides are quoted in the findings file
   rather than picking one. A single browser load of the actual cneo-nceo.ca DSO Eastern
   Region agency page would likely resolve this.
2. **The exact postal code for the MCCSS Eastern Regional Office / ODSP office** at 347/351
   Preston St — recorded as K1S 2T7 on some sources and K1S 3H8 on others (both current,
   dated sources). Not resolved.
3. **Whether the ODSP Employment Supports service at 351 Preston St is dead or merely
   under-maintained in the 211 index** — see absence #6 above.
4. **The exact Reach Canada → ABLE2 merger date (2023-01-03)** — sourced from a WebSearch
   snippet only (CLEO Connect-adjacent), not independently loaded from a primary ABLE2 or
   Reach Canada announcement. ABLE2's own current program page does not itself state the
   merger date.
5. **The Speech Associates and Nexus ABA Therapy as OAP core-clinical providers** — both are
   WebSearch-snippet-sourced only, not independently browser-loaded. Recorded at
   low-medium confidence as SAMPLES of the open-market model, not as a claim these are the
   only or best Ottawa OAP providers (the model itself — voluntary registration, family
   choice — is the actually-important, high-confidence finding here).
6. **CNSC Eastern Region's public-facing office number**, if one exists distinct from named
   staff extensions. Not found; DSO remains the documented front door regardless.
7. **Dynamite Respite and Community Services** — confirmed to exist as a named entity via
   search only; never independently loaded. Not shipped as a candidate, named only inside
   the respite-absence entry as an SCS-listed alternative.

## Tool-call count + budget

- **My own direct tool calls (excluding the two sub-agents' internal calls):**
  approximately 55 — 2 ToolSearch, ~14 Bash (grep/curl/pypdf), ~24 WebFetch, ~15 WebSearch.
- **Sub-agent 1 (ADP):** ~20 tool calls, reported by the sub-agent.
- **Sub-agent 2 (Employment Ontario):** ~23 tool calls, reported by the sub-agent.
- **Combined tree total: ~98 tool calls.**
- **I did NOT run out of WebSearch.** Roughly 15 of my own + ~9 (sub-agent 2) + 3
  (sub-agent 1) ≈ 27 WebSearch calls against the shared ~200-call ceiling for the whole
  agent tree — well under budget. Direct WebFetch/curl carried most of the load, consistent
  with the brief's advice to lead with direct probing and keep search for disambiguation.
- Total wall-clock: roughly 30–35 minutes of active work (two sub-agents ran in the
  background in parallel with my own direct research, ~4–5 minutes each).
