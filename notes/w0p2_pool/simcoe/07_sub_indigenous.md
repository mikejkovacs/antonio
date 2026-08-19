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

---

## HUNT RECORD
(in progress — see final version)
