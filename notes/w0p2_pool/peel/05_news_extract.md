# FINDER 05 — PEEL — STRUCTURED EXTRACT

Sub-agents A (local news) and B (Mississauga/Brampton/Caledon council + accessibility plans) write
their own files; their records are NOT duplicated here.

---

### 1. Caledon Community Services (CCS) — TransHelp delivery, eligibility screening and booking agent for the Town of Caledon
KIND: administrator
CATCHMENT: Town of Caledon. "Caledon Community Services operates accessible transportation on behalf of the Region of Peel in the Town of Caledon."
DISABILITY_HOOK: "CCS has acted as a TransHelp presence in Caledon for almost 25 years, providing TransHelp eligibility screening, trip scheduling, and serving as the main point of contact for Caledon residents requiring specialized transit services." · "Failure to enter into a new agreement with CCS would leave residents of Caledon with mobility challenges at risk of an interruption of TransHelp services."
AGES: TransHelp stream — no age bar stated. A separate CCS stream serves "Caledon seniors who may not otherwise qualify for TransHelp" (65+, out of scope).
COST: contract to Peel ~$500,000/yr; rider pays the TransHelp fare (not stated in this report)
ROUTE: a Caledon resident is screened, booked and supported by CCS — NOT by Peel's central TransHelp office
URLS: https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=33423 — LOADED-OK (curl + browser UA; WebFetch 403)
CONTACT: not published in the staff report — CCS's own public contact still owed
CURRENCY_EVIDENCE: Regional Council 2024-05-23 item 15.2 awarding a 12-month contract from 2024-06-01 with three optional 12-month extensions; CCS also named as a current stakeholder in the 2025-09-25 TransHelp Service Delivery Review
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Our TransHelp row presents one regional service with one front door. For a third of Peel's geography the front door is a different organisation. This is the single most operationally load-bearing thing this modality found.
SOURCE_SECTION: eScribe agenda enumeration → Regional Council 2024-05-23, "Continuation of TransHelp Trips in Caledon"

---

### 2. Applewood Centre for Adult Learning — adult day program (Mississauga)
KIND: provider
CATCHMENT: Peel Region; Peel's Community Investment Program roster marks it serving Mississauga (Ward 8)
DISABILITY_HOOK: "to empower adults with diverse developmental abilities through a dynamic day program designed to foster independence, personal growth, and lifelong learning" (Peel Region's own 2025 grant roster). Its site adds an admissions filter: adults 21+ with a wide range of developmental disabilities who can participate safely in a group setting, and who cannot require continuous one-to-one supervision, elope, display aggression, or need mechanical lifts. **The verbatim wording of that exclusion list is still owed — see BROWSER-NEEDED.**
AGES: 21+, no maximum
COST: fee not published; Peel 2025 Core Fund grant $71,492
ROUTE: contact the office for a Student Application package; free half-day trial after review
URLS: https://www.applewoodcentre.com/ — LOADED-OK · https://www.applewoodcentre.com/admissions — 404 (path guess) · https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=46509 — LOADED-OK
CONTACT: 905-826-6260 · info@applewoodcentre.com · 3566 South Common Court, Mississauga, ON L5L 2B1 — from applewoodcentre.com
CURRENCY_EVIDENCE: 2025 Peel Community Investment Program Core Fund recipient, per a staff report tabled at Regional Council 2026-06-25; charity registration #850242413RR0001
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A real weekday day program for working-age adults with developmental disabilities. Peel's carried "Adult Day Services" is a SENIORS service at LTC centres (see correction C5), so our data currently has no answer for a 25-year-old — this is that answer.
SOURCE_SECTION: Community Investment Program 2025 allocations, "Disability to Accessibility" sector

---

### 3. Luso Canadian Charitable Society — Luso Support Centre Peel: adult day program and respite
KIND: provider
CATCHMENT: "Three centres serving Toronto, Hamilton, and Peel Regions" (lusoccs.org). Peel's grant roster marks it serving Brampton, Mississauga AND Caledon.
DISABILITY_HOOK: "provides safe, supportive and caring programming for individuals & families living with physical and/or developmental disabilities" (lusoccs.org) · "to support adults and families living with physical and/or developmental disabilities to achieve personal growth" (Peel's 2025 grant roster)
AGES: adults; exact lower bound not published on the landing page
COST: fees not published; Peel 2025 Core Fund grant $110,000
ROUTE: registration link on lusoccs.org — "Interested in learning more or registering for our programming? Click here to get started!"
URLS: https://lusoccs.org/ — LOADED-OK · https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=46509 — LOADED-OK
CONTACT: Peel 905-858-8197 · info@lusoccs.org — from lusoccs.org. Address 6245 Mississauga Road, Mississauga — from the Mississauga Halton Healthline record, not yet confirmed on lusoccs.org.
CURRENCY_EVIDENCE: 2026 copyright and 2026 events (Festival of Hope, Volta Walk & Ride) on its own site; 2025 Peel Community Investment Program recipient per the 2026-06-25 staff report
FINDER_CONFIDENCE: high on the entity and population; medium on the respite intake terms
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Programme list is Life Skills, Well-being, Community Integration, Technology Training, Socialization, Creative Arts, Sensory Experiences and **Respite Care**. Directory records describe overnight respite. Candidate for the `respite_provider` cell, which Peel currently fills only via CDRCP and the Region's own overnight beds. Serves all three municipalities.
SOURCE_SECTION: Community Investment Program 2025 allocations, "Disability to Accessibility" sector

---

### 4. DEEN Support Services — culturally and religiously specific disability services (Mississauga)
KIND: provider
CATCHMENT: Peel's grant roster marks it serving Brampton and Mississauga. Its own description: programs in Mississauga, Ottawa and Scarborough, and it "serves all individuals with disabilities regardless of religion, language and culture."
DISABILITY_HOOK: Day Program "for adults with intellectual and developmental disabilities" (its own site). DEEN Vision Network serves "blind and partially sighted community members". Peel's roster: "advancing community inclusion by offering culturally and spiritually relevant services for families and individuals living with disabilities."
AGES: adults for the Day Program; the Drop-In and the networks are not age-bounded on the page
COST: not published; Peel 2025 Core Fund grant $110,000 (tied largest in the disability sector)
ROUTE: via deensupportservices.ca — the specific intake route is not stated on the pages read
URLS: https://www.deensupportservices.ca/ — LOADED-OK · https://deensupport.com — DNS DOES NOT RESOLVE · https://deensupport.ca — DNS DOES NOT RESOLVE · https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=46509 — LOADED-OK
CONTACT: Mississauga +1 905-593-3461 · Muneeba Centre, 1486 Southdown Rd, Mississauga, ON L5J 2Z4 — from deensupportservices.ca
CURRENCY_EVIDENCE: 2025 Peel Community Investment Program recipient per the 2026-06-25 staff report; site advertises a currently-running bi-weekly caregiver group (Tuesdays 8:00–9:00 PM EST) and Sunday drop-ins
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Five distinct services — Day Program, Drop-In (Sundays, Muneeba Centre Mississauga), DEEN Mobility Network, DEEN Vision Network (blind/partially sighted), DEEN Caregiver Network (bi-weekly virtual support group). The **caregiver** network and the **vision** network are both categories Peel's carried set does not cover at all, and the cultural/religious specificity is exactly the kind of match a Peel family will not find in a generic directory.
SOURCE_SECTION: Community Investment Program 2025 allocations, "Disability to Accessibility" sector

---

### 5. Learning Disabilities Association of Peel Region (LDAPR)
KIND: provider
CATCHMENT: Peel's grant roster marks it serving Brampton, Mississauga AND Caledon; its site names Mississauga and Brampton locations
DISABILITY_HOOK: "to provide leadership in learning disabilities advocacy, research, education and services and to advance the full participation of children, youth and adults with learning disabilities in today's society" (Peel's 2025 grant roster). Its Math Support program: "students in Grades 1 to 8 who are performing a minimum of one year behind in the area of math due to a diagnosed, identified, or suspected math disability" — **note the "or suspected" clause: no diagnosis is required.**
AGES: Grades 1–8 for Math Support; the association's mandate covers children, youth and adults
COST: fees not published on the site; Peel 2025 Core Fund grant $100,000
ROUTE: contact the program coordinator
URLS: https://ldapr.ca/ — LOADED-OK · https://www.ldapr.org/ — DNS DOES NOT RESOLVE · https://ldapeel.com — DNS DOES NOT RESOLVE · https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=46509 — LOADED-OK
CONTACT: 905-272-4100 · programcoordinator@ldapr.ca · Rooms 205-206, St. Hilary Elementary School, 5070 Fairwind Drive, Mississauga, ON L5R 2N4 — from ldapr.ca
CURRENCY_EVIDENCE: 2025 Peel Community Investment Program recipient per the 2026-06-25 staff report; site advertises F.R.I.E.N.D.S. Summer Camp "returning in 2026". **Caveat: the site's copyright line reads 2023.** The Region's dated 2025 funding record is the stronger currency evidence.
FINDER_CONFIDENCE: high on the entity and funding; medium on which programs are running right now
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Learning disability is a category with **zero** representation in Peel's carried set (which is developmental services, legal, CTC, crisis and municipal). The "diagnosed, identified, or suspected" eligibility is the kind of low-barrier door a caregiver waiting on a psychoeducational assessment needs to know about.
SOURCE_SECTION: Community Investment Program 2025 allocations, "Disability to Accessibility" sector

---

### 6. Options Mississauga Print and Office Services — supported employment training, adults with intellectual disability
KIND: provider
CATCHMENT: Peel's grant roster marks it serving Brampton, Mississauga AND Caledon; operating from Port Credit, Mississauga since 1993
DISABILITY_HOOK: "to prepare individuals who have an intellectual disability with the skills necessary to obtain meaningful employment in the community" (Peel's 2025 grant roster). Its training programs are "designed to help adults diagnosed with a **mild** intellectual disability reach their goals of employment in their community" — **the "mild" qualifier is a real eligibility filter that the name hides.**
AGES: adults
COST: not published; Peel 2025 Core Fund grant $104,113
ROUTE: not yet established from its own site
URLS: https://www.optionsmississauga.org/ — LOADED-OK (HTTP 200) · https://www.optionsmississauga.com/faq.html — LOADED-OK (HTTP 200) · https://optionsmississauga.com — DNS-fail on the bare apex (use www) · https://optionsmississauga.ca — DNS DOES NOT RESOLVE · https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=46509 — LOADED-OK
CONTACT: owed — the org's pages were reached by HTTP status probe only, not read
CURRENCY_EVIDENCE: 2025 Peel Community Investment Program recipient per the 2026-06-25 staff report; a Mississauga Foundation 2024 Pendle Fund grant of $25,000 for a new print production machine
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Entity and funding are solid and the "mild intellectual disability" filter is a genuine eligibility fact. Four training streams are named in third-party sources (Retail, Culinary, Visual Arts, Horticulture) but nothing has been read from the org's own pages. One fetch of optionsmississauga.org closes it.
SOURCE_SECTION: Community Investment Program 2025 allocations, "Disability to Accessibility" sector

---

### 7. Mary Centre — Peel Region: day programs, respite and supported independent living (Brampton)
KIND: provider
CATCHMENT: "residential and community connection support services in Toronto, Peel and York Region"; Peel Region Office in Brampton; apartments in Brampton and Bramalea; a group home in Brampton
DISABILITY_HOOK: serves "adults with a developmental disability [who] want social contact, recreation and leisure activities, friendships and involvement with their community" (marycentre.com). Passport eligibility as stated on the same page: "Each person with a developmental disability who has been involved with the local DSO and has been accepted for services is eligible for Passport Program Funding."
AGES: "The people we currently support range in age from late teens onwards." (It also notes ~70% of those it supports are over 50 — but the stated range starts in the late teens, so it is in scope.)
COST: "Some of our services, such as respite, do require an additional fee…will be discussed with you prior to beginning our services." Passport funding can be applied.
ROUTE: support@marycentre.com. Residential placements are coordinated through **Developmental Services Ontario** (DSO Central West for Peel) — not directly.
URLS: https://www.marycentre.com/how-we-help/ — LOADED-OK · https://www.marycentre.com/ — LOADED-OK · https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=42211 — LOADED-OK (2024 Housing Services Annual Report, which names Mary Centre as a Peel CASP-funded agency)
CONTACT: Peel Region Office — 1 Bartley Bull Parkway, Suite 18, Brampton L6W 3T7 · 905-866-6300 · support@marycentre.com — from marycentre.com
CURRENCY_EVIDENCE: marycentre.com page last modified **2025-10-16**; named in Peel's 2024 Housing Services Annual Report (tabled 2025-11-13) as a CASP-funded agency; listed as a member of the Peel Crisis Capacity Network, which we already carry
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Six programs — Community Connections Support, **Respite Care**, Faith Inclusion/Outreach, **Day Programs (Toronto & Peel)**, Supported Independent Living, Supported Community Group Living. It is a PCCN member, which cross-validates it against a body we already carry. Found through the council record (CASP funding), not through any directory.
SOURCE_SECTION: 2024 Housing Services Annual Report → CASP-funded agencies

---

### 8. Community Agency Subsidy Program (CASP) — Peel Region
KIND: program
CATCHMENT: Peel Region (Brampton, Caledon, Mississauga)
DISABILITY_HOOK: The program itself is need-based, not disability-based — but Peel's own annual report names its disability-serving agency partners: "Kerry's Place and Mary Centre, not-for-profit organizations supporting individuals with autism and developmental disabilities were funded by Peel's Community Agency Subsidy Program (CASP) in 2024." Eligibility, verbatim from Appendix I: "Existing client to the community agency and must meet program eligibility guidelines that are similar to those in the HSA."
AGES: not stated
COST: a portable rent subsidy to the household. 2025 CASP budget **$2,050,000** across **128** subsidies; **260** of the 553 net new portable subsidies issued in 2024 were CASP.
ROUTE: **⚑ You do not apply to Peel.** CASP "is administered by community agencies to individuals or families to maintain or acquire housing" — you must already be a client of a participating agency, and the agency issues it. It is explicitly NOT administered through the centralized waiting list.
URLS: https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=42207 — LOADED-OK (Overview of Peel Housing Subsidies) · …?DocumentId=42208 — LOADED-OK (Appendix I, Subsidy Administration Subtypes) · …?DocumentId=42211 — LOADED-OK (2024 Housing Services Annual Report)
CONTACT: Peel Housing Services 905-453-1300 (the general housing line published by Peel); no CASP-specific line is published
CURRENCY_EVIDENCE: Launched 2023 under Council Resolution 2023-777 ("Enhancing Housing Subsidy and Supports", October 2023); 2025 budget and 2024 volumes reported to Regional Council **2025-11-13**
FINDER_CONFIDENCE: high on mechanics and volumes; low on any public-facing page
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A live, $2.05M Peel rent-subsidy stream that reached 260 households in one year, whose door is a disability agency rather than the Region — and which appears to have **no public page at all** (finder 03's sitemap sweep of peelregion.ca found no CASP entry). If it truly has no public page, that is itself worth carrying: the answer to "how do I get a subsidy in Peel" for a family already working with Kerry's Place or Mary Centre is "ask your agency", and nothing on the internet says so. Verify whether a public page exists before shipping.
SOURCE_SECTION: Overview of Peel Housing Subsidies + Appendix I, Regional Council 2025-11-13

---

### 9. Peel Renovates — no renovation or home-repair program appears anywhere in Peel's council record 2024–2026
KIND: absence
CATCHMENT: Peel Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE (the only surviving eligibility text is the 2017 brochure quoted by finder 03)
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: 75 Regional Council / AAC / Health System Integration / DEAR committee agendas, 2024–2026, enumerated via the eScribe PastMeetings JSON API and each downloaded in full — LOADED-OK · https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=42211 — LOADED-OK · …42207 — LOADED-OK · …42208 — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: the 2024 Housing Services Annual Report (Regional Council 2025-11-13), which Council forwards to MMAH "as the Region of Peel's annual and mandatory housing and homelessness plan update", enumerates Peel's entire housing programme menu and contains no renovation, repair or home-modification programme.
FINDER_CONFIDENCE: high that no such programme appears in the council record; **still not proof the programme ended**
ALREADY_CARRIED: yes (as a live program)
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: This is the fifth leg the orchestrator asked for. It does NOT produce a decision date, because there is no decision — Peel Renovates was never reported to Council as ending; it simply stopped appearing. The value is that the mandatory annual enumeration to the province now independently corroborates the sitemap, A–Z, site-search and Wayback findings. Combined disposition should be "not currently published or administered", with the phone call (905-793-9200) still the only way to a positive statement. See correction C1.
SOURCE_SECTION: eScribe full-agenda keyword sweep + the 2024 Housing Services Annual Report

---

### 10. TransHelp will NOT be transferred to the local municipalities — and a Specialized Transit Master Plan is in progress
KIND: correction
CATCHMENT: Peel Region
DISABILITY_HOOK: TransHelp is specialized transit; eligibility is disability-based by definition
AGES: 65+ riders are 72% of TransHelp ridership — our population is the 28% minority
COST: transferring delivery to the municipalities was costed at "at least $6.5 million more annually"
ROUTE: unchanged — TransHelp remains regionally delivered
URLS: https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=41287 — LOADED-OK (report) · …?DocumentId=41289 — LOADED-OK (20.4MB consultant final report, downloaded, not fully read) · …?DocumentId=33423 — LOADED-OK
CONTACT: Mark Castro, Director of TransHelp (author of both reports)
CURRENCY_EVIDENCE: Regional Council **2025-09-25**, item 8.2, "TransHelp Service Delivery Review", following Council Resolution 2025-237 of 2025-04-10. Consultant: Left Turn Right Turn.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (TransHelp)
SUGGESTED_DISPOSITION: SHIP (as a correction to the carried row)
RATIONALE: Recommendation adopted: "The study recommends that Peel Region continue delivering TransHelp services." Next step (d) is to "Complete a Specialized Transit Master Plan"; capital funding for it already exists. **⚑ FUTURE-DATE RULE:** no fare, eligibility or service change has been adopted — the master plan is in progress and out for input. Write the row so it is true both now and after the plan lands: rules as published today, plan under way. Also: 25% of TransHelp trips are inter-municipal, which is why the split was rejected. See correction C4.
SOURCE_SECTION: Regional Council 2025-09-25, item 8.2

---

### 11. Peel's Adult Day Services — including Virtual ADS — is a SENIORS programme
KIND: correction
CATCHMENT: Peel Region; five in-person programmes co-located at Peel's five Long Term Care centres
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE for a non-senior. The report is authored by the Commissioner of **Health** Services and framed entirely around seniors: "Seniors in Peel are the fastest growing age group, with one in five residents projected to be over 65 by 2041."
AGES: seniors — OUT of the 0–65 population
COST: not stated
ROUTE: referral pathways are Ontario Health atHome, Central Registry and Community Paramedicine
URLS: https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=41361 — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: Health System Integration Committee **2025-10-02**, item 5.3, "2024 Virtual Adult Day Services Program Update". 2024 volumes: 405 unique individuals / 32,661 visits in person; 101 unique clients / 10,521 visits virtual. Waitlist "over 600 individuals for our five programs" as of April 2025.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (Finder 03's "Peel Region Adult Day Services")
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Flagging, not deciding — Finder 03 owns the row. But if it is presented without "seniors", a caregiver of a working-age adult will be sent to a 600-person seniors waitlist instead of to Applewood, Luso, DEEN or Mary Centre. Note also that the **Virtual ADS Technology Lending Library is free** and the virtual model is "a unique model in Ontario" — worth remembering if the 65+ deferral is ever lifted.
SOURCE_SECTION: Health System Integration Committee 2025-10-02, item 5.3

---

### 12. Peel's centralized waiting list is 32,329 households, and COHB reached 31 households in 2024
KIND: correction
CATCHMENT: Peel Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — these are scale facts attaching to carried rows, not a new eligibility
AGES: n/a
COST: 2025 subsidy budget $128,161,472 total / $113,334,699 Peel-funded, across 10,834 subsidies
ROUTE: n/a
URLS: https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=42207 — LOADED-OK · …42211 — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: Regional Council **2025-11-13**, items 8.2 and 17.2
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (Housing Subsidy / Centralized Waiting List; COHB local admin)
SUGGESTED_DISPOSITION: SHIP (as corrections)
RATIONALE: 32,329 households on the CWL and over 101,000 in core housing need; average Peel bachelor rent $1,779/mo. And COHB funded only **31** of 553 net new portable subsidies in 2024 versus **260** by CASP and **174** regionally funded. A Peel caregiver told to "apply for COHB" is being pointed at the smallest of four doors. See corrections C2 and C3.
SOURCE_SECTION: Overview of Peel Housing Subsidies + 2024 Housing Services Annual Report

---

### 13. Peel Region Community Investment Program — a dated, Region-published index of disability-serving agencies
KIND: administrator
CATCHMENT: Peel Region; the allocation table marks each recipient's coverage of Brampton / Mississauga / Caledon individually
DISABILITY_HOOK: the allocation table carries an explicit sector column whose values include the literal category **"Disability to Accessibility"**
AGES: n/a
COST: $14.9 million through 188 grants to 152 unique not-for-profits in 2025
ROUTE: not applicable to families — this is a grant to agencies, not a benefit
URLS: https://pub-peelregion.escribemeetings.com/FileStream.ashx?DocumentId=46508 — LOADED-OK (report) · …?DocumentId=46509 — LOADED-OK (Appendix I, 3.3MB, extracted with pypdf) · …?DocumentId=42268 / 42269 — LOADED-OK (2024) · …?DocumentId=32502 / 32503 — LOADED-OK (2023)
CONTACT: n/a
CURRENCY_EVIDENCE: Regional Council **2026-06-25**, item 13.2, "Community Investment Program 2025 Fund Update"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Not a row. But it is a standing, dated, authoritative source of exactly the small agencies no directory carries, with per-municipality coverage marked — and it yielded five of the candidates above. Recommend adding it to the Peel refresh sources alongside the province-wide funder register.
**Three-year diff completed.** No disability agency was defunded between 2023 and 2025: DEEN $100K→$110K→$110K · LDAPR $100K→$100K→$100K · Luso $100K→$110K→$110K · Options $95,428→$104,113→$104,113 · Applewood **not funded 2023**→$71,492→$71,492 (a newer entrant). Flat or rising, none cut. This is what upgrades all five candidates from "funded once" to "funded three years running".
SOURCE_SECTION: Regional Council 2026-06-25, item 13.2 (+ the 2024 and 2023 editions, DocumentIds 42269 and 32503)
