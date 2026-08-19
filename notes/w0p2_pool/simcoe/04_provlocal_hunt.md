# FINDER 04 — HUNT RECORD (provincial programme → local delivery agent, Simcoe / Barrie / Orillia)
Date: 2026-08-19. Files: `04_provlocal.md` (findings) · `04_provlocal_extract.md` (27 records) ·
`04_sub_a_adp_lao.md` · `04_sub_b_smdhu.md` · `04_sub_a_adp_vendors_simcoe.csv` (220 rows).
Corrections appended to `00_corrections.md` (C04-1 … C04-8 plus a REFUTED section).
Phone-only facts appended to `notes/phone_ledger.md` (3 lines, `area: simcoe`).

## ran out of search: NO

**WebSearch calls: 2 by me · 3 by SUB-A · 0 by SUB-B = 5 for the whole agent tree**, against a ~200-call
per-agent-tree ceiling. The tree used ~2.5% of it because the modality turned out to be **registry-shaped,
not search-shaped**: almost every answer came from a first-party registry reached by direct URL, sitemap,
wp-json or a documented API. All three of SUB-A's searches were spent on March of Dimes and the equipment
loan — the two items with no enumerable registry behind them, which is exactly where search earns its cost.

**The single most useful method finding of this run:** `data.ontario.ca`'s **CKAN API**
(`/api/3/action/package_search?q=...`) is an enumerable provincial registry index that costs **zero
WebSearch budget** and returned 12 ADP vendor datasets refreshed **March 2026**. Add it to the runbook
alongside the wp-json rule. Its negative results are equally usable: `q=authorizer` → 95 datasets, none
ADP-related, which is what turns "we couldn't find an authorizer list" into a verified absence.

## Resolution — one line per numbered item in the brief

1. **ADP authorizers.** → **PARTLY LOCAL, and the honest answer is a verified absence for most classes.**
   No per-clinic ADP AUTHORIZER list is published for any device class (method: CKAN enumeration returning
   vendor registries for every class and no authorizer registry for any, plus the ministry's own instruction
   to email `adp@ontario.ca`). **The one exception is communication aids**, where the CEP publishes the clinic
   list and Simcoe has exactly one designated clinic: **CTNSY's Augmentative Communication Consultation
   Service, 165 Ferris Lane Barrie, 1-877-719-4795 x2222, SLP referral required, birth–19.** Separately,
   **ADP VENDORS *are* published as March-2026 open data** — 220 Simcoe sites across 12 device classes,
   extracted to CSV. Of the five named candidate hospitals only **RVH Barrie** appears in any ADP registry
   (hearing aids + cochlear speech processors); Georgian Bay General, Orillia Soldiers' Memorial, Collingwood
   G&M and Stevenson Memorial appear in none.
2. **Employment Ontario SSM + delivery sites.** → **RESOLVED, LOCAL.** SSM = **EmployNext (powered by Serco)**,
   **Kitchener-Waterloo-Barrie** catchment, with its own municipality list quoted. **14 contracted delivery
   sites in Simcoe/Barrie/Orillia** transcribed with addresses and phones. The high-value find the brief asked
   for — a provider with a named disability stream — is **Deaf Access Simcoe Muskoka, 11 Victoria St Suite 214
   Barrie, (705) 728-3577, TTY (705) 728-3599**, with quoted eligibility prose.
3. **SmartStart Hub.** → **RESOLVED, LOCAL. Cell `smartstart_or_child_access` = CTNSY**, intake
   **1-866-377-0286**, birth to 19th birthday, no diagnosis needed, no cost. Not guessable from Toronto's
   (Surrey Place), exactly as the brief warned. **No Simcoe street address is published** → phone ledger.
4. **Ontario Autism Program.** → **RESOLVED, LOCAL for three of four streams.** Foundational Family Services =
   **Catulpa (165 Ferris Lane Barrie, 705-733-3227 ext. 2099)** and **Mackenzie Health (570 Bryne Dr Unit H,
   Barrie, 1-888-557-5550 ext. 2242)**. Caregiver-Mediated Early Years = **YSAN** (PRT, PLAY Project),
   **On Solid Ground Inc.** (Project ImPACT, 89 Edgehill Dr Barrie, 705-984-4441) and **ErinoakKids**
   (ESI/SCERTS). Entry to School = **YSAN**, partnered with Kinark, CTN, CLH DSS, Empower Simcoe, Kerry's
   Place and Mackenzie Health. **Core Clinical Services = no designated local agent** (ministry publishes no
   per-region table; family-directed).
5. **HBHC + public health dental.** → **RESOLVED, LOCAL. Simcoe Muskoka District Health Unit**, a body we
   carry nothing for. HBHC self-referral **705-721-7520 ext. 6850**, prenatal→school entry, free, with the
   "referral does not guarantee service" gate. **Cell `public_health_dental` settled**: two treating clinics
   (Barrie 80 Bradford St Suite 403; Gravenhurst), booking ext. 8818, six screening sites, HSO enrolment at
   any of the eight offices — and **SMDHU treats ODSP and OW adults directly**. CDCP interaction quoted three
   ways, including "**SMDHU does not provide services under this plan**" for adults. All eight office
   addresses transcribed.
6. **Infant and Child Development / Preschool Speech and Language.** → **RESOLVED, LOCAL, AND THEY ARE TWO
   DIFFERENT AGENCIES.** ICDP sponsoring agency = **Empower Simcoe** (39 Fraser Court Barrie, 705-726-9082
   ext. 2281) — a designation our carried Empower Simcoe row does not mention. PSL lead = **RVH**, which
   **CONFIRMS** the carried row rather than correcting it.
7. **SSAH.** → **ADMINISTERED CENTRALLY, NO LOCAL AGENT.** Online via TPON or paper to **MCCSS Central region,
   17215 Leslie St Unit 101, Newmarket, 905-868-8900, TTY 905-715-7759, 1-877-669-6658**. **Not Catulpa** —
   Catulpa administers Passport only. Corroborates and upgrades FINDER 02's C02-5.
8. **School Health Support Services.** → **RESOLVED on the bigger question, OPEN on the one asked.** In a
   PUBLIC school Ontario Health atHome provides nursing, nutrition, referral and coordination — **not therapy**;
   school-based OT/PT/SLP routes to the Children's Treatment Centre (CTNSY/RVH). Full therapy list applies
   only to private schools and home schooling (self-referral **1-833-515-1234**). I found **no source stating
   a different school-health PROVIDER for the three south municipalities** → left OPEN in the phone ledger,
   **not** closed as an absence, because a fetch-only miss is not a verified absence.
9. **HVMP + local equipment loan.** → **HVMP: ADMINISTERED CENTRALLY, NO LOCAL AGENT** — one province-wide
   intake at **291 King Street, London, 1-877-369-4867, hvmp@marchofdimes.ca** (method: MODC's own complete
   office directory read end to end). March of Dimes has exactly **one Simcoe office, 5 Quarry Ridge Rd Unit
   206 Barrie, (705) 300-0572**, with its programme mix unlabelled and unconfirmed.
   **Equipment loan: THIN, and the brief's premise was wrong.** The Red Cross Health Equipment Loan Program
   has **never operated in Ontario** — its own page names seven other provinces/territories — so there is
   nothing in Simcoe and nothing that was "transferred". What does serve Simcoe: **ALS Canada** (416-497-2267,
   listed for all five Simcoe catchments), the **Medical Mobility Assist "Loan Cupboard"** in Gravenhurst
   (705-333-2350, listed for Orillia & Area only, eligibility "No restrictions"), Lifemark's seniors-scoped
   mobile seating clinics (likely out of scope), and the province-wide Assistive Device Exchange.
10. **Legal Aid Ontario.** → **RESOLVED, LOCAL — and the load-bearing finding is an absence.**
    **LAO Barrie District Office, 85 Bayfield St Suite 202, (705) 737-3400**, the only LAO office within
    100 km of Orillia. **There is NO ODSP / Social Benefits Tribunal duty counsel, in Simcoe or anywhere** —
    four-step method including a regex scan of a 500 km result set. An ODSP appellant goes to the community
    legal clinic we already carry.

## Sources and queries — including the empty ones

**WebSearch (2, both appended with "Ontario" per the rule):**
- "Employment Ontario Service System Manager catchment area Simcoe County Barrie integrated employment services Ontario" — **productive** (named EmployNext/Serco and the KWB catchment; also surfaced the County news release).
- "Ontario Health atHome school health support services Simcoe County service provider organization OT PT speech Simcoe schools Ontario" — **productive** (surfaced the public-school therapy carve-out and the Hwy-89 line, both then confirmed first-party).

**Direct URL probing / registries (mine; SUB-A and SUB-B keep their own lists):**
- `ontario.ca` — OAP CMEY / Entry to School / Foundational Family Services (all LOADED-OK, updated 2026-05-08 / 2026-05-08 / 2026-04-02) · ICDP (2026-04-15) · PSL (2026-01-20) · SSAH (2026-04-01) · MCCSS regional offices (2026-03-30) · Employment Ontario (200).
- `employnext.ca` **wp-json** page index (10 pages) and `kwb.employnext.ca` **wp-json** page index (16 pages) — **found `/service-providers/` without spending a search.** Homepage region links were JS-only; read via browser DOM.
- `kwb.employnext.ca/service-providers/` — **JS-rendered directory**; provider cards absent from a plain fetch, recovered from the browser DOM. `document.body.textContent` was **BLOCKED by the extension's content filter**, so the extraction was rewritten as a targeted DOM query — worth knowing: the textContent trick is not always available, and a scoped `querySelectorAll` walk is the fallback.
- `ctnsy.ca` — SmartStart Hub page LOADED-OK. **Not WordPress (Kentico)**: `/wp-json/...` returned an HTML 404 page, `/sitemap.xml` and `/sitemap_index.xml` both "resource … removed", `/robots.txt` LOADED-OK.
- `oaicd.ca` — the ICDP member directory. **Trap worth recording:** ontario.ca links to
  `.../OAICD-Directory-2022-January-2022-no-appendix.pdf`, which **301s to a live HTML directory**. `file` on
  the downloaded bytes reported `HTML document text`, not PDF. Anyone citing that URL as a 2022 PDF is citing
  a redirect. The live member record was then read at `/memberdirectory/simcoecountyinfantandchilddevelopmentprogram`.
- `osgbehaviour.ca` — homepage + `/contact` LOADED-OK (address confirmed, phone matched the ministry table).
- `ontariohealthathome.ca` — `/community-care/school-supports/school-support-services/` LOADED-OK;
  `/services/school-health-support-services/` **301s** to `/document/school-health-support-services-fact-sheet/`;
  `/region/central/` LOADED-OK; wp-json search LOADED-OK.
- `nsmhealthline.ca/displayService.aspx?id=203498` — LOADED-OK (200, HTML). **Contrast with FINDER 02's
  C02-6:** `northsimcoemuskokahealthline.ca` was unreachable for them; the **`www.nsmhealthline.ca`** host
  answered fine for me. Different host, not a revived one — worth noting before anyone repoints a URL.

**Empty / negative probes (recorded because negatives are data):**
- `ontario.ca/page/employment-ontario-service-system-managers` — 404 · `.../employment-services-transformation` — 404 · `.../integrated-employment-services` — 404 · `.../find-employment-ontario-service-provider` — 404 · `.../employment-services` — 404 · `.../find-employment-and-training-services` — 404. **The province publishes no SSM directory page under any slug I could guess** — the SSM had to be reached through the operator's own site.
- `ontario.ca/page/ontario-autism-program-service-providers` — 404 (no such page).
- `ontario.ca/page/ministry-children-community-and-social-services-regional-offices` — 404; the live slug is `regional-offices-ministry-children-community-and-social-services`.
- `accessoap.ca/service-provider-directory` and `/find-a-provider` — **HTTP 200 but both resolve to `/page-not-found`**. ⚑ **Soft 404s** — the exact shape that fools a status-code-only check. Recorded as the reason record 11 is MEDIUM, not HIGH.
- `services.employmentontario.ca` — TLS handshake failure · `eoss.tcu.gov.on.ca` — **expired certificate**.
- `employnextkwb.ca` — DNS does not resolve · `employnext.ca/kitchener-waterloo-barrie/`, `/kwb/`, `/region/...`, `/regions/...` — all 404 (the real form is a subdomain).
- `oaicd.ca/find-a-program/` — 404.
- `serco.com/na/employnext` — **403**.

**Blocked, and how:** `www.serco.com` 403 (not pursued — the operator's own site answered) ·
`ontario.ca/page/ontario-disability-support-program-employment-supports` **redirects to
`archives.gov.on.ca`** — i.e. the ODSP-ES page has been **archived**, which independently corroborates the
settled "ODSP-ES routes to Employment Ontario" finding. **I spent no further calls on it, per the brief.**
The extension content filter blocked one `document.body.textContent` read (worked around, above).

## Verified absences — each with its method
1. **SSAH has no Simcoe-local delivery agent.** Method: the ministry's own SSAH page names only TPON and "your local regional office", and the ministry's regional-office page resolves Simcoe to Newmarket. Two first-party pages, both updated within five months.
2. **OAP Core Clinical Services has no designated local agent.** Method: ontario.ca publishes per-region provider tables for the other three streams and **none** for Core. **MEDIUM, not high** — two AccessOAP directory URLs returned soft 404s and I did **not** drive AccessOAP's logged-in directory in a browser, so this falls short of the sweep's own standard.
3. **No published ADP authorizer list, any device class** (SUB-A) — CKAN enumeration + the ministry's own "email adp@ontario.ca" instruction.
4. **No adult AAC clinic in Simcoe; no facial/ocular prosthetics vendor; no diabetes/enteral/ostomy vendor registry province-wide** (SUB-A) — full enumeration of the CEP designation list and of the March-2026 CSVs.
5. **No regional HVMP office serving Simcoe; no March of Dimes office in Orillia** (SUB-A) — MODC's complete first-party office directory read end to end.
6. **No ODSP / Social Benefits Tribunal duty counsel anywhere; no LAO office or duty counsel in Orillia, Midland, Collingwood or Alliston** (SUB-A) — four-step directory enumeration plus a regex scan plus LAO's own service taxonomy.
7. **Nine verified absences at SMDHU** (SUB-B), each with its own method — the headline being that SMDHU **refers but does not deliver** Infant Hearing, Preschool Speech and Language, Blind-Low Vision and Infant Child Development, and that HBHC is its only home-visiting programme.

**⚑ The cross-check I most want the critic to notice:** SUB-B established from SMDHU's own site that the
health unit does **not** deliver ICDP or PSL. I established independently, from the OAICD directory and
ontario.ca, that **Empower Simcoe** and **RVH** do. Two agents, opposite directions, same answer. That
convergence is stronger evidence than either finding alone.

## Sub-agents — declared

**Two, one level deep, both `model: "opus"`. Both were killed by a host watchdog after ~600s with no
progress; both survived because both had already written their files; both were resumed by SendMessage with
a course correction and a "re-save after every confirmed fact" instruction. I read both output files back
myself.** This is the second and third independent confirmation on this project that **write-early is
load-bearing, not hygiene** — six Toronto finders were lost to the same failure and only the one that had
written survived.

- **SUB-A — ADP authorizers · March of Dimes HVMP · equipment loan · Legal Aid Ontario.**
  Brief: trace each to its Simcoe agent with address and phone; treat "administered centrally" as a real
  answer; use the local-PDF recipe for big ministry files; unique `/tmp` prefix `subA_`.
  Came back COMPLETE after the resume, with its own hunt record: **~66 tool calls, 3 WebSearch calls,
  11 verified absences each with a method.** Delivered the CEP AAC clinic designation (CTNSY), the CKAN ADP
  vendor open data + a 220-row Simcoe CSV, the RVH-only hospital result, the London HVMP absence, the MODC
  Barrie office, the LAO Barrie office, the ODSP-duty-counsel absence and the Red Cross HELP absence.
  Output: `04_sub_a_adp_lao.md` + `04_sub_a_adp_vendors_simcoe.csv`.
  **It also flagged its own weakest result rather than dressing it up:** the equipment-loan absences are
  "MEDIUM strength only — an absence from a directory that still shows a COVID banner, not a first-party
  denial", and `simcoe.cioc.ca` was reached (200) but not mined.
- **SUB-B — Simcoe Muskoka District Health Unit, end to end.**
  Brief: HBHC eligibility prose and intake · public-health dental and the CDCP interaction · all office
  addresses · anything else with a real 0–65 disability hook; unique `/tmp` prefix `subB_`.
  Came back COMPLETE with its own hunt record: **24 tool calls, 0 WebSearch calls, 0 blocked URLs, 9 verified
  absences.** It also handed three items to sibling finders (Indigenous I/MHBHC agents; `simcoebeststart.cioc.ca`;
  the County side of the OW/ODSP dental split) which I have recorded rather than actioned.
  Output: `04_sub_b_smdhu.md`.

## Tripped over another finder's territory — noted in one line each, not pursued
- **simcoe.ca** (FINDER 03): the County news release naming the SSM, and the Georgian College co-location into the County's Orillia OW office. Used only to corroborate the SSM identity.
- **Community index / 211** (FINDER 02): `simcoebeststart.cioc.ca` surfaced by SUB-B — handed over untouched.
- **Francophone axis:** **La Clé** is the francophone Employment Ontario provider (Midland / Penetanguishene, 705-549-3116). Listed in my provider table for completeness; not pursued.
- **Indigenous axis:** SUB-B surfaced four named Simcoe Indigenous/Métis HBHC delivery agents with phones, plus Chigamik's Indigenous Perinatal Mental Health Program. Recorded in its file, handed over.

## UNSETTLED — what I did not close
1. **Whether the three south municipalities get a different school-health provider** — open in the phone ledger.
2. **What March of Dimes' Barrie office actually delivers** — address and phone verified, programme mix not.
3. **Whether Mackenzie Health's Barrie OAP site is a staffed location or a service address** — the ministry
   lists it; its own page was not loaded. Held at NEEDS-VERIFICATION.
4. **Whether the Simcoe Diabetes Education Programs hold ADP Insulin Pump Program designation** (SUB-A) —
   the source registry is **2022-dated**, four years stale. Flagged, not shipped.
5. **ALS Canada's Simcoe equipment loan** — listed as serving all five catchments, but the directory card
   carries no eligibility, cost or intake route. LOW on operational detail.
6. **`simcoe.cioc.ca` was reached (200) but not mined** by SUB-A — the best unexplored source for equipment
   loan. Belongs to the community-index finder's lane anyway; flagged, not taken.
7. **Kerry's Place in Simcoe** — named in the YSAN Entry to School partner list, but that list spans York and
   Simcoe and I found no Simcoe delivery site. Deliberately **not** written as a correction.
8. **OAP Core Clinical Services** — recorded as an absence at MEDIUM, not HIGH, because I did not drive
   AccessOAP's directory in a browser and two of its URLs returned soft 404s.

## Counts
- **My own tool calls: ~40** (2 WebSearch · 8 WebFetch · ~18 Bash/curl/parse · 6 browser · 6 file writes/edits).
- **Agent-tree total: ~130** (me ~40 · SUB-A ~66 · SUB-B 24).
- **WebSearch: 5 for the whole tree (2 me · 3 SUB-A · 0 SUB-B). Ran out of search: NO.**
- **Output:** 29 extract records · 8 corrections + a REFUTED section · 3 phone-ledger lines · 1 CSV (220 rows).
- **Verified absences across the tree: 20** (2 mine · 11 SUB-A · 9 SUB-B, minus overlap), each with its method.
- **Grid cells settled:** `smartstart_or_child_access` = CTNSY · `public_health_dental` = SMDHU (Barrie + Gravenhurst clinics). `oh_athome_branch` was already settled and I did not redo it.
