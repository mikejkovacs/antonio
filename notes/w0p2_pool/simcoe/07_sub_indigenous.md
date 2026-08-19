# FINDER 07 — SUB-AGENT A: INDIGENOUS AXIS — County of Simcoe (+ Barrie, Orillia)

STATUS: COMPLETE — 2026-08-19

## BASELINE
`grep -oih "indigenous|first nation|métis|metis|beausoleil|friendship centre|aboriginal|anishina|native " data/*.csv`
→ 13× "native " (all inside "alternative"), 6× "First Nation" (incidental prose), 1× "Indigenous" (incidental prose).
**No Indigenous ENTITY is carried anywhere in Layer 1.** Axis confirmed empty. Every candidate below is net-new.

---

## CANDIDATES

### Beausoleil First Nation — Jordan's Principle Navigator
- **What it is:** A named, in-community navigator who builds and submits Jordan's Principle applications to Indigenous Services Canada for BFN children — including for medical equipment, special education, mental health and recreational therapy.
- **Who runs it:** Beausoleil First Nation (First Nation band government), Christian Island / Chimnissing, in the Township of Tiny, County of Simcoe. LOCAL DELIVERY AGENT for a federal principle — the federal programme itself is out of scope, this navigator post is not.
- **Catchment:** source's words — "it applies to all First Nations children whether they live on or off-reserve." The navigator self-describes as "Beausoleil First Nation's Jordan's Principle Navigator."
- **Disability hook:** VERBATIM — "The Navigators' role is to help identify barriers and bridge any gaps when it comes to accessing services, supports, and acquiring products that meet the needs of our younger generations. I work with individuals and/or families who have Education, Health and Social related requests... Areas covered include: Mental Health / Cultural products, supports and services / Special Education / Recreational therapy / Medical equipment / and more…"
- **Ages:** children/youth ("our younger generations"); Jordan's Principle is under 18 (ISC rule, not stated on this page).
- **Cost / value:** no fee stated; the funding is the ISC determination. "Every situation is different, and all requests are evaluated by Indigenous Services Canada on a case-by-case basis."
- **How to apply:** contact the Navigator directly; she "will do my best to explain the application process, compile supporting information, submit applications, connect families with appropriate service providers."
- **URLs:** parent https://www.chimnissing.ca/ LOADED-OK (200) · child https://www.chimnissing.ca/jp.html LOADED-OK (200)
- **Contact:** Rebecca Monague, Jordan's Principle Navigator, Christian Island ON · rebecca.monague@bfhc.ca · 705-247-2955 — all from /jp.html. Backstop on the same page: Jordan's Principle Call Centre 1-855-JP-CHILD (1-855-572-4453).
- **Currency evidence:** the parent site carries notices dated 08112026 (fares), 06252026 (public works), DUNES-JULY-2026, FERRY-SCHEDULE-2026 — i.e. content posted 8 days before this sweep. Named incumbent with an active address.
- **Confidence:** HIGH — quoted eligibility prose, named person, live parent+child, dated site.
- **Modality + provenance:** direct URL probe of chimnissing.ca root → href harvest of the nav (no sitemap exists) → `jp.html` spotted by filename. Zero WebSearch calls.

### Beausoleil First Nation — Circle of Care (home and community care)
- **What it is:** BFN's integrated home-and-community-care programme — home nursing, personal support, homemaking, home maintenance, nurse practitioner, social worker — run out of the Beausoleil Family Health Centre with a single intake worker and a case manager.
- **Who runs it:** Beausoleil Family Health Centre, Beausoleil First Nation (First Nation band government / band health centre).
- **Catchment:** source's words — "accessible to all Edbendaazigig of Beausoleil First Nation in need of those services"; it serves "the residents of Beausoleil First Nation and its community members."
- **Disability hook:** VERBATIM — the programme "aims to preserve and maximize the ability for the Edbendaazigig to remain as independent as long as possible at home in their own community"; it will "promote wellness to prevent or delay the need for institutional care." Service list with eligibility attached: "Home Care Nursing (all ages) — Usually requested by CCAC"; "Personal Support Work/Homemaking/Home Maintenance Work — Only those eligible based on medical and financial assessments"; "Meals on Wheels (only those eligible based on medical and [financial assessments])".
- **Ages:** Home Care Nursing is stated "(all ages)" — this is the in-scope (0–65) stream. Aging at Home and Day Services are stated "(ages 55 and over)" — partly out of the V1 65+ exclusion but 55–65 is in.
- **Cost / value:** not published.
- **How to apply:** source's words — "All services can now be accessed with one quick phone call to the intake worker. She will begin the formal process and each request will be referred immediately to the Case Manager at the Beausoleil Family Health Centre. The Case Manager will follow up within 48 hours after the initial contact and appointments will be scheduled to complete the application and/or assessment to determine the needs of service and eligibility."
- **URLs:** parent http://www.bfhc.ca/index.html LOADED-OK (200, **plain HTTP only**) · child http://www.bfhc.ca/circle.html LOADED-OK (200). **HTTPS on this host FAILS** — `https://www.bfhc.ca/` returns curl 000 and jina reports `net::ERR_SSL_VERSION_OR_CIPHER_MISMATCH`. DNS resolves (69.156.240.29). This is a server TLS misconfiguration, not a dead site.
- **Contact:** Beausoleil Family Health Centre, 156 Mkade Kegwin Miikan, Christian Island ON L9M 0A9 · 705-247-2035 · bfhc@bfhc.ca — from bfhc.ca/index.html.
- **Currency evidence:** WEAK-MEDIUM. index/medtrans/serviceprov/addictions/telemed all state "Site Updated: March 9, 2023"; circle.html and chr.html still say "Latest news: August 2011". The programme-restructure prose is dated "As of April 1, 2010". **BUT** the health centre is demonstrably live: the BFN Jordan's Principle page (updated site, Aug 2026 notices) publishes a working `@bfhc.ca` staff email, and serviceprov.html (2023) names a current clinician roster.
- **Confidence:** MEDIUM — eligibility prose is quoted and unambiguous, but the operational detail is 2023-stale on a 2010-era page. The programme's existence is high-confidence; the service list needs a phone re-verify before shipping.
- **Modality + provenance:** chimnissing.ca nav linked out to `http://www.bfhc.ca` → plain-HTTP href harvest → per-page fetch. Found only because I dropped to HTTP after HTTPS failed.

### Beausoleil Family Health Centre — allied-health clinic roster (Circle of Care visiting providers)
- **What it is:** A standing roster of visiting clinicians bookable on-reserve through Circle of Care — chiropodist, pedorthist, foot care nurse, physiotherapist, paediatric nurse, registered psychotherapist, BSW/RSW social worker, paediatric dentist, phlebotomist, plus a dialysis driver.
- **Who runs it:** Beausoleil Family Health Centre (BFN band health centre).
- **Catchment:** Beausoleil First Nation community members (per the Circle of Care page it sits under).
- **Disability hook:** NO-ELIGIBILITY-PROSE on the roster page itself — it is a booking directory. It qualifies only as the delivery vehicle for Circle of Care above. Relevance is the *modality* (rehab + mental-health clinicians delivered on-island, removing the ferry barrier), not stated disability eligibility.
- **Ages:** not stated; paediatric nurse and paediatric dentist listed, so children served.
- **Cost / value:** not published.
- **How to apply:** three named booking routes — Circle of Care, the Community Health Representative (Rebecca Marchildon), the receptionist, or the Oral Health Educator (Shawna Sandy), depending on clinician.
- **URLs:** http://www.bfhc.ca/serviceprov.html LOADED-OK (200, plain HTTP) · http://www.bfhc.ca/circle.html LOADED-OK
- **Contact:** 705-247-2035 (Rebecca Marchildon ext. 328, rmarchildon@chimnissing.ca) — from bfhc.ca/chr.html.
- **Currency evidence:** "Site Updated: March 9, 2023" on serviceprov.html with a named clinician list.
- **Confidence:** LOW-MEDIUM as a standalone row; better folded into Circle of Care. No disability eligibility prose.
- **Modality + provenance:** same HTTP href harvest.

### Beausoleil First Nation — Medical Transportation
- **What it is:** Band-run driver service taking BFN members off Christian Island to medical appointments, including to the GTA, with a dedicated dialysis driver.
- **Who runs it:** Beausoleil Family Health Centre / Beausoleil First Nation.
- **Catchment:** source's words — "To transport Beausoleil First Nation community members to medical appointments."
- **Disability hook:** VERBATIM destination list — "Physicians, Specialists / Dental/Dental Surgeons / Optometrists / Psychotherapy / Hospital or Health Facility / Traditional Healers", and serviceprov.html names "Laura King - Dialysis Driver". Transport-to-treatment for an island community with a ferry dependency; the dialysis post is the explicit chronic-condition hook. Not a disability-eligibility test as such.
- **Ages:** not stated.
- **Cost / value:** no fee published; "Courtesy prescription pickups" included.
- **How to apply:** "By calling Medical Transportation Coordinator 48 hours in advance with your medical appointment information." Service runs "Monday to Thursday."
- **URLs:** http://www.bfhc.ca/medtrans.html LOADED-OK (200, plain HTTP)
- **Contact:** Ursula Copegog, Medical Transportation Coordinator, (705) 247-2035 ext. 332, ursula@chimnissing.ca — from medtrans.html.
- **Currency evidence:** "Site Updated: March 9, 2023"; named incumbent with a live @chimnissing.ca address (that domain is actively maintained — Aug 2026 notices).
- **Confidence:** MEDIUM — clear service, named contact, 2023 page.
- **Modality + provenance:** HTTP href harvest of bfhc.ca.

### Beausoleil First Nation — Telemedicine Site
- **What it is:** An on-island videoconference clinic letting BFN members see off-island specialists without travelling, established 2005 with Health Canada funding.
- **Who runs it:** Beausoleil Family Health Centre.
- **Catchment:** Christian Island / BFN community.
- **Disability hook:** VERBATIM specialist list — "Endocrinologist / Neurologist / Pediatrics / Psychiatry / Surgeries / Speech Therapy / Respirology / Dermatology"; session topics include "Diabetes Education Session / Mental Health / Prenatal Sessions". Neurology, psychiatry and speech therapy are the in-scope hooks. Not an eligibility test.
- **Ages:** not stated; paediatrics listed.
- **Cost / value:** no fee published; "We will even come to pick you up and remind you of your appointment."
- **How to apply:** "Tell your physician that you wish to make an appointment through Telehealth... come by and get a referral form from the Telemedicine Site Coordinator at the Health Centre and bring it back signed."
- **URLs:** http://www.bfhc.ca/telemed.html LOADED-OK (200, plain HTTP)
- **Contact:** 156 Mkade Kegwin Miikan, Christian Island ON L9M 0A9, 705-247-2035 — from telemed.html.
- **Currency evidence:** "Site Updates: March 9, 2023".
- **Confidence:** MEDIUM — service described in operational detail; page is 2023.
- **Modality + provenance:** HTTP href harvest of bfhc.ca.

### Beausoleil First Nation — Addictions and Mental Health Program
- **What it is:** BFN's on-reserve mental-health and addictions programme — intake, assessment, referral, and wrap-around support before/during/after residential treatment, delivered with traditional counsellors and healers.
- **Who runs it:** Beausoleil Family Health Centre.
- **Catchment:** source's words — "Beausoleil First Nation Community members".
- **Disability hook:** VERBATIM — "The Addictions and Mental Health Programs provide individual intake, mini assessments, referrals and support for Beausoleil First Nation Community members before during and after attending a treatment centre." Also covers behavioural addictions: "the substitution of one addiction to another addiction (gambling, sex, and smoking)."
- **Ages:** not stated.
- **Cost / value:** not published.
- **How to apply:** "For more information please contact the Beausoleil Family Health Centre at 705-247-2035."
- **URLs:** http://www.bfhc.ca/addictions.html LOADED-OK (200, plain HTTP)
- **Contact:** 705-247-2035 — from addictions.html.
- **Currency evidence:** "Site Updated: March 9, 2023".
- **Confidence:** MEDIUM.
- **Modality + provenance:** HTTP href harvest of bfhc.ca.

### Beausoleil First Nation — Child and Family Services (Family Well-being + Youth Programming)
- **What it is:** BFN's in-community child, youth and family service unit — a Family Wellbeing Worker, a Band Representative (the child-welfare advocacy role), and a staffed Youth Centre.
- **Who runs it:** Beausoleil First Nation.
- **Catchment:** BFN community, Christian Island.
- **Disability hook:** NO-ELIGIBILITY-PROSE. The page is a staff directory plus two programme names ("Family Well-being Program", "Youth Programming") with no service or eligibility description. It is in the report as the correct *front door* for a BFN family, and as the Band Representative contact — not as a disability programme.
- **Ages:** children and youth; not numerically specified.
- **Cost / value:** not published.
- **How to apply:** phone or email the named workers.
- **URLs:** https://www.chimnissing.ca/famserv.html LOADED-OK (200)
- **Contact:** 36 Zhingwak Miikaan, Christian Island ON L9M 0A9 · (705) 247-2175 · Youth Centre 100 O'Gemaa Miikan 705-247-2455 · Nina Assance (Family Wellbeing Worker) nina.assance@chimnissing.ca · Rebecca Lewis (Band Representative) rlewis@chimnissing.ca — from famserv.html.
- **Currency evidence:** "Download our calendar of events for 2026!" on the page; the Child & Family Services Coordinator post is shown "Vacant" — i.e. actively maintained staffing.
- **Confidence:** MEDIUM for existence/contact, LOW as a disability row (no eligibility prose).
- **Modality + provenance:** chimnissing.ca href harvest.

### Enaahtig Healing Lodge and Learning Centre — Community Mental Health and Addictions Outreach Services
- **What it is:** Indigenous-led mobile mental-health and addictions service — counselling, psychotherapy, case management, assessment, system navigation — delivered in office, at home, or anywhere in the community.
- **Who runs it:** Enaahtig Healing Lodge and Learning Centre (Indigenous non-profit; Victoria Harbour / Tay Township area, Simcoe County).
- **Catchment:** source's words — "Services are available in office at home or in the community. Service providers will travel to the individual at a suitable location that works best for them." Offered "to Indigenous individuals and their families."
- **Disability hook:** VERBATIM — "Child and Youth Mental Health and Addictions Case Management"; "Counselling and Psychotherapy"; "Screening and Comprehensive Assessments"; and the stated client groups: "Families affected by mental health challenges. / Persons affected by Concurrent Disorders (a number of different mental health challenges at the same time; i.e. someone affected by a mental illness and a substance abuse problem). / Children, youth and adults needing aftercare." Also "Homelessness support" and "Opioid addiction management".
- **Ages:** children, youth and adults, all named on the page. Not numerically bounded.
- **Cost / value:** not published (Indigenous community mental-health services of this type are normally no-fee; the page does not say so — do not assert it).
- **How to apply:** an "Initial Contact Package (ICP)" is published on the page as a downloadable document, plus a "Learn More About Our Outreach Programs" web enquiry form (first name / last name / email / phone).
- **URLs:** parent https://www.enaahtig.ca/ LOADED-OK (200, redirects from enaahtig.ca) · child https://www.enaahtig.ca/services LOADED-OK (200)
- **Contact:** not on /services — the site publishes a /locations page and web forms instead. **CONTACT NOT YET CAPTURED — see hunt record.**
- **Currency evidence:** the Wix sitemap index reports `pages-sitemap.xml` lastmod **2025-03-07 for events and 2026-08-18 for pages** — the pages sitemap was regenerated the day before this sweep. Caveat: the page still carries COVID-era text ("In response to the COVID-19 pandemic, we have altered program dates").
- **Confidence:** HIGH on service + eligibility prose; MEDIUM overall pending a published phone number.
- **Modality + provenance:** direct URL probe → /sitemap.xml → Wix sitemapindex → pages-sitemap.xml → /services. Zero WebSearch.

### Enaahtig Healing Lodge — Indigenous Youth Healing Lodge (residential)
- **What it is:** A 7-bed residential healing lodge for Indigenous youth, with individual counselling, equine-assisted learning and high-school education credits.
- **Who runs it:** Enaahtig Healing Lodge and Learning Centre.
- **Catchment:** Indigenous youth; geography not bounded on the page (Enaahtig is Simcoe-based and its justice programmes are explicitly Simcoe County — see below).
- **Disability hook:** VERBATIM — "All programming is traditionally focused and guided by Indigenous psychology principles... supported by staff trained in Trauma Informed Care." Programme content: "Individual counselling sessions / Equine Assisted Learning / Education credits."
- **Ages:** PUBLISHED — Youth Wellness Program "Ages 15-18", 4-week duration, voluntary, group-based, co-ed. Youth Cultural Connection Program "Ages 13-15", 1-week duration.
- **Cost / value:** not published.
- **How to apply:** voluntary self/family referral via the Initial Contact Package and the enquiry form.
- **URLs:** https://www.enaahtig.ca/services LOADED-OK (200)
- **Contact:** see above — not published on /services.
- **Currency evidence:** pages-sitemap lastmod 2026-08-18.
- **Confidence:** MEDIUM-HIGH — explicit ages, bed count, programme structure; no contact or fee.
- **Modality + provenance:** Wix sitemap enumeration.

### Enaahtig Healing Lodge — North Healing Lodge (adult and family residential)
- **What it is:** Residential land-based healing programmes for adults and families on the French River (outside Simcoe), run by a Simcoe-based Indigenous organisation.
- **Who runs it:** Enaahtig Healing Lodge and Learning Centre.
- **Catchment:** not geographically bounded on the page. **The lodge is located outside Simcoe (French River) but the operator is in Simcoe** — this is a Simcoe organisation's out-of-county facility, the inverse of the usual catchment case.
- **Disability hook:** VERBATIM — Adult Trauma Program: "Safely process past trauma / Support healing from adverse life experiences / Learn healthy coping tools and self-care skills". Adult Wellness Program: "Beginning path of healing from adverse life experiences / Explore wellness management skills". Trauma/mental-health, no diagnostic eligibility test.
- **Ages:** adults; family programme is mixed-age. Not numerically stated.
- **Cost / value:** not published.
- **How to apply:** "Program suitability will be determined on a case-by-case basis. It is recommended that participants attend the Adult Wellness Program before attending the Adult Trauma Program or Family Program." Durations: Wellness 1 week, Trauma 2 weeks, Family 1 week. All "Voluntary (not court-ordered)".
- **URLs:** https://www.enaahtig.ca/services LOADED-OK (200)
- **Contact:** not published on /services.
- **Currency evidence:** pages-sitemap lastmod 2026-08-18. **Caveat:** this section still says "In response to the COVID-19 pandemic, we have altered program dates... this has resulted in some delays and a waitlist being created" — stale text; waitlist status unverified.
- **Confidence:** MEDIUM — real published programme structure, but the currency signal is a sitemap date over visibly stale copy.
- **Modality + provenance:** Wix sitemap enumeration.

### Enaahtig Healing Lodge — Gladue Aftercare / Indigenous Peoples' Court support (Simcoe County)
- **What it is:** Court navigation and case management for Indigenous people with matters in Simcoe County courts, including support through the Indigenous Peoples' Court.
- **Who runs it:** Enaahtig Healing Lodge and Learning Centre — Community Justice Centre.
- **Catchment:** VERBATIM and unusually explicit — "All self-identified Indigenous youth and adults with matters in Simcoe County courts"; "The IPC is available in Midland, Orillia, Collingwood and Barrie and all Bradford matters can be referred to Barrie upon request."
- **Disability hook:** PARTIAL. The Release from Custody stream states an explicit mental-health eligibility: VERBATIM — "Eligibility for Indigenous individuals is someone who is over the age of 18 who has mental health or substance use related issues and are currently incarcerated." That single stream is in scope. Gladue Aftercare and the IPC themselves have NO-ELIGIBILITY-PROSE tying them to disability.
- **Ages:** Release from Custody "over the age of 18"; Indigenous Youth Attendance Program "ages 12-17 years old" and "Youth must currently be on a probation order."
- **Cost / value:** not published.
- **How to apply:** Release from Custody — "Referrals can be made through the C.N.C.C Discharge Planning Committee or by self-referral." Court Diversion — via the court/Justice Worker; "Clients must consent to being diverted and attend all recommended programming."
- **URLs:** https://www.enaahtig.ca/services LOADED-OK (200)
- **Contact:** not published on /services.
- **Currency evidence:** pages-sitemap lastmod 2026-08-18; the page describes "Our new office location".
- **Confidence:** MEDIUM for the Release-from-Custody stream (quoted mental-health eligibility, quoted Simcoe catchment); LOW for the rest as disability rows.
- **Modality + provenance:** Wix sitemap enumeration.

### Barrie Native Friendship Centre — Life Long Care  ★ TOP FIND
- **What it is:** A friendship-centre programme providing care and coordination for urban Indigenous people living with disabilities, of any age, in Barrie.
- **Who runs it:** Barrie Native Friendship Centre (urban Indigenous non-profit; OFIFC member centre), 175 Bayfield Street, Barrie.
- **Catchment:** BNFC's stated reach — "to improve the quality of life for all Indigenous / Métis people in the area, regardless of legal definition." Urban Barrie; no residency test published.
- **Disability hook:** VERBATIM, and it is the cleanest disability-eligibility sentence found on this whole axis — **"The Life Long Care program provides care and services to all ages with physical disabilities, health issues, developmental disabilities, and who are frail and/or elderly. This program assists participants in stabilizing well-being through wholistic short or long term approach; incorporating the physical, mental, emotional, and spiritual aspects of life."**
- **Ages:** "all ages" — explicitly stated. Squarely inside the 0–65 population.
- **Cost / value:** not published; friendship-centre programmes of this class are normally no-fee. Do not assert.
- **How to apply:** contact the named Program Coordinator directly, or the centre's main line.
- **URLs:** parent https://www.barrienfc.ca/ LOADED-OK (200) · parent https://www.barrienfc.ca/about/ LOADED-OK (200) · child https://www.barrienfc.ca/program/life-long-care/ LOADED-OK (200)
- **Contact:** Evelyn Schleihauf, Life Long Care Program Coordinator · (249) 288-9012 · evelyn@bnfc.ca — from the programme page. Centre: 175 Bayfield Street, Barrie ON L4M 3B4 · t 705-721-7689 · f 705-721-7418 — from /about/.
- **Currency evidence:** MEDIUM. Named incumbent with a direct-dial number and email; /about/ lists a "Current Board of Directors 2025 - 2024" and flags two VACANT posts (Treasurer, Youth Director) — i.e. actively maintained staffing. The site has no dated post newer than 2022-09-12 (WP posts endpoint: 3 posts only).
- **Confidence:** HIGH — verbatim disability eligibility, "all ages", named coordinator, live parent+child.
- **Modality + provenance:** WordPress REST (`/wp-json/wp/v2/pages`) returned only 16 pages and **missed every programme page**; `/wp-json/wp/v2/types` listed only post/page. The programmes live in an unexposed `program` custom post type at `/program/<slug>/` and were recoverable ONLY by harvesting `href`s out of the /about/ page nav. **Methodological note for the runbook: a WP REST pages list is not an inventory — always cross-check the rendered nav.** Zero WebSearch.

### Barrie Native Friendship Centre — Indigenous Healthy Babies, Healthy Children
- **What it is:** Culturally based prenatal-to-age-6 support for urban Indigenous families whose children have developmental or health concerns.
- **Who runs it:** Barrie Native Friendship Centre.
- **Catchment:** urban Indigenous families in the Barrie area (per BNFC's vision statement above).
- **Disability hook:** VERBATIM — "This program works with families and their children with physical, mental, emotional and social issues including prenatal support and supports for children ages 0 to 6."
- **Ages:** PUBLISHED — prenatal to 6.
- **Cost / value:** not published.
- **How to apply:** contact the named coordinator.
- **URLs:** https://www.barrienfc.ca/program/indigenous-healthy-babies-healthy-children/ LOADED-OK (200)
- **Contact:** Amber Talbot, Coordinator · (705) 619-4311 · a.talbot@bnfc.ca — from the programme page.
- **Currency evidence:** named incumbent with direct dial; same site-currency caveat as above.
- **Confidence:** HIGH — "children with physical, mental, emotional and social issues" is stated eligibility, not inferred from the title.
- **Modality + provenance:** nav href harvest (see Life Long Care note).

### Barrie Native Friendship Centre — Akwe:Go (children 7–12) and Wasa-Nabin (youth 13–18)
- **What it is:** Two OFIFC urban Indigenous programmes giving 1:1 support plus group activities — Akwe:Go for children 7–12, Wasa-Nabin for youth 13–18.
- **Who runs it:** Barrie Native Friendship Centre.
- **Catchment:** urban Indigenous children and youth in the Barrie area.
- **Disability hook:** NO-ELIGIBILITY-PROSE on either page — neither names disability, developmental delay, or special needs. Akwe:Go: "provides 1:1 support and group activities for children between 7 to 12 to imporve [sic] the quality of life through culturally appropriate programs, services, supports, and tools, and the guidance to make healthier choices." Wasa-Nabin names "school and homework help, life skill building, 2SLGBTQIAA+ support, peer mentorship." **The brief hypothesised these carry a disability/special-needs stream — on BNFC's own published pages they do NOT.** Recording this as a corrected hypothesis, not a find. They belong in the landscape as the 1:1 urban Indigenous child/youth support a family would be routed to, but they are not disability rows on this evidence.
- **Ages:** PUBLISHED — Akwe:Go 7–12; Wasa-Nabin 13–18.
- **Cost / value:** not published.
- **How to apply:** contact the named workers.
- **URLs:** https://www.barrienfc.ca/program/akwego/ LOADED-OK (200) · https://www.barrienfc.ca/program/wasa-nabin/ LOADED-OK (200)
- **Contact:** Paige Burt, Akwe:Go Coordinator, ext. 213, p.burt@bnfc.ca · Blake Riggs, Wasa Nabin Program Worker, (249) 733-5635, b.riggs@bnfc.ca.
- **Currency evidence:** named incumbents with direct contacts.
- **Confidence:** LOW as disability rows (no eligibility prose); HIGH that the programmes exist and are staffed.
- **Modality + provenance:** nav href harvest.

### Barrie Native Friendship Centre — Indigenous Health Outreach
- **What it is:** Health outreach workers who do 1:1 peer counselling, status support, and warm linkage between urban Indigenous people and both Indigenous and mainstream health services.
- **Who runs it:** Barrie Native Friendship Centre.
- **Catchment:** "Indigenous individuals, families, communities and Nations" in the Barrie area.
- **Disability hook:** PARTIAL — the navigation function is the relevant part. VERBATIM: "1:1 Peer Counselling, Status support and supports to meet the health needs of the community and individuals by way of health promotion, education, and linkages with Indigenous and mainstream resources"; "Equitable access to primary health and healing services and programs, including prevention, treatment and support, that are culturally appropriate and culturally competent." No disability eligibility test.
- **Ages:** not stated.
- **Cost / value:** not published.
- **How to apply:** contact the named worker.
- **URLs:** https://www.barrienfc.ca/program/indigenous-health-outreach/ LOADED-OK (200)
- **Contact:** Taylor Grisdale, Indigenous Health Outreach Worker · (249) 288-2050 · t.grisdale@bnfc.ca.
- **Currency evidence:** named incumbent with direct dial.
- **Confidence:** MEDIUM as a routing/navigation row; LOW as a disability programme.
- **Modality + provenance:** nav href harvest.

### Barrie Native Friendship Centre — Indigenous Healing & Wellness
- **What it is:** Crisis intervention, peer counselling and advocacy for urban Indigenous families and individuals working to end family violence, with referral out to treatment and trauma services.
- **Who runs it:** Barrie Native Friendship Centre.
- **Catchment:** Barrie-area urban Indigenous individuals and families.
- **Disability hook:** PARTIAL — VERBATIM: "Services include: crisis intervention, peer counseling, advocacy, referrals to outside agencies and services such as; shelters, drug and alcohol treatment centres, therapeutic counselling services, trauma recovery programs and food banks." Mental-health/trauma relevance is explicit; disability eligibility is not.
- **Ages:** not stated.
- **Cost / value:** not published.
- **How to apply:** contact the named worker.
- **URLs:** https://www.barrienfc.ca/program/indigenous-healing-wellness/ LOADED-OK (200)
- **Contact:** Arlene McKenzie, Indigenous Healing & Wellness Worker, ext. 216, a.mckenzie@bnfc.ca.
- **Currency evidence:** named incumbent.
- **Confidence:** MEDIUM.
- **Modality + provenance:** nav href harvest.

### Mamaway Wiidokdaadwin Indigenous Interprofessional Primary Care Team  ★ TOP FIND
- **What it is:** An Indigenous-governed primary care clinic with sites in **Barrie and Orillia** — family physician, nurse practitioners, RNs, counselling, traditional healing, and hospital navigators — enrolling Indigenous patients who have no family doctor.
- **Who runs it:** BANAC — the Barrie Area Native Advisory Circle (urban Indigenous non-profit). Staff emails are all `@banac.on.ca`.
- **Catchment:** two clinics inside the target geography — **Barrie Clinic, 125 Bell Farm Rd Suite 200** and **Orillia Clinic, 210 Memorial Ave Unit 112A&B** — plus published "Partnership Primary Care Services" reaching out to Rama Health Centre (705-325-3611), **Beausoleil Family Health Centre — Nurse Practitioner (705-247-2035)**, Wahta Mohawks and Moose Deer Point First Nations. The Beausoleil and Rama partnerships tie this team directly to both Simcoe First Nations.
- **Disability hook:** VERBATIM, multiple streams:
  - Free CBT: "Free, culturally based, face-to-face cognitive behavioural therapy for Indigenous adults experiencing depression, anxiety, and the effects of trauma. Potential clients are assessed for readiness to participate in a CBT program."
  - "Chronic Conditions Support — We offer chronic disease prevention and management support for conditions such as diabetes, high blood pressure, respiratory conditions and much more."
  - "Footcare services are available for those living with diabetes as well as those who may require footcare services due to health-related issues and other complications."
  - Indigenous Mental Health & Addictions Navigator: "Our Indigenous Opioids Addiction Counsellor- Outreach can help support in clinic and in the community... Supports may include: One on one meeting to assist with care planning / Support and liaison between regional care teams and the patient(s) / Discuss culturally relevant and safe care options / Warm transfer to community services and resources."
- **Ages:** not bounded; prenatal, well-baby, adult and chronic-disease streams all published. CBT stream specifies "Indigenous adults".
- **Cost / value:** CBT is stated **"Free"**. Primary care is OHIP. Nothing else priced.
- **How to apply:** VERBATIM — "If you are looking to become a Primary Care client of Mamaway Wiidokdaadwin, please call our clinics for assistance: Barrie Clinic (705) 721-9554 / Orillia Clinic (705) 259-9520." For counselling: "call the clinic to book an intake with our RN to become registered to our clinic... If you are already a patient of our clinic, you can call the clinic and let our Medical Office Assistant know that you would like to self refer for counselling." Non-patients: "you may still be access counselling through external mental health partners of our clinic. You can call our clinic for more information and eligibility requirements. Please note that this service cannot be guaranteed." CBT self-referral: 1-877-341-4729 ext. 2883.
- **URLs:** parent https://mamaway.ca/ LOADED-OK (200; `https://www.mamaway.ca` 301s here) · https://mamaway.ca/clinic-information/ LOADED-OK (200) · https://mamaway.ca/services-overview/ LOADED-OK (200) · https://mamaway.ca/mental-health-services/ LOADED-OK (200) · https://mamaway.ca/contact-us/ LOADED-OK (200). Note: `https://mamawaywiidokdaadwin.ca` and `.com` both return curl 000 — the org's own domain is `mamaway.ca`.
- **Contact:** Barrie 705-721-9554 (fax 855-941-2529); Orillia 705-259-9520 (fax 855-941-2531); Executive Director 705-229-4211 / edmw@banac.on.ca — all from /contact-us/. Hours 8:00am–4:00pm both sites.
- **Currency evidence:** STRONG. WP REST `modified` timestamps: `/clinic-information/` **2026-08-07**, `/about-us/` 2026-08-04, `/our-team-new/` 2026-07-16, `/` 2026-07-15 — i.e. edited 12 days before this sweep. The page also publishes a live operational fact: **"Please note: We are currently experiencing a wait time of 2-3 months."** A stale site does not maintain a current waitlist figure.
- **Confidence:** HIGH — quoted eligibility, priced ("Free" CBT), two in-geography addresses, phone numbers, and a two-week-old edit timestamp.
- **Modality + provenance:** **Snowballed**, not searched. Found in Rama First Nation's own "Support Services Directory" PDF (`Rama-resource-list-updated-July-2023.pdf`) which lists "Mamaway Wiidokdaadwin Primary Care Team : 705-259-9520" — then direct-probed the org domain. Zero WebSearch.

### Mamaway Wiidokdaadwin / BANAC — hospital Indigenous Navigators (RVH Barrie, Soldiers' Memorial Orillia)
- **What it is:** Two named Indigenous patient navigators embedded at the region's hospitals — Royal Victoria Regional Health Centre in Barrie and Orillia Soldiers' Memorial Hospital.
- **Who runs it:** BANAC / Mamaway Wiidokdaadwin.
- **Catchment:** the two named hospitals, both inside the target geography (Barrie and Orillia are the separated cities in scope).
- **Disability hook:** NO-ELIGIBILITY-PROSE — the contact page lists the posts by name and number without a service description. The role class (hospital Indigenous navigator) is a real access-support function but this source does not describe eligibility. **Lead, not a find, on the six tests.**
- **Ages:** not stated.
- **Cost / value:** not published.
- **How to apply:** direct dial the named navigators.
- **URLs:** https://mamaway.ca/contact-us/ LOADED-OK (200)
- **Contact:** "RVH Indigenous Navigator – Adrianna, 705-619-1204, amonague@banac.on.ca" and "SSMH Indigenous Navigator – Sarah, 705-627-8148, scunningham@banac.on.ca" — from /contact-us/. Also listed on the same page: Regional Indigenous Cultural Safety Coordinator 705-627-2268; Land Based Traditional Healing Coordinator 249-288-2193; two Life Promoters (705-826-0575, 705-795-3371); Elder 705-937-1206.
- **Currency evidence:** on a page whose sibling pages were modified 2026-08-07; named incumbents with direct dials.
- **Confidence:** MEDIUM for existence and contact; LOW as a documented programme (no service or eligibility prose anywhere I could find).
- **Modality + provenance:** Mamaway /contact-us/ staff roster.

### Mamaway Wiidokdaadwin — Red Road to Recovery / Withdrawal Management Services
- **What it is:** BANAC's Indigenous mental-health and addictions stream, including a withdrawal-management service, with two named workers.
- **Who runs it:** BANAC / Mamaway Wiidokdaadwin.
- **Catchment:** Mamaway's Barrie and Orillia clinic catchment.
- **Disability hook:** NOT YET VERIFIED — I read the staff listing on /contact-us/ but did NOT load `https://mamaway.ca/red-road-to-recovery/` (page exists in the WP REST list, modified 2023-04-24) or `/addictions-services/` (modified 2023-01-13). **Open item — see hunt record.**
- **Ages:** not established.
- **Cost / value:** not established.
- **How to apply:** "To learn more about accessing the WMS program, call our central referral line at 705-721-9554."
- **URLs:** https://mamaway.ca/contact-us/ LOADED-OK (200) · https://mamaway.ca/red-road-to-recovery/ NOT-LOADED · https://mamaway.ca/addictions-services/ NOT-LOADED
- **Contact:** Steve Beaupré 249-288-6383 mwredroad2@banac.on.ca · Kathy St. Amant 249-288-6353 mwredroad1@banac.on.ca — from /contact-us/.
- **Currency evidence:** named incumbents; a third post shown "TBA – Case Manager/ Program Support" (actively maintained).
- **Confidence:** LOW pending the two unloaded pages.
- **Modality + provenance:** Mamaway /contact-us/.

### Chippewas of Rama First Nation — Rama Health Centre: Independent Living Support Worker Program
- **What it is:** A band-employed worker who helps community members with disabilities or vulnerability build the daily-living skills to stay living in the community, plus advocacy with outside agencies.
- **Who runs it:** Chippewas of Rama First Nation (Mnjikaning), Health Department — Rama Health Centre. Rama adjoins Orillia in the Township of Ramara, County of Simcoe.
- **Catchment:** source's words — the Health Centre is "dedicated to providing holistic health services for all community members." Rama has "1,269 members living off-reserve and 720 living on-reserve (as of December 18th, 2020.)"
- **Disability hook:** VERBATIM — programme: **"Independent Living Support Worker Program — Assists vulnerable clients with life skills to enable them to live in the community."** Staff role: **"Independent Living Support Worker — Assists vulnerable clients in daily living; counseling and liaises with outside agencies for clients and advocacy."**
- **Ages:** not stated (the seniors streams are separately labelled, so this one is not age-gated on the page).
- **Cost / value:** not published.
- **How to apply:** "Telephone: 705-325-3611 — ask to be transferred to the Health Centre." Hours Monday to Friday, 8:30am to 5:00pm.
- **URLs:** parent https://ramafirstnation.ca/ **403 to curl (Cloudflare "Just a moment..." interstitial)** — loaded successfully via https://r.jina.ai/https://ramafirstnation.ca/ · child https://www.ramafirstnation.ca/rama-health/ LOADED-OK via jina (full body text returned, not nav chrome) · https://www.ramafirstnation.ca/rama-community-and-family-services/ LOADED-OK via jina
- **Contact:** Rama Health Centre, 705-325-3611. Director of Health and Social Services **Leanne McRae Douglas**, (705) 325-3611 ext. 1608 / ext. 1601, leannem@ramafirstnation.ca, rfnhealth@ramafirstnation.ca — from /rama-health/.
- **Currency evidence:** MEDIUM. Named incumbent director with extensions; the site is actively run (a Rama mobile app is published, and a "Support Services Directory" PDF is dated **July 2023**). No 2026-dated item located on the health pages themselves.
- **Confidence:** HIGH on eligibility prose and contact; MEDIUM on currency.
- **Modality + provenance:** direct probe → Cloudflare block → jina proxy → nav link harvest → /rama-health/ accordion body. Zero WebSearch.

### Chippewas of Rama First Nation — Home & Community Care Program
- **What it is:** Rama's home-care programme — wellness visits, health teaching and monitoring, medication assistance, referrals, delivered by five band-employed PSWs.
- **Who runs it:** Chippewas of Rama First Nation, Health Department.
- **Catchment:** Rama First Nation community members.
- **Disability hook:** VERBATIM — "Home & Community Care Program — Wellness visits, health teaching and monitoring. Medications assistance, referrals to health care professionals. **Employs 5 PSW's to support individual community members.**" Assessment route is stated in the staff list: "Home & Community Care Coordinator/ ECU Supervisor — Completes assessments and determines level of care needed in the community; develops care plans and works closely with Personal Support." Also listed under services: "Ongoing monitoring of clients with chronic diseases" and "Home visiting program."
- **Ages:** not stated for this stream. (Rama's Seniors Recreation Program, 10-bed Extended Care Unit and 18 Senior Apartments are separately listed and are the 65+ streams — out of V1 scope.)
- **Cost / value:** not published.
- **How to apply:** 705-325-3611, ask for the Health Centre; assessment by the Home & Community Care Coordinator.
- **URLs:** https://www.ramafirstnation.ca/rama-health/ LOADED-OK via jina (parent https://ramafirstnation.ca/ Cloudflare-403 to curl)
- **Contact:** 705-325-3611; rfnhealth@ramafirstnation.ca.
- **Currency evidence:** as above — July 2023 directory PDF, named director.
- **Confidence:** MEDIUM-HIGH.
- **Modality + provenance:** jina proxy of the Rama health page.

### Chippewas of Rama First Nation — Medical Transportation Program
- **What it is:** Band-coordinated medical transport with two main drivers and three on-call drivers, which also books the visiting specialists.
- **Who runs it:** Chippewas of Rama First Nation, Health Department.
- **Catchment:** Rama First Nation community members.
- **Disability hook:** PARTIAL — VERBATIM staff description: "Medical Transportation Supervisor — Coordinates medical transportation and home support with 2 main drivers and 3 on-calls. Completes all prior approvals, bookings for visiting professional; chiropody, dietitian and naturopath. Responsible for the coordination of the Home Support program drivers." Transport-to-treatment, no disability eligibility test.
- **Ages:** not stated.
- **Cost / value:** not published; note "Completes all prior approvals" — implies a NIHB prior-approval workflow.
- **How to apply:** 705-325-3611 ext. 1600 (Medical Transportation) — from the Rama Support Services Directory PDF.
- **URLs:** https://www.ramafirstnation.ca/rama-health/ LOADED-OK via jina · https://www.ramafirstnation.ca/wp-content/uploads/2023/07/Rama-resource-list-updated-July-2023.pdf LOADED-OK via jina (3 pages, Published Time header "Thu, 27 Jul 2023")
- **Contact:** 705-325-3611 ext. 1600.
- **Currency evidence:** the directory PDF is dated July 2023 in both its filename and its HTTP Published-Time header.
- **Confidence:** MEDIUM.
- **Modality + provenance:** jina proxy; extension numbers came from the linked PDF, not the web page.

### Chippewas of Rama First Nation — Mental Health and Addiction Services / Rama Social Services
- **What it is:** Rama's own mental-health and addictions counselling line, and a social-services team offering supportive counselling by phone.
- **Who runs it:** Chippewas of Rama First Nation.
- **Catchment:** Rama community members. The community profile states: "Social Services address counselling, support groups and specialized services for members."
- **Disability hook:** PARTIAL — VERBATIM from the Rama Support Services Directory: "Rama First Nation – Mental Health and Addiction Services 705-325-3611, ext. 1423" listed under "Mental Health & Addiction Support Service Providers"; and "All Rama Social Service providers are available to provide supportive counselling over the phone. Many services can still be made available remotely. Call today to see what support is available for you. 705-325-3611 ext. 1425 or ext. 1607." No eligibility test published.
- **Ages:** not stated.
- **Cost / value:** not published.
- **How to apply:** phone the extensions above.
- **URLs:** https://www.ramafirstnation.ca/wp-content/uploads/2023/07/Rama-resource-list-updated-July-2023.pdf LOADED-OK via jina · https://www.ramafirstnation.ca/rama-community-and-family-services/ LOADED-OK via jina. **No standalone Rama Social Services web page exists** — the department is documented only inside this PDF and one paragraph of the community profile.
- **Contact:** 705-325-3611 ext. 1423 (MH&A), ext. 1425 / ext. 1607 (Social Services), ext. 1354 / ext. 1323 (Rama First Nation Food Bank).
- **Currency evidence:** July 2023 PDF. The "supportive counselling over the phone / services can still be made available remotely" phrasing is COVID-era residue — treat the delivery mode as unverified.
- **Confidence:** MEDIUM for existence and numbers; LOW on currency of the delivery model.
- **Modality + provenance:** the PDF was linked from the Rama site nav as "Support Services Directory" — a high-yield artefact type worth probing on every band site.

### Chippewas of Rama First Nation — Community Paramedicine
- **What it is:** A community paramedicine extension of Rama's own paramedic service, reachable by extension through the Health Centre.
- **Who runs it:** Chippewas of Rama First Nation — Rama Paramedic Services / Rama Health Centre.
- **Catchment:** Rama community. Note the community profile: "Our vehicles are recognized throughout Simcoe County responding through mutual aid agreements."
- **Disability hook:** NO-ELIGIBILITY-PROSE. Community paramedicine is by definition in-home chronic-condition monitoring, but Rama publishes only the line "Community Paramedicine ext. 1672" in its directory PDF — no service description at all. **Lead, not a find.**
- **Ages:** not stated.
- **Cost / value:** not published.
- **How to apply:** 705-325-3611 ext. 1672.
- **URLs:** https://www.ramafirstnation.ca/wp-content/uploads/2023/07/Rama-resource-list-updated-July-2023.pdf LOADED-OK via jina
- **Contact:** 705-325-3611 ext. 1672.
- **Currency evidence:** July 2023 PDF only.
- **Confidence:** LOW — a phone extension is not a documented programme.
- **Modality + provenance:** Rama directory PDF.

### Dnaagdawenmag Binnoojiiyag Child & Family Services — Education Liaison  ★ TOP FIND
- **What it is:** An Indigenous child-and-family agency worker who advocates for Indigenous students inside the school system — specifically on special-education placements, IEPs and modified days.
- **Who runs it:** Dnaagdawenmag Binnoojiiyag Child & Family Services (Indigenous Child Well-Being Agency; Registered Charity 830618088RR0001). Head office Hiawatha First Nation; **five offices inside the target geography** (see catchment).
- **Catchment:** DB's published "Communities" list includes **Beausoleil First Nation** and **Chippewas of Rama First Nation** — both Simcoe First Nations — plus Georgina Island, Hiawatha, Alderville, Scugog Island, Moose Deer Point, Wahta Mohawks and Tungasuvvingat Inuit. Its "Local Offices" page publishes **five in-geography addresses**: **Barrie — 64 Cedar Pointe Drive, Unit 1405, Barrie ON L4N 5R7**; **Midland — 175 Yonge St, Midland ON L4R 2A7**; **Beausoleil First Nation — 9 Zhingwak Miikan, Christian Island ON L9M 0A9**; **Cedar Point — 3 Dock Lane, Christian Island (Cedar Point) ON L9M 0W5**; **Rama First Nation — 6036 Rama Road, Suite 300, Rama First Nation ON L3V 6H6**. Service-area confirmation: DB names **"Simcoe Muskoka Family Connexions 1-800-461-4236"** as one of its five after-hours CAS partners "in our service area."
- **Disability hook:** VERBATIM, and it is explicit special-education advocacy — **"We advocate in specialized classroom placements, alternative learning opportunities, increasing or decreasing modified days, visuals, data tracking, modifications, understanding an Individual Education Plan (IEP), relationship building, educating the school on the barriers our youth may be facing, transition planning, attending school meetings, and ensuring the youth and family understand the information given by school board professionals."** Also: "We connect youth to an Indigenous Consultant within the School Board... We also support school-related transportation and funding opportunities."
- **Ages:** children and youth in the education system; not numerically bounded.
- **Cost / value:** not published (a funded child-well-being agency service; no fee named).
- **How to apply:** main line 1-844-523-2237 or info@binnoojiiyag.ca; office hours Monday–Friday 8:30am–4:30pm.
- **URLs:** parent https://www.binnoojiiyag.ca/ LOADED-OK (200; `dnaagdawenmag.ca` and `dbcfs.ca` both curl 000 — the live domain is `binnoojiiyag.ca`) · child https://www.binnoojiiyag.ca/service/education-liason/ LOADED-OK (200, note the misspelled slug "liason") · https://www.binnoojiiyag.ca/about/communities/ LOADED-OK · https://www.binnoojiiyag.ca/contact/local-offices/ LOADED-OK · https://www.binnoojiiyag.ca/contact/ LOADED-OK
- **Contact:** 1-844-523-2237 · info@binnoojiiyag.ca · main office 517 Hiawatha Line, Hiawatha ON K9J 0E6 — from /contact/. Per-office street addresses from /contact/local-offices/.
- **Currency evidence:** STRONG. WP REST `modified`: `/careers/` **2026-08-17** (two days before this sweep), `/child-rights/` 2026-07-16, `/` 2026-07-08, `/contact/` 2026-03-11, `/contact/local-offices/` 2025-08-06. Footer reads "© 2026". A dated open-house notice names "each of our regional offices, Peterborough, Oshawa and Rama First Nation."
- **Confidence:** HIGH — verbatim IEP/special-education prose, five published in-geography addresses, a site edited two days ago.
- **Modality + provenance:** hypothesised in the brief as "check whether Simcoe is in catchment" — **answer: yes, emphatically.** Found by domain probing (two of the three guessed domains were dead), then WP REST `/wp-json/wp/v2/pages` enumeration, then href harvest of `/services/` to reach an unlisted `service` custom post type. Zero WebSearch.

### Dnaagdawenmag Binnoojiiyag — Jordan's Principle and Post-Majority Care (Opportunities & Funding Specialists)  ★ TOP FIND
- **What it is:** Named specialists who act as a family's **authorized representative** to research, prepare, submit — and **appeal** — Jordan's Principle and other Indigenous funding requests.
- **Who runs it:** Dnaagdawenmag Binnoojiiyag Child & Family Services.
- **Catchment:** as above — member communities include Beausoleil FN and Rama FN; offices in Barrie, Midland, Christian Island (×2) and Rama.
- **Disability hook:** VERBATIM — the page's own framing is a disability story: "Jordan River Anderson was born in 1999 with **multiple disabilities** and stayed in the hospital from birth... the federal and provincial governments could not agree on who should pay for his home-based care." Service: **"Our Opportunities & Funding Specialists can act as authorized representatives to help in the following ways: Research applicable funding for First nations, Inuit and Métis children, youth and families; Prepare and submit requests; Access approved products, services and supports; and **Submit appeals when requests are denied**."** Scope line: "Helping First Nations, Inuit and Métis children, youth and families get access to and secure funding to meet their needs."
- **Ages:** children and youth; Post-Majority Care extends past 18 (the age band is not numerically published here).
- **Cost / value:** no fee; the value is the ISC funding secured.
- **How to apply:** 1-844-523-2237 / info@binnoojiiyag.ca.
- **URLs:** https://www.binnoojiiyag.ca/service/jordans-principle-and-post-majority-care/ LOADED-OK (200)
- **Contact:** 1-844-523-2237 · info@binnoojiiyag.ca.
- **Currency evidence:** site-wide as above (`/careers/` modified 2026-08-17; "© 2026" footer).
- **Confidence:** HIGH — quoted service description, explicit appeals function, in-geography offices.
- **Modality + provenance:** `/services/` href harvest. **This is the second, independent Jordan's Principle route into Simcoe** — Beausoleil FN has its own in-house Navigator (above) AND is a DB member community. Worth modelling as two distinct front doors, not one.

### Dnaagdawenmag Binnoojiiyag — Coordinated Service Planning / Urgent Response
- **What it is:** An Indigenous version of Ontario's coordinated service planning — one planner who builds a single cross-sector plan for a family and holds the connections to health, education, rehabilitation and community services.
- **Who runs it:** Dnaagdawenmag Binnoojiiyag Child & Family Services.
- **Catchment:** as above (Barrie, Midland, Beausoleil, Cedar Point, Rama offices).
- **Disability hook:** VERBATIM — **"A Coordinated Service Planner will meet with you and your family to better understand your current physical, emotional, spiritual, and mental needs. Together, you will create a roadmap connecting your family to critical support services in health, education, **rehabilitation**, and community."** Also: "Service Coordination ensures services are not only accessible but also integrated in a way that reflects family values and preferences." **CAVEAT:** the page never says "complex special needs" or "multiple service providers" — the wording of the provincial CSP eligibility test is NOT reproduced here. The disability relevance is carried by "rehabilitation" and the multi-provider coordination function, not by a quoted eligibility rule.
- **Ages:** not published on this page.
- **Cost / value:** not published.
- **How to apply:** 1-844-523-2237 / info@binnoojiiyag.ca.
- **URLs:** https://www.binnoojiiyag.ca/service/coordinated-service-planning-urgent-response/ LOADED-OK (200)
- **Contact:** 1-844-523-2237 · info@binnoojiiyag.ca.
- **Currency evidence:** site-wide as above.
- **Confidence:** MEDIUM-HIGH — the service is real and in-geography, but the eligibility prose is softer than the programme name implies. Confirm by phone whether this is the funded provincial CSP stream before mapping it onto CTNSY's role.
- **Modality + provenance:** `/services/` href harvest.

### Dnaagdawenmag Binnoojiiyag — Nursing (pre- and post-natal home visiting)
- **What it is:** Agency nurses working 1:1 with Indigenous families through pregnancy and the first months, including home visits.
- **Who runs it:** Dnaagdawenmag Binnoojiiyag Child & Family Services.
- **Catchment:** as above.
- **Disability hook:** WEAK / NO-ELIGIBILITY-PROSE. The closest lines are "**Substance Use**: Raising awareness of the effects of substance use and exposure during pregnancy" (an FASD-prevention framing, not an FASD service) and "Home Visits: Regular visits by our nursing staff to ensure the health and well-being of both mother and baby." No disability eligibility test. **Lead, not a find.**
- **Ages:** prenatal and infant.
- **Cost / value:** not published.
- **How to apply:** 1-844-523-2237. Printed "Information Postcards" (Bundle / Medicine / Tikinagan) are offered for download.
- **URLs:** https://www.binnoojiiyag.ca/service/nursing/ LOADED-OK (200)
- **Contact:** 1-844-523-2237 · info@binnoojiiyag.ca.
- **Currency evidence:** site-wide as above.
- **Confidence:** LOW as a disability row.
- **Modality + provenance:** `/services/` href harvest.

### Métis Nation of Ontario — Community Support Services Program (Midland site)  ★ TOP FIND
- **What it is:** A Métis-delivered community support programme that keeps chronically ill people in their own homes, backs up their unpaid family caregivers, drives them to appointments — and **helps fill out ODSP forms**. It runs from a **Midland** site, inside County of Simcoe.
- **Who runs it:** Métis Nation of Ontario, Healing and Wellness Branch. "The Program is funded by the province of Ontario." Locally anchored by the **Georgian Bay Métis Council**, 845 King Street, Unit 10, Midland ON L4R 0B7.
- **Catchment:** VERBATIM — "The CSS Program is **available to all Indigenous people who wish to access our services**" (i.e. not Métis-only), and "The Community Support Services Program is available in the following Métis Communities across Ontario: Fort Frances, Kenora, Dryden, Thunder Bay, Sault Ste. Marie, Sudbury, Timmins, North Bay, Ottawa, Bancroft, **Midland**, Toronto, Thorold, Windsor, Kingston, Kitchener." Midland is the in-scope site.
- **Disability hook:** VERBATIM, and it lands directly on this product's wedge —
  - **"CSS Coordinators can also provide support with filling out forms, applying for Old Age Security, the Guarantee Income Supplement, ODSP Forms, and other such needs. CSS Coordinators are there to advocate on their client's behalf to help get them the services they need."**
  - "It provides information, advocacy, and practical support that allows individuals to remain in their homes for as long as possible. It also helps to ease the weight of care provided by informal caregivers such as extended family."
  - "The Program's primary focus is to help people who are **elderly and/or chronically ill** and who may be experiencing isolation or are having difficulty managing their disease or dealing with a terminal illness."
  - Caregiver Support Services: "the CSS Program provides advocacy services and information to assist caregivers in their role. Through this service we provide **referrals for respite care** and friendly visits to help reduce isolation for both clients and caregivers."
  - Medical Transportation: "available to help transport clients to and from medical appointments... Available transportation options include mobility bus services, regional bus services, Via Rail, Hope Air."
  - Assessment: "The CSS team uses the Common Assessment Tool that is used by all Community Support Services in the Province of Ontario... The majority of our sites use the **InterRAI Screener Tool**."
- **Ages:** not age-gated in the eligibility prose. The stated focus is "elderly **and/or** chronically ill" — the chronically-ill limb carries the under-65 population. (MNO's separate *Aging at Home Program* is the 65+ stream and is out of V1 scope.)
- **Cost / value:** no fee published. Medical transport requires "proof of appointment and attendance in the form of a prescription copy, stamped appointment card, doctor's note, discharge papers, or admittance bracelet."
- **How to apply:** VERBATIM — "To access these services or if you need more information, please contact our Community Support Services Supervisor **Caitlyn Morris at 437-449-3112** or email **caitlynm@metisnation.org**." Provincial line 1-800-263-4889.
- **URLs:** parent https://www.metisnation.org/programs-and-services/healing-wellness/ LOADED-OK (200) · child https://www.metisnation.org/programs-and-services/healing-wellness/community-support-services-program/ LOADED-OK (200) · https://www.metisnation.org/community-councils/council-contacts/ LOADED-OK (200). **404:** https://www.metisnation.org/community-councils/community-council-contacts/ returned a themed 404 page — the working slug is `/council-contacts/`. Per the runbook rule, a 404 after a relaunch means the URL moved, and here it demonstrably did.
- **Contact:** Caitlyn Morris, CSS Supervisor, 437-449-3112, caitlynm@metisnation.org · Christian Young, Manager of Senior Supports, 807-276-6993, christiany@metisnation.org · MNO 1-800-263-4889 · **Georgian Bay Métis Council: Ron Lepage, President, 845 King Street Unit 10, Midland ON L4R 0B7, gbmc.ronald.lepage@gmail.com.**
- **Currency evidence:** MNO site footer "© 2026"; the same site publishes an AGA 2026 page and a "Housing & Homelessness Action Plan Report **2025–2026**." Named incumbents with direct-dial numbers on the programme page.
- **Confidence:** HIGH — quoted eligibility, a named in-scope delivery site, a named supervisor with a phone number, and an explicit ODSP-form-help service.
- **Modality + provenance:** WP REST page enumeration on metisnation.org (100 pages) → the REST `search` parameter proved USELESS here (full-text matching returned "Spotlight Q&A" staff bios for every query, including `disability` and `long term care`) → recovered instead by href-harvesting the Healing & Wellness index page. Zero WebSearch.

### Métis Nation of Ontario — Métis Family Wellbeing Program (Midland site)
- **What it is:** A prevention programme for Métis families working to heal from violence, or whose children are in care or whose youth are justice-involved, delivered by coordinators who build individual and family wellness plans. Runs from a **Midland** site.
- **Who runs it:** Métis Nation of Ontario, Healing and Wellness Branch; "funded by the Ministry of Children, Community and Social Services."
- **Catchment:** VERBATIM — "The Métis Family Wellbeing Program is offered in the following Métis communities across Ontario: Thunder Bay, Geraldton, Gravenhurst, Kitchener, Sault Ste. Marie, Blind River, Sudbury, Timmins, North Bay, Haileybury, Chapleau, Cochrane, **Midland**, Mattawa, Ottawa, Northbrook, Peterborough, Owen Sound, Windsor, Toronto, Oshawa, Thorold, Brantford, Brampton."
- **Disability hook:** NO-ELIGIBILITY-PROSE for disability. The stated target is violence, child-welfare involvement and youth justice: "aims to prevent and disrupt the cycle of violence in Métis families though supportive, preventative, and educational activities for children and youth ages 0 – 18 and their families." The navigation function is real — "MFWB Coordinators can facilitate access to peer counselling, provide advocacy and referral services, **help clients navigate the system**" — but disability is not named. In-geography and worth carrying as routing knowledge; **not a disability row on this evidence.**
- **Ages:** PUBLISHED — "children and youth ages 0 – 18 and their families."
- **Cost / value:** not published.
- **How to apply:** "contact the MNO's Manager of Healing and Wellness **Sam Cressman at samc@metisnation.org**."
- **URLs:** https://www.metisnation.org/programs-and-services/healing-wellness/metis-family-wellbeing-program/ LOADED-OK (200)
- **Contact:** samc@metisnation.org; MNO 1-800-263-4889; Georgian Bay Métis Council (Midland) as above.
- **Currency evidence:** WEAK on the page itself — it carries "Posted: September 7, 2021" and no later revision. Site-wide currency is 2026.
- **Confidence:** MEDIUM on existence and the Midland site; LOW as a disability row.
- **Modality + provenance:** Healing & Wellness index href harvest.

### Georgian Bay Métis Council (Midland)
- **What it is:** The MNO chartered community council for the Georgian Bay area — the local governance body and the front door to MNO programmes for Métis citizens in north Simcoe.
- **Who runs it:** Métis Nation of Ontario (chartered community council).
- **Catchment:** the Georgian Bay Métis community; the council's registered address is in Midland, County of Simcoe.
- **Disability hook:** NO-ELIGIBILITY-PROSE. A council is a governance body, not a service. It is in this report because it is the **local anchor for the two MNO programmes above that DO have eligibility prose and a Midland delivery site**, and because the project carries no Métis entity at all.
- **Ages:** n/a.
- **Cost / value:** n/a.
- **How to apply:** n/a — contact for routing.
- **URLs:** https://www.metisnation.org/community-councils/council-contacts/ LOADED-OK (200). **Its own domain does not resolve:** `https://www.georgianbaymetis.com`, `https://georgianbaymetis.ca`, `https://www.georgianbaymetis.ca` and `https://gbmc.ca` all failed — `gbmc.ca` in fact redirects (200) to `https://elnamedical.com/`, an unrelated commercial site. **Do not link the council to any of those domains.** The council's published presence is a Facebook page (out of scope per the brief) plus the MNO council-contacts entry.
- **Contact:** Ron Lepage, President · 845 King Street, Unit 10, Midland ON L4R 0B7 · gbmc.ronald.lepage@gmail.com — from the MNO council-contacts page. (Note the president's published contact is a personal Gmail address.)
- **Currency evidence:** listed as a current council on an MNO page whose site footer reads "© 2026"; the same MNO site links a "Community Council Elections" page.
- **Confidence:** MEDIUM for existence and address; not a service row.
- **Modality + provenance:** MNO council-contacts page, reached after the obvious slug 404'd.

### Ontario Aboriginal Housing Services — Indigenous Supportive Housing Program (ISHP)
- **What it is:** A provincially funded capital programme through which OAHS funds Indigenous service providers to build long-term supportive and transitional housing.
- **Who runs it:** Ontario Aboriginal Housing Services (OAHS / OAHSSC), province-wide.
- **Catchment:** all of Ontario. **No Simcoe delivery site is named on the ISHP page.**
- **Disability hook:** NO-ELIGIBILITY-PROSE for individuals. This is a **funder-to-provider RFP, not a service a family applies to** — VERBATIM: "The purpose of this Request for Proposal (RFP) issued by Ontario Aboriginal Housing Services (OAHS) is to provide **Service Providers** with an opportunity to be selected as a recipient of the Capital component..." Homelessness priorities named are "chronic homelessness, youth homelessness, and homelessness following transitions from provincially-funded institutions" — disability is not among them. **OUT OF SCOPE as a row** under the brief's rule that only a local delivery agent counts. Recorded so the axis is not re-hunted.
- **Ages:** n/a.
- **Cost / value:** "ISHP Capital Funding of up to $1,187,507.28 plus 5% administration funding will be available to Service Providers after April 1, 2026."
- **How to apply:** provider RFP; "The deadline to submit a proposal for this RFP is Friday, September 4, 2026, at 2:00 PM EST." Questions to ISHP@oahssc.ca.
- **URLs:** parent https://www.ontarioaboriginalhousing.ca/ LOADED-OK (200) · child https://www.ontarioaboriginalhousing.ca/programs/ishp LOADED-OK (200) · https://www.ontarioaboriginalhousing.ca/rental-housing/all-properties **JS-only** — the fetched HTML strips to 1,651 characters with no property names; the property list is client-rendered. **Whether OAHS owns rental stock in Barrie/Orillia/Simcoe is UNRESOLVED — see hunt record.**
- **Contact:** ISHP@oahssc.ca.
- **Currency evidence:** STRONG but irrelevant to scope — the ISHP page is stamped "Indigenous Supportive Housing Program 2026-07-23T14:10:04-04:00" and carries a live September 2026 deadline; WP REST shows `/programs/ishp` modified 2026-07-23 and `/about/newsletter` 2026-08-06.
- **Confidence:** HIGH that this is correctly EXCLUDED as a row; the open question is OAHS's Simcoe rental stock, not ISHP.
- **Modality + provenance:** WP REST page enumeration (39 pages) on ontarioaboriginalhousing.ca. Zero WebSearch.

---

## VERIFIED NEGATIVES AND CORRECTED HYPOTHESES

These are stated so the axis is not re-hunted on the same wrong assumptions. Each names its method.

1. **BNFC's Akwe:Go and Wasa-Nabin do NOT carry a published disability/special-needs stream.** The brief hypothesised they "often" do. Method: loaded both programme pages in full (`/program/akwego/`, `/program/wasa-nabin/`, both HTTP 200) and read the complete body text. Neither page names disability, special needs, developmental delay, or accommodation. This is a *fetch-verified absence on the operator's own programme pages* — the strongest form available short of phoning — but it is not proof the programmes exclude such children in practice.
2. **Dnaagdawenmag Binnoojiiyag's Mental Health & Wellness program does NOT serve Simcoe.** This is the brief's MEASURED TRAP landing exactly as warned: the title and the agency's five Simcoe offices both imply coverage, and the eligibility prose refutes it. VERBATIM: **"This program is currently funded by the United Way Greater Toronto and only available to families living within York Region. We continue to advocate and pursue funding to expand this critical service."** Method: loaded `/service/child-youth-mental-health-addictions/` (HTTP 200) and read the full body. **A Simcoe family routed here for mental health would be turned away** — record the exclusion, not the service.
3. **Ontario Aboriginal Housing Services' ISHP is a provider-facing RFP, not a family-facing service.** Method: loaded `/programs/ishp` (HTTP 200) and read the RFP text in full.
4. **The Georgian Bay Métis Council has no working website.** Method: probed four plausible domains (`georgianbaymetis.com`, `georgianbaymetis.ca`, `www.georgianbaymetis.ca`, `gbmc.ca`); three returned curl 000 and `gbmc.ca` redirects to an unrelated commercial medical site. The council's only authoritative published record I located is the MNO council-contacts entry. **This is a fetch-only absence for the *website*, not evidence the council is inactive** — its president and Midland address are current on MNO's own site.
5. **`bfhc.ca` is not dead — its TLS is broken.** Method: `https://` returns curl 000 and jina reports `net::ERR_SSL_VERSION_OR_CIPHER_MISMATCH`; DNS resolves to 69.156.240.29; **plain `http://` returns 200 with a full site.** Anyone re-running this axis with an HTTPS-only fetcher will wrongly conclude the Beausoleil Family Health Centre has no web presence. It has seven live pages.
6. **`ramafirstnation.ca` is not 403-dead — it is Cloudflare-gated.** Method: curl gets the "Just a moment..." interstitial on every path including `/sitemap_index.xml` and `/wp-json/...`; `https://r.jina.ai/https://...` returns the full rendered body. The jina returns here were **real content, not navigation chrome** — I verified by finding the Health department's accordion body text (programme list, staff roles, director's name and extensions), which does not appear in any nav.
7. **A WordPress `/wp-json/wp/v2/pages` listing is NOT an inventory.** Measured twice this run. BNFC: `/pages` returned 16 items and `/types` listed only post/page, yet the centre runs ~14 programmes at `/program/<slug>/`. Binnoojiiyag: `/pages` returned 36 items, none of which were services, yet ~14 services live at `/service/<slug>/`. **Both custom post types were invisible to REST and recoverable only by harvesting `href`s from the rendered nav.** This belongs in the runbook — the REST shortcut silently under-reports exactly the pages the sweep is looking for.
8. **The WordPress REST `search` parameter is unreliable on large sites.** On metisnation.org, `?search=disability`, `?search=long%20term%20care` and `?search=georgian%20bay` all returned mostly "MNO Spotlight Q&A" staff-bio pages and missed the Community Support Services page that contains the word "disability"-adjacent ODSP prose. Href-harvesting the section index page worked; REST search did not.
9. **No Aboriginal Health Access Centre exists in Simcoe under that label** — the equivalent body is Mamaway Wiidokdaadwin, an **Indigenous Interprofessional Primary Care Team** under BANAC, which is a different funding stream from an AHAC. Method: I did NOT load iphcc.ca's member list (it returned 200 on the root but I did not enumerate it) — **this is an inference from Mamaway's own self-description, not a verified absence.** Flagged as open below.

---

## HUNT RECORD

### Method summary
Search-free hunt. **I made ZERO WebSearch calls.** Every entity was reached by direct URL probing, sitemap/WP-REST enumeration, rendered-nav href harvesting, a linked PDF, and snowballing from one organisation's resource list to another's. The brief's instruction to lead with direct probing over search was the right call for this axis: Indigenous organisations in this county are well-served by guessable domains, and the two highest-value finds (Mamaway, Dnaagdawenmag Binnoojiiyag) came from a First Nation's own PDF directory and a domain guess respectively.

### Sources probed, INCLUDING the empty ones
| URL / endpoint | Result |
|---|---|
| https://www.chimnissing.ca/ | 200 — Beausoleil FN. No sitemap.xml, no sitemap_index.xml (both 404, plain Apache). Nav href harvest yielded jp.html, famserv.html, socialservices.html, housing.html, education/, ecdev.html, recreation.html, humanr.html, council.html, governance.html, lands/*, cpw.html, cicam.html, cpcam.html, broadband.html, postoffice.html |
| https://www.chimnissing.ca/jp.html | 200 — Jordan's Principle Navigator. FIND |
| https://www.chimnissing.ca/famserv.html | 200 — Child & Family Services. Thin on eligibility |
| https://www.chimnissing.ca/socialservices.html | 200 — **genuinely thin**: "More information about the Social Services program in Beausoleil First Nation will be coming soon!" plus an address and phone. Not a blocked fetch — the page loaded fully and says this |
| https://www.beausoleilfn.ca/ | curl 000 — not the FN's domain |
| https://www.bfhc.ca/ (https) | curl 000; jina 422 `ERR_SSL_VERSION_OR_CIPHER_MISMATCH`; legacy-cipher retry (`--ciphers DEFAULT@SECLEVEL=0 --tlsv1.0`) also 000 |
| http://www.bfhc.ca/ (plain http) | **200** — full site recovered. index, chr, circle, medtrans, serviceprov, addictions, telemed, oralhealth, staff, admin |
| https://ramafirstnation.ca/ | **403 Cloudflare interstitial** to curl, on every path incl. /wp-json/ and /sitemap_index.xml |
| https://r.jina.ai/https://ramafirstnation.ca/ | 200 — real body content, nav + page text |
| https://www.ramafirstnation.ca/rama-health/ (via jina) | 200 — full accordion body (Services / Programs / Staff / Contact). FIND |
| https://www.ramafirstnation.ca/rama-community-and-family-services/ (via jina) | 200 — community profile |
| .../wp-content/uploads/2023/07/Rama-resource-list-updated-July-2023.pdf (via jina) | 200, 3 pages, Published-Time header Thu 27 Jul 2023. **Highest-yield single artefact of the run** — snowballed Mamaway, Orillia Native Women's Group, Enaahtig, and Rama's own extension numbers |
| https://mnjikaning.ca/ | 301 (Cloudflare) — Rama's alternate name, redirects |
| https://www.barrienfc.ca/ | 200 |
| https://www.barrienfc.ca/wp-json/wp/v2/pages?per_page=100 | 200, **16 pages, ZERO programme pages** |
| https://www.barrienfc.ca/wp-json/wp/v2/types | 200 — post, page, attachment, nav_menu_item, wp_block, wp_template, wp_template_part, wp_navigation. **The `program` CPT is absent from this list** |
| https://www.barrienfc.ca/wp-json/wp/v2/posts?per_page=100 | 200, **3 posts**, newest 2022-09-12 |
| https://www.barrienfc.ca/about/ + href harvest | 200 — recovered 14 `/program/<slug>/` URLs |
| /program/{life-long-care, akwego, wasa-nabin, indigenous-healthy-babies-healthy-children, indigenous-health-outreach, indigenous-healing-wellness, indigenous-family-support, urban-indigenous-healthy-living} | all 200 |
| /program/{apatisiwin-employment-training, cultural-resource, hunger-to-hope-indigenous-barrie, kizhaay-anishinaabe-niin, indigenous-bail-verification, indigenous-criminal-court, restorative-justice} | **NOT LOADED** — deprioritised as employment/justice/food/culture. Kizhaay and the justice trio are likely out of scope; Hunger to Hope and Apatisiwin are unexamined. Open |
| https://enaahtig.ca/ → https://www.enaahtig.ca/ | 200 (Wix) |
| https://www.enaahtig.ca/wp-json/ | 301 — not WordPress |
| https://www.enaahtig.ca/sitemap.xml | 200 — Wix sitemapindex. pages-sitemap lastmod **2026-08-18**, event-pages 2025-03-07, blog-posts 2024-11-26 |
| https://www.enaahtig.ca/pages-sitemap.xml | 200 — 11 pages: services, gallery, about, updates, copy-of-careers-1, aoda-statement, root, locations, volunteer, donate, membership |
| https://www.enaahtig.ca/services | 200 — ~15K chars, all programmes. FIND |
| https://www.enaahtig.ca/locations | 200 — every office address, phone, fax and intake email. Confirms a **Simcoe County** mental-health office in Orillia |
| https://www.enaahtig.ca/about, /updates, /membership | **NOT LOADED** — open |
| https://mamaway.ca/ (via www.mamaway.ca 301) | 200 |
| https://mamaway.ca/wp-json/wp/v2/pages?per_page=100 | 200, 20 pages with `modified` timestamps. `/clinic-information/` **2026-08-07** |
| https://mamaway.ca/sitemap_index.xml | 200 — Yoast; tribe_venue/tribe_organizer sitemaps lastmod 2026-08-18 |
| https://mamaway.ca/{clinic-information, services-overview, mental-health-services, contact-us}/ | all 200. FIND |
| https://mamaway.ca/{red-road-to-recovery, addictions-services, indigenous-healing, wiijinokiiwag, health-nutrition-promotion, our-team-new}/ | **NOT LOADED** — open |
| https://mamawaywiidokdaadwin.ca / .com | curl 000 both — not the org's domains |
| https://www.metisnation.org/ | 200 |
| .../wp-json/wp/v2/pages?per_page=100 | 200, 100 pages (paginated; I did not page past 1) |
| .../wp-json/wp/v2/types | 200 — reveals CPTs `events`, `news`, `careers`, `mno_business`, `elementor_library`, `elementskit_*` |
| .../wp-json/wp/v2/pages?search={disability, long term care, georgian bay, Midland} | 3 returned junk (staff bios); `search=Midland` returned **invalid JSON** (parse error). REST search unusable here |
| .../programs-and-services/healing-wellness/ | 200 — index; href harvest yielded 11 sub-pages |
| .../healing-wellness/community-support-services-program/ | 200. **TOP FIND** — Midland site + ODSP form help |
| .../healing-wellness/metis-family-wellbeing-program/ | 200 — Midland site, no disability hook |
| .../community-councils/community-council-contacts/ | **404** (themed 404 page, not a server 404) |
| .../community-councils/council-contacts/ | 200 — Georgian Bay Métis Council, Midland. The 404 above was a moved URL, as the runbook rule predicts |
| .../programs-and-services/offices-staff/ and /offices-staff/ | both returned nothing on a Simcoe keyword grep — wrong slugs, not verified absences |
| .../healing-wellness/{aging-at-home-program, cancer-care, diabetes-awareness-strategy, health-promotion, health-resource-project-virtual-care-program, health-research-initiatives-projects} | **NOT LOADED**. Aging at Home is 65+ (out of V1 scope); the Virtual Care Program and Health Promotion are open |
| https://www.ontarioaboriginalhousing.ca/ | 200 |
| .../wp-json/wp/v2/pages?per_page=100 | 200, 39 pages with `modified` |
| .../programs/ishp | 200 — provider RFP, excluded |
| .../rental-housing/all-properties | 200 but **JS-only** — strips to 1,651 chars, no property data. Simcoe stock UNRESOLVED |
| https://binnoojiiyag.ca → https://www.binnoojiiyag.ca/ | 200 |
| .../wp-json/wp/v2/pages?per_page=100 | 200, 36 pages, **zero service pages**; `/careers/` modified **2026-08-17** |
| .../services/ + href harvest | 200 — recovered 14 `/service/<slug>/` URLs (another invisible CPT) |
| .../service/{coordinated-service-planning-urgent-response, jordans-principle-and-post-majority-care, nursing, child-youth-mental-health-addictions, education-liason} | all 200. TWO TOP FINDS + one verified exclusion |
| .../about/communities/ , /contact/local-offices/ , /contact/ | all 200 — member communities + five in-geography offices + CAS partners |
| .../service/{alternative-care, anti-human-trafficking, circle-facilitation, cultural-services, family-connections, family-service, volunteer-services, youth-in-transition, youth-justice} | **NOT LOADED** — `youth-in-transition` is the likely 18-transition service and is the biggest single gap. Open |
| https://dnaagdawenmag.ca | curl 000 |
| https://www.dbcfs.ca | curl 000 |
| https://onwg.org | curl 000 |
| https://orillianativewomen.ca | curl 000 |
| https://orillianativewomensgroup.ca | curl 000 |
| https://www.onwg.ca | curl 000 |
| https://www.georgianbaymetis.com | curl 000 |
| https://georgianbaymetis.ca / https://www.georgianbaymetis.ca | curl 000 |
| https://gbmc.ca | 200 but redirects to https://elnamedical.com/ — unrelated commercial site |
| https://ofifc.org | **403** — not retried via jina. Open |
| https://iphcc.ca | 200 root only — **member list NOT enumerated.** Open |

### URLs that blocked me
- `https://ramafirstnation.ca/*` — Cloudflare "Just a moment..." on every path. **Worked around** via `https://r.jina.ai/https://...`, and I confirmed the returns were real body content (health-programme prose, staff roles, director's name and extensions) rather than navigation chrome.
- `https://www.bfhc.ca/` — TLS cipher mismatch on HTTPS for both curl and jina. **Worked around** via plain HTTP.
- `https://ofifc.org/` — 403 to curl. **NOT worked around.** The brief asked me to check the OFIFC programme list against what BNFC should be running; I did not. Instead I read BNFC's own programme pages directly, which is better evidence for what BNFC actually runs but does not surface programmes BNFC has and does not publish.
- `https://www.ontarioaboriginalhousing.ca/rental-housing/all-properties` — JS-rendered. Not worked around; Chrome MCP would resolve it.

### Verified absences, with method and source
- **Beausoleil FN Social Services has no published programme detail.** Method: loaded `https://www.chimnissing.ca/socialservices.html` (HTTP 200, full page) — the page's own text is "More information about the Social Services program in Beausoleil First Nation will be coming soon!" This is the operator saying so, not a fetch failure.
- **Dnaagdawenmag Binnoojiiyag's Mental Health & Wellness does not cover Simcoe.** Method: loaded `/service/child-youth-mental-health-addictions/` (HTTP 200) and read the funding restriction verbatim.
- **BNFC's Akwe:Go and Wasa-Nabin pages contain no disability eligibility.** Method: loaded both pages (HTTP 200) and read complete body text.
- **Chimnissing.ca publishes no sitemap.** Method: `/sitemap.xml` and `/sitemap_index.xml` both returned a plain Apache 404 HTML document (not a themed 404). Nav href harvest used instead.
- **Enaahtig is not WordPress.** Method: `/wp-json/` returned 301; `/sitemap.xml` returned a Wix-generated `sitemapindex` with `generatedBy="WIX"`.
- **Not verified absences (fetch-only, flagged as such):** the Georgian Bay Métis Council website; any Orillia Native Women's Group website; any Aboriginal Health Access Centre in Simcoe. All three rest on failed domain guesses or an un-enumerated member list, and per the runbook a fetch-only "not found" is not a verified absence.

### Open items — what I would do next
1. **Orillia Native Women's Group** — appears in Rama First Nation's own July 2023 directory as a "Mental Health & Addiction Support Service Provider" at **705-329-7755**. Five domain guesses all failed. It is an in-geography Indigenous organisation cited by an independent source (test 1 passed) with a published phone (test 5 passed) — but no service or eligibility prose (test 4 failed). **Highest-value unfinished lead on this axis.** Needs one WebSearch or a Chrome MCP look.
2. **Dnaagdawenmag Binnoojiiyag `/service/youth-in-transition/`** — almost certainly the 18-transition / post-majority stream, which is squarely the product's Get→Keep territory. One fetch away.
3. **Mamaway `/red-road-to-recovery/` and `/addictions-services/`** — two named workers and a withdrawal-management service already confirmed by phone number on `/contact-us/`; the eligibility prose is unread. Two fetches away.
4. **OAHS Simcoe rental stock** — `/rental-housing/all-properties` is JS-only. Chrome MCP would settle whether OAHS owns Indigenous rental housing in Barrie/Orillia, which would be a genuine housing row.
5. **IPHCC member list** (`iphcc.ca`) — to confirm or refute my inference that Simcoe has no AHAC and that Mamaway is the functional equivalent.
6. **OFIFC programme list** (403 to curl; try jina) — to check whether BNFC runs OFIFC programmes it does not publish, particularly any children's special-needs stream.
7. **Phone re-verification before shipping** — the Beausoleil Family Health Centre pages are 2023-stamped over 2010-era programme copy, and Rama's health pages carry no 2026 date. Both organisations are demonstrably live; their *service lists* are what need a call.
8. **Enaahtig `/about` and `/updates`** — unloaded; `/updates` would firm up the currency picture behind a sitemap date that sits over visibly COVID-era copy.

### Counters
- **Ran out of search: NO — I never used WebSearch at all. 0 of the ~200-call shared ceiling consumed by this sub-agent.**
- **Tool calls: 31.** 1 × ToolSearch, 29 × Bash (each running 1–8 curl fetches; ~85 HTTP requests total), 1 × Write. No WebSearch, no WebFetch, no Chrome MCP.
- **Runtime:** single continuous session, no interruption.
- **Candidates recorded: 32.** By first-word confidence rating — **HIGH 10**, MEDIUM-HIGH 3, MEDIUM 14, LOW-MEDIUM 1, LOW 4. Plus 9 verified negatives / corrected hypotheses and 8 open items.
- **Net-new to the project: 32 of 32.** The project carried no Indigenous entity of any kind before this sweep.
