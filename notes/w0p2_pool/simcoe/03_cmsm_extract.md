# FINDER 03 — CMSM MODALITY (simcoe.ca) — STRUCTURED EXTRACT
County of Simcoe · W0 Part 2 · 2026-08-19
One record per candidate. Quoted eligibility prose is present for every SHIP.

---

### 1. Housing Retention Fund (HRF) — County of Simcoe
KIND: program
CATCHMENT: "eligible residents of Simcoe County, including recipients of social assistance and low-income families who may be homeless or at risk of homelessness" · "Must be a current resident of Simcoe County."
DISABILITY_HOOK: "This program may be available to recipients of social assistance, as well as individuals and families with low-income (non-social application)." AND the ODSP-only stream: "First Month's Rent (FMR) – issued only to ODSP recipients receiving basic needs." Cross-confirmed: "Individuals in receipt of Ontario Works, Ontario Disability Support (ODSP), or Individuals or families that are low-income and not in receipt of Social Assistance can apply over the phone"
AGES: not age-gated on the page; OW general rule is 18+ (16/17 in special circumstances)
COST: free to apply. Benefit: "Singles or couples may be eligible for up to $1,500 within a 24-month period" · "Families may be eligible for up to $3,500 within a 24-month period". Covers First Month's Rent (ODSP only), Last Month's Rent, rental or mortgage arrears, utility arrears, moving and/or storage costs. "Funds are issued directly to third parties (e.g., landlord, moving company)."
ROUTE: "Call 705-722-3132 ext. 1833 to complete an application over the phone." Caseworker calls back to determine eligibility. Third party may apply with consent. Prerequisites: utility arrears require a disconnection notice in the applicant's name AND a submitted LEAP application; rental arrears require an N4 notice. "Utilities/rental arrears assistance is only issued once per address." "HRF does not reimburse expenses already paid."
URLS: https://simcoe.ca/residents/housing/housing-retention-program/ — LOADED-OK · https://simcoe.ca/residents/ontario-works/programs/ — LOADED-OK · https://simcoe.ca/residents/housing/affordable-housing-programs/ — LOADED-OK
CONTACT: 705-722-3132 ext. 1833 (from the Housing Retention Program page and the OW Other Programs page)
CURRENCY_EVIDENCE: named as a live program on three current County pages; the LEAP-application prerequisite and the N4/disconnection-notice rules are operational detail only a running program publishes; listed in the current A-Z index as "Housing Retention Fund"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills the OPEN `housing_stability_fund` cell — the finder's primary target. Explicit ODSP-only benefit stream (First Month's Rent), published dollar caps, a phone-only intake with an extension, and two hard documentary prerequisites a caregiver would otherwise fail. Highest-value find of this modality.
SOURCE_SECTION: A / B

---

### 2. Domiciliary Care Assistance — County of Simcoe
KIND: program
CATCHMENT: "Contracted domiciliary care providers are located throughout Simcoe County." · County funds beds "within the County"
DISABILITY_HOOK: "Domiciliary Care Facilities are privately owned residential facilities that provide shelter, food and supervision to vulnerable seniors and persons with special needs. The County of Simcoe funds beds in approved Domiciliary Care facilities within the County in order to cover the costs of shelter and personal needs for low-income individuals who cannot live on their own but do not qualify for long term care."
AGES: not stated; explicitly NOT seniors-only ("vulnerable seniors AND persons with special needs")
COST: County funds "the costs of shelter and personal needs" for low-income individuals. **Per-diem rate NOT published on any County public page** — see hunt record.
ROUTE: via Ontario Works, 705-722-3132. An independent source (211 Ontario) states subsidy approval runs through the County even where a resident tours a facility directly.
URLS: https://simcoe.ca/residents/ontario-works/programs/ — LOADED-OK · https://simcoe.ca/simcoe-county-coordinated-access/ — LOADED-OK (lists "Domiciliary Care" as a Dedicated Resource for "Barrie and Area") · https://simcoecounty.cioc.ca/record/MID0210 — LOADED-OK but RECORD RESTRICTED (see record 34)
CONTACT: County of Simcoe Ontario Works 705-722-3132
CURRENCY_EVIDENCE: listed as a live "Dedicated Resource" under Barrie and Area on the current Simcoe County Coordinated Access page; carried on the current OW Other Programs page
FINDER_CONFIDENCE: high (existence, scope, in-population match) / low (dollar figures)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills the `residential_care_subsidy` cell. Toronto's comparator is Habitat Services. The population — adults who cannot live independently but do not qualify for LTC — is the ODSP developmental-disability and mental-health population, and this is the only County-funded housing-with-supervision route for them. Ship without the per diem; flag the rate for a phone call.
SOURCE_SECTION: I

---

### 3. Extended Health Benefits (on leaving Ontario Works) — County of Simcoe
KIND: program
CATCHMENT: County of Simcoe OW service area (16 member municipalities plus Barrie and Orillia)
DISABILITY_HOOK: "People who have high prescription drug or other health-related costs and who are no longer eligible for assistance due to the amount of their income may be eligible to receive Extended Health Benefits. People are required to continue to meet the prescribed asset limits to be eligible and must have been in receipt of Ontario Works assistance in the month immediately before the month in which they became ineligible." Benefits include "consumer contribution for an assistive device and eligibility assessment under the Assistive Devices Program (ADP)" and "batteries and necessary repairs for mobility devices"
AGES: OW general rule, 18+ (16/17 special circumstances)
COST: free. Covers: prescription drug coverage · vision care for dependent children · diabetic supplies, surgical supplies and dressings · "medical transportation costs over $15 per month per benefit unit" · ADP consumer contribution and eligibility assessment · batteries and necessary repairs for mobility devices · routine eye examinations once in every 24-month period
ROUTE: through the OW caseworker on exit from assistance. "People with high prescription drug costs will be advised to apply to the Trillium Drug Benefit Program."
URLS: https://simcoe.ca/residents/ontario-works/benefits/ — LOADED-OK
CONTACT: 705-722-3132 (any OW office)
CURRENCY_EVIDENCE: published on the current OW Benefits page alongside the current 2026 rate table
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A genuine unmodelled benefit with two hard disability-equipment items. **The ADP consumer-contribution coverage is a real program_interaction we do not carry**: ADP requires a 25% consumer contribution and this benefit pays it for people who just left OW. The mobility-device battery/repair coverage is similarly concrete. The "must have been on OW in the month immediately before" rule is the operational trap.
SOURCE_SECTION: A4

---

### 4. Child Care Fee Subsidy — special-needs eligibility route — County of Simcoe
KIND: program
CATCHMENT: "Financial assistance for child care fees is available to eligible families within Simcoe County." · "County of Simcoe residents"
DISABILITY_HOOK: "In order to apply, Parents/Guardians must be: working · attending school · fulfilling a participation agreement with Ontario Works or **in need of developmental programming for a child with special needs** · in receipt of Ontario Works Temporary Care Assistance · Children's Aid Society Referrals"
AGES: 0 to school-age (child care ages)
COST: subsidy of licensed child care fees. "Eligibility for Child Care Fee Subsidy is determined by a standard assessment based on income only." A Child Care Subsidy Estimator is published (requires Line 236 of the federal Notice of Assessment).
ROUTE: OLAF (On Line Application for Fee Subsidy), or "to schedule a Child Care Fee Subsidy interview please call: 705-722-3132 or 905-729-4514 and press 2." Applicants must have "their childcare arrangement in place prior to scheduling an appointment". A dedicated form exists: "Recognized Need for Child Care Fee Subsidy – Early Intervention". Also: Medical Professional, SMFC, and Dnaagdawenmag Biinoojiiyag variants. A Child Care Fee Subsidy Appeal Form is published.
URLS: https://simcoe.ca/childcare/ — LOADED-OK · https://simcoe.ca/residents/children-services/ — LOADED-OK
CONTACT: Sharon Barnes, Program Supervisor, 705-722-3132 ext. 1144, sharon.barnes@simcoe.ca · general 705-722-3132 or 905-729-4514 press 2
CURRENCY_EVIDENCE: "Early Learning and Child Care Service System Plan 2025 – 2029" and "County of Simcoe Cost Based Funding Guidelines (June-2026)" published on the same page; a current waitlist notice ("Fee Subsidy Waitlist Opening Soon … a limited number of fee subsidy applications")
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **The "in need of developmental programming for a child with special needs" clause is a disability-based route into fee subsidy that bypasses the work/school test entirely** — a parent who has left work to care for a disabled child still qualifies. There is even a dedicated "Recognized Need … Early Intervention" form. This is exactly the kind of eligibility door that a title-level read misses. Note the current waitlist state.
SOURCE_SECTION: (child care)

---

### 5. Special Needs Resourcing Collaborative (SNRC) — County of Simcoe
KIND: program
CATCHMENT: "in partnership with ELCC programs across Simcoe County"
DISABILITY_HOOK: "Together, in partnership with ELCC programs across Simcoe County, the Special Needs Resourcing Collaborative (SNRC) foster inclusive environments, promote safe participation and ensure equitable access to programming for all children. … SNRC strives to empower children of all abilities to thrive in their learning environments. SNRC Consists of Resource Consultants, Speech & Language Therapists, and Occupational Therapists."
AGES: 0 to school entry (licensed early learning and child care)
COST: not stated; Early Intervention services are stated elsewhere to be free — "Services are free and funded through the County of Simcoe, Ministry of Education, Children's Treatment Network…"
ROUTE: through the child's licensed ELCC program; the County contracts CLH Developmental Support Services to deliver "Simcoe County Resource Consultation Services" (1-888-399-8394)
URLS: https://simcoe.ca/childcare/ — LOADED-OK · https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK · https://simcoe.ca/residents/children-services/early-intervention/services/ — LOADED-OK
CONTACT: CLH Developmental Support Services 1-888-399-8394 (named as the Resource Consultation provider)
CURRENCY_EVIDENCE: on the current Children's Services hub alongside the 2025–2029 service system plan and June-2026 funding guidelines
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: This is the answer to the brief's question "who the County contracts to deliver resource consultation" — **CLH, under the SNRC banner.** The special-needs resourcing / inclusion-support directive made concrete and local.
SOURCE_SECTION: (child care)

---

### 6. Adult Day Program — County of Simcoe (Georgian Village Penetanguishene + Elmvale)
KIND: program
CATCHMENT: County of Simcoe; two sites, Penetanguishene and Elmvale (Springwater Township)
DISABILITY_HOOK: Eligibility list, verbatim: "Live at home and are having difficulty with daily living activities · Would benefit from a small group, social, recreational and supportive atmosphere · **Have a cognitive disability and are able to cope within a more generic programs** · **Require services related to physical disability, chronic illness or condition, diminished functional and/or physical impairment, communication disability and social isolation** · **18 years of age or older** · Have a valid health card · Do not pose a risk to self or others". Also: "Adult day programs offer supervised programming in a community setting for adults, including those with Dementia and physical disabilities."
AGES: **"18 years of age or older"** — explicitly NOT seniors-only, despite living under a `/residents/seniors/` URL
COST: "**$26.50 + HST per person, per day**" including lunch and an afternoon snack. Bathing/shower service available "on a fee for service basis". Missed-day rule: "required to notify the program 48 hours in advance or will be charged 1/2 program attendance fee for the missed day. No Shows will incur full program costs."
ROUTE: "**Ontario Health at Home manages the wait list and referral process for Adult Day Programs.**" 310-2222 (no area code) / toll-free 1-888-721-2222. Transportation is the attendee's responsibility.
URLS: https://simcoe.ca/residents/seniors/adult-day-programs/ — LOADED-OK · https://simcoe.ca/residents/seniors/ — LOADED-OK
CONTACT: Georgian Village, 101 Thompsons Road, Penetanguishene L9M 0V3, (705) 549-6277 (Mon–Fri 9am–4pm) · 17 Allenwood Drive, Elmvale L0L 1P0, (705) 322-4786 (Mon–Thu 9am–3pm). Referral/waitlist: Ontario Health atHome 310-2222 / 1-888-721-2222.
CURRENCY_EVIDENCE: current per-day fee published ($26.50 + HST); live activity calendars linked per site; current operating hours per site
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **The brief's "read the seniors pages for the 18–64 disability route" hypothesis paid off exactly.** A County-operated, 18+, explicitly cognitive-and-physical-disability day program with a published daily rate, sitting under a seniors URL where a disability search would never look. It is simultaneously a `respite_provider` (the page's stated goal is "daytime respite, support and education for families and caregivers") and an `adapted_inclusive_recreation` entry. Also captures the Ontario Health atHome referral gate.
SOURCE_SECTION: (seniors)

---

### 7. Property Tax Deferral Program — City of Barrie
KIND: program
CATCHMENT: City of Barrie (single-tier; in the County's social-services catchment but levies its own property tax)
DISABILITY_HOOK: "The Property Tax Deferral Program is available to any property owner aged 65 or older **and/or any individual who is currently receiving benefits under the Ontario Disability Support Program**. All property taxes must be paid up to date in order to apply for the program."
AGES: 65+ OR any age if receiving ODSP — **the ODSP route is not age-gated**, so it is squarely in our 0–65 population
COST: free to apply. Value: "Eligible property owners will have their property taxes 'frozen' at their base year amount (the year prior to the application.) … The tax deferrals are **interest free**, however, the total deferral amount must be **re-paid in full when the property is sold**."
ROUTE: "A new application must be completed each year by **August 31** to confirm continued eligibility in the program." Apply via Service Barrie Online (Property Tax Rebates, Deferrals & Adjustments).
URLS: https://www.barrie.ca/services-payments/permits-licences-applications/property-tax-deferral-application — LOADED-OK · https://www.barrie.ca/services-payments/property-taxes — in sitemap, not individually loaded
CONTACT: Service Barrie, ServiceBarrie@barrie.ca, 705-726-4242
CURRENCY_EVIDENCE: page banner "Updated: February 12, 2026"; the live site-wide alert "State of Emergency to Address Encampments" dated the same day confirms the site is currently maintained
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills `property_tax_relief_disability` for Barrie — the largest municipality in the service area. The Municipal Act s.319 by-law made concrete, with the textbook ODSP eligibility clause the brief predicted, an annual August 31 deadline (a hard, missable date), and interest-free repayment on sale. Classic property-tax-silo find.
SOURCE_SECTION: (property tax)

---

### 8. CT Link — Community Transportation partnership (Simcoe County)
KIND: program
CATCHMENT: "people with disabilities who live in Simcoe County"
DISABILITY_HOOK: "CT Link is a partnership of trusted transportation providers, helping Simcoe County's vulnerable get the transportation they need. **CT Link transportation partner organizations help seniors and people with disabilities who live in Simcoe County to get transportation to non-urgent medical appointments, including dialysis, chemotherapy and regular check-ups.**"
AGES: not stated
COST: not published on the County page (varies by partner provider)
ROUTE: "Visit ctlink.ca to learn more about the program. Click 'Request Transportation' to find a local transportation provider near you and request service."
URLS: https://simcoe.ca/residents/social-services/ltp/ — LOADED-OK · ctlink.ca — NOT LOADED (see hunt record)
CONTACT: Community Services Department, County of Simcoe, 705-722-3132 ext 1470, CommunityServicesDepartment@simcoe.ca
CURRENCY_EVIDENCE: weak — the same page also carries 2013/2014 survey links. Funding attributed to the Ministry of Transportation's Community Transportation Grant Program.
FINDER_CONFIDENCE: medium (existence and disability hook high; current operation unverified because ctlink.ca was not loaded)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A countywide medical-transportation route with an explicit disability hook, distinct from LINX PLUS+ (which is specialized transit) and from the municipal community-transportation programs. Named member agencies: **BANAC · CHATS · Community Reach · County of Simcoe · Helping Hands · Red Cross** — four of which we do not carry. Verify ctlink.ca is live before shipping.
SOURCE_SECTION: L

---

### 9. CONTACT Community Services — Housing Resource Centre (South Simcoe)
KIND: provider
CATCHMENT: "Alliston, Bradford, and South Simcoe area"
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE (the Housing Resource Centre function is described by service, not by eligibility)
AGES: not stated
COST: not stated
ROUTE: direct, (705) 435-4900
URLS: https://simcoe.ca/residents/housing/access-to-housing/ — LOADED-OK
CONTACT: (705) 435-4900, from the County's Access to Housing page
CURRENCY_EVIDENCE: named as a current Housing Resource Centre on the County's live Access to Housing page
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A County-designated Housing Resource Centre covering South Simcoe that is entirely absent from our inventory — the counterpart to Empower Simcoe's northern coverage. Services named: "Resources to assist with securing and maintaining housing · Weekly housing list of available rentals · Landlord/tenant mediation · Referrals to community services · Referrals to the Redwood Furniture Bank". Needs its own site checked for a disability stream before shipping as a row; ship at minimum as the South Simcoe housing-help contact.
SOURCE_SECTION: F

---

### 10. Kerry's Place Autism Services — Simcoe County Autism Consultation
KIND: provider
CATCHMENT: children and families in Simcoe County (named in the County's Early Intervention provider table)
DISABILITY_HOOK: "Autism Consultants have in-depth knowledge of the challenges facing families and children **diagnosed with Autism Spectrum Disorders**. … An Autism Consultant can meet with your child and family to help you identify and connect with programs, services, educational workshops and parent supports that are best suited to your individual needs."
AGES: 0 to school entry (Early Intervention system, "up to six (6) years old")
COST: "Services are free and funded through the County of Simcoe, Ministry of Education, Children's Treatment Network, Ministry of Children and Youth Services, Ministry of Community and Social Services, Ministry of Health and Long-Term Care."
ROUTE: 705-713-6808 ext. 350
URLS: https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK · https://simcoe.ca/residents/children-services/early-intervention/services/ — LOADED-OK
CONTACT: 705-713-6808 ext. 350, kerrysplace.org — from the County's Early Intervention Contacts table
CURRENCY_EVIDENCE: named as the current Autism Consultation provider in the County's live service-to-agency table
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The designated Autism Consultation provider for the County's Early Intervention system, absent from our inventory despite York Simcoe Autism Network being carried. A County source names it with a direct extension.
SOURCE_SECTION: (child care / early intervention)

---

### 11. Children's Therapy Services — Orillia Soldiers' Memorial Hospital (OSMH)
KIND: provider
CATCHMENT: "children and families in Simcoe County" (named in the County's Early Intervention provider table); Orillia and area
DISABILITY_HOOK: named as the Simcoe County provider for Physiotherapy, Occupational Therapy, Psychological Assessment and Social Work under Early Intervention. Psychological Assessment: "Assessment and diagnosis for children – up to school entry or age five (5) – **with developmental challenges**." Social Work: "short-term counselling for **parents of children with special needs** who are having trouble coping with their situation."
AGES: up to school entry / age five for psychological assessment; Early Intervention system is 0–6
COST: free (County/ministry funded, per the Early Intervention page)
ROUTE: 705-325-2201 ext. 6753
URLS: https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK
CONTACT: 705-325-2201 ext. 6753, Fax 249-888-9688, osmh.on.ca · also listed as "Children's Therapy Services, OSMH | 705-558-2260" as a top-line Early Intervention entry point
CURRENCY_EVIDENCE: named across five service rows of the County's live Early Intervention contacts table
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: We carry RVH Children's Development Services (the Barrie-side children's rehab provider) but **not its Orillia-side counterpart**. This is a genuine geographic hole in our children's-therapy coverage for the eastern half of the county. Note the two different published numbers (705-558-2260 and 705-325-2201 ext. 6753) — both from the same County page.
SOURCE_SECTION: (child care / early intervention)

---

### 12. Centre for Behaviour Health Sciences — Mackenzie Health (Simcoe catchment)
KIND: provider
CATCHMENT: "individuals living in York Region or Simcoe County" — a York-based body whose catchment includes Simcoe, IN SCOPE per the brief's out-of-area rule
DISABILITY_HOOK: "Mackenzie Health's Centre for Behaviour Health Sciences provides care for individuals living in York Region or Simcoe County **who have a developmental disability with a significant cognitive delay, autism or are living with the effects of an acquired brain injury**. … **Behavioral intervention is provided to children and adults** through a comprehensive assessment followed by positive-based teaching and programming. A full range of challenging needs are addressed and include general management issues, aggression, self-injury, skill promotion, and social problem solving."
AGES: "children and adults" — spans our full 0–65 population
COST: not stated on the County page
ROUTE: 705-728-9143
URLS: https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK · https://simcoe.ca/residents/children-services/early-intervention/services/ — LOADED-OK
CONTACT: 705-728-9143 (a Simcoe-area number), mackenziehealth.ca — from the County's Early Intervention Contacts table
CURRENCY_EVIDENCE: named as the current Behaviour Management Services provider in the County's live service-to-agency table
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **The strongest provider find in this modality.** Specialist behaviour intervention for developmental disability, autism AND acquired brain injury, explicitly for children AND adults, with a dedicated Simcoe phone number — and completely absent from our inventory. ABI coverage in particular is thin for us. The eligibility prose is specific enough to route on.
SOURCE_SECTION: (child care / early intervention)

---

### 13. Barrier-Free / Modified Units — Simcoe County Housing Corporation
KIND: program
CATCHMENT: County of Simcoe social housing stock, countywide
DISABILITY_HOOK: "The County of Simcoe offers **modified or Barrier-Free (BF) units, which are identified on housing applications.** All new County-owned affordable housing builds include barrier-free units. … **If you or someone you are assisting requires a modified or barrier-free unit, please contact Simcoe County Housing Corporation at 705-725-7215, then press 3.**"
AGES: household must include a member 16 or older
COST: rent-geared-to-income
ROUTE: identified on the housing application; direct line 705-725-7215 then press 3
URLS: https://simcoe.ca/residents/housing/access-to-housing/ — LOADED-OK (Barrier Free tab)
CONTACT: Simcoe County Housing Corporation, 705-725-7215 press 3
CURRENCY_EVIDENCE: on the live Access to Housing page alongside the current stock figures (1,292 RGI units, 360 affordable units)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (the RGI row is carried; this stream is not)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The disability stream inside the RGI registry — the `rgi_housing_registry` cell's disability component. Note the page explicitly addresses the caregiver ("or someone you are assisting"), which is worth carrying verbatim. The press-3 routing is the kind of operational detail that makes an answer actionable.
SOURCE_SECTION: D

---

### 14. Temporary Care Assistance — County of Simcoe
KIND: program
CATCHMENT: County of Simcoe OW service area
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE for disability directly — the hook is caregiving: "assistance that is available to an adult who is caring for a child who is not their natural or adopted child and they are not receiving money to provide for the child's basic needs from another agency such as the Children's Aid Society. **The income and assets of the adult applying for Temporary Care Assistance is not taken into consideration** when determining eligibility"
AGES: for a dependent child
COST: "The maximum amount of assistance that may be issued for a child in temporary care is **$274 for the first child and $224 for each additional child**. The maximum amount of assets a child in temporary care can have is **$500 per child**."
ROUTE: Ontario Works, 705-722-3132
URLS: https://simcoe.ca/residents/ontario-works/financial-assistance/ — LOADED-OK
CONTACT: 705-722-3132
CURRENCY_EVIDENCE: published alongside the current OW rate and asset tables
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The kinship-care route. A grandparent, aunt or family friend raising a disabled child who is not their own qualifies on the CHILD's means, not their own — that carer-income exemption is the load-bearing fact and it is exactly the situation our caregivers are in. Also named as a qualifying route into Child Care Fee Subsidy (record 4).
SOURCE_SECTION: A7

---

### 15. Assistance for Residents who are not on Social Assistance — County of Simcoe
KIND: program
CATCHMENT: County of Simcoe
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Assistance is available to help low income and non social assistance recipients with expenses for the following health related items: Eyeglasses · Dentures · Emergency Dental. Eligibility for this program is based on the person's assets, income and shelter costs as well as the cost of the requested item(s). **Individuals who have these items covered through other benefit plans or agencies do not qualify for this program.**"
AGES: not stated
COST: assistance toward eyeglasses, dentures, emergency dental
ROUTE: Ontario Works, 705-722-3132
URLS: https://simcoe.ca/residents/ontario-works/programs/ — LOADED-OK
CONTACT: 705-722-3132
CURRENCY_EVIDENCE: on the current OW Other Programs page; the same page carries the "Starting May 1, 2023 … no longer be printing paper dental cards" operational change
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: **The structurally important complement to the closed discretionary door.** Simcoe's discretionary menu is gated to OW/ODSP recipients ("People in receipt of Ontario Works or Ontario Disability Support assistance may be eligible…") exactly as Toronto's was — but unlike Toronto, Simcoe publishes a named non-recipient route. No disability eligibility clause, so not a standalone row under the inclusion rule; carry it as DEPTH on the discretionary-benefits row so we stop answering "no" to a low-income non-ODSP caregiver.
SOURCE_SECTION: A2

---

### 16. Ontario Works discretionary + mandatory benefit menu — DEPTH on `prog_simcoe_discretionary_benefits`
KIND: correction
CATCHMENT: County of Simcoe OW service area
DISABILITY_HOOK: governing sentence, verbatim: "**People in receipt of Ontario Works or Ontario Disability Support assistance may be eligible for other discretionary benefits such as:** Dental care for adults · Vision care for adults · Dentures · Prosthetic devices · Other items required for health related reasons". Mandatory menu, verbatim: "People in receipt of Ontario Works Assistance may be eligible for other mandatory benefits such as: Vision care for dependent children · Travel and Transportation for medical appointments · Assistance with diabetic supplies · Assistance with surgical supplies · **Guide Dog Benefit** · Transition Child Benefit · Advance Child Care Benefit". Special Diet: "additional assistance with the cost of a special diet that is **required due to an approved medical condition**."
AGES: 18+ ("Applicants must be residents of Ontario, 18 years of age or older and have status in Canada. Assistance may be issued to applicants who are 16 or 17 years of age under special circumstances only.")
COST: item-level dollar caps NOT published on the County's public pages
ROUTE: through the OW caseworker, 705-722-3132
URLS: https://simcoe.ca/residents/ontario-works/benefits/ — LOADED-OK · https://simcoe.ca/residents/ontario-works/financial-assistance/ — LOADED-OK
CONTACT: 705-722-3132
CURRENCY_EVIDENCE: current rate table on the sibling page (single $733/mo, asset limit $10,000) — consistent with the standing frozen-rates fact; this is CONFIRMATION, not correction
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (as one row)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: We carry the menu as a single row. The brief asked for item-level enumeration and the governing sentence — both delivered. **Simcoe's door is closed to non-recipients, matching Toronto.** ODSP recipients ARE inside the discretionary door, which is the fact that matters most for our population. Guide Dog Benefit and Prosthetic devices are the named disability items. Item-level dollar caps are not public — flag for a council-report or phone follow-up.
SOURCE_SECTION: A1 / A3 / A6

---

### 17. Ontario Renovates — County of Simcoe — CONFIRMED OPEN, cap $15,000
KIND: correction
CATCHMENT: County of Simcoe
DISABILITY_HOOK: "The Ontario Renovates Program includes funding for urgent repairs, renovations, and **accessibility modifications** for low to moderate income homeowners. … **Accessibility modifications are particularly beneficial for seniors to allow them to 'age in place' and persons with disabilities who require unit modifications.**"
AGES: homeowners; not age-gated
COST: "Funding of up to **$15,000 per unit** is available."
ROUTE: "Application intake for urgent home repairs and accessibility modifications is **year round**; however, as funding is limited, **applicants may be placed on a waitlist**. Applications are reviewed in the order they are received."
URLS: https://simcoe.ca/residents/housing/affordable-housing-programs/ — LOADED-OK
CONTACT: County housing 705-725-7215 (the Affordable Homeownership contact on the same page is 705 725-7215 x 1119, iah@simcoe.ca)
CURRENCY_EVIDENCE: published on the live Affordable Housing Programs page; the sibling Secondary Suites entry carries "Maximum Market Rents and Maximum Tenant Income – 2025-26"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: **The brief asked me to verify rather than assume, because Toronto's equivalent was discontinued while its page still looked live. Simcoe's is genuinely open.** Positive verification, plus the current $15,000 cap and the "year-round but may be waitlisted" status. Check our row carries both.
SOURCE_SECTION: G

---

### 18. Canada-Ontario Housing Benefit (COHB) — Simcoe allocation CLOSED
KIND: correction
CATCHMENT: County of Simcoe
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE at the local level
AGES: n/a
COST: n/a
ROUTE: closed to new applications locally. Existing recipients: Ontario Ministry of Finance.
URLS: https://simcoe.ca/residents/housing/access-to-housing/ — LOADED-OK (COHB tab)
CONTACT: Ministry of Finance 1-888-544-5101 · 1-800-263-7776 (TTY)
CURRENCY_EVIDENCE: "The program started its fifth year in October 2024. **The County of Simcoe's current COHB allocation for Year 5 has been fully allocated and the program is currently closed to new applications.**"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a — the `cohb_local_admin` cell was open
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The brief explicitly warned not to assume the program is healthy just because it exists (Toronto's allocation was cut ~80%). **Simcoe's local allocation is fully spent and intake is shut.** Sending a Simcoe caregiver to apply for COHB today would be a wrong answer. Ship as a status fact with the Ministry of Finance number for existing recipients.
SOURCE_SECTION: C

---

### 19. Rent Supplement Program — County of Simcoe — currently closed, group-home exclusion
KIND: program
CATCHMENT: County of Simcoe
DISABILITY_HOOK: the load-bearing clause is an EXCLUSION: units "not eligible: rooms for rent, hostels, **group home/congregate living arrangements**, long term care and retirement homes". Tenant eligibility: "must be on (or eligible to be on) the Social Housing Waiting List; income cannot exceed 'Household Income Limits' as established by the Ministry of Municipal Affairs and Housing; cannot be related to the owner/landlord/managing agent"
AGES: not stated
COST: "a rent subsidy paid directly to the landlord on behalf of the tenant. Rent subsidies vary in amount depending on tenant income source, and are currently **5-years in duration**."
ROUTE: "Please note, funding is limited and that this program is not always open to new applications. **Applications are currently closed.**"
URLS: https://simcoe.ca/residents/housing/access-to-housing/ — LOADED-OK (Rent Supplement tab)
CONTACT: via County housing, 705-725-7215
CURRENCY_EVIDENCE: current closed-intake notice on the live page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Worth carrying chiefly for the **group-home/congregate-living exclusion**, which directly affects our population: a person moving out of or living in a group home cannot use this subsidy. Intake is currently closed, so it is a "know it exists, do not send them today" fact.
SOURCE_SECTION: E

---

### 20. Ontario Works office network — County of Simcoe
KIND: correction
CATCHMENT: County of Simcoe service area including Barrie and Orillia
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: n/a
COST: n/a
ROUTE: all offices share one phone, 705-722-3132. "Hours of Operation: Monday to Friday, 8:30 am to 4:30 pm, excluding holidays"
URLS: https://simcoe.ca/residents/ontario-works/contact/ — LOADED-OK
CONTACT: Alliston 39 Victoria Street East (fax 705-434-3001, allistonowoffice@simcoe.ca) · Barrie 136 Bayfield Street 4th Floor (fax 705-727-7928, barrieowoffice@simcoe.ca) · Bradford 151 Simcoe Road Unit 1, L3Z 4P7, closed 12:00–1:00pm (fax 905-778-1512, bradfordowoffice@simcoe.ca) · Collingwood 485 Second St (fax 705-444-9219, collingwoodowoffice@simcoe.ca) · Orillia 250 West Street N Unit #6 (fax 705-329-2926, orilliaowoffice@simcoe.ca) · Midland 9226 Highway 93 Unit 109 (fax 705-527-5952, midlandowoffice@simcoe.ca) · Angus sub-office 199 Mill Street, "by appointment only / document drop off must have an appointment". Mailing: County of Simcoe Ontario Works, 1110 Highway 26, Midhurst L9X 1N6. Repayments: owpayments@simcoe.ca
CURRENCY_EVIDENCE: live contact page with per-office fax numbers and email addresses
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partially
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Fills `cmsm_social_services_office` with seven named locations, per-office emails, and the Angus appointment-only rule. The single shared phone across all offices is itself worth carrying so we never publish a wrong branch number.
SOURCE_SECTION: K

---

### 21. Early Intervention respite routing — Catulpa / Empower Simcoe geographic split
KIND: correction
CATCHMENT: split by area, verbatim from the County's table
DISABILITY_HOOK: "**Respite Care** — A family support service that provides funding for **temporary relief from the physical and emotional demands involved in caring for a family member who has a disability**. Respite Care can be arranged in your family's home, in your care provider's home, or in a community setting."
AGES: Early Intervention system, 0–6
COST: free / funded
ROUTE: **"Orillia, Midland, Collingwood, Alliston areas: Catulpa Community Services — 705-733-3227 ext. 2282"** · **"Barrie, Innisfil, Bradford, Angus areas: Empower Simcoe — 705-726-9082 ext. 2259"**
URLS: https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK · https://simcoe.ca/residents/children-services/early-intervention/services/ — LOADED-OK
CONTACT: as above, both with direct extensions
CURRENCY_EVIDENCE: the County's live service-to-agency table
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partially — both agencies are carried, the routing split and extensions are not
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A precise geographic respite-routing rule with direct extensions. Consistent with the known standing fact that respiteservices.com's Simcoe hosts are Empower Simcoe + Catulpa — **this is the child-side split of that same division, with the municipalities named.** High operational value: it tells a caregiver which of the two to phone.
SOURCE_SECTION: (child care / early intervention)

---

### 22. Other Early Intervention provider assignments — DEPTH on carried orgs
KIND: correction
CATCHMENT: Simcoe County
DISABILITY_HOOK: per-service, from the County's table
AGES: 0 to school entry / age 6
COST: free
ROUTE: Empower Simcoe = Simcoe County Infant and Child Development Program, 705-726-9082 ext. 2281 · CLH Developmental Support Services = Simcoe County Resource Consultation Services, 1-888-399-8394 · Catulpa Community Support Services = FASD Initiative, 705-733-3227 ext. 2515 · RVH Children's Development Services = Blind Low Vision, Feeding, Infant Hearing, Occupational Therapy, Preschool Speech and Language, AAC, 705-739-5696 / 1-800-675-1979 · Children's Treatment Network = Recreation and Leisure, Spasticity Management and Orthotic Services, Seating and Mobility, 1-866-377-0286
URLS: https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK
CONTACT: as above
CURRENCY_EVIDENCE: the County's live service-to-agency table
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (the orgs), no (the service assignments and extensions)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: We carry these five organisations but not what each is actually the designated provider OF, nor the direct extensions. This table is the County's own routing map for children's disability services and it turns five generic org rows into specific answers. Note also the free-service statement: "Services are free and funded through the County of Simcoe, Ministry of Education, Children's Treatment Network…"
SOURCE_SECTION: (child care / early intervention)

---

### 23. Orillia Wheelchair Limousine Service (OWLS)
KIND: provider
CATCHMENT: City of Orillia
DISABILITY_HOOK: "Specialized transit is also available through the **Orillia Wheelchair Limousine Service (OWLS)**, for those who are **unable to board public transit or ride in a taxi and need the assistance of a wheelchair-accessible vehicle**."
AGES: not stated
COST: not stated on this page
ROUTE: via the City of Orillia transit pages
URLS: https://www.orillia.ca/living-here/community/older-adults/ — LOADED-OK · https://www.orillia.ca/roads-and-environment/getting-around/transit/accessible-transportation/ — in sitemap, NOT LOADED
CONTACT: City of Orillia 705-325-1311 (general)
CURRENCY_EVIDENCE: named on the City's live Older Adults page; an accessible-transportation page exists in the current sitemap
FINDER_CONFIDENCE: medium (found incidentally; the dedicated transit page was not loaded)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Orillia's specialized transit service, absent from our inventory (we carry Barrie Transit Attendant Card, LINX PLUS+, South Georgian Bay TransitPLUS, New Tecumseth Community Transportation — but nothing for Orillia). Found outside my assigned lane; hand to the municipal finder if they have not got it. The `specialized_transit` cell has an Orillia-shaped hole.
SOURCE_SECTION: (property tax lane, incidental)

---

### 24. Simcoe County Coordinated Access — dedicated resources by sub-region
KIND: resource
CATCHMENT: five sub-regions, named
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: not stated
COST: n/a
ROUTE: "Coordinated Access is a process, not a program. … individuals and families who are experiencing homelessness or at risk of homelessness are directed to access points within the community. At these access points, trained workers will use a common approach (including common intake forms and common assessment tools) to assess the depth of need"
URLS: https://simcoe.ca/simcoe-county-coordinated-access/ — LOADED-OK · https://simcoe.ca/residents/community-services/homelessness-system/simcoe-county-coordinated-access/community-access-points/ — in sitemap, NOT LOADED
CONTACT: Hanna Rice, Coordinator, Housing Programs, hanna.rice@simcoe.ca · Michelle Marchand, Program Supervisor, Homelessness Services, michelle.marchand@simcoe.ca
CURRENCY_EVIDENCE: live page naming current staff
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The resource map by sub-region is the useful artefact: **Barrie and Area** — Bridge Housing, **Domiciliary Care**, Housing First Case Management, Supportive Housing, Transitional Housing · **North Simcoe** — Housing First Case Management, Transitional Housing · **Orillia and Area** — Housing First Case Management, Supportive Housing, Supportive Rapid Rehousing, Transitional Housing · **South Georgian Bay** — Housing First Case Management, Supportive Rapid Rehousing, Transitional Housing · **South Simcoe** — Housing First Case Management only. It independently corroborates that Domiciliary Care is a Barrie-area resource (record 2) and shows South Simcoe is the thinnest served.
SOURCE_SECTION: (housing)

---

### 25. Emergency shelters — County-published list with capacities
KIND: resource
CATCHMENT: Barrie, Collingwood, Midland, Orillia, South Simcoe
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. The OW-side benefit rule IS relevant: "Persons in an emergency hostel may be eligible for money for basic needs, a drug card and other supports."
AGES: mostly 18+; Youth Haven 16–24; The Lighthouse has 8 youth beds 16–24
COST: free
ROUTE: direct to shelter
URLS: https://simcoe.ca/residents/community-services/emergency-shelter-services/ — LOADED-OK · https://simcoe.ca/residents/ontario-works/programs/ — LOADED-OK
CONTACT: Elizabeth Fry Society Simcoe Muskoka – Joyce Kope House, 102 Maple Ave Barrie, cap 28 (Women and Gender Diverse), 705-725-0613 ext 0 · The Busby Centre, 88 Mulcaster St Barrie, cap 50, 705-790-7028 · The Salvation Army, 16 Bayfield St Barrie, cap 28 (Men), 705-728-3737 · Youth Haven (16–24), cap 19, 705-739-7616 · The Busby Centre, 9656 Beachwood Rd Collingwood, cap 10, 705-790-7028 · The Guesthouse Shelter, 522 Elizabeth St Midland, cap 21, 705-527-4111 · Huronia Transition Homes – Rosewood Shelter, cap 5, North Simcoe 1-800-461-1750 / South Simcoe 1-800-987-0799 · The Lighthouse, 75 Queen Street East Orillia, cap 50 + 8 youth, 705-329-2265 · S.H.I.F.T., 123 Victoria St W Alliston, cap 10, 705-435-7293
CURRENCY_EVIDENCE: current capacities published per shelter
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: No disability eligibility prose, so not rows under the inclusion rule. Carry as routing knowledge — plus the genuinely shippable OW fact that a person in an emergency hostel can still get basic-needs money and a drug card. Also note the County's separately-published Women and Children's Crisis Centres table (Green Haven Orillia 705-325-0686 · My Friend's House Collingwood 705-444-2586 · My Sister's Place Alliston 705-435-9400 · Rosewood Midland 705-526-4211 · Women and Children's Shelter Barrie 705-728-2544).
SOURCE_SECTION: J

---

### 26. Person-Centred Supports — County of Simcoe Ontario Works
KIND: program
CATCHMENT: County of Simcoe OW service area
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "People in receipt of Ontario Works assistance work closely with their caseworker to address support needs and create an action plan based on individual goals. To help support these goals, additional assistance could be issued using person-centered supports. Person-Centered Supports can be considered under the following five pillars: Crisis & Safety · Health · Community Supports · Life Skills · Employment"
AGES: 18+
COST: not published
ROUTE: caseworker-issued, 705-722-3132
URLS: https://simcoe.ca/residents/ontario-works/benefits/ — LOADED-OK
CONTACT: 705-722-3132
CURRENCY_EVIDENCE: on the current OW Benefits page
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A discretionary, caseworker-issued flexible fund with no published caps. Worth carrying as "ask your caseworker about Person-Centred Supports under the Health / Community Supports pillars" — it is the flexible money that can cover things the named benefits do not. Not a row on its own.
SOURCE_SECTION: A5

---

### 27. Funerals and Burials assistance — County of Simcoe
KIND: program
CATCHMENT: County of Simcoe
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Assistance may be available to assist with the costs associated with the funeral and burial of **social assistance recipients and low income individuals**. In order to assist with these costs **the person requesting the assistance must make the request prior to the funeral taking place.**"
AGES: n/a
COST: not published
ROUTE: Ontario Works, 705-722-3132, BEFORE the funeral
URLS: https://simcoe.ca/residents/ontario-works/programs/ — LOADED-OK
CONTACT: 705-722-3132
CURRENCY_EVIDENCE: on the current OW Other Programs page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Open to low-income non-recipients as well as recipients. **The "must request before the funeral takes place" rule is the load-bearing operational trap** — a family that arranges the funeral first is permanently ineligible. Exactly the kind of deadline our answers should surface unprompted.
SOURCE_SECTION: A8

---

### 28. Social and Community Investment Fund (SCIF) 2026
KIND: resource
CATCHMENT: Simcoe County community organisations
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE (organisation-facing, not family-facing)
AGES: n/a
COST: Micro-Grants $5,000–$20,000, opening February 23, 2026 · Standard Grants $20,001–$100,000, "CURRENTLY CLOSED"
ROUTE: online application; scif@simcoe.ca to join the notification list
URLS: https://simcoe.ca/social-and-community-investment-fund-scif/ — LOADED-OK
CONTACT: scif@simcoe.ca
CURRENCY_EVIDENCE: "Social and Community Investment Fund (SCIF) – 2026"; "Micro-Grants ($5,000–$20,000) will open on February 23, 2026"; a stated 2026 program realignment
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Organisation-facing grant program, not a family-facing benefit. The brief hoped the **recipient list** would work as a program index naming agencies no directory carries — **but no recipient list is published on this page**; funding recommendations "are presented to County Council for approval", so the list lives in council reports. Recorded as an unfilled lead, not a find.
SOURCE_SECTION: (grants)

---

### 29. Community Paramedicine — County of Simcoe
KIND: program
CATCHMENT: "offered throughout the County of Simcoe at no cost to the patient"
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — eligibility is by chronic illness, not disability: "If you, your family member, or your patient requires in-home support to manage chronic **CHF, COPD and/or Diabetes**"
AGES: not stated
COST: "at no cost to the patient"
ROUTE: referral form or "call 705-726-9300 ext. 1579"
URLS: https://simcoe.ca/residents/paramedic-services/community-paramedicine/ — LOADED-OK
CONTACT: 705-726-9300 ext. 1579 · toll free 1-866-893-9300 ext. 1579 · commparamedicine@simcoe.ca
CURRENCY_EVIDENCE: "The Community Paramedicine Home Visit pilot was made a permanent resource in 2017"; "referred over 3,000 patients … since the program rolled out across the County in 2015"; current COVID-19 vaccination services listed
FINDER_CONFIDENCE: high (on facts) / n/a (on scope)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Chronic-disease management, not disability — no disability eligibility prose, so not a row under the inclusion rule. Two facts are still worth noting: the **Wellness Clinics run "in homeless shelters and social housing buildings throughout the County of Simcoe … collaborating with the Canadian Mental Health Association (CMHA)"**, and the **Paramedic Referral Program's formal 211 Ontario partnership** — both are routing knowledge touching our population.
SOURCE_SECTION: (A-Z)

---

### 30. Home For Life — volunteer in-home support
KIND: provider
CATCHMENT: Simcoe County (listed on the County's age-friendly community resources page)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Home for Life recruits and trains volunteers to provide some support services to people who need help to remain confident in their home as long as possible. Some of the services provided by volunteers are friendly visiting, dog walking, shopping assistance, **meal preparation**, lawn care, and driving to appointments."
AGES: seniors-framed; not explicitly age-gated
COST: volunteer-delivered; not stated
ROUTE: via the linked Home For Life site (NOT LOADED)
URLS: https://simcoe.ca/residents/seniors/age-friendly-communities/building-an-age-friendly-community/community-resources/ — LOADED-OK
CONTACT: not published on the County page
CURRENCY_EVIDENCE: none dated — this page is a long link list of mixed vintage
FINDER_CONFIDENCE: low
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The **closest thing to `homemaking_support` found anywhere on simcoe.ca** (meal preparation, shopping, lawn care) — but volunteer-run, seniors-framed, with no eligibility prose, no contact and no currency evidence. See record 33 for the homemaking cell verdict.
SOURCE_SECTION: (seniors)

---

### 31. Barrie Low-Income Household Water/Wastewater Relief
KIND: program
CATCHMENT: "a permanent, full-time resident of Barrie with a current City of Barrie residential water/wastewater billing account"
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — purely income-tested (1 person $31,264 · 2 $38,922 · 3 $47,851 · 4 $58,096 · 5 $65,892 · 6 $74,315 · 7 $82,739 · +$8,424 each additional, line 15000 before tax)
AGES: not stated
COST: "The credit provided will not exceed 40% of the total water/wastewater bill to a maximum of **$60 per billing cycle** … the credit for the next six bills (bills are issued every two months). Applications must be completed annually."
ROUTE: apply online, or forms from Service Barrie; water.relief@barrie.ca; in person Service Barrie, first floor of City Hall, 70 Collier Street; mail City of Barrie Finance Department, P.O. Box 400, Barrie L4M 4T5
URLS: https://www.barrie.ca/services-payments/permits-licences-applications/low-income-household-waterwastewater-relief-application — LOADED-OK
CONTACT: 705-726-4242 · water.relief@barrie.ca
CURRENCY_EVIDENCE: "approved by City Council in May 2021"; page banner "Updated: February 12, 2026"; current income table
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income with no disability hook → routing knowledge, not a row, per the inclusion rule. **One genuinely useful disability-adjacent fact from its FAQ:** a home-dialysis user asking for a larger credit is told no and redirected — "There are currently other programs available to financially support individuals on home dialysis. **The Ontario Renal Network offers a grant to help offset the added electricity and water costs.**" That Ontario Renal Network grant is worth checking against our Layer 1 separately.
SOURCE_SECTION: (property tax)

---

### 32. Barrie "Disabled Parking Authorization" is NOT a resident permit
KIND: absence
CATCHMENT: City of Barrie
DISABILITY_HOOK: N/A — the form is signed by a PROPERTY OWNER, not a person with a disability: "Disabled Parking Authorization is required to permit law enforcement officers to enter a property for the purpose of enforcement with respect to the parking of vehicles in the designated disabled parking spaces." · "I, the undersigned, owner/authorized agent of the property known as (Business name)"
AGES: n/a
COST: n/a
ROUTE: property owner submits to By-law Enforcement Services
URLS: https://www.barrie.ca/services-payments/permits-licences-applications/disabled-parking-authorization — LOADED-OK
CONTACT: enforcement.services@barrie.ca · 705-739-4241
CURRENCY_EVIDENCE: "Updated: February 12, 2026"; references By-Law 87-290 as amended
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: **A title-level trap caught by reading the eligibility prose, exactly as the brief warns.** A keyword sweep would file "Disabled Parking Authorization" as an accessible-parking permit row for the `accessible_parking_municipal` cell. It is a private-property enforcement consent form for businesses. Individual accessible parking permits in Ontario come from ServiceOntario — confirmed by the County's own resources page, which links "Accessible Parking Application – Service Ontario". Record so no later finder re-files it wrongly.
SOURCE_SECTION: (property tax)

---

### 33. VERIFIED ABSENCE — `homemaking_support` is not a County of Simcoe program
KIND: absence
CATCHMENT: County of Simcoe
DISABILITY_HOOK: N/A
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://simcoe.ca/wp-json/wp/v2/pages?search=homemaking — LOADED-OK, **0 results** · https://simcoe.ca/wp-json/wp/v2/posts?search=homemaking — LOADED-OK, **0 results** · https://simcoe.ca/residents/seniors/ — LOADED-OK · https://simcoe.ca/residents/social-services/about/ — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: the Social & Community Services division page enumerates its departments exhaustively — "Social Housing · Children's Services · Homelessness Services · Ontario Works · Local Immigration Partnership" — and homemaking is not among them
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a — the cell was open
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: **Method named, not a fetch-only miss:** (a) the WordPress REST API — which indexes full page and post BODY text, not just titles — returned zero hits for "homemaking" across all 466 pages and 667 posts; (b) the County's own division page enumerates its five departments and homemaking is not one; (c) the only homemaking-like content on the whole site is a volunteer program on a link list (record 30). **Conclusion: the County of Simcoe does not deliver homemaking as a CMSM program.** In Simcoe, homemaking/personal support routes through Ontario Health atHome (NSM and Central), which is the provincial delivery agent, not a municipal one. The `homemaking_support` cell should be dispositioned as "not a municipal program in this area" rather than left open.
SOURCE_SECTION: (gap-chase)

---

### 34. CROSS-MODALITY ALERT — 211 Central East has MIGRATED off CIOC
KIND: correction
CATCHMENT: Central East Ontario, including all of Simcoe County
DISABILITY_HOOK: N/A
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://simcoecounty.cioc.ca/record/MID0210 — LOADED-OK but returns a RESTRICTED-RECORD notice
CONTACT: record owner Community Connection, 199 Campbell St, Collingwood L9Y 4J9, 705-444-0040 ext 161, bbyrne@communityconnection.ca
CURRENCY_EVIDENCE: verbatim notice on the CIOC page: "**211 Central East Ontario has transitioned its community directories to a new location.** Search for Community Services in Central East Ontario at **cc.search211.ca**"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **This matters to FINDER 02 (the 211/community-index modality) more than to me.** The `simcoecounty.cioc.ca`, `simcoebeststart.cioc.ca` and `centraleastontario.cioc.ca` instances still resolve and still appear in search results, but individual records return "access to it has been restricted from this area". Anyone enumerating Simcoe through a CIOC instance is sweeping a **retired directory** and will read restricted records as absences. The live directory is **cc.search211.ca**. Also note `211ontario.ca` service pages are **JS-only** — curl returns 12 characters of text; they need a browser.
SOURCE_SECTION: (hunt)

---

### 35. UNRESOLVED — City of Orillia s.319 property tax relief
KIND: absence
CATCHMENT: City of Orillia (single-tier; levies its own property tax)
DISABILITY_HOOK: not established
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://www.orillia.ca/living-here/my-property/property-taxes/ — LOADED-OK, mentions only a charity rebate and tax sales, **no deferral program** · https://www.orillia.ca/living-here/community/older-adults/ — LOADED-OK, "deferral" absent, "disabilit" count 0 · https://www.orillia.ca/search/?q=tax%20deferral — **JS-only, returns an empty results shell** · https://www.orillia.ca/sitemap.xml — LOADED-OK but only **183 URLs**, plainly a partial sitemap · https://www.orillia.ca/en/city-services/Tax-Rebates-and-Reductions.aspx — 404 (pre-relaunch URL shape) · https://www.orillia.ca/en/city-services/property-taxes.aspx — 404
CONTACT: City of Orillia, 50 Andrew Street South, Orillia L3V 7T5, 705-325-1311
CURRENCY_EVIDENCE: n/a
FINDER_CONFIDENCE: low
ALREADY_CARRIED: n/a — cell open
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **I am explicitly NOT calling this an absence.** Municipal Act s.319 obliges every single-tier municipality to pass a relief by-law, so a deferral program very likely exists. My evidence is fetch-only and the brief is clear that a fetch-only "not found" is not a verified absence — compounded here by three independent reasons to distrust it: Orillia's site search is JavaScript-rendered and returned nothing, its sitemap carries only 183 URLs, and its old `.aspx` URLs 404 (a site relaunch, so "moved not gone"). Needs a browser-driven check of orillia.ca or a call to 705-325-1311. **Barrie's equivalent (record 7) was found and is solid** — so `property_tax_relief_disability` is filled for the larger of the two single-tier cities.
SOURCE_SECTION: (property tax)

---

### 36. UNRESOLVED — County of Simcoe s.319 by-law not in the public by-law index
KIND: absence
CATCHMENT: County of Simcoe (upper tier; levies the county portion, member municipalities do the billing)
DISABILITY_HOOK: not established
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://simcoe.ca/government/commonly-requested-bylaws/ — LOADED-OK · https://simcoe.ca/wp-json/wp/v2/pages?search=tax+deferral — LOADED-OK, **0 results** · https://simcoe.ca/wp-json/wp/v2/posts?search=deferral — **0 results** · https://simcoe.ca/wp-json/wp/v2/posts?search=rebate — **0 results**
CONTACT: Clerk's Department 705-726-9300 Ext.1246, Clerks@Simcoe.ca · Service Simcoe 705-735-6901, Service@Simcoe.ca, County of Simcoe Administration Centre, 1110 Highway 26, Midhurst L9X 1N6
CURRENCY_EVIDENCE: the by-law index's Finance section lists only Development Charges (6930), Procurement (7147-25) and Fees and Charges (7176-26) — no tax-relief by-law
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The County's by-law page is self-limited — "This page provides members of the public with easy access to **commonly requested** County By-laws" — so absence there is not absence in the register. Two REST-API searches across all pages and posts also returned nothing for "deferral" or "tax relief". The page further states that certain services "are provided by your local municipality rather than the County of Simcoe as the upper-tier government", which suggests the relief may be administered municipality-by-municipality across the 16 members. **Next step is the Clerk's Department (705-726-9300 ext. 1246), not another fetch** — logged accordingly rather than guessed at.
SOURCE_SECTION: (property tax)

---

### 37. Redwood Furniture Bank
KIND: provider
CATCHMENT: Simcoe County (referral destination named by County-designated Housing Resource Centres)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: not stated
COST: not stated
ROUTE: by referral from a Housing Resource Centre (Empower Simcoe or CONTACT Community Services)
URLS: https://simcoe.ca/residents/housing/access-to-housing/ — LOADED-OK (named, not linked with detail)
CONTACT: not published on the County page
CURRENCY_EVIDENCE: named as a current referral destination on the live Access to Housing page
FINDER_CONFIDENCE: low
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A furnishing-on-rehousing resource named by the County but with no eligibility prose, contact or currency evidence gathered. Relevant to our population at the move-in moment (the Housing Retention Fund pays first/last month's rent but not furniture). Hand to a verifier with its own site.
SOURCE_SECTION: F

---

### 38. Source-quality correction — the County's Early Intervention page names a dissolved body
KIND: correction
CATCHMENT: Simcoe County
DISABILITY_HOOK: N/A
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK
CONTACT: the page lists Nursing as delivered by "The North Simcoe Muskoka Local Health Integration Network (NSM LHIN) | 705-721-8010 ext. 6006 | healthcareathome.ca"
CURRENCY_EVIDENCE: LHINs were wound up and their home-care function moved to Ontario Health atHome; the County's own Adult Day Program page (same site) correctly says "Ontario Health at Home manages the wait list and referral process"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Not a correction to OUR data — a staleness marker on the SOURCE. It matters twice: (a) the phone number 705-721-8010 ext. 6006 may still route correctly and is worth keeping as an Ontario Health atHome NSM children's-nursing contact, and (b) it is direct evidence that the Early Intervention contacts table is not uniformly fresh, so the other entries in record 22 deserve spot-checking before shipping. Everything else on that table is internally consistent and matches organisations we already carry.
SOURCE_SECTION: (child care / early intervention)

---

### 39. Simcoe County Housing Corporation — stock figures and RGI registry detail
KIND: correction
CATCHMENT: countywide
DISABILITY_HOOK: see record 13 for the barrier-free stream. General RGI eligibility: "at least one member in your household must be **16 years or older**. You must be a Canadian Citizen, Landed Immigrant or have Refugee Claimant Status. You must not owe arrears to any social housing provider or have misrepresented your household income. If you own a house, you must agree to sell it within six months of being housed. **You may not have assets worth more than $50,000.**"
AGES: household member 16+
COST: rent-geared-to-income
ROUTE: online application; a separate form to update housing choices on an active application; "A secondary program for households with Indigenous status is available; to apply, please use this application."
URLS: https://simcoe.ca/residents/housing/access-to-housing/ — LOADED-OK · https://simcoe.ca/rgi_properties-sitemap.xml — LOADED-OK, **85 RGI property pages** (a WordPress custom post type; individual property pages NOT loaded) · https://service.simcoe.ca/communityhousing/s — carried in data/, NOT probed this run
CONTACT: Simcoe County Housing Corporation 705-725-7215
CURRENCY_EVIDENCE: "The Simcoe County Housing Corporation currently owns and operates **1,292 RGI units, and 360 affordable units**, countywide, and maintains a **Centralized Waitlist** for RGI assistance."
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (the RGI row)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Adds the $50,000 asset ceiling, the 16+ household rule, the sell-your-house-within-six-months rule, the Indigenous secondary stream, and current stock counts to our carried RGI row. **The 85-page `rgi_properties` custom post type is an unexploited enumeration surface** — if individual property pages flag barrier-free units, that would let us answer "which buildings have modified units". Flagged for a follow-up pass; I did not load them.
SOURCE_SECTION: D

---

### 40. Leads noted but not worked (news-post layer)
KIND: resource
CATCHMENT: Simcoe County
DISABILITY_HOOK: not established for any of these
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: all from https://simcoe.ca/wp-json/wp/v2/posts — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: post dates as listed
FINDER_CONFIDENCE: low
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Surfaced by REST-API post searches while chasing other cells; handed on rather than dropped, since the news layer is FINDER 05's modality. **2026-07-16 "Veterans First program launched to end veteran homelessness in Simcoe County"** (with a 2026-07-10 companion release naming the Canadian Alliance to End Homelessness) · **2026-06-23 "HART Hub Simcoe County"** — a Homelessness and Addiction Recovery Treatment Hub, newly named, mental-health and addiction relevant · **2026-04-21 Georgian College and County of Simcoe partner to enhance employment and social supports in Orillia** (EmployNext, powered by Serco) · **2026-06-18 County of Simcoe Recognizes Local Employers for Leadership in Workplace Inclusion** — likely names a disability-employment program · **2025-04-16 County and Youth Haven team up to support at-risk youth**. None verified by me.
SOURCE_SECTION: (hunt)
