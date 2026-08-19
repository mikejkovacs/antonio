# FINDER 06 SUB-AGENT B — Peel — (c) Fee-for-service developmental-services layer + (d) Deaf/HoH/Blind/Low-vision/Deafblind

STATUS: IN PROGRESS (re-saved as work proceeds)

## BROWSER-NEEDED
(pending — see end)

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

## HUNT RECORD
(in progress — see end of file)
