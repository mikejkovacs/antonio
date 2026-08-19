# York W0P2 — STRUCTURED EXTRACT of the 04-PROVINCIAL→LOCAL-DELIVERY file family
Source files: `york/04_provlocal.md` · `york/04_provlocal_hunt.md` · `york/04_sub_a_earlyintervention.md` · `york/04_sub_b_adp_eo_athome.md`
Judged ALREADY_CARRIED against `00_inventory_york.md`. No cross-family dedup attempted.
Shape copied from `01_municipal_extract.md`.

---

### 1. SmartStart Hub for York Region — Children's Treatment Network of Simcoe York
KIND: designation (provincial program, local lead agency)
CATCHMENT: "You and your child or youth live in Simcoe County or York Region"; Toronto residents are directed to Surrey Place
DISABILITY_HOOK: "You have concerns about their development. No diagnosis is needed."; provincial guidelines: SmartStart Hubs serve "children and youth whose families have concerns about their development and/or day-to-day functioning related to development" and "A diagnosis is not required to access the SmartStart Hub."
AGES: agency states "from birth up until their 19th birthday (or until completion of high school)"; the provincial guideline allows "birth until the age of 19, or up to age 21 if they are in school" — NOTE THE MISMATCH, the agency states a narrower ceiling than the province permits
COST: "There is no cost for SmartStart Hub services."
ROUTE: self-referral — "A referral can come from you, or with parent/guardian permission, a family physician, the education or health care system"; phone 1-866-377-0286 or the online referral form (forms.treat.ca); English or French; the province notes the Hub "will not be a mandatory access point"
URLS: https://www.ctnsy.ca/Program-Services/SmartStart-Hub.aspx — LOADED-OK · https://www.ctnsy.ca/smartstarthub.aspx — LOADED-OK · https://www.ctnsy.ca/Program-Services.aspx — LOADED-OK · https://www.ontario.ca/document/smartstart-hubs-guidelines/part-4-who-do-smartstart-hubs-serve — LOADED-OK · https://www.ontario.ca/page/smartstart-hubs — 404 · https://www.ontario.ca/page/find-services-your-child — 404
CONTACT: 1-866-377-0286
CURRENCY_EVIDENCE: CTNSY page headlined "Children's Treatment Network is now a SmartStart Hub!"; site events/news current to July 2026; provincial guidelines live
FINDER_CONFIDENCE: high (lead agent and sub-agent A reached it independently by different routes — service-tree enumeration vs the provincial guidelines — and transcribed the same eligibility and intake line)
ALREADY_CARRIED: organisation yes (`loc_ctn_simcoe_york`), designation no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Settles the inventory's open `smartstart_or_child_access` cell with first-party quoted eligibility, a working intake line and a no-diagnosis gate. Best carried as DEPTH on `loc_ctn_simcoe_york` rather than a new organisation.
SOURCE_SECTION: 04_provlocal.md — "SmartStart Hub for York Region"; 04_sub_a_earlyintervention.md — BLOCK 1

### 2. Oak Valley Health — Child Development Programs (CDP)
KIND: provider (holds THREE provincial lead-agency designations for York)
CATCHMENT: "serving York & Durham Regions; Peterborough, Northumberland, Haliburton Counties & City of Kawartha Lakes"; YRPSLP specifically "York Region children from birth to Junior Kindergarten entry"
DISABILITY_HOOK: per-program, quoted at records 3/4/5 below. Corporate-level: "three distinct services offering early identification and treatment for children with developmental needs"
AGES: birth to school entry (varies by program)
COST: NOT PUBLISHED at the corporate level; YRPSLP states "Services are free and a doctor's referral is not required"; Blind-Low Vision and Infant Hearing publish NO cost prose
ROUTE: KIDS Line 1-888-703-KIDS (5437); per-program referral forms
URLS: https://www.oakvalleyhealth.ca/clinics-departments/childbirth-children/childrens-health/childrens-health-additional-services/child-development-program/ — LOADED-OK · https://www.childdevelopmentprograms.ca/ — LOADED-OK · https://www.childdevelopmentprograms.ca/contact/about-us/ — LOADED-OK · https://www.childdevelopmentprograms.ca/page-sitemap.xml — LOADED-OK (47 URLs, lastmod 2026-03-06) · https://www.childdevelopmentprograms.ca/contact/locations/ — LOADED-OK but JS-ONLY · https://www.childdevelopmentprograms.ca/wp-admin/admin-ajax.php?action=store_search&... — LOADED-OK (25 sites recovered)
CONTACT: 379 Church St, Suite 309, Markham, ON L6B 0T1 — 905-472-7573, fax 905-472-7553; KIDS Line 1-888-703-KIDS (5437). Named current staff: Trisha Lawless (Director), Megan Rubenstein (Manager, YRPSLP), Shelley Feeney (Manager, Tri-Regional IHP + BLV), Jacquie Beauchamp and Louise Tanaka (Clinical Coordinators)
CURRENCY_EVIDENCE: page sitemap lastmod 2026-03-06; resource sitemap lastmod 2026-05-11; named current staff with live extensions
FINDER_CONFIDENCE: high (two independent domains — oakvalleyhealth.ca and childdevelopmentprograms.ca — plus York Region's own registry; and the lead agent and sub-agent A reached it independently)
ALREADY_CARRIED: no — **Oak Valley Health does not appear in the York inventory at all**
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A single uncarried organisation holds three provincial early-years designations for York children. Highest-value new organisation in this modality. NB the rename Markham Stouffville Hospital → Oak Valley Health is a rename, not a closure; york.ca's own registry still uses both names on different pages.
SOURCE_SECTION: 04_provlocal.md — "Oak Valley Health — Child Development Programs (CDP)"; 04_sub_a_earlyintervention.md — BLOCKS 3/4/5

### 3. York Region Preschool Speech and Language Program (YRPSLP)
KIND: designation (Ontario Preschool Speech and Language Program, York instance)
CATCHMENT: "provides help for York Region children from birth to Junior Kindergarten entry"
DISABILITY_HOOK: serves children "who have difficulty learning to communicate or to interact"; program focus is "prevention, early identification and treatment of speech and language problems"; "YRPSLP does not provide services for children attending publicly funded school."
AGES: birth to school entry (JK entry). **HARD DEADLINE: "Children may be referred to the York Region Preschool Speech and Language Program (YRPSLP) until May 31, prior to school entry (JK, SK or Grade 1 depending on your child's earliest enrolment)."**
COST: "Services are free and a doctor's referral is not required."
ROUTE: self-referral via KIDS Line 1-888-703-KIDS (5437), or download the referral form; professionals use the Speech & Language E.R.I.K. referral form
URLS: https://www.childdevelopmentprograms.ca/speech-and-language/ — LOADED-OK · https://www.childdevelopmentprograms.ca/speech-and-language/eligibility-criteria-referrals/ — LOADED-OK · oakvalleyhealth.ca CDP page — LOADED-OK · york.ca early-years registry ?page=4 — LOADED-OK
CONTACT: 1-888-703-KIDS (5437). SIX service sites, all CO-LOCATED IN YORK REGION'S OWN EIS OFFICES: Newmarket 17150 Yonge St S 5th Fl (1-877-464-9675) · Oak Ridges 13175 Yonge St (905-954-4011) · Keswick 24262 Woodbine Ave (905-989-1884) · Richmond Hill 50 High Tech Rd 4th Fl (905-762-1282) · Markham 9275 Markham Rd Unit 15 (905-762-1282) · Vaughan 9060 Jane St (1-877-464-9675)
CURRENCY_EVIDENCE: sitemap lastmod 2026-03-06; named lead SLPs with live extensions
FINDER_CONFIDENCE: high on the designation and lead agency; medium-high on the per-site lead-SLP names (single source, but it is the operator's own live map data)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A whole provincial program stream with no York row, carrying a caregiver-critical hard deadline (May 31 before school entry) that nothing else in Layer 1 would surface. ⚠ CORRECTION EMBEDDED: york.ca lists YRPSLP among its own services, which reads as Region-held; the lead agency is Oak Valley Health. Do not attribute it to York Region.
SOURCE_SECTION: 04_sub_a_earlyintervention.md — BLOCK 3; 04_provlocal.md — "Oak Valley Health"

### 4. Tri-Regional Infant Hearing Program
KIND: designation (Ontario Infant Hearing Program, York instance)
CATCHMENT: "Serves residents of York and Durham Regions, Peterborough, Northumberland and Haliburton Counties and the City of Kawartha Lakes."
DISABILITY_HOOK: "Screens all infants for permanent childhood hearing loss in hospital or in the family's local community"; "Assesses and identifies infants who are Deaf or hard of hearing through funded audiology services"; "Offers a wide range of communication programming services for infants and toddlers who are Deaf or hard of hearing, including instruction in American Sign Language, and Auditory Verbal Therapy"; purpose "identify hearing loss in infants prior to 3 months of age and provide communication programming by 9 months". TIERED GATES: 0–2 months corrected — "Are a permanent resident of Ontario and… Did not receive a hearing screen at birth in the hospital, or… Received a refer result on the hospital screen, and have no risk factors affecting hearing"; 2–6 months — referral if hearing risk factors identified; 6 months–6 years — must have a permanent hearing difference identified by a community audiologist first; 6+ years — NOT eligible, "should see community audiologist". Hard limit: "A history of ear infections or a speech and language delay, on their own, are not sufficient for a referral."
AGES: birth to 6 years; screening clinics "Infants under four months (corrected age)"
COST: **NOT QUOTED ANYWHERE REACHABLE** — MCCSS-funded, but the "free" is inferred. Flagged by sub-agent A; do not ship an unsourced "free"
ROUTE: community screening via online booking; audiology assessment via downloadable referral form; phone 1-888-703-5437 option/ext. 4
URLS: https://www.childdevelopmentprograms.ca/hearing/eligibility-criteria-and-referrals/ — LOADED-OK · https://www.childdevelopmentprograms.ca/hearing/ — LOADED-OK · https://www2.yrdsb.ca/schools-programs/elementary-school/child-care/early-intervention/tri-regional-infant-hearing — LOADED-OK · oakvalleyhealth.ca CDP page — LOADED-OK · york.ca registry ?page=3 — LOADED-OK · https://www.childdevelopmentprograms.ca/contact/locations/infant-hearing-screening-community-clinics/ — JS-only, recovered via store_search
CONTACT: 1-888-703-5437 x4; YRDSB publishes a direct line 905-762-1281 ext. 2810. Diagnostic ABR hub: Multi-Service Hub, 13175 Yonge Street, Oak Ridges (Richmond Hill) L4E 0G6 — 1-866-481-2607 x72684. FIVE York screening clinic sites: Whitchurch-Stouffville Public Library (2 Park Dr) · Markham Village Library (6031 Hwy 7) · Markham Early Years Centre (3990 14th Ave) · Thornhill Community Centre and Library (7755 Bayview Ave) · EIS Vaughan (9060 Jane St). Clinic caveat: "Screening clinics run on an as needed basis and may not always be scheduled for the same day/time at each location. An appointment is required."
CURRENCY_EVIDENCE: sitemap lastmod 2026-03-06; named current staff
FINDER_CONFIDENCE: high on lead agency, catchment, eligibility tiers and clinic sites; medium on cost
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills a hearing-services gap with unusually well-specified age gates that a caregiver cannot guess, and names five York clinic locations. ⚠ Note the program is ABSENT from York Region's own Children with Special Needs page — a family looking on york.ca will not find it.
SOURCE_SECTION: 04_sub_a_earlyintervention.md — BLOCK 5; 04_provlocal.md — "Blind-Low Vision and Infant Hearing"

### 5. Tri-Regional Blind-Low Vision Early Intervention Program
KIND: designation (Ontario Blind-Low Vision Early Intervention Program, York instance)
CATCHMENT: "York and Durham, the City and County of Peterborough, Northumberland and Haliburton Counties and the City of Kawartha Lakes"; corroborated in York Region's own words on its registry
DISABILITY_HOOK: "The Tri-Regional Blind-Low Vision Early Intervention Program provides family support services and early childhood vision consultation to families."; serves children "under the age of 6 and not yet in school" with a diagnosis of "blindness, low vision, or neurological visual impairment", or with vision concerns "impacting their daily functioning"; purpose "provide service to children from birth to school entry, who are blind or have vision loss". DELIVERY SUB-CONTRACT NAMED: "Consultation is provided by Early Childhood Vision Consultants (ECVC) from Surrey Place who are trained and knowledgeable in child development and visual impairment."
AGES: birth to school entry / under 6 and not yet in school (Oak Valley Health words it "birth to Grade 1 entry")
COST: **NOT QUOTED** — inferred, flagged
ROUTE: self-referral — "Anyone can make a referral…with informed consent from the family", explicitly including parents, physicians, eye care professionals; phone 1-888-703-KIDS (5437); fax the referral form to 905-472-7553 or 905-762-2115
URLS: https://www.childdevelopmentprograms.ca/vision/eligibility-criteria-and-referrals/ — LOADED-OK · https://www.childdevelopmentprograms.ca/vision/program-information/ — LOADED-OK · https://www.childdevelopmentprograms.ca/vision/ — LOADED-OK · oakvalleyhealth.ca CDP page — LOADED-OK · york.ca registry ?page=3 — LOADED-OK
CONTACT: 1-888-703-KIDS (5437); admin 379 Church St Suite 309, Markham L6B 0T1, 905-472-7573; Manager Shelley Feeney
CURRENCY_EVIDENCE: sitemap lastmod 2026-03-06; York Region's registry carries the same catchment prose
FINDER_CONFIDENCE: high on lead agency, catchment and eligibility; medium on cost
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Another whole provincial stream with no York row, and it surfaces Surrey Place (a Toronto agency) as a York-serving delivery body — a catchment relationship the geography crosswalk does not currently express.
SOURCE_SECTION: 04_sub_a_earlyintervention.md — BLOCK 4; 04_provlocal.md — "Blind-Low Vision and Infant Hearing"

### 6. York Region Early Intervention Services (EIS) — Infant and Child Development Services (ICDS)
KIND: program (the Infant and Child Development Program, York instance — delivered in-house by the CMSM)
CATCHMENT: "children from birth to school entry who live in York Region"
DISABILITY_HOOK: "supports families who have children from birth to school entry who live in York Region and have one or more of the following: An established risk: A diagnosed developmental disability, disorder or medical condition / A biological risk: Events that occurred prior to, during, or soon after a child's birth that may impact a child's development / Delays in development: Child demonstrates delays in developmental functioning including signs/red flags for Autism Spectrum Disorder (ASD)"; and the quantified gate "For children under 12 months, delays in development in one or more areas listed above / For children 12 months and older, delays in development in two or more areas"
AGES: birth to school entry. Exit rule: "Participation in the program ends when the child's development is no longer a concern, the child transitions to school, the family leaves York Region, or at any time parents/caregivers choose."
COST: "All early intervention services are provided at no cost" / "Minimal cost for materials may apply."
ROUTE: self-referral — parents call the KIDS Line 1-888-703-KIDS (5437); professionals send an ERIK developmental screen plus the referral form to EIS Intake or fax 905-762-2115
URLS: https://www.york.ca/support/childrens-services/children-special-needs — LOADED-OK (WebFetch + raw curl 200) · https://www.york.ca/support/childrens-services/early-years-support-services-registry (+ ?page=1..5) — LOADED-OK, all 51 entries read · https://www.york.ca/support/childrens-services/early-intervention-services — 404 (guessed path)
CONTACT: KIDS Line 1-888-703-KIDS (5437); fax 905-762-2115. SIX EIS offices: Georgina 24262 Woodbine Ave L4P 3E9 · Markham 9275 Markham Rd Unit 15 L6E 1A2 · Newmarket 17150 Yonge St L3Y 8V3 · Richmond Hill 50 High Tech Rd 4th Fl L4B 4N7 · Richmond Hill (Oak Ridges) 13175 Yonge St L4E 0G6 · Vaughan 9060 Jane St 2nd Fl L4K 0G5
CURRENCY_EVIDENCE: dated notice on the page — "Beginning early 2025, Inclusion Support Services (ISS) is enhancing our existing Consultation Request Form!"; reflects the current OAP/CMEY structure
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no — `loc_york_community_health_services` is carried for income support only
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The CMSM itself is the ICDP lead in York, which is unusual (most areas place it with a children's treatment centre or a community agency) and is a fact the model would otherwise get wrong. Notable funding fact quoted: "It is primarily funded by York Region, and in part by the Ontario Ministry of Children, Community and Social Services" — the Region is the PRIMARY funder.
SOURCE_SECTION: 04_sub_a_earlyintervention.md — BLOCK 2; 04_provlocal.md — "York Region Early Intervention Services (EIS)"

### 7. R.I.S.E. / Inclusion Support Services (ISS) — York Region, in-house
KIND: program (special needs resourcing in licensed child care — York's equivalent of Toronto's "Every Child Belongs")
CATCHMENT: "licensed child care, home care and after-school programs in York Region"; settings covered are "Licensed early learning and child care programs / Licensed home child care settings / Licensed after-school programs located in York Region"
DISABILITY_HOOK: "The Inclusion Support Services program supports early learning and child care programs who care for children with special needs from birth to age 13 in licensed child care, home care and after-school programs in York Region"; R.I.S.E. is "a series of wraparound supports available to early learning and child care programs to support the inclusion of all children with varying abilities"
AGES: birth to 13
COST: no cost (covered by "All early intervention services are provided at no cost")
ROUTE: **the referral is made by the CHILD CARE PROGRAM, not the family** — "All licensed Early Learning and Child Care (ELCC) programs can refer for support from Inclusion Support Services by submitting the below Consultation Request Form. If the request is for a child-specific consultation, programs will need to obtain parent/caregiver consent before submitting the request." Families: "Families requiring support may call the KIDS Line at 1-888-703-KIDS (5437) for assistance."
URLS: https://www.york.ca/support/childrens-services/children-special-needs — LOADED-OK · york.ca early-years registry (all pages) — LOADED-OK
CONTACT: KIDS Line 1-888-703-KIDS (5437)
CURRENCY_EVIDENCE: dated notice "Beginning early 2025, Inclusion Support Services (ISS) is enhancing our existing Consultation Request Form!"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Directly parallels a Toronto row the project already ships (Every Child Belongs) and closes the same cell for York. Structurally different from Toronto — **delivered in-house, no named delivery agencies** — and it includes "funding for classroom assistants". Funder is the Ministry of Education, not MCCSS. Attached sub-program PECE has its own gate: "Early learning and child care programs must already be enrolled with Inclusion Support Services to participate in the PECE Program."
SOURCE_SECTION: 04_sub_a_earlyintervention.md — BLOCK 8a; 04_provlocal.md — "R.I.S.E."

### 8. Ontario Health atHome — Central (York's home & community care body) [cell `oh_athome_branch`]
KIND: provider / intake_routing (the coverage cell this finder was assigned to own)
CATCHMENT: **"Areas Served: York Region, South Simcoe County, and parts of North Toronto and Etobicoke"** — quoted from the branch's own dated directory records (Markham and Newmarket offices, both Last Updated 2025-09-02). York named ENTIRE, with no municipal carve-out, in a sentence that demonstrably knows how to say "part of". ⚠ The CORPORATE site publishes no catchment prose for any area; the catchment lives only in the operator-linked regional healthline records
DISABILITY_HOOK: "People of all ages who are facing the challenges of age, illness, injury, or disability" — explicitly not an over-65 service, so directly in-population for the project's ≤65 scope
AGES: all ages, 0 through end of life
COST: covered by OHIP, no fee. Languages: English and French
ROUTE: **self-referral IS allowed** — "Anyone can make a referral to us on your behalf and with your consent – a family doctor, friend, family member, caregiver, neighbour and even you, yourself."; office record: "Call * no referral required for most services * referral through school for in-school services". Provincial intake 1-833-515-1234, "seven days a week, 365 days a year", "automatically direct your call to the nearest office from your calling location". Hours: administration Mon–Fri 8:30–4:30; telephone inquiries daily 8:30 a.m.–8:30 p.m.
URLS: https://www.healthcareathome.ca/ — **301 MOVED PERMANENTLY → ontariohealthathome.ca (rename proof)** · https://ontariohealthathome.ca/ — LOADED-OK · https://ontariohealthathome.ca/region/central/ — LOADED-OK (no catchment prose) · https://ontariohealthathome.ca/find-my-local-office/central/ — LOADED-OK · https://ontariohealthathome.ca/making-a-referral/ — LOADED-OK · https://ontariohealthathome.ca/home-care/ — LOADED-OK · https://ontariohealthathome.ca/community-care/school-supports/school-support-services/ — LOADED-OK · https://ontariohealthathome.ca/ontario-health-teams/ — LOADED-OK · https://www.centralhealthline.ca/displayService.aspx?id=130331 (Markham) — LOADED-OK, Last Updated 2025-09-02 · https://www.centralhealthline.ca/displayService.aspx?id=218969 (Newmarket) — LOADED-OK, Last Updated 2025-09-02 · https://ontariohealthathome.ca/region/central-east/ — LOADED-OK (negative check: no York municipality) · https://www.centralwesthealthline.ca/listServices.aspx?id=10121 — LOADED-OK (the West Woodbridge edge) · https://ontariohealthathome.ca/find-my-local-office/ — LOADED-OK but the postal lookup is a JS widget, **NOT DEFEATED**
CONTACT: **Markham (Central corporate) 11 Allstate Parkway Suite 500, L3R 9T8 — 905-948-1872** · **Newmarket 1100 Gorham Street Unit 1, L3Y 8Y8 — 905-895-1240** · North York 45 Sheppard Ave E Suite 600, M2N 5W9 — 416-222-2241 (in Toronto but explicitly serves York). Main 1-833-515-1234 · Central toll-free 1-888-470-2222 · TTY 711 · info.referral@ontariohealthathome.ca · Patient Experience 905-948-1872 ext. 7230. **No separate office in Vaughan, Richmond Hill, Aurora, King, Whitchurch-Stouffville, East Gwillimbury or Georgina** — those are served out of Markham/Newmarket/North York and in the home and school
CURRENCY_EVIDENCE: directory records **Last Updated September 2, 2025** (both York offices); live site; legal anchor **Ontario Regulation 187/22 under the Connecting Care Act, 2019**
FINDER_CONFIDENCE: HIGH on current name, offices, phones, intake rule, all-ages/OHIP-covered, and **that York Region is wholly within Central**. MEDIUM only on West Woodbridge (see rationale)
ALREADY_CARRIED: no — the inventory names "OH atHome: Central" as a header fact only; no row exists
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Settles the undispositioned `oh_athome_branch` cell, and **CONFIRMS the inventory header rather than correcting it**. The Simcoe-style northern split does NOT recur: Georgina and East Gwillimbury are Central (corroborated three ways, plus CTN's independent directory record naming Georgina inside the York/Simcoe service system). ⚠ **ONE EDGE, flag don't assert: WEST WOODBRIDGE (in Vaughan)** appears in the Central West footprint on three independent sources — the Central West healthline region facet "North Etobicoke, Malton, West Woodbridge" (returning the Brampton office), the Central West OHT geography on atHome's own site, and the legacy "York Region excluding west Woodbridge" phrasing — while the Central directory claims York entire. Carry the 1-833 "nearest office by location" rule, not a municipality→branch table. ⚠ Also: **Central ≠ York** — it extends into South Simcoe and parts of North Toronto/Etobicoke. **Name correction: the row must read "Ontario Health atHome", not HCCSS / Central LHIN / Central CCAC.**
SOURCE_SECTION: 04_provlocal.md — "THE `oh_athome_branch` ANSWER" and "RECONCILIATION"; 04_sub_b_adp_eo_athome.md — ITEM 1; 00_corrections_04_provlocal.md — C3

### 8b. Ontario Health atHome — School Health Support Services (the 0–18 disability route)
KIND: program (sub-program of record 8; the single most product-relevant piece for families of disabled children)
CATCHMENT: as record 8
DISABILITY_HOOK: the student must have a valid Ontario health card, be registered at a school under Ontario's *Education Act*, and experience "a significant disruption in school attendance, instruction or participation without the support of this program"
AGES: school-age
COST: not stated on the page; the parent service is OHIP-covered and no fee is published
ROUTE: ⚠ **the exception to self-referral.** Public/private school students — the **school principal or special education representative** submits the referral (parents may initiate via the school or via Ontario Health atHome). Home-schooled students — **the parent refers directly**, by calling 1-833-515-1234
URLS: https://ontariohealthathome.ca/community-care/school-supports/school-support-services/ — LOADED-OK · https://ontariohealthathome.ca/community-care/school-supports/mental-health-addictions-nursing/ — LOADED-OK
CONTACT: 1-833-515-1234
CURRENCY_EVIDENCE: live site; parent record last updated 2025-09-02
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: ⭐ **The service basket DIFFERS BY SCHOOL TYPE and this is the most misunderstood fact about the program.** Publicly funded schools get nursing, diet/nutrition counselling, information and referral, and coordination — because OT, PT and SLP for public-school students are the **school board's** responsibility, not Ontario Health atHome's. Private schools and home-schooled students get all of that **plus occupational therapy, physiotherapy, speech and language therapy, and personal support services.** A family that assumes OT/PT comes from home care will be sent in a circle. Also flagged by sub-agent B for the row-builder: **`/home-care/family-managed-home-care/`** is a distinct benefit structure (family receives funding and directs the care) worth its own row.
SOURCE_SECTION: 04_sub_b_adp_eo_athome.md — ITEM 1, "School Health Support Services"

### 8c. ADP authorizers in York — VERIFIED ABSENCE of any public directory; the route is an email
KIND: absence (a real answer to an assigned question)
CATCHMENT: province-wide
DISABILITY_HOOK: n/a — this is about how a York family finds the clinician who must sign their ADP application
AGES: n/a
COST: ⭐ high-value cross-references established: general ADP share is **75% covered / client pays 25%**; **100% covered if the person receives Ontario Works, ODSP, or Assistance for Children with Severe Disabilities (ACSD)**; **home oxygen is 100% if you are 65+, in long-term care, on social assistance, OR receive Ontario Health atHome services** — i.e. record 8 unlocks full oxygen coverage. Hearing maxima: hearing aids $500 per side, FM systems $1,350, cochlear implants $5,444. Duration test: disability requiring the device 6 months or longer. Income is NOT a factor in basic eligibility, only in the 75%→100% uplift
ROUTE: the ministry's own published finder method, quoted near-identically on three device pages — mobility aids: "Email us at **adp@ontario.ca** for a list of registered therapists in your area."; hearing devices: "Email us at **adp@ontario.ca** for the name of an ADP-registered audiologist in your area."; communication aids: "If you need help finding a speech-language pathologist or occupational therapist, email us at **adp@ontario.ca**." Home oxygen has no clinician-finder at all — it runs through the registered vendor, who arranges the respiratory assessment. Phone 1-800-268-6021 / 416-327-8804, TTY 1-800-387-5559
URLS: https://www.ontario.ca/page/assistive-devices-program — LOADED-OK (no centralized searchable authorizer or vendor database) · https://www.ontario.ca/page/mobility-aids — LOADED-OK · https://www.ontario.ca/page/hearing-devices — LOADED-OK · https://www.ontario.ca/page/communication-aids — LOADED-OK · https://www.ontario.ca/page/home-oxygen-therapy — LOADED-OK · https://www.ontario.ca/document/assistive-devices-program-health-care-professionals — LOADED-OK (registration-facing only)
CONTACT: adp@ontario.ca; 1-800-268-6021
CURRENCY_EVIDENCE: live ministry pages
FINDER_CONFIDENCE: high — three independent ministry pages say it in near-identical words
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: "Administered centrally, no local list" is the real answer, and the ministry names the workaround itself. ⚠ **TRAP FOUND, worth carrying:** `centralhealthline.ca/listservices.aspx?id=11231` is titled "Assistive Devices Program (ADP) Authorizers for Mobility" but every York entry it returns is a **retail equipment dealer**, not a clinician — one record checked end-to-end (Wellwise Markham, Last Updated 2025-12-23) describes itself as a "Retail store offering sales, rentals and repairs of medical equipment" with status "ADP Authorized **Vendor**". **Do not ingest that category as authorizers.** In practice the free publicly funded route to an ADP-registered OT/PT/SLP in York is **Ontario Health atHome** (record 8) for people at home, or **CTN** (record 9) for children. Five ADP-authorized VENDORS physically in York, from the dated directory: Care Forever Home Health Care (Maple, 905-832-4988) · Homestead Oxygen and Medical Equipment (Newmarket, 905-895-6363 — also the home-oxygen route for northern York) · MEDability Healthcare Solutions (Markham, 905-471-5224) · Vital Mobility Medical Supplies (Concord, 905-532-9494) · Wellwise Markham (905-887-9055). ⚠ Sub-agent B flags hospital-based ADP clinics in York as **probed but NOT exhausted** (Southlake, Mackenzie Health, Oak Valley) — a LOW-confidence negative, to be re-probed by the hospital pass, **not recorded as an absence**.
SOURCE_SECTION: 04_sub_b_adp_eo_athome.md — ITEM 2

### 9. CTN Augmentative Communication Consultation Service (ACCS) — York's ADP-accredited AAC clinic
KIND: designation (ADP authorizer for communication aids)
CATCHMENT: Simcoe County and York Region
DISABILITY_HOOK: "assists kids and youth with complex communication needs, who would benefit from using an Augmentative and Alternative Communication (AAC) system to maximize their communication potential." Published eligibility is much NARROWER than the title: direct accessors (able to point directly to items); intentional symbolic communicators with picture discrimination; receptive language significantly better than expressive; more than one communication function beyond requesting; resident in Simcoe or York; under 19
AGES: up to 19
COST: not published
ROUTE: online referral form, or via a Child and Family Team SLP; otherwise CTN Intake 1-866-377-0286
URLS: https://www.ctnsy.ca/Program-Services/Augmentative-Communication-Consultation-Services.aspx — LOADED-OK
CONTACT: 1-866-377-0286 (no email published)
CURRENCY_EVIDENCE: CTNSY site current to July 2026
FINDER_CONFIDENCE: high
ALREADY_CARRIED: organisation yes (`loc_ctn_simcoe_york`), the ADP-authorizer role no
SUGGESTED_DISPOSITION: SHIP (as DEPTH on `loc_ctn_simcoe_york`)
RATIONALE: Answers the communication-aids half of "who authorises ADP locally in York" with the ministry's own accreditation quoted — "As an Assistive Devices Program (ADP) accredited General Level One AAC Clinic, CTN's ACCS prescribes high technology communication systems for eligible kids and youth" and "An AAC user must be assessed and prescribed a high tech communication system through an ADP Accredited AAC Clinic in order to access government funding." Also a textbook instance of the brief's MEASURED trap: the eligibility prose is far narrower than the service title.
SOURCE_SECTION: 04_provlocal.md — "ADP authorizer in York for COMMUNICATION AIDS"

### 10. Regional Complex Care Services — Catulpa Community Support Services
KIND: program (MCCSS regional escalation tier; out-of-area body whose catchment includes York)
CATCHMENT: referral agencies named by region — "Simcoe County & York Region", Durham Region, Peterborough Counties and City of Kawartha Lakes, Northumberland
DISABILITY_HOOK: "Regional Complex Care Services support children and youth (under the age of 18) who have been approved for complex special needs funding by the Ministry of Children, Community and Social Services."; eligibility "Families with children and youth (under the age of 18) requiring long-term, specialized services or supports for day-to-day activities, and who have support from their local Coordinated Service Planning to develop a Coordinated Service Plan and have had a CSN Resource review that has been confirmed eligible for Complex Special Needs funding."
AGES: under 18
COST: "Funding is provided by the Ministry of Children, Community, and Social Services. There is no fee for this service."
ROUTE: "Referral for Regional Complex Care Services is facilitated through the local Coordinated Service agencies." — for York that is CTNSY
URLS: https://www.catulpa.on.ca/programs/regional-complex-care-services — LOADED-OK · https://www.catulpa.on.ca/ — LOADED-OK
CONTACT: Tammy Ingram, Program Assistant — (705) 733-3227 ext. 2504 · tingram@catulpa.on.ca
CURRENCY_EVIDENCE: Webflow build stamp "Last Published: Wed Aug 05 2026" read off the site HTML
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no — Catulpa is known to the project only as Simcoe's Passport agency
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The Complex Special Needs escalation tier is a category with no York coverage, and it is precisely the answer for a family whose needs exceed local services.
SOURCE_SECTION: 04_provlocal.md — "Regional Complex Care Services"

### 11. Regional Service Resolution Process — Catulpa Community Support Services
KIND: program (MCCSS escalation/resolution table; catchment includes York)
CATCHMENT: "Simcoe County, York Region, Durham Region, Peterborough County, Northumberland County, Haliburton County, and the City of Kawartha Lakes"
DISABILITY_HOOK: "helps to provide consistent, transparent, and equitable decision-making in situations where the needs of a child or youth (under the age of 18) and their family are extensive or of longer duration and are beyond the resources available in the local community."; eligibility "available to children, youth, and families supported by the Intensive Service Coordination Service in their local area, but who still have unresolved needs."
AGES: under 18
COST: "There is no fee for this service."
ROUTE: "A referral is through local Intensive Service Coordination Services only. Families or service providers (with consent) may self-refer to Intensive Services Coordination."
URLS: https://www.catulpa.on.ca/programs/regional-service-resolution-process — LOADED-OK
CONTACT: **York Region route published here: 905-898-1171 or 1-866-257-9776; ccc@yssn.ca** (Simcoe 705-792-5740 ext. 2294; Durham 905-427-7207)
CURRENCY_EVIDENCE: Webflow build stamp 05 Aug 2026
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Directly product-relevant — it is the named next step when a York family is stuck, a question Layer 1 currently cannot answer. **It also yields a DEPTH CORRECTION to the YSSN rows: York's Intensive Service Coordination / Children's Case Coordination line is 905-898-1171 · ccc@yssn.ca, a DIFFERENT intake from the DS Access line (905-953-8354) the orchestrator's browser pass recorded.** Sub-agent A independently surfaced the same YSSN Children's Case Coordination service from York Region's registry with quoted eligibility: "children and youth (between birth and 19 years of age) and families who live in York Region… The child or youth has complex social, emotional, developmental and/or physical service needs."
SOURCE_SECTION: 04_provlocal.md — "Regional Service Resolution Process"; 04_sub_a_earlyintervention.md — HANDOFF LEADS

### 12. FASD Key Services and Support Coordination — Catulpa Community Support Services
KIND: program (MCCSS FASD worker program; catchment includes York)
CATCHMENT: "Simcoe County and York Region" — both explicitly named as the designated service area
DISABILITY_HOOK: eligibility is "Suspected or diagnosed with FASD" and "Reside within Simcoe County or York Region"; "Fetal Alcohol Spectrum Disorder Key Services and Support workers provide services for children and youth up to the age of 18 (or up to 21 years of age if they remain in school)."
AGES: to 18, or 21 if still in school
COST: no fee; MCCSS-funded
ROUTE: via Children's Treatment Network — 1-866-377-0286, online referral at www.ctnsy.ca
URLS: https://www.catulpa.on.ca/programs/fasd — LOADED-OK · https://catulpa.on.ca/fetal-alcohol-spectrum-disorder-key-services-supports/ — 404 (URL MOVED in the Webflow relaunch; program is live) · https://www.catulpa.on.ca/programs/fetal-alcohol-spectrum-disorder-key-services-supports — 404
CONTACT: 1-866-377-0286 (CTN); no direct FASD email or address published
CURRENCY_EVIDENCE: Webflow build stamp 05 Aug 2026
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: FASD is a diagnostic category with no York row at all. Also the cleanest demonstration in this sweep of the brief's relaunch rule — two 404s that meant "URL moved", resolved by enumerating the homepage link graph rather than concluding the program had ended.
SOURCE_SECTION: 04_provlocal.md — "FASD Key Services and Support"

### 13. Ontario Autism Program — Urgent Response Services (URS) for York
KIND: designation (DEPTH on a carried organisation)
CATCHMENT: "Simcoe County and York Region"
DISABILITY_HOOK: "A time-limited (up to 12 weeks), rapid response service that addresses a specific need to prevent further escalation of a child or youth harming themselves, others or property."; eligibility — child/youth diagnosed with ASD; registered with the OAP; living in Simcoe County or York Region; engaging in new or recently escalated harmful behaviour. Catulpa's sibling page adds the ministry definition: "experiencing one or more key high-risk behaviours that have developed or increased in the past 14 days"
AGES: to 18 (per Catulpa's parallel page; CTNSY's own page does not state an age)
COST: no fee; MCCSS-funded
ROUTE: self-referral or professional referral — 1-866-377-0286 ext. 215 or urs@ctnsy.ca; "Someone from our Access team will contact you within two business days of receiving your child's referral"
URLS: https://www.ctnsy.ca/Program-Services/URS.aspx — LOADED-OK · https://www.catulpa.on.ca/programs/ontario-autism-program-oap-urgent-response-services — LOADED-OK (establishes the Simcoe/York delivery split: Catulpa's URS is "Designated service areas: Simcoe County" only) · https://ysanetwork.ca/urgent-response/ — LOADED-OK but thin
CONTACT: 1-866-377-0286 ext. 215; urs@ctnsy.ca
CURRENCY_EVIDENCE: CTNSY site current to July 2026
FINDER_CONFIDENCE: high
ALREADY_CARRIED: organisation yes (`loc_ctn_simcoe_york`), the URS role no
SUGGESTED_DISPOSITION: SHIP (as DEPTH)
RATIONALE: An autism-crisis route with its own extension and mailbox that the carried CTNSY row does not name.
SOURCE_SECTION: 04_provlocal.md — "OAP Urgent Response Services (URS)"; 04_sub_a_earlyintervention.md — BLOCK 7

### 14. Ontario Structured Psychotherapy (OSP) — CMHA York Region and South Simcoe as Network Lead Organization
KIND: designation (provincial program, local network lead)
CATCHMENT: "York Region, South Simcoe, North York, North Etobicoke, and Malton." — crosses into Toronto and Peel
DISABILITY_HOOK: ⚠ **NO-ELIGIBILITY-PROSE (disability).** The published gate is "Ontario residents aged 18+, experiencing depression or anxiety symptoms" — a mental-health-symptom gate, NOT a serious-mental-illness gate and not a disability gate
AGES: 18+ (teens 15–17 routed to BounceBack Ontario)
COST: "Fully funded by the Government of Ontario. There are no fees, and no cost to you."
ROUTE: online self-referral form, or provider referral via eReferral
URLS: https://cmha-yr.on.ca/get-support/osp/ — LOADED-OK · https://cmha-yr.on.ca/get-support/osp-info-for-care-providers/ — not fetched · https://cmha-yr.on.ca/wp-content/uploads/2024/02/OSP-Reference-Pamphlet.pdf — not fetched
CONTACT: 905-841-3977 · toll-free 1-866-345-0183 · osp-referral@cmha-yr.on.ca · crisis 1-855-310-COPE (2673) / 9-8-8
CURRENCY_EVIDENCE: live program page with current referral routes and language streams (English, French, Mandarin/Cantonese, Indigenous Culturally Safe Pathway)
FINDER_CONFIDENCE: high on the designation and contact; **low that it clears the project's disability scope test**
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The designation is unusual and first-party — "Canadian Mental Health Association York Region and South Simcoe is the first and only community agency selected to lead OSP as a Network Lead Organization in Ontario" — and it adds a SECOND independent provincial designation to a body the orchestrator's browser pass already flagged as a Streamlined Access partner. But the eligibility gate is a symptom gate with no disability hook, so a verifier must decide against the project's disability-relevance inclusion rule. My read: valuable ROUTING knowledge, probably not a row on its own.
SOURCE_SECTION: 04_provlocal.md — "Ontario Structured Psychotherapy (OSP)"

### 15. Maple Youth Wellness Hub (Youth Wellness Hubs Ontario — York site)
KIND: program
CATCHMENT: "Integrated Youth Services (IYS) for young people all across York Region"
DISABILITY_HOOK: ⚠ **NO-ELIGIBILITY-PROSE (disability).** No developmental or neurodivergence stream is named; in-scope status rests on the mental-health route only
AGES: "aged 12 to 25" and their families
COST: "These services are free of charge"; "no health card is required"
ROUTE: "available on walk-in or appointment"; Mon–Fri 10:30am–6pm
URLS: https://youthhubs.ca/site/maple-youth-wellness-hub — LOADED-OK · https://www.yorkhills.ca/services/youth-wellness-hubs-ontario/ — LOADED-OK · https://youthhubs.ca/ywho-sites — not fetched
CONTACT: 9401 Jane St, Building A, Unit 321, Vaughan ON L6A 4H9 · 905-503-4946 · Nsingh@yorkhills.ca; YWHO Manager Nina Singh 289-380-2662
CURRENCY_EVIDENCE: live August 2026 calendar on the provincial site page; opened as one of 10 new provincial hubs
FINDER_CONFIDENCE: medium-high — five of six tests met; test 4 (disability hook) not met from the source
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A free no-barrier walk-in service for 12–25s in York with a named lead agency, but no disability eligibility prose. The settling fact would be whether YWHO York publishes a neurodivergence or developmental stream.
SOURCE_SECTION: 04_provlocal.md — "Maple Youth Wellness Hub"

### 16. York Hills Centre for Children, Youth and Families
KIND: provider
CATCHMENT: York Region; head office Aurora
DISABILITY_HOOK: ⚠ **NO-ELIGIBILITY-PROSE at the organisation level.** The service list is strongly in-population (Birth to Six, Day Treatment, Therapeutic Live-In Care, Respite Services, Complex Transition Fund, COMPASS, CCAAS, PATH, KUUMBA, Play Therapy, Trauma-Focused CBT) but no org-level eligibility page was loaded
AGES: 0–18 (third-party description, not quoted from the org's own page)
COST: child and youth mental health services described as free of charge (third-party source)
ROUTE: "Intake" and "Family Navigation" are named services on the org site
URLS: https://www.yorkhills.ca/services/youth-wellness-hubs-ontario/ — LOADED-OK · https://www.yorkhills.ca/services/respite-services/ — LOADED-OK · https://www.yorkhills.ca/ — not directly fetched
CONTACT: 402 Bloomington Road, Aurora, Ontario L4G 0L9 · 905-503-9560 · toll-free 1-866-536-7608 · yorkhills@yorkhills.ca
CURRENCY_EVIDENCE: live site with a current YWHO program page
FINDER_CONFIDENCE: medium — org existence and contact are solid; ⚠ **the MCCSS Lead Agency claim is now REFUTED, see rationale**
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Found independently by the lead agent (via the YWHO lead-agency question) and by sub-agent A (via York Region's registry, where it co-delivers Child Care Consultation and Watch Wait and Wonder). ⚠ **CORRECTION APPLIED IN-RUN: York Hills is NOT the MCCSS Lead Agency for child and youth mental health in York — Kinark is (record 29). York Hills is one of six designated York Core Service Providers.** Do not ship the Lead Agency claim against York Hills. It is now corroborated as a designated core provider by the accountable body itself, which raises its standing; the outstanding settling fact is an org-level eligibility page.
SOURCE_SECTION: 04_provlocal.md — "York Hills Centre" and "Kinark Child and Family Services"; 04_sub_a_earlyintervention.md — HANDOFF LEADS

### 29. Kinark Child and Family Services — MCCSS-appointed Lead Agency for child and youth mental health in York
KIND: designation (provincial structure, local lead agency)
CATCHMENT: Lead Agency for the "York, Durham, and Haliburton/Kawartha Lakes/Peterborough service areas" — York Region explicitly named
DISABILITY_HOOK: ⚠ **NO-ELIGIBILITY-PROSE.** This is a system-planning designation, so the page carries no client eligibility criteria. Its in-population relevance is as the routing and accountability body for children's mental health in York and the holder of central intake. Role quoted: "tasked with moving this system-building work forward for children, youth and families", with four focus areas including "streamlining navigation and access"
AGES: children and youth
COST: child and youth mental health services in Ontario are free at point of use
ROUTE: central intake **1-888-454-6275**, Monday–Thursday 9 a.m.–8 p.m., Friday 9 a.m.–5 p.m.
URLS: https://www.kinark.on.ca/about-us/lead-agency/ — LOADED-OK · https://www.kinark.on.ca/child-youth-mental-health/ — not fetched
CONTACT: 1-888-454-6275; no street address published on this page
CURRENCY_EVIDENCE: ⚠ the most recent date on the page is **"2023/24"** (service plan renewal and development engagements) — older than ideal for a currency test. The designation is an MCCSS appointment, which does not churn, but the page is not freshly dated
FINDER_CONFIDENCE: high on the designation and the provider roster; medium on currency
ALREADY_CARRIED: no — Kinark is absent from the York inventory despite holding York's Lead Agency appointment and a central intake line, and despite appearing as a York delivery agency for OAP CMEY/ETS, PECE, Child Care Consultation and Bounce Back & Thrive
SUGGESTED_DISPOSITION: SHIP
RATIONALE: ⭐ **The page also publishes a designated "York Core Service Providers" roster — a list from the accountable body, not a directory scrape, which is much stronger evidence than the registry mentions that first surfaced most of these names: Cedar Centre · Family Services York Region · Kinark · Mackenzie Health · Southlake Regional Health Centre · York Hills Centre.** None of the six is in the York inventory; only Mackenzie Health (record 27) and York Hills (record 16) have independent corroboration in this finder's work. Handed to finder 06 to work each to the six-test bar. Found by searching the PROVINCIAL STRUCTURE rather than the agency — the designation was findable only from the structure end, which is textbook for this modality.
SOURCE_SECTION: 04_provlocal.md — "Kinark Child and Family Services"

### 17. York Region Centralized Children's Respite Services — York Hills Centre
KIND: program
CATCHMENT: families must live in York Region
DISABILITY_HOOK: "a time-limited service designed to offer relief to families/caregivers who are overwhelmed with caring for a child/youth."; eligibility — live in York Region and be "actively involved with a Children's Mental Health agency", and the service "must be part of the core treatment plan as determined by the referring case manager/team". Third-party 211 record adds "children and youth 5-18 years with complex mental health needs"
AGES: 5–18 (third-party only; not stated on the org page)
COST: not published
ROUTE: **families CANNOT self-refer** — "Referrals are made by professionals who are directly supporting the family in other services."
URLS: https://www.yorkhills.ca/services/respite-services/ — LOADED-OK · https://211ontario.ca/service/69802638/… — loaded but returned only a "Verification" stub (JS-rendered)
CONTACT: 905-503-9560 · toll-free 1-866-536-7608 · yorkhills@yorkhills.ca · 402 Bloomington Road, Aurora, ON L4G 0L9
CURRENCY_EVIDENCE: live org page; no date published
FINDER_CONFIDENCE: high on the org and route; medium on the age band
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: ⚠ **Cross-reference the orchestrator's browser pass B1/B2.** This is a SECOND York respite access route alongside YSSN / Respite Now, and the two are NOT substitutes: this one is children's MENTAL HEALTH and gated to professional referral; YSSN's is developmental-disability and family-initiated. A row must not merge them.
SOURCE_SECTION: 04_provlocal.md — "York Region Centralized Children's Respite Services"

### 18. Ontario Autism Program care coordination in York — VERIFIED ABSENCE of a local lead
KIND: absence
CATCHMENT: province-wide
DISABILITY_HOOK: "AccessOAP is the Ontario Autism Program's Independent Intake Organization that supports everyone registered in the Ontario Autism Program"; care coordinators "are available to: answer your questions, help you understand your service options, help you access needs-based services and supports in your community"; AccessOAP's own framing — "Building on successful models that exist across Ontario, Access OAP care coordinators support families in their local communities" and they are "experts who have knowledge about what services and supports are available locally"
AGES: OAP-registered children and youth
COST: n/a
ROUTE: AccessOAP toll-free 1-833-425-2445; coordination happens through the AccessOAP family portal
URLS: https://www.ontario.ca/page/ontario-autism-program — LOADED-OK · https://www.accessoap.ca/care-coordination — TLS FAILURE ("unable to verify the first certificate") · https://r.jina.ai/https://www.accessoap.ca/care-coordination — 404 (proxy worked; path does not exist) · https://r.jina.ai/https://www.accessoap.ca/families/ — LOADED-OK · https://ysanetwork.ca/services/ — LOADED-OK
CONTACT: 1-833-425-2445
CURRENCY_EVIDENCE: AccessOAP page references its launch and current portal model; ysanetwork.ca lists current Jan/July intake cycles
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: A real answer to an assigned question. **Method named:** three sources read — ontario.ca's OAP page, AccessOAP's own families page (reached through the jina proxy after a direct TLS failure), and ysanetwork.ca, which enumerates York/Simcoe's OAP delivery roles (FFS, Core Clinical, ETS, CMEY, URS) and lists **no** care coordination. The nearest thing to a York "OAP lead" is CTN's centralized regional INTAKE, which is a different thing — `OAPintake@ctnsy.ca`, 1-866-377-0286 ext. 200.
SOURCE_SECTION: 04_sub_a_earlyintervention.md — BLOCK 7a and VERIFIED ABSENCE A4

### 19. Specialized / adapted EarlyON developmental streams in York — VERIFIED ABSENCE
KIND: absence
CATCHMENT: York Region — 10 EarlyON centres and over 60 mobile sites across all nine municipalities, run by five operators (York Region EIS/EISS, York Child Development & Family Services Inc., Family Day Care Inc., Centre Franco-Ontarien, YMCA GTA)
DISABILITY_HOOK: general EarlyON framing only — "Free, inclusive and welcoming programs", "designed to cater to the diverse needs of children and families". **No branded specialized or adapted stream exists.**
AGES: birth to 6
COST: free
ROUTE: york.ca/EarlyON and the Children's Services Portal
URLS: https://www.york.ca/support/childrens-services/earlyon-child-and-family-centres — LOADED-OK · https://www.york.ca/newsroom/news/play-learn-connect-earlyon-child-and-family-programs-york-region — LOADED-OK, dated 2026-01-28, contains NO special-needs content · york.ca early-years registry, all 51 entries across 6 pages — LOADED-OK · https://www.york.ca/support/childrens-services/children-special-needs — LOADED-OK
CONTACT: centre numbers published per municipality (Aurora 1-866-404-2077 x217 · Keswick 905-476-3834 · King 905-859-9941 · Markham 905-479-0002 · Markham East 905-471-1620 · Newmarket 905-853-0754 · Richmond Hill 905-948-9627 · Thornhill 905-709-6159 · Woodbridge 1-866-404-2077 x215 · Stouffville 289-612-1777)
CURRENCY_EVIDENCE: York Region news item dated 2026-01-28
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Settles the assigned extra axis the Toronto sweep measured at zero. **Method named:** four sources including the definitive professional-facing index — all 51 entries of York Region's own Early Years Support Services Registry, which is precisely where such a stream would be listed. **And the mechanism that fills the gap IS named**, which is what makes this a useful absence rather than a blank: (i) ICDS Early Interventionists run groups INSIDE EarlyON sites — York's own prose lists delivery in "Local community settings (such as libraries, EarlyON child and family programs, recreation centres, parks)"; (ii) R.I.S.E./ISS covers licensed child care.
SOURCE_SECTION: 04_sub_a_earlyintervention.md — BLOCK 8b and VERIFIED ABSENCE A5

### 20. No EIS / early-intervention office in 4 of York's 9 municipalities — VERIFIED ABSENCE (coverage fact)
KIND: absence
CATCHMENT: York Region
DISABILITY_HOOK: n/a — this is a service-footprint fact about records 3 and 6
AGES: n/a
COST: n/a
ROUTE: the published model reaches the uncovered municipalities by in-home visits, video conference, and "local community settings (such as libraries, EarlyON child and family programs, recreation centres, parks)"
URLS: https://www.york.ca/support/childrens-services/children-special-needs — LOADED-OK · https://www.childdevelopmentprograms.ca/wp-admin/admin-ajax.php?action=store_search&… — LOADED-OK
CONTACT: KIDS Line 1-888-703-KIDS (5437)
CURRENCY_EVIDENCE: both datasets live 2026-08-19
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: **Aurora, King, East Gwillimbury and Whitchurch-Stouffville have no EIS office.** Method: read the complete office list York Region publishes itself (6 offices across 5 municipalities), then independently cross-checked against Oak Valley Health's store-locator dataset, which returned the same six addresses. Two independent sources, same answer. This is a real coverage fact a caregiver in King or Aurora needs told up front, not a data gap. (Whitchurch-Stouffville does host an infant-hearing screening clinic at its public library.)
SOURCE_SECTION: 04_sub_a_earlyintervention.md — VERIFIED ABSENCE A2

### 21. Catulpa is NOT York's Coordinated Service Planning / Intensive Service Coordination / OAP-URS agency — VERIFIED ABSENCE
KIND: absence (a scoping fact that prevents three wrong rows)
CATCHMENT: Simcoe County only for these three programs
DISABILITY_HOOK: n/a
AGES: n/a
COST: n/a
ROUTE: York's equivalents are CTNSY (Coordinated Service Planning, OAP intake and URS) and YSSN (Intensive Service Coordination / Children's Case Coordination, 905-898-1171, ccc@yssn.ca)
URLS: https://www.catulpa.on.ca/programs/coordinated-service-planning — LOADED-OK (Simcoe only) · https://www.catulpa.on.ca/programs/intensive-service-coordination-services — LOADED-OK (Simcoe only) · https://www.catulpa.on.ca/programs/ontario-autism-program-oap-urgent-response-services — LOADED-OK ("Designated service areas: Simcoe County")
CONTACT: n/a
CURRENCY_EVIDENCE: Webflow build stamp 05 Aug 2026
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Catulpa holds THREE York-catchment designations (records 10, 11, 12) and does NOT hold three others. Without this check a verifier could reasonably have extended the whole Catulpa program set to York. Method: each of the three pages loaded individually and read for its own catchment statement.
SOURCE_SECTION: 04_provlocal_hunt.md — VERIFIED ABSENCES item 3

### 22. Autism Ontario — York Region Chapter
KIND: provider
CATCHMENT: York Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — York Region's registry lists it as supporting families to access the Ontario Autism Program for children with Autism Spectrum Disorder; no first-party eligibility page could be loaded
AGES: registry says childhood, all ages
COST: not established
ROUTE: not established
URLS: https://yssn.ca/autism-ontario-york-region-chapter/ — **403 to WebFetch** · https://r.jina.ai/https://yssn.ca/autism-ontario-york-region-chapter/ — **404 (proxy loaded, page not found)** · york.ca early-years registry ?page=3 — LOADED-OK (names it)
CONTACT: third-party only, UNVERIFIED — 905-780-1590, chaptermgr.york@autismontario.com, Richmond Hill
CURRENCY_EVIDENCE: named on York Region's live registry
FINDER_CONFIDENCE: low
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A local chapter of a provincial charity, named on a live government registry, but no first-party page loaded after two attempts (403 then 404). Settling fact = autismontario.com/york loading with a catchment and contact. Do not ship the third-party phone.
SOURCE_SECTION: 04_provlocal.md — "Other in-population York bodies"; 04_provlocal_hunt.md — Blocked / defeated

### 23. Adult Protective Service Worker (APSW) agency for York — NOT ESTABLISHED
KIND: absence (of published information, not of the service)
CATCHMENT: York Region
DISABILITY_HOOK: ministry eligibility, quoted — "Eligible adults 18 years of age or older with a developmental disability are suitable for the APSW program if the involvement of the APSW would not duplicate or replace a similar program that is currently in place or available to support an individual's needs, and they: currently live on their own or plan to move to a more independent (non-Ministry-funded developmental services) community setting; have limited or no significant social supports; need, and request, the type of assistance that is within the mandate of the APSW program."
AGES: 18+
COST: no fee (ministry-funded)
ROUTE: "When people apply for Ministry-funded adult developmental services and supports for the first time, including APSW services and supports, they must contact their local DSO organization to have their eligibility confirmed and complete the Application Package." — for York that is DSO Central East, operated by YSSN (already carried)
URLS: https://www.ontario.ca/page/policy-guidelines-adult-protective-service-worker-program — LOADED-OK, last updated 2026-04-13
CONTACT: DSO Central East (YSSN) — already carried
CURRENCY_EVIDENCE: ministry guidelines last updated 2026-04-13
FINDER_CONFIDENCE: high that no agency list is published; low on which agency actually holds York's contract
ALREADY_CARRIED: the route (DSO CER) yes; the APSW agency no
SUGGESTED_DISPOSITION: PHONE
RATIONALE: The ministry's own current guidelines **do not list APSW agencies by region** and route everyone through the DSO. The honest statement is: the APSW delivery agency for York is not publicly published; the published route is DSO CER. One call to DSO CER (905-953-0796 / 1-855-277-2121 / dsocentraleast@yssn.ca) would settle it. Not enough to ship a row from the web.
SOURCE_SECTION: 04_provlocal_hunt.md — NOT SETTLED

### 24. SmartStart Hub in-person / drop-in locations in York — VERIFIED ABSENCE
KIND: absence
CATCHMENT: York Region and Simcoe County
DISABILITY_HOOK: n/a
AGES: n/a
COST: n/a
ROUTE: the Hub's published access is exclusively phone (1-866-377-0286) plus an online referral form
URLS: https://www.ctnsy.ca/Program-Services/SmartStart-Hub.aspx — LOADED-OK · https://www.ctnsy.ca/smartstarthub.aspx — LOADED-OK · https://www.ctnsy.ca/Program-Services.aspx — LOADED-OK
CONTACT: 1-866-377-0286
CURRENCY_EVIDENCE: CTNSY site current to July 2026
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: The task asked for drop-in locations; there are none to find. Method: read the Hub page in full plus the site's complete Programs & Services index (enumerated from the link graph, not keyword-searched). The in-person early-intervention service points in York are the six York Region EIS offices (record 6), which is a different thing.
SOURCE_SECTION: 04_provlocal_hunt.md — VERIFIED ABSENCES item 6; 04_sub_a_earlyintervention.md — VERIFIED ABSENCE A3

### 25. There is no provincial index of SmartStart Hubs by area — VERIFIED ABSENCE (method fact)
KIND: absence
CATCHMENT: Ontario-wide
DISABILITY_HOOK: n/a
AGES: n/a
COST: n/a
ROUTE: derive the hub from the Children's Treatment Centre list at https://www.ontario.ca/page/childrens-rehabilitation-services#section-4 (plus Surrey Place for Toronto)
URLS: https://www.ontario.ca/page/smartstart-hubs — 404 · https://www.ontario.ca/page/find-services-your-child — 404 · https://www.ontario.ca/document/smartstart-hubs-guidelines/part-4-who-do-smartstart-hubs-serve — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: guidelines live on ontario.ca
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: **Directly relevant to W1/W2 method.** The task brief assumed "the province lists SmartStart Hubs by area"; it does not. Method: two scoped searches, direct probes of two plausible ontario.ca slugs (both 404), and reading the guidelines document set (Parts 3, 4, 8), which describes the model but names no agencies. **For every future area: the CTC list IS the hub list.**
SOURCE_SECTION: 04_sub_a_earlyintervention.md — VERIFIED ABSENCE A1

### 26. respiteservices.com second domain `supportyourway.ca`, and the successor timeline — CROSS-AREA NOTE
KIND: absence / cross-area correction
CATCHMENT: province-wide
DISABILITY_HOOK: n/a
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://www.catulpa.on.ca/news/important-update-on-respiteservices-com-supportyourway-ca-website — LOADED-OK, dated 2025-07-02
CONTACT: n/a
CURRENCY_EVIDENCE: news item dated 2025-07-02
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE (note only — do not edit the Toronto row from here)
RATIONALE: Two facts the Toronto dossier does not record: (a) the closed service ran under a **second domain, `supportyourway.ca`**, which a family may still be searching for; (b) as of Catulpa's July 2025 notice, "efforts are underway to identify an alternative solution" and **no successor was named**. This does NOT contradict the orchestrator's browser finding (B2) that Respite Now is live and YSSN uses it for York — it dates the gap between closure and successor.
SOURCE_SECTION: 04_provlocal_hunt.md — VERIFIED ABSENCES item 5

### 27. Mackenzie Health — Centre for Behaviour Health Sciences (CBHS)
KIND: provider (holds four provincially-structured streams for York)
CATCHMENT: "York Region and Simcoe County"
DISABILITY_HOOK: "provides care for individuals who have a developmental disability with a significant cognitive delay, autism or are living with the effects of an acquired brain injury"; Behavioural Services eligibility — "Children and adults must have a developmental disability with a significant cognitive delay who exhibits challenging behaviour that is interfering with their ability to participate in daily living activities."
AGES: children AND adults, no ceiling published (ABI stream 16+) — spans the 18 transition, which is rare
COST: **NOT PUBLISHED on any page loaded**
ROUTE: referral required for the children's behavioural service; York Region 905-773-2362 / 1-888-557-5550; Simcoe County 1-888-577-6955 / 705-728-9143
URLS: https://www.mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences — LOADED-OK · https://www.mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences-for-adults/york-simcoe-brain-injury-services/york-simcoe-brain-injury-services — LOADED-OK · https://211central.ca/record/69802673/ — not fetched
CONTACT: Richmond Hill — 13311 Yonge Street, L4E 3L6; Barrie — 570 Bryne Drive Unit H, L4N 9P6; York Region 905-773-2362 / 1-888-557-5550
CURRENCY_EVIDENCE: ⚠ **NO DATE PUBLISHED.** Live and rendering 2026-08-19 with a current sub-program list and working phone numbers — test 6 is the weak one here
FINDER_CONFIDENCE: high on entity, catchment, eligibility and contact; medium on currency (undated) and cost (unpublished)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Surfaced independently by the lead agent and sub-agent A from York Region's own registry, then loaded first-party. Sub-programs each worth a row: Autism Services · ABI Adult Day Program · Adult Day Program · Behavioural Services · **Behavioural Supports Services (BSO)** — the local delivery arm of the provincial Behavioural Supports Ontario program · **FASD Assessment and Diagnostic Collaborative** — the DIAGNOSTIC counterpart to Catulpa's FASD support workers (record 12), so between them York has a full FASD pathway the project carries no part of · PATHS (Program for Assessment and Treatment for Healthy Sexuality) · York-Simcoe Brain Injury Services.
SOURCE_SECTION: 04_provlocal.md — "Mackenzie Health — Centre for Behaviour Health Sciences"; 04_sub_a_earlyintervention.md — HANDOFF LEADS

### 28. York-Simcoe Brain Injury Services (Mackenzie Health CBHS × March of Dimes Canada)
KIND: program
CATCHMENT: York Region, Simcoe County and Muskoka
DISABILITY_HOOK: eligibility — 16 years or older, living with an acquired brain injury, resident in the catchment. "York-Simcoe Brain Injury Services is a partnership between Mackenzie Health's Centre for Behaviour Health Sciences and March of Dimes Canada."
AGES: 16+ — fully inside the project's 0–65 frame at its lower end
COST: not published
ROUTE: ⚠ **NOT self-referral.** York Region and South Simcoe use the hospital's referral form; North Simcoe Muskoka use the North Simcoe Muskoka Acquired Brain Injury Collaborative form
URLS: https://www.mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences-for-adults/york-simcoe-brain-injury-services/york-simcoe-brain-injury-services — LOADED-OK
CONTACT: 905-773-3038 or 1-800-362-7793; no email or address published on the page
CURRENCY_EVIDENCE: ⚠ none dated — live page only
FINDER_CONFIDENCE: high on eligibility, catchment and route; medium on currency
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **Acquired brain injury is a coverage category with ZERO York content.** Services are "comprehensive assessment, case management and rehabilitation support". Also ties March of Dimes Canada — a provincial body the project already carries — to a named York delivery partnership, which is exactly this modality's target.
SOURCE_SECTION: 04_provlocal.md — "York-Simcoe Brain Injury Services"

### 30. Employment Ontario Service System Manager for York Region — WCG Services
KIND: designation (provincial program, local system manager)
CATCHMENT: "WCG serves the Peel, York, Ottawa and Toronto catchment areas."
DISABILITY_HOOK: ⚠ **NO-ELIGIBILITY-PROSE at the SSM level.** The SSM page names priority groups only — "People with Disabilities, Indigenous Peoples, Newcomers, Youth and Francophones" — with no formal criteria. The concrete hook is one level down: EOWorks tags providers "Disability support" and publishes a "Disability Jobseeker Support" service-type filter
AGES: working age
COST: free (Employment Ontario)
ROUTE: eoworks.ca → "Begin your journey"; 1-888-353-8140; ServiceCentre@eoworks.ca
URLS: https://wcgservices.com/our-programs/employment-ontario-service-system-manager/ — LOADED-OK · https://eoworks.ca/about-us/service-providers/ — LOADED-OK · https://eoworks.ca/jobseekers/locations/ — LOADED-OK but the location finder is a **JS dropdown widget: organisation names only, NO addresses or phones. NOT DEFEATED** · https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=36897 — **403 → DEFEATED via r.jina.ai**
CONTACT: 1-888-353-8140; ServiceCentre@eoworks.ca
CURRENCY_EVIDENCE: ⭐ a **York Region council staff report dated 2022-09-16** giving the contract term, plus live sites. ⚠ **The quoted term is "April 2022 – March 2024 + 2 years extension period" — base plus full extension runs to March 2026, which is now PAST. The contract's current status is a genuine open question and must not be papered over**
FINDER_CONFIDENCE: high on the SSM identity and the roster; medium on whether the contract term as published is still current
ALREADY_CARRIED: no — nothing about Employment Ontario's York structure is in the inventory
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Answers an assigned deliverable, and the council report is exactly the artefact class the brief prizes. Two further quoted facts of value: the transformation folded **"5 separately run contracts - ES, ODSP, OEAS, YJC, YJCS"** into one Integrated Employment Service contract — **"ODSP" named explicitly, independently corroborating the inventory's settled standing fact that ODSP employment support routes to Employment Ontario** — and there is a **dedicated People with Disabilities working group** involving March of Dimes, Corbrook, JVS and RNC, with the Canadian Mental Health Association and the Autism Alliance of Canada as stakeholders.
SOURCE_SECTION: 04_provlocal.md — "Employment Ontario Service System Manager for York Region"

### 31. The York Employment Ontario provider roster — 5 of 12 carry a disability designation
KIND: provider list (designated by the SSM)
CATCHMENT: the York Region catchment
DISABILITY_HOOK: per-provider designations quoted from EOWorks' own service-provider page — **Achēv** "General & Disability support" · **Corbrook** "Disability support — developmental disabilities" · **Deaf Services** "Disability support — American Sign Language (ASL)" (listed for Toronto, Ottawa, Peel and York) · **March of Dimes Canada** "General & Disability support" · **RNC Employment Services** listed as General in York (Aurora) but "General & Disability support" in the Peel listing
AGES: working age
COST: free
ROUTE: via eoworks.ca or directly to the provider
URLS: https://eoworks.ca/about-us/service-providers/ — LOADED-OK · https://eoworks.ca/jobseekers/locations/ — LOADED-OK, addresses NOT recoverable (JS dropdown)
CONTACT: ⭐ **GAP CLOSED BY SUB-AGENT B**, which defeated the JS location finder via `r.jina.ai` and rendered nine York addresses: ACCES Employment 8500 Leslie St Suite 470, Markham L3T 7M8 · Achēv 420 Hwy 7 East #204B, Richmond Hill L4B 3K2 · AFRY 9131 Keele St, Vaughan L4K 2N1 · Job Skills 4961 Hwy 7 Unit 100/101, Markham L3R 1N1 (905-948-9996) · Job Skills 155 Riverglen Dr Unit 7, Keswick L4P 3M3 (905-476-8088) · Job Skills 70 Innovator Ave Unit 5, Stouffville L4A 0Y2 (905-640-3909) · **March of Dimes Canada 13311 Yonge St Suite 202, Richmond Hill L4E 3L6** · Thornhill Employment Hub 8199 Yonge St Unit 101B, Thornhill L3T 2C6 · YMCA of Greater Toronto 10610 Bayview Ave Unit 12, Richmond Hill L4C 3N8. Job Skills head office: 14-130 Davis Drive, Newmarket L3Y 2N1, 905-898-5138. ⚠ Phones are NOT published per-location on eoworks.ca; the Job Skills numbers came from that org's own contact page
CURRENCY_EVIDENCE: live SSM roster; corroborated by the 2022-09-16 council report naming "March of Dimes, Corbrook, JVS, RNC, Access, Job Skills, Costi, YMCA, TDSB, VPI, Thornhill"
FINDER_CONFIDENCE: high that these are the designated York providers and (via sub-agent B) on the nine addresses; medium on roster COMPLETENESS — I count 12 providers from the service-provider page, B rendered 9 rows from the location finder, so neither list is provably the whole roster; low on per-location phones
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP (the four clearly disability-designated providers) / NEEDS-VERIFICATION (roster completeness)
RATIONALE: The five disability-designated providers clear the project's disability-relevance rule; the general/newcomer/Francophone providers (ACCES, AFRY, CICS, Centre Francophone, COSTI, Job Skills, JVS Toronto) are routing knowledge, not rows. ⚠ **A per-catchment designation difference to respect: RNC carries a disability stream in Peel but is listed General in York — do not assume the stream is available in York without checking.** The settling step is one browser pass on the EOWorks location finder, or loading each org's own site, to get addresses and phones.
SOURCE_SECTION: 04_provlocal.md — "The YORK catchment provider roster"

### 32. ODSP office serving York Region — ONE office, in Newmarket
KIND: provider (local delivery footprint of a provincial program)
CATCHMENT: **"York Region"** — quoted from the office record's own Areas Served field
DISABILITY_HOOK: "Adults 18 years and older with a verified physical or mental disability expected to last a year or more, must live in Ontario" plus financial criteria; employment supports available to Ontario residents 16+ with qualifying disabilities
AGES: income support 18+; employment supports 16+
COST: n/a (income support)
ROUTE: "Call to arrange a meeting or apply online" at ontario.ca. **Application Line 1-888-999-1142**, TTY 1-800-387-5559. Office direct 905-868-8900 for an existing York caseload
URLS: https://211central.ca/record/69796449/ — LOADED-OK, Last Updated 2025-12-04 · https://www.centralhealthline.ca/displayService.aspx?id=131338 — LOADED-OK, Last Updated 2026-05-15 · https://www.ontario.ca/page/regional-offices-ministry-children-community-and-social-services — LOADED-OK, updated 2026-03-30 · https://www.ontario.ca/page/social-assistance-office-locations — **307 → the ministry locator** · http://www.officelocator.mcss.gov.on.ca/ — **TLS FAILURE, "unable to verify the first certificate"** (a transport failure, NOT evidence the locator is gone) · https://www.ontario.ca/page/ontario-disability-support-program-odsp-offices — 404
CONTACT: **17215 Leslie Street, Unit 101, Newmarket, ON L3Y 8E4** · 905-868-8900 · toll-free 1-877-669-6658 · fax 905-715-7662 · TTY 905-715-7759 · Mon–Fri 8:30 a.m.–5:00 p.m.
CURRENCY_EVIDENCE: three dated sources — 211 Central record 2025-12-04, centralhealthline record 2026-05-15, ministry regional-office page 2026-03-30
FINDER_CONFIDENCE: high on the office's existence, address, phones, hours and eligibility prose; **medium on "Newmarket is the ONLY ODSP office serving York"** — well-evidenced by the Areas Served field but unconfirmed against the ministry locator, which failed on TLS
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: ⭐ **A street-number discrepancy RESOLVED in-run.** Sub-agent B recorded 17125 Leslie (from the 211 record); the healthline record says 17215. **The ministry's own regional-office page, updated 2026-03-30, gives 17215 Leslie Street Unit #101 with the same phone — so 17215 is correct, "17125" is a transposition typo, and the ODSP office and the MCCSS Central Region office are the SAME BUILDING. Ship 17215.** ⚠ **CONFLATION TO AVOID, flagged by sub-agent B:** search results surface "Access York … Richmond Hill, Markham, Vaughan … 1-877-464-9675" in ODSP-flavoured contexts. **Access York is the Region's own contact centre for Ontario Works and regional social services — it is NOT an ODSP office.** ODSP is provincial (MCCSS); Ontario Works in York is delivered by the upper-tier Region. Anyone building rows from search snippets will get this wrong, and the project's CMSM/city-split note makes the distinction load-bearing.
SOURCE_SECTION: 04_sub_b_adp_eo_athome.md — ITEM 4; 04_provlocal.md — ITEM 6

### 33. Special Services at Home (SSAH) local administration in York — VERIFIED ABSENCE
KIND: absence (a real answer: administered centrally, no local agent)
CATCHMENT: MCCSS **Central Region** serves "Dufferin, Halton, Peel, Simcoe, Waterloo, Wellington, York"
DISABILITY_HOOK: n/a — this is about who administers, not who qualifies
AGES: n/a
COST: n/a
ROUTE: applications go to the MCCSS regional office. For York: **MCCSS Central Region, Newmarket — 17215 Leslie Street, Unit #101, Newmarket L3Y 8E4 · 905-868-8900 · fax 905-895-4330** (second Central office: Mississauga, 6733 Mississauga Road Suite 200, L5N 6J5 · 905-567-7177)
URLS: https://www.ontario.ca/page/regional-offices-ministry-children-community-and-social-services — **LOADED-OK, last updated 2026-03-30**
CONTACT: as above
CURRENCY_EVIDENCE: ministry page last updated **2026-03-30** — the freshest first-party date in this whole finder
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Sub-agent B ran out of budget here and correctly refused to record its expectation as a verified absence ("a hypothesis, not a verified absence"). I completed it and the hypothesis is confirmed from the ministry's own dated page. **Confirms that YSSN is York's Passport agency and a service provider/broker but does NOT administer SSAH — no local agency does.** ⚠ **And it demonstrates a third distinct geography:** MCCSS Central Region is neither Ontario Health atHome's Central area nor the Employment Ontario York catchment — it bundles York with Halton, Peel, Waterloo, Wellington, Dufferin and Simcoe. Sub-agent B's warning not to assume these align was right, and this is the proof.
SOURCE_SECTION: 04_provlocal.md — ITEM 6

### 34. York Region Home Repair Program / Ontario Renovates — CONFIRM-ONLY: framing confirmed, figure likely stale, live page not findable
KIND: correction / open question against the CARRIED row `prog_york_home_repair_program` (NOT a new find)
CATCHMENT: York Region homeowners
DISABILITY_HOOK: the carried row's own prose; the 2014 Council report adds the program's origin — it replaced "the Canada Mortgage and Housing Corporation's (CMHC) Residential Rehabilitation Assistance Program and **the repair funding component of the Ontario Disability Support Program**"
AGES: as carried
COST: ⚠ **the carried row says $5,000. Descriptions in circulation say "grants of up to $7,500 per year, with a lifetime maximum of $15,000" — I could NOT source those to a first-party york.ca page. Do not ship them on my say-so.** But the 2014 report legislated indexing ("maximum grant amounts are indexed over time"; home-value cap tied to the Regional Official Plan affordable-ownership threshold plus a 5% buffer), so **a never-updated indexed figure is stale by construction**
ROUTE: application package via **Access York 1-877-464-9675 (TTY 905-895-4293)**; submissions to the Home Repair Program Coordinator, Housing Services Branch, 17250 Yonge Street, 3rd floor, Newmarket L3Y 6Z1; decision "within about six weeks" (all unsourced to a first-party page)
URLS: https://www.york.ca/media/67956/download — **LOADED-OK, extracted locally with pypdf** (2014 Council report) · https://www.york.ca/media/77936/download — **LOADED-OK, extracted locally with pypdf** (OPHI Ontario Renovates, Housing Providers) · https://www.york.ca/support/housing/housing-supports — LOADED-OK, **no Home Repair Program** · https://www.york.ca/support/housing/housing-affordability — LOADED-OK, **no mention** · https://www.york.ca/support/housing-services (link enumeration) — LOADED-OK, **15 housing child pages, none is home repair** · https://www.york.ca/support/housing/home-repair-program — 404 · https://www.york.ca/homerepair — **404, and Wayback CDX shows it already 404ing on 2024-05-18** · https://www.york.ca/search?keys=home+repair+program — LOADED-OK but the site search is a **Solr/AJAX widget; a static fetch returns no results. NOT DEFEATED**
CONTACT: Access York 1-877-464-9675
CURRENCY_EVIDENCE: ⚠ the only first-party documents I could read are **2014** and **2020**
FINDER_CONFIDENCE: HIGH that York declined provincial Ontario Renovates for homeowners; HIGH that an "Ontario Renovates" housing-PROVIDER stream does exist in York; **LOW on the current status and current dollar figures of the homeowner program**
ALREADY_CARRIED: yes — `prog_york_home_repair_program`, at `medium` confidence against a generic landing URL
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION (browser lane or phone)
RATIONALE: ✅ **The row's framing is now corroborated from a primary source** — York Regional Council, 13 Nov 2014: "The Region informed Council in June 2012 that the Ontario Renovates program would be administratively complex and onerous for the Region to implement, and **declined to participate**." ✅ And the row's warning about the forgivable-loan figures online is confirmed: York's "Ontario Renovates" is an **OPHI capital-repair stream for Housing Providers** ("York Region has allocated approximately $3.9 million from 2020 to 2022 to support Housing Provider capital repair needs"), for which a family is not eligible. ⚠ **BUT: the homeowner program is not on york.ca's live housing navigation, its short URL has 404'd since at least May 2024, and york.ca's search is JS-only so the fetch-only lane is structurally incapable of settling it. I am NOT recording an absence** — the brief's MEASURED failure was a program hiding in a collapsed JS accordion. **The parallel to the Toronto sweep's Toronto Renovates finding (a live-looking page for a discontinued program) is too close to ignore, and this row is carried today.** Settle it in one browser page load (`york.ca/search?keys=home repair`) or one call to Access York. Phone-ledger line added.
SOURCE_SECTION: 04_provlocal.md — ITEM 5

---

## SUB-AGENT B — RECORDS INTEGRATED
Sub-agent B's file (`york/04_sub_b_adp_eo_athome.md`, 658 lines) is **complete for Items 1–4** and was
read off disk by me. Its Items 5 and 6 were **never started** — it terminated on the account's monthly
spend limit — and **I completed both myself** after the limit was raised (records 33 and 34).
Its content is integrated at records **8, 8b, 8c** (Ontario Health atHome, School Health Support
Services, ADP), **30–31** (Employment Ontario, where it independently corroborated my own work and
**added the nine York provider street addresses I could not recover**), and **32** (ODSP).
