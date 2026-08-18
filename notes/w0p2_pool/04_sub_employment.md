# Toronto — Local delivery agents for EMPLOYMENT SUPPORTS (Ontario)

Researched 2026-08-18. Method: WebSearch + WebFetch only (no browser tools). **WebSearch budget for the session was exhausted after 4 successful searches** — everything after that was reached by WebFetch on URLs discovered from those searches, from site sitemaps, and from in-page links. That is the single biggest limitation on this file; see "Could not resolve".

---

## HEADLINE FINDINGS (read first)

1. **A published, addressed list of WCG's contracted Toronto Employment Ontario providers EXISTS and was captured.** It is not on wcgservices.com — it is on WCG's own jobseeker-facing brand site **eoworks.ca**, at `https://eoworks.ca/about-us/service-providers/` (LOADED-OK). It lists ~99 Toronto service-delivery sites with street addresses, grouped under a **TORONTO** heading alongside PEEL / YORK / OTTAWA & EASTERN COLLABORATIVE. WCG's own site confirms ownership: *"WCG Services proudly manages Employment Ontario services in Peel, York, Toronto and Ottawa & the Eastern Collaborative."*
2. **The claim that ODSP Employment Supports is RETIRED is NOT supported by the evidence I found — I am reporting it as UNCONFIRMED / likely false as stated.** The MCCSS ODSP Employment Supports policy directives are still live on ontario.ca and were **last updated 2026-03-10**, and directive 3.1 still describes a *separate* ODSP-ES provider-choice pathway. See the "ODSP Employment Supports — status" block below. What IS evidenced is the weaker, structural statement from WCG/EOPG that IES *"combines employment services for social assistance clients with other government employment services under Employment Ontario."* Do not encode "ODSP-ES is retired" in Layer 1 on this evidence.
3. Provider-level **disability specialisation is visible in the system** — eoworks.ca's location finder carries an explicit **service-type filter of "General, Disability, or French support"** — but the filter results are rendered by a JS map I could not read. I recovered the disability-specialist set by reading individual provider pages instead.
4. The eoworks per-provider pages are **thin** (a 1–3 sentence blurb, no site address, no eligibility criteria, and a single shared phone `1-888-353-8140` / `ServiceCentre@eoworks.ca` for every provider). Real eligibility prose had to come from each agency's own website. **Under IES, intake is centralised** — the SSM's shared number and booking page, not the agency's own intake — which is itself a material fact for Layer 1.

---

## ENTITY BLOCKS

### 1. WCG Services — Employment Ontario Service System Manager (Toronto catchment)

- **Name:** WCG Services (Employment Ontario Service System Manager, Toronto catchment). Public jobseeker brand = **EOWORKS**.
- **What it is:** The Service System Manager (SSM) for the Toronto catchment under Ontario's Integrated Employment Services (IES) / Employment Services Transformation. It does not (mainly) deliver front-line service itself — it contracts, funds and manages the network of Employment Ontario service providers in Toronto, and runs the central intake channel.
- **Who runs it:** WCG Services (private, for-profit; also SSM for Peel, York, and Ottawa & Eastern Collaborative).
- **Catchment (source's words):** *"As the SSM for the Peel, York, Ottawa and Toronto catchment areas, we work closely with local Service Providers"* (wcgservices.com). And: *"WCG Services proudly manages Employment Ontario services in Peel, York, Toronto and Ottawa & the Eastern Collaborative."* (eoworks.ca/about-us/about-us/)
- **Disability hook (quoted):** No disability eligibility of its own. The system-level hook is WCG's description of IES: *"Integrated Employment Services combines employment services for social assistance clients with other government employment services under Employment Ontario."* The eoworks location finder offers filtering by *"General, Disability, or French support"*.
- **Ages:** Not stated at SSM level.
- **Cost:** Free (Employment Ontario services are no-cost to jobseekers).
- **How to apply:** Central intake — phone **1-888-353-8140**, email **ServiceCentre@eoworks.ca**, or "Book an appointment" at `https://eoworks.ca/book-an-appointment/`. Every eoworks provider page routes to this same number/email rather than to the agency directly.
- **URLs:**
  - `https://wcgservices.com/toronto-integrated-employment-services/` — LOADED-OK
  - `https://wcgservices.com/our-programs/employment-ontario-service-system-manager/` — LOADED-OK
  - `https://eoworks.ca/` — LOADED-OK
  - `https://eoworks.ca/about-us/about-us/` — LOADED-OK
  - `https://eoworks.ca/about-us/service-providers/` — LOADED-OK (the provider list)
  - `https://eoworks.ca/jobseekers/locations/` — **JS-only** for details (map + addresses/phones load dynamically; the static text yields only the provider dropdown and the filter labels)
- **Contact:** 1-888-353-8140 · ServiceCentre@eoworks.ca · partnership/procurement: eoprocurement@wcgservices.com
- **Currency evidence (dated):** wcgservices.com Toronto page states verbatim: *"Integrated Employment Services will begin in Toronto on March 1, 2025, following a Transition period from June 1, 2024."* eoworks.ca footer carries **"© 2026 All Rights Reserved"**. WCG's Toronto page names four current Community Integration Specialists by area (Sarah Brooks – Downtown Toronto; Kadaesha Lindsay – Scarborough; Chantel Cole – Etobicoke; Ryan Berg – North York).
- **Confidence:** **high** — SSM role, catchment, launch date and the provider list are all stated on first-party sites, corroborated across wcgservices.com and eoworks.ca.
- **How you found it:** WebSearch "WCG Services Service System Manager Toronto Ontario…" → wcgservices.com → its pointer to eoworks.ca → eoworks sitemap.

---

### 2. The published Toronto provider list (WCG / EOWORKS)

- **Name:** Employment Ontario Service Providers — TORONTO (eoworks.ca)
- **What it is:** WCG's published roster of contracted Employment Ontario service providers and their service-delivery sites in the Toronto catchment.
- **URL:** `https://eoworks.ca/about-us/service-providers/` — LOADED-OK (best extraction was via `https://r.jina.ai/https://eoworks.ca/about-us/service-providers/`, also LOADED-OK)
- **Currency evidence:** site footer "© 2026 All Rights Reserved"; the roster reflects the post-1-March-2025 IES model (it includes providers with no legacy ODSP-ES footprint, e.g. TDSB Next-Steps, YMCA GTA, VPI, WoodGreen). **No explicit "last updated" date is published on the page — this is a real freshness weakness.**
- **Confidence:** **high** that this is the published list; **medium** on the exact currency of any single row (no page date).

**Full TORONTO roster as published (organisation — site address, verbatim from source):**

| # | Organisation (as listed) | Address |
|---|---|---|
| 1 | ACCES | 2001 Sheppard Avenue East, Suite 201, North York, ON M2J 4Z8 |
| 2 | ACCES | 2100 Ellesmere Road, Suite 250, Scarborough, ON M1H 3C3 |
| 3 | ACCES | 489 College Street, Suite 100, Toronto, ON M6G 1A5 |
| 4 | Accessible Employment Services (SCIO) | 520 Sutherland Drive, Toronto, ON M4G 3V9 |
| 5 | Arab Community Centre of Toronto (ACCT) | 200-295 The West Mall, Etobicoke, ON M9C 4Z4 |
| 6 | Achēv | 1090 Don Mills Road, Suite 406, North York, ON M3C 3R6 |
| 7 | Achēv | 149 East Liberty Street, Suite 290, Toronto, ON M6K 3K4 |
| 8 | ACSA Community Services | 4155 Sheppard Avenue East, Suite 100, Toronto, ON M1S 1T4 |
| 9 | BGC East Scarborough / MAAT Youth Innovation & Cultural Centre | 62 Orchard Park Drive, Scarborough, ON M1E 3T7 |
| 10 | Brands for Canada – The EDGE Program | 29 Connell Court, Unit 3, Toronto, ON M8Z 5T7 |
| 11 | CCRW (Canadian Council on Rehabilitation and Work) | 1867 Yonge Street, Suite 906, Toronto, ON M4S 1Y5 |
| 12 | Canadian Training Institute (justice-involvement) | 3200 Dufferin Street, Suite 500, Toronto, ON M6A 3B2 |
| 13 | Caribbean African Canadian Social Services (CAFCAN) | 995 Arrow Road, North York, ON M9M 2Z5 |
| 14 | CICS (Centre for Immigrant and Community Services) | 2330 Midland Avenue, Toronto, ON M1S 5G5 |
| 15 | Centre francophone du Grand Toronto | 555 Richmond Street West, Suite 303, Toronto, ON M5V 3B1 |
| 16 | Centre francophone du Grand Toronto | 5 Fairview Mall Dr #280, North York, ON M2J 2Z1 |
| 17 | Collège Boréal Employment Services Centre | 34 Distillery Lane, Toronto, ON M5A 3C4 |
| 18 | Community Living Toronto (CLTO) | 50 Fairfax Crescent, Scarborough, ON M1L 1Z8 |
| 19 | Community Living Toronto (CLTO) | 20 Spadina Road, Toronto, ON M5R 2S7 |
| 20 | Community Living Toronto (CLTO) | 1122 Finch Avenue West, Unit 18, Toronto, ON M3J 3J5 |
| 21 | Community Living Toronto (CLTO) | 65 The East Mall, Etobicoke, ON M8Z 5W3 |
| 22 | Community Outreach Canada | 2100 Ellesmere Road, Unit 109, Toronto, ON M1H 3B7 |
| 23 | Corbrook | 300 Supertest Road, Unit 4, North York, ON M3J 2M2 |
| 24 | Corbrook | 581 Trethewey Drive, North York, ON M6M 4B8 |
| 25 | Corbrook | 931 Progress Avenue, Units 1–3, Scarborough, ON M1G 3V5 |
| 26 | COSTI | 1263 Wilson Avenue, 3rd Floor, Toronto, ON M3M 3G2 |
| 27 | COSTI | 1885 Weston Road, Toronto, ON M9N 1V9 |
| 28 | CVE Inc. | 5000 Yonge Street, Suite 1901, Toronto, ON M2N 7E9 |
| 29 | Deaf Services Canada | 60 St. Clair Ave. E, Toronto, ON M4T 1N5 |
| 30 | Dixon Hall Employment Services | 58 Sumach Street, Toronto, ON M5A 3J7 |
| 31 | Epilepsy Toronto | 1425 Bayview Avenue, Suite 101, Toronto, ON M4G 3A9 |
| 32 | Fred Victor Employment & Training Services | 145 Front Street East, Lower Level Unit 2, Toronto, ON M5A 1E3 |
| 33 | Jane Alliance Neighbourhood Services (JANS) | 909 Jane Street, Suite 205, Toronto, ON M6N 4C6 |
| 34 | Jay's Employment Services | 589 Middlefield Road, Unit 11, Scarborough, ON M1V 4Y6 |
| 35 | JVS Toronto | 74 Tycos Drive, Toronto, ON M6B 1V9 |
| 36 | JVS Toronto | 1280 Finch Avenue West, Suite 607, Toronto, ON M3J 3K6 |
| 37 | JVS Toronto | 2868 Ellesmere Road, Scarborough, ON M1E 4B8 |
| 38 | JVS Toronto | 1911 Finch Avenue West, Unit 3, North York, ON M3N 2V2 |
| 39 | JVS Toronto | 184 Front Street East, Suite 203, Toronto, ON M5A 4N3 |
| 40 | Learning Disabilities Association of Toronto District (LDATD) | 2 Lansing Square, Suite 506, Toronto, ON M2J 4P8 |
| 41 | March of Dimes Canada | 99 Duncan Mill Road, Toronto, ON M3B 1Z2 |
| 42 | Margaret's (Housing & Community Support Services) | 21 Park Road, Toronto, ON M4W 2N1 |
| 43 | Newcomer Women's Services Toronto (NEW) | 355 Church Street, Toronto, ON M5P 2G7 |
| 44 | Newcomer Women's Services Toronto (NEW) | 245 Fairview Mall Drive, North York, ON M2J 4T1 |
| 45 | Oasis Addiction Recovery Supports & Employment Services | 921 Danforth Avenue, Toronto, ON M4J 1L8 |
| 46 | Operation Springboard | 3195 Sheppard Avenue East, Unit 1A, Toronto, ON M1T 3K1 |
| 47 | Polycultural | 3363 Bloor Street West, Etobicoke, ON M8X 1G2 |
| 48 | Polycultural | 3225 Eglinton Avenue East, Units 101 & 111, Scarborough, ON M1J 2H7 |
| 49 | Polycultural | 3660 Midland Avenue, Unit 500, Scarborough, ON M1V 0B8 |
| 50 | Progress Career Planning Institute (PCPI) | 1200 Markham Road, Suite 400, Scarborough, ON M1H 3C3 |
| 51 | PTP Adult Learning & Employment Programs | 5353 Dundas Street West, Suite 300, Etobicoke, ON M9B 6H8 |
| 52 | Riverdale Immigrant Women's Centre | 1326 Gerrard Street E, Toronto, ON M4L 1Z1 |
| 53 | RNC Employment Services | 4151 Sheppard Avenue East, Main Floor, Scarborough, ON M1S 1T4 |
| 54 | Skills for Change | 1345 St. Clair Avenue, 2nd Floor, Toronto, ON M6E 1C3 (source typo: "M6E 163") |
| 55 | Skills for Change | 65 Overlea Blvd, Suite 260, Toronto, ON M4H 1P1 |
| 56 | Street Haven Employment Services | 87 Pembroke Street, Toronto, ON M5A 2N9 |
| 57 | The Career Foundation (unnamed in extract) | 2150 Islington Avenue, Suite 210, Etobicoke, ON M9P 3V4 |
| 58 | The Career Foundation (unnamed in extract) | 2100 Lawrence Avenue W, Suite 103, York, ON M9N 3W3 |
| 59 | The Career Foundation (unnamed in extract) | 2437 Kingston Road, Suite 102, Scarborough, ON M1N 1V4 |
| 60 | The Career Foundation (unnamed in extract) | 700 Lawrence Avenue West, Suite 435, ON M6A 3B4 |
| 61 | The Career Foundation (unnamed in extract) | 21 St Clair Avenue East, Suite 1200, Toronto, ON M4T 1L9 |
| 62 | The Learning Enrichment Foundation (LEF) | 116 Industry Street, Suite 2028, Toronto, ON M6M 4L8 |
| 63 | The Neighbourhood Group Community Services | 1415 Bathurst Street, Toronto, ON M5R 3H8 |
| 64 | The Neighbourhood Group Community Services | 3036 Danforth Avenue, Toronto, ON M4C 1N2 |
| 65 | Times Change Women's Employment Service | 2 Carlton Street, Suite 701, Toronto, ON M5B 1J3 |
| 66 | TNO – The Neighbourhood Organization | 45 Overlea Blvd, Unit 200, Toronto, ON M4H 1C3 |
| 67 | Toronto Community Employment Services (TCES) | 1 Eglinton Ave East, Suite 703, Toronto, ON M4P 3A1 |
| 68 | TDSB Next-Steps Employment Centres | 3850 Sheppard Ave East, Scarborough, ON M1T 3L4 |
| 69 | TDSB Next-Steps Employment Centres | 3030 Don Mills Road, North York, ON M2J 3K3 |
| 70 | TDSB Next-Steps Employment Centres | 1000 Gerrard Street East, 2nd floor, Toronto, ON M4M 3G6 |
| 71 | TDSB Next-Steps Employment Centres | 3701 Chesswood Drive, Suite 100, North York, ON M3J 2P6 |
| 72 | Toronto Skills & Employment Connections | 1527 Warden Avenue, Toronto, ON M1R 4Z8 |
| 73 | Tropicana Community Services | 505 Consumers Road, Suite 102, North York, ON M2J 4V8 |
| 74 | University Settlement | 23 Grange Road, Toronto, ON M5T 1C3 |
| 75 | Ve'ahavta | 4100 Chesswood Drive, Unit 1, North York, ON M3J 2B9 |
| 76 | VPI | 3443 Finch Ave East, Suite 102, Scarborough, ON M1W 2S1 |
| 77 | VPI | 56 Aberfoyle Crescent, Suite 600, Etobicoke, ON M8X 2W4 |
| 78 | VPI | 970 Lawrence Avenue West, Suite 203, Toronto, ON M6A 3B6 |
| 79 | WoodGreen | 815 Danforth Avenue, Toronto, ON M4J 1L2 |
| 80 | WoodGreen | 1533 Victoria Park Avenue, Toronto, ON M1L 2T3 |
| 81 | WoodGreen | 219 Dufferin Street, Building 201, Suite 1C, Toronto, ON M6K 3J1 |
| 82 | WoodGreen | 2930 Lake Shore Boulevard West, Toronto, ON M8V 1J4 |
| 83 | Working Skills Centre | 55 Eglinton East, Toronto, ON M4P 1G8 |
| 84 | YMCA of Greater Toronto | 1530 Albion Road, Unit 83, Toronto, ON M9V 1B4 |
| 85 | YMCA of Greater Toronto | 4580 Dufferin Street, Suite 200, North York, ON M3H 5Y2 |
| 86 | YMCA of Greater Toronto | 5637 Finch Avenue East, Scarborough, ON M1B 5K9 |
| 87 | YMCA of Greater Toronto | 10 Milner Business Court, Scarborough, ON M1B 3C6 |
| 88 | Yonge Street Mission (YSM) Workforce Development | 270 Gerrard Street East, Toronto, ON M5A 2G4 |
| 89 | Yonge Street Mission (YSM) Workforce Development | 365 Spadina Avenue, Toronto, ON M5T 2G3 |
| 90 | York Construction Academy | 155 Champagne Drive, Unit 8a, North York, ON M3J 2C6 |
| 91 | Youth Employment Services (YES) | 555 Richmond Street West, Suite 711, Toronto, ON M5V 3B1 |
| 92 | Youth Employment Services (YES) | 1610 Bloor Street West, Toronto, ON M6P 1A7 |
| 93 | YWCA Toronto | 3090 Kingston Road, Suite 300, Scarborough, ON M1M 1P2 |
| 94 | YWCA Toronto | 2425 Eglinton Avenue East, Suite 303, Scarborough, ON M1K 5G8 |

*Caveats on the table:* (a) rows 57–61 appeared in the extraction as an unnamed "comprehensive employment services" provider — the eoworks provider-page sitemap contains `the-career-foundation`, and those five addresses match The Career Foundation's known Toronto sites, but **I did not confirm the name/address pairing on-page**; treat as medium confidence. (b) The r.jina.ai extraction merged a small number of non-Toronto entries into the Toronto reading (Canadian Career Academy = Carleton Place/Ottawa; CBI Health VocationLab = Peel; Vanier CSC = Ottawa; Thornhill Employment Hub = York) — I have excluded those from the table above. (c) Postal-code typos (`M6E 163`, `Ontairo`, `Spadaina`, `Cresent`) are in the source.

**Companion artifact:** WCG's provider-page index (90 URLs, all four catchments) is at `https://eoworks.ca/wp-sitemap-posts-s-provider-1.xml` — LOADED-OK. This is the most machine-readable handle on the roster and is worth re-pulling on refresh.

---

### 3. ODSP Employment Supports — status of the "old model" (task 2)

- **Name:** ODSP Employment Supports (ODSP-ES), MCCSS
- **What it is:** The separately contracted, outcome-funded employment program for people with disabilities, delivered by third-party providers under MCCSS ODSP-ES agreements — i.e. the "old model" the task asks about.
- **Verdict: I could NOT evidence that ODSP-ES is retired. The evidence points the other way, or at best to an unannounced/partial state.**
- **Evidence AGAINST "retired":**
  - `https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-employment-supports` — LOADED-OK. Full directive set still published (1.1 Introduction; 2.1 Program eligibility; 3.1 Client pathway; 4.1–4.5 eligible goods and services; 5.1–5.2 funding; 6.1–6.6 program management). **Published March 28, 2022; Last updated March 10, 2026.**
  - Directive 3.1 Client pathway (`.../31-client-pathway` — LOADED-OK, **last updated March 10, 2026**) still describes a *separate ODSP-ES provider market with client choice*, verbatim: **"Applicants are responsible for setting their employment goal and selecting a service provider who they believe will best suit their needs and disability, and help them to achieve their competitive employment goal."** and **"ODSP staff will provide the applicant with a list of service providers that includes information about the services they offer to help the applicant make their selection."** That is the legacy ODSP-ES mechanic, not IES intake through an SSM.
  - Directive 1.1 Introduction (`.../11-introduction` — LOADED-OK, last updated March 10, 2026) contains **no** transition, closure or IES language at all; its only outward pointer is the soft line *"If you are a person with a disability looking for a job or to develop new skills, contact Employment Ontario."*
- **Evidence FOR integration (structural, not a retirement statement):**
  - WCG Services (SSM), `https://wcgservices.com/our-programs/employment-ontario-service-system-manager/` — LOADED-OK: **"Integrated Employment Services combines employment services for social assistance clients with other government employment services under Employment Ontario."** ("Social assistance" = OW + ODSP.)
  - Employment Ontario Partners' Gateway (MLITSD), `https://eopg.labour.gov.on.ca/en/programs/integrated-employment-services/` — LOADED-OK: **"a new service delivery model will integrate social assistance employment services, as well as other government employment services into Employment Ontario"**. No dates, no catchment list, no explicit ODSP-ES wording on that page.
  - `https://www.ontario.ca/page/ontario-disability-support-program` — LOADED-OK, **last updated June 30, 2026**: *"If you are a person with a disability and interested in working, you can get help finding a job. Many supports are available to help remove disability-related barriers to employment."* … *"You may ask ODSP staff for more information about how to access employment-related supports in your community."* It points readers to **Employment Ontario** as the place that *"can help you get the training, skills, and experience you need to find and keep a job."* Notably it does **not** say ODSP-ES has ended.
- **Third-party currency signal (contradicts "retired"):** ACCES Employment still publishes a live ODSP-branded stream — `https://accesemployment.ca/programs/employment-services/ontario-disability-support-program-odsp` (LOADED-OK): *"We offer a comprehensive suite of Employment Ontario services that cater specifically to jobseekers on the Ontario Disability Support Program (ODSP)."* (Markham/Newmarket sites — York catchment, not Toronto; 416-921-1800.) JVS Toronto likewise still lists **"Specialized Employment Services (ODSP recipients)"** among its disability programs.
- **Best reading of the evidence (flagged as inference, not sourced):** in transformed catchments the *delivery* of employment help for ODSP recipients now runs through the SSM's IES network and the ODSP-branded streams surviving on agency sites are IES services aimed at ODSP recipients — but the MCCSS ODSP-ES *program and directives* remain formally in force province-wide as of 2026-03-10. **Confidence: medium-low. Do not write "ODSP-ES is retired" into Layer 1 without a ministry statement.** The missing document is an MCCSS/MLITSD transition notice or an EOPG bulletin; see "Could not resolve".

---

### 4. Accessible Employment Services (Spinal Cord Injury Ontario / SCIO)

- **Name:** Accessible Employment Services — a division of Spinal Cord Injury Ontario (SCIO). Listed on the WCG Toronto roster as "Accessible Employment Services".
- **What it is:** Employment Ontario service provider in the Toronto catchment, specialising in physical/mobility disability.
- **Who runs it:** Spinal Cord Injury Ontario; contracted by WCG Services as SSM.
- **Catchment (source's words):** *"Be a resident of Ontario"* (eligibility page). Toronto delivery site at 520 Sutherland Drive; eoworks lists it under TORONTO.
- **Disability hook (quoted eligibility prose):** From `accessiblework.ca/eligibility-and-services/`: applicants must **"Be at least 16 years old"**, **"Be a resident of Ontario"**, **"Eligible to work in Canada"**, and **"Identifies as someone with a disability"**, and be **"unemployed, underemployed, or seeking support to transition into more competitive or fulfilling employment."** SCIO's eoworks blurb: services *"designed to empower individuals with spinal cord injuries and mobility disabilities."*
- **Ages:** 16+.
- **Cost:** Free. Funder statement on accessiblework.ca: **"This Employment Ontario service is funded in part by the Government of Canada and the Government of Ontario"**.
- **How to apply:** `accessiblework.ca/get-started/` to schedule an outreach appointment; or SSM central intake 1-888-353-8140 / eoworks booking.
- **URLs:** `https://sciontario.org/` LOADED-OK · `https://sciontario.org/services/employment-services/` (referenced, not fetched) · `https://accessiblework.ca/` LOADED-OK · `https://accessiblework.ca/eligibility-and-services/` LOADED-OK · `https://eoworks.ca/about-us/service-provider/accessible-employment-services/` LOADED-OK
- **Contact:** 416-422-5644 / 1-877-422-1112 · info@sciontario.org · 520 Sutherland Drive, Toronto, ON M4G 3V9
- **Currency evidence (dated):** No explicit page date. Funder line and "over 40 years in operation" present; listed on the current (post-March-2025) WCG Toronto roster. **Weak on dating.**
- **Confidence:** **high** on the disability hook and eligibility (four explicit criteria, first-party); **medium** on currency (no dated page).
- **How you found it:** eoworks Toronto roster → eoworks provider page → sciontario.org → accessiblework.ca.

---

### 5. Community Living Toronto — Employment Services (developmental disability)

- **Name:** Community Living Toronto (CLTO) Employment Services / "CLTO Employment Supports Services Centres"
- **What it is:** Employment Ontario service provider, four Toronto sites; developmental-disability specialist.
- **Who runs it:** Community Living Toronto; contracted by WCG as SSM.
- **Catchment (source's words):** Toronto — four offices (Downtown/Annex, Scarborough, Etobicoke, North York).
- **Disability hook (quoted eligibility prose):** cltoronto.ca employment page: **"empowering people with disabilities to reach their full potential."** CLTO homepage describes Employment Services as **"Dedicated to supporting persons with disabilities."** eoworks blurb: **"CLTO Employment Supports Services Centres offer Employment Development and Job coaching services to help clients understand the labour market needs in order to obtain and retain employment."** *Note: this is mission prose, not a stated eligibility test — CLTO does not publish explicit eligibility criteria on the employment page.*
- **Ages:** Not stated on the employment page (CLTO's broader mandate is adults with an intellectual/developmental disability).
- **Cost:** Not stated (EO services are free).
- **How to apply:** Phone 416-750-0666 or email employmentservices@cltoronto.ca; office hours **Monday to Friday, 8:30 a.m. to 5:00 p.m. (excluding statutory holidays)**. Central IES route also available.
- **URLs:** `https://cltoronto.ca/` LOADED-OK · `https://cltoronto.ca/programs-and-services/employment-services/` LOADED-OK · `https://eoworks.ca/about-us/service-provider/community-living-toronto/` LOADED-OK
- **Contact:** 416-750-0666 (employment) · 416-968-0650 / 647-426-3220 (main) · employmentservices@cltoronto.ca · contactus@cltoronto.ca · sites: 20 Spadina Rd M5R 2S7 · 50 Fairfax Cres M1L 1X8 (eoworks lists M1L 1Z8 — discrepancy) · 65 The East Mall M8Z 5W3 · 1122 Finch Ave W Unit 16 M3J 3J5 (eoworks lists Unit 18 — discrepancy)
- **Currency evidence (dated):** Page carries the **"Employment Services through Employment Ontario"** designation and current staffed hours; appears on the current WCG Toronto roster. No explicit date.
- **Confidence:** **medium-high** — provider status and disability focus are certain; the *eligibility prose* is mission language rather than a criteria list, and two addresses disagree between sources.
- **How you found it:** eoworks roster → cltoronto.ca → employment services page.

---

### 6. Corbrook (developmental disability)

- **Name:** Corbrook
- **What it is:** Employment Ontario service provider, three Toronto sites; developmental-disability specialist.
- **Who runs it:** Corbrook (non-profit charity); contracted by WCG.
- **Catchment (source's words):** **"Toronto and York Region"**.
- **Disability hook (quoted eligibility prose):** eoworks provider page: **"Corbrook is a non-profit, charitable organization that provides support to adults and youth with developmental disabilities in Toronto and York Region."** … **"Through meaningful citizenship and inclusion, we help people achieve rewarding life experiences by building on their strengths, interests and desires."**
- **Ages:** "adults and youth" — no numeric bound published.
- **Cost:** Not stated (EO services free).
- **How to apply:** 416-245-5565 / info@corbrook.com, or SSM central intake. A separate employment portal exists at `employment.corbrook.com`.
- **URLs:** `https://corbrook.com/` LOADED-OK (Employment Ontario logo present; no eligibility criteria) · `https://employment.corbrook.com/` LOADED-OK **but content-thin** — history/mission/testimonials only, no eligibility, catchment, ages, cost, apply steps, or contact · `https://eoworks.ca/about-us/service-provider/corbrook/` LOADED-OK
- **Contact:** 416-245-5565 · info@corbrook.com · 300 Supertest Rd Unit 4, North York M3J 2M2 · 581 Trethewey Dr, North York M6M 4B8 · 931 Progress Ave Units 1–3, Scarborough M1G 3V5
- **Currency evidence (dated):** No date on any Corbrook page. Currency rests on presence in the current WCG roster + the Employment Ontario logo.
- **Confidence:** **medium** — disability hook is explicit and first-party; operational detail (ages, cost, intake) is unpublished and undated.
- **How you found it:** eoworks roster → eoworks provider page → corbrook.com.

---

### 7. Epilepsy Toronto — Epilepsy Employment Services

- **Name:** Epilepsy Toronto — Employment Services (incl. SeizeABILITY!, UPLIFT, PACES)
- **What it is:** Employment Ontario service provider specialising in epilepsy/seizure disorders. This is the clearest single source I found that explicitly ties a Toronto disability-specialist agency to WCG.
- **Who runs it:** Epilepsy Toronto; **funder identified on-page as Employment Ontario, administered by WCG Services.**
- **Catchment (source's words):** Toronto-based, Ontario residents.
- **Disability hook (quoted eligibility prose):** eligibility is **"People living with epilepsy and other seizure disorders"**, **"Ontario residents"**, with SeizeABILITY! restricted to **youth aged 16–30**. eoworks blurb: **"Promotes independence and quality of life for persons with epilepsy and their families with information, counseling & support."**
- **Ages:** General services adult; **SeizeABILITY! 16–30**.
- **Cost:** EO services free; **SeizeABILITY! is described as "an eight-week paid initiative"** (i.e. participants are paid).
- **How to apply:** **"please complete an intake form, and we will get back to you as soon as possible"** (intake form linked on the program page); or SSM central intake.
- **URLs:** `https://epilepsytoronto.org/` LOADED-OK · `https://epilepsytoronto.org/about-us/programs-and-services/epilepsy-employment-services/` LOADED-OK · `https://epilepsytoronto.org/employment-services/` **404** · `https://eoworks.ca/about-us/service-provider/epilepsy-toronto/` LOADED-OK
- **Contact:** (416) 964-9095 · info@epilepsytoronto.org · 1425 Bayview Avenue, Suite 101, Toronto, ON M4G 3A9. French service referral: **Collège Boréal at 416-365-1562**.
- **Currency evidence (dated):** Named live sub-programs (SeizeABILITY!, UPLIFT, PACES) and a working intake form; explicit WCG administration statement. No dated post captured. **Medium** currency evidence.
- **Confidence:** **high** on disability hook, ages, funder chain; **medium** on currency (no page date).
- **How you found it:** eoworks roster → eoworks provider page → epilepsytoronto.org → programs-and-services.

---

### 8. Learning Disabilities Association of Toronto District (LDATD) — EmployABILITY

- **Name:** LDATD — EmployABILITY program
- **What it is:** Employment Ontario service provider specialising in learning disabilities.
- **Who runs it:** LDATD (registered charity); contracted by WCG.
- **Catchment (source's words):** **"the amalgamated City of Toronto"**.
- **Disability hook (quoted eligibility prose):** eoworks blurb: LDATD is *"committed to creating a society in which people with LDs are able to achieve the full expression of their intellect and abilities"* and helps them *"contribute in the workplace to their fullest."* The **EmployABILITY** page's stated eligibility is broader and does **not** itself require a disability: **"Canadian Citizens. Permanent Residents. Refugees. Internationally educated professionals. Trades individuals. All legally entitled to work."** — and it notes the program supports **"recipients of Ontario Assistance."** *So: the disability hook here is organisational specialisation, not a stated eligibility gate. Worth flagging in Layer 1.*
- **Ages:** Not published.
- **Cost:** Not published (EO services free).
- **How to apply:** Employment Office 416.224.5150 / employment@ldatd.on.ca (email obfuscated on-page); or SSM central intake.
- **URLs:** `https://www.ldatd.on.ca/` LOADED-OK (Employment Ontario logo present) · `https://www.ldatd.on.ca/programs/adults/employability/` LOADED-OK · `https://eoworks.ca/about-us/service-provider/learning-disabilities-association-of-toronto-district/` LOADED-OK
- **Contact:** Employment Office **416.224.5150**, employment@ldatd.on.ca · Head Office **416.229.1680** · 2 Lansing Square, Suite 506, Toronto, ON M2J 4P8
- **Currency evidence (dated):** No date on either LDATD page. Currency rests on the current WCG roster + EO logo. **Weak.**
- **Confidence:** **medium** — specialisation certain, but published eligibility does not name disability, and nothing is dated.
- **How you found it:** eoworks roster → eoworks provider page → ldatd.on.ca.

---

### 9. JVS Toronto — Disability Employment & Inclusion programs

- **Name:** JVS Toronto — Disability Employment Services (incl. Specialized Employment Services, RiseAbility, ASD Job Readiness Project, Developing Work Connections, Community Choices for Success, Al Green Resource Centre)
- **What it is:** Employment Ontario service provider with six Toronto sites plus a **distinct disability-specialist program suite** — the deepest disability-stream depth of any provider on the Toronto roster.
- **Who runs it:** JVS Toronto; contracted by WCG (EO logo in footer).
- **Catchment (source's words):** **"Toronto and York Region"** (eoworks); "Ontario residents eligible to work in Canada".
- **Disability hook (quoted eligibility prose):** program eligibility stated as **"Identify as having a disability"** and **"Not in school and not working full-time"**. eoworks blurb: JVS serves *"individuals including newcomers to Canada, youth, people with disabilities, and others"*. JVS's own framing: **"Disability employment services support job seekers with disabilities through personalized coaching, skills training, and inclusive employment programs designed to help you succeed."**
- **Ages:** varies by stream — **ASD Job Readiness Project "age 18 to 30"**; **"Developing Work Connections" "18 and older"**; **"Community Choices for Success" "aged 18 to 29"**; RiseAbility = adults (1-year program, 2–5 days/week).
- **Cost:** **Free** ("All services described are free").
- **How to apply:** online registration forms per program, or 416-787-1151. **Al Green Resource Centre requires a DSO (Developmental Services Ontario) referral** — a hard gate worth carrying.
- **URLs:** `https://www.jvstoronto.org/` LOADED-OK · `https://www.jvstoronto.org/find-a-job/disability-employment-services/` LOADED-OK · `https://www.jvstoronto.org/riseability/` (referenced, not fetched) · `https://eoworks.ca/about-us/service-provider/jvs/` LOADED-OK
- **Contact:** 416-787-1151 · email on-site is Cloudflare-obfuscated (`/cdn-cgi/l/email-protection`) — **could not read the address**. Sites: 74 Tycos Dr M6B 1V9 · 1280 Finch Ave W Ste 607 M3J 3K6 · 2868 Ellesmere Rd M1E 4B8 · 1911 Finch Ave W Unit 3 M3N 2V2 · 184 Front St E Ste 203 M5A 4N3 (plus Bathurst-Finch, Jane-Finch named as locations).
- **Currency evidence (dated):** Named live streams with distinct age bands and an active DSO-referral gate; **retains an "ODSP recipients" stream ("Specialized Employment Services")**, which is itself evidence that ODSP-branded delivery persists post-IES. No page date captured.
- **Confidence:** **high** on the disability hook, ages, cost; **medium** on currency (undated).
- **How you found it:** eoworks roster → jvstoronto.org → disability-employment-services.

---

### 10. CCRW — Canadian Council on Rehabilitation and Work (cross-disability)

- **Name:** CCRW (Canadian Council on Rehabilitation and Work)
- **What it is:** Employment Ontario service provider; national cross-disability employment organisation with a Toronto office.
- **Who runs it:** CCRW (national not-for-profit); contracted by WCG.
- **Catchment (source's words):** eoworks lists CCRW under Toronto (and Ottawa/York/Peel).
- **Disability hook (quoted eligibility prose):** eoworks blurb: **"A national not-for-profit organization that exists to promote and support meaningful and equitable employment of persons with disabilities."** ccrw.org: **"CCRW helps job seekers with disabilities move toward meaningful work through personalized employment planning, one-on-one coaching, resume and cover letter support, disclosure and accommodation guidance, follow-up support, and more."** *Again mission prose — CCRW publishes no explicit eligibility criteria list I could reach.*
- **Ages:** Not published.
- **Cost:** Not published (EO services free).
- **How to apply:** toronto@ccrw.org / 416-260-3060 / 1-800-664-0925; or SSM central intake.
- **URLs:** `https://ccrw.org/` LOADED-OK · `https://ccrw.org/contact-us/` LOADED-OK · `https://ccrw.org/contact/` **timeout (60s)** · `https://ccrw.org/programs/` **404** · `https://eoworks.ca/about-us/service-provider/canadian-council-on-rehabilitation-and-work/` LOADED-OK
- **Contact:** 1867 Yonge Street, Suite 906, Toronto, ON M4S 1Y5 · 416-260-3060 · 1-800-664-0925 · toronto@ccrw.org · **Hours: Monday–Friday 8:30 AM – 4:30/5 PM, closed weekends and statutory holidays**
- **Currency evidence (dated):** Staffed office hours + a working Toronto-specific email; on the current WCG roster. No date. **Weak-medium.**
- **Confidence:** **medium-high** on identity/contact/disability focus; **low** on program-level eligibility and ages (not published where I could reach).
- **How you found it:** eoworks roster → eoworks provider page → ccrw.org → contact-us.

---

### 11. March of Dimes Canada (cross-disability)

- **Name:** March of Dimes Canada — Employment Services
- **What it is:** Employment Ontario service provider, Toronto site at 99 Duncan Mill Road; cross-disability.
- **Who runs it:** March of Dimes Canada; contracted by WCG.
- **Catchment (source's words):** eoworks lists MODC across **Toronto, Ottawa and the Eastern Collaborative, York, and Peel**.
- **Disability hook (quoted eligibility prose):** eoworks provider page: **"March of Dimes Canada offers a full range of Employment Services to help people with disabilities develop employment plans, prepare for work, overcome employment barriers and support them in their job search."**
- **Ages:** Not established.
- **Cost:** Not established (EO services free).
- **How to apply:** SSM central intake 1-888-353-8140 / ServiceCentre@eoworks.ca. **Agency-side intake not established** — see URL failures.
- **URLs:** `https://eoworks.ca/about-us/service-provider/march-of-dimes-canada/` LOADED-OK · `https://www.marchofdimes.ca/en-ca/programs/em/` — **loaded empty (JS-only / content did not render)** · `https://www.marchofdimes.ca/en-ca/programs/` — **loaded empty (JS-only)** · `https://www.marchofdimes.ca/en-ca/programs/employment/` — **404** · `https://r.jina.ai/https://www.marchofdimes.ca/en-ca/programs/employment-services/` — **404 (site's own 404 page)**
- **Contact:** 99 Duncan Mill Road, Toronto, ON M3B 1Z2 (from the WCG roster). Direct agency phone/email **not resolved**.
- **Currency evidence (dated):** Only presence on the current WCG roster. **Weak.**
- **Confidence:** **medium** on provider status + disability hook (both first-party via WCG); **low** on all operational detail — marchofdimes.ca is effectively JS-only for WebFetch and I had no search budget left to find the right path.
- **How you found it:** eoworks roster → eoworks provider page; three attempts at marchofdimes.ca failed.

---

### 12. Deaf Services Canada (Deaf / ASL)

- **Name:** Deaf Services Canada
- **What it is:** Employment Ontario service provider serving Deaf clients in ASL; sole Deaf-specialist provider on the Toronto roster.
- **Who runs it:** Deaf Services Canada; contracted by WCG (listed in Toronto, Peel and Ottawa catchments).
- **Catchment (source's words):** Listed by eoworks under Toronto (also Peel and Ottawa & Eastern Collaborative).
- **Disability hook (quoted eligibility prose):** eoworks provider page: **"Deaf Services Canada provides programs, services, education, and resources conducted in American Sign Language (ASL)"** serving **"Deaf seniors, adults, parents, youth, children, infants, and their families."** *No eligibility test published; the hook is the ASL service modality and Deaf-specific mandate.*
- **Ages:** Full lifespan per the blurb ("seniors, adults, parents, youth, children, infants").
- **Cost:** Not published (EO services free).
- **How to apply:** 416-463-1104 or SSM central intake.
- **URLs:** `https://deafservices.ca/` LOADED-OK (thin — names "Employment Support Services" but publishes no eligibility, catchment, ages, cost or intake steps) · `https://eoworks.ca/about-us/service-provider/deaf-services/` LOADED-OK
- **Contact:** 416-463-1104 · 60 St. Clair Ave. E, Suite 400, Toronto, ON M4T 1N5
- **Currency evidence (dated):** deafservices.ca is **actively hiring "Employment Support Specialists" in multiple locations including Toronto** — a live-operations signal, though undated in my capture.
- **Confidence:** **medium** — provider status and Deaf/ASL specialisation certain; eligibility/ages/cost/intake unpublished.
- **How you found it:** eoworks roster → eoworks provider page → deafservices.ca.

---

### 13. Oasis Addiction Recovery Supports & Employment Services (addiction/recovery)

- **Name:** Oasis Addiction Recovery Supports & Employment Services
- **What it is:** Employment Ontario service provider serving people in recovery from substance use — the closest thing on the roster to a mental-health/addiction specialist stream.
- **Who runs it:** Oasis (Toronto non-profit); contracted by WCG.
- **Catchment (source's words):** **"a Toronto based non-profit"**.
- **Disability hook (quoted eligibility prose):** **"Oasis Addiction Recovery Supports & Employment Services, a Toronto based non-profit offering ongoing no-cost employment programs for those recovering from substance abuse."** … **"We believe employment is an integral part of recovery as it serves individual's need for independence, raises self-esteem, and fosters social connection and sense of belonging."**
- **Ages:** Not published.
- **Cost:** **"no-cost"** (stated).
- **How to apply:** SSM central intake 1-888-353-8140 / ServiceCentre@eoworks.ca.
- **URLs:** `https://eoworks.ca/about-us/service-provider/oasis-addiction-recovery-society/` LOADED-OK. Own-site URL **not resolved** (no search budget).
- **Contact:** 921 Danforth Avenue, Toronto, ON M4J 1L8 (from WCG roster). Direct phone/email not resolved.
- **Currency evidence (dated):** Presence on the current WCG roster only. **Weak.**
- **Confidence:** **medium** on hook and cost; **low** on contact/ages/intake.
- **How you found it:** eoworks provider sitemap → provider page.

---

### 14. Operation Springboard (developmental disability + justice-involved)

- **Name:** Operation Springboard
- **What it is:** Employment Ontario service provider; runs parallel Developmental Services and Justice Services streams alongside Employment Services.
- **Who runs it:** Operation Springboard; contracted by WCG.
- **Catchment (source's words):** eoworks lists it under Toronto; site at 3195 Sheppard Ave E.
- **Disability hook (quoted eligibility prose):** eoworks provider page describes three service areas including **"Developmental Services for individuals with developmental disabilities"** and **"Employment Services to help overcome employment barriers"** — but the two are described as separate streams, so the *employment* stream's disability eligibility is **not** stated. Own site: employment services are **"One-on-one counseling, job coaching, and skill-building workshops to help individuals aged 15 and up find employment, training, and education opportunities."** — i.e. general population, ages 15+.
- **Ages:** **"aged 15 and up"** (employment services).
- **Cost:** Not published (EO services free).
- **How to apply:** +1 (416) 977-0089 / info@springboardservices.ca; or SSM central intake. Program page referenced: `springboardservices.ca/springboard-employment-services-es/`.
- **URLs:** `https://www.springboardservices.ca/` LOADED-OK · `https://eoworks.ca/about-us/service-provider/operation-springboard/` LOADED-OK
- **Contact:** +1 (416) 977-0089 · info@springboardservices.ca · 3195 Sheppard Avenue East, Unit 1A, Toronto, ON M1T 3K1
- **Currency evidence (dated):** Roster presence only. **Weak.**
- **Confidence:** **medium-low** as a *disability-specialist* employment provider — the disability specialisation sits in a sibling program, not the EO employment stream. Include with that caveat.
- **How you found it:** eoworks roster → springboardservices.ca → eoworks provider page.

---

### 15. Also on the Toronto roster with a plausible disability angle — NOT verified

- **CVE Inc.** (5000 Yonge St, Suite 1901, M2N 7E9) — historically a vocational-evaluation/rehab provider and an ODSP-ES contractor; listed in both Toronto and Ottawa. Provider page not fetched; **disability hook unverified**. Confidence: **low**.
- **Margaret's Housing and Community Support Services** (21 Park Rd, M4W 2N1) — mental-health support organisation. Provider page not fetched; **disability hook unverified**. Confidence: **low**.
- **Achēv, VPI, Agilec, The Career Foundation** — large generalist EO providers that historically also held ODSP-ES contracts. No disability-specific eligibility captured. Confidence: **low**.
- **The Neighbourhood Group Community Services**, **Fred Victor**, **Street Haven**, **Dixon Hall** — homelessness/mental-health-adjacent, general EO eligibility. Not verified as disability streams.

---

## COULD NOT RESOLVE

1. **A ministry statement that ODSP Employment Supports is retired.** Not found. The opposite-signalling evidence (directives last updated **2026-03-10**, separate provider-choice pathway intact, live agency ODSP streams) is documented above. Missing artifact = an MCCSS/MLITSD transition bulletin or an EOPG notice. **Do not encode "retired" without it.**
2. **The ontario.ca Employment Ontario "find an employment service provider" tool.** `https://www.ontario.ca/page/find-employment-ontario-service-provider` → **404**; `https://www.ontario.ca/page/employment-supports` → **404**; `https://www.ontario.ca/page/employment-services-transformation` → **404**; `https://www.ontario.ca/page/ontario-disability-support-program-odsp` → **404**. The province's locator appears to be `https://feat.findhelp.ca/` (surfaced in search, **never fetched** — search budget exhausted before I could).
3. **A machine-readable open dataset of current EO/IES providers.** `data.ontario.ca/en/dataset/employment-ontario-eo-service-providers` — LOADED-OK but states **"This data is not available right now. We are reviewing the data to determine if it can be made open to the public,"** last validated **November 17, 2016**. `data.ontario.ca/en/dataset/third-party-employment-service-providers` — LOADED-OK, XLSX, **last updated April 8, 2014**; pre-IES and useless for current state. **There is no current open dataset.**
4. **The "Disability" filter results on eoworks' location finder.** `https://eoworks.ca/jobseekers/locations/` is **JS-only** — the filter labels ("General, Disability, or French support") and a provider dropdown render, but per-site addresses/phones/tags come from a dynamic map. r.jina.ai returned a partial, unreliable disability set. **A browser pass on this one URL would yield the authoritative disability-tagged Toronto list** and is the single highest-value follow-up.
5. **March of Dimes Canada operational detail** — marchofdimes.ca is JS-only/404-prone under WebFetch (4 attempts, all failed).
6. **Corbrook operational detail** — `employment.corbrook.com` loaded but publishes no eligibility, ages, cost or intake.
7. **JVS Toronto email address** — Cloudflare-obfuscated (`/cdn-cgi/l/email-protection`), unreadable via WebFetch.
8. **City of Toronto council/staff reports on IES.** `https://www.toronto.ca/legdocs/mmis/2025/ec/bgrd/backgroundfile-260713.pdf` fetched as binary; I extracted page 1 locally (report **"Reducing Barriers to Youth Employment," dated November 28, 2025, to the Economic and Community Development Committee**) — it is a **youth-employment** report and contains no IES provider list. Deeper pages not extracted (no `pdftotext` on this machine; the zlib fallback only recovered page 1). A second Toronto file, `backgroundfile-287324.pdf` (Youth Employment Table Membership List, 2026), was surfaced in search and **not fetched**; search results indicated it names WCG Services and YMCA of Greater Toronto.
9. **Names for roster rows 57–61** (five addresses attributed to The Career Foundation by inference from the provider sitemap) — unconfirmed.
10. **Whether each Toronto site on the roster is currently open.** No provider-level currency evidence exists beyond roster presence for most entries. Only Epilepsy Toronto (WCG-administration statement + live sub-programs), JVS (named live streams + DSO gate), CLTO (staffed hours), CCRW (staffed hours) and Deaf Services Canada (active job postings) carry independent operating signals.

---

## HUNT LOG

**WebSearch (5 issued; 4 returned, then the session budget was exhausted at 200/200 — every subsequent search was refused):**
1. `WCG Services Service System Manager Toronto Ontario Integrated Employment Services subcontracted providers` → wcgservices.com Toronto IES page, SSM page, history, torontoservicedirectory. Confirmed SSM role + 1 March 2025 launch. **No provider list.**
2. `ODSP Employment Supports transition Integrated Employment Services Ontario providers retired` → First Work PDF, ontario.ca ODSP-ES directives, open.canada.ca ODSP-ES management system, eoworks.ca/about-us/service-providers/, ACCES ODSP page. **No retirement statement.**
3. `"Employment Ontario" Toronto service providers list WCG 2025 "Integrated Employment Services" site:toronto.ca` → toronto.ca youth-employment PDFs (260713, 287324) + noise. **Weak.**
4. `wcgservices.com Toronto "service providers" Employment Ontario directory list find a provider Ontario` → eoworks.ca/about-us/service-providers/ and eoworks.ca/jobseekers/locations/. **This is the search that found the list.**
5. `data.ontario.ca dataset "Employment Ontario" service providers locations Ontario` → the two data.ontario.ca datasets (both stale/withheld).
6. `"ODSP Employment Supports" "Integrated Employment Services" transitioned 2025 "no longer" Ontario ministry` → **REFUSED: web search budget exhausted (200/200).** All later gaps were pursued by URL guessing, which is why the 404 count below is high.

**WebFetch — LOADED-OK (useful):** wcgservices.com Toronto IES · wcgservices.com SSM · eoworks.ca root · eoworks about-us · eoworks service-providers (direct + via r.jina.ai) · eoworks wp-sitemap.xml · eoworks wp-sitemap-posts-s-provider-1.xml (90 provider URLs) · eoworks wp-json/wp/v2/types · eoworks provider pages: accessible-employment-services, canadian-council-on-rehabilitation-and-work, community-living-toronto, deaf-services, epilepsy-toronto, march-of-dimes-canada, corbrook, learning-disabilities-association-of-toronto-district, operation-springboard, oasis-addiction-recovery-society, jvs · ontario.ca ODSP-ES directive index · ODSP-ES 1.1 Introduction · ODSP-ES 3.1 Client pathway (fetched twice, second time for exact quotes) · ontario.ca/page/ontario-disability-support-program · ontario.ca/page/employment-ontario · eopg.labour.gov.on.ca root · eopg IES page · data.ontario.ca EO service providers · data.ontario.ca third-party ES providers · accesemployment.ca ODSP page · ccrw.org · ccrw.org/contact-us · cltoronto.ca · cltoronto.ca employment-services · ldatd.on.ca · ldatd employability · corbrook.com · employment.corbrook.com · sciontario.org · accessiblework.ca · accessiblework.ca/eligibility-and-services · jvstoronto.org · jvstoronto disability-employment-services · epilepsytoronto.org · epilepsytoronto employment-services program page · springboardservices.ca · deafservices.ca

**WebFetch — BLOCKED / FAILED (exact URLs):**
- `https://www.ontario.ca/page/find-employment-ontario-service-provider` — **404**
- `https://www.ontario.ca/page/employment-supports` — **404**
- `https://www.ontario.ca/page/employment-services-transformation` — **404**
- `https://www.ontario.ca/page/ontario-disability-support-program-odsp` — **404**
- `https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-employment-supports/21-program-eligibility` — **404** (section listed in the index but the slug did not resolve)
- `https://epilepsytoronto.org/employment-services/` — **404**
- `https://ccrw.org/programs/` — **404**
- `https://ccrw.org/contact/` — **timeout (60s)**; `/contact-us/` worked
- `https://www.marchofdimes.ca/en-ca/programs/employment/` — **404**
- `https://r.jina.ai/https://www.marchofdimes.ca/en-ca/programs/employment-services/` — **404** (site's own 404 page)
- `https://www.marchofdimes.ca/en-ca/programs/em/` — **loaded empty (JS-only)**
- `https://www.marchofdimes.ca/en-ca/programs/` — **loaded empty (JS-only)**
- `https://eoworks.ca/jobseekers/locations/` — **JS-only** (direct fetch and r.jina.ai both returned only the dropdown + filter labels, no per-site addresses/phones/disability tags)
- `https://www.toronto.ca/legdocs/mmis/2025/ec/bgrd/backgroundfile-260713.pdf` — fetched as **binary PDF**, not parsed by the fetch tool; saved locally and page 1 recovered via a local zlib/Python fallback (`pdftotext` is not installed on this machine)

**Local tool use:** 1 Bash call to extract the Toronto PDF (page 1 only), 1 Bash call to create the output directory.

**Approximate tool-call count: ~69** (1 ToolSearch · 5 WebSearch, 1 refused · ~60 WebFetch · 2 Bash · 1 Write).

**No sub-agents were spawned. No browser tools were used. "Ontario" was appended to every web search.**
