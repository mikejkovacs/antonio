# Hunt record — Ottawa PASS-2 gap-fill sub-agent (OAC / FASD+rare / EarlyON)

Model: Opus. Modality `11_pass2_gapfill` (sub-agent). Run date 2026-08-21.
Brief read in full: `notes/w1_pool/00_finder_brief.md`.
Browser MCP NOT used (parent owns the browser this pass) — per task instruction.
I ran out of search: **NO** (see final tally at bottom).

---

## GAP 3 — the four OAC orgs + the OAC member list

### 3.0 Domain probe sweep (no WebSearch spent)
`curl --compressed -sS -L -o /dev/null -w '%{http_code}'` against 12 guessed domains:

| domain | result |
|---|---|
| gignul.ca | **TLS handshake failure** — `LibreSSL/3.3.6: error:1404B438 ... tlsv1 alert internal error` |
| gignul.org | connection timed out (20s) |
| gignul.com | 200 but **114 bytes** (parked stub, unrelated) |
| kagitamikam.org | 436, 0 bytes |
| kagitamikam.ca | **200, 18,484 b — redirects to kagitamikam.com** |
| kagitamikam.com | **200, 18,484 b** |
| tewegan.ca | NXDOMAIN |
| teweganhousing.ca | **500** |
| inuithousing.ca | NXDOMAIN |
| inphc.ca | NXDOMAIN |
| ottawaaboriginalcoalition.ca | **200, 319,246 b** |
| ottawaaboriginalcoalition.com | NXDOMAIN |

### 3.1 Ottawa Aboriginal Coalition — member list (LARGER than pass 1's set? NO)
- `https://www.ottawaaboriginalcoalition.ca/` LOADED-OK (Wix). `sitemap.xml` LOADED-OK
  (Wix sitemapindex; `pages-sitemap.xml` lastmod **2026-08-19** — the site is actively maintained).
- `https://www.ottawaaboriginalcoalition.ca/our-members` LOADED-OK. Member logos are Wix images with
  **no external hrefs** (checked: only outbound link on the page is the OCF foundation fund).
  Recovered the member set two independent ways:
  1. image `alt` attributes: `Gignul.jpg`, `INPHC.jpeg`, `Inuuqatigiit.png`, `KAGITA.jpg`,
     `MINWAASHIN.jpg`, `Makonsag.jpg`, `TEWEGAN.jpg`, `odawa.png`, plus two unlabelled `131.png`,
     `132.png`.
  2. **the embedded Wix page map** (`"pageId":…,"title":…,"pageUriSEO":…` — 264 entries, dumped in
     full) which names one member-profile lightbox per member:
     Gignul Non-Profit Housing Corporation · Inuit Non-Profit Housing Corporation · Kagita Mikam ·
     Makonsag Head Start · Minwaashin Lodge · Odawa Native Friendship Centre · Tewegan Housing for
     Aboriginal Youth · Tungasuvvingat Inuit · Wabano Centre for Aboriginal Health · Inuuqatigiit
     Centre. **= 10 members, all already in the register (O260–O273).**
     (The two unlabelled logos resolve to Wabano + TI, which have profile pages but image-name alts.)
- **VERDICT: the OAC member list is NOT larger than pass 1's set. No new OAC member.**
  Member-profile pages are Wix LIGHTBOXES — the `/copy-of-…` URIs from the page map all render the
  site 404 page when fetched directly (three tried, all 404-body-under-200). They are not
  independently addressable; nothing lost, the org descriptions are duplicated on the orgs page.
- `https://www.ottawaaboriginalcoalition.ca/indigenous-orgs-businesses` LOADED-OK — a *wider*
  directory (Local Orgs / Lodges / Student Services / Businesses / Provincial / National), read in
  full. Yielded ONE Ottawa body not in the register: **Larga Baffin** (see findings file, flagged
  OUT-OF-SCOPE-BY-RESIDENCY, not claimed as a candidate). Everything else was either already in the
  register, a federal-employee lodge (Iskotew, Kumik — out of scope), a post-secondary Indigenous
  student centre (Mamidosewin/Algonquin, Ojigkwanong/Carleton, Mashkawaziwogamig/uOttawa, La Cité
  Mino Pimatisiwin, Heritage College — no disability hook stated, out of scope), a business, or a
  provincial/national advocacy body (already-carried tier).
- OAC's own PROJECT pages surfaced in the page map and NOT yet swept by any pass-1 modality
  (flagged to the parent as a residual, see findings file): `/palliative-care`,
  `/family-healing-lodge`, `/wellbeing-workers` (Indigenous Well-Being Workers),
  `/indigenous-mental-health-strategy`, `/urban-indigenous-health-alliance`,
  `/indigenous-employment-hub`, `/ccicy`, `/homelessness-project`, `/housing-homelessness-strategy`.

### 3.2 Kagita Mikam — SWEPT TO FULL OWN-SITE DEPTH → **VERIFIED ABSENCE**
Own site = `https://kagitamikam.com` (`kagitamikam.ca` 301s to it). WordPress.
- `/` LOADED-OK · `/about/` LOADED-OK · `/our-services/` LOADED-OK · `/policies/` LOADED-OK ·
  `/contact/` LOADED-OK · `/indigenous-opportunities-network/` LOADED-OK.
- `sitemap.xml` LOADED-OK (`wp-sitemap-index` → posts / page / portfolio / taxonomies / users).
- `wp-json/wp/v2/pages?per_page=100` LOADED-OK → **15 pages total, complete enumeration**
  (Home mod. 2024-12-23, Policies 2021-10-26, Job Opportunities 2023-02-01, ION 2025-01-06,
  Our Services 2021-04-15, About 2021-04-19, Contact 2023-01-30, + 8 unused theme demo pages).
- `wp-json/wp/v2/media?per_page=100` LOADED-OK → full asset list; **3 PDFs pulled and text-extracted
  with pypdf**: `EEI-Customer-Service-Policy-Final.pdf`,
  `SAO-Ottawa-EEI-Customer-Service-Policy-August-2021.docx.pdf`, plus the ION brochure link.
- **Only disability mention anywhere on the own-site surface** is a footnote in the customer-service
  policy: *"This includes abiding by the Customer Standard set out by the Accessibility for
  Ontarians with Disabilities Act (AODA)."* That is baseline statutory compliance, **not** an
  accommodation provision in the training/employment intake, not a stream, not a fund.
  The service list (`/our-services/`) — Purchase of Training, Mobility Assistance, Targeted Wage
  Subsidy, Labour Market Partnership, Job Creation, Self Employment Assistance, On-the-Job Training,
  Summer Youth Initiative, Youth Work Experience — carries **no disability stream**, and the funding
  criteria prose is status/residency-based only.
- **VERIFIED ABSENCE.** GRAIN: *a disability-specific program, stream, fund, or stated
  accommodation provision on Kagita Mikam's own published surface, as at 2026-08-21.*
  METHOD: full own-site page walk + `wp-json` page enumeration (all 15) + `wp-json` media
  enumeration + local pypdf extraction of both policy PDFs. NOT fetch-only.
  CAVEAT the verifier should keep: an ISETS Local Delivery Mechanism's disability-accommodation
  provision, if one exists, would live in the ISETS contribution agreement / an intake form, not
  necessarily on the website — so this is an absence *on the published surface*, not a claim that
  no accommodation is available if a client asks.
- **Useful non-disability fact recovered:** Kagita Mikam has a real **Ottawa satellite office at
  815 St. Laurent Blvd., Room 231, Ottawa K1K 3A7, tel (613) 565-8333** — the SAME building as
  Odawa Native Friendship Centre (register O260). Catchment per `/about/`: *"west from Oshawa and
  east of Ottawa"*; head office is Shannonville (K0K 3A0), (613) 962-3103, info@kagitamikam.ca.
  Non-status / non-member-community clients are funded through the **OFIFC Apatisiwin** program.
  Currency: `wp-json` `modified` 2024-12-23 on Home, 2025-01-06 on ION; footer "© 2026".

### 3.3 Tewegan Housing for Aboriginal Youth — **SITE IS DOWN**, absence established via Wayback
- `https://teweganhousing.ca/` → **HTTP 500, WordPress fatal**: body reads *"There has been a
  critical error on this website."* Confirmed with THREE clients per the brief's block rule:
  (a) default `curl --compressed` → 500; (b) `curl` with a Chrome UA → 500;
  (c) `https://r.jina.ai/https://teweganhousing.ca/` (headless Chrome) → *"Warning: Target URL
  returned error 500"*. **This is a genuine server-side failure, not a client-fingerprint block.**
- `/wp-json/wp/v2/pages?...` → 500 (WP error page). `/sitemap.xml` → 500.
- Wayback CDX (`web.archive.org/cdx/search/cdx?url=teweganhousing.ca&matchType=domain`) shows
  `wp-json` returning **500 as far back as the 2024-01-19 crawl** and again 2025-08-03 — so the site
  has been broken for **at least ~2.5 years**, last healthy captures 2022-02/2022-06.
  `xmlrpc.php` still 200s (2026-06-09 capture), so the host is alive; only PHP app is broken.
- Read the last healthy site IN FULL from Wayback `20220615`: `/` (LOADED-OK 10,255 b),
  `/about-us/` (LOADED-OK), `/services/` (LOADED-OK), `/history/` (LOADED-OK), `/contact/`
  (LOADED-OK). `/mission/` snapshot 500s at Wayback itself (their internal error, not the site's).
- **VERIFIED ABSENCE.** GRAIN: *a disability-specific stream, unit type, eligibility provision, or
  accessibility feature on Tewegan Housing's own published surface.* METHOD: live probe with three
  distinct clients (all 500) + a complete Wayback read of the last healthy capture of every content
  page. Content is squarely homelessness/transitional housing: 12 beds, First Nations/Inuit/Métis
  women 16–29, up to 1 year, 24-hour supports, "supportive individual crisis counseling",
  cultural programming — **no disability language of any kind**.
- Existence + currency: still listed as a current OAC member (site © 2025, pages-sitemap lastmod
  2026-08-19) and described on OAC's orgs page. Charitable Registration **86451482RR001**
  (from the archived footer). Contact from the archived `/contact/`: **65 Harvey Street, Ottawa,
  ON K1S 0A8 · 613-233-0672 · welcome@teweganhousing.ca** — flagged as ARCHIVED, needs re-verify.
- **Reportable data-quality finding for the parent** (see findings file): a live-looking domain that
  a caregiver or a directory would follow and hit a fatal error.

### 3.4 Gignul Non-Profit Housing Corporation — **NO OWN WEBSITE HAS EVER EXISTED at gignul.ca**
- `https://gignul.ca/` → TLS handshake failure across BOTH curl (LibreSSL) and r.jina.ai's headless
  Chrome (`net::ERR_SSL_PROTOCOL_ERROR`, 422). `http://gignul.ca/` → 200, **197 bytes**, body is
  a meta-refresh to `defaultsite`.
- Wayback CDX for `gignul.ca` (domain match, all captures): every capture 2017 → 2025-07-31 is
  `/` or `/defaultsite`; **no content paths ever archived**. Pulled the 2017-09-16 capture:
  *"Welcome to gignul.ca — This Web page is parked by SiberName.com Web Hosting."*
  **The domain has been a registrar park page for at least nine years.**
- → the own-site leg is IMPOSSIBLE at that domain; continued at third-party depth (below).

### 3.5 Gignul, continued — the real own site, found without a domain guess
- `WebSearch` #1: `"Gignul" Non-Profit Housing Corporation Ottawa Ontario website` → surfaced
  **`gignulhousing.org`**, which the register did not have.
- `http://www.gignulhousing.org/` — **LOADED-OK** (6,706 b). An old IIS **iframe frameset**; the
  body carries only the mission statement, and **`grep 'href='` on the root returns nothing** — the
  nav lives in the iframe. `sitemap.xml` and `wp-json` both return the IIS 404 page (not WordPress).
- `http://www.gignulhousing.org/menu.html` — **LOADED-OK** (24,311 b) → the **complete 21-item site
  enumeration**: index · info · board · staff · maintenance · jobs · news · links · contactus ·
  madewan-place · mad-dev · gallery-Gignul · gallery-madawan-lodge · gallery-madawan-place ·
  Gignul_Newsletters · Madewan_Newsletters · and 5 PDFs (Tenant Handbook, Gignul + Madawan housing
  applications, 2 consent forms).
- Read `info.html`, `madewan-place.html`, `mad-dev.html`, `contactus.html`, `news.html` — all
  **LOADED-OK**. Pulled all three PDFs. `Gignul_Tenant_Handbook.pdf` extracted cleanly (25 pp,
  40,066 chars) → **0 hits** for disab / accessib / modif / wheelchair / mobility / barrier / adapt
  / ODSP / medical.
- **BLOCK, unresolved:** `Gignul_Housing_Application_Updated.pdf` (4 pp) and
  `Madawan_Housing_Application.pdf` (3 pp) are **scanned images** — pypdf extracts 3 and 2 characters
  respectively. `r.jina.ai` (which OCRs PDFs) returned **HTTP 429 "Per IP rate limit exceeded"**.
  Not retried further because the same shared IP was needed for the ottawa.ca leg. **Named residual.**
- Third-party currency leg: `https://www.champlainhealthline.ca/displayservice.aspx?id=212154` —
  **LOADED-OK**, *"This information was last completely updated on **July 20, 2026**"*. Adds ED
  **Marc Maracle**, Tenant Relations Officers **Dolores Peltier-Corkey** (ext 224) and **Tony
  Cruickshank** (ext 229), staff emails on a `gignul.org` domain (which **times out**), and
  *"Accessibility: **Not Wheelchair Accessible**"* for the office itself.
- Madawan Place (1043 Cummings Ave, 28 units) read in full — eligibility is Indigenous
  self-declaration + MMAH income limits, **no disability provision**; funded by **FIMUR via Ontario
  Aboriginal Housing Services (OAHS)**; City of Ottawa rent-supplements 9 of the 28 units.

### 3.6 INPHC — own-site leg impossible
- `inphc.ca`, `inuithousing.ca` NXDOMAIN. `WebSearch` #2 (`"Inuit Non-Profit Housing Corporation"
  Ottawa Ontario housing`) surfaced only 211/healthline/opengovca/Facebook records — **no own domain**.
- `https://www.champlainhealthline.ca/displayService.aspx?id=212303` — **LOADED-OK**, *"last
  completely updated on **April 15, 2026**"*. Note the record carries **no Website field at all**
  (Gignul's does) — corroborating that INPHC has no site. Full quotes in the findings file.

---

## GAP 4 — FASD and rare disease

### 4.1 Route in (no search spent)
Domain probes: `fasdontario.ca` 200 · `raredisorders.ca` 200 · `cheo.on.ca` 200 · `fasdone.ca` NXDOMAIN.

### 4.2 FASD ONE — `wp-json` page enumeration beat the site's own navigation
- `https://fasdontario.ca/wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified` — **LOADED-OK**,
  full page list with `modified` dates. Picked the three freshest relevant pages off it rather than
  crawling: **Assessment Services** (2026-01-12), **Support Groups** (2025-11-17), **FASD Committees**
  (2025-11-17). All three **LOADED-OK**.
- Assessment Services is organised **by region**; the *Eastern Ontario* block is CHEO and quotes the
  full FASD Assessment Clinic eligibility. Support Groups gave **FASD Group of Ottawa** and
  **Wabano FASD Support Group**. Committees gave the **Ottawa FASD Coalition** chair + email.

### 4.3 CHEO — first-party verification
- `https://www.cheo.on.ca/` LOADED-OK. eSolutions/iCreate CMS: `sitemap.xml` **404s**, `wp-json`
  returns an HTML error page — neither route works. **The A-Z clinic directory rendered inside every
  page's nav is the enumeration** — I read it off the served HTML.
- `.../access-team.aspx` **LOADED-OK** → its own links revealed **two** FASD pages:
  `/fasd-worker-program.aspx` and `/fetal-alcohol-spectrum-disorder.aspx`, both **LOADED-OK**.
  (Neither was reachable from the FASD ONE page, which links only the Access Team.)
- `.../genetics-clinic.aspx` **404** (the nav labels it "Genetics Clinic" but the slug differs);
  `.../metabolics-clinic.aspx` **LOADED-OK** and is where the rare-disease/IMD surface lives.
- **Declared as NOT swept:** the CHEO A-Z carries many further in-scope-shaped entries this pass did
  not open — Neurodevelopmental Disorders Diagnostic Clinic, Complex Care Program, Coordinated
  Service Planning, Extensive Needs Service, Down Syndrome Clinic, Rett syndrome, Clinic for
  Augmentative Communication, Development and Rehabilitation, Children's Treatment Centre,
  School Support Program, Autism Services (Foundational Family Services / caregiver support),
  Family-Managed Home Care, Nunavut Program, Neonatal Follow-up Clinic. **Handed to the parent.**

### 4.4 ABLE2 — the delivery agent
- `https://able2.org/wp-json/wp/v2/search?search=fetal` **LOADED-OK** → the FARP page + 2026 event
  records. `wp-json/wp/v2/pages?per_page=100` **LOADED-OK** → FARP `modified` **2026-01-08**.
- `https://www.able2.org/programs/fetal-alcohol-resource-program/` **LOADED-OK** (30,941 b), read in
  full. Corroborates CHEO line-for-line.

### 4.5 The sister index, and how the funded-directory enumeration was actually obtained
- `WebSearch` #3 surfaced **`fasdinfotsaf.ca`** (the Ontario government's FASD site, ex-Health Nexus).
- `https://www.fasdinfotsaf.ca/services-directory/` **404** (guessed path). Recovered the real path
  from the footer nav: `/service-provider/` — **LOADED-OK**, but the directory is a **JetEngine JS
  widget** showing *"Showing 1 - 10 of 95 Results"*. **A capped view, not an enumeration.**
- Got round it without a browser: `wp-json/wp/v2/types` **LOADED-OK** → custom post type
  **`service-provider`** → `wp-json/wp/v2/service-provider?per_page=100` **LOADED-OK, all 95
  records in one call**. Titles listed in full and scanned for Ottawa. (`meta` comes back empty —
  JetEngine fields are not REST-exposed — so I have titles, not addresses. The absence is asserted
  on titles, which name their region in this dataset's convention.)
- `WebSearch` #4 (`"Ottawa Young Parents Outreach" Ontario FASD Cathryn Fortier`) placed Ottawa Young
  Parents at **St. Mary's Home**. `stmaryshome.com/wp-json/wp/v2/pages?per_page=100` **LOADED-OK**
  (27 pages, complete) and `wp-json/.../search?search=FASD` → **`[]`**. So the Coalition is
  unpublished on its host org's site.

### 4.6 CORD
- `https://www.raredisorders.ca/` **LOADED-OK**; `sitemap.xml` **404**; no `wp-json` (static site).
  Enumerated the whole site from the nav (34 URLs). `/contact` **LOADED-OK** — carries the
  disqualifying first-party sentence quoted in the findings file.
- `/membership/affiliate-member-list` **LOADED-OK (200) but the list is JS-only** — the served HTML
  is 31,584 b of which only 1,148 b is text, all nav chrome. **Recorded as JS-only; not settled.**
  **→ parent's browser: `https://www.raredisorders.ca/membership/affiliate-member-list`** is the one
  page that could still yield an Ottawa-based rare-disease family organisation.

---

## GAP 5 — EarlyON

### 5.1 ottawa.ca is BLOCKED for this client — three variants tried, all failed
- Default `curl --compressed`: **HTTP 200 carrying an Incapsula interstitial** — *"Request
  unsuccessful. Incapsula incident ID: 1023000052426899056-…"*, 1,055 b. **A textbook blocked-200:
  the status says success and the body is a block.**
- `curl` with a **full browser header set** (Chrome 126 UA + Accept + Accept-Language +
  Sec-Fetch-* + sec-ch-ua trio + Upgrade-Insecure-Requests): **same Incapsula 200**, 1,059 b.
- `https://r.jina.ai/https://ottawa.ca/...`: 200 but **empty markdown** with *"This page contains
  iframe that are currently hidden"*.
- **ottawa.ca blocks datacentre egress on this path.** Not recorded as dead. **The City's own EarlyON
  operator/location list is therefore UNVERIFIED first-party and is handed to the parent's browser:**
  `https://ottawa.ca/en/family-and-social-services/children-and-families/earlyon-child-and-family-centres`

### 5.2 How the 24-operator enumeration was obtained instead
1. `data.ontario.ca` CKAN `package_search?q=EarlyON` and `q=child care centres` — **LOADED-OK, both
   empty of an EarlyON location dataset** (65 child-care packages, none is EarlyON sites). Recorded
   as a checked-and-empty route.
2. ArcGIS Online search: `q=owner:Ottawa AND earlyon` → **0**. `q=earlyon ottawa` → **6**, of which
   two matter: the City's own `Early_ON_Neighbourhoods` (service-planning **boundaries**, not sites)
   and **`EarlyON_Update`** (`services5.arcgis.com/J9ly9mqFE8PFT61a/.../EarlyON_Update/FeatureServer`).
3. `FeatureServer/0/query?where=1=1&outFields=*&resultRecordCount=500` — **LOADED-OK, 104 features**,
   fields `Name, Category, Type, Status, Address`. Grouped → **24 distinct operators**.
   Category: Mainstream 88 / Francophone 11 / Indigenous 5. Status: No Change 78 / **Old Location 14**
   / New Location 12.
- **⚠ CURRENCY CAVEAT, stated plainly:** this layer is owned by `jdimayug_uottawa`, i.e. **a uOttawa
  account, not the City**, and carries no publication date. It is **STRONG for the operator set**
  (operator names are stable) and **WEAK for site-level currency** — and the CRCOC finding
  (two EarlyON centres closed; City EOI May 2026) independently proves site-level staleness. I used
  it only to derive the provider set, then did the own-site leg per provider. Per the brief, a
  registry settles existence, not currency.

### 5.3 Per-operator technique and what blocked
- Primary tool: **`wp-json/wp/v2/search?search=<term>&per_page=30`** per host, for six terms —
  `CHEO`, `First Words`, `infant development`, `special needs`, `resource consultant`,
  `développement`. Costs **zero** WebSearch budget and searches posts + pages + custom types at once.
  Worked on: cscvanier.com, mothercraft.com, afchildrensservices.ca, seochc.on.ca, crcoc.ca,
  lacoccinelle.ca, wocrc.ca, carlingtonchc.com, ocsb.ca, able2.org, wabano.com, stmaryshome.com.
- **Failed with a WAF that rewrites `wp-json` to the full page HTML** (a variant of the brief's
  blocked-200): pqchc.com, centretownchc.org, ruralfamilyconnections.ca, ocdsb.ca, parentresource.ca.
  Fallback `?s=<term>` also fails on the Wix hosts (search is client-side).
- **Wix page-map extraction** (the trick that cracked the OAC members page) recovered site trees for
  pqchc.com (73 pages) and centretownchc.org (63) where search would not run; cityviewcentre.ca
  returned **0 page-map entries** (different Wix build) so it was walked by hand.
- Blocks NOT got round, all named in the findings table: `nrocrc.org` **403 to both curl variants**;
  `swchc.on.ca` **TLS cert name mismatch**; `grandirensemble.ca` **redirect loop (>50)**;
  `globalchildcare.org` **114-byte stub**; Centrepointe Child Care **no resolving domain**;
  `centretownchc.org` **JS-only**.

### 5.4 Empty results, recorded as the brief requires
La Coccinelle (0 hits on all six terms) · Carlington CHC (0 on CHEO/First Words/infant development) ·
City View Centre (generic "inclusive" only) · OCSB (school news only) · Andrew Fleck (no CHEO stream,
though it runs CISS and hosts First Words) · Rural Family Connections (no CHEO stream; OPH nurse +
First Words referral only) · Parent Preschool Resource Centre (development-literate generalist, no
specialised stream) · Mothercraft (**the register's O283 Mothercraft leg is NOT corroborated on
Mothercraft's own site** — its only CHEO mention is a 2021 news post about injury data).

---

## Verified absences asserted in this run (grain · method · date) — consolidated
1. Kagita Mikam — disability program/stream/accommodation on its own published surface · full page
   walk + complete `wp-json` page (15) and media enumeration + pypdf on both policy PDFs · 2026-08-21.
2. Tewegan Housing — disability stream/unit type/eligibility on its own site · live probe ×3 clients
   (all 500) + complete Wayback read of the last healthy capture of every content page · 2026-08-21.
3. Gignul — disability unit type/fund/eligibility on its published surface · full 21-item own-site
   enumeration + 25-page handbook text-extraction (0 keyword hits) + a 2026-07-20-dated healthline
   record · 2026-08-21 · **residual: two scanned-image application PDFs unread (jina OCR 429)**.
4. INPHC — same grain · no own site exists (2 NXDOMAIN + a healthline record with no Website field);
   settled on the 2026-04-15-dated healthline record · 2026-08-21.
5. OAC membership — no member beyond the register's O260–O273 · two independent extractions from
   `/our-members` (logo alts + the embedded 264-entry Wix page map) cross-read against
   `/indigenous-orgs-businesses` · 2026-08-21.
6. Ottawa FASD caregiver support group in the **provincial funded directory** — complete 95-record
   `wp-json` custom-post-type enumeration of `fasdinfotsaf.ca` · 2026-08-21 · **explicitly qualified
   by the sister index (FASD ONE lists two Ottawa groups), so this is NOT "no group exists."**
7. CORD as a local family-service body — its own contact page says it provides no clinical services
   and cannot make referrals; whole 34-URL static site enumerated from the nav · 2026-08-21 ·
   **residual: the affiliate-member list is JS-only.**

## Repo negative-claim timestamps (the brief's one-line guard)
```
git log --oneline -1 -- notes/w1_pool/ottawa/ottawa_pool.csv
git log --oneline -1 -- data/local_resources.csv
git log --oneline -1 -- data/programs.csv
```
(run below; the register was read at 396 rows, ids O001–O396, on 2026-08-21)

## Sub-agents
**None spawned** — my task forbade it.

## Budget and honesty lines
- **WebSearch calls used: 4 of my 35 cap** (Gignul domain · INPHC domain · Ottawa FASD
  Coalition/Group · Ottawa Young Parents). Every other lead came from direct URL probing,
  `sitemap.xml`, `wp-json` (pages / media / search / **types → custom post type**), Wayback CDX,
  ArcGIS REST, CKAN, and Wix page-map extraction. Every English search carried "Ontario".
- **Approximate tool calls: ~60.** Run length: one continuous session.
- **"I ran out of search": NO.** I finished with 31 of 35 WebSearch calls unspent. The sweep was
  **not** truncated by budget. It was limited in six named places by **client-side blocks**
  (ottawa.ca Incapsula · nrocrc.org 403 · swchc.on.ca TLS · grandirensemble.ca redirect loop ·
  globalchildcare.org stub · Centrepointe no domain), in two by **JS-only rendering**
  (centretownchc.org; CORD's affiliate list), and in one by an **OCR rate limit** (Gignul's scanned
  application forms). All nine are named with URLs for the parent's browser.
29a97a9 Ottawa candidate register: 396 rows frozen from 554 extracted records
268670f W1: three Simcoe municipalities had no home-care door at all — closed
4e8bb65 York accessible parking: grain closed across all nine municipalities, roll-up shipped
