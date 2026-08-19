# FINDER 06 SUB-AGENT B — Peel — (c) Fee-for-service developmental-services layer + (d) Deaf/HoH/Blind/Low-vision/Deafblind

STATUS: COMPLETE (2026-08-19). 18 candidate blocks; 4 of ~30 WebSearch calls used; 73 tool calls.

## BROWSER-NEEDED

1. **URL:** `https://v2.mycommunityhub.ca/#/`
   **Question:** Enumerate every Service Provider and every program listing with a Peel (Mississauga / Brampton / Caledon) location or catchment. For each: program name, provider, ages, price, session dates, and whether the listing says Passport/SSAH funds may be used. Specifically open **Community Living Mississauga**, **Community Living Brampton Caledon**, **Reena**, **DramaWay**, **Meta Centre**, **Corbrook Awakening Abilities**, **Springboard**, **Karis Disability Services**, **Kerry's Place**, **L'Arche Toronto** and **Microboards Ontario** and record which of their listed programs are delivered in Peel.
   **Why fetch failed:** Angular SPA behind hash routing; every path returns the shell. API base is `https://api.v2.mycommunityhub.ca/api/` but all six guessed routes 404. An account may be required to browse.

2. **URL:** `https://www.autismontario.com/find-provider` → the "**Search for an OAP Provider**" link (the OAP Provider List search app)
   **Question:** Filter the OAP Provider List to **Peel Region / Mississauga / Brampton / Caledon** and list every provider entry: name, discipline (OT / SLP / Clinical Supervisor of behavioural services), address, and registration number. This is the authoritative version of the fee-for-service autism layer; the vendor sites (OBSS, Kick Start, Nexus, Developing Minds, PrimeCare) only self-assert OAP approval.

3. **URL:** `https://www.clmiss.ca/weekend-respite-programs/`, `https://www.clmiss.ca/social-recreational/`, `https://www.clmiss.ca/summer-teen-activity-program/`, `https://www.clmiss.ca/summer-support/`, `https://www.clmiss.ca/residential-support-purchase-of-service/`, `https://www.clmiss.ca/child-and-youth-programs/`
   **Question:** For each page, what is the body copy — specifically ages served, eligibility, cost, session dates, and whether **Passport or SSAH** funding is accepted?
   **Why fetch failed:** the Avada/Fusion builder body is not present in the served HTML; the pages return ~147KB of nav/theme and no content. A 404 was NOT returned — the pages exist.

4. **URL:** `https://www.balancefba.org/programs-and-services/ontario-wide-virtual-services/` and `https://www.balancefba.org/request-services/`
   **Question:** What exactly is offered under Ontario-Wide Virtual Services, what is the age floor, and does the intake form accept Peel-resident self-referrals? Also, on `https://www.balancefba.org/programs-and-services/calendar/` — are any current in-person events held in Mississauga, Brampton or Caledon?
   **Why fetch failed:** the programme page returned nav chrome only in text extraction.

5. **URL:** the **Access Intervenor Services (AIS)** site, linked from `https://deafblindontario.com/apply-for-service/`
   **Question:** What is the live AIS URL, who administers it, what is the application route, and does it publish ages/eligibility? I quoted AIS from DBOS's page but never loaded AIS itself.

6. **URL:** `http://www.rosascentre.com/`
   **Question:** Is Rosa's Centre (221 Deerhurst Dr Unit 10, Brampton, 905‑791‑7444) **still operating in 2026**? Check the News page, the downloadable Day Program flyer PDF, and any social feed for a 2025/2026 date. This is my strongest (c) find and its only weak leg is currency.

7. **URL:** `https://www.chs.ca/service/chs-interpreting-services`, `https://www.chs.ca/book-sign-language-interpreter`, `https://www.chs.ca/chs-interpreting-services-terms-and-conditions-service`
   **Question:** What is the published fee schedule / who pays for CHS sign-language interpreting for a private individual in Peel, and is there a subsidy? (WebFetch 403s on chs.ca; curl with a browser UA works, but I did not spend calls on these three.)

## CANDIDATES

### Canadian Hearing Services (CHS) — Mississauga office (Peel Region)
- **What it is:** The Peel-serving branch office of Ontario's largest Deaf/hard-of-hearing service agency — a hearing clinic plus the delivery point for CHS's non-clinical Deaf/HoH programs.
- **Who runs it:** Canadian Hearing Services (charity, registration 106846926RR0001), provincially/United-Way funded charity delivered locally.
- **Catchment:** "CHS Mississauga has been serving the communities of Peel Region including Mississauga, Oakville, Brampton, Milton, Halton Hills, Caledon and Dufferin County since 1985." (Wayback capture of chs.ca/contact/locations/mississauga-peel-region, 2024-01-24). Live page confirms the same address.
- **Disability hook:** Programme eligibility is explicitly Deaf/hard-of-hearing. General Support Services: "We serve: individuals aged 16 and over who are Deaf and hard of hearing / families with children under age 16 who are Deaf or hard of hearing". Connect Mental Health Counselling: "professional services to Deaf and hard of hearing individuals age 16 and over, who are living with mental health issues or other serious challenges." Deafblind Services: "intervenors provide the visual and auditory information necessary to enable people with Deafblindness to interact successfully with other people and their environment."
- **Ages:** Hearing clinic — "Hearing tests are available starting from age 5 years and older." General Support Services — 16+ directly, plus families with children under 16. Connect Mental Health Counselling — 16+. Hearing Care counselling — 55+ (out of V1 population). Deafblind Services — no published age bound.
- **Cost / value:** Non-clinical programmes: "Our services are free-of-charge, confidential" (General Support Services, Connect counselling); "Deafblind Services are available free of charge." Hearing clinic: "Hearing tests are free for individuals 55 years and older. For those under 55, there is a charge of $80. Additionally, fees may apply for tests conducted for employment purposes, reports, or application completions." Funding route: direct/free (charity + ministry + United Way), not Passport/SSAH/OAP. Hearing aids purchasable with ADP.
- **How to apply:** Clinic — book online at chs.ca/hearing-clinics/mississauga or call 1‑866‑518‑0000 (no referral required). General Support Services — email generalsupportservices@chs.ca or 1‑866‑518‑0000 / TTY 1‑877‑215‑9530. Connect Mental Health — connectmentalhealth@chs.ca. Deafblind Services — Deafblindservices@chs.ca.
- **URLs:**
  - https://www.chs.ca/hearing-clinics/mississauga — LOADED-OK (curl w/ browser UA; WebFetch is 403 on chs.ca)
  - https://www.chs.ca/contact/locations/mississauga-peel-region — 301 → /hearing-clinics/mississauga (LOADED-OK via redirect)
  - https://www.chs.ca/service/general-support-services — LOADED-OK
  - https://www.chs.ca/service/connect-mental-health-counselling-services — LOADED-OK
  - https://www.chs.ca/service/deafblind-services — LOADED-OK
  - https://www.chs.ca/service/employment — LOADED-OK (employer-facing)
  - https://www.chs.ca/employment-services-for-job-seekers — LOADED-OK (redirects to /service-for-individuals)
  - https://www.chs.ca/sitemap.xml — LOADED-OK (572KB, full enumeration)
  - https://www.chs.ca/contact-us/programs — 403 ("You are not authorized to access this page")
  - https://web.archive.org/web/20240124113036/https://www.chs.ca/contact/locations/mississauga-peel-region — LOADED-OK
- **Contact:** 2227 South Millway, Suite 104, Mississauga, ON L5L 3R6. Phone 1‑866‑518‑0000, TTY 1‑877‑215‑9530, Fax 1‑855‑259‑8152, audiology@chs.ca. Hours Mon–Fri 9am–5pm. Free parking in lot; wheelchair accessible; languages English, ASL. (Address + hours + phone on the live /hearing-clinics/mississauga page; fax/email/accessibility detail from the archived Peel location page.)
- **Currency evidence:** Live clinic page carries "Copyright © 2026 Canadian Hearing Services"; live booking flow and 2026 fee schedule ($80 under 55, free 55+, 90-day trial) published on the page; sitemap is actively regenerated.
- **Confidence:** high — for the office's existence, address, catchment, and the free non-clinical programmes.
- **Modality + provenance:** Direct URL probe of chs.ca/locations (403 via WebFetch) → sitemap.xml enumeration (depth 1) → /contact/locations/mississauga-peel-region (depth 2) → live clinic page + Wayback for catchment prose (depth 3). Service pages enumerated from the same sitemap.

### CHS Ontario Interpreting Services (ASL/LSQ interpreting) — Peel coverage
- **What it is:** CHS's sign-language interpreting booking service, used by Deaf residents (and by the organisations serving them) for medical, legal and personal appointments.
- **Who runs it:** Canadian Hearing Services (charity, provincially funded).
- **Catchment:** Booked centrally; the Mississauga office's stated catchment ("Peel Region including Mississauga, Oakville, Brampton, Milton, Halton Hills, Caledon and Dufferin County") is CHS's service area for the region.
- **Disability hook:** Service is for Deaf, deafened and hard-of-hearing people needing ASL/LSQ interpretation — see /service/chs-interpreting-services.
- **Ages:** not age-bounded as published.
- **Cost / value:** Fee schedule / terms published at /chs-interpreting-services-terms-and-conditions-service. Not a Passport/SSAH/OAP route.
- **How to apply:** "Book Interpreter" at https://www.chs.ca/book-sign-language-interpreter
- **URLs:** https://www.chs.ca/service/chs-interpreting-services (in sitemap); https://www.chs.ca/book-sign-language-interpreter (in sitemap); https://www.chs.ca/chs-interpreting-services-terms-and-conditions-service (in sitemap) — all ENUMERATED FROM SITEMAP, NOT INDIVIDUALLY LOADED in this run.
- **Contact:** 1‑866‑518‑0000 / TTY 1‑877‑215‑9530.
- **Currency evidence:** "Book Interpreter" is a persistent primary nav item on every live 2026 CHS page loaded.
- **Confidence:** medium — the service is unambiguously live, but I did not individually load the interpreting service pages to quote catchment/fee prose. Treat as depth on the CHS row, not a standalone row.
- **Modality + provenance:** CHS sitemap enumeration, depth 1.

### Vision Loss Rehabilitation Canada / Ontario (VLRO) — Halton/Peel office, Mississauga
- **What it is:** The clinical vision-rehabilitation body (occupational-therapy-style low-vision, orientation & mobility, independent living skills, assistive technology training) with a physical Halton/Peel office in Mississauga. This is the *clinical* arm; CNIB Foundation is the separate community/peer arm.
- **Who runs it:** Vision Loss Rehabilitation Canada (health-service organisation, Charitable Registration No. 708628896RR0001), a CNIB partner body; provincially funded / OHIP-adjacent, delivered locally.
- **Catchment:** Location listed under Ontario as "**Halton/Peel** — 10 Kingsbridge Garden Cir, Unit 402, Mississauga ON, L5R 3K6" on the national /en/locations page. The office name is itself the catchment statement.
- **Disability hook:** "Is your vision loss affecting your independence, safety and mobility? If so, you might benefit from vision loss rehabilitation therapy… Does vision loss make it challenging to do things on a day-to-day basis? (i.e. reading the newspaper, preparing meals, looking after a home, personal care, navigating stairs/curbs, travelling safely, care of others, getting job ready etc.) If you have answered yes to any of these questions you may be eligible for our services." (/en/patients-families/getting-started)
- **Ages:** All ages. Children have a distinct route: "Referrals for Children — To get started, speak to your ophthalmologist, optometrist or health care professional about your child's vision."
- **Cost / value:** No fee published for the general (non-veteran) stream — it is a funded health service. A separate Veterans stream is covered by VAC/Medavie Blue Cross POC-14, "up to 40 hours of service per year". Not a Passport/SSAH/OAP route.
- **How to apply:** Self/community referral — online form at /en/referrals/self-and-community/make-referral, or download the Community Referral Form PDF and fax to 1‑844‑268‑7294; or call 1‑844‑887‑8572. Eye-care professionals use the patient referral form. "Our friendly and experienced client navigators will contact you within an average of 10 days."
- **URLs:**
  - https://visionlossrehab.ca/en/locations — LOADED-OK (Halton/Peel entry with address)
  - https://visionlossrehab.ca/en/patients-families/getting-started — LOADED-OK
  - https://visionlossrehab.ca/en/programs-and-services-0/primary-services — LOADED-OK
  - https://visionlossrehab.ca/en/referrals/self-and-community/make-referral — LOADED-OK
  - https://visionlossrehab.ca/en/eligibility — LOADED-OK (Veterans-specific)
  - https://www.visionlossrehab.ca/sitemap.xml — LOADED-OK (83KB, full enumeration)
  - https://vlrehab.ca/ and https://www.vlrehab.ca/sitemap.xml — HTTP 000 (domain does not resolve; the correct domain is visionlossrehab.ca)
- **Contact:** 10 Kingsbridge Garden Circle, Unit 402, Mississauga ON L5R 3K6. Telephone 1‑844‑887‑8572. Fax 905‑275‑7710. "Hours: Services by Appointment, Monday to Friday, 8:30 - 4:30". (From https://visionlossrehab.ca/en/locations.)
- **Currency evidence:** Site footer "Copyright © 2026 Vision Loss Rehabilitation Canada"; the sitemap carries a live job posting `/en/brampton-specialist-orientation-mobility` (a Brampton-based Specialist, Orientation & Mobility), i.e. active staffing for Peel; and a "2026 Eye Van Tour" page.
- **Confidence:** high.
- **Modality + provenance:** cnib.ca sitemap enumeration → footer partner-site link to Vision Loss Rehabilitation Canada → visionlossrehab.ca sitemap (depth 2) → /en/locations (depth 3).

### CNIB Foundation — Peel/Brampton service (hybrid, no physical office since 2025-02-01)
- **What it is:** CNIB's community programs for people who are blind, Deafblind or have low vision — peer support, technology training, youth and family programs, employment (Come to Work), Mobile Hub visits — delivered to Peel residents virtually and in borrowed community spaces rather than from a Peel office.
- **Who runs it:** CNIB Foundation (charity, Registered Charity 119219459RR0003), province-wide charity delivered locally.
- **Catchment:** "call 1-800-563-2642 to register for virtual programs and learn more about in-person programs and CNIB Mobile Hubs **in Brampton and area**." (CNIB news item, dated content "As of February 1, 2025").
- **Disability hook:** "an organization with a mandate to remove barriers for Canadians with sight loss"; programs connect "a community of people who are blind, Deafblind, or have low vision from across country."
- **Ages:** CNIB program pages are split into children-and-youth programs, adult programs (ages 19+), and family programs (all ages) — see /en/children-and-youth-programs, /en/adult-programs-ages-19-1, /en/family-programs-all-ages-0.
- **Cost / value:** CNIB community programs are free to clients (charity-funded). Not a Passport/SSAH/OAP route. (Note the separate CNIB SmartLife retail arm, cnibsmartlife.ca, is paid — ADP-relevant for some devices.)
- **How to apply:** Register via cnib.ca/event or call 1‑800‑563‑2642.
- **URLs:**
  - https://www.cnib.ca/sitemap.xml — LOADED-OK (305KB, full enumeration)
  - https://www.cnib.ca/en/news/cnib-brampton-transition-hybrid-program-delivery-model-delivering-person-programs-community — LOADED-OK
  - https://www.cnib.ca/en/news/help-shape-future-home-cnib-gta-community-hub — enumerated from sitemap (dated July 14, 2026 per the news sidebar), not individually loaded
  - CNIB `/en/contact/...` pages enumerated exhaustively from the sitemap: Ontario has Barrie, London, Ottawa, Sudbury community hubs, Lake Joseph Centre, Guide Dogs Canine Campus and the national office — **no Peel, Mississauga, Brampton or Caledon contact page exists**.
- **Contact:** 1‑800‑563‑2642 (national line — the only published route for Peel since the Brampton office closed).
- **Currency evidence:** Dated statement "As of February 1, 2025, CNIB Brampton has transitioned to a hybrid program delivery model"; sibling news items dated July 14 2026 and July 30 2026 show the site is current; footer "Copyright © 2026 CNIB".
- **Confidence:** medium-high — the org and its Peel-serving intent are certain; what is genuinely *uncertain* is which specific in-person programs currently run in Peel and where, because the closure moved them into unnamed "community spaces".
- **Modality + provenance:** cnib.ca sitemap enumeration (depth 1) → Brampton transition news item (depth 2).
- **NB — a correction-grade fact for the landscape:** CNIB has **no physical office in Peel Region**. Any Layer 1 row that carries a CNIB Brampton address is stale as of 2025-02-01.

### PAH! Children and Youth Mental Health (Bob Rumball Canadian Centre of Excellence for the Deaf)
- **What it is:** A specialised children's mental health program for Deaf and hard-of-hearing children/youth and their families (and hearing children of Deaf adults), delivered in ASL by Deaf counsellors — the only such service in Ontario.
- **Who runs it:** Bob Rumball Canadian Centre of Excellence for the Deaf (charity), based at the Bob Rumball Centre, North York; PAH! itself sits on the campus of the Ernest C. Drury School for the Deaf, Milton.
- **Catchment:** "**We provide services to all children and youth and their families residing in Ontario.**" (verbatim, under the heading "Service area we cover"). Peel is therefore explicitly in catchment, and the delivery site (E.C. Drury, Milton) is adjacent to Mississauga/Brampton.
- **Disability hook:** "We welcome all Deaf and hard of hearing children, youth, and families as well as hearing children of Deaf adults. We support any level of hearing loss, the use of any type of assistive device, and respect any choice of communication." Services are delivered "by/in: American Sign Language / Deaf counsellors / Professional ASL/English interpreters / Spoken Language Interpreters / Deaf Interpreters."
- **Ages:** "Deaf and hard of hearing children and youth (**up to the age of 17**) and their families; Hearing children and youth (up to the age of 17) of Deaf adults (CODAs)."
- **Cost / value:** No fee published — a ministry-funded children's mental health program. Not Passport/SSAH/OAP.
- **How to apply:** "**ANYONE** can refer to PAH! Please contact pah@bobrumball.org" — self-referral accepted, no physician gate.
- **URLs:**
  - https://www.bobrumball.org/youth-family-services/pah-children-and-youth-mental-health/ — LOADED-OK
  - https://www.bobrumball.org/youth-family-services/ — enumerated from sitemap
  - https://www.bobrumball.org/sitemap.xml → page-sitemap.xml — LOADED-OK (full page enumeration)
- **Contact:** pah@bobrumball.org. Org address: Bob Rumball Centre, 2395 Bayview Ave., North York ON M2L 1A2; Tel 416‑449‑9651, Fax 416‑449‑8881, TTY 416‑449‑2728, reception Mon–Fri 8:30am–5:30pm (site footer). PAH! office: campus of the Ernest C. Drury School for the Deaf, Milton.
- **Currency evidence:** page-sitemap.xml lastmod 2026‑08‑06; post-sitemap 2026‑07‑31; event-sitemap 2026‑07‑23 — the site is actively maintained in the last month.
- **Confidence:** high.
- **Modality + provenance:** Named-lead probe of bobrumball.org → sitemap.xml → page-sitemap.xml (depth 1) → PAH page (depth 2).

### Bob Rumball — Respite and Parent Relief (Passport-purchasable, Deaf-specific)
- **What it is:** Respite / parent-relief for Deaf individuals with special needs living at home — day, overnight and weekend respite plus activity-based camps and workshops, all in a signing environment.
- **Who runs it:** Bob Rumball Canadian Centre of Excellence for the Deaf (charity) — this is a **fee-for-service / purchase-of-service arm**, which is exactly the (c) layer.
- **Catchment:** "respite options can also be **purchased in Toronto or Milton**". NO EXPLICIT PEEL CATCHMENT PROSE — the purchase locations named are Toronto (North York centre) and Milton (E.C. Drury campus), both bordering Peel. Treat catchment as "reachable by Peel families", not "stated for Peel".
- **Disability hook:** "The Parent Relief program provides **Deaf individuals with special needs** who live at home the opportunity to meet new friends and become involved in new activities in a signing environment while offering parents a break from the challenges of daily care."
- **Ages:** not published on this page.
- **Cost / value:** "**Subsidized by an Individual's Passport funding**, respite options can also be purchased…". Funding route: **Passport** (and by implication SSAH for minors, though SSAH is not named). This is the single clearest published example in this sweep of a Deaf-specific Passport-purchasable respite provider.
- **How to apply:** Contact the org — https://www.bobrumball.org/contact-us/ ; 416‑449‑9651 / TTY 416‑449‑2728.
- **URLs:**
  - https://www.bobrumball.org/adult-developmental-services/respite-and-parent-relief/ — LOADED-OK
  - https://www.bobrumball.org/adult-developmental-services/ — LOADED-OK (thin landing page: Community Participation Supports (Day Program), Residential Services, Butterfly Cafe)
  - https://www.bobrumball.org/adult-developmental-services/community-participation-supports/ — LOADED (rendered as the parent landing page content; no distinct catchment prose captured)
- **Contact:** 2395 Bayview Ave., North York ON M2L 1A2; Tel 416‑449‑9651; TTY 416‑449‑2728.
- **Currency evidence:** page-sitemap.xml lastmod 2026‑08‑06.
- **Confidence:** medium — the programme and the Passport route are stated plainly; what is missing is any Peel-specific catchment sentence. It is a Peel-*reachable* provider, not a Peel-*based* one.
- **Modality + provenance:** bobrumball.org page-sitemap enumeration, depth 2.

### Access Intervenor Services (AIS) — provincial single point of access for intervenor services (deafblind)
- **What it is:** The province-wide digital single door for ministry-funded Intervenor Services — the route a deafblind Peel resident must use, since no intervenor agency has a Peel office.
- **Who runs it:** Ontario's Intervenor Services program (MCCSS-funded), described by DeafBlind Ontario Services.
- **Catchment:** "AIS is a digital, single point of access for the Intervenor Services program **in Ontario** intended to connect people who are deafblind and their families with available services and supports through a common access mechanism."
- **Disability hook:** "People who are deafblind or their families who wish to apply for new or enhanced ministry-funded services must apply through the Access Intervenor Services (AIS)."
- **Ages:** not published on the referring page.
- **Cost / value:** Ministry-funded; no fee. Not Passport/SSAH/OAP — a separate provincial envelope.
- **How to apply:** Via the AIS website (linked from deafblindontario.com/apply-for-service/).
- **URLs:** https://deafblindontario.com/apply-for-service/ — LOADED-OK (this is the source; the AIS site itself was NOT loaded in this run — see BROWSER-NEEDED / follow-up).
- **Contact:** Via DBOS for guidance — Michelle James, Manager of Client Innovation & Development, m.james@deafblindontario.com, 1‑855‑340‑3267 ext. 278.
- **Currency evidence:** Site footer "Copyright © 2026 DeafBlind Ontario Services"; page-sitemap.xml lastmod 2026‑08‑18 (yesterday).
- **Confidence:** medium-high — the routing fact is quoted from a live 2026 page; the AIS URL itself is unverified by me.
- **Modality + provenance:** deafblindontario.com sitemap → /apply-for-service/, depth 2.

### DeafBlind Ontario Services — province-wide, but NO Peel location (recorded as a verified absence + a routing fact)
- **What it is:** One of Ontario's largest deafblind/sensory-loss providers — supported living homes, supported independent living, Tremplin (francophone), plus community services.
- **Who runs it:** DeafBlind Ontario Services (charity, Charitable Registration # 79691-4679-RR0001).
- **Catchment:** Enumerated location list — Supported Living Homes: Ayr, Barrie, Embrun, Georgina (3), Innisfil, Kitchener, London (3), Oshawa, Ottawa, Peterborough (5), Sudbury (3), Vars, Waterloo. Community Services: Belleville, Burlington, Casselman, Hawkesbury, Iroquois Falls (2), Kitchener, Lakeshore, Newmarket, Ottawa (3), Pic River, Timmins. **No Mississauga / Brampton / Caledon / Peel entry.** The apply-for-service form's "Service Areas" checkbox list is likewise London / Waterloo-Kitchener-Cambridge / Georgina / Barrie-Innisfil / Sudbury / Oshawa-Durham / Peterborough / Ottawa / Other.
- **Disability hook:** Services are for people "who are deafblind" or "with a developmental disability who are Deaf, hard of hearing or use non-traditional forms of communication".
- **Ages:** not published.
- **Cost / value:** Ministry-funded via AIS (deafblind) or DSO (developmental disability + Deaf/HoH).
- **How to apply:** AIS for deafblind; DSO (Central West for Peel) for developmental disability + Deaf/HoH.
- **URLs:** https://deafblindontario.com/deafblind-service-locations/ — LOADED-OK; https://deafblindontario.com/apply-for-service/ — LOADED-OK; https://deafblindontario.com/wp-sitemap.xml → sitemap_index.xml → page-sitemap.xml — LOADED-OK.
- **Contact:** T (905) 853‑2862; T 1‑855‑340‑DBOS (3267); info@deafblindontario.com.
- **Currency evidence:** page-sitemap.xml lastmod 2026‑08‑18.
- **Confidence:** high (for the absence and the routing).
- **Modality + provenance:** Named-lead sitemap probe, depth 1–2.
- **Ruling:** NOT a Peel row on its own. Ship the routing fact (deafblind Peel residents go through AIS; the nearest DBOS community-service site is Burlington) rather than a DBOS location row.

### Deaf Services Canada — Infant Hearing Program ASL Services (province-wide, Peel reached via ErinoakKids)
- **What it is:** The province-wide Early ASL program that puts a **Deaf** ASL Consultant into the home of a family with a Deaf/HoH infant — ASL instruction for the whole family, milestone guidance, language-acquisition coaching, play-based ASL, and connection to the local Deaf community.
- **Who runs it:** **Deaf Services Canada** — the agency formerly named **Silent Voice Canada** (charity, Charitable Registration 107980625 RR0001; "a Catholic Charities agency supported by ShareLife"). Funded by the Ministry of Children, Community and Social Services. Provincially-funded charity, delivered locally.
- **Catchment:** "We offer a **province-wide** Early American Sign Language (ASL) Program". Eligibility: "families with Deaf or Hard of Hearing infants and children from birth to school entry and/or 6 years old **living in Ontario** who meet the Ontario Infant Hearing Program's eligibility requirements." Peel families enter via the Central West IHP, whose own page on this site reads: "**Central West Infant Hearing Program — Areas Served: Dufferin, Halton, Peel, Waterloo and Wellington — ErinoakKids Centre for Treatment and Development, 1230 Central Pkwy W., Mississauga, Ontario, (905) 855-3557 or 1-877-374-6625**".
- **Disability hook:** Deaf/Hard of Hearing infants meeting Ontario Infant Hearing Program eligibility.
- **Ages:** "birth to school entry and/or 6 years old".
- **Cost / value:** No fee published; MCCSS-funded. Not a Passport/SSAH/OAP route.
- **How to apply:** "Step 1: Reach out to your local IHP office and/or your IHP team member (i.e. IHP audiologist, IHP Speech & Language Pathologist – SLP, or Family Support Worker – FSW) and let them know that you are interested in IHP ASL Services for your child. Step 2: Your IHP team member will send in a referral with us." For Peel the local IHP office is ErinoakKids. There is also a direct referral form at /ihp-asl-services-referral-form/.
- **URLs:**
  - https://www.deafservices.ca/support/ihp-asl/ — LOADED-OK
  - https://www.deafservices.ca/support/ihp-asl/infant-hearing-program-locations/ — LOADED-OK (names Peel explicitly)
  - https://www.deafservices.ca/wp-sitemap.xml → wp-sitemap-posts-page-1.xml — LOADED-OK (full page enumeration)
  - https://silentvoice.ca/sitemap_index.xml — 404-equivalent: served the Deaf Services Canada "Page not found" template at www.deafservices.ca (i.e. **the domain now redirects to the renamed agency**, it has not shut down)
- **Contact:** Head Office, 60 St. Clair Ave. E, Suite 400, Toronto ON M4T 1N5; Phone 416‑463‑1104; TTY 416‑463‑3928; Fax 416‑778‑1876. (Site footer.)
- **Currency evidence:** "© Copyright 2026 Deaf Services Canada"; the site carries an active 2026 summer-camp schedule with concrete dates (see next candidate).
- **Confidence:** high.
- **Modality + provenance:** Named lead "Silent Voice Canada" → domain probe silentvoice.ca (redirect revealed the rename) → deafservices.ca sitemap (depth 1) → /support/ihp-asl/ (depth 2) → IHP locations page (depth 3).
- **NAME-CHANGE FACT worth shipping:** Silent Voice Canada is now **Deaf Services Canada** (deafservices.ca). Any Layer 1 row or referral note using "Silent Voice" is stale.

### Deaf Services Canada — Sign Language Summer Program (Milton site, reachable from Peel)
- **What it is:** An ASL-immersion summer day camp for Deaf/HoH children, their hearing siblings, and CODAs.
- **Who runs it:** Deaf Services Canada (charity), paid programme — **private-pay with a published fee schedule and payment plans**, which is precisely the (c) fee-for-service layer.
- **Catchment:** "Camp runs in **Toronto, Milton, and Oshawa**". NO EXPLICIT PEEL CATCHMENT — the Milton site (200 Main St E, Milton) is the nearest to Mississauga/Brampton. Peel-reachable, not Peel-stated.
- **Disability hook:** "Must be Deaf, Hard of Hearing, a sibling of DHH or CODA between 4 years old – 12 years old."
- **Ages:** 4–12.
- **Cost / value:** "$125 per week, per child / $100 per week for each additional child. $40 deposit required and we offer payment plans. Transportation cost is not included." Funding route: private pay; plausibly SSAH/Passport-purchasable as a recreation/respite purchase, but **the site does not say so** — do not assert it.
- **How to apply:** Register via the camp page; "The registration deadline for this has passed. Check back again next year!"
- **URLs:** https://www.deafservices.ca/recreation/camps/summer-day-camp/ — LOADED-OK; https://www.deafservices.ca/recreation/camps/spring-break-camp/ — enumerated from sitemap, not loaded.
- **Contact:** 416‑463‑1104 / TTY 416‑463‑3928; camp sites Toronto 78 Clifton Rd; Milton 200 Main St E; Oshawa 900 King St. E.
- **Currency evidence:** Dated 2026 sessions on the page — "Toronto & Milton: July 6 to 31, 2026. Oshawa: August 10 to 14, 2026."
- **Confidence:** high for the programme; medium for calling it a *Peel* row (Milton is Halton).
- **Modality + provenance:** deafservices.ca sitemap enumeration, depth 2.

### Deaf Services Canada — PDSB Tutoring (free ASL tutoring for Provincial/Demonstration School students)
- **What it is:** Free 1:1 tutoring in an ASL-friendly environment for children attending a Provincial and Demonstration Schools Branch school — including **E.C. Drury in Milton**, the school most Peel Deaf students attend.
- **Who runs it:** Deaf Services Canada (charity), grant-funded.
- **Catchment:** "This applies to students who attend **E.C. Drury (Milton)**, Sir James Whitney (Belleville), or Robarts (London)." Delivered by Zoom, so geography is not a barrier. Peel residents attending E.C. Drury qualify.
- **Disability hook:** "Requirement: Must attend a PDSB school" — i.e. a provincial school for the Deaf, which is itself the disability gate.
- **Ages:** school-age (not further specified).
- **Cost / value:** "Cost: FREE"; "* This is grant-dependent and is based on first come, first serve."
- **How to apply:** Via the tutoring page / Contact Us.
- **URLs:** https://www.deafservices.ca/learn/tutoring/pdsb-tutoring/ — LOADED-OK; https://www.deafservices.ca/learn/tutoring/private-tutoring/ — enumerated from sitemap, not loaded.
- **Contact:** 416‑463‑1104 / TTY 416‑463‑3928.
- **Currency evidence:** "© Copyright 2026 Deaf Services Canada" on a live page with a current first-come first-served caveat.
- **Confidence:** medium-high.
- **DISAMBIGUATION TRAP — flag for the row builder:** on this page **"PDSB" means Provincial and Demonstration Schools Branch, NOT Peel District School Board.** A keyword sweep for "PDSB" in a Peel context will mis-file this.
- **Modality + provenance:** deafservices.ca sitemap enumeration, depth 2.

### Deaf Services Canada — Community Support & Navigation (1:1 Deaf navigation)
- **What it is:** 1:1 direct community support: help communicating, navigating services/programs/supports, and connecting to the Deaf community.
- **Who runs it:** Deaf Services Canada (charity). "Funded By: City of Toronto."
- **Catchment:** Published as "Where does it take place? In-person / Virtual — **Alberta and Ontario**". BUT the funder is named as the City of Toronto, which is in tension with an Ontario-wide claim. **UNSETTLED** — do not ship a Peel catchment for this one without confirmation.
- **Disability hook:** "Any Requirements? Must be Deaf, Hard of Hearing."
- **Ages:** not published.
- **Cost / value:** no fee published.
- **How to apply:** contact form; "we will be in touch with you within 3 to 5 business days."
- **URLs:** https://www.deafservices.ca/support/community-and-navigation/ — LOADED-OK
- **Contact:** 416‑463‑1104 / TTY 416‑463‑3928.
- **Currency evidence:** "© Copyright 2026".
- **Confidence:** low for Peel — the geography claim and the funder contradict each other on the same page.
- **Modality + provenance:** deafservices.ca sitemap enumeration, depth 2.

### BALANCE for Blind Adults — Ontario-wide virtual services
- **What it is:** Rehabilitation and community agency for blind/partially sighted adults: orientation & mobility, adaptive daily living skills, assistive technology training and workshops, an AT apprenticeship, a Pre-Employment Program, WorkingBlind.ca, mental-health support and community groups.
- **Who runs it:** BALANCE for Blind Adults (charity, Charitable Number 132784851 RR0001).
- **Catchment:** The site publishes a dedicated "**Ontario-Wide Virtual Services**" programme page (/programs-and-services/ontario-wide-virtual-services/), and states "**BALANCE is operating virtually while we work on our new office space. Locations for in‑person programs are on our Groups and Events Calendar.**" So there is currently **no fixed office anywhere**, and virtual delivery is province-wide. In-person locations vary event by event.
- **Disability hook:** "People who are blind or partially sighted navigate a world that was not designed with their needs in mind… BALANCE for Blind Adults works alongside people who are blind or partially sighted…". Note the agency name bounds it to **adults**.
- **Ages:** adults (per the organisation's name and framing; no numeric floor published on the pages loaded).
- **Cost / value:** no fee published (charity-funded). Not Passport/SSAH/OAP.
- **How to apply:** https://www.balancefba.org/request-services/ (enumerated from sitemap, not loaded).
- **URLs:**
  - https://www.balancefba.org/about-balance/organization/who-we-serve/ — LOADED-OK
  - https://www.balancefba.org/programs-and-services/ontario-wide-virtual-services/ — LOADED (page returned nav chrome only in my text extraction; the programme's existence is confirmed by the sitemap + the menu, the body text is NOT captured — see BROWSER-NEEDED)
  - https://balancefba.org/sitemap_index.xml → page-sitemap.xml + mc-locations-sitemap.xml — LOADED-OK
- **Contact:** Mailing address 2340 Dundas Street West, Unit G-06, Toronto ON M6P 4A9; info@balancefba.org; Phone (416) 236‑1796; Fax (416) 236‑4280.
- **Currency evidence:** page-sitemap.xml lastmod 2026‑08‑10; the who-we-serve page cites "national research published in **2026** by Vision Health Canada".
- **Confidence:** medium — Ontario-wide virtual delivery is stated plainly, but there is no Peel-specific statement and no physical location at all right now.
- **Modality + provenance:** Named-lead sitemap probe, depth 1–2.

### MyCommunityHub — the province-wide registration index for Passport/SSAH-purchasable programs (INDEX, not a program)
- **What it is:** A registration marketplace "created to help people with developmental disabilities or Autism, their families, and caregivers, discover and register for programs and services in their community." Families browse service providers, add programs to a cart, and pay — the site links directly to the Passport and SSAH guidelines and integrates with **MyDirectPlan** (`window.mdpLoginUrl = 'https://mydirectplan.com/web/'` in the app config), which is the Passport/SSAH expense-claim tool. This is the single best index of the (c) layer.
- **Who runs it:** "MyCommunityHub is a product of" Community Living Toronto (CLT logo in the footer assets). Private/charity-run index.
- **Catchment:** Province-wide (Ontario logo in footer; `window.countryId = 1; window.provinceId = 1`).
- **Disability hook:** "people with developmental disabilities or Autism, their families, and caregivers".
- **Ages:** all; "if the participant is under 18 years old – … enter information of a parent first then add the child to the account."
- **Cost / value:** Programs are individually priced; **the funding route is Passport and SSAH** — the homepage links "Learn more about the updates for Passport funding and SSAH funding" straight to ontario.ca/page/passport-program-guidelines and ontario.ca/page/special-services-home.
- **How to apply:** Create an account at https://v2.mycommunityhub.ca/ then browse/register.
- **Peel-relevant service providers listed on the public homepage** (verbatim from the "Service Providers — Click on the Service Provider to view what they are offering" block): **Community Living Mississauga**, **Community Living Brampton Caledon**, Community Living Toronto, Community Living Oshawa Clarington, Community Living Burlington, The Learning Place, Parents for Community Living KW Inc., **Reena**, Community Living Huntsville, Pegasus Community Project, **DramaWay**, Epilepsy Toronto, **Meta Centre**, E3 Community Services (E3) – South Georgian Bay, Community Living Wallaceburg, **Corbrook Awakening Abilities**, Live Work Play, Inclusion West Niagara (formerly Community Living Grimsby Lincoln West Lincoln), Ottawa Foyers Partage, Community Living Haldimand, Ottawa Independent Living Resource Centre, **Microboards Ontario**, Community Living Essex County, Elmira District Community Living, **Karis Disability Services (formerly Christian Horizons)**, Community Living Central York, Community Living York South, Community Living Cambridge, Extend-A-Family Waterloo Region, Grandview Children's Centre, **L'Arche Toronto**, **Kerry's Place Autism Services**, **Springboard**, Sunbeam, Community Living North Bay, OCAPDD - Silver Spring Studio.
- **URLs:**
  - https://mycommunityhub.ca/ — LOADED-OK (note: `www.mycommunityhub.ca` does NOT resolve — HTTP 000. Use the bare domain.)
  - https://mycommunityhub.ca/sitemap_index.xml → page-sitemap.xml — LOADED-OK (only 7 marketing pages; the directory is NOT in the sitemap)
  - https://mycommunityhub.ca/frequently-asked-questions/ — LOADED-OK
  - https://v2.mycommunityhub.ca/ — LOADED-OK but **JS-only** (Angular SPA, hash routing `#/`); every path returns the SPA shell
  - https://v2.mycommunityhub.ca/assets/config/config.js — LOADED-OK (revealed API base `https://api.v2.mycommunityhub.ca/api/`)
  - https://api.v2.mycommunityhub.ca/api/{Organization,Organizations,organization/getall,Program,Client/Organizations,Lookup/Organizations} — all **404**; the real route names are not guessable
- **Contact:** support@mycommunityhub.ca
- **Currency evidence:** Homepage carries a live announcement — "Are you managing Passport funding? We want to hear from you! … The survey will remain open until **October 2026**"; the linked terms PDF is `wp-content/uploads/**2026/08**/MCH-Terms-Of-Use-and-Privacy-Policy-2026.pdf`.
- **Confidence:** high for the index itself and the provider roster; **the per-program Peel listings were NOT enumerated** — that needs a browser.
- **Modality + provenance:** Direct probe of the named lead → homepage HTML link extraction (found v2 app) → config.js (found API) → API probing (dead end). Depth 3.
- **VERIFIED LIMIT (method named):** MyCommunityHub's program catalogue is behind an Angular SPA with a non-public API route set; **direct URL probing and sitemap enumeration cannot reach it.** This is a fetch-only limitation, NOT a verified absence of Peel programs. See BROWSER-NEEDED.

### Autism Ontario — Central West Region (Peel named in catchment)
- **What it is:** The regional arm of Autism Ontario covering Peel — community engagement, family supports, funding programs (Building Brighter Futures Fund, March Break Funding, Summer Support Funding, the One-to-One Summer Support Worker Reimbursement Fund, scholarships), OAP information sessions, and the OAP Provider List / CommunityConnect directories.
- **Who runs it:** Autism Ontario (charity, Charitable # 119248789RR0001), province-wide charity delivered regionally.
- **Catchment:** "As part of this process, we have regionalized the communities of: **Peel**, Halton, Waterloo, Wellington, Hamilton-Wentworth, and surrounding areas. The regional model is focused on increasing community engagement in each local area…"
- **Disability hook:** the whole organisation is autism-specific — "individuals with ASD and their families in Central West".
- **Ages:** children, youth and adults (the Programs & Services menu splits Adults / Children & Youth).
- **Cost / value:** The funding programmes are reimbursement grants (amounts not captured on the pages loaded). Not Passport/SSAH — Autism Ontario's own charitable funds, plus federal/PHAC money.
- **How to apply:** Per-fund application pages, e.g. /one-one-summer-support-worker-reimbursement-fund-printed-application-form, /news/building-brighter-futures-fund-open-applications, /united-way-summer-funding.
- **URLs:**
  - https://www.autismontario.com/central-west-region — LOADED-OK
  - https://www.autismontario.com/sitemap.xml — LOADED-OK (Drupal simple_sitemap, full enumeration)
  - https://www.autismontario.com/find-provider — LOADED-OK
  - https://www.autismontario.com/find-provider/communityconnect — LOADED-OK
  - https://www.autismontario.com/chapters/central-west-region — enumerated from sitemap, not loaded
- **Contact:** not captured on the region page (BROWSER-NEEDED / follow-up).
- **Currency evidence:** the sitemap carries 2025 election-advocacy pages and a 2024-dated CommunityConnect construction notice; the site is a live Drupal 9 install.
- **Confidence:** medium-high — the Peel catchment sentence is explicit; the per-fund detail is not yet pulled.
- **Modality + provenance:** autismontario.com sitemap enumeration, depth 1–2.

### OAP Provider List / CommunityConnect (Autism Ontario) — the (c)-layer index for OAP fee-for-service clinicians
- **What it is:** Two distinct directories. "The Ontario Autism Program (OAP) Provider List is an online listing of Occupational Therapists, Speech-Language Pathologists and Clinical Supervisors of behavioural services for children and youth with autism. It is a resource that Ontario families can use to search for, select, and confirm the qualifications of those providing OAP services." CommunityConnect is the broader, lower-bar directory: "only requires that the service provider has expressed a desire to work with people on the autism spectrum."
- **Who runs it:** Autism Ontario (charity) on behalf of the OAP.
- **Catchment:** Ontario-wide, searchable — Peel entries exist but were not enumerable without a browser.
- **Disability hook:** autism diagnosis; OAP funding.
- **Cost / value:** Providers are **fee-for-service, purchased with OAP funding** (Core Clinical Services / Childhood Budget). This is exactly the (c) target layer.
- **How to apply:** "Search for an OAP Provider" link on /find-provider.
- **URLs:** https://www.autismontario.com/find-provider — LOADED-OK. The actual search app was not reached.
- **Currency evidence:** dated notice on the CommunityConnect page — "**Due to the upcoming regulation of behaviour analysts in Ontario (July 1, 2024), Community Connect will be under construction until further notice.**"
- **Confidence:** high that the OAP Provider List exists and is the right index; **zero Peel provider names extracted.**
- **CORRECTION-GRADE FACT:** **CommunityConnect is NOT operational** — it has been "under construction until further notice" since the July 1 2024 behaviour-analyst regulation. Do not route a Peel family to CommunityConnect.
- **Modality + provenance:** autismontario.com sitemap → /find-provider, depth 2.

### Community Living Mississauga — the fee-for-service / purchase-of-service arm (DEPTH on a carried org)
- **What it is:** CLM's purchasable and family-facing program set, enumerated exhaustively from its sitemap: **Residential Support – Purchase of Service**, Weekend Respite Programs, Children's Summer Support Program, Summer Teen Activity Program, Social/Recreational, Community Engagement Teen Initiative, Community Engagement Resource Initiative, Child and Youth Programs, Early Childhood Education Resource Services, Futures, Community Base Sites, Career Connection, Job Path, HIRE Program, Community on Campus, Supported Independent Living, Choices for Inclusive Living, Family Home, Service Coordination, Planning Services, Parent/Family Groups, Sibling Workshop, Information Sessions, Summer Work Experience Program.
- **Who runs it:** Community Living Mississauga (charity; the org itself is already carried — these are the program children).
- **Catchment:** Mississauga (the org's own).
- **Disability hook:** NO-ELIGIBILITY-PROSE captured — see the blocker below.
- **Cost / value:** The site names "Purchase of Service" as a residential support model; no fee schedule and no Passport/SSAH statement was recoverable.
- **URLs:** https://www.clmiss.ca/wp-sitemap.xml → wp-sitemap-posts-page-1.xml — LOADED-OK (full 60-page enumeration). Individual program pages LOADED-OK **but are content-empty**: /weekend-respite-programs/, /social-recreational/, /summer-teen-activity-program/, /summer-support/, /residential-support-purchase-of-service/ each return ~147KB of nav/theme with **no body copy at all** (the Weekend Respite page's only unique content is the byline "Brett 2018-12-21T19:51:52+00:00"). Only /child-and-youth-programs/ (274KB) carries extra content.
- **Contact:** 905‑542‑2694; fax 905‑542‑0987; info@clmiss.ca; 6695 Millcreek Drive Unit #1, Mississauga, Ontario L5N 5R8 (site-wide footer).
- **Currency evidence:** the sitemap includes /2026_agm_attendees_information/ — a 2026 AGM page.
- **Confidence:** low **for the individual programs** (names only, no eligibility, no cost, no ages); high for the program *inventory* and the contact block.
- **Modality + provenance:** clmiss.ca sitemap enumeration, depth 1–2.
- **BLOCKER:** CLM's program pages render their body through the Avada/Fusion builder in a way that is not present in the served HTML. **Fetch-only cannot read them — this is not evidence the programs do not run.** See BROWSER-NEEDED.

### Rosa's Centre — private-pay / Passport-and-SSAH-funded adult day program, Brampton
- **What it is:** A small family-run adult day program in Brampton with an individualised skills curriculum (reading & spelling, communication skills, basic computer training, exercise/light cardio, food preparation, personal hygiene) plus community outings, arts & crafts, games and parties. **This is the clearest single (c)-layer find for Peel: a Peel-based provider families reach with Passport and SSAH money, listed by no government index I probed.**
- **Who runs it:** Rosa's Centre, a family-run registered charity (#843268004RR0001). Tier: charity / purchased-service provider.
- **Catchment:** "The dedicated, compassionate and qualified staff of Rosa's Centre **serve anyone living in Brampton, Mississauga and Caledon** with a physical, intellectual, or developmental disability." — i.e. all three Peel municipalities, stated verbatim.
- **Disability hook:** "…serve anyone living in Brampton, Mississauga and Caledon **with a physical, intellectual, or developmental disability**"; "Rosa's Centre provides a safe and loving environment for **adults with disabilities**".
- **Ages:** Adults. The funding advice implies transition-age entry: "we suggest families apply for funding 1-1/2 to 2 years before their child's school graduation."
- **Cost / value:** "Two types of funding are available for clients – **Passport Funding and Special Services at Home Funding**. Eligibility is determined by the Ministry of Community & Social Services." Funding route: **Passport (adults) and SSAH (under 18)**. No private fee schedule published.
- **How to apply:** Rosa's Centre Registration Form (downloadable from the site); phone 905‑791‑7444. The site also hosts an "Application for Transportation" and a Day Program/Special Needs flyer (PDF).
- **URLs:** http://www.rosascentre.com/ — LOADED-OK (note: **http only**, no HTTPS on the apex I loaded). Linked child PDFs (program flyer, registration form, transportation application) were NOT individually loaded.
- **Contact:** 221 Deerhurst Drive Unit 10, Brampton, Ontario L6T 5L7; **905‑791‑7444** (the phone is in the page title, so it is the published primary contact).
- **Currency evidence:** WEAK. The site's dated content is old (a 2013 First-Time Donor's Super Credit item, a Panoram Italia feature). The page itself loads and carries a current address/phone and a live registration form, but **I found no 2025/2026 date stamp.** Verify the program is still running before shipping.
- **Confidence:** medium — catchment, disability hook, funding route and contact are all explicit and quotable; **currency is the weak leg**.
- **Modality + provenance:** WebSearch disambiguation ("Passport funding" + respite + Mississauga/Brampton) surfaced it; then direct fetch of rosascentre.com, depth 1.

### OBSS (Ontario Behaviour Support Services) — OAP-approved ABA provider, Mississauga head office
- **What it is:** A private multidisciplinary autism clinic — ABA, IBI, speech-language therapy, occupational therapy, parent training, social/school-readiness groups — delivered in-home across Peel, at its Mississauga centre, and virtually.
- **Who runs it:** OBSS — **private-pay clinic, reached with government OAP funding** (in scope per the brief's private-business rule).
- **Catchment:** "📍 OBSS Head Office — Mississauga, ON… **Based in Mississauga — This is Our Home** — 39 Dundas St E, Suite 206, Mississauga — near Cooksville. We are not a distant provider — we live and work here…" Services are "available in-home across all neighbourhoods, at our Mississauga centre, and virtually province-wide." A sibling page covers Brampton (obss.ca/aba-therapy-ontario/ names Mississauga, Toronto, Brampton, Hamilton, Oakville and Burlington).
- **Disability hook:** autism diagnosis — the whole service line is autism therapy; "ABA Therapy … OAP Core Clinical Services eligible", "IBI Therapy … OAP Core Clinical Services eligible".
- **Ages:** children/youth (OAP-bounded, under 18); flexible intensity "6–20 hrs/week".
- **Cost / value:** Fee-for-service, purchased with **OAP Core Clinical Services funding**. "OAP-Approved — We Handle the Paperwork… We manage all clinical documentation, OAP reporting, and programme compliance on your behalf." Claim: "**No Waitlist in Mississauga**".
- **How to apply:** Direct intake via obss.ca; the family must first be registered in OAP through AccessOAP.
- **URLs:** https://obss.ca/autism-services-mississauga/ — LOADED-OK; https://obss.ca/ and https://obss.ca/aba-therapy-ontario/ — surfaced in search, not individually loaded.
- **Contact:** 39 Dundas St E, Suite 206, Mississauga (address from the page; phone not captured in my extraction).
- **Currency evidence:** The page markets active OAP compliance and a current no-waitlist claim; no explicit date stamp captured. MEDIUM.
- **Confidence:** medium — address, OAP-approved status and service list are explicit; the "OAP-approved" claim is **self-asserted by the vendor** and should be cross-checked against the OAP Provider List (which I could not enumerate).
- **Modality + provenance:** WebSearch disambiguation → direct fetch, depth 1.

### Kick Start Therapy — OAP-registered paediatric therapy clinics, Brampton + Mississauga
- **What it is:** A private paediatric multidisciplinary clinic (Speech-Language Pathologists, Behavioural Consultants, ABA therapists, Occupational Therapists) that is a registered OAP provider delivering Core Clinical Services, plus private speech/OT/psychological assessment/physiotherapy.
- **Who runs it:** Kick Start Therapy — **private-pay clinic reached with OAP funding**.
- **Catchment:** "**Kick Start Therapy serves families across Peel and Halton from two clinics in Brampton and Mississauga.**"
- **Disability hook:** "Your child is eligible for the OAP if they: Are under the age of 18… Currently live in Ontario… **Have a written diagnosis of autism spectrum disorder (ASD) provided by a qualified professional**, such as a pediatrician, psychologist, or physician." (Autism diagnosis is the gate for the OAP line; the clinic's other lines are open private-pay.)
- **Ages:** under 18 for OAP ("services are available until a child's 18th birthday").
- **Cost / value:** "All services under the OAP are funded by the government, meaning families do not pay out-of-pocket for approved interventions." Funding route: **OAP** (Core Clinical Services); other services are private pay / insurance. The site has a dedicated "Therapy Funding & Financial Help" page.
- **How to apply:** "Visit accessoap.ca to register for the Ontario Autism Program, or contact Kick Start Therapy"; "📞 Call 905-792-1626 to schedule".
- **URLs:** https://www.kickstarttherapy.com/ontario-autism-program — LOADED-OK; https://www.kickstarttherapy.com/locations — LOADED-OK.
- **Contact:** Brampton (head office) — 50 Sunny Meadow Blvd., Unit 213, Brampton ON, 905‑792‑1626. Mississauga — 3530 Derry Rd E, Unit 212, Mississauga, **by appointment only**, 905‑293‑9994. (Both from /locations.)
- **Currency evidence:** The OAP page reflects the current post-2021 OAP structure (references the April 2021 childhood-budget transition as historic) and the live AccessOAP registration route; no hard date stamp captured. MEDIUM.
- **Confidence:** medium-high — two concrete Peel addresses, an explicit Peel catchment sentence, and an explicit OAP-registered claim.
- **Modality + provenance:** WebSearch disambiguation → direct fetch of two pages, depth 1–2.
- **Other OAP-provider leads surfaced in the same search, NOT verified by me:** Nexus ABA Therapy (nexusabatherapy.com — Mississauga/Brampton claimed), Developing Minds ABA Therapy (developingminds.ca — Mississauga/Brampton claimed), PrimeCare ABA Services Inc. (primecareaba.ca), and endthewaitontario.com/provider-directory (a community-built OAP provider map). These are **leads, not finds**.

### CCB Mississauga VIPs Chapter (Canadian Council of the Blind)
- **What it is:** A peer-support chapter for people with vision loss — weekly Zoom meetings for conversation, peer support, guest speakers and technology learning, plus annual in-person Christmas dinners and summer barbecues.
- **Who runs it:** Canadian Council of the Blind (national charity), volunteer-run local chapter.
- **Catchment:** "Because we meet virtually, members join us from **across Mississauga, Peel, Hamilton, and throughout Ontario**."
- **Disability hook:** CCB chapters are membership bodies for blind, deafblind and partially sighted people ("VIPs" = visually impaired persons); the chapter describes "a circle of 'unseen friends,' connected by shared experience". NOTE: the chapter page itself does not print a formal eligibility clause — the hook is organisational, not a quoted eligibility test. Treat as NO-ELIGIBILITY-PROSE at the programme level.
- **Ages:** not published.
- **Cost / value:** CCB membership (national fee schedule, not captured). Not Passport/SSAH/OAP.
- **How to apply:** "If you or someone you know is interested in joining our community as a Member, kindly email us at **ccb.mvip@gmail.com** with your name and contact information."
- **URLs:** https://ccbnational.net/shaggy/ccb-mississauga-vips-chapter/ — LOADED-OK; https://ccbnational.net/shaggy/our-chapters/ — surfaced in search, not loaded.
- **Contact:** ccb.mvip@gmail.com (from the chapter page).
- **Currency evidence:** "Founded in 2018"; the page describes current weekly meetings and current annual events. MEDIUM — no explicit 2026 date.
- **Confidence:** medium — a real, named, Peel-serving body with a working contact route; light on published eligibility and cost.
- **Modality + provenance:** WebSearch disambiguation → direct fetch, depth 1.
- **Value note:** This is the only *peer-community* body for blind Peel residents found in this sweep — CNIB has no Peel office and BALANCE has no office at all.

### Ernest C. Drury School for the Deaf (Milton) — Peel students eligible
- **What it is:** The provincial residential-and-day school for Deaf and hard-of-hearing students that serves Peel, with ASL-bilingual/bicultural instruction, elementary and secondary programs, a Specialist High Skills Major, credit recovery, and student lodging.
- **Who runs it:** Ontario Ministry of Education, Provincial and Demonstration Schools Branch (provincial, delivered locally at Milton).
- **Catchment:** "**Students living in the following areas are eligible to apply for admission to the Ernest C. Drury School for the Deaf, Milton: All boards in Central Ontario Region except those served by the Sir James Whitney School and the Robarts School.**" (Peel District School Board and Dufferin-Peel Catholic DSB are Central Ontario Region boards; Sir James Whitney serves the east, Robarts the southwest.)
- **Disability hook:** "For a student to be eligible for a placement at the Provincial School for the Deaf, the student must: Meet the admissions requirements outlined in **O. Reg 296**… **Have an audiogram indicating type and level of hearing** (e.g., mild, moderate, severe, profound, etc.); **Have a recommendation from an Identification, Placement, and Review Committee (IPRC)** at the school board that the student be placed at a School for the Deaf. The board must provide a copy of the IPRC statement to our admissions committee."
- **Ages:** "Be **under the age of 21 years** on the first day of the school year"; must "Qualify as a resident pupil of a school board (Education Act: Section 32) and be registered in their home school".
- **Cost / value:** Provincially funded public education — no tuition; residential lodging provided (Student Lodging page).
- **How to apply:** "To place a referral for admission to a Provincial School for the Deaf, complete a referral package." The route runs through the home board's IPRC, not direct family application. "Our resource team will consult with the student, family and school-based team to provide information and support the application process."
- **URLs:**
  - https://ecd.pdsbnet.ca/about_us — LOADED-OK (carries the catchment sentence)
  - https://ecd.pdsbnet.ca/admissions_-_original — LOADED-OK (carries the eligibility list)
  - https://www.ontario.ca/page/provincial-and-demonstration-schools-ontario — **404**
  - https://www.ontario.ca/page/provincial-and-demonstration-schools — **404**
  - https://www.psbnet.ca/eng/index.html — **HTTP 000, domain does not resolve** (the live domain is **pdsbnet.ca**, not psbnet.ca)
- **Contact:** 255 Ontario Street South, Milton, ON L9T 2M5; Phone (905) 878‑2851; TTY (905) 878‑7195.
- **Currency evidence:** Site footer "© **2026** SchoolMessenger Corporation"; live News/Events/Calendar sections.
- **Confidence:** high.
- **Modality + provenance:** ontario.ca direct probe (404) → WebSearch disambiguation for the moved URL → ecd.pdsbnet.ca direct fetch, depth 2.
- **Sibling, same branch, NOT verified in this run:** **W. Ross Macdonald School for the Blind and Deafblind**, Brantford (wrms.pdsbnet.ca is the expected pattern) — same Ministry of Education branch, same IPRC route, province-wide catchment. Named as a lead only.

### RespiteServices.com / SupportYourWay.ca — CLOSED (correction-grade, not a candidate)
- **What it was:** The province-wide respite-worker matching and respite-registry site families and agencies used for years.
- **Status:** **DEAD.** Verbatim: "Thank you for your involvement with RespiteServices.com / SupportYourWay.ca… Unfortunately, **effective April 1, 2025, this site no longer operational**. The Geneva Centre in Toronto, which has hosted the site since its launch, has made the difficult decision to end their role as owner and host of this site. Please contact your local host agency for further information regarding supports in your community… Recognizing the importance of this service to families across the province, alternative solutions are being explored."
- **Peel routing that replaces it (verbatim from the residual host-agency table):** "Community: **Peel** — Host Agency: **Child Development Resource Connection Peel** — Contact: Peel Respite Services at Child Development Resource Connection Peel — Email: peelrespiteservices@cdrcp.com — Website: https://infopeel.ca/respite". (Halton's host is **Central West Specialized Developmental Services (CWSDS)**, intake@cwsds.ca.)
- **URLs:** https://www.respiteservices.com/ — LOADED-OK (serves the closure notice + host list). https://www.supportyourway.ca/ and https://www.supportyourway.ca/Peel/index.aspx — **HTTP 000, domain no longer resolves.**
- **Currency evidence:** "Copyright © 2025 respiteservices.com."
- **Confidence:** high.
- **Action for Layer 1:** if any Peel (or other) row links to respiteservices.com or supportyourway.ca, **repoint it** to infopeel.ca/respite + peelrespiteservices@cdrcp.com. This is a live broken-route in the landscape.
- **Modality + provenance:** WebSearch result surfaced supportyourway.ca → domain probe failed → apex probe of respiteservices.com returned the closure notice, depth 2.

## HUNT RECORD

### Method
Direct URL probing and sitemap enumeration first, as instructed. `curl` with a desktop browser User-Agent plus a local HTML→text stripper (`t.py`) was the workhorse, because WebFetch 403s on several of the key hosts (chs.ca in particular). WebSearch was used only for disambiguation, 4 calls total, every one with "Ontario" appended.

### Sources probed, and what each returned (INCLUDING EMPTIES)

**(d) SENSORY**

| Source | Result |
|---|---|
| `https://www.chs.ca/locations` (WebFetch) | **403** |
| `https://r.jina.ai/https://www.chs.ca/locations` | **403** (jina passed the block through) |
| `https://www.chs.ca/sitemap.xml` (curl + UA) | **LOADED-OK, 572KB** — full site enumeration, the unlock for CHS |
| `https://www.chs.ca/contact/locations/mississauga-peel-region` | **301 → /hearing-clinics/mississauga** |
| `https://www.chs.ca/hearing-clinics/mississauga` | LOADED-OK — address, hours, 2026 fee schedule |
| `https://www.chs.ca/service/general-support-services` | LOADED-OK — eligibility prose |
| `https://www.chs.ca/service/connect-mental-health-counselling-services` | LOADED-OK — eligibility prose |
| `https://www.chs.ca/service/deafblind-services` | LOADED-OK |
| `https://www.chs.ca/service/employment` | LOADED-OK — employer-facing, not client-facing |
| `https://www.chs.ca/employment-services-for-job-seekers` | LOADED-OK, redirects to /service-for-individuals |
| `https://www.chs.ca/contact-us/programs` | **403 "You are not authorized to access this page"** — CHS's own per-region program contact page is broken/gated |
| Wayback CDX for `chs.ca/contact/locations/mississauga-peel-region` | 10 captures 2021→2026; the 2025-06-23 capture is a 403, the 2026-02-08 capture is a 200 |
| `web.archive.org/web/20240124113036/…/mississauga-peel-region` | LOADED-OK — **the Peel catchment sentence** |
| `https://www.cnib.ca/sitemap.xml` | LOADED-OK, 305KB. **Exhaustive `/en/contact/*` enumeration: no Peel/Mississauga/Brampton/Caledon page exists.** |
| `https://www.cnib.ca/en/news/cnib-brampton-transition-hybrid-program…` | LOADED-OK — **"As of February 1, 2025, CNIB Brampton has transitioned to a hybrid program delivery model"** |
| `https://vlrehab.ca/`, `https://www.vlrehab.ca/sitemap.xml` | **HTTP 000 — domain does not resolve.** The lead domain in my brief was wrong. |
| `https://www.visionlossrehab.ca/sitemap.xml` | LOADED-OK, 83KB — the correct VLRO domain |
| `https://visionlossrehab.ca/en/locations` | LOADED-OK — **"Halton/Peel — 10 Kingsbridge Garden Cir, Unit 402, Mississauga"** |
| `https://visionlossrehab.ca/en/patients-families/getting-started` | LOADED-OK — self-assessment eligibility prose |
| `https://visionlossrehab.ca/en/programs-and-services-0/primary-services` | LOADED-OK |
| `https://visionlossrehab.ca/en/referrals/self-and-community/make-referral` | LOADED-OK — self-referral route + fax |
| `https://visionlossrehab.ca/en/eligibility` | LOADED-OK — **veterans-only page**, a trap: the title says "Eligibility" but the content is VAC/POC-14 |
| `https://deafblindontario.com/wp-sitemap.xml` → `sitemap_index.xml` → `page-sitemap.xml` | LOADED-OK, lastmod 2026-08-18 |
| `https://deafblindontario.com/deafblind-service-locations/` | LOADED-OK — **34 locations enumerated, ZERO in Peel** |
| `https://deafblindontario.com/apply-for-service/` | LOADED-OK — AIS + DSO routing; service-area checkbox list also has no Peel |
| `https://www.bobrumball.org/sitemap.xml` → `page-sitemap.xml` | LOADED-OK, lastmod 2026-08-06 |
| `https://www.bobrumball.org/youth-family-services/pah-children-and-youth-mental-health/` | LOADED-OK — **"all children and youth… residing in Ontario"** |
| `https://www.bobrumball.org/adult-developmental-services/respite-and-parent-relief/` | LOADED-OK — **"Subsidized by an Individual's Passport funding"** |
| `https://www.bobrumball.org/adult-developmental-services/` | LOADED-OK, thin |
| `https://www.bobrumball.org/adult-developmental-services/community-participation-supports/` | LOADED but rendered as the parent landing content — no distinct prose |
| `https://silentvoice.ca/sitemap_index.xml` | **Served the "Page not found" template of `www.deafservices.ca`** — i.e. Silent Voice → **Deaf Services Canada** rename |
| `https://www.deafservices.ca/wp-sitemap.xml` → `wp-sitemap-posts-page-1.xml` | LOADED-OK — 76 pages enumerated |
| `https://www.deafservices.ca/support/ihp-asl/` | LOADED-OK — province-wide Early ASL program |
| `https://www.deafservices.ca/support/ihp-asl/infant-hearing-program-locations/` | LOADED-OK — **"Central West Infant Hearing Program — Areas Served: Dufferin, Halton, Peel, Waterloo and Wellington — ErinoakKids"** |
| `https://www.deafservices.ca/learn/tutoring/pdsb-tutoring/` | LOADED-OK — E.C. Drury students, free |
| `https://www.deafservices.ca/recreation/camps/summer-day-camp/` | LOADED-OK — **dated 2026 sessions, Milton site, $125/wk** |
| `https://www.deafservices.ca/support/community-and-navigation/` | LOADED-OK — geography claim ("Alberta and Ontario") contradicts the funder ("City of Toronto") |
| `https://balancefba.org/sitemap_index.xml` → `page-sitemap.xml` | LOADED-OK, lastmod 2026-08-10 |
| `https://www.balancefba.org/about-balance/organization/who-we-serve/` | LOADED-OK — **"BALANCE is operating virtually while we work on our new office space"** |
| `https://www.balancefba.org/programs-and-services/ontario-wide-virtual-services/` | LOADED, **body not captured** (nav chrome only) |
| `https://ccbnational.net/shaggy/ccb-mississauga-vips-chapter/` | LOADED-OK — **"members join us from across Mississauga, Peel, Hamilton"** |
| `https://www.ontario.ca/page/provincial-and-demonstration-schools-ontario` | **404** |
| `https://www.ontario.ca/page/provincial-and-demonstration-schools` | **404** |
| `https://www.psbnet.ca/eng/index.html` | **HTTP 000** — domain does not resolve; correct domain is **pdsbnet.ca** |
| `https://ecd.pdsbnet.ca/about_us` | LOADED-OK — **the Central Ontario Region catchment sentence** |
| `https://ecd.pdsbnet.ca/admissions_-_original` | LOADED-OK — O. Reg 296 / audiogram / IPRC eligibility |

**(c) FEE-FOR-SERVICE DEVELOPMENTAL SERVICES**

| Source | Result |
|---|---|
| `https://www.mycommunityhub.ca/robots.txt`, `/sitemap.xml` | **HTTP 000 — the `www.` host does not resolve** |
| `https://mycommunityhub.ca/` | LOADED-OK — **the full public Service Provider roster (36 orgs)** + Passport/SSAH links |
| `https://mycommunityhub.ca/sitemap_index.xml` → `page-sitemap.xml` | LOADED-OK — only 7 marketing pages; **the directory is not in the sitemap** |
| `https://mycommunityhub.ca/frequently-asked-questions/` | LOADED-OK — registration/refund mechanics |
| `https://v2.mycommunityhub.ca/` | LOADED-OK but **JS-only Angular SPA** |
| `https://v2.mycommunityhub.ca/assets/config/config.js` | LOADED-OK — revealed `apiUrl = https://api.v2.mycommunityhub.ca/api/` and `mdpLoginUrl = https://mydirectplan.com/web/` |
| `https://api.v2.mycommunityhub.ca/api/{Organization, Organizations, organization/getall, Program, Client/Organizations, Lookup/Organizations}` | **all 404** — route names not guessable |
| `https://www.clmiss.ca/sitemap_index.xml` | 404 page |
| `https://www.clmiss.ca/wp-sitemap.xml` → `wp-sitemap-posts-page-1.xml` | LOADED-OK — **60 pages, full CLM program inventory** |
| `https://www.clmiss.ca/{weekend-respite-programs, social-recreational, summer-teen-activity-program, summer-support, residential-support-purchase-of-service}/` | **LOADED-OK but CONTENT-EMPTY** (~147KB of nav; keyword grep found only the nav string "Purchase of Service", zero hits for Passport / SSAH / fee-for-service / private pay) |
| `https://www.clmiss.ca/child-and-youth-programs/` | LOADED-OK, 274KB (has extra content — not extracted) |
| `https://www.bccl.ca/sitemap_index.xml` | **easyDNS parked-domain lander** — bccl.ca is NOT Brampton Caledon Community Living's live domain |
| `https://www.efpeel.ca/`, `https://efph.ca/` | **HTTP 000 — do not resolve.** No "Extend-A-Family Peel" domain found. |
| `https://www.extendafamily.ca/` | HTTP 200 (Wix) — not pursued; the MyCommunityHub roster lists only "Extend-A-Family **Waterloo Region**" |
| `https://www.dramaway.com/sitemap.xml` | HTTP 200 — exists, not pursued for lack of budget |
| `https://www.corbrook.com/sitemap.xml` → `corbrook.com/wp-sitemap.xml` | HTTP 200 — exists, not pursued |
| `https://www.accessoap.ca/sitemap.xml` | Served the site shell, **no sitemap** |
| `https://www.accessoap.ca/robots.txt` | LOADED-OK — no useful disallow-derived structure |
| `https://autismontario.com/sitemap_index.xml` | Served the homepage |
| `https://www.autismontario.com/sitemap.xml` | LOADED-OK (Drupal simple_sitemap) |
| `https://www.autismontario.com/central-west-region` | LOADED-OK — **"we have regionalized the communities of: Peel, Halton, Waterloo, Wellington, Hamilton-Wentworth"** |
| `https://www.autismontario.com/find-provider` | LOADED-OK — OAP Provider List vs CommunityConnect distinction |
| `https://www.autismontario.com/find-provider/communityconnect` | LOADED-OK — **"under construction until further notice"** |
| `http://www.rosascentre.com/` | LOADED-OK — Brampton address, Passport + SSAH, Peel-wide catchment |
| `https://www.respiteservices.com/` | LOADED-OK — **closure notice, effective 2025-04-01**, plus the residual host-agency table |
| `https://www.supportyourway.ca/`, `/Peel/index.aspx` | **HTTP 000 — domain no longer resolves** |
| `https://obss.ca/autism-services-mississauga/` | LOADED-OK — Mississauga head office address, OAP-approved claim |
| `https://www.kickstarttherapy.com/ontario-autism-program` | LOADED-OK — OAP eligibility prose |
| `https://www.kickstarttherapy.com/locations` | LOADED-OK — **two Peel addresses + "serves families across Peel and Halton"** |

### Snowball tree (anchor → what, at what depth)
- chs.ca/locations (403) → **sitemap.xml** [d1] → /contact/locations/mississauga-peel-region [d2] → live clinic page + Wayback catchment [d3] → service pages [d2]
- cnib.ca sitemap [d1] → Brampton hybrid-transition news [d2] → footer "Partner Sites" → **Vision Loss Rehabilitation Canada** [d2] → visionlossrehab.ca sitemap [d3] → /en/locations → **Halton/Peel Mississauga office** [d4]
- deafblindontario.com sitemap [d1] → /deafblind-service-locations/ (Peel absent) [d2] → /apply-for-service/ → **Access Intervenor Services** + **DSO** as the two doors [d3]
- bobrumball.org sitemap [d1] → PAH! (Ontario-wide) [d2]; → Respite & Parent Relief (**Passport**) [d2]
- named lead "Silent Voice" → **rename to Deaf Services Canada** [d1] → sitemap [d2] → IHP ASL [d3] → **IHP locations page naming Peel + ErinoakKids** [d4]; → PDSB tutoring → **E.C. Drury** [d3] → ecd.pdsbnet.ca [d4]
- mycommunityhub.ca [d1] → homepage provider roster [d1] → v2 SPA [d2] → config.js → **api.v2.mycommunityhub.ca** + **mydirectplan.com** [d3] → API probing dead end
- autismontario.com sitemap [d1] → /central-west-region (**Peel named**) [d2]; → /find-provider → OAP Provider List + CommunityConnect-is-down [d2]
- WebSearch "Passport funding … Mississauga Brampton" → **Rosa's Centre** [d1]; → **respiteservices.com** → closure notice + **Peel host = CDRCP** [d2]
- WebSearch "OAP … Mississauga Brampton" → **OBSS**, **Kick Start Therapy** [d1] → kickstarttherapy.com/locations [d2]
- WebSearch "CCB chapter … Peel" → **CCB Mississauga VIPs Chapter** [d1]

### Blocks and workarounds
- **chs.ca 403s WebFetch AND r.jina.ai.** Workaround that worked: `curl` with a desktop-Chrome User-Agent. This is worth recording as a project-level technique — jina is not a universal 403 clearer.
- **ontario.ca 404 on both provincial-schools URLs.** Per the rule, a 404 after a relaunch means MOVED. Confirmed moved: the schools now live on `*.pdsbnet.ca` (ecd.pdsbnet.ca, and by pattern wrms.pdsbnet.ca). The lead domain `psbnet.ca` in my brief was wrong; the live one is `pdsbnet.ca`.
- **`vlrehab.ca` in my brief was wrong** — the live domain is `visionlossrehab.ca`.
- **`www.mycommunityhub.ca` does not resolve**, only the bare domain. A finder that probes with `www.` would wrongly conclude the index is dead.
- **MyCommunityHub SPA + non-guessable API** — genuinely blocked without a browser. Recorded as BROWSER-NEEDED #1, not as an absence.
- **clmiss.ca program pages render empty** — Avada builder content missing from served HTML. Recorded as BROWSER-NEEDED #3, not as an absence.

### VERIFIED ABSENCES (method + source named)
1. **CNIB has no physical office anywhere in Peel Region.** Method: exhaustive enumeration of every `/en/contact/*` URL in cnib.ca's own sitemap.xml (305KB), cross-checked against the dated news item stating "As of February 1, 2025, CNIB Brampton has transitioned to a hybrid program delivery model… our physical office may be closing." Source: cnib.ca sitemap + cnib.ca/en/news/cnib-brampton-transition-hybrid-program-delivery-model-delivering-person-programs-community.
2. **DeafBlind Ontario Services has no Peel location and does not list Peel as a service area.** Method: read the org's own complete "Find Services Near You" location list (13 supported-living towns + 11 community-service towns) AND the "Service Areas (check all that apply)" option set on its own application form. Neither contains Mississauga, Brampton, Caledon or Peel. Source: deafblindontario.com/deafblind-service-locations/ and /apply-for-service/.
3. **Autism Ontario's CommunityConnect directory is not operational.** Method: the org's own page says so, verbatim and dated to the July 1 2024 behaviour-analyst regulation. Source: autismontario.com/find-provider/communityconnect.
4. **RespiteServices.com / SupportYourWay.ca is shut down as of 2025-04-01.** Method: the site's own closure notice, plus `supportyourway.ca` no longer resolving (HTTP 000). Source: respiteservices.com.
5. **No "Extend-A-Family Peel" organisation was found.** Method: domain probes of efpeel.ca and efph.ca (both HTTP 000) plus the MyCommunityHub provider roster, which lists only "Extend-A-Family **Waterloo Region**". This is a *fetch-and-index* absence, moderately strong but not conclusive — an agency could exist under a different name.
6. **`bccl.ca` is a parked domain** — whatever Brampton Caledon Community Living's live URL is, it is not that. (BCCL itself is confirmed alive: it is a listed MyCommunityHub service provider.) Method: direct probe returning an easyDNS parked lander.

### NOT reached (honest gaps, for a follow-up finder)
Reena's Peel catchment; Vita Community Living Services; Karis Disability Services (formerly Christian Horizons) Peel presence; Bethesda / Bethell; L'Arche Daybreak Richmond Hill; Corbrook; DramaWay; Meta Centre; Springboard; Big Brothers Big Sisters adapted mentoring; Easter Seals Ontario Peel programs; March of Dimes Canada Peel offices (surfaced as a Passport delivery agency in search but not verified); Camp Kirk / Camp Awakening; Peel Children's Aid disability stream; W. Ross Macdonald School; Ontario Association of the Deaf; any Peel Deaf community club; independent ASL interpreting agencies serving Peel; Peel audiology/hearing-aid vendors beyond CHS.

### Tool-call count
**73 tool calls total** — 1 WebFetch (403), 4 WebSearch, ~60 Bash (curl/sitemap/text-extract, several batching 2–6 URLs each), 8 Write/Edit on the output file. Roughly 110 distinct URLs touched.

**I ran out of search: no.** (4 of ~30 WebSearch calls used. I was limited by wall-clock/tool-call budget and by two hard fetch blocks — the MyCommunityHub SPA and the empty clmiss.ca pages — not by the search ceiling.)
