# 06 — Snowball sub-agent HUNT RECORD (Public Accounts + Institutions), Durham

**Model:** claude-opus-5 (named explicitly on my spawn).
**Sub-agents spawned: NONE** — my task forbade it.
**Approx. tool calls: ~60.** **WebSearch calls used: 6 of my 20 cap.**
**Did I run out of search? NO — I did not run out of search.** I finished with 14 of my 20 WebSearch calls unspent, because Legs 1 and 2 were both solved with CKAN, sitemaps and `wp-json`. Search was used only for disambiguation (4× Ontario Tech / Trent, 2× Leg-1 corporate identity). **This sweep is CONVERGED on its two assigned legs, not truncated** — but see the two named non-convergences at the end.

---

## LEG 1 — every query and probe

| # | Instrument / query | Result |
|---|---|---|
| 1 | `data.ontario.ca/api/3/action/package_show?id=public-accounts-detailed-schedule-of-payments` | **200**, JSON, `metadata_modified 2025-11-14`. 24 CSV resources, FY2014-15 → FY2024-25 (EN+FR). One resource row is entirely blank (name/format/url all empty) — a data defect in the CKAN record itself, noted. |
| 2 | GET the FY2024-25 EN CSV (`…/1677dc37-…csv`) | **200, 1,931,765 bytes, 15,570 data rows.** Columns `Amount $, Ministry, Category, Payment Detail, Recipient, Statutory, Additional Detail`. |
| 3 | Ministry frequency count, all 33 ministries/offices | MOH 3,616 · SolGen 1,458 · **MCCSS 1,367** · AG 1,008 · MTO 955 · MLITSD 846 · … · Lt-Gov 4. |
| 4 | MCCSS category split | Transfer Payments **1,187** · Other 131 · Travel 40 · Statutory 5 · Salaries 3 · Benefits 1. |
| 5 | ⭐ **FULL ENUMERATION of all 1,187 MCCSS Transfer-Payment recipients, read end to end** (not grepped) | 62.2 KB of recipient+amount, read in three passes. **This is what the brief demands and it paid: it is the only way I saw `Bethesda-House of Mercy (Bowmanville)`, `Safehope Home`, `Crest Support Services (Meadowcrest)` and `New Leaf` — none of which contains a Durham place name.** |
| 6 | All-ministry place-name pass, 25 terms (durham/oshawa/whitby/ajax/pickering/clarington/bowmanville/uxbridge/scugog/port perry/brock/beaverton/cannington/sunderland/courtice/newcastle/brooklin/claremont/lakeridge/lake ridge/ontario shores/ontario tech/trent university/grandview/pine ridge/central east) | 120 recipient×ministry pairs. **This pass, and only this pass, caught `Durham Deaf Services Inc` (MLITSD, not MCCSS), `AIDS Committee of Durham` (Health), `Durham Medical (1983) Ltd.` / `Inspiair Durham Inc.` / `Durham Home Respiratory Services Inc.` (Health equipment vendors), and the Boys & Girls Club of Durham's SECOND ministry (Tourism, Culture & Sport).** A ministry-scoped sweep would have missed all of them. |
| 7 | ⚠ Noise found by that same pass | Office of the Chief Electoral Officer lines for "Ajax", "Durham", "Oshawa", "Whitby", "Pickering-Uxbridge" are **ELECTORAL DISTRICTS, not bodies**; plus Brooklin Concrete, Brooklin Kennel, Durham Radio, Durham Reporting, Durham-Metro Courier, Avison Young/Whitby Town Square Plaza, Pickering Square (1986) Inc. Recorded so a later place-name grep does not surface them as finds. |
| 8 | Dedupe: `grep -h '^### ' notes/w1_pool/durham/findings/*.md \| sort -u` | **362 headings** across 8 prior finding files → the de-dup baseline. |
| 9 | Dedupe: 28× `grep -i '<name>' data/local_resources.csv data/programs.csv` | See per-item "Already carried?" lines. |
| 10 | Catchment check on the two apparent EDIT candidates | `loc_von_hamilton` is **VON Hamilton**; `loc_participation_house_toronto` / `loc_participation_house_markham` are **Toronto/Markham**. **VON Durham Region Community Corporation and Participation House Project (Durham Region) Inc are separately incorporated bodies → NEW ROWS, not edits. No EDIT to a carried row was found in this leg.** |

### ⚠ Structural limits of the Public Accounts instrument — three, all load-bearing
1. **No address column.** A recipient is placed in Durham by name or by first-party check. **This is what produced my one wrong call (New Leaf), which I caught and struck in the findings file.**
2. **$120,000 transfer-payment floor.** Everything below it is a single line: `Accounts Under $120,000 = $6,269,803,760`. **Therefore ABSENCE FROM THIS FILE IS EVIDENCE OF NOTHING.** Precious Minds, Aja Support Services and Brodie — all already in this sweep, all real — are absent for exactly this reason.
3. **Corporate grain only.** Kerry's Place ($73.8M), Karis ($188.2M), Reena ($73.3M), Deafblind Ontario Services ($23.0M) certainly deliver into Durham; the file cannot tell you so.

### First-party probes run in Leg 1 (all recorded, including the failures)
`newleafllt.ca` 000 · `www.newleafllt.ca` 000 · `crestsupportservices.ca` **525** (Cloudflare TLS handshake failure at origin — a broken host, not a 404) · `safehopehome.com` **200/212,682** · `durhamdeafservices.ca` 000 · `durhamfamilycourtclinic.com` 000 · `dafrs.com` **403** · `participationhousedurham.ca` 000 · `dfcc.on.ca` 000 · `durhamfcc.ca` 000 · `durhamfamilycourtclinic.ca` 000 · **`dfcc.ca` 200/44,145 — WRONG ORGANISATION** (Diverse Field Crops Cluster, a Saskatchewan agri-science cluster; a trap recorded in the findings) · `lakeridgecss.ca` 000 · `lrcss.ca` 000 · `participationhouse.ca` 000 · `phdurham.ca` 000 · **`rfecydurham.com` 200/24,730** · `durhamdeaf.ca` 000 · `crestsupport.ca` 000.
**Workaround attempted on the one 403:** `https://r.jina.ai/https://dafrs.com/` → proxy returned a **bot-verification interstitial**, i.e. the host challenges datacentre egress. **Recorded as bot-blocked, NOT as defunct** — and the FY2024-25 MCCSS payment of $9,486,424 independently proves it was operating.

---

## LEG 2 — every source, including the empty ones

### Sitemaps / REST pulled
| Host | Instrument | Result |
|---|---|---|
| ontarioshores.ca | `/robots.txt`, `/sitemap.xml` | **200 · 217,418 bytes · 1,275 `<loc>`** (Drupal Simple XML Sitemap). Fully enumerated; `/services/` node = 48 programs. |
| lakeridgehealth.on.ca | `/robots.txt` | **200 · 150 bytes** — and it discloses `Sitemap: https://www.lh.ca/sitemap-xml/`. ⭐ **This is how I learned Lakeridge has RELAUNCHED onto `lh.ca` (Umbraco).** |
| lh.ca | `/sitemap-xml/` | **200 · 144,275 bytes · 586 `<loc>`.** Fully enumerated. |
| durhamcollege.ca | `/robots.txt`, `/sitemap.xml`, `/wp-json/wp/v2/*` | robots 200; **⚠ `sitemap.xml` is a 45-URL RECENTLY-CHANGED feed, NOT an index** (mostly `/people/` and `/event/`) — a decoy. **`wp-json` open and complete.** |
| ontariotechu.ca | `/robots.txt`, `/sitemap.xml` | 200 · **3,663 bytes · 251 `<loc>` — a curated NAV map, not a page index.** `/wp-json/…` → 404 (not WordPress). `/sitemap_index.xml` → 404. |
| healthsciences.ontariotechu.ca · research.ontariotechu.ca | `/sitemap.xml`, `/robots.txt` | **404** (genuine Ontario Tech 404 pages, correct `<title>`). |
| trentu.ca | `/sitemap.xml` → `/durham/sitemap.xml` | **200 · sitemap INDEX of 157 child sitemaps** → Durham child sitemap **200 · fully enumerated**. |

### ⚠ Blocked-200 measured this run (a fifth variant for the shared list)
**`durhamcollege.ca` page URLs return HTTP 200 with ~21–23 KB of pure navigation chrome and ZERO page body** — the content is injected client-side by the page builder. `dental-clinic` → 23,198 bytes of nav; `dc-kids-speech-and-language-clinic` → nav only; the DC Kids news post → nav only. **A status check, a size check and even a `txt`-extraction all look like a successful read.** **Workaround, exactly as the brief prescribes: `wp-json/wp/v2/pages?slug=<slug>&_fields=title,content,modified,link` returned the full body every time, plus a `modified` date for free, at zero WebSearch cost.**

### ⛔ The JS-only search box that I FOUND and still could not use — a new sub-case
`ontariotechu.ca` has no visible search endpoint; I pulled the homepage and grepped the form actions → `search-results.php` → fetched it → it is a **Google Programmable Search Engine, `cx=000418773383549209527:e7fgbeqaz14`**, rendered client-side. I tried the unauthenticated CSE element endpoint `cse.google.com/cse/element/v1?...&cx=…&q=…` for `clinic`, `community+participants`, `adapted+exercise` → **HTTP 403 / 1,103 bytes, a Google bot-detection "Sorry…" interstitial on all three.** ⛔ **I stopped there — going further would mean defeating bot detection.** **Recommendation for the shared brief: the rule "a JS-only search box is a REST endpoint you have not found yet" needs the corollary that when the endpoint turns out to be a THIRD-PARTY search service (Google CSE, Algolia, Coveo), finding it does not open it, and the site must be recorded as closed to automated enumeration rather than as swept.**

### ⛔ A decommissioned host, first-party and explicit
`faculty.ontariotechu.ca/lloyd/` (and `/index.html`, `/students-in-the-lab.html`) → **HTTP 404, body: "faculty.ontariotechu.ca — This site has been decommissioned."** (1,614 bytes.) **Not a bot block, not a redesign — an explicit whole-host decommission notice.** This was the single most promising Ontario Tech lead (Dr. Meghann Lloyd's Motor Behaviour and Physical Activity Lab, adapted physical activity for children with developmental disabilities). Any citation to a page under that host, anywhere, is dead.

### The 6 WebSearch queries — every one, including the thin ones. **"Ontario" appended to all six** per the brief.
1. `Ontario Tech University Oshawa Ontario community clinic open to the public kinesiology adapted exercise` (domain-limited to ontariotechu.ca) → **10 links, ALL academic program pages.** No community clinic. *Empty for my purpose.*
2. `Ontario Tech University Ontario research participants wanted children disability autism study Oshawa recruit` → autism **research** at Ontario Tech (Lloyd, Balogh, Kerpan), an Autism Scholars Award. **No recruitment posting, no service.** *Empty for my purpose.*
3. `Meghann Lloyd Ontario Tech Ontario motor skill program children developmental disability community Oshawa` → ⭐ the productive one: surfaced `faculty.ontariotechu.ca/lloyd/` (now decommissioned), the "Cycle-IN" case study, and the fact that **Lloyd is a senior research associate at Grandview Children's Centre** — a real Ontario Tech × Grandview link.
4. `"Cycle-IN" Ontario cycling program children intellectual developmental disabilities Durham Ontario Tech Grandview` → **no first-party service page, no intake route.** Cycle-IN is published as an applied case study, not an offering. *Correctly empty — and this is the search that stopped me writing a program row for a research project.*
5. `"New Leaf" "Living and Learning Together" Bowmanville Ontario developmental disabilities agency` → ⛔ **REFUTED MY OWN HYPOTHESIS.** newleaf.ca places its 14 properties in **north-east York Region and South Simcoe**, not Durham. N6 struck.
6. `"Durham Family Court Clinic" Oshawa Ontario children assessment services` → corroborated existence, address (44 Richmond St W Unit 201, Oshawa L1G 1C7), phone (905-259-4248) and its program set. First-party domain still not found.

⚠ **Search-result hygiene note:** query 6 returned `211ontario.ca` and `ementalhealth.ca` records among the results. **I did not open, fetch, or enumerate either** — the owner's 2026-08-21 prohibition. The corroboration I used came from `directory.durham.ca` (the Region's own directory) and the search summary, and the address/phone are flagged as needing first-party confirmation.

---

## VERIFIED ABSENCES — each with GRAIN, METHOD and SOURCE

1. **Ontario Tech University has no community-accessible clinic or standing program.**
   **Grain:** everything Ontario Tech publishes on `ontariotechu.ca` and its faculty subdomains.
   **Method:** robots.txt + full 251-URL sitemap enumeration + Faculty of Health Sciences nav read + `search-results.php` engine identification + CSE element-endpoint attempt (403) + direct probing of the one named lab host (decommissioned) + 3 targeted web searches.
   **Source:** first-party Ontario Tech pages.
   ⚠ **This absence is WEAKER than the same claim would have been six months ago, and I am saying so rather than absorbing it.** Two independent degradations: (a) the ⛔ 211/eMentalHealth family is no longer a discovery instrument, and that index is precisely where a university-run community program with its hook buried in eligibility prose would have surfaced (measured at 37–76% of records in past areas); (b) the site's own search is a third-party CSE that blocks automation. **Correct reading: "not published on their own site and not findable by the instruments available to me", NOT "does not exist".** A phone call to the Faculty of Health Sciences would settle it; I could not make one.

2. **Trent University Durham GTA has no community-accessible service.**
   **Grain:** the complete `trentu.ca/durham/` sitemap.
   **Method:** full enumeration of the campus's own child sitemap. Every support sits under `/durham/supports-services/` and is for enrolled students (advising, academic skills, career, counselling + peer support, exam centre, First Peoples House of Learning, health benefit plan, peer health educators, student accessibility services, wellness + food pantry). The only outward-facing node is `government-relations-community-partnerships`, which is institutional relations.
   **Source:** first-party. Same recall caveat as (1).

3. **NOT AN ABSENCE, stated so it is not recorded as one later:** Ontario Shores' community clinics named in its sitemap for **Kawartha Lakes** and **York Region** (plus a **York Region Van Outreach Service**) show its reach extends beyond Durham. That is catchment evidence, not a Durham gap.

---

## What I could NOT settle (named, not buried)

1. **Durham Family Court Clinic's first-party website.** Four candidate domains dead; `dfcc.ca` is a different organisation entirely. **Test 2 of the six-test bar is UNMET** for this body and it therefore ships as MEDIUM, not HIGH.
2. **Whether N14 Safehope Home and N15 Crest Support Services (Meadowcrest) Inc are Durham bodies.** Both were surfaced by the full-list read as place-name-free candidates; neither has a first-party page I could load (Safehope's site is live at 200/212,682 but I did not read it for catchment; Crest's `.ca` returns HTTP 525). **After the New Leaf refutation these must be treated as hypotheses.**
3. **DAFRS's own content** — bot-blocked at the origin and through the jina proxy. A browser session is the next step.
4. **Ages and catchment for the DC Kids Speech and Language Clinic** — genuinely not published. Needs an email to `speechandlanguageclinic@durhamcollege.ca`.
5. **Whether `CentralConnectMHA@lh.ca` / 905-440-7534 / 1-833-392-7363 is a central intake for ALL Lakeridge Mental Health & Addictions**, or EPI-only. If the former it is a single front door for ~25 programs and worth its own row. Flagged, not claimed.
6. **The ~35 Lakeridge Health programs I enumerated from the sitemap but did not load.** They are listed in the findings file as an explicit seed list and are **LEADS, not candidates** — none has been through the six-test bar.

## Recommendations for the shared instrument notes (three new, all measured today)
- **Blocked-200 variant #5:** a **client-side page-builder** CMS serving 200s of pure nav chrome (`durhamcollege.ca`, ~21–23 KB every time). `wp-json` defeats it and yields `modified` dates free.
- **The JS-search corollary:** when the search endpoint you find turns out to be a **third-party service** (Google CSE / Algolia / Coveo), finding it does not open it. Record the site as closed, not swept.
- **`robots.txt` is a relaunch detector.** `lakeridgehealth.on.ca/robots.txt` disclosed the `lh.ca` relaunch in 150 bytes. Cheaper than any other method, and it triggers the brief's "after a relaunch, a 404 means URL moved" rule automatically.
- **Public Accounts has no address column** — a place-name-free recipient is a hypothesis, not a Durham body. Measured against my own error (New Leaf), not someone else's.

**Runtime:** roughly one working session. **Files written early and re-saved five times** as required.
