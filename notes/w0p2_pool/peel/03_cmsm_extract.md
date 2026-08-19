# FINDER 03 — CMSM LAYER (Region of Peel) — STRUCTURED EXTRACT

### 1. Peel Inclusion Resource Services (PIRS)
KIND: program
CATCHMENT: "children 12 years and younger who attend licensed child care in Peel"
DISABILITY_HOOK: "Peel Inclusion Resource Services (PIRS) is a free service that helps children who need extra support to participate fully in licensed child care."
AGES: 12 years and younger
COST: Free
ROUTE: Online referral/consent form at https://regionofpeel.my.site.com/pirsconsent; "A resource consultant will contact you within 20 days."
URLS: http://peelregion.ca/services/children-who-need-extra-support-child-care — LOADED-OK · http://peelregion.ca/a-z — LOADED-OK · https://regionofpeel.my.site.com/pirsconsent — EXTRACTED-NOT-LOADED
CONTACT: PIRS@peelregion.ca; InfoPeel 905-890-9432 (Brampton/Mississauga), 1-888-836-5550 (Caledon) — from /services/children-who-need-extra-support-child-care
CURRENCY_EVIDENCE: Live entry in the current A–Z index and in the 2026-08-19 sitemap; live Salesforce referral form.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Peel's special-needs resourcing program — the direct counterpart of Toronto's "Every Child Belongs". Region-run, free, named eligibility prose, live intake.
SOURCE_SECTION: A–Z services index / Children's Services

### 2. Peel Region Respite Care (overnight respite beds)
KIND: program
CATCHMENT: "caregivers in the community"; beds at Peel Manor (Brampton) and Davis Centre (Caledon)
DISABILITY_HOOK: "Respite care overnight stays give caregivers in the community a scheduled break so they can rest, recharge, and take care of themselves." Eligible: adults who are "frail, living with dementia, a disability, chronic illness, or other conditions", "18 years or older with a valid Ontario health card."
AGES: 18+ (no upper limit stated)
COST: $82.04 per day; "Subsidized fees based on income may be available"; reviewed annually
ROUTE: Integrated Care Coordinator 905-791-6905 ext. 7663 or seniorsservices@peelregion.ca. Peel Manor: min 7-day / max 2-week stay, first stay capped at 2 nights for new clients. Davis Centre: min 13-night stay, bed reserved for in-person Adult Day Services clients.
URLS: http://peelregion.ca/services/respite-care — LOADED-OK · http://peelregion.ca/a-z — LOADED-OK
CONTACT: 905-791-6905 ext. 7663; seniorsservices@peelregion.ca — from /services/respite-care
CURRENCY_EVIDENCE: Current published per-diem ($82.04) with a stated annual review; live A–Z entry.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills the `respite_provider` coverage cell with a Region-operated respite bed. 18+ with an explicit disability hook and no upper age cap, so in-population.
SOURCE_SECTION: A–Z services index / Long Term Care

### 3. Peel Region Adult Day Services
KIND: program
CATCHMENT: Five Peel Long Term Care centres — Peel Manor (Brampton), Tall Pines (Brampton), Davis Centre (Bolton/Caledon), Sheridan Villa (Mississauga), Malton Village (Mississauga)
DISABILITY_HOOK: "Adult Day Services is for adults who are frail, living with dementia, have a disability, chronic illness, or other condition."
AGES: "adults" — no minimum or maximum age stated on the page
COST: $27.35 per day; "Subsidies may be available upon application"; reviewed annually
ROUTE: Referral via Ontario Health atHome — Mississauga Halton 310-2222 / 1-877-336-9090; Central West 310-2222 / 1-888-733-1177. Virtual program also offered.
URLS: http://peelregion.ca/services/adult-day-services — LOADED-OK · http://peelregion.ca/services/adult-day-services-virtual-program — IN-SITEMAP-NOT-LOADED · /health/seniors/adult-day-services/locations — EXTRACTED-NOT-LOADED
CONTACT: Bhawan Sandhu (Peel Manor) bhawanjot.sandhu@peelregion.ca 437-224-8759; Mabel Oppong-Agyei (Tall Pines, Davis Centre) mabel.oppongagyei@peelregion.ca 437-236-5843; Kelsey Schiller (Sheridan Villa, Malton Village) kelsey.schiller@peelregion.ca 437-224-8932; Micaela Mennaman (virtual) micaela.mannaman@peelregion.ca 905-791-7800 ext. 1125 — all from /services/adult-day-services
CURRENCY_EVIDENCE: Current published per-diem ($27.35) with annual review; named staff with current 437 numbers; live A–Z entry.
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Explicit disability hook and no stated age floor, but the program sits inside Seniors Services — confirm an under-65 adult is admitted in practice before shipping as an in-population row. Ontario Health atHome is the gatekeeper, which is itself useful routing.
SOURCE_SECTION: A–Z services index / Long Term Care

### 4. Peel Region Bathing Assistance Program
KIND: program
CATCHMENT: Sheridan Villa, 2460 Truscott Dr., Mississauga (single site serving Peel)
DISABILITY_HOOK: "Offers help to people that need assistance to bathe or who cannot safely use their bathroom at home." · "Adults who are having trouble with at-home facilities are eligible" — the page names seniors, people with disabilities, and people recovering from illness, accident or surgery.
AGES: "Adults" — no age cap stated
COST: $10.56 per one-hour appointment; subsidies may be available; reviewed annually
ROUTE: Call Kelsey Schiller 437-224-8932; minimum 24 hours' notice; client arranges own transportation
URLS: http://peelregion.ca/services/bathing-assistance — LOADED-OK · http://peelregion.ca/a-z — LOADED-OK
CONTACT: 437-224-8932; Sheridan Villa, 2460 Truscott Dr., Mississauga — from /services/bathing-assistance
CURRENCY_EVIDENCE: Current published fee ($10.56) with stated annual review; live A–Z entry.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: An unusual and concrete Region-operated personal-care service with an explicit disability mention and a published fee. Nearest thing Peel Region runs to the `homemaking_support` cell.
SOURCE_SECTION: A–Z services index / Long Term Care

### 5. Funeral, burial and cremation financial help (Region of Peel)
KIND: program
CATCHMENT: "The deceased must have been a Peel resident at the time of death."
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: any; for a deceased child, assessed on "Parents' or guardians' eligibility"
COST: "The recommended maximum for funeral and burial/cremation is $2,250" (excludes tombstones; includes grave markers and cemetery perpetual-care charges). Type A: no visitation or service. Type B: one visitation/service plus cremation or burial.
ROUTE: Call BEFORE contacting a funeral home — "We will not reimburse the cost of any funeral, burial, or cremation if a contract has already been signed or if it has already been paid for (in whole or in part)." 905-793-9200 Mon–Fri 8:30 a.m.–4:30 p.m.; after hours 905-791-7800.
URLS: http://peelregion.ca/services/funeral-arrangements-financial-help — LOADED-OK · http://peelregion.ca/a-z — LOADED-OK
CONTACT: 905-793-9200; after-hours 905-791-7800 — from the page
CURRENCY_EVIDENCE: Live A–Z entry; current published cap and business hours.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Facts are solid but there is no disability hook — an Ontario Works Act benefit open on income/assets. Ships only if the disability-relevance rule admits it as part of the OW/ODSP benefit family. The apply-before-you-sign rule is the kind of trap worth carrying if it does.
SOURCE_SECTION: A–Z services index / Human Services

### 6. Peel Infant-Parent Program (PIPP)
KIND: program
CATCHMENT: Peel Region (Brampton and Mississauga); delivered at 3 EarlyON locations
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — eligibility is child under 3 AND caregiver "Feeling sad, worried, or alone" OR "Finding it hard to know what your child needs" OR "Dealing with stressful life events". Peel's EarlyON page frames it as for families with "parental stress, relationship concerns, or developmental questions".
AGES: under 3
COST: Free for Peel residents
ROUTE: Parents call intake 905-451-4655 or https://wheretostart.ca/request-an-intake/; providers email referral package to info@wheretostart.ca or fax 905-696-0352
URLS: https://wheretostart.ca/infant-toddler-services/ — LOADED-OK · http://peelregion.ca/children-parenting/earlyon-child-family-centres — LOADED-OK · https://wheretostart.ca/request-an-intake/ — EXTRACTED-NOT-LOADED
CONTACT: 905-451-4655; info@wheretostart.ca; Clinical Supervisor mdisanto@everymind.ca 647-209-9206 — from wheretostart.ca
CURRENCY_EVIDENCE: Live intake portal with working request-an-intake route; named current clinical supervisor.
FINDER_CONFIDENCE: low (on scope, not on existence)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Eligibility is gated on caregiver distress, not on the child's disability. Per the brief's measured trap — read the eligibility prose, not the framing — this does not clear the disability bar. Keep as routing knowledge and as the discovery path to EveryMind.
SOURCE_SECTION: Peel EarlyON page → wheretostart.ca

### 7. EveryMind Mental Health Services (operator of wheretostart.ca)
KIND: provider
CATCHMENT: Peel Region — Brampton, Mississauga, Caledon
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE (not gathered at this depth)
AGES: infant through youth
COST: PIPP free; other services not priced at this depth
ROUTE: https://wheretostart.ca/request-an-intake/ or 905-451-4655
URLS: https://wheretostart.ca/infant-toddler-services/ — LOADED-OK · everymind.ca — NOT-LOADED · https://wheretostart.ca/request-an-intake/ — EXTRACTED-NOT-LOADED
CONTACT: 905-451-4655; info@wheretostart.ca; fax 905-696-0352 — from wheretostart.ca
CURRENCY_EVIDENCE: Live intake portal; named current staff; listed as a current programming organisation on InfoPeel's SNIP calendar.
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Peel's lead child/youth mental-health agency and the single front door (wheretostart.ca) for child/youth mental health in Peel — a structurally important organisation we do not carry. Needs one pass over its own service pages to gather eligibility prose before shipping as an organisation row.
SOURCE_SECTION: Peel EarlyON page → wheretostart.ca; corroborated by InfoPeel SNIP calendar

### 8. Child Development Resource Connection Peel (CDRCP)
KIND: provider
CATCHMENT: Peel Region
DISABILITY_HOOK: "Free resources on specialized services for children, youth, and adults with special needs" (InfoPeel / Service Pathways)
AGES: EarlyON birth to 6; InfoPeel spans "children, youth, and adults"
COST: EarlyON free; InfoPeel free
ROUTE: Call InfoPeel 905-890-9432 (ext. 309 Francophone services)
URLS: https://www.cdrcp.com/ — LOADED-OK · https://infopeel.ca/snipcal/ — LOADED-OK · https://infopeel.ca/special-needs-directory/ — EXTRACTED-NOT-LOADED · https://infopeel.ca/community-services-directory/ — EXTRACTED-NOT-LOADED
CONTACT: 905-890-9432; contact@infopeel.ca; 75 Watline Avenue, Unit #103, Mississauga, ON L4Z 3E5 — from https://infopeel.ca/snipcal/
CURRENCY_EVIDENCE: 2025 AGM report published; Strategic Plan 2024–2028 active; Charitable Reg. No. 88778 3215RR0001; Peel Region's own current PIRS page links to infopeel.ca.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The agency that runs InfoPeel (Peel's special-needs directory and navigation service) AND operates EarlyON centres. Independently corroborated by Peel Region linking to it. Serves the `family_hub` and `community_info_211` cells at the local tier.
SOURCE_SECTION: outbound links on Peel's PIRS page

### 9. InfoPeel — Special Needs Directory and SNIP Calendar
KIND: program
CATCHMENT: "Peel region… specifically serving Brampton, Mississauga, and Caledon"
DISABILITY_HOOK: "Special Needs and Community Events Calendar"; sibling "Special Needs Directory"; listings cover "ADHD strategies, behavior management, autism support, parenting workshops, and special services navigation."
AGES: no explicit restriction; listings reference young children, teens and adults
COST: Free
ROUTE: Directory — use online, or call. Staffed "Monday, Wednesday, Friday: 8:30 am–5 pm. Tuesday & Thursday: 8:30 am–7.30pm"
URLS: https://infopeel.ca/snipcal/ — LOADED-OK · https://infopeel.ca/special-needs-directory/ — EXTRACTED-NOT-LOADED · https://infopeel.ca/ — REFERENCED-BY-PEEL-NOT-LOADED
CONTACT: contact@infopeel.ca; 905-890-9432; 75 Watline Avenue, Unit #103, Mississauga, ON L4Z 3E5 — from the SNIP calendar page
CURRENCY_EVIDENCE: Calendar carries currently-scheduled events from EveryMind, Kerry's Place Autism Services, Autism Ontario, CADDAC and Developmental Services Ontario.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A Peel-specific special-needs directory — the local counterpart to 211 for disability services, and Peel Region publishes its phone numbers as the child-care support line.
SOURCE_SECTION: outbound link from Peel's PIRS page

### 10. Infant and Child Development Services Peel (ICDS Peel)
KIND: provider
CATCHMENT: Peel Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the landing page states no eligibility criteria; I did not reach a child page that does
AGES: not stated on the page loaded
COST: not stated on the page loaded
ROUTE: "How to Refer" section on icdspeel.ca (not loaded)
URLS: https://www.icdspeel.ca/ — LOADED-OK (landing page only) · http://oaicd.ca/ — EXTRACTED-NOT-LOADED · child pages — NOT-LOADED
CONTACT: 905-568-3806; TTY (through CDRCP) 905-890-8089 — from icdspeel.ca
CURRENCY_EVIDENCE: WEAK — site copyright reads 2016. Offsetting: Peel Region's current PIRS page (live in the 2026-08-19 sitemap) links to icdspeel.ca, evidencing the Region still routes families there.
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Peel's infant and child development service, sponsored by Trillium Health Partners and funded by MCCSS — structurally significant for the 0–5 developmental-delay population and not carried. Needs one pass over its eligibility/referral pages; the stale copyright must be resolved before shipping.
SOURCE_SECTION: outbound link from Peel's PIRS page

### 11. EarlyON Child and Family Centres (Peel) + EarlyON Resource Consultants
KIND: program
CATCHMENT: Peel Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the Region names "Developmental support through EarlyON Resource Consultants" and "inclusive programming", but no eligibility test gates on disability
AGES: "children 6 years and younger"
COST: Free
ROUTE: Register and find locations at https://childcare.earlyyears.peelregion.ca/cso/en-ca/services
URLS: http://peelregion.ca/children-parenting/earlyon-child-family-centres — LOADED-OK · http://peelregion.ca/children-parenting/earlyon-child-family-centres/guide-accessing-earlyon-programs — IN-SITEMAP-NOT-LOADED · https://childcare.earlyyears.peelregion.ca/cso/en-ca/services — JS-only, NOT-LOADED (see BROWSER-NEEDED)
CONTACT: Resource Consultant 905-795-3527 extension 3550 — from the Region's EarlyON page
CURRENCY_EVIDENCE: Live in the 2026-08-19 sitemap; live registration platform.
FINDER_CONFIDENCE: high on the service and the consultant line; low on the operator list
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The brief flagged EarlyON specialized developmental streams as measured at ZERO coverage in Toronto. Peel has a named developmental-support stream with a dedicated phone line — the single most actionable item here. CDRCP is confirmed as one operator; the full operator list needs a browser pass.
SOURCE_SECTION: sitemap /children-parenting/ enumeration

### 12. Canada-Ontario Housing Benefit — Peel local administration
KIND: administrator
CATCHMENT: "Be a current resident of Peel"
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — I checked specifically for a disability or special-priority stream and the page has none
AGES: not stated
COST: "A monthly housing allowance for low-income households to assist with housing costs", set from household income, household size and "local Peel Region rental market rates". No figures published.
ROUTE: NOT APPLICABLE BY THE APPLICANT — "Residents cannot apply for this housing benefit directly. We're currently in the process of determining which clients will be referred for the benefit with a fair and unbiased process. If you are eligible for the benefit, we will contact you." Prerequisites: be on the centralized wait list (or meet its criteria) or live in community housing, and "Consent to being removed from the centralized wait list in Peel."
URLS: http://peelregion.ca/housing-social-support/financial-social-support/canada-ontario-housing-benefit — LOADED-OK
CONTACT: 905-453-1300 — from the page
CURRENCY_EVIDENCE: Page describes a currently-in-progress referral process, live in the 2026-08-19 sitemap.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Settles the `cohb_local_admin` coverage cell. The load-bearing fact is the referral-only route plus the wait-list-removal consent — a caregiver told to "apply for COHB" in Peel will otherwise hit a wall.
SOURCE_SECTION: sitemap /housing-social-support/financial-social-support/ enumeration

### 13. Keep housing and avoid eviction (Peel emergency housing financial help)
KIND: correction
CATCHMENT: Peel Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — need-tested. Relevant because /services/disability-additional-benefits routes ODSP recipients' housing requests (moving expenses, first/last month's rent, overdue rent) here.
AGES: not stated
COST: "one-time financial help if you're behind in your bills or facing eviction"; utilities = electricity and heating; no published cap; "Eligibility is determined based on need."
ROUTE: via /housing-social-support/help-housing, which now states "The housing screening tool is no longer available"; live route is the housing application at https://peelregion.my.site.com/resident/s/, phone 905-453-1300
URLS: http://peelregion.ca/housing-social-support/financial-social-support/keep-housing-avoid-eviction — LOADED-OK · http://peelregion.ca/housing-social-support/help-housing — LOADED-OK · http://peelregion.ca/housing-social-support/apply-housing-services — LOADED-OK
CONTACT: 905-453-1300 (housing line, from sibling housing pages); the page itself defers to /about/contact-us
CURRENCY_EVIDENCE: Live in the 2026-08-19 sitemap and the current A–Z ("Help with housing").
FINDER_CONFIDENCE: high that this is the live program; medium that it equals our carried row
ALREADY_CARRIED: yes (probably, as "Peel Housing Stability")
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Correction C2 — the carried row's name and route are stale, and Peel's own two pages contradict each other on whether the screening tool exists. Fix the route.
SOURCE_SECTION: sitemap /housing-social-support/financial-social-support/ enumeration

### 14. Service Peel counters — CMSM social-services office locations
KIND: administrator
CATCHMENT: Peel Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE (administrative locations)
AGES: n/a
COST: n/a
ROUTE: Walk in, Mon–Fri 8:30 a.m.–4:30 p.m.
URLS: https://peelregion.ca/sites/default/files/2026-06/transhelp-passenger-guide.pdf — LOADED-OK (HTTP 200, 527,281 bytes, 36 pp, pypdf) · http://peelregion.ca/services/dental-care-ontario-seniors — LOADED-OK (independent corroboration of both addresses)
CONTACT: Service Peel — 10 Peel Centre Dr., Brampton, Suite B · Service Peel — 7120 Hurontario St., Mississauga · Human Services mailing address 10 Peel Centre Dr., Suite B, PO Box 2700, STN B, Brampton ON L6T 0E6 (from ODSP Discretionary Benefit Request Form V-10-700 2025/10) · TransHelp office 3190 Mavis Rd, Mississauga, ON L5C 1T9. Phones: Human Services 905-791-7800 · OW/emergency assistance 905-793-9200 (Brampton/Mississauga), 1-800-327-5379 (Caledon) · Housing 905-453-1300 · TransHelp 905-791-1015 · Public Health 905-799-7700 / 1-888-919-7800
CURRENCY_EVIDENCE: Two independent current sources (a 2026-06-dated PDF and a live A–Z-linked page) give the same two Service Peel addresses.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (we carry the organisation, not the locations)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Settles the `cmsm_social_services_office` coverage cell with verified addresses and the full phone tree.
SOURCE_SECTION: TransHelp Passenger Guide PDF + cross-check

### 15. Peel Public Health dental screening clinics (children)
KIND: program
CATCHMENT: Peel Region — clinics in Brampton and Mississauga
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: "Children 17 years and younger."
COST: Free
ROUTE: Call 905-799-7700 or 1-888-919-7800
URLS: http://peelregion.ca/services/dental-screening-clinics — LOADED-OK · http://peelregion.ca/children-parenting/childrens-dental-health (+6 children) — IN-SITEMAP-NOT-LOADED
CONTACT: 905-799-7700; 1-888-919-7800. Brampton East Dental Clinic, 10 Peel Centre Drive, Suite A, Suite 101, Brampton ON L6T 4B9; Fairview Clinic, 325 Central Parkway W., Unit 21, Mississauga — from /services/dental-screening-clinics
CURRENCY_EVIDENCE: Live A–Z entry; the Fairview address is independently corroborated on the seniors dental page.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Settles the `public_health_dental` cell for children. Pairs with record 20 (the verified absence of any adult 18–64 public-health dental program in Peel), which is the Peel answer to the Toronto contradiction the brief flagged.
SOURCE_SECTION: A–Z services index / Peel Public Health

### 16. Healthy Babies Healthy Children (Peel delivery)
KIND: program
CATCHMENT: Peel Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "This program is for: Pregnant people. Families with children from birth to school entry, who are having challenging or stressful life situations." No developmental-delay or disability wording on Peel's page.
AGES: birth to school entry, plus pregnancy
COST: "This program is free."
ROUTE: Call 905-799-7700 or 1-888-919-7800 Mon–Fri 8:30 a.m.–4:30 p.m. and ask for a Public Health Nurse
URLS: http://peelregion.ca/services/healthy-babies-healthy-children — LOADED-OK
CONTACT: 905-799-7700; 1-888-919-7800; peelhealth@peelregion.ca — from the page
CURRENCY_EVIDENCE: Live A–Z entry with current published hours.
FINDER_CONFIDENCE: high on facts, weak on disability relevance
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Provincial program, local delivery. Provincially HBHC includes developmental screening, but Peel's page states no such hook — so the disability relevance is inferred, which the brief forbids. Verify against the provincial program description before shipping.
SOURCE_SECTION: A–Z services index / Peel Public Health

### 17. HART Hub Brampton
KIND: provider
CATCHMENT: Brampton / Peel
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "free walk in support" for "mental health, addiction, housing, or basic care needs"
AGES: not stated
COST: Free
ROUTE: Walk in, no appointment, daily 9:30 a.m. to 8:30 p.m.
URLS: http://peelregion.ca/housing-social-support/financial-social-support/community-support — LOADED-OK
CONTACT: 10 Peel Centre Drive, Brampton — from the community-support page; no phone published there
CURRENCY_EVIDENCE: Live page in the 2026-08-19 sitemap with current daily hours.
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A no-appointment crisis/mental-health front door in Peel with generous hours — high practical value for caregivers, but the operating agency and phone are missing and need one verification pass.
SOURCE_SECTION: sitemap /housing-social-support/financial-social-support/ enumeration

### 18. Accerta — OW dental, denture and emergency eye care administrator
KIND: administrator
CATCHMENT: Peel Ontario Works recipients
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: not stated
COST: "Dental, denture, and emergency eye care coverage available through Accerta."
ROUTE: https://www.accerta.ca/
URLS: http://peelregion.ca/services/ontario-works-or-emergency-assistance — LOADED-OK · https://www.accerta.ca/ — EXTRACTED-NOT-LOADED · https://seniors.accerta.ca/ — EXTRACTED-NOT-LOADED
CONTACT: via accerta.ca
CURRENCY_EVIDENCE: Live A–Z-linked page.
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The missing "how do I actually use it" step for OW dental in Peel, and it explains why no dental line appears on the ODSP discretionary form. Load accerta.ca before shipping.
SOURCE_SECTION: A–Z services index / Human Services

### 19. TransHelp operational layer (support person, fares, demerit points)
KIND: correction
CATCHMENT: "Reside in Brampton, Caledon, or Mississauga."
DISABILITY_HOOK: Unconditional — "A permanent disability is not expected to change or improve with time." Temporary — "A short-term disability is expected to change or improve over time; for example, an operation, treatment, or therapy." Conditional — "A disability or a barrier is stopping you from using conventional public transit only sometimes or during certain conditions." Applicants must "Have a permanent or temporary disability per the Ontario Human Rights Code". "Eligibility is determined case-by-case and does not depend on age, income, transit familiarity, or local transit availability."
AGES: no age criterion for eligibility; children 12 and under must be accompanied
COST: one-way $3.75 · return $7.50 · MPASS monthly $124 · account-opening prepayment $37.50. Support person free; companions charged. Taxi Voucher Program offers discounted vouchers (not usable outside Peel or with non-participating vendors; purchasable by phone or in person only, not via online banking).
ROUTE: Application with a Health Care Information section completed by a healthcare professional within 90 days ("physicians, psychologists, occupational therapists, nurses, and others"); possible in-person or virtual assessment up to one hour "completed by a licensed healthcare professional"; mobility-aid inspection by a TransHelp Inspector before service begins. Appeals: /services/transhelp-decision-appeals.
URLS: http://peelregion.ca/transhelp/travelling/travelling-support-persons-companions-others — LOADED-OK · http://peelregion.ca/transhelp/eligibility-categories-application-guidelines/transhelp-eligibility-application-guidelines — LOADED-OK · http://peelregion.ca/transhelp/fares-payments — LOADED-OK · https://peelregion.ca/sites/default/files/2026-06/transhelp-passenger-guide.pdf — LOADED-OK · /sites/default/files/2026-01/transhelp-removal-support-form.pdf — EXTRACTED-NOT-LOADED
CONTACT: 905-791-1015; transhelp@peelregion.ca; fax 905-277-5864; Region of Peel – TransHelp, 3190 Mavis Rd, Mississauga, ON L5C 1T9; account https://mytranshelp.peelregion.ca/hiwire#/auth/signinregister
CURRENCY_EVIDENCE: Passenger Guide at a 2026-06 path with "2026" in its running footer; support-removal form at a 2026-01 path; a 2025 passenger satisfaction survey page is live.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (the program)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The assigned attendant provision, settled: "A support person travels for free", max 2 accompanying people, and a Mandatory Support Person designation that compels accompaniment. Plus the demerit ladder (1 point late cancel, 2 points no-show; 7/14/21 → 14-day suspension on a rolling 4-month window) which is exactly the operational trap a caregiver needs warned about.
SOURCE_SECTION: sitemap /transhelp/ enumeration + Passenger Guide PDF

### 20. No Peel Public Health dental program for adults 18–64
KIND: absence
CATCHMENT: Peel Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: the gap is 18–64
COST: n/a
ROUTE: n/a
URLS: http://peelregion.ca/a-z — LOADED-OK (complete index pulled) · http://peelregion.ca/services/dental-screening-clinics — LOADED-OK (children 17 and under) · http://peelregion.ca/services/dental-care-ontario-seniors — LOADED-OK (65+ only)
CONTACT: Peel Public Health 905-799-7700 / 1-888-919-7800
CURRENCY_EVIDENCE: Both live dental pages, current as of the 2026-08-19 sitemap.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: METHOD — complete 3,349-URL sitemap enumeration plus the full A–Z index. Peel publishes exactly two dental pages: screening clinics for "Children 17 years and younger" (free) and the Ontario Seniors Dental Care Program for those who "Are 65 years or older" with net income ≤$25,480 single / ≤$42,290 couple. Neither covers 18–64. The seniors page does mention the CDCP — "You may also qualify for the Canadian Dental Care Plan (CDCP) and still be eligible for OSDCP if you meet the above criteria" — but only in the 65+ context; Peel operates no adult CDCP clinic. Unlike Toronto, Peel's two pages do NOT contradict each other. Clean negative.
SOURCE_SECTION: A–Z services index / Peel Public Health

### 21. No Region-tier snow-clearing or yard assistance program
KIND: absence
CATCHMENT: Peel Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: http://peelregion.ca/sitemap.xml (+ ?page=1, ?page=2) — LOADED-OK, 3,349 URLs · http://peelregion.ca/a-z — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: Sitemap generated 2026-08-19T10:30:05-04:00.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: METHOD — complete sitemap enumeration. All 7 `snow` hits are winter road operations, snow fences, snow storage EAs, press releases and waste-sorter entries. No seniors/disability driveway or sidewalk clearing program at the Region tier. Expected: snow clearing is a lower-tier function in a two-tier region, so this belongs to the Brampton/Mississauga/Caledon finders, not to the CMSM layer. Records the `snow_or_yard_assistance` cell as NOT-AT-THIS-TIER.
SOURCE_SECTION: sitemap enumeration

### 22. No Region-tier homemaking / in-home personal support program
KIND: absence
CATCHMENT: Peel Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: http://peelregion.ca/sitemap.xml — LOADED-OK · http://peelregion.ca/a-z — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: Sitemap generated 2026-08-19.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: METHOD — complete sitemap enumeration (zero hits for `homemak`) plus the full A–Z index. Peel Region operates no homemaking or in-home personal support program. The nearest Region-operated service is the centre-based Bathing Assistance Program (record 4); in-home personal support in Peel routes through Ontario Health atHome (Mississauga Halton / Central West), which we already carry. Dispositions the `homemaking_support` cell.
SOURCE_SECTION: sitemap + A–Z enumeration

### 23. Residential care subsidy / domiciliary hostel — NOT PUBLISHED, unsettled
KIND: absence
CATCHMENT: Peel Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: n/a
COST: unknown — no per-diem published
ROUTE: unknown
URLS: http://peelregion.ca/sitemap.xml — LOADED-OK (zero hits for `domicil`, `hostel`, `residential-care`) · http://peelregion.ca/a-z — LOADED-OK (no such entry) · https://www.ontario.ca/document/ontario-works-policy-directives/611-persons-domiciliary-type-hostels — surfaced by search, NOT-LOADED
CONTACT: Peel Human Services 905-791-7800
CURRENCY_EVIDENCE: n/a
FINDER_CONFIDENCE: low
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: PHONE
RATIONALE: METHOD — complete sitemap enumeration plus the full A–Z index plus a targeted web search, all negative for Peel. OW Policy Directive 6.11 establishes the domiciliary-hostel per-diem framework province-wide and Ottawa publishes its equivalent ("Residential Services Homes"), so a Peel program probably exists but is simply not published on the public web. This is a NOT-PUBLISHED finding, NOT a verified programme absence — the brief's bar is not met by fetch alone. Needs a phone call to 905-791-7800 or a Peel council-report search. Leaves `residential_care_subsidy` UNDISPOSITIONED.
SOURCE_SECTION: sitemap + A–Z + web search

### 24. Peel Renovates — no live page on peelregion.ca
KIND: correction
CATCHMENT: Peel Region (Brampton, Caledon, Mississauga)
DISABILITY_HOOK: (from the 2017 brochure) "The Region of Peel is offering seniors, persons with disabilities, low to moderate income individuals and families; the opportunity to apply for homeowner funding to address safety and accessibility concerns."
AGES: not stated
COST: (2017 brochure) up to $15,000 per household per secondary reporting; income ≤$60,000 gross; home value caps Brampton $487,165 / Caledon $685,189 / Mississauga $546,203; own and live in the home ≥3 years; renovation needed in "accessibility, safety, structural, electrical, plumbing or heating"
ROUTE: the brochure's route `peelregion.ca/peelrenovates` now returns HTTP 404
URLS: https://peelregion.ca/peelrenovates — 404 · https://peelregion.ca/services/peel-renovates — 404 · https://peelregion.ca/housing-social-support/peel-renovates — 404 · https://peelregion.ca/services/second-unit-renovations — 403 (also 403 via r.jina.ai, which returned Peel's own "Access denied" page) · http://www7.mississauga.ca/Departments/Rec/older-adult/docs/Peel%20Renovates%20Homeowners'%20Renovation%20Assistance.pdf — LOADED-OK (HTTP 200, 159,158 bytes, pypdf; form stamp HUM-0510 17/12) · https://www.brampton.ca/EN/residents/Building-Permits/second-dwelling/Documents/Peel%20Renovates%20Financial%20Assistance.pdf — LOADED-OK (HTTP 200, 662,333 bytes, pypdf; form stamp HUM-0537 16/11) · http://peelregion.ca/sitemap.xml — LOADED-OK (zero `renovat` program hits in 3,349 URLs) · http://peelregion.ca/a-z — LOADED-OK (no entry)
CONTACT: 905-793-9200 (homeowner stream, per the 2017 brochure); 905-791-7800 ext. 8032 (second-unit stream, per the Brampton brochure)
CURRENCY_EVIDENCE: NONE CURRENT — the only descriptive documents are form-stamped 2017/12 and 2016/11 and are hosted on other municipalities' servers.
FINDER_CONFIDENCE: high that no live page exists; low on whether the program still runs
ALREADY_CARRIED: yes
SUGGESTED_DISPOSITION: PHONE
RATIONALE: Correction C1. Not a bare 404 — a 404 PLUS absence from a complete 3,349-URL sitemap PLUS absence from the A–Z index PLUS only 2017-dated off-site material. Toronto Renovates was discontinued for want of provincial funding, so the comparator is real. Per the brief's relaunch rule this is not yet proof the program ended, but the carried row must not assert a live route at peelregion.ca/peelrenovates. Call 905-793-9200 / 905-791-7800 to settle.
SOURCE_SECTION: sitemap + A–Z + web search + off-site PDF extraction

### 25. Canada HomeShare Peel — announced but ON HOLD
KIND: absence
CATCHMENT: Peel Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — matches "older adults who have a spare room with post-secondary students who need housing"; no disability relevance stated
AGES: older adults + post-secondary students
COST: not published
ROUTE: none currently
URLS: http://peelregion.ca/housing-social-support/canada-homeshare-peel — LOADED-OK · https://www.canadahomeshare.com/locations/regionofpeel#Join-Us — EXTRACTED-NOT-LOADED
CONTACT: none published on the Peel page
CURRENCY_EVIDENCE: Peel's own live page states the program "is currently on hold while organizers work toward implementation in Peel Region."
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: On hold by the Region's own statement, and no disability hook — an intergenerational student/senior housing match. Recorded so a later sweep does not re-find it as a live gap.
SOURCE_SECTION: sitemap /housing-social-support/ enumeration

### 26. Peel Water Bill Relief Program — no disability hook
KIND: absence
CATCHMENT: Peel Region water account holders
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Seniors, low-income residents, and extremely low water users facing increased water bills". I checked specifically: ODSP and disability status are NOT qualifying criteria.
AGES: seniors stream is 65+; low-income stream has no age test
COST: bill credits, not cash — 60% Year 1 (Apr 2024–Mar 2025), 40% Year 2 (Apr 2025–Mar 2026), 20% Year 3 (Apr 2026–Mar 2027); $10 minimum credit. Income limits $35,000 (1 person) rising to $52,500 + $2,500/person above 5.
ROUTE: https://peelregion.my.site.com/resident/s/water-bill-affordability or in person at a Service Peel counter; phone applications not accepted
URLS: http://peelregion.ca/services/water-bill-relief-program — LOADED-OK
CONTACT: 905-791-8711 — from the page
CURRENCY_EVIDENCE: Currently in its Year 3 window (Apr 2026–Mar 2027) with a published declining schedule.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income program with no disability hook — excluded by the brief's scope rule. Recorded so it is not re-found. Worth noting the program sunsets March 31, 2027.
SOURCE_SECTION: A–Z services index

### 27. Thrive Program (dementia, Community Access to Long-Term Care) — 65+ only
KIND: absence
CATCHMENT: Seniors Health and Wellness Village at Peel Manor, Brampton
DISABILITY_HOOK: "Cognitive impairment (CPS score of 2 or more) or diagnosis of dementia" — but gated at 65+
AGES: "65 years and older" — explicit minimum
COST: OHIP-insured primary care, neurobehavioural and geriatric services; the in-person Adult Day Services day fee applies
ROUTE: 905-791-6905 ext. 1691 or seniorsservices@peelregion.ca
URLS: http://peelregion.ca/services/dementia-program-seniors-living-community — LOADED-OK
CONTACT: 905-791-6905 ext. 1691; integratedcarereception@peelregion.ca; seniorsservices@peelregion.ca
CURRENCY_EVIDENCE: Live A–Z entry; described as part of the Government of Ontario's Community Access to Long-Term Care pilot.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Explicit 65+ minimum age puts it outside the V1 population bound. Recorded to stop a later sweep re-finding it. Useful contrast: this page states 65+ explicitly while Adult Day Services and Respite Care do not — which is why record 3 is flagged NEEDS-VERIFICATION rather than assumed seniors-only.
SOURCE_SECTION: A–Z services index
