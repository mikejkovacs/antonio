# FINDER 07 — SUB-AGENT A: INDIGENOUS AXIS — County of Simcoe (+ Barrie, Orillia)

STATUS: IN PROGRESS (written early per host-sleep protocol; re-saved as the hunt proceeds)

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

---

## HUNT RECORD
(in progress — see final version)
