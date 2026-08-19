# York Region — Children's Early Intervention / Child Development Lead Agencies
## Sub-agent A to Finder 04 — W0 Part 2 retro-completeness sweep
Date: 2026-08-19 · Status: **COMPLETE** (all 8 assignments dispositioned)

---

## THE ONE-LINE ANSWER
York's early-intervention landscape splits across **three** bodies, not one. This is the
single most correction-worthy structural fact in this report: **in most Ontario CTC areas the
Children's Treatment Centre holds several of these designations; in York it holds almost none of them.**

| Designation | Lead agency for York | Already carried? |
|---|---|---|
| SmartStart Hub | **Children's Treatment Network of Simcoe York (CTN)** | Org YES / designation NO |
| Infant & Child Development (ICDS) | **York Region — Community and Health Services, Early Intervention Services (EIS)** | NO |
| Preschool Speech & Language (YRPSLP) | **Oak Valley Health — Child Development Programs** | **NO — new org** |
| Blind-Low Vision Early Intervention | **Oak Valley Health — Child Development Programs** | **NO — new org** |
| Infant Hearing Program | **Oak Valley Health — Child Development Programs** | **NO — new org** |
| Healthy Babies Healthy Children | **York Region Public Health** (same corporation as EIS) | NO |
| OAP regional intake (ETS/CMEY/Core/URS) | **CTN** (`OAPintake@ctnsy.ca`), delivery by **YSAN** partners | Orgs YES / roles NO |
| OAP care coordination | **AccessOAP — province-wide, NOT regional** → VERIFIED ABSENCE | n/a |
| Special needs resourcing in licensed child care | **R.I.S.E. / Inclusion Support Services — York Region EIS, in-house** | NO |

**Three front doors, and families must pick the right one:**
- **KIDS Line 1-888-703-KIDS (5437)** → York Region EIS *and* Oak Valley Health CDP (shared number)
- **CTN ACCESS 1-866-377-0286** → SmartStart Hub, CTN therapy, ASD Diagnostic Hub, OAP intake (ext. 200)
- **Health Connection 1-800-361-5653** → HBHC, Looksee checklists, public health

---

## BLOCK 1 — SmartStart Hub for York Region

**What it is:** "a one-stop point of entry to help families in Simcoe and York find the help their child or youth may require." A provincial MCCSS designation (SmartStart Hubs Guidelines); 22 providers province-wide.

**Lead agency (official current name):** **Children's Treatment Network of Simcoe York** — brands itself "Children's Treatment Network" / CTN; domain ctnsy.ca. ALREADY CARRIED as `loc_ctn_simcoe_york`, but carried as the CTC/intake body, **NOT as the SmartStart Hub. The SmartStart designation is the gap** (checklist cell `smartstart_or_child_access`).

**Catchment (QUOTED):** "families in Simcoe and York". Eligibility gate: "You and your child or youth live in Simcoe County or York Region." Toronto residents are directed to Surrey Place Toronto.

**Eligibility prose (QUOTED):**
- ctnsy.ca: *"You and your child or youth live in Simcoe County or York Region"* and *"You have concerns about their development. No diagnosis is needed."*
- ontario.ca guidelines Part 4: SmartStart Hubs serve *"children and youth whose families have concerns about their development and/or day-to-day functioning related to development"*; *"A diagnosis is not required to access the SmartStart Hub."*

**Ages:** ctnsy.ca — *"kids and youth from birth up until their 19th birthday (or until completion of high school)."* Provincial guideline — *"children and youth from birth until the age of 19, or up to age 21 if they are in school."* (Note the mismatch: the agency states a narrower ceiling than the province allows.)

**Cost (QUOTED):** *"There is no cost for SmartStart Hub services."*

**How to refer:** **SELF-REFERRAL YES.** *"A referral can come from you, or with parent/guardian permission, a family physician, the education or health care system."* *"By calling 1-866-377-0286 or filling out an online referral form, you will be connected with the Hub in either English or French."* French service via a French-speaking Service Navigator; other languages via interpreter. Provincial note: the Hub *"will not be a mandatory access point"* — families who already know what they need can go straight to a provider.

**URLs + load status:**
| URL | Status |
|---|---|
| https://www.ctnsy.ca/smartstarthub.aspx | **LOADED-OK** |
| https://www.ctnsy.ca/ | **LOADED-OK** (nav lists `/Program-Services/SmartStart-Hub.aspx`) |
| https://www.ontario.ca/document/smartstart-hubs-guidelines/part-4-who-do-smartstart-hubs-serve | **LOADED-OK** |
| https://www.ontario.ca/page/smartstart-hubs | **404** |
| https://www.ontario.ca/page/find-services-your-child | **404** |
| https://www.ctnsy.ca/contactus.aspx | **404** (my slug guess was wrong) |

**Contact:** 1-866-377-0286 (CTN ACCESS / SmartStart Hub intake) — from ctnsy.ca/smartstarthub.aspx.

**Currency evidence:** ctnsy.ca page is live and headlined "Children's Treatment Network is now a SmartStart Hub!"; the provincial SmartStart Hubs Guidelines are live on ontario.ca; york.ca's own children's pages route families to CTN.

**Confidence: HIGH** — two independent live sources (province + agency), quoted eligibility, quoted catchment, working intake number.

**How I found it:** WebSearch "SmartStart Hub York Region Ontario lead agency" → ctnsy.ca → ontario.ca guidelines → corroborated on york.ca.

**⚠ THE PROVINCIAL INDEX DOES NOT EXIST — see VERIFIED ABSENCE A1.** The brief's premise ("the province lists SmartStart Hubs by area") resolves to: *the Children's Treatment Centre list IS the hub list* (plus Surrey Place for Toronto), at https://www.ontario.ca/page/childrens-rehabilitation-services#section-4.

**Drop-in / in-person locations across the 9 municipalities — see VERIFIED ABSENCES A2 and A3.** CTN publishes a phone + online front door only. The in-person early-intervention service points in York are the **York Region EIS offices** (Block 2): **6 offices covering 5 municipalities**, not 9.

---

## BLOCK 2 — Infant and Child Development Program (ICDP) for York Region

**Official local name:** **Infant and Child Development Services (ICDS)** — York uses "Services", not "Program". Search on the provincial term alone will miss it.

**Lead agency (official current name):** **The Regional Municipality of York — Community and Health Services, Early Intervention Services (EIS)** branch. Delivered **in-house by the Region**, not contracted out. (`loc_york_community_health_services` is carried for income support; the EIS/children's function is not.)

**Funding (QUOTED) — notable:** *"It is primarily funded by York Region, and in part by the Ontario Ministry of Children, Community and Social Services."* The **Region is the primary funder**, which is unusual and matters for durability/eligibility reasoning.

**Catchment (QUOTED):** *"children from birth to school entry who live in York Region"*.

**Eligibility prose (QUOTED, york.ca):**
> "The Infant and Child Development Services program supports families who have children from birth to school entry who live in York Region and have one or more of the following:
> **An established risk:** A diagnosed developmental disability, disorder or medical condition
> **A biological risk:** Events that occurred prior to, during, or soon after a child's birth that may impact a child's development
> **Delays in development:** Child demonstrates delays in developmental functioning including signs/red flags for Autism Spectrum Disorder (ASD)
> Areas of developmental delay may include communication, fine motor, gross motor, cognition or activities of daily living/self-help:
> For children under 12 months, delays in development in one or more areas listed above
> For children 12 months and older, delays in development in two or more areas listed above"

**Ages:** birth to school entry.

**Cost (QUOTED):** *"All early intervention services are provided at no cost"* / *"Minimal cost for materials may apply."*

**How to refer:** **SELF-REFERRAL YES** — parents call the **KIDS Line 1-888-703-KIDS (5437)**. Professionals: with parental consent, send an **ERIK** (Early Referral and Identification Kit) developmental screen plus the referral form to EIS Intake, or **fax 905-762-2115**. An intake email exists but is masked as "@email" by york.ca's scraper defence; York Region's EIS materials publish it as `EISintake@york.ca` (**flagged MEDIUM confidence — I did not read it off a rendered page**).

**Exit rule (QUOTED):** *"Participation in the program ends when the child's development is no longer a concern, the child transitions to school, the family leaves York Region, or at any time parents/caregivers choose."*

**Service model (QUOTED):** the *"Routines-Based Model of Early Intervention"* — in-home visits + video conferencing, coaching, routines-based interviews, screening/assessment, Family Service Plans, transition-to-school support. Delivered in the family home, "local community settings (such as libraries, EarlyON child and family programs, recreation centres, parks)", and York Region EIS offices.

### Sub-programs run inside ICDS — each is a distinct row candidate

**(a) Neonatal Follow-up Program.** In partnership with Mackenzie Richmond Hill Hospital, Oak Valley Health and Southlake Regional Health Centre. **Doctor's referral required** (the only physician-gated route in this whole block). Ends at 36 months corrected age. First appointment 4–6 weeks post-discharge, then 4/8/12/18/24/30/36 months corrected. ~45 minutes. Bring the child's Ontario Health card. Clinics:
- Mackenzie Richmond Hill Hospital, 10 Trench Street, Richmond Hill, ON L4C 4Z3 — 905-883-1212 ext. 7576
- Oak Valley Health, 381 Church Street, Markham, ON L3P 7P3 — 905-472-7534
- Southlake Regional Health Centre, 596 Davis Drive, Newmarket, ON L3Y 2P9 — 905-895-4521 ext. 2288

If speech/language concerns arise, the clinic refers on to YRPSLP (Block 3).

**(b) Autism Sibling Monitoring.** Eligibility (QUOTED): children who *"Are between birth and 36 months of age / Live in York Region / Have a sibling with a suspicion of or diagnosis of Autism."* Appointments at 6, 12, 18, 24, 30, 36 months, in person at a designated York Region office, 1–1.5 hours. Access via KIDS Line; professionals refer with ERIK + referral form to intake or fax 905-762-2115.

**(c) Therapy Services (OT/PT).** Two streams. *"Therapy services are funded by York Region and by the Children's Treatment Network (CTN)."*
- **EIS Collaborative Consultation** — for families already enrolled in ICDS or ISS.
- **CTN Therapy Services** — eligibility (QUOTED): *"Children from birth to school entry who have functional limitations resulting from neuromotor, neuromuscular, degenerative, or chronic musculoskeletal conditions"*; *"In the absence of a diagnosis, eligibility is determined following a therapy screen appointment with a therapist (OT or PT)."* Ends when *"The child enters school or turns five years and 11 months of age."* Access via KIDS Line, or **CTN ACCESS 1-866-377-0286**, or fax a developmental screen (ERIK or Looksee) plus referral form to 905-762-2115.

### York Region EIS office locations (verbatim from york.ca)
| Municipality | Address |
|---|---|
| Town of Georgina | 24262 Woodbine Avenue, Georgina, ON L4P 3E9 |
| City of Markham | 9275 Markham Road, Unit 15, Markham, ON L6E 1A2 |
| Town of Newmarket | 17150 Yonge Street, Newmarket, ON L3Y 8V3 |
| City of Richmond Hill | 50 High Tech Road, 4th Floor, Richmond Hill, ON L4B 4N7 |
| City of Richmond Hill | 13175 Yonge Street, Richmond Hill, ON L4E 0G6 (Oak Ridges) |
| City of Vaughan | 9060 Jane Street, 2nd floor, Vaughan, ON L4K 0G5 |

**URLs + load status:**
| URL | Status |
|---|---|
| https://www.york.ca/support/childrens-services/children-special-needs | **LOADED-OK** (WebFetch + raw curl HTTP 200) |
| https://www.york.ca/support/childrens-services/early-years-support-services-registry (+ `?page=1..5`) | **LOADED-OK** — independent York Region index corroborating ICDS, ISS, YRPSLP, IHP, BLV |
| https://familyinfo.ca/en/Services/Display/157922/Infant_and_Child_Development_Services_ICDS | surfaced in search (third-party corroboration); not fetched |
| https://www.centralhealthline.ca/displayservice.aspx?id=157922 | surfaced in search (third-party corroboration); not fetched |
| https://www.york.ca/media/74806/download ("Early Intervention Services (EIS) and York Region") | surfaced in search; not fetched |

**Currency evidence:** the page carries a dated notice — *"Beginning early 2025, Inclusion Support Services (ISS) is enhancing our existing Consultation Request Form!"* — and reflects the current OAP/CMEY structure. Live 2026-08-19.

**Confidence: HIGH.**

**How I found it:** WebSearch on the provincial program name + "York Region Ontario" → york.ca → raw-HTML read of the full page (WebFetch summarised; curl gave the verbatim prose).

---

## BLOCK 3 — Ontario Preschool Speech and Language Program for York Region

**Local brand name:** **York Region Preschool Speech and Language Program (YRPSLP)**.

**Lead agency behind the brand (official current name):** **Oak Valley Health** — the merged corporation of Markham Stouffville Hospital and Uxbridge Hospital — operating it through its **Child Development Programs (CDP)** portfolio. **NEW ORGANISATION for the project.**

> **Renaming trap cleared:** York Region's own Early Years registry still lists the neonatal partner as *"Markham Stouffville Hospital"* on one page and *"Oak Valley Health"* on another. Markham Stouffville Hospital → **Oak Valley Health** is a rename, not a closure. Cite Oak Valley Health.

**Catchment (QUOTED):** *"York Region"* — *"provides help for York Region children from birth to Junior Kindergarten entry"* (oakvalleyhealth.ca).

**Eligibility prose (QUOTED, childdevelopmentprograms.ca):**
> "Children may be referred to the York Region Preschool Speech and Language Program (YRPSLP) until May 31, prior to school entry (JK, SK or Grade 1 depending on your child's earliest enrolment)."
> "YRPSLP does not provide services for children attending publicly funded school."
> The program serves children "who have difficulty learning to communicate or to interact."
> Program focus: "prevention, early identification and treatment of speech and language problems."

**Ages:** birth to school entry (JK entry). **Hard deadline: the referral window closes May 31 before school entry** — an operational fact worth surfacing to caregivers.

**Cost (QUOTED):** *"Services are free and a doctor's referral is not required."*

**How to refer:** **SELF-REFERRAL YES** — call the **KIDS Line 1-888-703-KIDS (5437)**, or download a referral form. Professionals use the Speech & Language **E.R.I.K.** referral form.

**URLs + load status:**
| URL | Status |
|---|---|
| https://www.childdevelopmentprograms.ca/ | **LOADED-OK** |
| https://www.childdevelopmentprograms.ca/speech-and-language/ | **LOADED-OK** |
| https://www.childdevelopmentprograms.ca/speech-and-language/eligibility-criteria-referrals/ | **LOADED-OK** |
| https://www.childdevelopmentprograms.ca/contact/ | **LOADED-OK** |
| https://www.childdevelopmentprograms.ca/contact/about-us/ | **LOADED-OK** — *"Funded by the Ontario Ministry of Children, Community and Social Services"* |
| https://www.childdevelopmentprograms.ca/contact/locations/ | **LOADED-OK but JS-ONLY** (no addresses in served HTML) |
| https://www.childdevelopmentprograms.ca/contact/locations/management-administration/ | **LOADED-OK but JS-ONLY** |
| https://www.childdevelopmentprograms.ca/contact/locations/preschool-speech-language/ | **LOADED-OK but JS-ONLY** |
| https://www.childdevelopmentprograms.ca/sitemap_index.xml | **LOADED-OK** |
| https://www.childdevelopmentprograms.ca/page-sitemap.xml | **LOADED-OK** (47 URLs; **lastmod 2026-03-06**) |
| https://www.childdevelopmentprograms.ca/wp-json/wpsl/v1/stores | **404** |
| https://www.childdevelopmentprograms.ca/wp-admin/admin-ajax.php?action=store_search&… | **LOADED-OK — 25 sites recovered** (see technique note) |
| https://www.oakvalleyhealth.ca/clinics-departments/childbirth-children/childrens-health/childrens-health-additional-services/child-development-program/ | **LOADED-OK** — independent corroboration that Oak Valley Health hosts all three programs |

**Contact — CDP Management & Administration:**
**379 Church St, Suite 309, Markham, ON L6B 0T1 — phone 905-472-7573, fax 905-472-7553.**
Named current staff (from the operator's own location record): Trisha Lawless (Director, Child Development Programs); Simone Reali (Administrative Assistant); **Megan Rubenstein (Manager, York Region Preschool Speech and Language Program)**; Shelley Feeney (Manager, Tri-Regional Infant Hearing and Blind-Low Vision Early Intervention Program); Jacquie Beauchamp (Clinical Coordinator, YRPSLP); Louise Tanaka (Clinical Coordinator, Tri-Regional Infant Hearing Program).

**⚠ Operationally important:** **YRPSLP's service sites are CO-LOCATED IN YORK REGION'S OWN EIS OFFICES.** The store-locator labels every York site "Early Intervention Services" at the exact addresses york.ca publishes for EIS. So the Region and Oak Valley Health share buildings while being separate corporations — which is why the KIDS Line is a single number for both.

| Site (labelled "Early Intervention Services") | Address | Phone | Fax | Lead SLP |
|---|---|---|---|---|
| Newmarket | 17150 Yonge Street South, 5th Floor, L3Y 8V3 | 1-877-464-9675 | 905-895-8035 | Stephanie Calderaro, x78975 |
| Oak Ridges (Richmond Hill) | 13175 Yonge Street, L4E 0G6 | 905-954-4011 / TF 1-866-481-2607 | 905-773-7090 / TTY 905-773-7282 | Cheryl Harris, x72325 |
| Keswick (Georgina) | 24262 Woodbine Avenue, L4P 0N2 | 905-989-1884 | 905-989-1890 | Emily Sidsworth, x74988 |
| Richmond Hill | 50 High Tech Road, 4th Floor, L4B 4N7 | 905-762-1282 | 905-762-2099 | Tova Weisblatt-Snowbell, x72665 |
| Markham | 9275 Markham Road, Unit 15, L6E 1A2 | 905-762-1282 | 905-762-0107 | Premila David, x72773 |
| Vaughan | 9060 Jane Street, L4K 0G5 | 1-877-464-9675 | — | Christine Hanson, x72579 |

**Currency evidence:** page sitemap lastmod **2026-03-06**; resource sitemap lastmod **2026-05-11**; named current staff with live extensions.

**Confidence: HIGH** on the program, the brand and the lead agency (two independent domains: childdevelopmentprograms.ca + oakvalleyhealth.ca, plus York Region's registry naming "York Region Preschool Speech and Language" as a distinct provider). **MEDIUM-HIGH** on the per-site Lead-SLP names (single source, but it is the operator's own live map data).

**How I found it:** WebSearch "York Region Ontario Preschool Speech and Language Program lead agency" — the search engine's own synthesis said the lead agency was "not clearly stated". The answer came only from following the URLs and reading them.

---

## BLOCK 4 — Blind-Low Vision Early Intervention Program for York Region

**Official current name:** **Tri-Regional Blind-Low Vision Early Intervention Program.**

**Lead agency:** **Oak Valley Health — Child Development Programs** (same host as Blocks 3 and 5). **NEW ORG.**

**Catchment (QUOTED):** *"York and Durham, the City and County of Peterborough, Northumberland and Haliburton Counties and the City of Kawartha Lakes."*
Corroborated in York Region's own words on its Early Years registry: *"The program supports children residing in the York and Durham Regions, Peterborough, Northumberland, Haliburton Counties and City of Kawartha Lakes."*
("Tri-Regional" = York + Durham + the Peterborough/Northumberland/Haliburton/Kawartha Lakes cluster.)

**Eligibility prose (QUOTED):** serves children who are *"under the age of 6 and not yet in school"* with a diagnosis of *"blindness, low vision, or neurological visual impairment"*, or with vision concerns *"impacting their daily functioning"*. Purpose: *"provide service to children from birth to school entry, who are blind or have vision loss."*

**Ages:** birth to school entry / under 6 and not yet in school. (Oak Valley Health words it "birth to Grade 1 entry".)

**Cost:** **NOT QUOTED on the vision page.** The sibling YRPSLP page states services are free, and the site as a whole is MCCSS-funded; the provincial BLV program is no-cost. **Flagged as inferred, not quoted — do not ship an unsourced "free".**

**How to refer:** **SELF-REFERRAL YES** — *"Anyone can make a referral…with informed consent from the family"*, explicitly including parents, physicians, eye care professionals or other involved professionals. Phone intake **1-888-703-KIDS (5437)**; **fax the referral form to 905-472-7553 or 905-762-2115.**

**URLs + load status:**
| URL | Status |
|---|---|
| https://www.childdevelopmentprograms.ca/vision/eligibility-criteria-and-referrals/ | **LOADED-OK** |
| https://www.childdevelopmentprograms.ca/vision/ | **LOADED-OK** (via site index; also in page-sitemap) |
| oakvalleyhealth.ca child-development-program page | **LOADED-OK** (corroborates) |
| york.ca early-years-support-services-registry?page=3 | **LOADED-OK** (independent corroboration of catchment) |

**Contact:** 1-888-703-KIDS (5437); admin 379 Church St, Suite 309, Markham L6B 0T1, 905-472-7573, fax 905-472-7553. Manager: Shelley Feeney.

**Currency evidence:** live pages; site sitemap lastmod 2026-03-06; York Region's registry carries the same catchment prose.

**Confidence: HIGH** on lead agency, catchment, eligibility. **MEDIUM** on cost (not quoted anywhere I could reach).

---

## BLOCK 5 — Infant Hearing Program (and deaf/hard-of-hearing services) for York Region

**Official current name:** **Tri-Regional Infant Hearing Program.**

**Lead agency:** **Oak Valley Health — Child Development Programs.** **NEW ORG.**

**Catchment (QUOTED):** *"Serves residents of York and Durham Regions, Peterborough, Northumberland and Haliburton Counties and the City of Kawartha Lakes."*
York Region's registry corroborates and adds scope: *"The program focuses on monitoring babies who are at risk for hearing loss, audiology services, family support services with social workers and communication development services."*

**Eligibility prose (QUOTED / near-verbatim, tiered by age — this is unusually gated and worth carrying in full):**
- **0–2 months (corrected):** *"Are a permanent resident of Ontario and"* *"Did not receive a hearing screen at birth in the hospital, or"* *"Received a refer result on the hospital screen, and have no risk factors affecting hearing"*
- **2–6 months:** referral available if hearing risk factors are identified
- **6 months – 6 years:** must have a permanent hearing difference **identified by a community audiologist first**
- **6+ years:** **not eligible**; *"should see community audiologist"*
- Hard limit (QUOTED): *"A history of ear infections or a speech and language delay, on their own, are not sufficient for a referral."*
- Purpose (QUOTED): *"identify hearing loss in infants prior to 3 months of age and provide communication programming by 9 months"*
- Screening-clinic gate (QUOTED): *"Infants under four months (corrected age) are eligible for a hearing screening through one of our screening clinics."*

**Ages:** birth to 6 years (screening clinics: under 4 months corrected).

**Cost:** **NOT QUOTED** on the hearing pages. MCCSS-funded. Flagged as inferred.

**How to refer:** community screening — online booking; audiology assessment — downloadable referral form. Phone **1-888-703-5437, option/extension 4**.

### Community hearing-screening clinic sites IN YORK REGION
(recovered from the operator's own locations dataset)
| Clinic site | Address | Booking |
|---|---|---|
| Whitchurch-Stouffville Public Library | 2 Park Drive, Stouffville, ON L4A 4K1 | 1-888-703-5437 x4 |
| Markham Village Library | 6031 Highway 7, Markham, ON L3P 3A7 | 1-888-703-5437 x4 |
| Markham Early Years Centre | 3990 14th Ave, Markham, ON L3R 0B2 | 1-888-703-5437 x4 |
| Thornhill Community Centre and Library | 7755 Bayview Avenue, Study Room A (in the library), Thornhill, ON L3T 4P1 | 1-888-703-5437 x4 |
| Early Intervention Services — Vaughan | 9060 Jane Street, Vaughan, ON L4K 0G5 | 1-888-703-5437 x4 |

Clinic caveat (QUOTED): *"Screening clinics run on an as needed basis and may not always be scheduled for the same day/time at each location. An appointment is required."*
Diagnostic ABR / audiology hub: **Multi-Service Hub, 13175 Yonge Street, Oak Ridges (Richmond Hill), ON L4E 0G6 — 1-866-481-2607 x72684.**

**URLs + load status:**
| URL | Status |
|---|---|
| https://www.childdevelopmentprograms.ca/hearing/eligibility-criteria-and-referrals/ | **LOADED-OK** |
| https://www.childdevelopmentprograms.ca/hearing/ | **LOADED-OK** (via site index; in page-sitemap) |
| https://www.childdevelopmentprograms.ca/contact/locations/infant-hearing-screening-community-clinics/ | in sitemap; **JS-only**, content recovered via the store_search endpoint |
| oakvalleyhealth.ca child-development-program page | **LOADED-OK** (corroborates) |
| york.ca early-years-support-services-registry?page=3 | **LOADED-OK** (corroborates) |

**Contact:** 1-888-703-5437 x4. Manager: Shelley Feeney; Clinical Coordinator: Louise Tanaka. Admin: 379 Church St, Suite 309, Markham L6B 0T1.

**Currency evidence:** live pages; sitemap lastmod 2026-03-06; named current staff.

**Confidence: HIGH** on lead agency, catchment, eligibility tiers, clinic sites.

**Deaf/hard-of-hearing beyond IHP:** the IHP explicitly routes 6+ year-olds OUT to community audiologists, and the program's own scope covers "communication development services" only within its age gate. A separate finding: **CTN provides paediatric audiology at its Richmond Hill site** — York Region's registry (QUOTED): *"Audiology services are provided by a registered audiologist and offered at the Children's Treatment Network Richmond Hill site"*, focused on *"children with multiple special needs"*. I did **NOT** establish a York-specific DHH children's agency beyond these (no Bob Rumball / VOICE / Canadian Hearing Services York presence confirmed). **Recorded as an OPEN LEAD, not a verified absence — I did not run a dedicated search for it.**

---

## BLOCK 6 — Healthy Babies Healthy Children (HBHC) in York Region

**Local delivery body:** **York Region Public Health** — i.e. The Regional Municipality of York, Community and Health Services. Same corporation as EIS, different branch. Confirmed in York's own registry (QUOTED): *"A home visiting program offered by York Region Public Health."*

**Program prose (QUOTED, york.ca):**
> "HBHC Public Health Nurses and Family Visitors provide information, support, and links to community resources for eligible women and their families from the prenatal period up to the transition to school."
> (registry) "Healthy Babies Healthy Children provides eligible families with information, support and connections to community resources."

**Ages:** prenatal to transition to school. **Cost:** no direct cost to families. **Voluntary.**

**How to refer:** complete the **"Referral to Child and Family Health Programs"** form — **a single combined form that ALSO routes to ICDS**. This shared-form integration is the practical link between public health and early intervention in York, and is worth carrying. Health-care professionals submit it. Families reach the program through **Health Connection**.

**Contact (all QUOTED from the york.ca page):** Health Connection **1-800-361-5653**; **TTY dial 711**; live chat at **york.ca/NurseChat**; hours *"Monday-Friday, 8:30 a.m. to 4:30 p.m."* Registry-listed address for the early-years function: **17150 Yonge St, Newmarket, ON L3Y 8V3.**

**Disability / developmental hook — HONEST PARTIAL.** York's HBHC prose is framed around risk screening, not disability, and **I could not recover a quoted disability-specific eligibility clause for HBHC in York.** The developmental hooks that ARE on the same page and are quotable:
- **Looksee Checklists** — free developmental monitoring, *"from one month to six years old"*, "yes/no questions about child abilities and parenting guidance", obtained free via Health Connection. (This is the renamed NDDS.)
- The **shared referral form** that routes into ICDS.
- The **Red Flags Guide** (registry, QUOTED): *"a quick reference tool to assist early years and health care professionals in knowing when and where to refer children from birth to six years of age for whom there are potential health, growth and development concerns."*

**Adjacent, and a real distinction to carry:** the **Nurse-Family Partnership (NFP)** program is a *separate* York Region home-visiting program with a narrow gate (QUOTED): *"Twenty-four years of age or younger / First time mother / Twenty-eight weeks gestation or earlier in pregnancy / Experiencing financial hardship"*, and (QUOTED) *"if clients do not meet the above eligibility criteria, they can be referred to the Healthy Babies Healthy Children (HBHC) program."* **NFP is the narrower door; HBHC is the fallback.** Do not conflate them.

**URLs + load status:**
| URL | Status |
|---|---|
| https://www.york.ca/health/parenting/child-growth-and-development | **LOADED-OK** |
| https://www.york.ca/support/childrens-services/early-years-support-services-registry?page=2 | **LOADED-OK** |
| https://www.york.ca/support/childrens-services/children-special-needs | **LOADED-OK** |

**Currency evidence:** live page with current Health Connection hours and the current "Looksee" tool name (the pre-2019 name was NDDS).

**Confidence: HIGH** that York Region Public Health is the delivery body, and on the contact/referral route. **MEDIUM** on eligibility prose — the province defines HBHC eligibility by screening risk and York's page does not reproduce criteria.

---

## BLOCK 7 — Ontario Autism Program (OAP) in York Region

### 7a. OAP care coordination — **VERIFIED ABSENCE of a York-specific lead. See A4.**
Care coordination is held **centrally by AccessOAP**, the province's Independent Intake Organization — not by a York agency. QUOTED (ontario.ca): *"AccessOAP is the Ontario Autism Program's Independent Intake Organization that supports everyone registered in the Ontario Autism Program"*; *"AccessOAP care coordinators are available to: answer your questions, help you understand your service options, help you access needs-based services and supports in your community."* AccessOAP's own page (QUOTED): *"Building on successful models that exist across Ontario, Access OAP care coordinators support families in their local communities"*; they are *"experts who have knowledge about what services and supports are available locally."*
**Contact: AccessOAP toll-free 1-833-425-2445;** coordination happens through the AccessOAP family portal account.
**So: care coordinators are AccessOAP staff with local knowledge, NOT a subcontracted York lead agency.** Correct answer to "which agency holds the OAP care coordination contract for York families" = **none; it is provincial.**

### 7b. OAP REGIONAL INTAKE — and here CTN *is* the lead. **A genuine find.**
**CTN of Simcoe York holds the centralized OAP intake for the York Simcoe Autism Network.** Registration for Entry to School runs through **`OAPintake@ctnsy.ca` or 1-866-377-0286 ext. 200** (ysanetwork.ca, QUOTED). This is distinct from AccessOAP: **AccessOAP registers you in the OAP province-wide; CTN registers you into York/Simcoe's delivered services.** Two intakes, two numbers — a classic caregiver trap.

### 7c. Caregiver-Mediated Early Years (CMEY) — SETTLED
Delivered through the **York Simcoe Autism Network (YSAN)** — *"a group of organizations providing autism services within York Region and Simcoe County that are committed to working together…"* (already carried as `loc_ysan`; the CMEY delivery role is new detail). *"The Regional Municipality of York (York Region) is pleased to be part of the YSAN partnership."*

Eligibility (QUOTED, york.ca):
> "Children who have a diagnosis of autism, have registered with the OAP and are ages 12 to 48 months (four years) at the start of intervention may be eligible for the CMEY program. To access CMEY services, families must be invited by the Ministry of Children, Community and Social Services to participate. To receive an invitation, children must be registered with OAP."

Cost/duration (QUOTED): *"Programs are free of charge and available for up to six months per child."*
Skill domains (QUOTED): *"Social interaction / Play / Communication / Emotional development / Adaptive development and self-help skills"*; *"play-based, child-led and developmentally appropriate."*
Access: contact YSAN by email (masked as "@email" on the live page) or **phone 1-800-283-3377** — which is **Kinark Child and Family Services'** number per ysanetwork.ca, so CMEY registration lands at Kinark.

### 7d. Social ABCs — **the Region itself is an OAP delivery agency. A real find.**
QUOTED (york.ca):
> "York Region Infant and Child Development Services (ICDS) is proud to continue to support the delivery of Social ABCs (one of the CMEY programs offered by the OAP). **York Region is now delivering Social ABCs across all nine municipalities.**"
Population (QUOTED): *"an evidence-based, parent-led, early intervention program designed for toddlers between the ages of 12 months and 42 months, who are displaying social and/or communication challenges."*
**This is one of very few Ontario municipalities acting as an OAP CMEY delivery agency**, and it is the one early-intervention service explicitly confirmed to run in **all nine** municipalities.

### 7e. Entry to School (ETS) — SETTLED
Eligibility (QUOTED, ysanetwork.ca): children with ASD ages **3–6** who are *"registered in the Ontario Autism Program"* and have *"received an invitation from the Ministry"*, enrolling in a **York Region or Simcoe County** school.
Cost (QUOTED): *"available at no cost to families."*
Register: **1-866-377-0286 ext. 200** or **OAPintake@ctnsy.ca**, or the online form. Information sessions run in **January and July**.
**Six YSAN partners deliver ETS.** The list read off ysanetwork.ca: Community Living Huntsville, Community Services North York, Empower Simcoe, **Kerry's Place**, **Kinark Child and Family Services**, **Mackenzie Health**. The York-relevant deliverers are **Kerry's Place (already carried as `loc_kerrys_place`), Kinark, and Mackenzie Health**; the others are Simcoe/Muskoka-side. **MEDIUM confidence on the exact six-name list** — a WebSearch synthesis gave a partly different set (Foundational Family Services / Kerry's Place / Kinark), so the roster should be re-read off ysanetwork.ca before shipping names.

### 7f. Other YSAN-funded OAP services (QUOTED, ysanetwork.ca)
- **Foundational Family Services (FFS)** — *"provide a wide range of supports for families of children and youth with Autism Spectrum Disorder"*
- **OAP Core Clinical Services** — *"applied behaviour analysis, speech-language pathology, occupational therapy and mental health services"*
- **Urgent Response Services (URS)** — *"children and youth registered in the Ontario Autism Program who meet a defined criteria"* (also listed on CTN's own Programs & Services nav)

### 7g. Autism DIAGNOSIS — CTN is the Central Region lead
QUOTED (ctnsy.ca): CTN is the lead for the **Ontario Autism Diagnostic Hub in the Central Region**; *"CTN, ErinoakKids and KidsAbility provide autism diagnostic services for kids and youth."* Serves those *"up to their 18th birthday who have concerns about autism and live in the local region."* **Physician referral required.** Toll free 1-866-377-0286. CTN also runs monthly *"After an Autism Diagnosis"* webinars for Simcoe County and York Region families.

**URLs + load status (Block 7):**
| URL | Status |
|---|---|
| https://ysanetwork.ca/entry-to-school/ | **LOADED-OK** |
| https://ysanetwork.ca/services/ | **LOADED-OK** |
| https://www.ontario.ca/page/ontario-autism-program | **LOADED-OK** |
| https://www.accessoap.ca/care-coordination | **BLOCKED — TLS error** ("unable to verify the first certificate") on direct WebFetch |
| https://r.jina.ai/https://www.accessoap.ca/care-coordination | **404** (proxy loaded; the path does not exist) |
| https://r.jina.ai/https://www.accessoap.ca/families/ | **LOADED-OK** via the jina proxy |
| https://www.ctnsy.ca/Program-Services/Autism-Services.aspx | **LOADED-OK** |
| https://www.york.ca/support/childrens-services/children-special-needs | **LOADED-OK** |

**Currency evidence:** AccessOAP page references its April 2022 launch and current portal model; york.ca carries the live CMEY/Social ABCs text; ysanetwork.ca lists current Jan/July ETS intake cycles.

**Confidence: HIGH** on 7a (absence), 7b, 7c, 7d, 7g. **MEDIUM** on 7e's exact six-partner roster.

---

## BLOCK 8 — EarlyON specialized/adapted streams + special needs resourcing in licensed child care

### 8a. York's equivalent of Toronto's "Every Child Belongs" = **R.I.S.E.**, and it is delivered **IN-HOUSE by York Region, not contracted to agencies.** This is a structural difference from Toronto and the headline of this block.

**Official name:** **Resources for Inclusion Support in Early Learning Settings (R.I.S.E.)** — the wraparound brand; **Inclusion Support Services (ISS)** is the referral door into it.

**Lead agency:** The Regional Municipality of York — Community and Health Services, Early Intervention Services. **No named delivery agencies** — unlike Toronto, York does not subcontract this.

**What R.I.S.E. covers (QUOTED, york.ca Early Years registry):**
> "Resources for Inclusion Support in Early Learning Settings (R.I.S.E.) includes a series of wraparound supports available to early learning and child care programs to support the inclusion of all children with varying abilities. R.I.S.E. includes training and other supports, such as coaching, to build the confidence of early learning and child care professionals as they support inclusive classrooms.
> R.I.S.E. encompasses all services and supports available from York Region Children's Services, including:
> Capacity Building Support Identification Tool (CBSIT) / Development of a classroom plan / Classroom consultations / Positive Early Childhood Education Program (PECE) coaching / Classroom resources / Capacity building workshops / Community resources and referrals to community providers of services and supports, such as Children's Mental Health agencies / Other funded classroom supports such as, PECE online module codes, funded training and **funding for classroom assistants**"
> "R.I.S.E. services and supports can be accessed by making referrals to Inclusion Support Services."

**ISS eligibility prose (QUOTED, york.ca):**
> "The Inclusion Support Services program supports early learning and child care programs who care for children with special needs from birth to age 13 in licensed child care, home care and after-school programs in York Region"

**Funder (QUOTED):** *"The program is funded by the Ontario Ministry of Education."* (Contrast with ICDS = primarily York Region + MCCSS. Different ministries, same branch.)

**Ages:** birth to 13. **Cost:** no cost (covered by *"All early intervention services are provided at no cost"*).

**How to refer — the referral is made by the CHILD CARE PROGRAM, not the family (QUOTED):**
> "All licensed Early Learning and Child Care (ELCC) programs can refer for support from Inclusion Support Services by submitting the below Consultation Request Form. If the request is for a child-specific consultation, programs will need to obtain parent/caregiver consent before submitting the request."
> "Families requiring support may call the KIDS Line at 1-888-703-KIDS (5437) for assistance."

**Settings covered (QUOTED):** *"Licensed early learning and child care programs / Licensed home child care settings / Licensed after-school programs located in York Region"*.

**Services (QUOTED, registry):** *"A Routines-Based Model of Intervention / Child development screening / Development of Individual Program Plans for children / Collaborative consultation visits… / Coaching educators… / Adaptation of the classroom environment to include all children within the program / Service coordination activities for families (such as referrals to community agencies) / Transition to school support / Providing professional development and capacity building opportunities…"*

**Dated currency evidence (QUOTED):** *"Beginning early 2025, Inclusion Support Services (ISS) is enhancing our existing Consultation Request Form! The form will allow online referrals from all licensed early learning and child care programs supporting children with special needs, from birth to age 13."*

**Attached: PECE — Positive Early Childhood Education Program.** An ISS-delivered educator training program built on Triple P strategies. Gate (QUOTED): *"Early learning and child care programs must already be enrolled with Inclusion Support Services to participate in the PECE Program."* Registry lists co-providers: **York Region EIS – Inclusion Support Services (Developmental)** and **Kinark Child and Family Services**.

**Also, a separate door: Child Care Consultation** (QUOTED, registry): *"a general consultation to support the needs of educators… To make a referral, child care supervisors must call central intake and advise the call is regarding child care consultation."* Providers: **Kinark Child and Family Services** and **York Hills Centre for Children, Youth and Families**. This is the child-MENTAL-HEALTH-side equivalent of ISS, and it is contracted out — unlike ISS.

### 8b. EarlyON in York — specialized/adapted streams: **NO separate branded stream. See A5.**
**Operators (from york.ca):** Early Intervention Services / Early Intervention & Support Services (EISS), **York Child Development & Family Services Inc. (YCD)**, Family Day Care Inc., Centre Franco-Ontarien, **YMCA GTA**. **10 centres and over 60 mobile sites**, in **all nine municipalities**, per a **January 28, 2026** York Region news item.
Framing (QUOTED): *"Free, inclusive and welcoming programs"*; programs are *"designed to cater to the diverse needs of children and families."* Ages birth to 6.

**Centre phone numbers (from york.ca):** Aurora 1-866-404-2077 ext. 217 · Keswick 905-476-3834 · King 905-859-9941 · Markham 905-479-0002 · Markham East 905-471-1620 · Newmarket 905-853-0754 · Richmond Hill 905-948-9627 · Thornhill 905-709-6159 · Woodbridge 1-866-404-2077 ext. 215 · Stouffville (289) 612-1777. (Emails are masked as "@email" by york.ca.)

**The real inclusion mechanism at EarlyON is ICDS reaching INTO it, not a separate stream.** York Region's ICDS page names EarlyON as a delivery setting (QUOTED): services can be provided in *"Local community settings (such as libraries, **EarlyON child and family programs**, recreation centres, parks)"*. So an ICDS Early Interventionist runs groups inside EarlyON sites. Register via **york.ca/EarlyON** and the Children's Services Portal.

**York Child Development & Family Services Inc. (YCD)** — 17310 Yonge Street, Unit 6, Newmarket, ON L3Y 7R8; 905-830-1888; rleonard@yorkchild.ca; yorkchild.ca and earlyonyorkchild.ca. Runs licensed child care, EarlyON, and CAPC (for *"teen parents, newly immigrated parents and parents who are socially isolated"*). **Not disability-specific** — per the project's disability-relevance inclusion rule this is **routing knowledge, not a row.**

**URLs + load status (Block 8):**
| URL | Status |
|---|---|
| https://www.york.ca/support/childrens-services/children-special-needs | **LOADED-OK** |
| https://www.york.ca/support/childrens-services/early-years-support-services-registry (pages 0–5) | **LOADED-OK** — all 51 entries read |
| https://www.york.ca/support/childrens-services/earlyon-child-and-family-centres | **LOADED-OK** |
| https://www.york.ca/newsroom/news/play-learn-connect-earlyon-child-and-family-programs-york-region | **LOADED-OK** — dated **2026-01-28**; contains NO special-needs content |
| https://yorkchild.ca/ | **LOADED-OK** |
| https://earlyonyorkchild.ca/about/ | surfaced in search; not fetched |

**Confidence: HIGH** on R.I.S.E./ISS. **HIGH** on the EarlyON absence (method in A5).

---

## WHERE CTN (already carried) IS THE NAMED LEAD — the valuable cross-facts
1. **SmartStart Hub for Simcoe + York** — CTN is the designated Hub (Block 1).
2. **OAP centralized regional intake for YSAN** — `OAPintake@ctnsy.ca`, 1-866-377-0286 ext. 200 (Block 7b).
3. **Ontario Autism Diagnostic Hub, Central Region lead** — with ErinoakKids and KidsAbility (Block 7g).
4. **CTN Therapy Services** — CTN **funds** the birth-to-school-entry OT/PT stream that York Region EIS staff deliver. York's own page: therapy services *"are funded by York Region and by the Children's Treatment Network (CTN)."* CTN is the funder-of-record for OT/PT not tied to ICDS/ISS enrolment.
5. **Paediatric audiology at CTN's Richmond Hill site** for *"children with multiple special needs"*.
6. **Diagnostic and Medical Consultation Service** — *"diagnostic assessments for children a query of Autism Spectrum Disorder and medical follow up and consultation for children with cerebral palsy or complex developmental, medical and/or physical needs."*
7. **Feeding Assessment and Consultation Service (FACS)**, **AAC**, **School-Based Rehabilitation Services**, **Equipment Loan Program**, **Psychological Services**, **Urgent Response Service**, **Community and Family Participation Program** — all on CTN's Programs & Services nav.
8. **Brief Resource Service (BRS)** — QUOTED (registry): *"can identify an initial action plan and help CTN families who are waiting for service coordination, or are preparing for a transition. BRS may be used to assist children or youth with special needs and their families access funding, camps, respite and other services."* A waitlist-bridging service — high caregiver value, easy to miss.
9. **NOT CTN:** ICDS, YRPSLP, BLV, IHP, HBHC, ISS/R.I.S.E. **Do not assume the CTC holds these in York.**

---

## VERIFIED ABSENCES
*(each with the method named — a fetch-only miss is NOT recorded here)*

**A1. There is no ontario.ca page listing SmartStart Hubs by area.**
*Method:* two WebSearch passes scoped to the province's own hub guidelines; direct probes of two plausible ontario.ca slugs (`/page/smartstart-hubs`, `/page/find-services-your-child`), **both 404**; and reading the guidelines document set itself (Parts 3, 4, 8), which describes the model but names no agencies. The province's own routing is via the Children's Treatment Centre finder at `/page/childrens-rehabilitation-services#section-4`, plus Surrey Place for Toronto.
*Consequence:* **derive the hub from the CTC, not from a provincial index.** For York → CTN.

**A2. York has NO SmartStart/EIS in-person office in 4 of its 9 municipalities.**
*Method:* read the complete office list York Region publishes itself (6 offices across Georgina, Markham, Newmarket, Richmond Hill ×2, Vaughan), then **independently cross-checked against the Oak Valley Health store-locator dataset** — which returned the same 6 addresses (Keswick = the Georgina office). Two independent sources, same answer.
**Aurora, King, East Gwillimbury and Whitchurch-Stouffville have no office.** The published model reaches them by in-home visits, video conference, and *"local community settings (such as libraries, EarlyON child and family programs, recreation centres, parks)."* Whitchurch-Stouffville does host an infant-hearing screening clinic at its public library. **This is a real coverage fact, not a data gap** — and it is exactly the kind of thing a caregiver in King or Aurora needs told up front.

**A3. CTN publishes no drop-in SmartStart locations.**
*Method:* read ctnsy.ca's SmartStart Hub page in full and the site's Programs & Services index. The Hub's published access route is exclusively phone (1-866-377-0286) plus an online referral form. There is no drop-in schedule to find, so the brief's "drop-in/in-person locations" ask has no CTN-side answer.

**A4. There is NO York-specific OAP care coordination lead agency.**
*Method:* read ontario.ca's OAP page and AccessOAP's own families page (via the jina proxy after a TLS failure on the direct fetch). Both describe care coordination as an **AccessOAP** function — *"the Ontario Autism Program's Independent Intake Organization that supports everyone registered in the Ontario Autism Program"* — with coordinators who are AccessOAP staff holding local knowledge, reached through the AccessOAP portal / 1-833-425-2445. No regional lead-agency structure is described anywhere, and ysanetwork.ca — which does enumerate York/Simcoe's OAP delivery roles — lists FFS, Core Clinical, ETS, CMEY and URS but **no care coordination**. Three sources, consistent.
*The nearest thing to a York "OAP lead" is CTN's centralized regional INTAKE (A distinct thing — Block 7b).*

**A5. York has no separately branded specialized/adapted EarlyON stream.**
*Method:* read york.ca's EarlyON page (all 10 centres, 5 operators, contact table), the January 28 2026 York Region EarlyON news item (**contains no special-needs content at all**), all 51 entries of York Region's own Early Years Support Services Registry across 6 pages — which is precisely the professional-facing index that would list such a stream if it existed — and york.ca's children-with-special-needs page. **The registry's EarlyON entry describes only general drop-in programming.** Inclusion for children with developmental differences in York is delivered by (i) **ICDS Early Interventionists running groups inside EarlyON sites**, and (ii) **R.I.S.E./ISS in licensed child care**. Four sources including the definitive index; the absence is real, and the mechanism that fills the gap is named.

---

## OPEN LEADS — NOT settled, flagged honestly (do not report as finds)
- **Deaf/hard-of-hearing children's services in York beyond the IHP age gate.** I did not run a dedicated search. The IHP routes 6+ year-olds to community audiologists; CTN Richmond Hill does audiology for children with multiple special needs. No Bob Rumball / VOICE / Canadian Hearing Services York presence confirmed or refuted.
- **`EISintake@york.ca`** — plausible and widely cited, but york.ca masks all emails as "@email"; I never read it off a rendered page. Verify before shipping.
- **The exact six ETS delivery partners** — ysanetwork.ca and a WebSearch synthesis disagree. Re-read the page.
- **Cost prose for BLV and IHP** — not quoted anywhere reachable; inferred from sibling programs and MCCSS funding.

## HANDOFF LEADS FOR OTHER FINDERS (outside my assignment, surfaced from York's own registry — high value, none appear in the York inventory)
- **York Hills Centre for Children, Youth and Families** — child mental health lead; delivers Child Care Consultation, Watch Wait and Wonder, counselling, and 0–7 specialized mental health services.
- **York Support Services Network — Children's Case Coordination** (QUOTED): *"children and youth (between birth and 19 years of age) and families who live in York Region… The child or youth has complex social, emotional, developmental and/or physical service needs."* YSSN is carried for Passport and crisis, **not** for children's case coordination.
- **Mackenzie Health — Centre for Behaviour Health Science** (QUOTED): *"individuals living in York Region or Simcoe County who have a developmental disability with a significant cognitive delay, autism or are living with the effects of an acquired brain injury."* Serves children **and adults**. Not carried.
- **Learning Disabilities Association of York Region** — not carried.
- **Cedar Centre** (Child, Youth and Family trauma therapy, ages 3–18), **Family Services York Region**, **Jewish Child and Family Services**, **Counselling Services for York Region** — not carried.
- **Kinark Child and Family Services** — appears as a York delivery agency for OAP CMEY/ETS, PECE, Child Care Consultation, Bounce Back & Thrive. 1-800-283-3377. **Not in the York inventory** despite being one of the busiest doors in the region.
- **Jennifer Ashley Children's Charity (JACC)** — funds *"physical disability / severe medical issue… / mental health disorders"*. Check against the existing provincial funder register before treating as new.
- **⚠ STALE NAMING ON A LIVE GOVERNMENT PAGE:** York Region's Early Years registry still lists **"LHIN Home and Community Care"** and **"The Central Local Health Integration Network (LHIN)"** as the provider of paediatric nursing. **LHIN → HCCSS → Ontario Health atHome.** The service is live; the label is two renames out of date. Cite Ontario Health atHome (Central).

---

## HUNT RECORD

### WebSearch — 6 calls (budget was ≤45). Every string carried "Ontario".
1. `SmartStart Hub York Region Ontario lead agency` → **HIT** (ctnsy.ca)
2. `ontario.ca SmartStart Hubs list by area Ontario` → **PARTIAL** — established no provincial index exists; pointed to the CTC finder
3. `"Infant and Child Development" program York Region Ontario referral` → **HIT** (york.ca, familyinfo.ca, childdevelopmentprograms.ca)
4. `York Region Ontario Preschool Speech and Language Program lead agency` → **HIT on URLs, MISS on the answer** — the engine explicitly said the lead agency was "not clearly stated"; Oak Valley Health came only from reading the pages
5. `Ontario Autism Program "entry to school" delivery agencies York Region Ontario` → **HIT** (ysanetwork.ca)
6. `York Region Ontario EarlyON inclusion support developmental screening special needs playgroup` → **HIT** (surfaced the Early Years Support Services Registry — the highest-yield artifact in this sweep)

### Fetches — every URL with load status
| URL | Status |
|---|---|
| https://www.ontario.ca/page/smartstart-hubs | **404** |
| https://www.ontario.ca/page/find-services-your-child | **404** |
| https://www.ontario.ca/document/smartstart-hubs-guidelines/part-4-who-do-smartstart-hubs-serve | LOADED-OK |
| https://www.ctnsy.ca/smartstarthub.aspx | LOADED-OK |
| https://www.ctnsy.ca/ | LOADED-OK |
| https://www.ctnsy.ca/contactus.aspx | **404** (slug guess) |
| https://www.ctnsy.ca/Program-Services/Autism-Services.aspx | LOADED-OK |
| https://www.york.ca/support/childrens-services/children-special-needs | LOADED-OK (WebFetch + curl 200) |
| https://www.york.ca/health/parenting/child-growth-and-development | LOADED-OK |
| https://www.york.ca/support/childrens-services/earlyon-child-and-family-centres | LOADED-OK |
| https://www.york.ca/support/childrens-services/early-years-support-services-registry | LOADED-OK |
| …`?page=1` / `?page=2` / `?page=3` / `?page=4` / `?page=5` | LOADED-OK ×5 — all 51 entries read |
| https://www.york.ca/newsroom/news/play-learn-connect-earlyon-child-and-family-programs-york-region | LOADED-OK (dated 2026-01-28; empty on special needs) |
| https://www.childdevelopmentprograms.ca/ | LOADED-OK |
| https://www.childdevelopmentprograms.ca/speech-and-language/ | LOADED-OK |
| https://www.childdevelopmentprograms.ca/speech-and-language/eligibility-criteria-referrals/ | LOADED-OK |
| https://www.childdevelopmentprograms.ca/hearing/eligibility-criteria-and-referrals/ | LOADED-OK |
| https://www.childdevelopmentprograms.ca/vision/eligibility-criteria-and-referrals/ | LOADED-OK |
| https://www.childdevelopmentprograms.ca/contact/ | LOADED-OK |
| https://www.childdevelopmentprograms.ca/contact/about-us/ | LOADED-OK |
| https://www.childdevelopmentprograms.ca/contact/locations/ | LOADED-OK, **JS-ONLY** |
| https://www.childdevelopmentprograms.ca/contact/locations/management-administration/ | LOADED-OK, **JS-ONLY** |
| https://www.childdevelopmentprograms.ca/contact/locations/preschool-speech-language/ | LOADED-OK, **JS-ONLY** |
| https://www.childdevelopmentprograms.ca/sitemap_index.xml | LOADED-OK |
| https://www.childdevelopmentprograms.ca/page-sitemap.xml | LOADED-OK (47 URLs, lastmod 2026-03-06) |
| https://www.childdevelopmentprograms.ca/wp-json/wpsl/v1/stores | **404** |
| https://www.childdevelopmentprograms.ca/wp-admin/admin-ajax.php?action=store_search&lat=44.05&lng=-79.46&max_results=200&search_radius=500&autoload=1 | **LOADED-OK — 25 sites** |
| https://www.oakvalleyhealth.ca/clinics-departments/childbirth-children/childrens-health/childrens-health-additional-services/child-development-program/ | LOADED-OK |
| https://ysanetwork.ca/entry-to-school/ | LOADED-OK |
| https://ysanetwork.ca/services/ | LOADED-OK |
| https://www.ontario.ca/page/ontario-autism-program | LOADED-OK |
| https://www.accessoap.ca/care-coordination | **TLS FAILURE** — "unable to verify the first certificate" |
| https://r.jina.ai/https://www.accessoap.ca/care-coordination | **404** (proxy worked; path doesn't exist) |
| https://r.jina.ai/https://www.accessoap.ca/families/ | LOADED-OK |
| https://yorkchild.ca/ | LOADED-OK |

### TOOL-CALL COUNT: **53**
(6 WebSearch · 30 WebFetch · 13 Bash · 3 Write · 1 ToolSearch · 1 Read of a backgrounded job's output)

---

## TECHNIQUE WORTH REUSING ACROSS THE SWEEP
**When a WordPress site's "locations" page is a JS map with no addresses in the served HTML**, grep the raw HTML for `wp-store-locator`, then call:
```
/wp-admin/admin-ajax.php?action=store_search&lat=<lat>&lng=<lng>&max_results=200&search_radius=500&autoload=1
```
One call returned **every address, phone, fax, and named staff lead** behind childdevelopmentprograms.ca's map — 25 sites including the head office and all six York service points. It turned three JS-only dead ends into the richest single source in this report.

**Second technique:** York Region's **Early Years Support Services Registry** (`?page=0..5`) is a professional-facing index of 51 services with providers named. For any Ontario region, look for the equivalent professional referral registry before running more searches — it corroborates catchments in the *region's own words*, which clears evidence-bar test 1 (verifiable on a source that is not itself) for a dozen programs at once.

**Third:** WebFetch's summarising model silently drops list content. For any page where you need verbatim prose or complete enumerations, **curl the raw HTML and strip tags yourself.** york.ca's special-needs page returned a ~15-field summary via WebFetch and ~10,000 words of quotable prose via curl.
