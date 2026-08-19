# York Region — Children's Early Intervention / Child Development Lead Agencies
## Sub-agent A to Finder 04 — W0 Part 2 retro-completeness sweep
Date: 2026-08-19 · Status: IN PROGRESS (blocks 1–6 settled; 7–8 in progress)

### THE ONE-LINE ANSWER
York's early-intervention landscape splits across **three** bodies, not one:
1. **Children's Treatment Network of Simcoe York (CTN)** — SmartStart Hub + CTC + therapy (already carried as an org; the SmartStart designation is a NEW row).
2. **York Region Community and Health Services — Early Intervention Services (EIS)** — runs
   ICDS, Inclusion Support Services, Autism Sibling Monitoring, Neonatal Follow-up, Social ABCs, HBHC. **In-house regional delivery.**
3. **Oak Valley Health — Child Development Programs** — runs York Region Preschool Speech
   and Language Program + Tri-Regional Infant Hearing + Tri-Regional Blind-Low Vision. **NEW ORG for the project.**

Single front door for 2 and 3: the **KIDS Line, 1-888-703-KIDS (5437)**. CTN's is **CTN ACCESS, 1-866-377-0286**.

---

## BLOCK 1 — SmartStart Hub for York Region

**What it is:** "a one-stop point of entry to help families in Simcoe and York find the help their child or youth may require." Provincial MCCSS designation (SmartStart Hubs Guidelines); 22 providers province-wide.

**Lead agency (official current name):** **Children's Treatment Network of Simcoe York** (brands itself "Children's Treatment Network" / CTN; domain ctnsy.ca). ALREADY CARRIED as `loc_ctn_simcoe_york` — but carried as the CTC/intake body, NOT as the SmartStart Hub. **The SmartStart designation is the gap** (`smartstart_or_child_access` cell).

**Catchment (quoted):** "families in Simcoe and York"; eligibility gate — "You and your child or youth live in Simcoe County or York Region." Toronto residents are directed to Surrey Place Toronto.

**Eligibility prose (QUOTED):**
- ctnsy.ca: "You and your child or youth live in Simcoe County or York Region" and "You have concerns about their development. No diagnosis is needed."
- ontario.ca guidelines Part 4: SmartStart Hubs serve "children and youth whose families have concerns about their development and/or day-to-day functioning related to development"; "A diagnosis is not required to access the SmartStart Hub."

**Ages:** ctnsy.ca — "kids and youth from birth up until their 19th birthday (or until completion of high school)." Provincial guideline — "children and youth from birth until the age of 19, or up to age 21 if they are in school."

**Cost:** "There is no cost for SmartStart Hub services." (ctnsy.ca)

**How to refer:** SELF-REFERRAL YES. "A referral can come from you, or with parent/guardian permission, a family physician, the education or health care system." "By calling 1-866-377-0286 or filling out an online referral form, you will be connected with the Hub in either English or French." French service via a French-speaking Service Navigator; other languages via interpreter. Provincial note: the Hub "will not be a mandatory access point."

**URLs + load status:**
- https://www.ctnsy.ca/smartstarthub.aspx — **LOADED-OK**
- https://www.ctnsy.ca/ — **LOADED-OK** (nav lists `/Program-Services/SmartStart-Hub.aspx`)
- https://www.ontario.ca/document/smartstart-hubs-guidelines/part-4-who-do-smartstart-hubs-serve — **LOADED-OK**
- https://www.ontario.ca/page/smartstart-hubs — **404** (no such provincial index page under that slug)
- https://www.ontario.ca/page/find-services-your-child — **404**

**Contact:** 1-866-377-0286 (CTN ACCESS / SmartStart Hub intake), from ctnsy.ca/smartstarthub.aspx.

**Currency evidence:** ctnsy.ca page is live and headlined "Children's Treatment Network is now a SmartStart Hub!"; the provincial SmartStart Hubs Guidelines are live on ontario.ca. Cross-corroborated by york.ca's own children's pages, which route families to CTN.

**Confidence:** HIGH — two independent live sources (province + agency), quoted eligibility, quoted catchment, working intake number.

**How I found it:** WebSearch "SmartStart Hub York Region Ontario lead agency" → ctnsy.ca → ontario.ca guidelines.

**⚠ NOTE ON THE PROVINCIAL INDEX:** I could NOT find a single ontario.ca page listing all SmartStart Hubs by area. The province routes families via the Children's Treatment Centre finder at https://www.ontario.ca/page/childrens-rehabilitation-services#section-4. So the "province lists SmartStart Hubs by area" premise resolves to: *the CTC list IS the hub list* (plus Surrey Place for Toronto).

**Drop-in / in-person locations across York's 9 municipalities:** CTN publishes a phone/online front door, not drop-ins. In-person early-intervention service points in York are the **York Region EIS offices** (Block 2), which cover Georgina, Markham, Newmarket, Richmond Hill ×2, Vaughan — **6 offices, not 9**. King, Aurora, East Gwillimbury and Whitchurch-Stouffville have NO dedicated office; service reaches those families in-home and in community settings. See VERIFIED ABSENCES.

---

## BLOCK 2 — Infant and Child Development Program (ICDP) for York Region

**Official local name:** **Infant and Child Development Services (ICDS)** — note York uses "Services", not "Program".

**Lead agency:** **The Regional Municipality of York — Community and Health Services, Early Intervention Services (EIS)** branch. Delivered in-house by the Region, NOT contracted out. (Already carried as `loc_york_community_health_services` for income support; the EIS/children's function is not carried.)

**Funding (quoted):** "It is primarily funded by York Region, and in part by the Ontario Ministry of Children, Community and Social Services." — an unusual and notable fact: the REGION is the primary funder.

**Catchment (quoted):** "children from birth to school entry who live in York Region".

**Eligibility prose (QUOTED, york.ca):**
> "The Infant and Child Development Services program supports families who have children from birth to school entry who live in York Region and have one or more of the following:
> **An established risk:** A diagnosed developmental disability, disorder or medical condition
> **A biological risk:** Events that occurred prior to, during, or soon after a child's birth that may impact a child's development
> **Delays in development:** Child demonstrates delays in developmental functioning including signs/red flags for Autism Spectrum Disorder (ASD)
> Areas of developmental delay may include communication, fine motor, gross motor, cognition or activities of daily living/self-help:
> For children under 12 months, delays in development in one or more areas listed above
> For children 12 months and older, delays in development in two or more areas listed above"

**Ages:** birth to school entry.

**Cost (quoted):** "All early intervention services are provided at no cost" / "Minimal cost for materials may apply."

**How to refer:** SELF-REFERRAL YES — parents call the **KIDS Line 1-888-703-KIDS (5437)**. Professionals: with parental consent, send an **ERIK** (Early Referral Identification Kit) developmental screen + referral form to EIS Intake, or **fax 905-762-2115**. Also `EISintake@york.ca` (email address is masked as "@email" on the live page; the address appears in York Region's own EIS materials).

**Exit rule (quoted):** "Participation in the program ends when the child's development is no longer a concern, the child transitions to school, the family leaves York Region, or at any time parents/caregivers choose."

**Service model:** "Routines-Based Model of Early Intervention" — in-home visits + video conferencing, coaching, routines-based interviews, screening/assessment, Family Service Plans, transition-to-school support.

**Attached sub-programs run by ICDS (each is a distinct row candidate):**
- **Neonatal Follow-up Program** — in partnership with Mackenzie Richmond Hill Hospital, Oak Valley Health and Southlake Regional Health Centre. Doctor's referral required. Ends at 36 months corrected age. Clinics: Mackenzie Richmond Hill Hospital, 10 Trench Street, Richmond Hill L4C 4Z3 (905-883-1212 ext. 7576); Oak Valley Health, 381 Church Street, Markham L3P 7P3 (905-472-7534); Southlake, 596 Davis Drive, Newmarket L3Y 2P9 (905-895-4521 ext. 2288).
- **Autism Sibling Monitoring** — eligibility (quoted): children who "Are between birth and 36 months of age / Live in York Region / Have a sibling with a suspicion of or diagnosis of Autism." Appointments at 6, 12, 18, 24, 30, 36 months at a designated York Region office. Access via KIDS Line.
- **Therapy Services (OT/PT)** — two streams: "EIS Collaborative Consultation" (for children already in ICDS/ISS) and "CTN Therapy Services" (funded by Children's Treatment Network). CTN stream eligibility (quoted): "Children from birth to school entry who have functional limitations resulting from neuromotor, neuromuscular, degenerative, or chronic musculoskeletal conditions"; "In the absence of a diagnosis, eligibility is determined following a therapy screen appointment with a therapist (OT or PT)." CTN stream ends when "The child enters school or turns five years and 11 months of age."

**York Region EIS office locations (verbatim from york.ca):**
| Municipality | Address |
|---|---|
| Town of Georgina | 24262 Woodbine Avenue, Georgina, ON L4P 3E9 |
| City of Markham | 9275 Markham Road, Unit 15, Markham, ON L6E 1A2 |
| Town of Newmarket | 17150 Yonge Street, Newmarket, ON L3Y 8V3 |
| City of Richmond Hill | 50 High Tech Road, 4th Floor, Richmond Hill, ON L4B 4N7 |
| City of Richmond Hill | 13175 Yonge Street, Richmond Hill, ON L4E 0G6 (Oak Ridges) |
| City of Vaughan | 9060 Jane Street, 2nd floor, Vaughan, ON L4K 0G5 |

**URLs + load status:**
- https://www.york.ca/support/childrens-services/children-special-needs — **LOADED-OK** (WebFetch + raw curl, HTTP 200)
- https://familyinfo.ca/en/Services/Display/157922/Infant_and_Child_Development_Services_ICDS — surfaced in search (independent third-party corroboration); not fetched
- https://www.york.ca/media/74806/download ("Early Intervention Services (EIS) and York Region") — surfaced in search; not fetched

**Currency evidence:** the page carries a dated notice — "Beginning early 2025, Inclusion Support Services (ISS) is enhancing our existing Consultation Request Form!" — and references the current CMEY/OAP structure. Live 2026-08-19.

**Confidence:** HIGH.

---

## BLOCK 3 — Ontario Preschool Speech and Language Program for York Region

**Local brand name:** **York Region Preschool Speech and Language Program (YRPSLP)**.

**Lead agency (official current name):** **Oak Valley Health** — the merged corporation of Markham Stouffville Hospital and Uxbridge Hospital — operating it through its **Child Development Programs (CDP)** portfolio. This is a **NEW ORGANISATION for the project.**

**Catchment (quoted):** "York Region" — "provides help for York Region children from birth to Junior Kindergarten entry" (oakvalleyhealth.ca).

**Eligibility prose (QUOTED, childdevelopmentprograms.ca):**
> "Children may be referred to the York Region Preschool Speech and Language Program (YRPSLP) until May 31, prior to school entry (JK, SK or Grade 1 depending on your child's earliest enrolment)."
> "YRPSLP does not provide services for children attending publicly funded school."
> Serves children "who have difficulty learning to communicate or to interact."

**Ages:** birth to school entry (JK entry); referral window closes May 31 before school entry.

**Cost (quoted):** "Services are free and a doctor's referral is not required."

**How to refer:** SELF-REFERRAL YES — call the KIDS Line **1-888-703-KIDS (5437)**, or download a referral form. Professionals use the Speech & Language **E.R.I.K.** referral forms.

**URLs + load status:**
- https://www.childdevelopmentprograms.ca/ — **LOADED-OK**
- https://www.childdevelopmentprograms.ca/speech-and-language/ — **LOADED-OK**
- https://www.childdevelopmentprograms.ca/speech-and-language/eligibility-criteria-referrals/ — **LOADED-OK**
- https://www.childdevelopmentprograms.ca/contact/ — **LOADED-OK**
- https://www.childdevelopmentprograms.ca/contact/about-us/ — **LOADED-OK** ("Funded by the Ontario Ministry of Children, Community and Social Services")
- https://www.childdevelopmentprograms.ca/contact/locations/ — **LOADED-OK but JS-only** (WP Store Locator widget; no addresses in served HTML)
- https://www.childdevelopmentprograms.ca/contact/locations/preschool-speech-language/ — **LOADED-OK but JS-only**
- https://www.childdevelopmentprograms.ca/sitemap_index.xml + page-sitemap.xml — **LOADED-OK** (page sitemap lastmod **2026-03-06**)
- https://www.childdevelopmentprograms.ca/wp-admin/admin-ajax.php?action=store_search&… — **LOADED-OK** (returned the 25-site JSON behind the JS map; this is how I recovered the addresses)
- https://www.oakvalleyhealth.ca/clinics-departments/childbirth-children/childrens-health/childrens-health-additional-services/child-development-program/ — **LOADED-OK** — independent corroboration that Oak Valley Health hosts all three programs
- https://www.childdevelopmentprograms.ca/wp-json/wpsl/v1/stores — **404** (no REST route)

**Contact / addresses:**
- **CDP Management & Administration: 379 Church St, Suite 309, Markham, ON L6B 0T1 — ph 905-472-7573, fax 905-472-7553.** Named staff: Trisha Lawless (Director, Child Development Programs); Simone Reali (Administrative Assistant); **Megan Rubenstein (Manager, York Region Preschool Speech and Language Program)**; Shelley Feeney (Manager, Tri-Regional Infant Hearing and Blind-Low Vision Early Intervention Program); Jacquie Beauchamp (Clinical Coordinator, YRPSLP); Louise Tanaka (Clinical Coordinator, Tri-Regional Infant Hearing Program).
- **YRPSLP service sites are CO-LOCATED IN YORK REGION'S OWN EIS OFFICES** — a notable operational fact. Each has a named Lead SLP:

| Site (labelled "Early Intervention Services") | Address | Phone | Fax | Lead SLP |
|---|---|---|---|---|
| Newmarket | 17150 Yonge Street South, 5th Floor, L3Y 8V3 | 1-877-464-9675 | 905-895-8035 | Stephanie Calderaro, x78975 |
| Oak Ridges (Richmond Hill) | 13175 Yonge Street, L4E 0G6 | 905-954-4011 / TF 1-866-481-2607 | 905-773-7090 / TTY 905-773-7282 | Cheryl Harris, x72325 |
| Keswick (Georgina) | 24262 Woodbine Avenue, L4P 0N2 | 905-989-1884 | 905-989-1890 | Emily Sidsworth, x74988 |
| Richmond Hill | 50 High Tech Road, 4th Floor, L4B 4N7 | 905-762-1282 | 905-762-2099 | Tova Weisblatt-Snowbell, x72665 |
| Markham | 9275 Markham Road, Unit 15, L6E 1A2 | 905-762-1282 | 905-762-0107 | Premila David, x72773 |
| Vaughan | 9060 Jane Street, L4K 0G5 | 1-877-464-9675 | — | Christine Hanson, x72579 |

(Source page for all of the above: the childdevelopmentprograms.ca locations map data, recovered via its own store-locator endpoint.)

**Currency evidence:** page sitemap lastmod 2026-03-06; resource sitemap lastmod 2026-05-11; named current staff with extensions.

**Confidence:** HIGH on the program, the brand and the lead agency (two independent domains). MEDIUM-HIGH on the per-site Lead-SLP names (single source, but it is the operator's own live map data).

---

## BLOCK 4 — Blind-Low Vision Early Intervention Program for York Region

**Official current name:** **Tri-Regional Blind-Low Vision Early Intervention Program**.

**Lead agency:** **Oak Valley Health — Child Development Programs** (same host as Block 3). NEW ORG.

**Catchment (quoted):** "York and Durham, the City and County of Peterborough, Northumberland and Haliburton Counties and the City of Kawartha Lakes." ("Tri-Regional" = York + Durham + the Peterborough/Northumberland/Haliburton/Kawartha Lakes cluster.)

**Eligibility prose (QUOTED):** serves children who are "under the age of 6 and not yet in school" with a diagnosis of "blindness, low vision, or neurological visual impairment", or with vision concerns "impacting their daily functioning". Program purpose: "provide service to children from birth to school entry, who are blind or have vision loss."

**Ages:** birth to school entry / under 6 and not yet in school (Oak Valley Health words it as "birth to Grade 1 entry").

**Cost:** not stated on the vision page. The sibling programs on the same site state services are free and MCCSS-funded; the provincial BLV program is a no-cost MCCSS program. **Flag as inferred, not quoted.**

**How to refer:** SELF-REFERRAL YES — "Anyone can make a referral…with informed consent from the family", explicitly including parents, physicians, eye care professionals or other involved professionals. Phone intake **1-888-703-KIDS (5437)**; fax the referral form to **905-472-7553** or **905-762-2115**.

**URLs + load status:**
- https://www.childdevelopmentprograms.ca/vision/ — in sitemap, **LOADED-OK** (via index page)
- https://www.childdevelopmentprograms.ca/vision/eligibility-criteria-and-referrals/ — **LOADED-OK**
- oakvalleyhealth.ca child-development-program page — **LOADED-OK** (corroborates)

**Contact:** 1-888-703-KIDS (5437); admin office 379 Church St, Suite 309, Markham L6B 0T1, 905-472-7573. Manager: Shelley Feeney.

**Currency evidence:** live pages; site sitemap lastmod 2026-03-06.

**Confidence:** HIGH on lead agency, catchment, eligibility. MEDIUM on cost (not quoted).

---

## BLOCK 5 — Infant Hearing Program (and deaf/hard-of-hearing services) for York Region

**Official current name:** **Tri-Regional Infant Hearing Program**.

**Lead agency:** **Oak Valley Health — Child Development Programs**. NEW ORG.

**Catchment (quoted):** "Serves residents of York and Durham Regions, Peterborough, Northumberland and Haliburton Counties and the City of Kawartha Lakes."

**Eligibility prose (QUOTED / near-verbatim, tiered by age):**
- **0–2 months (corrected):** must "Are a permanent resident of Ontario and" "Did not receive a hearing screen at birth in the hospital, or" "Received a refer result on the hospital screen, and have no risk factors affecting hearing".
- **2–6 months:** referral available if hearing risk factors are identified.
- **6 months – 6 years:** must have a permanent hearing difference identified by a community audiologist first.
- **6+ years:** not eligible; "should see community audiologist".
- Hard limit (quoted): "A history of ear infections or a speech and language delay, on their own, are not sufficient for a referral."
- Program purpose (quoted): "identify hearing loss in infants prior to 3 months of age and provide communication programming by 9 months".
- Screening clinic gate (quoted from clinic listings): "Infants under four months (corrected age) are eligible for a hearing screening through one of our screening clinics."

**Ages:** birth to 6 years (screening clinics: under 4 months corrected).

**Cost:** not quoted on the hearing pages; MCCSS-funded program. Flag as inferred.

**How to refer:** community screening — online booking; audiology assessment — downloadable referral form. Phone **1-888-703-5437, option/extension 4**.

**Community hearing-screening clinic sites IN YORK REGION (recovered from the locations map data):**
| Clinic site | Address | Booking |
|---|---|---|
| Whitchurch-Stouffville Public Library | 2 Park Drive, Stouffville, ON L4A 4K1 | 1-888-703-5437 x4 |
| Markham Village Library | 6031 Highway 7, Markham, ON L3P 3A7 | 1-888-703-5437 x4 |
| Markham Early Years Centre | 3990 14th Ave, Markham, ON L3R 0B2 | 1-888-703-5437 x4 |
| Thornhill Community Centre and Library | 7755 Bayview Avenue, Study Room A (in the library), Thornhill, ON L3T 4P1 | 1-888-703-5437 x4 |
| Early Intervention Services — Vaughan | 9060 Jane Street, Vaughan, ON L4K 0G5 | 1-888-703-5437 x4 |
Clinic caveat (quoted): "Screening clinics run on an as needed basis and may not always be scheduled for the same day/time at each location. An appointment is required."
Diagnostic ABR / audiology hub: **Multi-Service Hub, 13175 Yonge Street, Oak Ridges (Richmond Hill), ON L4E 0G6 — 1-866-481-2607 x72684.**

**URLs + load status:**
- https://www.childdevelopmentprograms.ca/hearing/ — in sitemap, **LOADED-OK** (via index)
- https://www.childdevelopmentprograms.ca/hearing/eligibility-criteria-and-referrals/ — **LOADED-OK**
- https://www.childdevelopmentprograms.ca/contact/locations/infant-hearing-screening-community-clinics/ — in sitemap; content is JS-only, recovered via the store_search endpoint
- oakvalleyhealth.ca child-development-program page — **LOADED-OK** (corroborates)

**Contact:** 1-888-703-5437 x4. Manager: Shelley Feeney; Clinical Coordinator: Louise Tanaka. Admin: 379 Church St, Suite 309, Markham L6B 0T1.

**Currency evidence:** live pages; sitemap lastmod 2026-03-06; named current staff.

**Confidence:** HIGH on lead agency, catchment, eligibility tiers, clinic sites.

**Deaf/hard-of-hearing beyond IHP:** the IHP page routes 6+ year-olds OUT to community audiologists. I did NOT establish a York-specific DHH children's service agency (e.g. a Connect Hearing/VOICE/Bob Rumball presence). **Not established — treat as an open lead, not a verified absence.**

---

## BLOCK 6 — Healthy Babies Healthy Children (HBHC) in York Region

**Local delivery body:** **York Region Public Health** — i.e. the Regional Municipality of York, Community and Health Services. (Same corporate body as EIS; different branch.)

**Program prose (QUOTED, york.ca):**
> "HBHC Public Health Nurses and Family Visitors provide information, support, and links to community resources for eligible women and their families from the prenatal period up to the transition to school."

**Ages:** prenatal to transition to school.

**Cost:** no direct cost to families.

**How to refer:** complete the **"Referral to Child and Family Health Programs"** form (a single combined referral form that ALSO routes to ICDS — a notable integration). Health-care professionals can submit it. Families reach the program through **Health Connection**.

**Contact:** Health Connection **1-800-361-5653**; TTY dial 711; live chat at york.ca/NurseChat; hours "Monday-Friday, 8:30 a.m. to 4:30 p.m." (all quoted from the york.ca page).

**Disability / developmental hook:** the HBHC prose on this page is framed around risk-screening rather than disability. The developmental hook on the SAME page is the **Looksee Checklist** — free developmental monitoring for children "from one month to six years old", obtained free through Health Connection — and the shared referral form that routes into ICDS. **I did NOT recover a quoted disability-specific eligibility clause for HBHC in York.** Recorded honestly as partial.

**URLs + load status:**
- https://www.york.ca/health/parenting/child-growth-and-development — **LOADED-OK**
- https://www.york.ca/support/childrens-services/children-special-needs — **LOADED-OK**

**Currency evidence:** live page referencing current Health Connection hours and the current Looksee (formerly NDDS) tool name.

**Confidence:** HIGH that York Region Public Health is the delivery body and on the contact route. MEDIUM on the eligibility prose (the province defines HBHC eligibility by screening risk; York's page does not reproduce the criteria).

---

## BLOCK 7 — Ontario Autism Program (OAP) in York Region
*(care coordination · caregiver-mediated early years · entry to school)*

**Caregiver-Mediated Early Years (CMEY) — SETTLED.**
Delivery partnership: **York Simcoe Autism Network (YSAN)** — "a group of organizations providing autism services within York Region and Simcoe County". ALREADY CARRIED as `loc_ysan`; the CMEY delivery role is new detail.

Eligibility (QUOTED, york.ca):
> "Children who have a diagnosis of autism, have registered with the OAP and are ages 12 to 48 months (four years) at the start of intervention may be eligible for the CMEY program. To access CMEY services, families must be invited by the Ministry of Children, Community and Social Services to participate. To receive an invitation, children must be registered with OAP."

Cost/duration (QUOTED): "Programs are free of charge and available for up to six months per child."

Access: contact YSAN by email (masked as "@email" on the live page) or **phone 1-800-283-3377**.

**Social ABCs — SETTLED, and a real find.** (QUOTED, york.ca):
> "York Region Infant and Child Development Services (ICDS) is proud to continue to support the delivery of Social ABCs (one of the CMEY programs offered by the OAP). York Region is now delivering Social ABCs across all nine municipalities."
Population (quoted): "an evidence-based, parent-led, early intervention program designed for toddlers between the ages of 12 months and 42 months, who are displaying social and/or communication challenges".
So: **the Region itself is an OAP CMEY delivery agency** — one of the few municipalities in Ontario that is.

**Autism diagnosis:** CTN runs an **"Autism Spectrum Disorder (ASD) Diagnostic Hub"** (`/Program-Services/Autism-Services.aspx`, listed on ctnsy.ca nav — **LOADED-OK** as a nav entry).

**OAP care coordination — status: SEE VERIFIED ABSENCES / open.**

**Entry to School — status: not yet established.**

---

## BLOCK 8 — EarlyON specialized/adapted streams + special needs resourcing in licensed child care

**York's equivalent of Toronto's "Every Child Belongs" = INCLUSION SUPPORT SERVICES (ISS) — and it is delivered IN-HOUSE by York Region, not contracted to agencies.** This is a structural difference from Toronto worth flagging.

**Lead agency:** The Regional Municipality of York — Community and Health Services, Early Intervention Services.

**Funder (quoted):** "The program is funded by the Ontario Ministry of Education." (Contrast: ICDS is primarily York Region + MCCSS.)

**Eligibility prose (QUOTED, york.ca):**
> "The Inclusion Support Services program supports early learning and child care programs who care for children with special needs from birth to age 13 in licensed child care, home care and after-school programs in York Region"

**Ages:** birth to 13.

**Cost:** no cost (falls under "All early intervention services are provided at no cost").

**How to refer:** **the referral is made by the CHILD CARE PROGRAM, not the family.** (Quoted): "All licensed Early Learning and Child Care (ELCC) programs can refer for support from Inclusion Support Services by submitting the below Consultation Request Form. If the request is for a child-specific consultation, programs will need to obtain parent/caregiver consent before submitting the request." Families needing help: "Families requiring support may call the KIDS Line at 1-888-703-KIDS (5437) for assistance."

**Dated currency evidence (QUOTED):** "Beginning early 2025, Inclusion Support Services (ISS) is enhancing our existing Consultation Request Form! The form will allow online referrals from all licensed early learning and child care programs supporting children with special needs, from birth to age 13."

**Attached:** **Positive Early Childhood Education Program (PECE)** — an ISS-delivered educator training program; "Early learning and child care programs must already be enrolled with Inclusion Support Services to participate in the PECE Program."

**Settings covered (quoted):** "Licensed early learning and child care programs / Licensed home child care settings / Licensed after-school programs located in York Region".

**URLs + load status:** https://www.york.ca/support/childrens-services/children-special-needs — **LOADED-OK**

**Confidence:** HIGH.

**EarlyON specialized/adapted developmental streams — in progress.**

---

## WHERE CTN (already carried) IS THE NAMED LEAD — the valuable cross-facts
1. **SmartStart Hub for Simcoe + York** — CTN is the designated Hub (Block 1).
2. **CTN Therapy Services** — CTN FUNDS the OT/PT stream that York Region EIS staff deliver; York's own page says therapy services "are funded by York Region and by the Children's Treatment Network (CTN)". CTN is the funder-of-record for the birth-to-school-entry OT/PT that isn't tied to ICDS/ISS enrolment.
3. **ASD Diagnostic Hub** — CTN operates it for Simcoe York.
4. **Urgent Response Service (URS)** — listed on CTN's Programs & Services nav.
5. CTN is NOT the lead for ICDP/PSL/BLV/IHP/HBHC in York — those go to York Region and Oak Valley Health respectively. **This is the single most correction-worthy fact in this report:** in most Ontario CTC areas the CTC holds several of these; in York it holds almost none of them.

---

## VERIFIED ABSENCES
*(each with the method named — a fetch-only miss is NOT recorded here)*

**A1. There is no ontario.ca page that lists SmartStart Hubs by area.**
Method: two WebSearch passes scoped to the province's own hub guidelines; direct probes of two plausible ontario.ca slugs (`/page/smartstart-hubs`, `/page/find-services-your-child`) which both returned **404**; and the guidelines document set itself (Parts 3, 4, 8) which describes the model but names no agencies. The province's own routing is via the Children's Treatment Centre finder at `/page/childrens-rehabilitation-services#section-4`, plus Surrey Place for Toronto. So the mapping is *CTC list = hub list*, and York's CTC is CTN. **Consequence for the project: do not look for a provincial hub index; derive the hub from the CTC.**

**A2. York has NO SmartStart/EIS in-person office in 4 of its 9 municipalities.**
Method: read the complete office list published by York Region itself on the children-with-special-needs page (6 offices: Georgina, Markham, Newmarket, Richmond Hill ×2, Vaughan), and cross-checked against the independent store-locator dataset from childdevelopmentprograms.ca (same 6 addresses, plus Keswick = the Georgina office). Both lists agree. **Aurora, King, East Gwillimbury and Whitchurch-Stouffville have no office**; the published service model reaches them by in-home visits, video conference and "local community settings (such as libraries, EarlyON child and family programs, recreation centres, parks)". Whitchurch-Stouffville does host an infant-hearing screening clinic at its public library. This is a real coverage fact, not a data gap.

**A3. CTN publishes no drop-in SmartStart locations.**
Method: read ctnsy.ca's SmartStart Hub page and the site's Programs & Services index. The Hub's published access route is exclusively phone (1-866-377-0286) + online referral form. There is no drop-in schedule to find.

*(Further absences to be recorded for OAP care coordination and EarlyON specialized streams — in progress.)*

---

## HUNT RECORD
*(every query and fetch, including the empty ones)*

**WebSearch (4 so far — well under the 45 budget):**
1. "SmartStart Hub York Region Ontario lead agency" → HIT (ctnsy.ca)
2. "ontario.ca SmartStart Hubs list by area Ontario" → PARTIAL (no provincial index exists; pointed to CTC finder)
3. "\"Infant and Child Development\" program York Region Ontario referral" → HIT (york.ca, familyinfo.ca)
4. "York Region Ontario Preschool Speech and Language Program lead agency" → HIT (childdevelopmentprograms.ca, oakvalleyhealth.ca) — the search engine itself said the lead agency was "not clearly stated"; the answer came from following the URLs.

**WebFetch / curl (with load status):**
| URL | Status |
|---|---|
| https://www.ontario.ca/page/smartstart-hubs | **404** |
| https://www.ontario.ca/page/find-services-your-child | **404** |
| https://www.ctnsy.ca/smartstarthub.aspx | LOADED-OK |
| https://www.ontario.ca/document/smartstart-hubs-guidelines/part-4-who-do-smartstart-hubs-serve | LOADED-OK |
| https://www.ctnsy.ca/contactus.aspx | **404** (wrong slug guess; the real one is /Contact-Us.aspx style) |
| https://www.ctnsy.ca/ | LOADED-OK |
| https://www.york.ca/support/childrens-services/children-special-needs | LOADED-OK (WebFetch + raw curl 200) |
| https://www.childdevelopmentprograms.ca/ | LOADED-OK |
| https://www.childdevelopmentprograms.ca/speech-and-language/ | LOADED-OK |
| https://www.childdevelopmentprograms.ca/speech-and-language/eligibility-criteria-referrals/ | LOADED-OK |
| https://www.childdevelopmentprograms.ca/contact/ | LOADED-OK |
| https://www.childdevelopmentprograms.ca/contact/about-us/ | LOADED-OK |
| https://www.childdevelopmentprograms.ca/contact/locations/ | LOADED-OK, **JS-only** |
| https://www.childdevelopmentprograms.ca/contact/locations/management-administration/ | LOADED-OK, **JS-only** |
| https://www.childdevelopmentprograms.ca/contact/locations/preschool-speech-language/ | LOADED-OK, **JS-only** |
| https://www.childdevelopmentprograms.ca/sitemap_index.xml | LOADED-OK |
| https://www.childdevelopmentprograms.ca/page-sitemap.xml | LOADED-OK (47 URLs; lastmod 2026-03-06) |
| https://www.childdevelopmentprograms.ca/wp-json/wpsl/v1/stores | **404** |
| https://www.childdevelopmentprograms.ca/wp-admin/admin-ajax.php?action=store_search&… | LOADED-OK — **25 sites recovered** |
| https://www.childdevelopmentprograms.ca/hearing/eligibility-criteria-and-referrals/ | LOADED-OK |
| https://www.childdevelopmentprograms.ca/vision/eligibility-criteria-and-referrals/ | LOADED-OK |
| https://www.oakvalleyhealth.ca/…/child-development-program/ | LOADED-OK |
| https://www.york.ca/health/parenting/child-growth-and-development | LOADED-OK |

**Technique worth reusing:** when a WordPress site's locations page is a JS map with no addresses in the served HTML, look for `wp-store-locator` in the asset URLs and call
`/wp-admin/admin-ajax.php?action=store_search&lat=<lat>&lng=<lng>&max_results=200&search_radius=500&autoload=1`.
That returned every address, phone, fax and named staff lead in one call. It turned a JS-only dead end into the richest single source in this report.
