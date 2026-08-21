# P3A — Blocked-host crack: candidates

Agent: `_subagent_p3a_blocked_hosts` (Opus, claude-opus-5), sub-agent of `14_pass3_named_gaps`.
Date 2026-08-21. Sub-agents spawned: NONE (forbidden by task).
Scope: seven Ottawa hosts that blocked a previous pass. All candidates below are NEW —
de-duplicated against `data/local_resources.csv`, `data/programs.csv`,
`notes/w1_pool/ottawa/ottawa_pool.csv` and `notes/w1_pool/ottawa/findings/*.md`.

> **HEADLINE CORRECTION.** Pool rows **O250 (Somerset West CHC)** and **O251 (Centretown CHC)**
> are both recorded as `absence` / confidence **high**, rationale *"no disability-specific program
> found on this org's own listed program pages … THE METHOD: fetched directly (200), pages
> reviewed this pass."* **Both sides quoted:**
> - What we carry (O250/O251): "none stated — no disability-specific program found on this org's
>   own listed program pages".
> - What the source says: both sites are Wix, and their program catalogues live in a **dynamic
>   collection that does not render into the HTML the earlier pass fetched**. The catalogue is
>   published at `/sitemap.xml` → `dynamic-programs_p_<guid>_0_5000-sitemap.xml`:
>   **SWCHC has 64 program pages, Centretown CHC has 48.** I fetched and read all 112.
>   SWCHC's own page for its Complex Respiratory Care Program says it serves *"medically stable
>   clients with tracheostomy or ventilator-assisted individuals and their families"*.
> The earlier "200" was the measured **nav-only partial render** — the page returned, the
> catalogue did not. The two absences should be **downgraded**; specific finds follow.

---

## Candidates

### Complex Respiratory Care Program (Somerset West CHC)
- **What it is:** A community-based respiratory-therapy outreach program that supports people living at home on a ventilator or with a tracheostomy, plus their families.
- **Who runs it:** Somerset West Community Health Centre (charity / CHC; provincially funded, delivered locally)
- **Which municipality:** City of Ottawa (single-tier)
- **Catchment:** in the source's words — "Service Area: SWCHC Service Area, Champlain Region Area"; and "The cost of the service is covered for clients with a valid Ontario Health Insurance Plan (OHIP) card living within the Champlain LHIN." **Serves well beyond the CHC's own downtown catchment.**
- **Disability hook (quoted):** "provides in-home assessment, trach tube changes, training, and education to medically stable clients with **tracheostomy or ventilator-assisted individuals and their families**". Eligibility list includes "Invasively/Non-invasively ventilated at home or community living", "Tracheostomy tube and routine trach tube changes", "Use of Cough Assist device".
- **Ages:** "Adult population" (as published). In-scope for 18–65.
- **Cost / value:** free — "The cost of the service is covered for clients with a valid Ontario Health Insurance Plan (OHIP) card living within the Champlain LHIN."
- **How to apply:** downloadable referral form linked from the page ("You can download the Complex Respiratory Care Program referral form HERE!"); phone 613-288-0163.
- **URLs:** parent `https://www.swchc.on.ca/` LOADED-OK (200, 211,607 b, **`www` only** — apex is a cert mismatch and 404s); child `https://www.swchc.on.ca/programs/complex-respiratory-care-program` LOADED-OK (200, 61,210 b, prose read and quoted above). Catalogue `https://www.swchc.on.ca/dynamic-programs_p_7106f1f4_66eb_4fad_8707_fc5d49184f35_0_5000-sitemap.xml` LOADED-OK (64 entries).
- **Contact:** 613-288-0163; 2249 Carling Ave, Suite 200, Ottawa — from the program page itself.
- **Currency evidence:** page carries `Status: Active` and `Schedule: Monday - Friday 8:30 a.m. to 4:30 p.m.`; the site's programs sitemap `lastmod` is **2026-07-24**.
- **Confidence:** HIGH — first-party page, explicit population, explicit catchment, explicit route, status field.
- **Modality + provenance:** blocked-host crack. Wix `sitemap.xml` → `dynamic-programs` collection sitemap; no WebSearch used.
- **Already carried?** NO. `grep -ic "Complex Respiratory"` = 0 in both `data/local_resources.csv` and `data/programs.csv`; 0 in `ottawa_pool.csv`; 0 in `findings/*.md`.

### Ottawa Community Lung Health Program (OCLHP) — incl. community pulmonary rehab
- **What it is:** Assessment, spirometry, education, action plan and an 8-week community pulmonary-rehabilitation program for people living with COPD.
- **Who runs it:** Somerset West Community Health Centre (charity / CHC)
- **Which municipality:** City of Ottawa
- **Catchment:** "Service Area: Greater Ottawa Region, Ottawa-wide, SWCHC Service Area"; and on the sister page — "This program is available for any client living with COPD in the Champlain Region."
- **Disability hook (quoted):** "For who: **People with COPD**" … "designed for people with COPD to decrease symptoms and **improve their ability to function in daily life**". A named chronic respiratory condition with a function-restoration stream, not a generic clinic.
- **Ages:** not stated (adult framing).
- **Cost:** not stated on the page; referral-based within Champlain.
- **How to apply:** "We accept referrals from any primary care provider or specialist."; 613-288-0163.
- **URLs:** `https://www.swchc.on.ca/programs/ottawa-community-lung-health-program` LOADED-OK; `https://www.swchc.on.ca/programs/lung-health` LOADED-OK (the umbrella page; adds asthma + "those with complex respiratory care needs" + smoking cessation).
- **Contact:** 613-288-0163; 2249 Carling Ave, Suite 200.
- **Currency evidence:** `Status: Active`, `Schedule: Monday to Friday, 8:30 a.m. - 4:30 p.m.`; catalogue `lastmod` 2026-07-24.
- **Confidence:** MEDIUM-HIGH — clearly running; disability framing is chronic-condition rather than "disability", so a verifier should apply the disability-relevance rule.
- **Modality + provenance:** as above.
- **Already carried?** NO. `grep -ic "Lung Health"` = 0 across `data/`, pool and findings.

### Champlain Diabetes Chiropody Program (Centretown CHC as a delivery site)
- **What it is:** Chiropody (foot and ankle) assessment and treatment for adults with diabetes and open foot wounds — i.e. limb-preservation care.
- **Who runs it:** Centretown Community Health Centre, as one site of a Champlain-region program delivered with an external partner (`www.diabetesottawa.ca/foot-care`).
- **Which municipality:** City of Ottawa, plus surrounding Champlain municipalities.
- **Catchment (quoted):** "Our services are available in **many sites across the Champlain region**." Page title itself reads "/ Ottawa and Surrounding Areas".
- **Disability hook (quoted):** "We offer services to **people 18 years and older with diabetes and open foot wounds**."
- **Ages:** 18+ (in-scope to 65).
- **Cost:** not stated on the page.
- **How to apply:** "You will need a referral from a healthcare provider." Phone 613-783-7760 or toll-free 1-888-220-8010.
- **URLs:** `https://www.centretownchc.org/programs/champlain-diabetes-chiropody-program-%2F-ottawa-and-surrounding-areas` LOADED-OK; partner `www.diabetesottawa.ca/foot-care` NOT YET LOADED (out of my host list — flagged for the verifier).
- **Contact:** 1-888-220-8010 / 613-783-7760, from the program page.
- **Currency evidence:** `Status: Open`; the Centretown programs sitemap `lastmod` is **2026-08-18** (three days before this pass).
- **Confidence:** MEDIUM — first-party page and explicit eligibility; the operating partner still needs its own check.
- **Modality + provenance:** blocked-host crack, Wix dynamic-programs sitemap.
- **Already carried?** NO. `grep -ic "Chiropody"` = 0 in `data/`; not in `ottawa_pool.csv`. (The string appears only inside `_subagent_p2_registers_institutions*.md` prose, not as a candidate.)

### SWCHC Headstart Programs — Nanny Goat Hill Nursery School & Queensway Preschool (speech-and-language assessment stream)
- **What it is:** Two licensed full-day preschools run by the CHC whose published program content includes **speech and language assessments** and parenting support.
- **Who runs it:** Somerset West Community Health Centre (charity / CHC)
- **Which municipality:** City of Ottawa
- **Catchment:** "Service Area: Ottawa-wide, SWCHC Service Area"
- **Disability hook (quoted):** "Programs include enriched early childhood education, parenting support, and **speech and language assessments**." — i.e. an embedded developmental-screening stream inside a child-care setting. **Per the task rule, the child care itself is NOT the candidate; this assessment stream is.**
- **Ages:** "Children aged 15 months to 5 years"
- **Cost:** not stated; "Free transportation is available within our service area!"
- **How to apply:** Call 613-235-7561.
- **URLs:** `https://www.swchc.on.ca/programs/headstart-programs` LOADED-OK.
- **Contact:** 613-235-7561; Nanny Goat Hill Nursery School, 755 Somerset St. W; Queensway Preschool, 429 Parkdale Ave.
- **Currency evidence:** `Status: Active` with current daily hours listed per site.
- **Confidence:** MEDIUM-LOW — the hook is one clause and does not state a disability eligibility; a verifier should confirm whether the assessments are an in-house stream or a First Words referral point before shipping.
- **Modality + provenance:** blocked-host crack.
- **Already carried?** NO. `grep -ic "Nanny Goat"` / `"Queensway Preschool"` = 0 everywhere.

### Centretown CHC — Preventative Care Services
- **What it is:** Free one-to-one chronic-disease-prevention coaching, risk screening and system navigation for adults, with people with disabilities named in the served population.
- **Who runs it:** Centretown Community Health Centre (charity / CHC)
- **Which municipality:** City of Ottawa
- **Catchment:** location 420 Cooper St; catchment not stated in geographic terms on the page (a gap the verifier must close).
- **Disability hook (quoted):** "Who we serve: Adults 18+ from equity-deserving communities, including people without a family doctor, newcomers and refugees, Black, Indigenous and racialized communities, 2SLGBTQIA+ community members, people facing mental health or substance use challenges, street-involved people, **people with disabilities**, and low-income residents."
- **Ages:** "Adults 18+"
- **Cost:** "Free, one-on-one support"
- **How to apply:** (343) 451-6656 / RLherisse@centretownchc.org
- **URLs:** `https://www.centretownchc.org/programs/preventative-care-services` LOADED-OK.
- **Contact:** as above, from the program page.
- **Currency evidence:** `Status: Open`; programs sitemap `lastmod` 2026-08-18.
- **Confidence:** LOW-MEDIUM — disability is named but as one of ten equity groups, so the hook is an inclusion statement rather than an eligibility filter. Flagged, not asserted.
- **Modality + provenance:** blocked-host crack.
- **Already carried?** NO — 0 hits everywhere.

### Grandir ensemble — Centre pour l'enfant et la famille ON y va (francophone EarlyON, Ottawa)
- **What it is:** The francophone EarlyON Child and Family Centre network run by Les services à l'enfance Grandir ensemble, at named school sites across Ottawa.
- **Who runs it:** Les services à l'enfance Grandir ensemble (francophone charity; EarlyON is provincially funded, municipally managed by the City of Ottawa)
- **Which municipality:** City of Ottawa
- **Catchment:** francophone families in Ottawa; the operator publishes a **per-ward** location set (`nos_emplacements`, 42 records covering Quartiers 1–23 plus named centres).
- **Disability hook:** **NOT ESTABLISHED on the operator's own pages.** Its `ressources` collection carries First Words / Premiers Mots referral content (below) but I found no special-needs-resourcing or inclusion-support stream in its own eligibility prose. **Recorded as a LEAD, not a find.**
- **Ages:** birth to 12 (child care); ON y va birth–6.
- **URLs:** `https://grandirensemble.ca/` LOADED-OK **only with a cookie jar**; `https://grandirensemble.ca/services-a-la-petite-enfance-et-a-la-famille/centre-on-y-va-grandir-ensemble/` (in `wp/v2/pages`, `modified` 2026-08-04); `https://grandirensemble.ca/wp-json/` LOADED-OK.
- **Currency evidence:** WordPress `modified` dates — home page 2026-08-07, ON y va page 2026-08-04, "Système pancanadien d'apprentissage et de garde des jeunes enfants" 2026-08-04.
- **Confidence:** LEAD only — real, live, francophone, Ottawa-wide, but **no disability eligibility prose found**. Do not ship as a disability row without one.
- **Already carried?** NO in `data/`; "Grandir" appears in four findings files from pass 2 but not in `ottawa_pool.csv`.

### Premiers Mots / First Words — francophone service description (CORROBORATION of pool O139, not a new candidate)
- Grandir ensemble's resource page quotes the program directly: "Premiers Mots offre des services d'orthophonie (parole et langage) **gratuits** aux enfants des familles **d'Ottawa et du Comté de Renfrew, de la naissance jusqu'à l'entrée à la maternelle**." Screening tool: "Bilan de la communication", `www.premiersmots.ca`.
- **Already carried?** YES — `ottawa_pool.csv` row **O139** "First Words — Ottawa & Renfrew County Preschool Speech and Language Program". Logged here as independent French-language corroboration of catchment + cost + the online screener route, and as a French-language URL (`premiersmots.ca`) the verifier may want alongside `firstwords.ca`.
- URL: `https://grandirensemble.ca/ressources/les-services-de-premiers-mots-pour-aider-le-developpement-de-la-communication-de-votre-enfant/` LOADED-OK (`modified` 2023-09-20).


### HAE Canada (Hereditary Angioedema Canada / AOH Canada)
- **What it is:** The national patient organisation for hereditary angioedema — a rare genetic disorder — headquartered in Ottawa, running a child & youth program, a learning hub, treatment-access advocacy and a specialist/treatment-guideline directory.
- **Who runs it:** HAE Canada (registered charity / national patient org, **Ottawa-based**)
- **Which municipality:** City of Ottawa (head office). Service scope is national.
- **Catchment:** national; the Ottawa relevance is that this is the **only Ottawa-headquartered organisation on the CORD affiliate-member list** (I probed all 65 affiliate URLs — see hunt record).
- **Disability hook:** rare chronic disorder with recurring, potentially life-threatening swelling attacks; the site publishes "HAE and Children", "Work & School Life", "Living with HAE", "Child & Youth Program", and a "Treatment Guidelines & HAE Specialists in Canada" directory.
- **Ages:** all ages; explicit child & youth stream.
- **Cost:** membership/joining is the route; no fee stated on the pages read.
- **How to apply:** "Join Us" / "Child & Youth Program" menu items; info@haecanada.org; 613.761.8008.
- **URLs:** `https://haecanada.org/` LOADED-OK (200, 174,713 b, WordPress/Avada, `wp/v2/types` = 200 with `avada_portfolio` + `avada_faq` custom types). `https://haecanada.org/contact-us/` **404** — but the footer of the 404 page carries the full address, so this is a moved URL, not a dead org (per the relaunch rule).
- **Contact:** HAE Canada, 1144 – 343 Preston St., Ottawa, ON K1S 1N4; 613.761.8008; info@haecanada.org — read off the site footer.
- **Currency evidence:** home page `admin 2026-08-18T14:52:44-06:00` timestamp in the DOM; a live campaign banner — "People with HAE with normal C1 still cannot access icatibant"; and a dated upcoming event, the **HAEi Regional Conference Americas, 23–25 October [2026], in Ottawa, Ontario**.
- **Confidence:** HIGH for existence/contact/currency; **MEDIUM for in-scope-ness** — it is a national advocacy + peer body based in Ottawa rather than an Ottawa local service. Flag as a national body with an Ottawa address, and pair it with the treatment centres below, which are the actual local service.
- **Modality + provenance:** the CORD affiliate-member list (host 7), cracked with `r.jina.ai`, then all 65 affiliate URLs probed for Ottawa postal/area-code markers.
- **Already carried?** NO — `grep -i "HAE Canada" / "haecanada" / "angioedema"` = 0 in `data/local_resources.csv`, `data/programs.csv` and `ottawa_pool.csv`.

### Ottawa Regional Adult Bleeding Disorders Program (The Ottawa Hospital) AND the CHEO MDU Hematology Clinic
- **What it is:** The two comprehensive-care inherited-bleeding-disorder treatment centres for the Ottawa region — one adult, one paediatric — each with a named clinic director, nurse coordinator, physiotherapist and (at CHEO) social workers. This is the multidisciplinary team a haemophilia/VWD family actually gets routed to.
- **Who runs it:** The Ottawa Hospital (adult) and CHEO (paediatric); catalogued by **Bleeding Disorders Canada** (formerly the Canadian Hemophilia Society), a CORD affiliate member.
- **Which municipality:** City of Ottawa.
- **Catchment (in the source's words):** the adult clinic is named "**Ottawa Regional** Adult Bleeding Disorders Program" — regional, not hospital-local. The directory's neighbouring entry is "South Eastern Ontario Regional Inherited Bleeding Disorders Program" at Kingston General, which establishes the regional split.
- **Disability hook:** inherited bleeding disorders (haemophilia and related) — a lifelong condition with joint damage and mobility consequences; note **both centres staff a physiotherapist**, and the paediatric one staffs two social workers, i.e. a comprehensive-care rather than purely haematological model.
- **Ages:** CHEO paediatric; The Ottawa Hospital adult. Covers the whole 0–65 window between them.
- **Cost:** hospital-based, OHIP.
- **How to apply:** physician referral to the named clinic (contacts below).
- **URLs:** `https://www.bleedingdisorderscanada.ca/` LOADED-OK (200, 1,547,509 b). The centre directory is **inside collapsed modal panels in that page's HTML** — it does not appear on screen until a centre is clicked, which is exactly the collapsed-accordion pattern. Quoted text below was read out of the served HTML.
- **Contact (as published):**
  - **CHEO — MDU Hematology Clinic**, 401 Smyth Road, 2nd Floor, Ottawa, ON K1H 8L1. Clinic directors Dr. Robert Klaassen, Dr. Ali Amid. Nurse coordinator Heather Perkins, Tel 613-737-7600 ext. 2368, Fax 613-738-4846. Physiotherapist Brenda Elliott, ext. 2859. Social workers Camelia Lariccia, Krisann Dennis, ext. 2364.
  - **The Ottawa Hospital — Ottawa Regional Adult Bleeding Disorders Program**, General Campus, 501 Smyth Road, Box 248, Ottawa, ON K1H 8L6. Clinic director Dr. Alan Tinmouth. Nurse coordinator Vanessa Bourck, Tel 613-737-8252, Fax 613-737-8157. Physiotherapy at the Riverside Campus, 1967 Riverside Drive, Box 28, Ottawa, ON K1H 7W9, Tel 613-738-8208.
- **Currency evidence:** named individual staff with direct extensions is a maintained-directory signal; **but a national charity's centre directory is a REGISTRY — strong for existence and catchment, WEAK for currency.** A verifier must confirm the named coordinators against a TOH/CHEO first-party page before shipping.
- **Confidence:** MEDIUM-HIGH on existence/catchment; **LOW on currency** until first-party-confirmed.
- **Modality + provenance:** CORD affiliate-member list → Bleeding Disorders Canada → collapsed centre-directory modals in the served HTML.
- **Already carried?** NO — `grep -i "Bleeding Disorders" / "Hemophilia" / "Tinmouth" / "MDU Hematology"` = 0 in `data/` and in `ottawa_pool.csv`.

### NROCRC — Systems Navigation & Intake (ODSP application assistance)
- **What it is:** Free, no-referral help applying for and navigating ODSP (and Ontario Works, housing, employment, healthcare, legal aid) at a community resource centre.
- **Who runs it:** Nepean, Rideau and Osgoode Community Resource Centre (charity; Registered Charity No. 121396428 RR0002)
- **Which municipality:** City of Ottawa — the Nepean/Rideau/Osgoode side.
- **Catchment (quoted):** "Residents of **Wards 3, 5, 8, 9, 20, and 21** are welcome." Elsewhere: "Barrhaven West, Rideau-Jock, Osgoode, and surrounding wards"; "NROCRC serves more than 200,000 residents across Ottawa's largest and most geographically diverse Community Resource Centre catchment area."
- **Disability hook (quoted):** "Our team can help you access Ontario Works, **ODSP**, housing supports, employment programs, healthcare, and legal aid connections — at no cost, no referral needed." Income-based with an explicit ODSP hook, which the project's inclusion rule admits.
- **Ages:** adults (the org also runs children's 0–12 and youth 13–24 streams).
- **Cost:** "All services are free and confidential. No referral is required."
- **How to apply:** call 613-596-5626 or info@nrocrc.org; walk-ins accepted.
- **URLs:** `https://nrocrc.org/` and `https://nrocrc.org/adult/` — **403 to every curl variant (Cloudflare JS challenge); LOADED-OK via `https://r.jina.ai/https://nrocrc.org/adult/`.**
- **Contact:** 613-596-5626, info@nrocrc.org, 1547 Merivale Road, Unit 240 (Emerald Plaza), Nepean, ON K2G 4V3. Hours Mon–Wed & Fri 9am–4:30pm, Thu 9am–8pm.
- **Currency evidence:** the whole site was **relaunched** — `wp/v2/pages` gives `modified` 2026-07-31 for `/adult/` and 2026-08-18 for the newest pages; a dated event calendar is live (e.g. "Adult 55+ Group … 2026-08-25").
- **Confidence:** MEDIUM — real, current, free, catchment stated by ward; the hook is benefit-application help rather than a disability-specific program.
- **Modality + provenance:** blocked-host crack via `r.jina.ai`.
- **Already carried?** NO — `grep -i NROCRC` = 0 in `data/` and 0 in `ottawa_pool.csv` (it appears only in pass-2 hunt prose as a blocked host).

### NROCRC — Wrap Around Support Initiative (WASI)
- **What it is:** Coordinated, multi-need case support for residents "facing complex, overlapping challenges", pulling housing, mental health, income and social connection into one plan.
- **Who runs it:** NROCRC (charity)
- **Which municipality:** City of Ottawa (Nepean/Rideau/Osgoode wards, as above)
- **Catchment:** same NROCRC catchment.
- **Disability hook:** **NOT STATED.** The page names "housing, mental health, financial supports, and social connection" and "residents who may be falling through the cracks of the traditional service system" — no disability eligibility prose. **Recorded as a LEAD**, because coordinated case support is the shape of service a disabled client is routed into, but the source does not say so.
- **Cost / route:** "No referral is required." Call 613-596-5626.
- **URLs:** `https://nrocrc.org/wrap-around-support/` LOADED-OK via `r.jina.ai` (1,771 b of real prose).
- **Currency evidence:** `modified` 2026-07-31 (post-relaunch).
- **Confidence:** LEAD — do not ship without a disability eligibility statement.
- **Already carried?** NO.

---

## Verified absences (each with grain + method + date)

**A1 — Global Child Care Services (gccs.ca) publishes NO special-needs / inclusion-support / developmental-screening stream.**
- GRAIN: this one operator's own complete published page set — not "EarlyON in Ottawa", not "child care in Ottawa".
- METHOD: full own-site enumeration. Wix `https://www.gccs.ca/sitemap.xml` → `pages-sitemap.xml` = **39 pages, read in full** (English + French trees, 7 named centres, home child care, EarlyON drop-ins, accessibility policy). Not a keyword search. Date 2026-08-21.
- WHAT IS THERE: EarlyON Drop-Ins at Blackburn Hamlet, Leitrim/Findlay Creek, Manotick and others, with a dated Sept 8 – Dec 10 2026 schedule; and a CHEO fundraising history (nine campaigns, $70,768 to the CHEO Foundation since 2015, funding eye-gaze technology, bone-conduction hearing aids and a cough-assist machine). **That is donation, not service delivery.**
- CAVEAT: this is an absence on the operator's OWN SURFACE. It does not settle whether a City-funded inclusion resource consultant serves these sites — the City's own EarlyON/child-care inclusion route is a separate grain and was not in my scope.

**A2 — Centrepointe Childcare Services publishes NO special-needs / inclusion-support stream.**
- GRAIN: this one operator's complete page set.
- METHOD: WordPress REST. **`wp/v2/types` FIRST** (types = `post`, `page`, `avada_portfolio`, `avada_faq` — no custom content type hiding services), then `wp/v2/pages?per_page=100` with `x-wp-total: 54`, **all 54 page bodies scanned and the hits read**. Every `disabilit` hit was AODA boilerplate in board-recruitment and careers postings, plus one accessibility line on `/contact-us/`. Date 2026-08-21.
- WHAT IS THERE: EarlyON centre (0–6, City-funded), a 600-item Toy Library coded by **area of development** (action/baby/construction/games/imaginative/manipulative-fine-motor/puzzles) with free membership, a co-operative nursery school, home-based child care for 350+ children with 80 providers, and free workshops on "parenting, early childhood development, attachment, infant mental health, pre & postnatal services". The workshops page says "All workshops are **inclusive** and FREE" — a general-welcome statement, not a disability stream.
- NOTE FOR THE VERIFIER: the developmentally-coded Toy Library is the closest thing to a disability-relevant affordance here and may be worth a row on its own merits; it is free, by appointment, 0–5.

**A3 — The CORD affiliate-member list contains exactly ONE Ottawa-headquartered organisation.**
- GRAIN: the 65 distinct affiliate URLs on `https://www.raredisorders.ca/membership/affiliate-member-list` as published on 2026-08-21. NOT "rare-disease organisations in Ottawa" — only this list.
- METHOD: list recovered via `r.jina.ai` (66 logo links incl. CORD's own; 65 external), then **every one of the 65 fetched with a full browser-header curl and scanned for `Ottawa, ON|Ontario`, a `K__ ___` postal code, or a 613 number.** Not a place-name grep of the list itself — a per-record own-site probe, per the "enumerate a register, never grep it" rule. Date 2026-08-21.
- RESULT: **HAE Canada** (Ottawa HQ) is the only Ottawa-based body. **Bleeding Disorders Canada** is not Ottawa-based but its treatment-centre directory contains two Ottawa clinics (candidate above). One URL, `https://wwww.gauchercanada.ca/` (National Gaucher Foundation of Canada), returned **0 bytes — a typo'd four-`w` hostname published on CORD's own page**; not probed further, flagged as unresolved.
- CAVEAT: this settles the affiliate list only. It does not settle "no Ottawa rare-disease family organisation exists" — the pool's existing lead **O298** stays a residual gap for anything not affiliated to CORD.

**A4 — NROCRC's relaunched site no longer lists EarlyON among its services, but EarlyON is still running.**
- GRAIN: NROCRC's own site menu vs its own events calendar, 2026-08-21.
- METHOD: full page enumeration via `r.jina.ai/https://nrocrc.org/wp-json/wp/v2/pages` (26 pages) plus the rendered `/services/` page. EarlyON appears in **none** of the 12 service categories on `/services/`, yet the home page's live calendar shows "**EarlyON Free Playgroup in Parkwood Hills** Children 6 and Under, 10:00 am".
- **This is the "quietly restructured, still-live-looking" pattern the brief points at, pointing the OTHER way** — the service is running but has fallen off the navigation. Do not read the menu as an absence, and do not read it as evidence the program ended. Unresolved: whether NROCRC is still a funded EarlyON operator or is only hosting.
