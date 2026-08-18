# 03-CMSM family — structured extract (CMSM / Ontario Works discretionary-benefit surface)

Source files: findings/03_cmsm.md (845 lines), findings/03_cmsm_hunt.md (352 lines), findings/03_sub_housing.md (400 lines). Context only: inventory.md, city_benefits_picker.md.

---

### 1. Ontario Works Policies and Procedures directive layer (City of Toronto / TESS)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — it is an index of ~55 directives, not a benefit; the disability hooks live in the individual directives below
AGES: —
COST: n/a
ROUTE: TESS central intake 1-888-999-1142, 8:30 a.m.–4:30 p.m. Mon–Fri
URLS: https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/assistance-through-ontario-works/policies-and-procedures/ LOADED-OK (full A–U index); same via r.jina.ai LOADED-OK but SILENTLY TRUNCATED to A–I plus footer
CONTACT: TESS 1-888-999-1142; Application Support Centre 416-338-8888; Appeals Review Unit 416-397-0292
CURRENCY_EVIDENCE: index page last modified 2024-08-01 per City site-search API; site footer "© City of Toronto 1998 - 2026"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The directive layer itself is new to the inventory and is the source of every benefit record below.
SOURCE_SECTION: 03_cmsm.md §A0; 03_cmsm_hunt.md §1

### 2. TESS governing rule — discretionary benefits extend to ODSP recipients
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: "Discretionary benefits extend to both Ontario Works and ODSP recipients, plus beneficiaries under the Family Benefits Act and children receiving ODSP financial assistance."
AGES: —
COST: health-related discretionary benefits are "80/20 cost-sharing"
ROUTE: via OW caseworker; ODSP clients via ODSP caseworker for some benefits; non-recipients via Hardship Fund 416-338-8888
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: page last modified 2018-10-02 — STALE by eight years; structure mirrors regulation but dollar figures at risk
FINDER_CONFIDENCE: high on the rule, explicitly low on the dollar figures
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Changes who we tell about the whole TESS benefit menu — an operational fact absent from every consumer page.
SOURCE_SECTION: 03_cmsm.md §A0

### 3. Prescription Drugs / Medication Coverage (OW mandatory benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only in the mandatory-benefit enumeration on the Benefits directive; City benefits picker tags "Medication Coverage" as a disability benefit but the finder obtained no eligibility prose
AGES: —
COST: —
ROUTE: via OW caseworker
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: directive modified 2018-10-02 — STALE
FINDER_CONFIDENCE: medium (name only)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Named mandatory benefit with no local eligibility prose captured; enriches the discretionary_health_benefits cell once prose is obtained.
SOURCE_SECTION: 03_cmsm.md §A0 (mandatory benefits enumerated)

### 4. Vision care for dependent children (OW mandatory benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — enumeration only; the quoted text is a rate, not an eligibility test: "$39.15 for a periodic oculo-visual assessment … once every 24 months"
AGES: dependent children
COST: $39.15 per periodic oculo-visual assessment, once every 24 months
ROUTE: via OW caseworker
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: directive modified 2018-10-02 — STALE; finder flags $39.15 for re-verification against current provincial rate tables
FINDER_CONFIDENCE: high on the text, low on the amount's currency
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = current provincial rate table value for the oculo-visual assessment.
SOURCE_SECTION: 03_cmsm.md §A0

### 5. Dental care for dependent children (OW mandatory benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — name only in the mandatory enumeration
AGES: dependent children
COST: —
ROUTE: via OW caseworker
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: directive modified 2018-10-02 — STALE
FINDER_CONFIDENCE: medium (name only)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Distinct from Toronto Public Health Dental Care (carried) and from the Accerta emergency-dental stream; needs its own prose.
SOURCE_SECTION: 03_cmsm.md §A0

### 6. Diabetic and surgical supplies and dressings (OW mandatory benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — name only in the mandatory enumeration; medical-condition-linked by nature but no quoted eligibility test
AGES: —
COST: —
ROUTE: via OW caseworker; also listed as covered under the Extended Health Benefit
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: directive modified 2018-10-02 — STALE
FINDER_CONFIDENCE: medium (name only)
ALREADY_CARRIED: partial — the Medical Items row covers diabetic socks and CPAP consumables but not this benefit head
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Enriches the existing Toronto Medical Items row; no separate eligibility prose obtained.
SOURCE_SECTION: 03_cmsm.md §A0

### 7. Medical Transportation Benefit (OW mandatory benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: "Transportation that is reasonably required in any month for medical treatment" — including therapy/treatment from designated health professionals and "drug and alcohol recovery programs (e.g. Alcoholics Anonymous, Narcotics Anonymous)"; designated professionals include physicians, nurses, physiotherapists, psychologists, chiropractors and dentists
AGES: —
COST: monthly cost must be "$15 or more"; "Maximum: Cost of TTC Monthly Pass"
ROUTE: via OW caseworker; the trap: "If transportation needs are being met by another means such as employment benefits or issuance of TTC tokens, no additional funds will be issued"
URLS: https://www.toronto.ca/.../policies-and-procedures/medical-transportation/ LOADED-OK (slug guessed)
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: not separately audited in §Q; cap quoted from the live consumer page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Disability/medical-hooked, City-administered, Toronto catchment, real eligibility prose obtained from a City source.
SOURCE_SECTION: 03_cmsm.md §A0 and §K2; 03_cmsm_hunt.md §1

### 8. Assistive devices — ADP consumer contribution and assessment costs (OW mandatory benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: quoted scope is "ADP consumer contribution + assessment costs where no other funding exists" — device-linked, but no verbatim eligibility test captured beyond that
AGES: —
COST: the ADP consumer contribution (25% share) plus assessment costs
ROUTE: via OW caseworker; ADP application; "ADP could take up to six months to approve"
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK; https://www.toronto.ca/community-people/employment-social-support/health-support/medical-supplies-and-devices/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: Medical Items page modified 2026-06-30 (fresh); directive 2018-10-02 (stale)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partial — the Toronto Medical Items row exists but the ADP-topup mechanic is not modelled
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Enriches the existing Medical Items row with the ADP co-payment mechanic and the six-month timing.
SOURCE_SECTION: 03_cmsm.md §A0, §A2

### 9. Batteries and repairs for mobility devices (OW mandatory benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — name only in the mandatory enumeration; also listed as covered under the Extended Health Benefit
AGES: —
COST: —
ROUTE: via OW caseworker
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: directive modified 2018-10-02 — STALE
FINDER_CONFIDENCE: medium (name only)
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Explicitly disability-relevant line item on the Medical Items row; no eligibility prose captured.
SOURCE_SECTION: 03_cmsm.md §A0

### 10. Guide Dog Benefit (OW mandatory benefit) — $84/month
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: serves "clients, spouses, or dependants with disabilities who possess a specially trained dog"; the dog must be "certified for use as a guide, hearing or service dog by an accredited training facility" — NOT vision-only
AGES: —
COST: "An amount not exceeding $84 for the care of the guide dog", monthly, per dog, reviewed every 12 months; no receipts required
ROUTE: via OW caseworker
URLS: https://www.toronto.ca/.../policies-and-procedures/guide-dog-benefit/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: not separately dated; the $84 figure also appears in the 2018-10-02 Benefits directive and is flagged STALE in §Q
FINDER_CONFIDENCE: high on the eligibility, flagged on the amount
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Explicit disability eligibility prose from a City directive page; City's own picker tags it Disability.
SOURCE_SECTION: 03_cmsm.md §A0, §A8; city_benefits_picker.md (candidate list)

### 11. Employment start-up benefit (OW mandatory benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — generic employment start-up, no disability hook stated
AGES: —
COST: $500 full-time / $253 other, per person per 12 months
ROUTE: via OW caseworker
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: directive modified 2018-10-02 — STALE; amounts flagged for re-verification
FINDER_CONFIDENCE: high on the text, low on currency
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic income-based OW benefit with no disability hook — routing knowledge, not a row, per the disability-relevance inclusion rule.
SOURCE_SECTION: 03_cmsm.md §A0

### 12. Child Care Start-Up Costs (OW mandatory benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — name only; no disability hook stated
AGES: —
COST: —
ROUTE: via OW caseworker
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: Child Care Start-Up Costs directive modified 2018-03-20 — stale
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income OW benefit with no disability hook.
SOURCE_SECTION: 03_cmsm.md §A0, §Q

### 13. Transition Child Benefit (OW mandatory benefit) — $230/month
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — name and amount only; no disability hook
AGES: dependent children
COST: $230/month per dependent child
ROUTE: via OW caseworker
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: directive modified 2018-10-02 — STALE; $230 flagged for re-verification
FINDER_CONFIDENCE: high on the text, low on currency
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income child benefit with no disability hook; City's picker also lists it under OUT.
SOURCE_SECTION: 03_cmsm.md §A0

### 14. Emergency Dental for Adults (TESS, administered by Accerta)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: covers "adults in receipt of Ontario Works (OW) Emergency Assistance (EA) and dependents 18 years and older of Ontario Disability Support Program (ODSP) clients" — the ODSP adult-dependant clause is the disability hook
AGES: adults 18+
COST: free to client; "Only six Intraoral radiographs will be considered in 12 consecutive months"; restorative trauma coverage "only when treatment is rendered within 30 days"; root canals excluded for molars; lab fees included in the listed fees
ROUTE: no application — "Eligibility records for each OW, EA and ODSP clients and his/her dependents are provided to Accerta on a daily basis"; coverage is automatic on becoming eligible
URLS: https://www.toronto.ca/.../policies-and-procedures/dental-services/ LOADED-OK; https://www.toronto.ca/community-people/employment-social-support/health-support/eligible-emergency-dental-procedures/ LOADED-OK
CONTACT: 1-888-999-1142; Accerta (AccertaClaim Servicorp Inc.)
CURRENCY_EVIDENCE: not separately dated in §Q
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no — inventory carries only "Toronto Public Health Dental Care", a different program
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Real City eligibility prose with an explicit ODSP-dependant hook; distinct from the carried TPH dental row.
SOURCE_SECTION: 03_cmsm.md §A6, §K1; 03_cmsm_hunt.md §1, §7

### 15. Dentures Coverage (TESS) — OW and ODSP recipients
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: "Two groups qualify: recipients of 'Ontario Works (OW)' and 'Ontario Disability Support Program (ODSP)' for denture procedures. Emergency dental procedures are available to 'Ontario Works' recipients only."
AGES: adults
COST: complete upper $469; complete lower $577; partial upper $482; partial lower $506; replacement once per 5-year period; repairs "limited to $88.00 per denture per 12 consecutive months"; relines "limited to once every 36 months"
ROUTE: via OW/ODSP caseworker; GAP — "the page gives no way to find a participating dentist"
URLS: https://www.toronto.ca/community-people/employment-social-support/health-support/eligible-emergency-dental-procedures/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: not separately dated in §Q
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Explicit ODSP eligibility, named amounts, City source — a disability-hooked income-based benefit.
SOURCE_SECTION: 03_cmsm.md §K1

### 16. Prosthetic appliances (OW discretionary benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named in the City's discretionary enumeration ("prosthetic appliances and vision care for adults") and in the Don Valley Legal third-party list ("prosthetic devices and hearing aids"); no City eligibility test captured
AGES: adults
COST: —
ROUTE: via OW caseworker (discretionary, subject to Director authorization for anything beyond the listed set)
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK; https://www.donvalleylegal.ca/blog/discretionary-benefits-for-recipients-of-ontario-works-and-ontario-disability-support-program/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: directive 2018-10-02 STALE; Don Valley post dated 2023-04-18
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: partial — Medical Items row covers breast prostheses
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Disability-relevant discretionary head with no City eligibility prose; enriches the Medical Items row.
SOURCE_SECTION: 03_cmsm.md §A0, §A10

### 17. Vision care for adults / Eyeglasses Coverage (OW discretionary benefit) — City Optical vendor
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE for the benefit head itself; the operational prose captured is routing, not eligibility: eyeglasses for OW recipients through contracted vendor City Optical, and "applications accepted for ODSP dependent adults"
AGES: adults
COST: —; Extended Health Benefit separately covers "Routine eye examinations once in every 24 month period"
ROUTE: via OW caseworker; contracted vendor City Optical 905-713-4033
URLS: https://www.toronto.ca/community-people/employment-social-support/health-support/medical-supplies-and-devices/ LOADED-OK; benefits-mandatory-and-discretionary directive LOADED-OK
CONTACT: City Optical 905-713-4033
CURRENCY_EVIDENCE: Medical Items page modified 2026-06-30 — fresh
FINDER_CONFIDENCE: high on the vendor route, medium on eligibility
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = the City's own eligibility prose for adult vision care (ODSP-dependant scope), which the finder never obtained.
SOURCE_SECTION: 03_cmsm.md §A0, §A2, §A9; city_benefits_picker.md

### 18. Vocational training and retraining (OW discretionary benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — name only in the discretionary enumeration
AGES: —
COST: —
ROUTE: via OW caseworker
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: directive modified 2018-10-02 — STALE
FINDER_CONFIDENCE: medium (name only)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic employment/training benefit with no disability hook stated.
SOURCE_SECTION: 03_cmsm.md §A0

### 19. Travel and transportation for non-health purposes (OW discretionary benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — third-party enumeration only: "Travel and transportation for non-health purposes, including funeral attendance"; also "employment-related expenses including clothing, grooming, safety equipment, necessary transportation" and "Child care costs for medical appointments"
AGES: —
COST: —
ROUTE: via OW caseworker
URLS: https://www.donvalleylegal.ca/blog/discretionary-benefits-for-recipients-of-ontario-works-and-ontario-disability-support-program/ LOADED-OK; City directive LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: Don Valley post dated 2023-04-18; City directive 2018-10-02
FINDER_CONFIDENCE: medium — third-party source
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: No disability hook of its own, but "child care costs for medical appointments" is caregiver-relevant detail that enriches the discretionary menu.
SOURCE_SECTION: 03_cmsm.md §A0, §A10

### 20. Moving costs (OW discretionary benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — name only in the discretionary enumeration; storage fees also named by Don Valley Legal
AGES: —
COST: —; the Housing Stabilization Fund separately covers moving costs within Ontario with published caps
ROUTE: via OW caseworker
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: directive modified 2018-10-02 — STALE
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: partial — overlaps the carried Housing Stabilization Fund row
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income benefit, no disability hook; overlaps a carried row.
SOURCE_SECTION: 03_cmsm.md §A0, §A10

### 21. Funeral and Burial Assistance (TESS)
KIND: program
CATCHMENT: City of Toronto (deceased Toronto residents)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE for disability — eligibility is estate-based, not status-based: "Employment and Social Services provides financial assistance on behalf of deceased Toronto residents who do not have sufficient funds in their estate to fully cover the cost of a basic funeral, burial and/or cremation"
AGES: any
COST: "cost of a funeral and burial and the extraordinary costs of transporting a deceased person"; no cap published on the page loaded — detail sits behind a collapsed accordion
ROUTE: "Applications for this assistance are processed through the Application Support Centre" — 416-338-8888 (option 4)
URLS: https://www.toronto.ca/.../policies-and-procedures/funerals-and-burials/ LOADED-OK (partial; accordion NOT expanded — NEEDS BROWSER)
CONTACT: 416-338-8888 option 4
CURRENCY_EVIDENCE: page last modified 2024-01-25 — recent
FINDER_CONFIDENCE: medium-high on the estate rule, low on amounts
ALREADY_CARRIED: no — but Halton ships the equivalent (prog_halton_funeral_burial), so this is a symmetry gap
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Not restricted to social assistance recipients — an end-of-life answer a caregiver of a disabled adult needs, and a cross-area symmetry gap.
SOURCE_SECTION: 03_cmsm.md §A0, §A5; city_benefits_picker.md

### 22. Special Services, Items and Payments (OW open-ended discretionary category)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE from the City — third-party enumeration (Don Valley Community Legal Services) lists "chiropractor services, certification by qualified medical doctors/psychologists, costs of completing medical forms not covered by OHIP, replacement/repair of essential furniture/appliances, replacement/repair of smoke alarms/batteries, electric breast pumps, and baby supplies"; the City directive text is "Any other special service, item or payment in addition to those" listed, which "must be authorized by Director"
AGES: —
COST: —
ROUTE: via OW caseworker; Director authorization required
URLS: https://www.donvalleylegal.ca/blog/discretionary-benefits-for-recipients-of-ontario-works-and-ontario-disability-support-program/ LOADED-OK; https://www.toronto.ca/.../policies-and-procedures/special-services-items/ 404
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: Don Valley post dated 2023-04-18
FINDER_CONFIDENCE: medium — third-party source, not the City's own directive text
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether the City ever publishes the directive text; site-search shows it does not (see the Special Services Items absence record).
SOURCE_SECTION: 03_cmsm.md §A0, §A10, §Q1

### 23. Newborn Child Allowance (OW discretionary benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — name only in the discretionary enumeration
AGES: newborns
COST: —
ROUTE: via OW caseworker
URLS: https://www.toronto.ca/.../policies-and-procedures/benefits-mandatory-and-discretionary/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: Newborn Child Allowance directive last modified 2024-01-08 — recent
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income benefit with no disability hook; City picker also lists it under OUT.
SOURCE_SECTION: 03_cmsm.md §A0, §Q

### 24. Special Diet Allowance (locally administered)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: medical-condition gated by design; the finder captured the certifier list and cap rather than a verbatim condition test — certifiers are physicians (CPSO), Registered Nurses in the Extended Class, Registered Dietitians, Registered Midwives and Traditional Aboriginal Midwives (lactation only)
AGES: —
COST: "The maximum cumulative Special Diet Allowance is $250 per month" across multiple qualifying conditions; reviewed "at least once every 12 months"
ROUTE: via OW caseworker with a completed schedule form
URLS: https://www.toronto.ca/.../policies-and-procedures/special-diet/ LOADED-OK; schedule PDF https://www.toronto.ca/wp-content/uploads/2017/11/99ad-special-diet-schedule-2014-tess.pdf NOT LOADED
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: not separately dated in §Q; the schedule PDF is a 2014 form uploaded 2017
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Medical-condition-gated benefit with the local certifier list and $250 cap — the useful local facts on a provincial benefit.
SOURCE_SECTION: 03_cmsm.md §A7; city_benefits_picker.md

### 25. Extended Health Benefit / Extended Employment Health Benefit
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: "Eligible for social assistance in the month preceding application"; "Left social assistance system with income (any source)"; "Cost of the requested health benefit exceeds the amount of excess income" — health-cost-gated rather than disability-gated
AGES: —
COST: covers prescription drugs, vision care for dependent children, diabetic/surgical supplies and dressings, medical transportation over $15, ADP co-payments and assessments, mobility device batteries and repairs, "Routine eye examinations once in every 24 month period"
ROUTE: via TESS application after leaving OW
URLS: https://www.toronto.ca/.../policies-and-procedures/extended-health-benefit/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: page last modified 2024-01-10 — recent
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Income-based with a health-cost hook covering ADP co-payments and mobility-device repairs; classic "nobody told me" benefit when a caregiver starts working.
SOURCE_SECTION: 03_cmsm.md §A9; city_benefits_picker.md

### 26. Cooling Devices / free portable air conditioner (TESS)
KIND: program
CATCHMENT: Toronto residents
DISABILITY_HOOK: "Portable air conditioner units for qualifying medical conditions (cancer, COPD, HIV, dialysis patients, etc.)"
AGES: —
COST: "In 2026, eligible residents will receive a portable air conditioner unit purchased and installed by the City of Toronto through our delivery partner. There is no cost to the resident." Eligible once every four years
ROUTE: requests accepted May 1 – July 31, 2026 (hard seasonal window); OW/ODSP recipients via caseworker; low-income non-recipients call 416-338-8888 (option 3)
URLS: https://www.toronto.ca/community-people/employment-social-support/health-support/medical-supplies-and-devices/ LOADED-OK; https://cela.ca/wp-content/uploads/2023/07/OW-ODSP-Cooling-Devices.pdf 403
CONTACT: 416-338-8888 option 3
CURRENCY_EVIDENCE: page states "Information current as of June 30, 2026", names a 2026 intake window with 2026 dates; site-search modified 2026-06-30
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no — buried inside the carried Medical Items page
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Explicit medical-condition eligibility, free, date-bounded, once-every-four-years — the finder's "most valuable single find".
SOURCE_SECTION: 03_cmsm.md §A1

### 27. Toronto Medical Items, Devices and Supplies (TESS) — menu depth
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: "People receiving Ontario Works Assistance or Ontario Disability Support Program (ODSP) can apply"; hard exclusion "No funding available for persons in institutions (long-term care, jails, group homes, etc.)"
AGES: incontinence supplies NOT covered for dependent children under 18 — "Toronto Employment & Social Services does not cover the cost of incontinence supplies for dependent children under 18", with an explicit redirect to Easter Seals Ontario
COST: blood pressure monitors every 2 years; breast prostheses every 2 years (ADP 100% for social assistance recipients, 75% otherwise, TESS covers the other 25%); compression stockings two pairs every six months (20–40 mmHg); foot orthotics every 3 years; hearing aids every 5 years; mastectomy bras every 12 months; medical alert bracelet every 2 years; wigs one annually; diabetic socks every 6 months; CPAP tubing/filters every 6 months, masks annually; temporary ostomy supplies up to 6 months
ROUTE: OW/ODSP via caseworker; low-income non-recipients route to the Hardship Fund; non-coverage — "TESS will not pay for the fitting fees" (braces/splints), "TESS does not pay for ceiling track lifts"
URLS: https://www.toronto.ca/community-people/employment-social-support/health-support/medical-supplies-and-devices/ LOADED-OK
CONTACT: 416-338-8888
CURRENCY_EVIDENCE: modified 2026-06-30 — fresh; trust the caps
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes — "Toronto Medical Items, Devices and Supplies (TESS)"
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Adds the caps, frequencies, institutional exclusion and named non-coverage to a row we already ship.
SOURCE_SECTION: 03_cmsm.md §A2

### 28. Emergency Energy Fund (EEF)
KIND: program
CATCHMENT: low-income Toronto residents
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — no disability hook of its own; the operational fact is the exclusion: those on OW/ODSP "should speak to their caseworker about program benefits that may cover these types of arrears" rather than apply through EEF, so EEF is the only route for a low-income disabled household NOT on OW/ODSP
AGES: —
COST: no published cap found
ROUTE: call Neighbourhood Information Post at 647-727-8988, 9 a.m.–4:30 p.m. Mon–Fri
URLS: https://www.toronto.ca/.../policies-and-procedures/emergency-energy-fund-eef/ LOADED-OK; https://www.toronto.ca/community-people/employment-social-support/housing-support/financial-support-for-homeowners/ LOADED-OK
CONTACT: Neighbourhood Information Post 647-727-8988
CURRENCY_EVIDENCE: live directive page; currently listed on the homeowners support page (mod. 2026-03-23)
FINDER_CONFIDENCE: high on the facts; finder itself rates medium on whether it is a disability row vs routing knowledge
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Borderline — generic low-income with no disability hook, but the OW/ODSP exclusion rule is itself the answer; settling fact = whether the project counts an exclusion rule as a disability hook.
SOURCE_SECTION: 03_cmsm.md §A3

### 29. Neighbourhood Information Post
KIND: provider
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as the City's contracted intake for the Emergency Energy Fund
AGES: —
COST: n/a
ROUTE: 647-727-8988, 9 a.m.–4:30 p.m. Mon–Fri
URLS: https://www.toronto.ca/.../policies-and-procedures/emergency-energy-fund-eef/ LOADED-OK
CONTACT: 647-727-8988
CURRENCY_EVIDENCE: live City directive page naming it
FINDER_CONFIDENCE: high on the role, nothing else researched
ALREADY_CARRIED: no — finder explicitly flags it is not in the inventory
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether the agency has any disability-specific service beyond acting as EEF intake.
SOURCE_SECTION: 03_cmsm.md §A3

### 30. Ontario Works Home Energy Conservation Costs
KIND: program
CATCHMENT: City of Toronto OW recipients who are homeowners
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — no disability hook; OW status only
AGES: —
COST: "a one-time payment of up to $50" for caulking, weather-stripping, pipe insulation, shower flow restrictors; receipts plus proof of responsibility for the utility bill required
ROUTE: via OW caseworker
URLS: https://www.toronto.ca/community-people/employment-social-support/housing-support/financial-support-for-homeowners/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: parent page modified 2026-03-23
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income OW reimbursement with no disability hook.
SOURCE_SECTION: 03_cmsm.md §A4

### 31. Ontario Works Home Safety Costs
KIND: program
CATCHMENT: City of Toronto OW recipients who are homeowners
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — no disability hook; OW status only
AGES: —
COST: "up to $25 per family for a smoke alarm", "up to $50 per family for a carbon monoxide detector"
ROUTE: via OW caseworker
URLS: https://www.toronto.ca/community-people/employment-social-support/housing-support/financial-support-for-homeowners/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: parent page modified 2026-03-23
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income OW reimbursement with no disability hook.
SOURCE_SECTION: 03_cmsm.md §A4

### 32. Toronto Hardship Fund — eligibility depth
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: "If you are receiving Ontario Works (OW) or Ontario Disability Support Program (ODSP)" request help through your caseworker; non-recipients "can call 416-338-8888 to apply for help"; covers "special health-related items"
AGES: —
COST: amounts and frequency limits NOT published on the directive page
ROUTE: OW/ODSP via caseworker; everyone else 416-338-8888
URLS: https://www.toronto.ca/.../policies-and-procedures/hardship-fund/ LOADED-OK
CONTACT: 416-338-8888
CURRENCY_EVIDENCE: live directive page
FINDER_CONFIDENCE: high on eligibility, absent on amounts
ALREADY_CARRIED: yes — "Toronto Hardship Fund"
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Adds the three-group eligibility rule (OW, ODSP, and neither) to a carried row.
SOURCE_SECTION: 03_cmsm.md §N2

### 33. Housing Stabilization Fund — caps and ODSP route depth
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: "ODSP clients contact their ODSP caseworker for assessment or referral"; OW and Emergency Assistance clients go through their OW caseworker; also open to migrants in Canada under emergency humanitarian authorization receiving EA
AGES: —
COST: annual maximums per household — singles/couples $1,600; families with dependent adults $2,000; families with children $3,000; temporary care $560 per child
ROUTE: via OW or ODSP caseworker; covers last month's rent (within Ontario), rental arrears (requires an ongoing pay-direct arrangement), energy arrears for gas/hydro/fuel, moving costs within Ontario, items to establish residence (furniture), bed and encasement purchases, and bed bug treatment-related furniture replacement "once in a 24 month period"
URLS: https://www.toronto.ca/.../policies-and-procedures/housing-stabilization-fund/ LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: directive modified 2025-04-11 — recent, trust the caps
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes — "Housing Stabilization Fund"
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Adds the ODSP route and the published caps to a carried row.
SOURCE_SECTION: 03_cmsm.md §N1

### 34. Temporary Care Assistance (kinship-caregiver benefit)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE for disability — the load-bearing rule is caregiver-financial: "Eligibility for Temporary Care Assistance is based on the circumstances of the child(ren) and is not impacted by the financial situation of the adult"; other conditions — "The child resides with an adult who does not have a legal obligation to support the child"; "The child is expected to return to reside with his or her natural parent at the earliest opportunity"; "No parent or other person with a legal obligation to support the child is able to care for the child"; child's assets ≤ $500; not receiving compensation under child protection legislation
AGES: children
COST: first child $274/month, each additional child $224/month, plus Special Diet Allowance up to $250 if medically approved
ROUTE: apply to "the administrator for the geographic area where the adult resides" — i.e. TESS
URLS: https://www.toronto.ca/.../policies-and-procedures/temporary-care-assistance/ LOADED-OK (slug guessed)
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: page last modified 2018-10-01 — STALE; "the $274 / $224 amounts are eight years old and almost certainly superseded"
FINDER_CONFIDENCE: high on the rules, explicitly low on the amounts
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: High caregiver relevance (grandparent caring for a disabled child, not income-tested) but the amounts are eight years stale — settling fact = current provincial rate table.
SOURCE_SECTION: 03_cmsm.md §K3, §Q

### 35. AccertaClaim Servicorp Inc. (Accerta)
KIND: provider
CATCHMENT: City of Toronto (TESS dental administration)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named as administrator only: "The program is administered by AccertaClaim Servicorp Inc. (Accerta)"
AGES: —
COST: n/a
ROUTE: no client-facing application; eligibility records transmitted daily by the City
URLS: https://www.toronto.ca/.../policies-and-procedures/dental-services/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: live City directive page
FINDER_CONFIDENCE: high on the role
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: A claims administrator with no client-facing intake — model as an attribute of the dental rows, not a provider row.
SOURCE_SECTION: 03_cmsm.md §A6

### 36. City Optical (TESS contracted eyewear vendor)
KIND: provider
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named as the contracted vendor for OW eyeglasses
AGES: —
COST: n/a
ROUTE: 905-713-4033
URLS: https://www.toronto.ca/community-people/employment-social-support/health-support/medical-supplies-and-devices/ LOADED-OK
CONTACT: 905-713-4033
CURRENCY_EVIDENCE: page modified 2026-06-30 — fresh
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Private vendor, not a program — but the vendor name and number are the operational route for the eyeglasses benefit.
SOURCE_SECTION: 03_cmsm.md §A2

### 37. Easter Seals Ontario (City-named redirect for children's incontinence supplies)
KIND: provider
CATCHMENT: Ontario
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE in this file — named only as the City's explicit redirect where "Toronto Employment & Social Services does not cover the cost of incontinence supplies for dependent children under 18"
AGES: under 18
COST: —
ROUTE: referral from the City's Medical Items page
URLS: https://www.toronto.ca/community-people/employment-social-support/health-support/medical-supplies-and-devices/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: naming page modified 2026-06-30
FINDER_CONFIDENCE: high that the City names it
ALREADY_CARRIED: no (provincial charity; likely carried elsewhere in Layer 1)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Provincial, not local — but the City-published redirect is the answer to a real dead end and belongs on the Medical Items row.
SOURCE_SECTION: 03_cmsm.md §A2, §O1

### 38. Toronto Employment & Social Services — 15 named offices
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — office network, not a benefit
AGES: —
COST: n/a
ROUTE: central intake 1-888-999-1142; Application Support Centre 416-338-8888; Appeals Review Unit 416-397-0292
URLS: https://www.toronto.ca/community-people/employment-social-support/employment-support/toronto-employment-and-social-services-locations/ LOADED-OK
CONTACT: Attwell 220 Attwell Dr. M9W 6T9 416-392-6400 · Beaches 1631 Queen St. E. M4L 1G4 416-392-3200 · Bridlewood 2900 Warden Ave. Unit 225 M1W 2S8 416-397-1100 · Dufferin 900 Dufferin St. Unit 219 M6H 4A9 416-397-7800 · Golden Mile 1880 Eglinton Ave. E. Unit 139 M1L 2L1 416-392-3400 · Lawrence Square 700 Lawrence Ave. W. Suite 330 East Tower M6A 3B3 416-392-6500 · Malvern 325 Milner Ave. 9th Floor M1B 5N1 416-397-1000 · North York 5100 Yonge St. M2N 5V7 416-392-2850 · Rexdale 21 Panorama Crt. Suite 21 2nd Floor M9V 4E3 416-392-2644 · Scarborough Village 3660 Kingston Rd. Unit K1 M1M 1R9 416-392-2800 · The Queensway 779 The Queensway M8Z 1N4 416-392-6550 · Wellesley Place 111 Wellesley St. E. M4Y 3A7 416-392-5300 · Yonge Eglinton 150 Eglinton Ave. E. Suite 900 M4P 3E2 416-397-1800 · Yorkgate 1 York Gate Blvd. Unit 108 B M3N 3A1 416-397-9450 · York Humber 605 Rogers Rd. Unit C2 M6M 1B9 416-392-6200
CURRENCY_EVIDENCE: live City locations page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partial — the organisation is carried; the 15 offices are not
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Settles the cmsm_social_services_office cell with named, addressed, phoned offices.
SOURCE_SECTION: 03_cmsm.md §B

### 39. Homemakers and Nurses Services (HMNS) — City of Toronto
KIND: program
CATCHMENT: must reside in Toronto
DISABILITY_HOOK: "18 years of age or over (priority is given to applicants who are seniors)" AND "Have a physical disability or mental condition that a physician confirms, in writing, is not expected to improve" (or be 65+ with sustained/periodic impairment), AND be unable to perform homemaking tasks needed for independence and health, AND "Have limited income and limited liquid assets, as determined by a financial assessment", AND be unable to access homemaking help through other sources
AGES: 18+ — under-65 adults with a permanent disability explicitly in scope despite the page living in the seniors section
COST: subsidised; subsidy approval is a step in the intake sequence; waitlist exists; funded line $4,240K in 2026, 2027 and 2028 (flat)
ROUTE: call 416-392-8579 → phone screening → home visit for assessment → subsidy approval → agency assignment; also 311 / ltc-comm@toronto.ca; exclusions — must "Live in self-contained housing (excludes shelters, rooming houses, retirement homes)", home must not pose environmental risks to service providers, requires stable medical/mental health status and treatment compliance
URLS: https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-health-services/homemakers-and-nurses-services/ LOADED-OK
CONTACT: 416-392-8579; 311; ltc-comm@toronto.ca
CURRENCY_EVIDENCE: page modified 2026-01-21 — fresh; SSLTC 2026 budget note gives $4,240K, "2,200+ clients", 95% satisfaction vs "Over 85%" target; corroborated by a 211 Ontario record and by VHA Home HealthCare describing itself as an HMNS delivery agency; independently listed as a disability service on the City's City Services for People with Disabilities index
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no — settles the homemaking_support cell
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Explicit physician-confirmed disability criterion, 18+, Toronto-only, City-run, funded and measured — a clean in-scope find.
SOURCE_SECTION: 03_cmsm.md §C, §J6, §R

### 40. VHA Home HealthCare (named HMNS delivery agency)
KIND: provider
CATCHMENT: Toronto (HMNS delivery)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as corroboration that it describes itself as an HMNS delivery agency
AGES: —
COST: —
ROUTE: assigned by the City after HMNS subsidy approval
URLS: — (no URL recorded by the finder)
CONTACT: —
CURRENCY_EVIDENCE: cited as corroborating evidence for the HMNS find, undated
FINDER_CONFIDENCE: low — mentioned in passing
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether VHA is one of a named set of HMNS contracted agencies the City publishes, which would make the delivery agencies enumerable.
SOURCE_SECTION: 03_cmsm.md §C (currency evidence)

### 41. Habitat Services (Mental Health Program Services of Metropolitan Toronto)
KIND: program
CATCHMENT: "City of Toronto"
DISABILITY_HOOK: eligibility is "for individuals needing housing, with low-income and mental health issues" (Toronto Central Healthline); mission "improve, preserve, and increase deeply affordable housing for tenants marginalized by poverty and their mental health status"
AGES: "adults" — no published age floor; UNSETTLED
COST: resident pays operator directly by income source — ODSP $543.30/month, OW $356.72/month, other income a percentage of income; "Tenants who are ineligible for subsidy will pay an individual rent negotiated with the home Owner/Operator"; Habitat pays owners a per diem scaled to the tenant's income; the resident never receives cash
ROUTE: "All referrals to Habitat-funded housing must be made through The Access Point office… or you can make a self-referral"; Intake Worker → Referral/Community Liaison Worker matches to a vacancy → owner interview and house visit → both sides decide; applications older than one year must be resubmitted
URLS: https://habitatservices.org/ LOADED-OK via WebFetch, 403 via r.jina.ai (openresty WAF), body pulled via WordPress REST API; https://www.torontocentralhealthline.ca/displayService.aspx?id=195596 LOADED-OK
CONTACT: Habitat Services (416) 537-2721, info@habitatservices.org, intake address 301-2238 Dundas St W, Toronto M6R 3A9, Mon–Fri 8:30–4:30; The Access Point 416-640-1934
CURRENCY_EVIDENCE: Healthline record "Last Updated: May 22, 2026"; Habitat page modified timestamps 2024-02-07 to 2024-08-12; site says "Serving the Community Since 1987" with 2025 copyright
FINDER_CONFIDENCE: high on the entity; high on it being the City's residential care subsidy after sub-agent 1 (City glossary quote), medium before
ALREADY_CARRIED: no — settles the residential_care_subsidy cell
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Explicit mental-health disability hook, Toronto catchment, City-contracted, with published per-diem and rent mechanics.
SOURCE_SECTION: 03_cmsm.md §D, §O2; 03_sub_housing.md Q5

### 42. Habitat Services Program — the City's own glossary definition (settles the cell)
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a definitional entry: "Habitat Services Program — Coordinates onsite housing support services and subsidies to tenants in qualified boarding homes through contracts with mainly private market landlords. Regular monitoring ensures compliance with the contract and its associated standards."
AGES: —
COST: n/a
ROUTE: n/a
URLS: https://www.toronto.ca/wp-content/uploads/2019/10/9522-housing-homlessness-services-glossary.pdf LOADED-OK (17pp, "2019 Housing + Homelessness Service Glossary"); linked from https://www.toronto.ca/.../housing-stability-service-system-map-and-terms/ mod 2025-12-22
CONTACT: —
CURRENCY_EVIDENCE: glossary content dated 2019; the page linking it modified 2025-12-22; City site-search for "Habitat Services" returns exactly 2 hits, both these pages
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Corrects the §D uncertainty — Toronto runs no separate City-branded domiciliary hostel program; it delegated the function to Habitat by contract.
SOURCE_SECTION: 03_cmsm.md §O2; 03_sub_housing.md Q5, §4.0

### 43. The Access Point (Toronto Mental Health and Addictions Access Point)
KIND: provider
CATCHMENT: "Port Union Road to Highway 427 eastward, Steeles Avenue to the lakefront"
DISABILITY_HOOK: must be "14 years of age or older" and "have mental health and /or addictions problems that are seriously affecting their lives"; supportive-housing applicants "must be 16+ years old and qualify for housing subsidies under Ministry of Health criteria"
AGES: 14+ generally; 16+ for supportive housing
COST: free
ROUTE: online form https://hub.theaccesspoint.ca/referralForm_0.php or paper form; "If you are found to be eligible, you will be placed on the waitlist for the service(s) requested"; receives referrals from over 100 sources including hospitals, community mental health agencies and shelters; self-referral permitted
URLS: https://www.theaccesspoint.ca/ LOADED-OK; https://theaccesspoint.ca/about/ LOADED-OK; /eligibility 404; /housing 404
CONTACT: (416) 640-1934 / 1-888-640-1934 / fax (416) 499-9716 / 145 Front St East Unit 301, Toronto M5A 1E3; info@theaccesspoint.ca
CURRENCY_EVIDENCE: "Access Point Program Brochure" uploaded 2025/04 (https://theaccesspoint.ca/wp-content/uploads/2025/04/Access-Point-Program-Brochure.pdf)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Explicit mental-health eligibility, age 14+ makes it in-scope for youth, and it is the single door to Habitat, ICM, ACTT and supportive housing.
SOURCE_SECTION: 03_cmsm.md §D; 03_sub_housing.md Q5

### 44. Services reachable only through The Access Point (ICM, ACTT, MH Supportive Housing, Substance Use Housing, MH and Justice Housing)
KIND: depth
CATCHMENT: Toronto (Access Point catchment)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE per stream — enumerated as "Intensive Case Management (incl. Early Intervention in Psychosis); Assertive Community Treatment Teams (ACTT); Mental Health Supportive Housing Program (group homes, boarding homes, independent); Problematic Substance Use Housing Program; Mental Health and Justice Housing Program"
AGES: 14+ / 16+ for housing
COST: free
ROUTE: The Access Point single application and intake assessment
URLS: https://theaccesspoint.ca/about/ LOADED-OK
CONTACT: 416-640-1934
CURRENCY_EVIDENCE: 2025/04 brochure
FINDER_CONFIDENCE: high that the streams exist; no per-stream eligibility prose
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Five named mental-health service streams behind one door — enriches the Access Point row rather than becoming five rows without prose.
SOURCE_SECTION: 03_cmsm.md §D

### 45. Cota — Boarding Home Site Support Program
KIND: provider
CATCHMENT: Toronto (some Habitat-funded homes)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as the agency delivering the Boarding Home Site Support Program in some Habitat-funded homes
AGES: —
COST: —
ROUTE: via Habitat-funded home tenancy
URLS: https://habitatservices.org/ LOADED-OK (via WP REST API)
CONTACT: —
CURRENCY_EVIDENCE: Habitat "On-site Housing Support" page modified 2024-08-09
FINDER_CONFIDENCE: medium — named in passing
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether Cota has Toronto disability programs of its own beyond this contract role.
SOURCE_SECTION: 03_cmsm.md §O2; 03_sub_housing.md Q5

### 46. Habitat Services on-site Housing Support Program
KIND: depth
CATCHMENT: 10 boarding homes and 15 self-contained apartments among Habitat sites
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — tied to Habitat tenancy; "Tenant participation… is voluntary"
AGES: adults
COST: free to tenants
ROUTE: automatic by site; teams of two or more Housing Support Workers; community-development model plus "some individual support to tenants who do not have case managers"
URLS: https://habitatservices.org/ LOADED-OK
CONTACT: (416) 537-2721
CURRENCY_EVIDENCE: page modified 2024-08-09; program running "since 1999"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Enriches the Habitat row rather than standing alone.
SOURCE_SECTION: 03_sub_housing.md Q5

### 47. Habitat tenancy trap — tenant of the owner/operator, not Habitat
KIND: correction
CATCHMENT: Habitat-funded homes, Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a rights fact: "Tenants living in Habitat-funded homes are Tenants of the owner/operator (not Habitat Services). The owner/operator is your landlord." They hold "rights under the Residential Tenancies Act (RTA)"
AGES: —
COST: n/a
ROUTE: each home has an assigned Residential Services Inspector (RSI) as the tenant's point of contact; Tenant Complaint Procedure p.10 of the Habitat Tenant Guide; Boarding Home Staff Code of Conduct p.9; Tenant House Meetings at least quarterly; LTB 416-645-8080
URLS: https://habitatservices.org/ LOADED-OK
CONTACT: LTB 416-645-8080
CURRENCY_EVIDENCE: Habitat "Tenants" page modified 2024-08-12
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Changes the answer given to a family about who the landlord is and what rights apply.
SOURCE_SECTION: 03_cmsm.md §O2; 03_sub_housing.md Q5

### 48. Rent-Geared-to-Income Priority Access — priority rules depth
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: the only health-based priority is Terminally Ill — applicant "must be in the care of a physician that has provided a diagnosis for the terminal illness and will confirm that your life expectancy is less than two years"
AGES: youth priority applies at 16 or 17 as head of household
COST: n/a
ROUTE: Request for Priority form with physician verification through MyAccesstoHousingTO
URLS: https://www.toronto.ca/community-people/employment-social-support/housing-support/rent-geared-to-income-subsidy/rent-geared-to-income-priority-access/ LOADED-OK; https://www.toronto.ca/community-people/housing-shelter/access-community-housing/rent-geared-to-income-subsidy/rent-geared-to-income-priority-access/ HTTP 200 mod 2026-04-13; SPP form https://www.toronto.ca/wp-content/uploads/2025/09/8ea6-Request-for-Special-Priority.pdf-UPDATED09.2025.pdf REFERENCED NOT LOADED
CONTACT: —
CURRENCY_EVIDENCE: page modified 2026-04-13; SPP form stamped UPDATED09.2025
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes — "Access to Housing (RGI / MyAccesstoHousing)"
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Adds the seven priority categories and the accessibility-provision distinction to a carried row.
SOURCE_SECTION: 03_cmsm.md §E; 03_sub_housing.md §4.6

### 49. RGI accessibility provisions — modified unit / additional bedroom medical request
KIND: depth
CATCHMENT: City of Toronto RGI applicants
DISABILITY_HOOK: applicants seeking "a modified unit (an accessible unit) or an additional bedroom" need medical/professional documentation — Medical Request forms for Modified Units or Additional Bedrooms
AGES: —
COST: n/a
ROUTE: upload the Medical Request form to the MyAccesstoHousingTO account
URLS: https://www.toronto.ca/.../rent-geared-to-income-priority-access/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: page modified 2026-04-13
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The disability route in Toronto RGI is unit-matching, not queue position — a distinct mechanism worth carrying on the Access to Housing row.
SOURCE_SECTION: 03_cmsm.md §E

### 50. Special Priority Program (SPP) — RGI priority for abuse and trafficking survivors
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE for disability — "survivors of family/domestic abuse & human trafficking"; verification letter from an eligible professional
AGES: —
COST: n/a
ROUTE: submit via MyAccesstoHousingTO with the Request for Special Priority form
URLS: https://www.toronto.ca/.../rent-geared-to-income-priority-access/ LOADED-OK; form PDF UPDATED09.2025 REFERENCED NOT LOADED
CONTACT: —
CURRENCY_EVIDENCE: form stamped UPDATED09.2025
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (a sub-rule of a carried row)
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: No disability hook — abuse/trafficking based; carry as RGI depth, not a disability row.
SOURCE_SECTION: 03_cmsm.md §E; 03_sub_housing.md §4.6

### 51. RGI priority — households moving to a smaller subsidised unit
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Households needing to move to a smaller unit per local occupancy standards"
AGES: —
COST: n/a
ROUTE: via MyAccesstoHousingTO
URLS: https://www.toronto.ca/.../rent-geared-to-income-priority-access/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: page modified 2026-04-13
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (sub-rule of a carried row)
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: No disability hook; RGI depth only.
SOURCE_SECTION: 03_cmsm.md §E; 03_sub_housing.md §4.6

### 52. RGI priority — households exiting supportive housing
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: adjacent but not stated as disability — "in an RGI unit with on-site supports and 'no longer require these on-site supports'"
AGES: —
COST: n/a
ROUTE: contact your housing provider
URLS: https://www.toronto.ca/.../rent-geared-to-income-priority-access/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: page modified 2026-04-13
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (sub-rule of a carried row)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Relevant to a disabled adult leaving supported housing; carry as RGI depth.
SOURCE_SECTION: 03_cmsm.md §E; 03_sub_housing.md §4.6

### 53. RGI priority — applicants experiencing homelessness
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "in shelter, VAW shelter, or 'a place not fit for human habitation within the City of Toronto'"; "Couch surfing does not qualify"
AGES: —
COST: n/a
ROUTE: supporting agency completes the Homelessness Priority Request Form
URLS: https://www.toronto.ca/.../rent-geared-to-income-priority-access/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: page modified 2026-04-13
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (sub-rule of a carried row)
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: No disability hook; RGI depth only.
SOURCE_SECTION: 03_cmsm.md §E; 03_sub_housing.md §4.6

### 54. RGI priority — youth head of household aged 16–17
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "head of household at time of applying, independent of adults"
AGES: 16–17
COST: n/a
ROUTE: via MyAccesstoHousingTO
URLS: https://www.toronto.ca/.../rent-geared-to-income-priority-access/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: page modified 2026-04-13
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (sub-rule of a carried row)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: No disability hook but in the 0–65 age band and relevant to youth transition; RGI depth.
SOURCE_SECTION: 03_cmsm.md §E; 03_sub_housing.md §4.6

### 55. RGI priority — Indigenous priority
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "minimum of 50% of household members" identify as First Nations, Inuit or Métis
AGES: —
COST: n/a
ROUTE: identity verification via Thunder Woman Healing Lodge Society
URLS: https://www.toronto.ca/.../rent-geared-to-income-priority-access/ LOADED-OK
CONTACT: Thunder Woman Healing Lodge Society 647-828-3756 / a.neegan@twhls.ca
CURRENCY_EVIDENCE: page modified 2026-04-13
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (sub-rule of a carried row)
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: No disability hook; RGI depth only.
SOURCE_SECTION: 03_cmsm.md §E; 03_sub_housing.md §4.6

### 56. Thunder Woman Healing Lodge Society
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as the Indigenous identity verification body for RGI priority
AGES: —
COST: n/a
ROUTE: 647-828-3756 / a.neegan@twhls.ca
URLS: https://www.toronto.ca/.../rent-geared-to-income-priority-access/ LOADED-OK
CONTACT: 647-828-3756 / a.neegan@twhls.ca
CURRENCY_EVIDENCE: named on a page modified 2026-04-13
FINDER_CONFIDENCE: high on the role
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: A verification body for a non-disability priority stream; carry as RGI depth contact only.
SOURCE_SECTION: 03_cmsm.md §E

### 57. Crisis Priority (City Guideline 2019-1) — provider-facing
KIND: program
CATCHMENT: Toronto social housing providers
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "provider-facing, and a different mechanism from the applicant-facing list"
AGES: —
COST: n/a
ROUTE: administered by social housing providers, not applicants
URLS: City Guideline 2019-1, effective 2018-07-01, mod 2025-12-03 (URL not recorded)
CONTACT: —
CURRENCY_EVIDENCE: guideline modified 2025-12-03
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether a disabled tenant can trigger Crisis Priority through their provider, which the finder did not establish.
SOURCE_SECTION: 03_sub_housing.md §4.6

### 58. Every Child Belongs — Toronto's Special Needs Resourcing (SNR)
KIND: program
CATCHMENT: licensed child care programs in Toronto
DISABILITY_HOOK: the service is for "children with extra support needs" in licensed programs; "each child is welcome and treated in the same thoughtful and respectful way as all other children"; provincial framing: SNR "is provided at no additional cost to parents"
AGES: licensed child care ages
COST: no additional cost to parents
ROUTE: if the child already attends, "speak with the centre supervisor or home care agency visitor"; the assigned Resource Consultation Staff member's name and number is on each centre's page in the City's A-to-Z child care registry; if not yet in care, SmartStart Hub 1-833-575-KIDS (5437)
URLS: https://www.toronto.ca/community-people/children-parenting/children-programs-activities/licensed-child-care/services-for-children-with-extra-support-needs/ LOADED-OK (also via r.jina.ai)
CONTACT: SmartStart Hub 1-833-575-5437
CURRENCY_EVIDENCE: page modified 2026-05-14 — fresh
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no — finder calls it "the CMSM's flagship child-disability program and it is absent from the inventory"
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Disability-specific, City-run, Toronto catchment, fresh source.
SOURCE_SECTION: 03_cmsm.md §F1

### 59. Child Care Fee Subsidy (Toronto) — the extra-support-need exemption
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: a family qualifies if "each parent/guardian is either employed, in school or planning to go to school, or a parent/guardian or child has an extra support need"; and "A family (parent/guardian or child) may be experiencing a significant crisis or challenge (such as a severe medical condition, mental health or addiction issue) that requires the child to be in a child care program to reduce stress on the family or to provide the child with additional supports"
AGES: to 12 normally; provincial rule extends fee subsidy to under 18 for children with special needs (children who entered the system before Aug 31, 2017)
COST: subsidy against licensed child care fees
ROUTE: OW recipients via their OW caseworker; otherwise online; documentation — "a letter from your medical doctor/supporting agencies, a current assessment/other supporting documentation, or call 416-338-8888 to request a medical form to be completed by your doctor or other social services professional"
URLS: https://www.toronto.ca/community-people/employment-social-support/child-family-support/child-care-support/ LOADED-OK but eligibility sits in a COLLAPSED ACCORDION not recovered; .../child-care-support/other-requirements/ LOADED-OK (second surface confirming the exemption); .../child-care-fee-subsidy-who-can-apply/ 404; .../extra-support-needs/ 404; .../apply-for-child-care-fee-subsidy/ 404; .../who-can-apply/ 404; 311 KB https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cva2CAA LOADED-OK but content withheld behind the same accordion
CONTACT: 416-338-8888
CURRENCY_EVIDENCE: "Child Care Fee Subsidy – Your Responsibilities" modified 2025-04-01 — recent
FINDER_CONFIDENCE: high on the clause, medium on the exact current wording — live accordion needs a browser
ALREADY_CARRIED: no — not in the inventory as a disability-hooked row; City picker lists Child Care Fee Subsidy under OUT
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: An extra support need substitutes for the work/school test — a real disability hook; settling fact = the live accordion wording (NEEDS BROWSER #1).
SOURCE_SECTION: 03_cmsm.md §F2, §K4; 03_cmsm_hunt.md §2

### 60. Centennial Infant and Child Centre (CICC)
KIND: provider
CATCHMENT: GTA / Toronto
DISABILITY_HOOK: mission "Powering the potential of children with complex developmental challenges"; runs an Early Intervention Program (home visiting), an Integrated Preschool Program (half-day, with physio / OT / speech strategies integrated), and a consulting program; "Centennial has two Special Needs Resource Consultants who support a group of childcare programs in Toronto" — an Every Child Belongs delivery partner
AGES: birth to five; ~500 children a year across the GTA
COST: parent fees are 14% of its funding mix; no fee schedule captured
ROUTE: direct to the centre; French route via Centre Francophone du Grand Toronto 416-922-2672 ext. 230
URLS: https://cicc.ca/ LOADED-OK; healthline https://www.torontocentralhealthline.ca/displayservice.aspx?id=132414 NOT LOADED
CONTACT: 1580 Yonge Street, Toronto M4T 1Z8; 416.935.0200 (foundation line 416-935-1200); info@cicc.ca
CURRENCY_EVIDENCE: funding mix published for 2025/26 (City of Toronto 41%, Province 27%, donors 18%, parent fees 14%); Spring 2025 campaign live on the site
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Disability-specific children's provider, named on the City's own page (satisfies the not-itself verification test), Toronto catchment.
SOURCE_SECTION: 03_cmsm.md §F3–F5

### 61. Silver Creek Centre for Early Learning & Development (Silver Creek Pre-School)
KIND: provider
CATCHMENT: Toronto / Etobicoke
DISABILITY_HOOK: "a specialized therapeutic pre-school serving children, ages 18 months through age 5, with special needs"; provides physiotherapy, occupational therapy (feeding + sensory), speech and language (delivered "through Toronto Preschool Speech and Language Services"), music therapy, parent support and advocacy, and transportation
AGES: 18 months to 5 years
COST: "Government assistance is now provided by Toronto's Children's Services through subsidies directly to qualifying families" plus special needs resourcing funding to Silver Creek
ROUTE: direct to the centre
URLS: https://silvercreekpreschool.ca/about-us/ LOADED-OK
CONTACT: 65 Hartsdale Drive, Etobicoke ON M9R 2S8; (416) 249-9770; info@silvercreekpreschool.com
CURRENCY_EVIDENCE: "January 2025: Silver Creek awarded Yvan Baker Community Recognition Award"; "November 8, 2025: Silver Creek's 50th Anniversary Gala"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Disability-specific children's provider named on the City's own extra-support-needs page, with therapy and transportation detail.
SOURCE_SECTION: 03_cmsm.md §F3–F5

### 62. Yes I Can Nursery School
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: "where children of differing abilities learn side by side"; specialised classes for children with ASD and/or social communication delays; programs — Preschool (2.3–6 yrs), Kindergarten/Senior Communication, Junior Communicate ("Specialized language / communication program … Focus on communication, socialization, and classroom readiness"), Build My Social Skills (Tue/Thu 12:30–2:30), 7-week Summer Camp (ages 2–6)
AGES: 2–6
COST: fees and subsidy acceptance NOT published
ROUTE: 416-486-4911
URLS: https://yesicannurseryschool.com/our-programs/ LOADED-OK; City registry https://www.toronto.ca/data/children/dmc/webreg/gcreg6809.html NOT LOADED
CONTACT: 416-486-4911; address published variously as 100 Ranleigh Avenue and 25 Old York Mills Rd — UNRESOLVED
CURRENCY_EVIDENCE: "licensed and inspected annually by the Ministry of Education, City of Toronto and Public Health"; City registry entry live
FINDER_CONFIDENCE: medium-high (address unresolved; fees/subsidy acceptance not published)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = the operating address (two conflicting addresses across sources).
SOURCE_SECTION: 03_cmsm.md §F3–F5; 03_cmsm_hunt.md §4 item 5

### 63. Toronto SmartStart Hub (1-833-575-KIDS)
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as the entry point for a child not yet in licensed care who needs extra support
AGES: children
COST: —
ROUTE: 1-833-575-KIDS (5437)
URLS: https://www.toronto.ca/.../services-for-children-with-extra-support-needs/ LOADED-OK
CONTACT: 1-833-575-5437
CURRENCY_EVIDENCE: named on a page modified 2026-05-14
FINDER_CONFIDENCE: high on the number; the operator was never identified — assigned to sub-agent 2, which did not return
ALREADY_CARRIED: no — inventory has a smartstart_or_child_access cell
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = the named Toronto SmartStart Hub lead agency, which sub-agent 2 was tasked to find and never delivered.
SOURCE_SECTION: 03_cmsm.md §F1; 03_cmsm_hunt.md §5, §12

### 64. Centre Francophone du Grand Toronto
KIND: provider
CATCHMENT: Toronto (French-language route)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as CICC's published French-language route
AGES: —
COST: —
ROUTE: 416-922-2672 ext. 230
URLS: https://cicc.ca/ LOADED-OK
CONTACT: 416-922-2672 ext. 230
CURRENCY_EVIDENCE: published on the CICC site (Spring 2025 campaign live)
FINDER_CONFIDENCE: medium — named in passing
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether it delivers a disability-specific service or is only a language-access referral point.
SOURCE_SECTION: 03_cmsm.md §F3 (CICC)

### 65. Toronto Preschool Speech and Language Services
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named twice, once as the delivery channel for Silver Creek's speech and language therapy and once in sub-agent 2's unfulfilled brief; no eligibility prose obtained
AGES: preschool
COST: —
ROUTE: —
URLS: — (no URL loaded)
CONTACT: —
CURRENCY_EVIDENCE: none obtained
FINDER_CONFIDENCE: low — named only, sub-agent 2 never returned
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = the named Toronto lead agency and its eligibility prose; the brief that would have produced it was never fulfilled.
SOURCE_SECTION: 03_cmsm.md §F4 (Silver Creek); 03_cmsm_hunt.md §5, §12

### 66. Healthy Babies Healthy Children (Toronto Public Health)
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only inside sub-agent 2's brief as a TPH clinical program with a possible disability hook; sub-agent 2 never returned
AGES: infants and young children
COST: —
ROUTE: —
URLS: — (none loaded)
CONTACT: —
CURRENCY_EVIDENCE: none
FINDER_CONFIDENCE: none — a named target, not a find
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether TPH publishes a disability/developmental-risk eligibility test; unresearched because sub-agent 2 did not report.
SOURCE_SECTION: 03_cmsm_hunt.md §5 (sub-agent 2 brief), §12

### 67. Infant Hearing Program (Toronto)
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only inside sub-agent 2's brief; sub-agent 2 never returned
AGES: infants
COST: —
ROUTE: —
URLS: — (none loaded)
CONTACT: —
CURRENCY_EVIDENCE: none
FINDER_CONFIDENCE: none — a named target
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = the named Toronto lead agency and eligibility prose; unresearched.
SOURCE_SECTION: 03_cmsm_hunt.md §5, §12

### 68. Blind-Low Vision Early Intervention Program (Toronto)
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only inside sub-agent 2's brief; sub-agent 2 never returned
AGES: infants and young children
COST: —
ROUTE: —
URLS: — (none loaded)
CONTACT: —
CURRENCY_EVIDENCE: none
FINDER_CONFIDENCE: none — a named target
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = the named Toronto lead agency and eligibility prose; unresearched.
SOURCE_SECTION: 03_cmsm_hunt.md §5, §12

### 69. Snow clearing / yard maintenance assistance (Toronto) — VERIFIED ABSENCE
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: the absence is stated by the source in disability terms: "This expanded city-wide service means residents, including seniors and persons with disabilities, receive sidewalk snow-clearing directly through City operations, without the need for a separate assistance program"
AGES: —
COST: n/a
ROUTE: private property (driveways, parking spaces, steps, ramps, landings) remains the owner's responsibility, to be cleared within 24 hours after snowfall ends; the City directs residents to "contact 211 Ontario for community supports"
URLS: winter-maintenance property page https://www.toronto.ca/.../road-maintenance/winter-maintenance/clearing-snow-and-ice-from-your-property/ LOADED-OK; 311 KB ?kb=kA06g000001UtYzCAK LOADED-OK; a corroborating news item on the 98% sidewalk expansion; plus the City Services for People with Disabilities page whose "Snow Clearing" entry links back to itself — a self-referential dead link
CONTACT: 311; 211 Ontario
CURRENCY_EVIDENCE: "The City of Toronto now clears approximately 98% of all sidewalks across the city as part of its winter maintenance program"; crews start at 2 cm; disability index page modified 2026-04-16
FINDER_CONFIDENCE: high for the municipal cell
ALREADY_CARRIED: no — the snow_or_yard_assistance cell is open
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Three independent City surfaces plus a self-referential dead link; the absence is stated by the source, not inferred from a null fetch.
SOURCE_SECTION: 03_cmsm.md §G, §R; 03_cmsm_hunt.md §3

### 70. Windrow clearing service (Toronto)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — deployed where windrows "restrict visibility, reduce road width or limit access"; not disability-gated
AGES: —
COST: free
ROUTE: automatic City deployment, not an application
URLS: https://www.toronto.ca/.../winter-maintenance/clearing-snow-and-ice-from-your-property/ LOADED-OK
CONTACT: 311
CURRENCY_EVIDENCE: live City winter-maintenance page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Universal municipal service with no disability hook — generic, not a row.
SOURCE_SECTION: 03_cmsm.md §G

### 71. Toronto Renovates Homeowners Program — VERIFIED ABSENCE (dead)
KIND: absence
CATCHMENT: City of Toronto homeowners
DISABILITY_HOOK: the dead program's own eligibility, from the last archived capture: "You must be 65 or over, or a member of your household must be a person with a disability"; disability defined as "having a substantial physical or mental impairment caused by bodily injury, disfigurement, illness, mental disorder or developmental disability; whose disability is ongoing or recurring and expected to last at least one year; whose disability results in a substantial restriction in the activities of daily living…" and "The home modifications requested must relate to the disability… must be verified in writing by a health-care professional such as a doctor"
AGES: 65+ or any age with a household member with a disability
COST: income limits $42,667 (1) / $54,857 (2) / $76,800 (3) / $96,000 (4+); home value ≤ $957,539 (MPAC)
ROUTE: DEAD — was 416-392-7620 / TorontoRenovates@toronto.ca, Housing Secretariat, Metro Hall 7th floor
URLS: https://www.toronto.ca/community-people/employment-social-support/housing-support/financial-support-for-homeowners/toronto-renovates-homeowners-program/ HTTP 200 BUT RENDERS THE PARENT PAGE; https://www.toronto.ca/community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/ HTTP 200 (mod 2026-03-23), no repair or accessibility program; 311 KB ?kb=kA06g000001cw0zCAA HTTP 301 to the parent; path form kA06g000001cw0zCAA HTTP 404; web.archive.org/web/20230614190622/... LOADED-OK via curl
CONTACT: —
CURRENCY_EVIDENCE: Wayback CDX — 20230614190622 HTTP 200 (last live capture) → 20240204045854 HTTP 302 to parent → 20240927050913 HTTP 301; City site-search "Toronto Renovates" → 5 hits, none a program page; "Ontario Renovates" → 3 hits, all OW rules-text plus a radon page
FINDER_CONFIDENCE: high (verified absence); the "discontinued… not expected to be reactivated" sentence is explicitly labelled strong SECONDARY corroboration only
ALREADY_CARRIED: no — this was the inventory's one open cell (home_accessibility_repair)
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Archived City banner ("suspended acceptance of assessment requests since January 2019"), Wayback CDX dating, and a City site-search sweep together close the cell.
SOURCE_SECTION: 03_cmsm.md §H, §O1; 03_sub_housing.md Q1; 03_cmsm_hunt.md §3

### 72. Toronto Renovates Multi-Unit Program (rental apartment buildings and rooming houses) — VERIFIED ABSENCE
KIND: absence
CATCHMENT: City of Toronto rental buildings and rooming houses
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the only surviving trace is an FOI records-inventory category, "Toronto Renovates Multi-Unit Programs for Rental Apartment Buildings and Rooming Houses"
AGES: —
COST: —
ROUTE: none — no live program page
URLS: Housing Secretariat – Routinely Disclosed Records (mod 2025-11-03, page text says "Revised April 2023") LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: City site-search "Toronto Renovates" → 5 hits, none a program page; the multi-unit sibling survives only as an FOI records category
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Same sweep as the homeowners stream; the sibling program is equally gone.
SOURCE_SECTION: 03_sub_housing.md §1e; 03_cmsm.md §O1

### 73. Ontario Renovates asset and income exemption rules (Ontario Works, Toronto)
KIND: depth
CATCHMENT: City of Toronto OW recipients
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — rules-text residue: OW Assets policy (mod 2023-11-22) "A payment made under the Ministry of Housing's Ontario Renovates program, if, in the opinion of the administrator, the payment will be used within a reasonable…"; OW Income policy (mod 2024-01-03) "15.1 A payment made under the Ministry of Housing's Ontario Renovates program"
AGES: —
COST: n/a
ROUTE: n/a
URLS: City site-search results for "Ontario Renovates" — 3 hits
CONTACT: —
CURRENCY_EVIDENCE: Assets mod 2023-11-22; Income mod 2024-01-03
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Residue of the provincial envelope, not evidence of live intake — worth carrying so the exemption is not mistaken for a live program.
SOURCE_SECTION: 03_sub_housing.md §1e

### 74. Known-bad referral — Medical Items page points at "Toronto Renovates through their Home and Vehicle Modification program"
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a stale, garbled cross-reference on a live page: "An application can be made to the Ontario March of Dimes who offers funding for mobility aids that may include lifting equipment or Toronto Renovates through their Home and Vehicle Modification program"
AGES: —
COST: n/a
ROUTE: n/a — HVMP is March of Dimes Canada's program, not Toronto Renovates'
URLS: https://www.toronto.ca/community-people/employment-social-support/health-support/medical-supplies-and-devices/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: page modified 2026-06-30 — the stale pointer is on a page the City refreshed in 2026
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A dead-program pointer a caregiver can still hit today on a carried row's own source page.
SOURCE_SECTION: 03_cmsm.md §O1; 03_sub_housing.md §1e

### 75. Known-bad referral — Radon & Your Health points at "Ontario Renovates Program"
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — stale cross-reference: "The Canadian Lung Association and Ontario Renovates Program may offer financial assistance for radon mitigation to eligible homeowners"
AGES: —
COST: n/a
ROUTE: n/a
URLS: Radon & Your Health (toronto.ca), mod 2024-11-01 — surfaced via City site-search
CONTACT: —
CURRENCY_EVIDENCE: page modified 2024-11-01
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Second live City page misrouting to a dead program; carry as a known-bad-referral note.
SOURCE_SECTION: 03_sub_housing.md §1e; 03_cmsm.md §O1

### 76. Multi-Tenant Houses Renovation & Repair Program
KIND: program
CATCHMENT: City of Toronto multi-tenant (rooming) houses
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "forgivable loan funding to address costs related to improving safety and building conditions for tenants" and bringing properties into compliance with the Multi-Tenant Houses bylaw; "the page does not list barrier-free/accessibility work as an eligible category"
AGES: —
COST: "up to $100,000 in funding per 'multi-tenant house room'"; "Both non-profit and for-profit applicants are eligible"
ROUTE: applicant is the rooming-house operator, not the resident; MTHrenovationfund@toronto.ca
URLS: https://www.toronto.ca/community-people/housing-shelter/multi-tenant-rooming-houses/multi-tenant-house-owners-operators/multi-tenant-house-renovation-repair-program/ HTTP 200
CONTACT: MTHrenovationfund@toronto.ca
CURRENCY_EVIDENCE: page modified 2026-03-20
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Operator-facing with no disability hook and no accessibility category — "at most a routing note", not a resident row.
SOURCE_SECTION: 03_sub_housing.md §1e

### 77. Investing in Families (TPH + TESS + Parks joint program)
KIND: program
CATCHMENT: City of Toronto, Ontario Works families
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "generic anti-poverty, no disability hook stated"
AGES: families
COST: —
ROUTE: —
URLS: — (searched, thin; no URL loaded)
CONTACT: —
CURRENCY_EVIDENCE: none obtained
FINDER_CONFIDENCE: low — search returned thin results and the finder rejected it; assigned to the health sub-agent, which did not return
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income program with no disability hook — routing knowledge, not a row; the finder itself flags it as borderline and unresolved.
SOURCE_SECTION: 03_cmsm.md §I; 03_cmsm_hunt.md §1 (search 13)

### 78. Ontario Seniors Dental Care Program
KIND: program
CATCHMENT: Ontario
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — noted and rejected as "65+ only"
AGES: 65+
COST: —
ROUTE: —
URLS: —
CONTACT: —
CURRENCY_EVIDENCE: none obtained
FINDER_CONFIDENCE: high that it is out of scope
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Seniors-only (65+), and provincial rather than a local delivery agent — two exclusion rules.
SOURCE_SECTION: 03_cmsm.md §I

### 79. Ontario Works Advanced Age Item ($44/month at 65+)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — noted and rejected as "65+ only"
AGES: 65+
COST: $44/month
ROUTE: via OW caseworker
URLS: —
CONTACT: —
CURRENCY_EVIDENCE: none obtained
FINDER_CONFIDENCE: high that it is out of scope
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Seniors-only (65+), outside the 0–65 care-receiver band.
SOURCE_SECTION: 03_cmsm.md §I; city_benefits_picker.md (OUT list)

### 80. Supportive Housing Program for Seniors (City of Toronto) — sourced negative for under-59 adults
KIND: absence
CATCHMENT: designated City buildings, Toronto
DISABILITY_HOOK: eligibility requires personal support, homemaking or 24-hour intermittent on-site assistance; "be able to direct your own care and be medically stable"; "be able to self-medicate (with or without reminders)" — but gated on age: must be "59 years or older" (65+ for Cliffwood Manor's Assisted Living Program) and "be a tenant in one of the designated buildings"
AGES: 59+ — note the floor is 59, not 65, so the 59–65 band IS in our population
COST: "There is no service fee for eligible seniors. The program is funded by Ontario Health."
ROUTE: through the Supportive Housing office in the designated building; an on-site RPN assesses; to become a tenant Access to Housing 416-397-7400; appeals Community Programs 416-392-8579
URLS: https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-housing-services/supportive-housing-program-for-seniors/ LOADED-OK
CONTACT: Access to Housing 416-397-7400; Community Programs 416-392-8579
CURRENCY_EVIDENCE: live City program page; SSLTC 2026 budget note funds Supportive Housing at $5,633K and "500+ seniors"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Clean sourced negative for adults under 59 — "adults under 59 with disabilities do not qualify" — with a narrow 59–65 in-scope band worth carrying.
SOURCE_SECTION: 03_cmsm.md §I, §L; 03_cmsm_hunt.md §8

### 81. Cliffwood Manor Assisted Living Program
KIND: program
CATCHMENT: Cliffwood Manor, Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE beyond the age carve-out — named only as the 65+ variant within the City's Supportive Housing Program for Seniors
AGES: 65+
COST: no service fee; funded by Ontario Health
ROUTE: through the building's Supportive Housing office
URLS: https://www.toronto.ca/.../supportive-housing-program-for-seniors/ LOADED-OK
CONTACT: 416-397-7400
CURRENCY_EVIDENCE: live City page
FINDER_CONFIDENCE: high on the age rule
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Seniors-only (65+), outside the care-receiver band.
SOURCE_SECTION: 03_cmsm.md §L

### 82. Toronto Shelter & Support Services (TSSS) 2026 budget — no disability-specific service line
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a negative finding: TSSS service lines are emergency shelter, refugee claimant services, services for people sleeping outdoors, drop-ins, and housing-focused client supports; "no disability-specific service line"
AGES: —
COST: n/a
ROUTE: n/a
URLS: https://www.toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261532.pdf via r.jina.ai LOADED-OK as text
CONTACT: —
CURRENCY_EVIDENCE: 2026 BudgetTO notes
FINDER_CONFIDENCE: high — full-text search for "Housing with Related Support", "Habitat", "domiciliary", "residential care", "per diem" found all absent except "per diem" as a generic expense category
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Meaningful negative — Toronto's residential care subsidy is NOT carried in the shelter division's budget, which is why it sits with Habitat.
SOURCE_SECTION: 03_cmsm.md §I, §D; 03_cmsm_hunt.md §1, §3

### 83. Integrated Employment Services (IES) transition — employment services moved from TESS to Employment Ontario / WCG (March 2025)
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a routing correction: "Implemented the province's Integrated Employment Services (IES) system in March 2025, which transitioned the responsibility for delivering employment services for residents receiving OW assistance from TESS to Employment Ontario (EO). The IES system in Toronto is overseen by WCG Services, the Employment Ontario Service System Manager for Toronto. Within the IES system TESS is responsible for helping clients address barriers, preparing them to participate in employment programs / services delivered by EO and referring clients to community resources and services and EO."
AGES: —
COST: n/a
ROUTE: TESS does barrier removal and referral; delivery body is WCG Services / Employment Ontario
URLS: tess2026.txt — BudgetTO 2026 Budget Notes, Toronto Employment & Social Services, read locally as text
CONTACT: TESS 1-888-999-1142
CURRENCY_EVIDENCE: the City's own 2026 budget note; "Referred almost 51,000 clients to Employment Ontario for employment services, exceeding the provincial target of 30,000 referrals in 2025, the first year of IES"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Invalidates an assumption rather than adding a row — "ask your TESS caseworker about employment programs" is now a stale answer.
SOURCE_SECTION: 03_cmsm.md §J1

### 84. Purchase of Employment programs (TESS) — ENDED June 30, 2025
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a quiet ending: "Placed 696 clients in Purchase of Employment programs during the final year of this stream, which ended June 30, 2025, due to funding changes under IES"
AGES: —
COST: n/a
ROUTE: none — stream closed
URLS: tess2026.txt (BudgetTO 2026, TESS), read locally
CONTACT: —
CURRENCY_EVIDENCE: the City's own 2026 budget note
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: A dated program ending stated by the City's own budget document — exactly the "live-looking page for a dead program" shape.
SOURCE_SECTION: 03_cmsm.md §J1

### 85. WCG-funded pre-employment program seats outside IES — no commitment beyond 2025
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "over 4,500 WCG-funded pre-employment program seats outside of the formal IES system", but "there has been no commitment by WCG to extend this stream of programming beyond the end of 2025"
AGES: —
COST: n/a
ROUTE: via WCG Services
URLS: tess2026.txt (BudgetTO 2026, TESS), read locally
CONTACT: —
CURRENCY_EVIDENCE: the City's own 2026 budget note
FINDER_CONFIDENCE: high on the quote; the stream's current status is unknown — "may itself now be dead"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether WCG extended the pre-employment stream into 2026.
SOURCE_SECTION: 03_cmsm.md §J1

### 86. WCG Services — Employment Ontario Service System Manager for Toronto
KIND: provider
CATCHMENT: Toronto (also Peel, York, Ottawa, Eastern Collaborative)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — WCG describes itself as "Employment Ontario – Service System Manager" and "a leader in the development and delivery of employment and rehabilitation services"; the eligibility prose showing a disability hook in its Toronto service was NOT obtained
AGES: —
COST: —
ROUTE: not established — Toronto office address and phone not found
URLS: https://www.wcgservices.com/ LOADED-OK; https://www.wcgservices.com/en-ca/locations/ontario/toronto 404
CONTACT: — (not met)
CURRENCY_EVIDENCE: named in the City's TESS 2026 budget note; WCG's own live site
FINDER_CONFIDENCE: medium — "the designation is high-confidence, the family-facing service detail is not"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = the Toronto EO office contact plus any disability-relevant eligibility prose; "Recommend it be chased before any Toronto employment answer is written."
SOURCE_SECTION: 03_cmsm.md §J1, §M; 03_cmsm_hunt.md §7

### 87. Ontario Works initial eligibility moved to provincial Centralized Intake (May 2025)
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a routing correction: "The provincial expansion of Centralized Intake began in May 2025, with the province assuming the authority to grant or deny initial eligibility for OW. TESS continues to process emergency and in-person applications and ongoing case management."
AGES: —
COST: n/a
ROUTE: province decides initial eligibility; the City still handles emergency and in-person applications and everything afterward; TESS central intake 1-888-999-1142 is still the local number
URLS: tess2026.txt (BudgetTO 2026, TESS), read locally
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: the City's own 2026 budget note
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Splits the answer to "how do I apply for Ontario Works in Toronto" — a routing fact that changes the advice given.
SOURCE_SECTION: 03_cmsm.md §J2

### 88. TESS "Who We Serve" — ODSP adult dependants and low-income residents
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: "Who We Serve: Ontario Works recipients and adult dependants of Ontario Disability Support Program (ODSP) clients, and low-income Toronto residents. What We Deliver: Income supports and health benefits to Toronto residents in financial need."
AGES: adults
COST: Financial Supports service line gross 2026 budget $1,119.3 million
ROUTE: 1-888-999-1142
URLS: tess2026.txt (BudgetTO 2026, TESS), read locally
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: the City's own 2026 budget note
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partial — TESS is a carried organisation but this scope statement is not modelled
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Independent corroboration from the budget, not a directive, that TESS health benefits reach ODSP households and low-income non-recipients.
SOURCE_SECTION: 03_cmsm.md §J3

### 89. TESS Integrated Case Management and Service Planning (service line)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: partial — "An action-oriented plan that addresses urgent needs and identifies next steps to enhance client employability and life stabilization (i.e., housing, mental health)"; serves "Ontario Works recipients and adult dependants of ODSP clients"
AGES: adults
COST: $148.6M service line
ROUTE: via TESS caseworker
URLS: tess2026.txt (BudgetTO 2026, TESS), read locally
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: 2026 budget note
FINDER_CONFIDENCE: high on the quote
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A budget service line rather than an applicable benefit; enriches the TESS organisation row with what case management actually covers.
SOURCE_SECTION: 03_cmsm.md §J3

### 90. TESS Employment Services (service line)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — now "Case management and referrals to social supports and Employment Ontario services"; serves "Ontario Works recipients and adult dependants of ODSP clients"
AGES: adults
COST: $51.1M service line
ROUTE: via TESS caseworker → referral to Employment Ontario
URLS: tess2026.txt (BudgetTO 2026, TESS), read locally
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: 2026 budget note
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Post-IES this line is referral only — depth on the TESS row, not a standalone program.
SOURCE_SECTION: 03_cmsm.md §J3

### 91. Innovative Case Management (ICM) initiatives (City of Toronto)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: partial — "six divisional and eleven local Innovative Case Management (ICM) initiatives supporting more than 700 individuals and families across Toronto. ICM delivers a broad range of person-centred supports including food security, mental health services, youth development and mentorship, enhanced service navigation, intensive case management and empowerment, and targeted interventions for equity-deserving communities"; not disability-specific by design
AGES: —
COST: —
ROUTE: not published; the individual initiatives are not named in the budget note
URLS: tess2026.txt (BudgetTO 2026, TESS), read locally
CONTACT: —
CURRENCY_EVIDENCE: 2026 budget note
FINDER_CONFIDENCE: medium — "a lead, not yet a row"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = the ICM initiative list, which the budget note does not name.
SOURCE_SECTION: 03_cmsm.md §J4

### 92. Ontario Works Toronto context facts — no rate increase since 2018, caseload scale, duration
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — framing facts: "The ongoing cost of living crisis coupled with no increase to OW rates since 2018…"; "Served an average monthly caseload of 101,000 and processed 64,110 applications for Ontario Works"; "As of September 2025, 38.8% of the caseload has been receiving OW for more than two years. About one in five have been on OW for more than five years."
AGES: —
COST: n/a
ROUTE: n/a
URLS: tess2026.txt (BudgetTO 2026, TESS), read locally
CONTACT: —
CURRENCY_EVIDENCE: 2026 budget note, figures as of September 2025
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Context that changes how answers are framed; not a program.
SOURCE_SECTION: 03_cmsm.md §J5

### 93. Seniors Services and Long-Term Care 2026 budget note — HMNS funded line
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: the wording asymmetry that settles HMNS's scope — the budget describes Supportive Housing's population as "seniors" but HMNS's as "vulnerable individuals who reside in the community" / "clients", with no age word; "Community support programs such as Homemakers and Nurses Services (HMNS), Supportive Housing (SH), Adult Day Programs (ADPs), and Seniors Services Unit…"
AGES: HMNS 18+; SH seniors
COST: HMNS $4,240K in 2026, 2027 and 2028 (flat); Supportive Housing $5,633K; Adult Day Services $1,512K
ROUTE: n/a
URLS: ssltc2026.txt (BudgetTO 2026, Seniors Services and Long-Term Care), read locally
CONTACT: —
CURRENCY_EVIDENCE: "2,200+ clients" (HMNS), "500+ seniors" (SH); performance measure "Home Makers and Nurses Services Program 95%" satisfaction against a target of "Over 85%"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Dated, funded, measured currency evidence for the HMNS row.
SOURCE_SECTION: 03_cmsm.md §J6; 03_cmsm_hunt.md §7

### 94. Adult Day Programs / Adult Day Services (City of Toronto SSLTC)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as a funded community support program in the SSLTC budget note; no eligibility prose or age floor obtained
AGES: — (not established)
COST: Adult Day Services $1,512K in the 2026 budget
ROUTE: —
URLS: ssltc2026.txt, read locally
CONTACT: —
CURRENCY_EVIDENCE: 2026 SSLTC budget note
FINDER_CONFIDENCE: low — named only; sub-agent 2, tasked with LTC/Seniors programs serving under-65 adults, did not return
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether the City's adult day programs admit under-65 adults with disabilities, as HMNS does.
SOURCE_SECTION: 03_cmsm.md §J6; 03_cmsm_hunt.md §5, §12

### 95. Tenancy Support (City of Toronto SSLTC community support program)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only in the budget phrase "adult day programs, supportive housing services, tenancy support and homemakers and nurses' services for vulnerable individuals who reside in the community"
AGES: —
COST: —
ROUTE: —
URLS: ssltc2026.txt, read locally
CONTACT: —
CURRENCY_EVIDENCE: 2026 SSLTC budget note
FINDER_CONFIDENCE: low — named in passing as "a fourth community support program"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether Tenancy Support is a distinct program with published eligibility or an internal budget label.
SOURCE_SECTION: 03_cmsm.md §J6; 03_cmsm_hunt.md §7

### 96. TCHC Accessibility Program (unit modifications)
KIND: program
CATCHMENT: Toronto Community Housing tenants, City of Toronto
DISABILITY_HOOK: you qualify if you have "a disability or medical need that makes day-to-day living functionally difficult or if you feel unsafe from falls or reaching"; the program is "an opportunity for tenants to work with staff to make improvements to their environment based on medical need"; purpose framing includes helping residents "age in place longer"
AGES: all ages — TCHC houses households of all ages; explicitly IN SCOPE (0–65)
COST: —
ROUTE: submit a Medical Questionnaire (PDF) completed by a licensed healthcare provider, downloadable from the TCHC site or available in person at your local Tenant Service Hub; TCHC publishes a step-by-step guide, "Accessibility is For You", in multiple languages
URLS: https://torontohousing.ca/current-tenants/accessibility-tchc HTTP 200; https://torontohousing.ca/current-tenants/accessibility-tchc/built-environment HTTP 200; /accessibility-is-for-you 404; /unit-modifications 404
CONTACT: Client Care Centre 24/7 416-981-5500, help@torontohousing.ca, online form /get-in-touch-tchc
CURRENCY_EVIDENCE: both pages HTTP 200 on 2026-08-18; governance stack named (Accessibility Policy, Tenant Human Rights Policy, Accessible Customer Service Policy, Accessibility Built Environment Policy incl. the TCHC Accessibility Build Standards co-authored with R-PATH; aligned to the Ontario Human Rights Code and AODA)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Explicit disability eligibility prose, all ages, Toronto — and the nearest live substitute for the dead Toronto Renovates cell on the tenant side.
SOURCE_SECTION: 03_cmsm.md §O3; 03_sub_housing.md Q2

### 97. R-PATH (Responsible Personal Accessibility in Toronto Housing) Committee
KIND: correction
CATCHMENT: Toronto Community Housing
DISABILITY_HOOK: "a tenant-led group of individuals with physical disabilities who offer lived experience expertise and recommendations to TCHC across all accessibility matters"
AGES: —
COST: n/a
ROUTE: NOT an intake route — "a tenant advisory committee, not an intake route; do not model it as a program"
URLS: https://torontohousing.ca/current-tenants/accessibility-tchc/built-environment HTTP 200
CONTACT: —
CURRENCY_EVIDENCE: named on a live TCHC page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: An advisory committee, not a service a family can access — recorded so nobody models it as a program.
SOURCE_SECTION: 03_cmsm.md §O3; 03_sub_housing.md Q2

### 98. Toronto Seniors Housing Corporation — Accessibility Program for Tenants
KIND: program
CATCHMENT: TSHC buildings, Toronto (83 buildings, ~15,000 tenants)
DISABILITY_HOOK: "The Accessibility Program gives tenants living with disabilities a chance to work with staff and others to make accessible improvements to their units and common areas so they can participate in community life"; "Sometimes a tenant may have to relocate to a different unit or building because it is the best way to meet the request"
AGES: the program page states no age, so the gate is the tenancy, and the tenancy is 59+ — "Toronto Seniors Housing focuses on meeting the needs of senior tenants (age 59+)"; City Seniors Housing Services (mod 2026-07-31) "Persons who are 59 years old can apply to get on the waiting list for seniors' buildings"; 2019 glossary "Social housing available to people who are 59 years of age or older"
COST: —
ROUTE: Medical Questionnaire (completed by a licensed health care professional/practitioner); Consent Form; Assistive Device Tenant Acknowledgement Form
URLS: https://www.torontoseniorshousing.ca/accessibility-program/ HTTP 200; https://www.torontoseniorshousing.ca/moving-in/ HTTP 200; https://www.torontoseniorshousing.ca/about-us/ HTTP 200
CONTACT: Tenant Support Centre 416-945-0800, Support@TorontoSeniorsHousing.ca, or the Seniors Services Coordinator in your building
CURRENCY_EVIDENCE: pages HTTP 200 on 2026-08-18; City page mod 2026-07-31
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Borderline — 59+ tenancy gate means only the 59–65 band is in scope; settling fact = whether the project carries partial-overlap seniors rows. This boundary is what makes TCHC and TSHC two rows, not one.
SOURCE_SECTION: 03_cmsm.md §O3; 03_sub_housing.md Q3

### 99. City Supportive Housing (via Coordinated Access)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: target population is "people who were experiencing homelessness or are at risk of homelessness including women, Indigenous residents, seniors and people with disabilities"
AGES: —
COST: "self-contained studio apartment with a bathroom and a kitchen", permanent housing, with on-site "meal services", "primary health services and dental health services", "mental health and addiction support", and "community supports and services such as education, employment and life skills"
ROUTE: "Future residents of supportive homes will be identified and referred through the City's Coordinated Access processes" with "no direct referrals"; prioritization-based approach with a common assessment; coordinated via street outreach, shelter and respite providers
URLS: https://www.toronto.ca/services-payments/grants-incentives-rebates/housing-homelessness-grants/supportive-housing/ HTTP 200
CONTACT: —
CURRENCY_EVIDENCE: HTTP 200 on 2026-08-18; provider list page mod 2026-03-25
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Explicit disability mention in the target population and a City-run access process — but the "no direct referrals" rule is the load-bearing answer.
SOURCE_SECTION: 03_cmsm.md §O3; 03_sub_housing.md §4.4

### 100. Coordinated Access to Housing & Supports (City of Toronto)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — glossary definition: "A consistent approach to assessing, prioritizing, and connecting people experiencing homelessness to housing and supports. The system prioritizes access to housing and supports based on a set of criteria and a common assessment tool, and matches high priority clients with available housing and support opportunities."
AGES: —
COST: n/a
ROUTE: referral through street outreach, shelter and respite providers; no self-referral
URLS: https://www.toronto.ca/community-people/housing-shelter/building-affordable-homes/housing-initiatives/coordinated-access-to-housing-supports/coordinated-access-housing-support-providers/ HTTP 200 mod 2026-03-25; 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: provider list mod 2026-03-25
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The access mechanism behind City Supportive Housing — enriches that row rather than being applied to separately.
SOURCE_SECTION: 03_sub_housing.md §4.4

### 101. Coordinated Access Housing & Support Providers list (incl. RRHI and PATHS)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Below is the latest list of Housing Providers, Support Providers, and Supportive Housing Providers that receive referrals via the Coordinated Access process"; four groupings — Housing-Focused Client Supports (Follow-Up Supports); HFCS (Service-Specific Supports); Rapid Rehousing Initiative (RRHI); Priority Access to Housing and Supports (PATHS) Supportive Housing; Habitat Services appears here as a Housing Provider
AGES: —
COST: n/a
ROUTE: referral only
URLS: https://www.toronto.ca/community-people/housing-shelter/building-affordable-homes/housing-initiatives/coordinated-access-to-housing-supports/coordinated-access-housing-support-providers/ HTTP 200
CONTACT: —
CURRENCY_EVIDENCE: mod 2026-03-25
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A provider register that corroborates Habitat's City status and names two access streams (RRHI, PATHS) not otherwise modelled.
SOURCE_SECTION: 03_sub_housing.md §4.4

### 102. Rapid Rehousing Initiative (RRHI)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as a grouping on the Coordinated Access provider list
AGES: —
COST: —
ROUTE: Coordinated Access referral only
URLS: coordinated-access-housing-support-providers page HTTP 200 mod 2026-03-25
CONTACT: —
CURRENCY_EVIDENCE: provider list mod 2026-03-25
FINDER_CONFIDENCE: low — named only
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether RRHI publishes eligibility with any disability hook.
SOURCE_SECTION: 03_sub_housing.md §4.4

### 103. Priority Access to Housing and Supports (PATHS) Supportive Housing
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as a grouping on the Coordinated Access provider list
AGES: —
COST: —
ROUTE: Coordinated Access referral only
URLS: coordinated-access-housing-support-providers page HTTP 200 mod 2026-03-25
CONTACT: —
CURRENCY_EVIDENCE: provider list mod 2026-03-25
FINDER_CONFIDENCE: low — named only
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = PATHS eligibility prose; the name implies a priority mechanism worth checking for a disability hook.
SOURCE_SECTION: 03_sub_housing.md §4.4

### 104. Extreme Cleaning Services (City of Toronto)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: "Provide intensive home cleaning for people with complex health and mental health issues to address situations that have put their housing at risk, such as hoarding and bedbugs. Referral is required."
AGES: —
COST: —
ROUTE: referral required; referral source not published
URLS: https://www.toronto.ca/wp-content/uploads/2019/10/9522-housing-homlessness-services-glossary.pdf LOADED-OK (2019 glossary); linked from a page modified 2025-12-22
CONTACT: —
CURRENCY_EVIDENCE: glossary dated 2019 though linked from a page modified 2025-12-22 — currency explicitly flagged as needing checking
FINDER_CONFIDENCE: medium — "strong candidate row" but "currency needs checking"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Explicit health/mental-health hook; settling fact = whether the program is still live and who makes the referral.
SOURCE_SECTION: 03_cmsm.md §O3; 03_sub_housing.md §4.7

### 105. Commercial Rent Supplement (CRS) Program
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "The City administered Commercial Rent Supplement (CRS) Program is an option for those on the Centralized Waiting List for rent-geared-to-income housing… provides a rent-geared-to-income subsidy that can be used in specific private market rental buildings"
AGES: —
COST: RGI subsidy
ROUTE: apply for RGI via MyAccesstoHousingTO → log in → under Housing Type, Status tab, select "Rent Supplement" → choose Toronto municipality and Ward(s); "an applicant's place on the Centralized Waiting List is based on chronology, and can be influenced by other factors, including if they have an approved priority status"
URLS: live City CRS page HTTP 200 mod 2026-04-08
CONTACT: housingprograms@toronto.ca
CURRENCY_EVIDENCE: page modified 2026-04-08
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partial — the project carries Access to Housing (RGI) but the finder judges the rent-supplement family "likely under-modelled"
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: No disability hook of its own; enriches the carried RGI row with a distinct subsidy vehicle and its selection route.
SOURCE_SECTION: 03_cmsm.md §O3; 03_sub_housing.md §4.5

### 106. Rent Supplement Program (City of Toronto)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "A rent supplement program that provides a rent-geared-to-income subsidy to eligible households mostly in private market rental buildings. Selection of households is through the Centralized Waiting List."
AGES: —
COST: RGI subsidy
ROUTE: Centralized Waiting List
URLS: 2019 glossary PDF LOADED-OK
CONTACT: housingprograms@toronto.ca
CURRENCY_EVIDENCE: glossary dated 2019, linked from a page mod 2025-12-22
FINDER_CONFIDENCE: medium — glossary-sourced, needs an individual currency check
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: No disability hook; a distinct subsidy vehicle that enriches the RGI row.
SOURCE_SECTION: 03_sub_housing.md §4.5

### 107. Fixed Rate Rent Supplement Program (City of Toronto)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "A rent supplement program that provides a fixed monthly subsidy to eligible households in the private market or through non-profit housing providers. Funding is provided to non-profit housing providers or to private market landlords through community agencies. Households do not have to be on the Centralized Waiting List."
AGES: —
COST: fixed monthly subsidy
ROUTE: through non-profit housing providers, private market landlords, or community agencies — NOT the Centralized Waiting List
URLS: 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: glossary dated 2019, linked from a page mod 2025-12-22
FINDER_CONFIDENCE: medium — glossary-sourced, needs a currency check
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: No disability hook, but the "no Centralized Waiting List" rule is a materially different route worth confirming as live before it is carried.
SOURCE_SECTION: 03_cmsm.md §O3; 03_sub_housing.md §4.5

### 108. Toronto Non-profit Rent Supplement Program
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "…provides a rent-geared-to-income subsidy to qualified households living in what would otherwise be market rent units in social housing (known as Market Rate Rental Housing). Selection of households is through the Centralized Waiting List."
AGES: —
COST: RGI subsidy
ROUTE: Centralized Waiting List
URLS: 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: glossary dated 2019, linked from a page mod 2025-12-22
FINDER_CONFIDENCE: medium — glossary-sourced
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: No disability hook; a fourth distinct subsidy vehicle that enriches the RGI row.
SOURCE_SECTION: 03_sub_housing.md §4.5

### 109. Housing Allowance (benefit shape)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a definitional shape: "A fixed-amount housing benefit provided directly to eligible households, usually in the private rental market. It is tied to the household (portable), so it moves where they move… may not completely cover the gap between an affordable rent (defined as 30% of gross household income) and the market rent."
AGES: —
COST: fixed amount
ROUTE: n/a
URLS: 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: glossary dated 2019
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: partial — COHB (Toronto administration) is carried
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A structural distinction that clarifies the carried COHB/RGI rows, not a program in itself.
SOURCE_SECTION: 03_sub_housing.md §4.5

### 110. Portable Housing Benefit (benefit shape)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "A variable-amount housing benefit provided directly to eligible households… covers the gap between an affordable rent (defined as 30% of gross household income) and 80% of the average rent in the household's local housing market."
AGES: —
COST: variable amount
ROUTE: n/a
URLS: 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: glossary dated 2019
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Structural distinction clarifying the carried housing-benefit rows.
SOURCE_SECTION: 03_sub_housing.md §4.5

### 111. Eviction Prevention in the Community (EPIC)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "a referral-based City program that provides eviction prevention case management services to low-income households facing imminent risk of eviction"; glossary adds "Operates outside of regular business hours and offers mobile services to meet the client where they are at. Referral is required." Disability hook: none stated
AGES: —
COST: free
ROUTE: no self-referral per the City page; referral sources are Toronto Shelter Support Services and Housing Secretariat, community legal clinics, income and financial support programs, community service agencies, private-market landlords and property management companies; City page directs people to 3-1-1; a secondary source (TDIN / The Neighbourhood Group) gives EPIC Central Intake 416-397-5637 and an eligibility screen "you must be able to afford the next month's rent" — UNVERIFIED against a City page
URLS: https://www.toronto.ca/community-people/housing-shelter/rental-housing-rights-information/understand-prevent-evictions/eviction-prevention-in-the-community-epic/ HTTP 200
CONTACT: 3-1-1; unverified 416-397-5637
CURRENCY_EVIDENCE: HTTP 200 on 2026-08-18
FINDER_CONFIDENCE: high on the program, explicitly flagged unverified on the intake number and the affordability screen
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: No disability hook stated — "by the strict disability-relevance rule this is routing knowledge, not a row".
SOURCE_SECTION: 03_cmsm.md §O3; 03_sub_housing.md §4.2

### 112. The Neighbourhood Group and COSTI (EPIC delivery partners)
KIND: provider
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as agency partners delivering EPIC in part
AGES: —
COST: —
ROUTE: via EPIC referral
URLS: 03_sub_housing.md cites them from the EPIC page and TDIN; no direct agency URL loaded
CONTACT: unverified EPIC Central Intake 416-397-5637 (The Neighbourhood Group / TDIN source)
CURRENCY_EVIDENCE: none obtained for the agencies themselves
FINDER_CONFIDENCE: low — named in passing
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether either agency runs a disability-specific Toronto service of its own.
SOURCE_SECTION: 03_sub_housing.md §4.2

### 113. Homelessness Prevention Program (HPP)
KIND: program
CATCHMENT: Ontario / City of Toronto administration
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "The Homelessness Prevention Program (HPP) is a provincially funded program that supports municipalities in providing affordable…"; City site-search returns 5 hits, all budget/news/training pages, no program page
AGES: —
COST: n/a — it is the provincial transfer that funds HSF, EPIC and the grant streams
ROUTE: no resident-facing application
URLS: named on the Housing Stabilization Fund page, mod 2025-04-11
CONTACT: —
CURRENCY_EVIDENCE: HSF page mod 2025-04-11
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: A funding envelope, not a resident-facing program — "Model it (if at all) as the funder in the funder register".
SOURCE_SECTION: 03_cmsm.md §O3; 03_sub_housing.md §4.1

### 114. Housing & Homelessness Grants — eleven SSHA / Housing Secretariat funding streams
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — agency-facing funding streams: Anchor Agency Services & Supports; Street Outreach; Homelessness Prevention; Housing Focused Client Supports; Housing Access; Housing Focused System Supports; Daytime Drop-In Programs Funding; Toronto Tenant Grants Administration; Toronto Tenant Support Program; Indigenous Funding Stream; Supportive Housing
AGES: —
COST: funding term "April 1, 2025 to March 31, 2028"; recipients selected "after a comprehensive review process using a standardized methodology" — no open application for residents
ROUTE: not resident-facing; two checked in detail both fund non-profits, not households
URLS: https://www.toronto.ca/services-payments/grants-incentives-rebates/housing-homelessness-grants/ HTTP 200
CONTACT: —
CURRENCY_EVIDENCE: 2025–2028 funding term stated on the live page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: "These are the provider register, not the program register" — useful for knowing who delivers, not something a caregiver applies to.
SOURCE_SECTION: 03_sub_housing.md §4.3

### 115. "Housing Access & Support Services" — DOES NOT EXIST
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — no such program
AGES: —
COST: n/a
ROUTE: n/a
URLS: City site-search for the exact phrase "Housing Access and Support Services" → 0 hits on toronto.ca
CONTACT: —
CURRENCY_EVIDENCE: site-search run 2026-08-18
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: "No City program by that name exists; do not create a row for it" — there is a Housing Access grant stream and a Coordinated Access process, which are different things.
SOURCE_SECTION: 03_cmsm.md §O3; 03_sub_housing.md §4.8

### 116. Supports to Daily Living Program (City of Toronto)
KIND: program
CATCHMENT: City of Toronto alternative housing units
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Provides housing support services to tenants living in alternative housing units. Supports are linked to the unit and not the tenant."
AGES: —
COST: —
ROUTE: tied to the housing unit, not applied for individually
URLS: 2019 glossary PDF LOADED-OK; listed inside the Housing Stability Service System Overview (mod 2025-12-22)
CONTACT: —
CURRENCY_EVIDENCE: glossary 2019; overview page mod 2025-12-22
FINDER_CONFIDENCE: medium — glossary-sourced, individual currency check needed
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether the support package has any published disability/health eligibility, since the supports attach to the unit.
SOURCE_SECTION: 03_sub_housing.md §4.7

### 117. Layered Housing with Supports Program (City of Toronto)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Provides housing support services to people who have exited homelessness and have moved into dedicated/clustered or scattered housing units. Supports are usually linked to the unit, and not the tenant, and can be provided in the private market or through non-profit housing providers."
AGES: —
COST: —
ROUTE: tied to the unit
URLS: 2019 glossary PDF LOADED-OK; listed inside the Housing Stability Service System Overview (mod 2025-12-22)
CONTACT: —
CURRENCY_EVIDENCE: glossary 2019; overview page mod 2025-12-22
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = any published disability hook; homelessness-exit framing alone is not one.
SOURCE_SECTION: 03_sub_housing.md §4.7

### 118. Follow-up Supports Program (City of Toronto)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "…people who have exited homelessness and moved into scattered site housing units, usually in the private rental market. Services are linked to the tenant rather than the unit and can move with the tenant."
AGES: —
COST: —
ROUTE: via Coordinated Access (appears on the provider list as Housing-Focused Client Supports / Follow-Up Supports)
URLS: 2019 glossary PDF LOADED-OK; provider list mod 2026-03-25
CONTACT: —
CURRENCY_EVIDENCE: provider list mod 2026-03-25 corroborates the stream is live
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = any published disability hook; portability of supports is a useful mechanic if it is in scope.
SOURCE_SECTION: 03_sub_housing.md §4.7

### 119. Alternative Housing (City of Toronto)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "A social housing provider with a mandate to provide housing to households that are exiting homelessness… (rather than medical or mental health supports provided in supportive housing). Some Alternative Housing providers also provide additional supports through the Supports to Daily Living program. Households do not have to be on the Centralized Waiting List."
AGES: —
COST: —
ROUTE: no Centralized Waiting List requirement
URLS: 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: glossary 2019
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The definition explicitly excludes medical/mental health supports, so the disability hook is absent — but the "no waiting list" route is a settling fact worth confirming.
SOURCE_SECTION: 03_sub_housing.md §4.7

### 120. Rooming House Emergency Relocation Program (City of Toronto)
KIND: program
CATCHMENT: City of Toronto rooming houses
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Provides emergency response and eviction prevention services to tenants involved in sudden or imminent rooming house emergencies, such as fires, sudden closure, and urgent hazards. Assistance may include facilitating access to emergency housing alternatives, storage of belongings, connections to income supports and legal assistance, and support to find and keep new housing."
AGES: —
COST: —
ROUTE: not published
URLS: 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: glossary 2019, currency unchecked
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic crisis program with no disability hook stated; relevant to Habitat boarding-home residents but not a disability row on its own text.
SOURCE_SECTION: 03_sub_housing.md §4.7

### 121. Tenant Relocation Support Services (City of Toronto)
KIND: program
CATCHMENT: City of Toronto rooming house and SRO tenants
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Provides supports to rooming house and Single Room Occupancy (SRO) tenants who face eviction due to demolition, renovation or redevelopment… often negotiated through the Planning application process and provided by the developer."
AGES: —
COST: —
ROUTE: negotiated through the Planning application process; provided by the developer
URLS: 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: glossary 2019, currency unchecked
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: No disability hook; developer-provided, not a City benefit a family applies for.
SOURCE_SECTION: 03_sub_housing.md §4.7

### 122. Tenant Defence Fund Program (Tenant Support Grant Program + Outreach and Organizing Program)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — administered by SSHA; grants to tenant GROUPS for legal representation on AGI applications, demolition/condo conversion appeals
AGES: —
COST: grants to tenant groups, not individuals
ROUTE: group application
URLS: 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: glossary 2019; also appears as "Toronto Tenant Grants Administration" and "Toronto Tenant Support Program" among the eleven live grant streams
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Group-facing, no disability hook; the project carries community legal clinics for individual tenant legal help.
SOURCE_SECTION: 03_sub_housing.md §4.7, §4.3

### 123. Financial Trusteeship (City of Toronto)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Provides money management assistance to ensure that rent is paid on time to avoid eviction"; no disability hook stated, though the function is one disabled tenants commonly need
AGES: —
COST: —
ROUTE: not published
URLS: 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: glossary 2019, currency unchecked
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Borderline — trusteeship is a capacity-adjacent service; settling fact = whether the City publishes eligibility naming disability or capacity.
SOURCE_SECTION: 03_sub_housing.md §4.7

### 124. ID Clinics (City of Toronto)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Provide services to help people get the identification they need to access housing, health care, income supports, and other services."
AGES: —
COST: —
ROUTE: not published
URLS: 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: glossary 2019, currency unchecked
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income service with no disability hook — routing knowledge.
SOURCE_SECTION: 03_sub_housing.md §4.7

### 125. Housing Help Centres (City of Toronto)
KIND: provider
CATCHMENT: City of Toronto — "Designated Housing Help Centres are located throughout the city and are open to all households requesting services"
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Provide a full range of housing help services, including distribution of Toronto Rent Bank funds…"
AGES: —
COST: free
ROUTE: walk-in / open to all households
URLS: 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: glossary 2019, currency unchecked
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: partial — Toronto Rent Bank is carried; the Help Centres that distribute it are not
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = the current list of designated Housing Help Centres, which is the delivery layer under a carried row.
SOURCE_SECTION: 03_sub_housing.md §4.7

### 126. Supportive Housing for Mental Health and Addictions (MOH / Ontario Health) — boundary, not a City program
KIND: correction
CATCHMENT: Ontario
DISABILITY_HOOK: "Housing and support services for people with mental health and addiction challenges that are funded and administered by the Ministry of Health and Long Term Care and the Local Health Integration Networks. Not administered by the City of Toronto. Not to be confused with Alternative Housing."
AGES: —
COST: n/a
ROUTE: via The Access Point, not the City
URLS: 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: glossary 2019; the finder notes LHINs are defunct and the function now sits with Ontario Health, but "the boundary still holds"
FINDER_CONFIDENCE: high on the boundary
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A boundary the City draws explicitly and the project should mirror — it is why Habitat is a joint City/MOH case, and it stops a whole class of misattribution.
SOURCE_SECTION: 03_sub_housing.md §4.7

### 127. Shelter, Support and Housing Administration (SSHA) as legislated Service System Manager
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — structural fact: "Service System Manager — The organization or entity responsible for the administration of provincial and federal funding and the planning and management of the Housing Stability Service System. Shelter, Support and Housing Administration (SSHA) is the legislated Service System Manager for the City of Toronto."
AGES: —
COST: n/a
ROUTE: n/a
URLS: 2019 glossary PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: glossary 2019; SSHA has since been renamed Toronto Shelter & Support Services
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Names the legislated service-system manager for housing — structural context for the CMSM layer; note the renaming to TSSS.
SOURCE_SECTION: 03_sub_housing.md §4.0; 03_cmsm.md §I

### 128. 2019 Housing + Homelessness Service Glossary (City artefact)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a 17-page definitional artefact, "the single most valuable artefact found" by the sub-agent; source of the Habitat, Extreme Cleaning, rent supplement and §4.7 definitions
AGES: —
COST: n/a
ROUTE: n/a
URLS: https://www.toronto.ca/wp-content/uploads/2019/10/9522-housing-homlessness-services-glossary.pdf HTTP 200; still linked from https://www.toronto.ca/.../housing-stability-service-system-map-and-terms/ mod 2025-12-22
CONTACT: —
CURRENCY_EVIDENCE: content dated 2019; the linking page modified 2025-12-22 — "Caveat: the glossary content is dated 2019; the page linking it is current"
FINDER_CONFIDENCE: high on the artefact, explicitly cautious on currency of each definition
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A reusable source document, not a program; every glossary-derived candidate needs an individual currency check before it becomes a row.
SOURCE_SECTION: 03_sub_housing.md §4.0

### 129. Rent-Geared-to-Income (Maximum Shelter Allowance) Program — provider-facing
KIND: program
CATCHMENT: City of Toronto housing providers
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named as live "for providers (not residents)"
AGES: —
COST: —
ROUTE: provider-facing
URLS: live City page mod 2026-07-10
CONTACT: —
CURRENCY_EVIDENCE: page modified 2026-07-10
FINDER_CONFIDENCE: medium — named in passing
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Provider-facing administration, not a resident benefit.
SOURCE_SECTION: 03_sub_housing.md §4.5

### 130. RGI Program Administration and RGI Administration Manual — provider-facing
KIND: depth
CATCHMENT: City of Toronto housing providers
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — administration documents for providers
AGES: —
COST: n/a
ROUTE: provider-facing
URLS: live City pages mod 2026-08-12
CONTACT: —
CURRENCY_EVIDENCE: modified 2026-08-12 — the freshest housing-administration source noted
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The RGI rulebook behind a carried row — a source to mine, not a program.
SOURCE_SECTION: 03_sub_housing.md §4.5

### 131. RGI waiting list — NO general disability or accessibility priority (VERIFIED ABSENCE)
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: the absence itself is the disability fact — "There is NO general disability or medical/accessibility priority on Toronto's RGI waiting list"; the only health-based priority is terminal illness with life expectancy under two years; accessibility is handled as a unit-matching question, not a queue-position question
AGES: —
COST: n/a
ROUTE: n/a
URLS: https://www.toronto.ca/.../rent-geared-to-income-priority-access/ LOADED-OK (both URL forms), mod 2026-04-13
CONTACT: —
CURRENCY_EVIDENCE: page modified 2026-04-13
FINDER_CONFIDENCE: high — reached independently by two sweeps (finder §E and sub-agent 1 §4.6)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: "a genuine, sourced absence and is the kind of thing families are most often wrongly advised about" — carry it as an answer.
SOURCE_SECTION: 03_cmsm.md §E, §O4; 03_sub_housing.md §4.6

### 132. "Special Services Items" directive — VERIFIED ABSENCE on toronto.ca
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the City's A–U index lists a directive called "Special Services Items", but the page does not exist
AGES: —
COST: n/a
ROUTE: a caregiver following the City's own index hits a dead end
URLS: https://www.toronto.ca/.../policies-and-procedures/special-services-items/ 404; City site-search JSON API query for the exact phrase → 5 hits, none a Special Services Items page (the index itself, Funerals and Burials, Newborn Child Allowance, Extended Health Benefits, Benefits – Mandatory and Discretionary)
CONTACT: —
CURRENCY_EVIDENCE: site-search API run 2026-08-18; index page mod 2024-08-01
FINDER_CONFIDENCE: high — "My earlier 404 was correct, not a bad slug guess"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: The open-ended discretionary category is documented only by third parties; the City publishes an index entry with nothing behind it.
SOURCE_SECTION: 03_cmsm.md §Q1; 03_cmsm_hunt.md §13

### 133. City Services for People with Disabilities (City index page)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: the City's own cross-divisional index of what it offers disabled residents; names 20 services and includes Homemakers & Nurses Services — independent City confirmation that HMNS is a disability service, not a seniors service
AGES: —
COST: n/a
ROUTE: an index, not an intake
URLS: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: page modified 2026-04-16
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: "the best single starting page the City publishes" — a cross-check source, and the page whose Snow Clearing entry links back to itself.
SOURCE_SECTION: 03_cmsm.md §R; 03_cmsm_hunt.md §13

### 134. Front or Side Door Garbage Collection program (City of Toronto)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — described as "a collection accommodation for residents who cannot bring bins to the curb", listed on the City's disability index; "eligibility, documentation and renewal rules are unverified"
AGES: —
COST: —
ROUTE: via 311 (?kb=kA06g000001cvfgCAA) — the 311 article fetched returned a MISSED-COLLECTION page instead of the program page
URLS: https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cvfgCAA LOADED-OK BUT WRONG CONTENT
CONTACT: 311
CURRENCY_EVIDENCE: listed on the disability index page mod 2026-04-16
FINDER_CONFIDENCE: low-medium — "Hand to agent 01 (solid waste)"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = the program page's eligibility, documentation and renewal rules; handed to another finder's modality.
SOURCE_SECTION: 03_cmsm.md §R; 03_cmsm_hunt.md §13

### 135. Toxic Taxi (household hazardous waste pickup)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only because the City lists it as a disability service on its disability index
AGES: —
COST: —
ROUTE: 311
URLS: named on https://www.toronto.ca/.../city-services-for-people-with-disabilities/ LOADED-OK
CONTACT: 311
CURRENCY_EVIDENCE: index page mod 2026-04-16
FINDER_CONFIDENCE: low — named in passing, handed to agent 01
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether Toxic Taxi has any disability eligibility route or is a universal service the City merely tagged.
SOURCE_SECTION: 03_cmsm.md §R

### 136. Currency audit — several cited TESS directives are eight years stale
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a data-quality correction: "Benefits – Mandatory and Discretionary" last modified 2018-10-02 and "Temporary Care Assistance" 2018-10-01, so "$39.15, $84, $500/$253, $230, $274/$224 must be re-verified against current provincial rate tables before any row ships"
AGES: —
COST: n/a
ROUTE: method — City site-search JSON API returns article:modified_time per page, run from Bash with curl
URLS: https://find.toronto.ca/rest/v2/api/search?cname=www1&query=<q>&size=20 (SearchBlox, undocumented; discovered via find.toronto.ca/webui/cot/local_files/js/searchblox-script.js)
CONTACT: —
CURRENCY_EVIDENCE: fresh — Medical Items 2026-06-30, HMNS 2026-01-21, Extra Support Needs 2026-05-14, Overview of Ontario Works 2026-08-05; recent — HSF 2025-04-11, Child Care Fee Subsidy Responsibilities 2025-04-01, P&P index 2024-08-01, Funerals and Burials 2024-01-25, Newborn Child Allowance 2024-01-08, Extended Health Benefits 2024-01-10; ageing — Assets/Applicant-Participant 2023-11-22; stale — Benefits Mandatory and Discretionary 2018-10-02, Temporary Care Assistance 2018-10-01, Child Care Start-Up Costs 2018-03-20, Post-Secondary Eligibility 2018-11-12
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A gate on every dollar figure in this family — must be applied before any of these rows ship.
SOURCE_SECTION: 03_cmsm.md §Q; 03_cmsm_hunt.md §13

### 137. Don Valley Community Legal Services (third-party discretionary-benefit enumeration)
KIND: provider
CATCHMENT: Toronto (Don Valley)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — used only as a third-party source enumerating OW/ODSP discretionary benefits
AGES: —
COST: n/a
ROUTE: n/a — cited as a source, not researched as an organisation
URLS: https://www.donvalleylegal.ca/blog/discretionary-benefits-for-recipients-of-ontario-works-and-ontario-disability-support-program/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: post dated April 18, 2023
FINDER_CONFIDENCE: medium as a source
ALREADY_CARRIED: no — the inventory carries six other Toronto community legal clinics but not this one
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether Don Valley Community Legal Services is a distinct Toronto legal clinic that belongs alongside the six carried clinics.
SOURCE_SECTION: 03_cmsm.md §A10; 03_cmsm_hunt.md §1

### 138. Toronto Central Healthline (corroborating service directory)
KIND: provider
CATCHMENT: Toronto Central
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — used as an independent corroborating record for Habitat Services and CICC
AGES: —
COST: n/a
ROUTE: n/a — a directory, not a service
URLS: https://www.torontocentralhealthline.ca/displayService.aspx?id=195596 LOADED-OK (Habitat); https://www.torontocentralhealthline.ca/displayservice.aspx?id=132414 (CICC) NOT LOADED
CONTACT: —
CURRENCY_EVIDENCE: Habitat record "Last Updated: May 22, 2026"
FINDER_CONFIDENCE: high as a corroboration source
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: A directory used as evidence, not a program or a local delivery agent.
SOURCE_SECTION: 03_cmsm.md §D, §F3; 03_cmsm_hunt.md §1

### 139. torontoservicedirectory.ca (community index, NOT enumerated)
KIND: depth
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — surfaced in search results but explicitly not enumerated: "that belongs to the community-index modality, not the CMSM layer"
AGES: —
COST: n/a
ROUTE: n/a
URLS: torontoservicedirectory.ca NOT LOADED
CONTACT: —
CURRENCY_EVIDENCE: none obtained
FINDER_CONFIDENCE: none — deliberately out of modality
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A whole unswept source surface; the 145-record CIOC cap "was never in play for me" so this modality's yield is entirely unmeasured here.
SOURCE_SECTION: 03_cmsm_hunt.md §1

### 140. March of Dimes HVMP, Easter Seals and ADP as the non-City route for accessibility modification
KIND: correction
CATCHMENT: Ontario
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE in this family — a routing correction after the Toronto Renovates absence: "Tenant-side modification now sits with the landlord (TCHC/TSHC) or with non-City funders (March of Dimes HVMP, Easter Seals, ADP)"
AGES: —
COST: —
ROUTE: non-City funders, outside this sweep
URLS: — (named, not loaded in this family)
CONTACT: —
CURRENCY_EVIDENCE: stated as the conclusion of the 2026-08-18 site-wide sweep
FINDER_CONFIDENCE: high on the routing conclusion
ALREADY_CARRIED: no (provincial programs, likely carried elsewhere in Layer 1)
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Provincial/charitable programs rather than a local delivery agent — but the routing note is what replaces the dead home_accessibility_repair cell.
SOURCE_SECTION: 03_cmsm.md §O1; 03_sub_housing.md §1e

### 141. Ontario Works Emergency Assistance (EA) — Toronto administration
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as a status that unlocks other benefits: emergency dental covers "adults in receipt of Ontario Works (OW) Emergency Assistance (EA)"; HSF is open to "OW and Emergency Assistance clients" and to migrants in Canada under emergency humanitarian authorization receiving EA
AGES: —
COST: —
ROUTE: TESS continues to process "emergency and in-person applications" after the May 2025 provincial Centralized Intake change
URLS: dental-services directive LOADED-OK; housing-stabilization-fund directive LOADED-OK
CONTACT: 1-888-999-1142
CURRENCY_EVIDENCE: HSF directive mod 2025-04-11
FINDER_CONFIDENCE: medium — never researched as a benefit in its own right
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: No disability hook of its own, but EA status is the key that unlocks emergency dental and HSF — carry as a gating fact on those rows.
SOURCE_SECTION: 03_cmsm.md §A6, §N1, §J2

### 142. Human Services Integration front door (416-338-8888) and rotating in-person sites
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — an access fact, not an eligibility rule
AGES: —
COST: n/a
ROUTE: 416-338-8888 Mon–Fri 08:30–16:30 (Application Support Centre); option 3 for cooling devices, option 4 for funerals and burials; in-person rotates by day and site — Tuesdays 09:00–16:00 Scarborough Civic Centre 150 Borough Drive M1P 4N7; Wednesdays 09:00–16:00 Regent Park Community Centre 402 Shuter Street M5A 1X6; Thursdays 09:00–16:00 Keele Community Hub 1652 Keele St M6M 3W3
URLS: TESS locations page LOADED-OK (for the phone lines); the rotating-site detail comes from the City's benefits picker read in a browser by the orchestrator
CONTACT: 416-338-8888; 1-888-999-1142; 416-397-0292
CURRENCY_EVIDENCE: picker read in a browser 2026-08-18; TESS locations page live
FINDER_CONFIDENCE: high on the numbers from 03_cmsm.md; the rotating-site schedule is from city_benefits_picker.md (context file), not from this family
ALREADY_CARRIED: partial — TESS is carried as an organisation
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The single operational front door behind most records in this family.
SOURCE_SECTION: 03_cmsm.md §A1, §A5, §B; cross-referenced against city_benefits_picker.md

### 143. OW Health-Related Supports and Services from Other Sources — NOT SWEPT BY THIS FINDER
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — this benefit is named nowhere in 03_cmsm.md, 03_cmsm_hunt.md or 03_sub_housing.md; it appears only in the orchestrator's browser read of the City's own benefits picker, where it is one of exactly six benefits the City itself tags "People with a Disability", described as covering ambulance fees, children's dental, eye exams, physiotherapy
AGES: —
COST: —
ROUTE: —
URLS: — (no URL loaded by this finder; the City's Human Services Integration benefits picker renders client-side)
CONTACT: 416-338-8888
CURRENCY_EVIDENCE: picker read in a browser 2026-08-18
FINDER_CONFIDENCE: none — a coverage hole in this family, recorded so it is not lost
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: One of the City's own six disability-tagged benefits, and the CMSM finder tasked with sweeping the OW benefit pages never reached it — settling fact = the City directive or health-support page for this benefit.
SOURCE_SECTION: absent from all three 03-family files; cross-checked against city_benefits_picker.md

---

## CONTRADICTIONS

1. **Air conditioner availability.** 03_cmsm.md §A1 says the cooling-device benefit is open for "qualifying medical conditions (cancer, COPD, HIV, dialysis patients, etc.)" with requests accepted May 1 – July 31, 2026; city_benefits_picker.md says "Air Conditioner Assistance" is CLOSED — "Applications … are closed" — and is "seniors/pregnant/infants only". Not resolved.
2. **Toronto Renovates status.** 03_cmsm.md §H reports a search summary asserting the program was "discontinued and is not expected to be reactivated" due to insufficient provincial funding; 03_sub_housing.md §1c gives the City's own archived banner saying it "has suspended acceptance of assessment requests since January 2019" pending provincial funding confirmation — suspension pending funding vs permanent discontinuation for lack of funding. 03_sub_housing.md §1d additionally labels the "discontinued" sentence strong SECONDARY corroboration that "could not be loaded from a live or archived City page", while 03_cmsm.md §O1 presents the cell as settled.
3. **Home accessibility repair — settled or not.** 03_cmsm_hunt.md §3 says "NOT a verified absence yet; a strong quiet-ending SIGNAL… Do not close this cell on my evidence alone"; 03_cmsm.md §O1 says "VERIFIED ABSENCE, and it supersedes my §H". Both statements stand in the same finder's output at different times.
4. **web.archive.org reachability.** 03_cmsm_hunt.md §7 records "web.archive.org — Claude Code is unable to fetch from this host" as a hard block; §13 corrects it — "web.archive.org is NOT unreachable. WebFetch refuses it, but curl from Bash reaches it". The finder flags its own earlier note as wrong.
5. **Residential care subsidy location.** 03_cmsm.md §D rates it "medium on the claim that this IS the City's whole residential care subsidy" because the 2026 TSSS budget note contains no Habitat/domiciliary/residential-care string; 03_cmsm.md §O2 and 03_sub_housing.md Q5 say the City's own glossary names the "Habitat Services Program" and that Toronto runs no separate program. The budget silence and the glossary presence are not reconciled.
6. **Habitat Services funder.** habitatservices.org states "The Ministry of Health and the City of Toronto jointly fund the Habitat Services Subsidy Program" and elsewhere "Habitat Services is funded by Ontario Health"; 03_sub_housing.md Q5 quotes "funded by the City of Toronto and the Ministry of Health and Long Term Care" and notes the site "elsewhere credits Ontario Health and the Ministry of Health alongside the City". Three different funder namings.
7. **Yes I Can Nursery School address.** Published as "100 Ranleigh Avenue" and as "25 Old York Mills Rd" across sources (03_cmsm.md §F5; 03_cmsm_hunt.md §4 item 5). Unresolved by the finder.
8. **Supportive housing age floor.** 03_cmsm.md §I lists "Supportive Housing Program for Seniors (City) — appears seniors-only; sub-agent verifying"; §L then finds the floor is "59 years or older", not 65 — so ages 59–65 are in our population. The §I rejection and the §L partial-inclusion coexist.
9. **TSHC disposition.** 03_sub_housing.md Q3 verdict: "59+ only. OUT of scope" and "most naturally handled as a seniors-scoped row, not a disability row"; the same file's row-candidate table says "out of the 0–65 lens except the 59–65 band", and 03_cmsm.md §O3 says the boundary "makes TCHC and TSHC two rows, not one". Out vs a narrow row.
10. **EPIC disposition.** 03_sub_housing.md §4.2 says "Include as a general-population row with a disability-relevance note only if the project's inclusion rule allows income/crisis-based rows; by the strict disability-relevance rule this is routing knowledge, not a row"; the same file's row-candidate table lists it as "LIVE — referral-only. Row only if income/crisis rows are in scope". Conditional either way, never decided.
11. **EPIC intake.** The City page states no phone and directs to 3-1-1 with "no self-referral"; a secondary source (TDIN / The Neighbourhood Group) gives EPIC Central Intake 416-397-5637 and a screen "you must be able to afford the next month's rent". 03_sub_housing.md flags the secondary as unverified against a City page.
12. **Child care fee subsidy scope.** 03_cmsm.md §F2/§K4 establishes a disability hook ("or a parent/guardian or child has an extra support need"); city_benefits_picker.md lists "Child Care Fee Subsidy" under OUT (no disability hook). The City's own picker and the City's own eligibility prose disagree.
13. **City disability tagging vs eligibility prose.** city_benefits_picker.md: ticking "People with a Disability" returns exactly six benefits and EXCLUDES Fair Pass, Hardship Fund, Special Diet Allowance, Medical Transportation, Property Tax/Water relief and Welcome Policy — all of which 03_cmsm.md documents as disability-relevant with City prose. The City's own tag contradicts the City's own directives.
14. **Sub-agent status.** 03_cmsm_hunt.md §5 records both sub-agent files as "still running; file not yet on disk" and 03_cmsm.md §D as "Sub-agent tasked to confirm"; §11 then reports sub-agent 1 RETURNED and §12 that sub-agent 2 DID NOT RETURN on seven checks. 03_cmsm.md §O presents sub-agent 1's results as read back.
15. **Directive index completeness.** 03_cmsm_hunt.md §1 says the r.jina.ai render of the policies-and-procedures index covered "only A–I plus footer" with "no truncation marker", while the direct fetch gave the "full A–U index of ~55 directives". Two different renderings of the same page.
16. **Special Services Items directive existence.** The City's A–U index lists the directive; the City's own site-search returns no such page and the slug 404s (03_cmsm.md §Q1). The City's index contradicts the City's site.
17. **Snow clearing as a disability service.** The City's disability index page lists "Snow Clearing" as a service for people with disabilities but its link returns to the same page; the winter-maintenance page says there is no separate assistance program (03_cmsm.md §G, §R).
18. **Homemaking scope wording.** The SSLTC 2026 budget describes Supportive Housing's population as "seniors" but HMNS's as "vulnerable individuals who reside in the community" with no age word, while the HMNS page itself sits in the seniors section of toronto.ca and says "priority is given to applicants who are seniors" alongside an 18+ floor (03_cmsm.md §C, §J6).
19. **Effort counts.** 03_cmsm_hunt.md reports "~40" tool calls in §6, "~57" in §10 and "~72" in §14; and sub-agent 1 "Reported ~40 tool calls; harness recorded 90 tool uses".
20. **Toronto Renovates parent page URL.** 03_cmsm.md §H uses `…/employment-social-support/housing-support/financial-support-for-homeowners/`; 03_sub_housing.md Q1 names `…/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/` as "current canonical parent, mod. 2026-03-23". Two different canonical parents cited for the same page.
21. **Discretionary benefit reach vs the picker's OUT list.** 03_cmsm.md §A0 establishes discretionary benefits reach ODSP recipients; city_benefits_picker.md files Emergency Energy Fund, OW Home Safety Costs, OW Energy and Water Conservation, OW Transportation Benefit and OW Newborn Child Allowance under "OUT (no disability hook)" without reference to that rule.

---

## NEEDS BROWSER / UNSETTLED

- **NEEDS BROWSER #1** — `https://www.toronto.ca/community-people/employment-social-support/child-family-support/child-care-support/` — expand the "Who Can Apply" accordion and capture the verbatim eligibility list, to confirm the "or a parent/guardian or child has an extra support need" clause is still live and get the current age rules. OPEN.
- **NEEDS BROWSER #2** — `https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cva2CAA` — same content, second surface; LOADED-OK but content withheld behind the same accordion. OPEN.
- **NEEDS BROWSER #3** — `https://www.toronto.ca/.../policies-and-procedures/funerals-and-burials/` — expand the accordion for the funeral/burial amounts and estate thresholds. OPEN.
- **NEEDS BROWSER #4** — `https://www.toronto.ca/.../assistance-through-ontario-works/policies-and-procedures/` — read the L–U entries of the index and capture the real slug for "Special Services Items" and "Medical Benefits". OPEN (partly answered by the site-search absence finding for Special Services Items; "Medical Benefits" slug still unknown).
- **NEEDS BROWSER #5** — `https://www.toronto.ca/community-people/employment-social-support/health-support/eligible-emergency-dental-procedures/` — the covered-procedures list. Page later LOADED-OK in the second pass; the full procedure list may still be incomplete.
- **NEEDS BROWSER #6** — `https://find.toronto.ca/?q=Toronto%20Renovates` — JS-only site search. RETIRED, replaced by the site-search JSON API.
- **NEEDS BROWSER #7** — `https://www.wcgservices.com/` → contact/locations pages — find the Toronto Employment Ontario office address, phone, and the disability-relevant service description. OPEN.
- **JS-only:** `https://www.toronto.ca/?s=…` 302-redirects to `https://find.toronto.ca/`, a JS-only search app returning only the header. `211ontario.ca` returned a JS-only verification interstitial. The City's Human Services Integration benefits picker renders client-side and is invisible to a fetch-only agent.
- **404 / blocked:** `…/policies-and-procedures/special-services-items/` 404; `…/child-care-support/child-care-fee-subsidy-who-can-apply/`, `…/extra-support-needs/`, `…/apply-for-child-care-fee-subsidy/`, `…/who-can-apply/` all 404; `https://www.wcgservices.com/en-ca/locations/ontario/toronto` 404; TCHC `/accessibility-is-for-you` and `/unit-modifications` 404; Access Point `/eligibility` and `/housing` 404; `habitatservices.org` 403 via r.jina.ai and 403 to curl on the HTML (WordPress REST API used instead); `cela.ca` cooling-devices PDF 403; `familycare.utoronto.ca` PDF fetched but unreadable as binary.
- **"One call settles it":** Habitat Services / The Access Point formal **age floor, diagnosis gate and income test** are published nowhere findable — needs a phone verification to The Access Point, **416-640-1934**.
- **Unsettled hand-offs:** Toronto's "Special Services Items" verbatim City text (does not exist); funeral/burial amounts and estate threshold; Yes I Can Nursery School address; whether the Housing Secretariat runs a parallel residential-care line; the ICM initiative list; the WCG Toronto office and its disability hook; whether WCG extended pre-employment seats past 2025; the Front or Side Door Garbage Collection eligibility/documentation/renewal rules; Toxic Taxi's disability route; Extreme Cleaning Services currency and referral source; each 2019-glossary program's individual currency check; Crisis Priority's applicability to a disabled tenant.
- **Two web searches never run (session-wide 200-call budget exhausted):** (a) whether a Toronto **community agency** runs paid or volunteer snow shovelling for disabled residents; (b) whether the City publishes a **separate cooling-device / air-conditioner directive with amounts**.
- **Sub-agent 2 never returned.** `findings/03_sub_health.md` was absent on seven checks. Its unfulfilled brief covered Toronto Public Health clinical programs with a disability hook (Healthy Babies Healthy Children, Infant Hearing, Blind-Low Vision, Toronto Preschool Speech and Language, and the named lead agency for each); Long-Term Care and Seniors Services programs serving under-65 adults; the legdocs / staff-report sweep 2024-2026 for benefits added, capped, cut or quietly ended; and the Toronto SmartStart Hub operator.
- **legdocs PDFs are not in the toronto.ca site-search index**, and no Council/legdocs primary was located for the Toronto Renovates discontinuation.
- **CIOC / community-index modality never swept in this family** — `torontoservicedirectory.ca` surfaced but was not enumerated, so the 145-record cap "was never in play".
- **r.jina.ai silently truncated the directive index mid-alphabet (A–I only) with no truncation marker** — anyone re-running this must not treat that link dump as complete.

---

## VERIFIED ABSENCES

1. **Snow / yard assistance (municipal).** Method legs: (a) winter-maintenance property page LOADED-OK, absence stated by the source — "without the need for a separate assistance program"; (b) 311 knowledge article `?kb=kA06g000001UtYzCAK` LOADED-OK — "The City does NOT clear private property", owner responsible within 24 hours, "contact 211 Ontario for community supports"; (c) a corroborating news item on the 98% sidewalk expansion; (d) the City's disability index page lists "Snow Clearing" but links back to itself. Residual: community-agency snow clearing NOT settled — the search was never run.
2. **Toronto Renovates Homeowners Program.** Method legs: (a) live check — program URL HTTP 200 but renders the parent page, zero occurrences of "Toronto Renovates"; (b) current canonical parent page (mod 2026-03-23) lists six homeowner programs, none for repair or accessibility; (c) 311 KB article HTTP 301 to a page that no longer describes the program, with a control test proving other 311 articles land on their own content; (d) Wayback CDX via curl — 200 on 2023-06-14, 302 on 2024-02-04, 301 by 2024-09-27; (e) the last live archived capture's own banner — "suspended acceptance of assessment requests since January 2019"; (f) City site-search JSON API — "Toronto Renovates" 5 hits, none a program page; "Ontario Renovates" 3 hits, all rules-text. Residual: the "discontinued… not expected to be reactivated" sentence is secondary only.
3. **Toronto Renovates Multi-Unit Program.** Method legs: same site-search sweep; survives only as an FOI records category on Housing Secretariat – Routinely Disclosed Records (mod 2025-11-03); no live multi-unit program page.
4. **"Special Services Items" directive.** Method legs: (a) slug 404; (b) City site-search JSON API for the exact phrase — 5 hits, none a Special Services Items page (index plus four unrelated directives). Conclusion: the directive does not exist on toronto.ca despite the City's own A–U index listing it.
5. **No general disability / medical / accessibility priority on Toronto's RGI waiting list.** Method legs: (a) the RGI Priority Access page LOADED-OK (both URL forms, mod 2026-04-13), all seven categories enumerated, only terminal illness (<2 years) is health-based; (b) reached independently by two sweeps — finder §E and sub-agent 1 §4.6.
6. **Supportive Housing Program for Seniors — under-59 adults do not qualify.** Method legs: City program page LOADED-OK; eligibility read verbatim — "59 years or older" (65+ for Cliffwood Manor) and "be a tenant in one of the designated buildings".
7. **No disability-specific service line in the 2026 TSSS budget.** Method legs: the 2026 BudgetTO note PDF rendered as text via r.jina.ai and full-text searched for "Housing with Related Support", "Habitat", "domiciliary", "residential care", "per diem" — all absent except "per diem" as a generic expense category.
8. **No City-branded domiciliary hostel / residential care subsidy program under SSHA.** Method legs: City site-search for "Habitat Services" → exactly 2 hits, both City pages naming the Habitat Services Program; no separate domiciliary-hostel or residential-care program page; contrast drawn with Ottawa, which still publishes one.
9. **"Housing Access & Support Services" does not exist.** Method leg: City site-search for the exact phrase → 0 hits on toronto.ca.
10. **Purchase of Employment programs ended June 30, 2025.** Method leg: the City's own TESS 2026 budget note states the stream's final year and closure date.
11. **No City home-repair or accessibility-modification funding for low-income homeowners or tenants with disabilities today (the cell as a whole).** Method legs: absences 2 and 3 plus a review of the nearest live repair money (Multi-Tenant Houses Renovation & Repair, operator-facing, no accessibility category).

---

## NO-ELIGIBILITY-PROSE QUEUE

Records whose DISABILITY_HOOK is NO-ELIGIBILITY-PROSE:

Ontario Works Policies and Procedures directive layer · Prescription Drugs / Medication Coverage · Vision care for dependent children · Dental care for dependent children · Diabetic and surgical supplies and dressings · Batteries and repairs for mobility devices · Employment start-up benefit · Child Care Start-Up Costs · Transition Child Benefit · Prosthetic appliances · Vision care for adults / Eyeglasses Coverage · Vocational training and retraining · Travel and transportation for non-health purposes · Moving costs · Funeral and Burial Assistance · Special Services, Items and Payments · Newborn Child Allowance · Emergency Energy Fund · Neighbourhood Information Post · OW Home Energy Conservation Costs · OW Home Safety Costs · Temporary Care Assistance · AccertaClaim Servicorp Inc. · City Optical · Easter Seals Ontario · TESS 15 named offices · VHA Home HealthCare · Habitat Services Program glossary definition · Services reachable only through The Access Point · Cota — Boarding Home Site Support Program · Habitat Services on-site Housing Support Program · Habitat tenancy trap · Special Priority Program (SPP) · RGI priority — smaller unit · RGI priority — homelessness · RGI priority — youth 16–17 · RGI priority — Indigenous · Thunder Woman Healing Lodge Society · Crisis Priority (City Guideline 2019-1) · Toronto SmartStart Hub · Centre Francophone du Grand Toronto · Toronto Preschool Speech and Language Services · Healthy Babies Healthy Children · Infant Hearing Program · Blind-Low Vision Early Intervention Program · Windrow clearing service · Toronto Renovates Multi-Unit Program · Ontario Renovates asset and income exemption rules · Known-bad referral — Medical Items page · Known-bad referral — Radon & Your Health · Multi-Tenant Houses Renovation & Repair Program · Investing in Families · Ontario Seniors Dental Care Program · OW Advanced Age Item · Cliffwood Manor Assisted Living Program · TSSS 2026 budget negative · IES transition · Purchase of Employment programs ended · WCG-funded pre-employment seats · WCG Services · OW Centralized Intake moved to province · TESS Employment Services service line · OW Toronto context facts · Adult Day Programs / Adult Day Services · Tenancy Support · R-PATH · Coordinated Access to Housing & Supports · Coordinated Access Housing & Support Providers list · Rapid Rehousing Initiative (RRHI) · PATHS Supportive Housing · Commercial Rent Supplement (CRS) · Rent Supplement Program · Fixed Rate Rent Supplement Program · Toronto Non-profit Rent Supplement Program · Housing Allowance · Portable Housing Benefit · Eviction Prevention in the Community (EPIC) · The Neighbourhood Group and COSTI · Homelessness Prevention Program (HPP) · Housing & Homelessness Grants · "Housing Access & Support Services" · Supports to Daily Living Program · Layered Housing with Supports Program · Follow-up Supports Program · Alternative Housing · Rooming House Emergency Relocation Program · Tenant Relocation Support Services · Tenant Defence Fund Program · Financial Trusteeship · ID Clinics · Housing Help Centres · SSHA as legislated Service System Manager · 2019 Housing + Homelessness Service Glossary · RGI (Maximum Shelter Allowance) Program · RGI Program Administration and Manual · "Special Services Items" directive absence · Front or Side Door Garbage Collection · Toxic Taxi · Currency audit · Don Valley Community Legal Services · Toronto Central Healthline · torontoservicedirectory.ca · March of Dimes HVMP / Easter Seals / ADP routing correction · OW Emergency Assistance (EA) · Human Services Integration front door · OW Health-Related Supports and Services from Other Sources · Snow / yard assistance absence (hook is the absence sentence) · Toronto Renovates Homeowners absence (hook is the DEAD program's own prose) · Supportive Housing Program for Seniors (hook exists but is age-gated) · Habitat Services partial (age/diagnosis/income gates unpublished)

---

## SELF-COUNT

**Total records: 143.**

Counts by SUGGESTED_DISPOSITION:
- DEPTH — 40
- NEEDS-VERIFICATION — 39
- OUT-OF-SCOPE — 30
- SHIP — 25
- ABSENCE — 9
- PHONE — 0 (the one phone-settled item, Habitat / Access Point age, diagnosis and income gates, is folded into the Habitat record and listed under NEEDS BROWSER / UNSETTLED)
- ALREADY-SHIPPED — 0 (records that enrich already-carried rows — Medical Items, Hardship Fund, Housing Stabilization Fund, RGI priority access, TESS offices — are dispositioned DEPTH)

Counts by KIND: program 80 · depth 21 · provider 18 · correction 14 · absence 10.
(Ten records are KIND: absence; nine carry SUGGESTED_DISPOSITION: ABSENCE — record 143, the benefit this finder never swept, is KIND: absence but dispositioned NEEDS-VERIFICATION.)

Records with DISABILITY_HOOK = NO-ELIGIBILITY-PROSE: 105.

**I read lines 1–845 of findings/03_cmsm.md, lines 1–352 of findings/03_cmsm_hunt.md, and lines 1–400 of findings/03_sub_housing.md** — 1,597 lines in total, in full, plus inventory.md (53 lines) and city_benefits_picker.md (67 lines) for context only.

**Contradictions recorded: 21.**
