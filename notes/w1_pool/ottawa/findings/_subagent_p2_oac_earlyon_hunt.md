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
