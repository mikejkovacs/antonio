# Toronto W0P2 — EXTRACT: finder 06 family (AGENCY SNOWBALL + school-boards sub-file)

Source files: `findings/06_snowball.md` (812 lines), `findings/06_snowball_hunt.md` (277 lines),
`findings/06_sub_schoolboards.md` (656 lines). Context only: `inventory.md` (53 lines).
Duplicates merged WITHIN this family only. No cross-family dedup attempted.

---

### 1. respiteservices.com Toronto + CHAP (Community Helpers for Active Participation)
KIND: correction
CATCHMENT: Toronto (platform also ran Halton, Peel, York, Durham under other hosts)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: was the screened independent respite-worker registry families hired with SSAH/Passport funds; >7,000 registered families, >1,500 screened providers
AGES: —
COST: — (was a matching registry; workers paid from SSAH/Passport)
ROUTE: was 416-322-6317 ext 1; page now directs users to "contact your local host agency for further information regarding supports in your community"
URLS: https://www.respiteservices.com/Toronto/respiteservices/chap — LOADED-OK (serves the closure notice) · https://www.supportyourway.ca/Toronto/respiteservices — SSL handshake failure TLSV1_ALERT_INTERNAL_ERROR, NOT resolved
CONTACT: 416-322-6317 ext 1 (as still published by Surrey Place's live referral list)
CURRENCY_EVIDENCE: dated closure notice, effective 1 April 2025 — "effective April 1, 2025, this site no longer operational. The Geneva Centre in Toronto, which has hosted the site since its launch, has made the difficult decision to end their role as owner and host."
FINDER_CONFIDENCE: HIGH that it ceased; UNRESOLVED whether a successor Toronto host exists
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The service is dead but the DSO host agency's live referral list still routes Toronto families to it, and the successor-host question blocks the `respite_provider` cell.
SOURCE_SECTION: 06_snowball.md — A. ENDED / STALE

### 2. Families for a Secure Future
KIND: correction
CATCHMENT: Toronto (as listed by Extend-A-Family)
DISABILITY_HOOK: "adults with developmental disabilities and supports them to become more engaged in directing their lives." (Extend-A-Family Community Links description)
AGES: adults
COST: —
ROUTE: —
URLS: https://www.familiesforasecurefuture.ca/ — DNS failure (ENOTFOUND), domain no longer resolves
CONTACT: —
CURRENCY_EVIDENCE: none — domain dead
FINDER_CONFIDENCE: HIGH that the domain is dead; LOW on whether the organisation ended or moved
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A carried organisation (Extend-A-Family) is publishing a dead referral link — the stale-referral correction is the deliverable, not a row.
SOURCE_SECTION: 06_snowball.md — A. ENDED / STALE

### 3. Cota (Cota Health)
KIND: provider
CATCHMENT: "live in the City of Toronto"; must reside "within the City of Toronto borders"; teams aligned to OHT areas — North York IST, Scarborough IST, Toronto West IST, Toronto East IST
DISABILITY_HOOK: "adults (16+ years) living with a co-occurring developmental disability and a diagnosis of serious mental illness and live in the City of Toronto"
AGES: 16+ (dual diagnosis stream)
COST: Not stated on the page; MCCSS/health-funded stream implies no fee
ROUTE: Dual Diagnosis Case Management — download and complete application form direct to Cota; APSW + Supportive Housing — via DSO Toronto Region
URLS: https://cotainspires.ca/developmental-services/ — direct fetch truncated; LOADED-OK via https://r.jina.ai/https://cotainspires.ca/developmental-services/
CONTACT: 416-785-9230 (main); DSO route 1-855-372-3858
CURRENCY_EVIDENCE: application form link versioned "2026/07"
FINDER_CONFIDENCE: HIGH — named independently by both the Surrey Place referral list and web search
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Toronto-only catchment, quoted eligibility, and the APSW + dual-diagnosis niche is not covered by any carried Toronto org.
SOURCE_SECTION: 06_snowball.md — B. HIGH-CONFIDENCE CANDIDATES

### 4. Cota — Dual Diagnosis Case Management
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: "adults (16+ years) living with a co-occurring developmental disability and a diagnosis of serious mental illness and live in the City of Toronto"
AGES: 16+
COST: Not stated; MCCSS/health-funded
ROUTE: download and complete the application form, direct to Cota (not DSO-gated)
URLS: https://cotainspires.ca/developmental-services/ — LOADED-OK via r.jina.ai
CONTACT: 416-785-9230
CURRENCY_EVIDENCE: application form versioned "2026/07"
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Quoted dual-diagnosis eligibility with a direct (non-DSO) application route — a distinct access path worth its own row.
SOURCE_SECTION: 06_snowball.md — B, Cota

### 5. Cota — Adult Protective Service Worker (APSW)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: "adults with developmental disabilities who have lower support needs" who are "living with a caregiver(s) 50+ years of age"
AGES: adults
COST: Not stated; MCCSS-funded
ROUTE: via DSO Toronto Region
URLS: https://cotainspires.ca/developmental-services/ — LOADED-OK via r.jina.ai
CONTACT: 416-785-9230; DSO 1-855-372-3858
CURRENCY_EVIDENCE: application form versioned "2026/07"
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The ageing-caregiver eligibility clause is exactly the operational detail Layer 1 wants and is not carried anywhere.
SOURCE_SECTION: 06_snowball.md — B, Cota

### 6. Cota — Supportive Housing
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: individuals "with a dual diagnosis (a developmental disability and co-occurring mental illness)"
AGES: adults
COST: Not stated
ROUTE: via DSO Toronto Region
URLS: https://cotainspires.ca/developmental-services/ — LOADED-OK via r.jina.ai
CONTACT: 416-785-9230; DSO 1-855-372-3858
CURRENCY_EVIDENCE: application form versioned "2026/07"
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Dual-diagnosis supportive housing is a distinct housing route not covered by Access to Housing or the carried orgs.
SOURCE_SECTION: 06_snowball.md — B, Cota

### 7. WoodGreen Community Services
KIND: provider
CATCHMENT: Toronto (large Toronto multi-service charity; program partnered with DSO Toronto)
DISABILITY_HOOK: "Adults 18+ with a developmental disability. Clients must be referred by Developmental Services Ontario."
AGES: 18+ (adult DD stream); children's stream separate
COST: Free
ROUTE: Referral required through DSO Toronto Region
URLS: https://www.woodgreen.org/programs/services-for-adults-with-developmental-disabilities — LOADED-OK
CONTACT: Robyn Nirmallarajan, Program Manager, (416) 578-1952; Mon–Fri 09:00–17:00
CURRENCY_EVIDENCE: program listed as "Year-round" with no end date, on a live program page
FINDER_CONFIDENCE: HIGH — explicit quoted eligibility, named program manager, direct phone
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Toronto DSO-referred DD provider with quoted eligibility and a named contact; not in inventory.
SOURCE_SECTION: 06_snowball.md — B. HIGH-CONFIDENCE CANDIDATES

### 8. WoodGreen — Services for Adults with Developmental Disabilities (APSW + Supported Independent Living)
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: "Adults 18+ with a developmental disability. Clients must be referred by Developmental Services Ontario."
AGES: 18+
COST: Free
ROUTE: DSO Toronto Region referral
URLS: https://www.woodgreen.org/programs/services-for-adults-with-developmental-disabilities — LOADED-OK
CONTACT: Robyn Nirmallarajan, (416) 578-1952
CURRENCY_EVIDENCE: "Year-round", live program page
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Two named programs (case management into housing/medical/mental health/legal/employment, plus up to one hour weekly in-person SIL support) with a quoted eligibility line.
SOURCE_SECTION: 06_snowball.md — B, WoodGreen

### 9. WoodGreen — Services for Children with Developmental Disabilities
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: sibling program linked from WoodGreen's adult DD page, title names children with developmental disabilities
AGES: children
COST: —
ROUTE: —
URLS: linked from https://www.woodgreen.org/programs/services-for-adults-with-developmental-disabilities — not individually loaded
CONTACT: —
CURRENCY_EVIDENCE: live sibling link on a current program page
FINDER_CONFIDENCE: LOW — named only, not loaded
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Named sibling program of a candidate provider; needs its own page load before it can be a row.
SOURCE_SECTION: 06_snowball.md — B, WoodGreen

### 10. WoodGreen — Services pour les Enfants ayant une Déficience Intellectuelle (French-language children's DD service)
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: French-language children's developmental-disability service named in the sibling-links block; finder flagged "worth a row of its own"
AGES: children
COST: —
ROUTE: —
URLS: linked from https://www.woodgreen.org/programs/services-for-adults-with-developmental-disabilities — not individually loaded
CONTACT: —
CURRENCY_EVIDENCE: live sibling link on a current program page
FINDER_CONFIDENCE: LOW — named only
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A French-language disability service is a distinct access path for francophone Toronto families; needs a page load first.
SOURCE_SECTION: 06_snowball.md — B, WoodGreen

### 11. WoodGreen — Parent Outreach Program / Danforth Parent Support Group
KIND: program
CATCHMENT: Toronto (Danforth Parent Support Group at 815 Danforth)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: described as serving parents of children with developmental disabilities; co-runs "Parent Share" with Community Living Toronto
AGES: parents/caregivers of children
COST: —
ROUTE: contact Bonnie Heath directly
URLS: — (surfaced via ConnectABILITY family support groups list, LOADED-OK)
CONTACT: Bonnie Heath, bheath@woodgreen.org, 416-645-6000 ext 1311
CURRENCY_EVIDENCE: listed on ConnectABILITY's maintained family-support-groups page
FINDER_CONFIDENCE: MEDIUM — named contact and phone, no dated evidence
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: In-scope caregiver support with a named contact; settling fact is a dated confirmation the group still meets.
SOURCE_SECTION: 06_snowball.md — B, WoodGreen (Also at WoodGreen)

### 12. WoodGreen — Crisis Outreach Service for Seniors (COSS)
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: seniors crisis outreach; no disability gate
AGES: seniors (65+ effectively)
COST: —
ROUTE: —
URLS: —
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: — (filtered by finder)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Seniors-only (65+) — excluded by the V1 population bound.
SOURCE_SECTION: 06_snowball.md — B, WoodGreen (FILTERED) + F. Seniors-only

### 13. Centre for Independent Living in Toronto (CILT)
KIND: provider
CATCHMENT: area served recorded as Toronto (Old Toronto); the funding itself is "portable within Ontario"
DISABILITY_HOOK: "Persons with disabilities living or planning to live independently in the community" (directory eligibility line); Direct Funding is for "adults with permanent physical disabilities to become employers of their own personal care attendants" — TRAP FLAG: despite the "Independent Living" name, eligibility is a permanent PHYSICAL disability; it does NOT serve developmental-disability-only clients
AGES: 16+
COST: Free
ROUTE: www.dfontario.ca/application ; ASAC at 416-599-2458, asac.info@cilt.ca
URLS: https://cilt.ca/programs-and-services/ — 403 Forbidden; r.jina.ai retry returned a bot-verification/CAPTCHA interstitial → NEEDS BROWSER · https://www.torontocentralhealthline.ca/displayservice.aspx?id=186326 — LOADED-OK (full record) · https://cilt.ca/wp-content/uploads/2026/04/ASAC-Application-April-2026.pdf — found via search index, not loaded
CONTACT: 365 Bloor St E, Suite 902, Toronto ON M4W 3L4 · 416-599-2458 ext 227 · toll-free 1-800-354-9950 · TTY via Bell Relay 711 · fax 416-599-3555 · dfinfo@cilt.ca · www.dfontario.ca
CURRENCY_EVIDENCE: healthline record last updated 27 July 2026; ASAC application form filename dated April 2026
FINDER_CONFIDENCE: HIGH — third-party directory record with a recent last-updated date plus a dated application form
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Toronto-based delivery agent for attendant services / self-directed personal care — a whole route Toronto families use, absent from inventory.
SOURCE_SECTION: 06_snowball.md — B. HIGH-CONFIDENCE CANDIDATES

### 14. Direct Funding Program (self-managed attendant services, delivered by CILT)
KIND: program
CATCHMENT: Ontario-wide funding, delivered from Toronto by CILT; portable within Ontario
DISABILITY_HOOK: "adults with permanent physical disabilities to become employers of their own personal care attendants"; must be an Ontario resident with a valid Ontario Health Card, 16 years of age or older
AGES: 16+
COST: Free; service cap max average 7 hours/day of attendant service (≈210 hrs in a 30-day month; 212.2 hrs/month averaged annually)
ROUTE: www.dfontario.ca/application
URLS: https://www.torontocentralhealthline.ca/displayservice.aspx?id=186326 — LOADED-OK · https://cilt.ca/programs-and-services/ — 403 + CAPTCHA, NEEDS BROWSER
CONTACT: dfinfo@cilt.ca · 416-599-2458 ext 227 · 1-800-354-9950
CURRENCY_EVIDENCE: healthline record last updated 27 July 2026
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: CILT is the local delivery agent for a province-wide fund, which is the in-scope form; the physical-disability restriction must be carried on the row.
SOURCE_SECTION: 06_snowball.md — B, CILT

### 15. Attendant Service Application Centre (ASAC) — hosted by CILT
KIND: program
CATCHMENT: Toronto-hosted; attendant-service applications
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named as the attendant-service application centre hosted by CILT; the surrounding eligibility is the Direct Funding physical-disability rule
AGES: 16+ (per the Direct Funding rule)
COST: Free
ROUTE: 416-599-2458, asac.info@cilt.ca
URLS: https://cilt.ca/wp-content/uploads/2026/04/ASAC-Application-April-2026.pdf — found via search index, NOT loaded
CONTACT: 416-599-2458 · asac.info@cilt.ca
CURRENCY_EVIDENCE: ASAC application form filename dated April 2026
FINDER_CONFIDENCE: HIGH on existence; eligibility prose not loaded
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A single application centre for attendant services is intake/routing detail that enriches the CILT row.
SOURCE_SECTION: 06_snowball.md — B, CILT

### 16. Parenting With a Disability Network (CILT)
KIND: program
CATCHMENT: Toronto (CILT-based)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: finder describes it as "a distinct, unusual service (supports for PARENTS who themselves have disabilities)"; page not loaded
AGES: —
COST: —
ROUTE: —
URLS: https://cilt.ca/programs-and-services/parenting-with-a-disability-network/ — 403 + CAPTCHA, NEEDS BROWSER, entirely unverified
CONTACT: via CILT 416-599-2458
CURRENCY_EVIDENCE: none obtained
FINDER_CONFIDENCE: LOW — unverified
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Supports for parents who themselves have disabilities is an uncovered service class; settling fact is one browser load of the CILT page.
SOURCE_SECTION: 06_snowball.md — B, CILT + hunt file NEEDS BROWSER #4

### 17. JVS Toronto
KIND: provider
CATCHMENT: "resident of Ontario" for the ODSP/Employment-Ontario streams; multiple Toronto service locations plus York Region offices
DISABILITY_HOOK: cluster of disability-specific employment programs, several DSO-referral-gated; per-program eligibility quoted in records 18–25
AGES: varies by program — 18–30, 18–29, 18+, legal working age
COST: Free for Get Ready To Work, Specialized Employment Services and ASD Job Readiness; RiseAbility is fee-for-service, price not published
ROUTE: 416-787-1151; online "Jump-start Your Job Search" form; DSO referral for the developmental-services streams
URLS: https://www.jvstoronto.org/find-a-job/disability-employment-services/ — LOADED-OK · riseability.jvstoronto.org — referenced, not loaded
CONTACT: 416-787-1151
CURRENCY_EVIDENCE: events listed through August 2026 on the live site
FINDER_CONFIDENCE: HIGH — eight programs with quoted per-program eligibility on the org's own page
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Uncarried Toronto charity delivering eight disability-specific employment programs with quoted eligibility.
SOURCE_SECTION: 06_snowball.md — B. HIGH-CONFIDENCE CANDIDATES

### 18. JVS Toronto — Get Ready To Work
KIND: program
CATCHMENT: Ontario resident; Toronto delivery
DISABILITY_HOOK: "Identify as having a disability. Not in school and not working full-time. Ontario resident, eligible to work in Canada. Actively looking for work"
AGES: not stated
COST: Free
ROUTE: 416-787-1151; online "Jump-start Your Job Search" form
URLS: https://www.jvstoronto.org/find-a-job/disability-employment-services/ — LOADED-OK
CONTACT: 416-787-1151
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Quoted self-identified-disability eligibility, free, Toronto delivery.
SOURCE_SECTION: 06_snowball.md — B, JVS Toronto

### 19. JVS Toronto — Specialized Employment Services (ODSP)
KIND: program
CATCHMENT: "must be resident of Ontario"; Toronto delivery
DISABILITY_HOOK: "Open to individuals of legal working age; receiving ODSP supports, must be resident of Ontario and eligible to work in Canada"
AGES: legal working age
COST: Free
ROUTE: 416-787-1151
URLS: https://www.jvstoronto.org/find-a-job/disability-employment-services/ — LOADED-OK
CONTACT: 416-787-1151
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: JVS is the local delivery agent for the ODSP Employment Supports stream — the in-scope form of a provincial program.
SOURCE_SECTION: 06_snowball.md — B, JVS Toronto

### 20. JVS Toronto — ASD Job Readiness Project
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: "For individuals, age 18 to 30, who have been diagnosed on the Autism Spectrum, including Asperger's, and are struggling to find or maintain employment"
AGES: 18–30
COST: Free; includes a paid work placement up to 14 weeks
ROUTE: 416-787-1151
URLS: https://www.jvstoronto.org/find-a-job/disability-employment-services/ — LOADED-OK
CONTACT: 416-787-1151
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Autism-specific, age-banded, with a paid placement value — a benefit row, not just a service listing.
SOURCE_SECTION: 06_snowball.md — B, JVS Toronto

### 21. JVS Toronto — RiseAbility Pre-Employment & Skills Development
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: "adults with developmental disabilities"
AGES: adults
COST: sold in 2/3/5-days-per-week packages — fee-for-service, price not published
ROUTE: 416-787-1151; riseability.jvstoronto.org
URLS: riseability.jvstoronto.org — referenced, NOT loaded
CONTACT: 416-787-1151
CURRENCY_EVIDENCE: events through August 2026 on the parent site
FINDER_CONFIDENCE: HIGH on eligibility; price unpublished
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Disability-gated but fee-for-service with an unpublished price; the settling fact is the published fee schedule.
SOURCE_SECTION: 06_snowball.md — B, JVS Toronto

### 22. JVS Toronto — Al Green Resource Centre
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: "individuals with learning or developmental disabilities"; "These programs require a referral from Developmental Services Ontario"
AGES: not stated
COST: not stated
ROUTE: DSO Toronto Region referral
URLS: https://www.jvstoronto.org/find-a-job/disability-employment-services/ — LOADED-OK
CONTACT: 416-787-1151
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: DSO-gated, disability-specific, quoted eligibility.
SOURCE_SECTION: 06_snowball.md — B, JVS Toronto

### 23. JVS Toronto — Developing Work Connections
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: "individuals 18 and older, with developmental disabilities"
AGES: 18+
COST: not stated
ROUTE: 416-787-1151; DSO referral for the DS streams
URLS: https://www.jvstoronto.org/find-a-job/disability-employment-services/ — LOADED-OK
CONTACT: 416-787-1151
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Quoted developmental-disability eligibility with an age floor.
SOURCE_SECTION: 06_snowball.md — B, JVS Toronto

### 24. JVS Toronto — Youth: Community Choices for Success
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: "individuals aged 18 to 29 with Dual Diagnosis. This means a mental health diagnosis coupled with a developmental disability"
AGES: 18–29
COST: not stated
ROUTE: 416-787-1151
URLS: https://www.jvstoronto.org/find-a-job/disability-employment-services/ — LOADED-OK
CONTACT: 416-787-1151
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Dual-diagnosis youth employment is an uncovered niche with quoted eligibility.
SOURCE_SECTION: 06_snowball.md — B, JVS Toronto

### 25. JVS Toronto — Person Directed Planning Initiative
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: "DSO referral required" is the only eligibility statement given
AGES: —
COST: not stated
ROUTE: DSO Toronto Region referral
URLS: https://www.jvstoronto.org/find-a-job/disability-employment-services/ — LOADED-OK
CONTACT: 416-787-1151
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: HIGH on existence; eligibility thin
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Person-directed planning overlaps conceptually with carried agencies; enriches the JVS row rather than standing alone.
SOURCE_SECTION: 06_snowball.md — B, JVS Toronto

### 26. Bob Rumball Canadian Centre of Excellence for the Deaf / Bob Rumball Foundation for the Deaf
KIND: provider
CATCHMENT: GTA (the EarlyON centre is described as the only one in the GTA); main campus in North York, Toronto
DISABILITY_HOOK: "We provide care and opportunities in a communication-rich environment that enhances the quality of life of the Deaf community."
AGES: infancy through adulthood (site claims services spanning to age 109); in-scope band 0–65
COST: Not published on the pages loaded
ROUTE: 416-449-9651 / TTY 416-449-2728
URLS: https://bobrumball.org/ — LOADED-OK
CONTACT: 2395 Bayview Ave., North York ON M2L 1A2 · 416-449-9651 · TTY 416-449-2728 · Mon–Fri 08:30–17:30
CURRENCY_EVIDENCE: news announcements dated 2026
FINDER_CONFIDENCE: HIGH for existence and Toronto service; MEDIUM on operational detail (eligibility per program, cost, intake route unpublished)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: No Deaf-serving organisation appears anywhere in the Toronto inventory — a whole uncovered disability population.
SOURCE_SECTION: 06_snowball.md — B. HIGH-CONFIDENCE CANDIDATES

### 27. Bob Rumball — Deaf/Hard-of-Hearing EarlyON Child and Family Centre
KIND: program
CATCHMENT: GTA — described as the only Deaf/HoH EarlyON Child and Family Centre in the GTA
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: Deaf/HoH-designated EarlyON centre; no written eligibility criteria loaded
AGES: early years
COST: not published
ROUTE: 416-449-9651 / TTY 416-449-2728
URLS: https://bobrumball.org/ — LOADED-OK
CONTACT: 2395 Bayview Ave., North York ON M2L 1A2 · 416-449-9651
CURRENCY_EVIDENCE: 2026-dated news on the org site
FINDER_CONFIDENCE: HIGH on existence
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Generic EarlyON is out of scope but a disability-designated EarlyON stream is in scope, and this is the one confirmed Toronto instance.
SOURCE_SECTION: 06_snowball.md — B, Bob Rumball + G (EarlyON note)

### 28. Bob Rumball — Adult Developmental Services (Deaf adults)
KIND: program
CATCHMENT: GTA / Toronto (North York campus)
DISABILITY_HOOK: "targets Deaf/deafened individuals with developmental disabilities or dual diagnoses" (residential, day programs, community participation supports)
AGES: adults (in-scope band to 65)
COST: not published
ROUTE: 416-449-9651 / TTY 416-449-2728
URLS: https://bobrumball.org/ — LOADED-OK
CONTACT: 416-449-9651 · TTY 416-449-2728
CURRENCY_EVIDENCE: 2026-dated news
FINDER_CONFIDENCE: HIGH on existence; cost and intake unpublished
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Quoted eligibility naming Deaf adults with developmental disabilities or dual diagnosis — an intersection no carried org serves.
SOURCE_SECTION: 06_snowball.md — B, Bob Rumball

### 29. Bob Rumball — Deaf mental health services
KIND: program
CATCHMENT: GTA / Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named as "Deaf mental-health services" in the org's service list; no criteria loaded
AGES: —
COST: not published
ROUTE: 416-449-9651 / TTY 416-449-2728
URLS: https://bobrumball.org/ — LOADED-OK
CONTACT: 416-449-9651
CURRENCY_EVIDENCE: 2026-dated news
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Named stream of a candidate provider; enriches the Bob Rumball row once eligibility is published.
SOURCE_SECTION: 06_snowball.md — B, Bob Rumball

### 30. Toronto Deaf Seniors' Centre (Bob Rumball)
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: Deaf-specific but age-gated at 59+
AGES: 59+
COST: —
ROUTE: —
URLS: https://bobrumball.org/ — LOADED-OK
CONTACT: 416-449-9651
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: — (filtered by finder)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Seniors-only stream (59+) — excluded by the seniors rule / V1 age bound.
SOURCE_SECTION: 06_snowball.md — B, Bob Rumball + F. Seniors-only

### 31. Bob Rumball Deaf Long Term Care (Barrie)
KIND: provider
CATCHMENT: Barrie — outside Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: Deaf long-term-care home
AGES: LTC (seniors)
COST: —
ROUTE: —
URLS: https://bobrumball.org/ — LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: — (filtered by finder)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Seniors-only long-term care and outside the Toronto catchment.
SOURCE_SECTION: 06_snowball.md — B, Bob Rumball + F. Seniors-only

### 32. Toronto Police Service — Vulnerable Persons Registry (VPR)
KIND: program
CATCHMENT: Toronto; administered through local police divisions
DISABILITY_HOOK: "a voluntary database that provides important information to first responders about the issues that vulnerable members of the community might be coping with." Entry accepted "only if it is entered by the vulnerable person named in the record, their parent or guardian or a person with power of attorney or similar authority over the individual."
AGES: No age restriction stated
COST: Free
ROUTE: online or paper application → attend your local police division with government photo ID and guardianship documentation → verification, confirmation email; entries expire after two years, renewal via supplemental report
URLS: https://www.tps.ca/services/vulnerable-persons-registry/ — direct fetch 403; LOADED-OK via https://r.jina.ai/https://www.tps.ca/services/vulnerable-persons-registry/
CONTACT: VPR@tps.ca
CURRENCY_EVIDENCE: live online submission links and active verification procedure on the current page
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Free municipal disability-specific registry with a two-year expiry rule — operational detail that makes it a row, not a mention.
SOURCE_SECTION: 06_snowball.md — B. HIGH-CONFIDENCE CANDIDATES

### 33. Variety Village (Variety – The Children's Charity of Ontario)
KIND: provider
CATCHMENT: Toronto and surrounding regions; also delivers "programming through partner facilities across Ontario" with MLSE, regional municipalities and the YMCA
DISABILITY_HOOK: "Toronto's leading inclusive community hub for fitness, recreation, and adaptive sports" with programming for "persons with a disability" — CAVEAT: facility is explicitly open to "people of all ages and abilities", so the hook is the adaptive-sport programming and the subsidy, not an eligibility restriction
AGES: all — infant/toddler 0–23 months, child 2–13, youth 14–20, adult 21–64, senior 65+, family; in-scope bands 0–64
COST: published incl. HST, effective 1 October 2025 — monthly adult $67.48, child $36.28, youth $42.90, family $136.28, infant/toddler $19.99; four-month one-time adult $375.10, child $194.75, youth $231.54, family $750.20
ROUTE: membership@varietyontario.ca / (416) 699-7167
URLS: https://www.varietyvillage.ca/ — LOADED-OK · https://www.varietyvillage.ca/membership/ — LOADED-OK (fee table + subsidy wording)
CONTACT: 3701 Danforth Avenue, Scarborough ON M1N 2G2 · (416) 699-7167 · info@varietyontario.ca
CURRENCY_EVIDENCE: fee schedule dated "effective October 1, 2025"; fall 2026 programming with registration open; hours Mon–Fri 06:00–22:00
FINDER_CONFIDENCE: HIGH — dated fee schedule and quoted subsidy wording
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Non-municipal alternative to Welcome Policy / AIS bearing on `adapted_inclusive_recreation` and `recreation_fee_subsidy`, with published prices and an income-tested subsidy.
SOURCE_SECTION: 06_snowball.md — B. HIGH-CONFIDENCE CANDIDATES

### 34. Variety Village Membership Subsidy
KIND: program
CATCHMENT: Toronto and surrounding regions
DISABILITY_HOOK: "Membership subsidies are available for individuals and families who may need financial assistance, through Variety – the Children's Charity of Ontario (Foundation)." Applicant must supply medical and financial information
AGES: all bands (in scope 0–64)
COST: subsidy against published membership fees; amount not published
ROUTE: complete a financial assistance application, provide income documentation, speak with a Membership Services Representative, supply medical and financial information
URLS: https://www.varietyvillage.ca/membership/ — LOADED-OK
CONTACT: membership@varietyontario.ca · (416) 699-7167
CURRENCY_EVIDENCE: fee schedule effective 1 October 2025
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Income-tested fee subsidy requiring medical information — income-based with a disability hook, which is in scope.
SOURCE_SECTION: 06_snowball.md — B, Variety Village

### 35. Variety – The Children's Charity of Ontario (Foundation, in its funder capacity)
KIND: provider
CATCHMENT: Ontario
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: grant-maker to families of children with disabilities
AGES: —
COST: —
ROUTE: —
URLS: —
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: — (filtered by finder)
ALREADY_CARRIED: partial — the province-wide funder register is already built
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Funder/foundation in grant-maker capacity — excluded by the funder-register rule (the Variety Village facility is kept separately, record 33).
SOURCE_SECTION: 06_snowball.md — F. Funders / foundations

### 36. ARCH Disability Law Centre
KIND: provider
CATCHMENT: Ontario (Toronto-based; in scope as a Toronto-situated body serving Toronto)
DISABILITY_HOOK: "a specialty legal clinic that practices exclusively in disability rights law"; "dedicated to defending and advancing the equality rights, entitlements, fundamental freedoms, and inclusion of persons with disabilities with low income in Ontario."
AGES: not restricted
COST: Legal Aid Ontario funded; fee not stated on the homepage
ROUTE: via https://archdisabilitylaw.ca/contact (not loaded)
URLS: https://archdisabilitylaw.ca/ — LOADED-OK · https://archdisabilitylaw.ca/contact — NOT loaded, contact details still needed
CONTACT: address published elsewhere as 425 Bloor Street East, Suite 110, Toronto ON M4W 3R4 — seen in an ARCH fact-sheet URL/title, NOT confirmed on a loaded page; treat as unverified
CURRENCY_EVIDENCE: live ARCH Updates signup and a current Anti-Ableism Policy — weak; a dated item is still wanted
FINDER_CONFIDENCE: MEDIUM-HIGH — named on BOTH the Surrey Place list and the Extend-A-Family list; contact details and a dated currency marker unverified
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Inventory carries six general community legal clinics but no specialty disability clinic — ARCH is the body those six refer disability-rights matters to; a clear `community_legal_clinic` gap.
SOURCE_SECTION: 06_snowball.md — B. HIGH-CONFIDENCE CANDIDATES

### 37. Montage Support Services (of Metropolitan Toronto)
KIND: provider
CATCHMENT: Metropolitan Toronto (from the legal name); one event location noted in Bradford ON
DISABILITY_HOOK: supports "people with developmental disabilities" and individuals "with diverse needs"; "delivers person-inspired services to people who require diverse supports" — formal eligibility criteria are NOT published on the homepage
AGES: not specified
COST: not specified; residential/SIL implies MCCSS funding + DSO referral
ROUTE: referral process not described on the homepage
URLS: https://www.montagesupport.ca/ — LOADED-OK; contact page not loaded
CONTACT: not published on the homepage — OUTSTANDING
CURRENCY_EVIDENCE: a "Gone Country" event dated 27 September 2026; an August 2026 blog post by CEO Tullio Orlando; organisation states 31 years of operation
FINDER_CONFIDENCE: MEDIUM — organisation and currency certain; eligibility, catchment boundary, ages, cost and intake route all unpublished
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Clearly a Toronto DD agency running community homes, SIL and respite (bears on `respite_provider`); the settling fact is a loaded contact/eligibility page.
SOURCE_SECTION: 06_snowball.md — C. MEDIUM-CONFIDENCE CANDIDATES

### 38. The Access Point (Toronto Mental Health and Addictions Access Point)
KIND: provider
CATCHMENT: Toronto (name and address are Toronto; catchment not stated in prose on the page loaded)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: "coordinated access to a number of services within a large network" covering mental health/addiction support and supportive housing; no DD or dual-diagnosis stream confirmed
AGES: not specified
COST: not specified
ROUTE: online https://hub.theaccesspoint.ca/referralForm_0.php or a downloadable paper form (English and French)
URLS: https://theaccesspoint.ca/ — LOADED-OK · https://theaccesspoint.ca/resources/ — NOT loaded (a further curated resource list; snowball target left on the table)
CONTACT: 145 Front St East, Unit 301, Toronto ON M5A 1E3 · (416) 640-1934 · toll-free 1-888-640-1934 · fax (416) 499-9716
CURRENCY_EVIDENCE: site footer "Copyright © 2026"; program brochure dated April 2025
FINDER_CONFIDENCE: MEDIUM — clearly operating and clearly the supportive-housing front door, but the disability hook is mental-health-general and eligibility prose is unverified
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Borderline — the settling fact is whether a developmental-disability or dual-diagnosis stream exists; it is otherwise generic mental health.
SOURCE_SECTION: 06_snowball.md — C. MEDIUM-CONFIDENCE CANDIDATES

### 39. Epilepsy Toronto
KIND: provider
CATCHMENT: Toronto-based; SeizeABILITY! described as "province-wide"; catchment prose not published; TDSB SEAC roster lists it as a Toronto "local association"
DISABILITY_HOOK: services for "people living with epilepsy and other seizure disorders"; employer product "Epilepsy Fundamentals training"; employment placement with "wage subsidies to encourage the hiring of eligible individuals"
AGES: children & youth stream; adult stream; SeizeABILITY! 16–30 — spans 0–65
COST: employment services free to job seekers; employer training "completely cost-free"; other programs not priced
ROUTE: single intake form for all services — https://forms.gle/tiL8ZnxhexYrdroK8 — "Note that wait times vary (a few days to 4 weeks) depending on your needs and the availability of the appropriate staff."
URLS: https://epilepsytoronto.org/ — LOADED-OK · https://epilepsytoronto.org/services/ — LOADED-OK · .../about-us/programs-and-services/adult-services/ — LOADED-OK · .../about-us/programs-and-services/epilepsy-employment-services/ — LOADED-OK · https://epilepsytoronto.org/programs-services/ — 404 (wrong path; correct path is /about-us/programs-and-services/)
CONTACT: (416) 964-9095 · info@epilepsytoronto.org · Kirk Raybould, Job Developer, x229; Jesse Preston, Employment & Retention Specialist, x223 · street address NOT published on the pages loaded — outstanding · email addresses masked as "[email protected]" by the fetch renderer on the services page
CURRENCY_EVIDENCE: events listed through August 2026; October 2025 news items; 2025/2026-dated Accommodations Guide; TDSB SEAC roster November 2025
FINDER_CONFIDENCE: MEDIUM (parent finder) / HIGH (school-boards sub-finder) — found independently by two modalities
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Condition-specific Toronto agency, Employment Ontario funded (a funded local delivery agent), with a caregiver stream and dual-modality corroboration.
SOURCE_SECTION: 06_snowball.md — C + 06_sub_schoolboards.md — Candidate 2 (MERGED)

### 40. Epilepsy Toronto — Adult Services
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: adult stream of an epilepsy-specific agency
AGES: adults
COST: not specified; appears free
ROUTE: single intake form https://forms.gle/tiL8ZnxhexYrdroK8
URLS: https://epilepsytoronto.org/about-us/programs-and-services/adult-services/ — LOADED-OK
CONTACT: (416) 964-9095
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Named stream that enriches the Epilepsy Toronto row.
SOURCE_SECTION: 06_snowball.md — C, Epilepsy Toronto

### 41. Epilepsy Toronto — Children & Youth Services
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: children/youth stream of an epilepsy-specific agency
AGES: children and youth
COST: not specified
ROUTE: single intake form https://forms.gle/tiL8ZnxhexYrdroK8
URLS: https://epilepsytoronto.org/about-us/programs-and-services/ — LOADED-OK (parent path)
CONTACT: (416) 964-9095
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Named stream that enriches the Epilepsy Toronto row.
SOURCE_SECTION: 06_snowball.md — C, Epilepsy Toronto

### 42. Epilepsy Toronto — Epilepsy Employment Services
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: epilepsy-specific employment service; "wage subsidies to encourage the hiring of eligible individuals"; Employment Ontario funded
AGES: working age
COST: free to job seekers; employer training "completely cost-free"
ROUTE: Kirk Raybould, Job Developer, 416-964-9095 x229; Jesse Preston x223
URLS: https://epilepsytoronto.org/about-us/programs-and-services/epilepsy-employment-services/ — LOADED-OK
CONTACT: 416-964-9095 x229 / x223
CURRENCY_EVIDENCE: events through August 2026; 2025/2026 Accommodations Guide
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: An Employment Ontario funded, condition-specific employment service with named staff and a wage-subsidy component — a benefit row.
SOURCE_SECTION: 06_snowball.md — C + 06_sub_schoolboards.md — Candidate 2

### 43. Epilepsy Toronto — SeizeABILITY!
KIND: program
CATCHMENT: described as "province-wide"
DISABILITY_HOOK: targets "youth aged 16 to 30 with epilepsy"
AGES: 16–30
COST: not specified
ROUTE: single intake form https://forms.gle/tiL8ZnxhexYrdroK8
URLS: https://epilepsytoronto.org/about-us/programs-and-services/ — LOADED-OK
CONTACT: (416) 964-9095
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Quoted age-banded, condition-specific eligibility; delivered by a Toronto agency.
SOURCE_SECTION: 06_snowball.md — C, Epilepsy Toronto

### 44. Epilepsy Toronto — Functional Seizures Services
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: "a distinct Functional Seizures Services stream"; sub-finder calls it "unusual and worth carrying as a distinguishing detail"
AGES: not specified
COST: not specified
ROUTE: single intake form https://forms.gle/tiL8ZnxhexYrdroK8
URLS: https://epilepsytoronto.org/about-us/programs-and-services/ — LOADED-OK
CONTACT: (416) 964-9095
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Distinguishing stream that enriches the Epilepsy Toronto row.
SOURCE_SECTION: 06_snowball.md — C + 06_sub_schoolboards.md — Candidate 2

### 45. Epilepsy Toronto — Public Education
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named program under an epilepsy-specific agency
AGES: —
COST: not specified
ROUTE: single intake form
URLS: https://epilepsytoronto.org/about-us/programs-and-services/ — LOADED-OK
CONTACT: (416) 964-9095
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Awareness/education activity, not a benefit — enriches the provider row.
SOURCE_SECTION: 06_snowball.md — C, Epilepsy Toronto

### 46. Epilepsy Toronto — Recreation Services
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named recreation stream of an epilepsy-specific agency
AGES: —
COST: not specified
ROUTE: single intake form
URLS: https://epilepsytoronto.org/about-us/programs-and-services/ — LOADED-OK
CONTACT: (416) 964-9095
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Bears on `adapted_inclusive_recreation` but as a stream of a provider already proposed for a row.
SOURCE_SECTION: 06_snowball.md — C, Epilepsy Toronto

### 47. Epilepsy Toronto — Securing Futures Life Skills
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named life-skills program of an epilepsy-specific agency
AGES: —
COST: not specified
ROUTE: single intake form
URLS: https://epilepsytoronto.org/about-us/programs-and-services/ — LOADED-OK
CONTACT: (416) 964-9095
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Named stream that enriches the Epilepsy Toronto row.
SOURCE_SECTION: 06_snowball.md — C + 06_sub_schoolboards.md — Candidate 2

### 48. Epilepsy Toronto — Support Groups (9 types)
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: nine named support-group types under an epilepsy-specific agency
AGES: —
COST: not specified
ROUTE: single intake form
URLS: https://epilepsytoronto.org/about-us/programs-and-services/ — LOADED-OK
CONTACT: (416) 964-9095
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Peer support, not a benefit — enriches the provider row.
SOURCE_SECTION: 06_snowball.md — C, Epilepsy Toronto

### 49. Epilepsy Toronto — Teaching Awareness Through Puppetry (TAP)
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named awareness program of an epilepsy-specific agency
AGES: —
COST: not specified
ROUTE: single intake form
URLS: https://epilepsytoronto.org/about-us/programs-and-services/ — LOADED-OK
CONTACT: (416) 964-9095
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Awareness programming, not a benefit.
SOURCE_SECTION: 06_snowball.md — C, Epilepsy Toronto

### 50. Epilepsy Toronto — UPLIFT (CBT group)
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: adult-stream CBT group at an epilepsy-specific agency
AGES: adults
COST: not specified
ROUTE: single intake form
URLS: https://epilepsytoronto.org/about-us/programs-and-services/adult-services/ — LOADED-OK
CONTACT: (416) 964-9095
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Named adult sub-program; enriches the Epilepsy Toronto row.
SOURCE_SECTION: 06_snowball.md — C, Epilepsy Toronto

### 51. Epilepsy Toronto — ACT for Caregivers
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: caregiver stream of an epilepsy-specific agency; finder flags it as "directly relevant to Antonio's user"
AGES: adult caregivers
COST: not specified
ROUTE: single intake form
URLS: https://epilepsytoronto.org/about-us/programs-and-services/adult-services/ — LOADED-OK
CONTACT: (416) 964-9095
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Caregiver-facing support that enriches the Epilepsy Toronto row; the finder singled it out as directly relevant.
SOURCE_SECTION: 06_snowball.md — C, Epilepsy Toronto

### 52. Epilepsy Toronto — SMART
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named adult-stream program at an epilepsy-specific agency
AGES: adults
COST: not specified
ROUTE: single intake form
URLS: https://epilepsytoronto.org/about-us/programs-and-services/adult-services/ — LOADED-OK
CONTACT: (416) 964-9095
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Named adult sub-program; enriches the Epilepsy Toronto row.
SOURCE_SECTION: 06_snowball.md — C, Epilepsy Toronto

### 53. Epilepsy Toronto — STREAM (memory challenges)
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: adult-stream program for memory challenges at an epilepsy-specific agency
AGES: adults
COST: not specified
ROUTE: single intake form
URLS: https://epilepsytoronto.org/about-us/programs-and-services/adult-services/ — LOADED-OK
CONTACT: (416) 964-9095
CURRENCY_EVIDENCE: events through August 2026
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Named adult sub-program; enriches the Epilepsy Toronto row.
SOURCE_SECTION: 06_snowball.md — C, Epilepsy Toronto

### 54. Brain Injury Society of Toronto (BIST)
KIND: provider
CATCHMENT: Toronto (organisation name and address); catchment prose not published
DISABILITY_HOOK: serves "Acquired Brain Injury (ABI) survivors and their families" — no formal diagnostic or age eligibility published
AGES: not published
COST: membership exists (bist.ca/join) but fee is not disclosed on the pages loaded
ROUTE: https://www.bist.ca/join
URLS: https://bist.ca/programs/ — LOADED-OK · https://bist.ca/ — LOADED-OK · https://bist.ca/about-bist/ — 404 · /support-groups, /social, /learn, /event, /brainy-boutique — not individually loaded
CONTACT: 40 St. Clair Avenue East, Suite 205, Toronto ON M4T 1M9 · 416-830-1485 · info@bist.ca
CURRENCY_EVIDENCE: dated August 2026 events on the live calendar — Women and Brain Injury Support Group (online), Brain Injury Support Group (online), Freaky Friday (in person), Summer Switch Up, community education session on Functional Neurological Disorder
FINDER_CONFIDENCE: MEDIUM — existence, address and currency solid; eligibility prose, ages and cost unpublished
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: No ABI-serving organisation appears in the Toronto inventory — a possibly-uncovered population, with a Toronto address and Aug-2026 dated activity.
SOURCE_SECTION: 06_snowball.md — C. MEDIUM-CONFIDENCE CANDIDATES

### 55. Down Syndrome Association of Toronto (DSAT)
KIND: provider
CATCHMENT: "support and empower individuals with Down Syndrome and their families throughout the GTA"; TDSB SEAC roster lists it as a Toronto "local association"; own address is a Toronto PO box; no explicit catchment sentence published
DISABILITY_HOOK: Down syndrome-specific by constitution; serves individuals with Down syndrome and their families, caregivers, siblings and support workers. TDSB SEAC contact list Nov 2025: "Down Syndrome Association of Toronto (DSAT) | www.dsat.ca 416-966-0990 | Richard Carter seac@dsat.ca". TCDSB Parent Guide Dec 2025: "Down Syndrome Association of Toronto  416-966-0990"
AGES: all ages — "New & Expectant Parent Night" through "19+ Dinner and Social"; children's programs Challenger Baseball, Dance Rock™
COST: programs vary, $5–$20 suggested; some free resources; not published per-program (sub-finder calls this a gap)
ROUTE: register online per event via dsat.ca, or contact directly; info@dsat.ca / 416-966-0990
URLS: https://www.dsat.ca/ — LOADED-OK · https://www.dsat.ca/programs — LOADED-OK
CONTACT: PO Box 40039, Liberty Village PO, Toronto ON M5V 0K7 · 416-966-0990 · info@dsat.ca
CURRENCY_EVIDENCE: recurring events through August 2026 (Tuesday Yoga Night, Thursday Yoga, Monday Cooking Class, Family Fun Day); TDSB SEAC roster November 2025; TCDSB Parent Guide December 2025
FINDER_CONFIDENCE: MEDIUM (parent finder) / HIGH (school-boards sub-finder) — found independently by two modalities
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Condition-specific Toronto association named in two dated school-board publications and found by two independent modalities.
SOURCE_SECTION: 06_snowball.md — C + 06_sub_schoolboards.md — Candidate 1 (MERGED)

### 56. Toronto Accessible Sports Council (TASC)
KIND: provider
CATCHMENT: "Toronto and Greater Toronto Area (GTA)"; mission is to "promote and facilitate accessible sport and recreation opportunities in Toronto"
DISABILITY_HOOK: serves children, youth, adults and seniors with disabilities; site cites that one in four Torontonians aged 15+ identify as having a disability
AGES: all ages; the Adaptive S.T.A.R. Award is for youth up to 25
COST: not specified
ROUTE: connect through TASC's program directory or contact TASC
URLS: https://torontoaccessiblesports.ca/ — LOADED-OK
CONTACT: (416) 910-0956 · 60 Langley Ave, Toronto ON M4K 1B5 · web contact form
CURRENCY_EVIDENCE: 2026 Adaptive S.T.A.R. Award nominations open March–May 2026; Paralacrosse event 5 June 2026; Instagram activity Feb–Mar 2026
FINDER_CONFIDENCE: MEDIUM — current and clearly in-population, but a council/directory rather than a service
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Row value is as a routing node for `adapted_inclusive_recreation`; Toronto-specific with a physical address and 2026 activity.
SOURCE_SECTION: 06_snowball.md — C. MEDIUM-CONFIDENCE CANDIDATES

### 57. Withrow Park Ball Hockey
KIND: provider
CATCHMENT: Toronto (TASC member org)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named as a TASC member organisation in TASC's adapted-sport directory
AGES: —
COST: —
ROUTE: via TASC directory
URLS: — (named on https://torontoaccessiblesports.ca/, LOADED-OK; own page not verified)
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: LOW — named, not verified
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact is whether it runs a disability-designated adapted program or is a generic community league.
SOURCE_SECTION: 06_snowball.md — C, TASC onward snowball

### 58. Lacrosse Canada
KIND: provider
CATCHMENT: national
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named as a TASC member organisation
AGES: —
COST: —
ROUTE: —
URLS: — (named on https://torontoaccessiblesports.ca/, LOADED-OK)
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: LOW
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: National sport governing body with no distinct Toronto disability service — the national-body exclusion.
SOURCE_SECTION: 06_snowball.md — C, TASC onward snowball

### 59. Lacrossing Barriers
KIND: provider
CATCHMENT: Toronto/GTA (TASC member org)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named as a TASC member organisation in an adapted-sport directory
AGES: —
COST: —
ROUTE: via TASC directory
URLS: — (named on https://torontoaccessiblesports.ca/, LOADED-OK)
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: LOW — named, not verified
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact is whether it is a Toronto-delivered adapted-sport program with published access.
SOURCE_SECTION: 06_snowball.md — C, TASC onward snowball

### 60. Variety Ontario
KIND: provider
CATCHMENT: Ontario
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named as a TASC member organisation; same body as Variety – The Children's Charity of Ontario (records 33–35)
AGES: —
COST: —
ROUTE: —
URLS: — (named on https://torontoaccessiblesports.ca/, LOADED-OK)
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: LOW
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Duplicate of the Variety Village / Variety Foundation records; adds the TASC membership as corroboration only.
SOURCE_SECTION: 06_snowball.md — C, TASC onward snowball

### 61. Cruisers Sports
KIND: provider
CATCHMENT: Toronto (described as a Toronto adapted sports club)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named as a TASC member organisation; finder calls it one of "the two most likely additional Toronto rows"
AGES: —
COST: —
ROUTE: via TASC directory
URLS: — (named on https://torontoaccessiblesports.ca/, LOADED-OK)
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: LOW-MEDIUM — flagged by the finder as a likely row
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Flagged by the finder as one of two likely additional Toronto rows; settling fact is one page load confirming programs and fees.
SOURCE_SECTION: 06_snowball.md — C, TASC onward snowball

### 62. Blind Sports (Blind Sports Ontario)
KIND: provider
CATCHMENT: not established
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named as a TASC member organisation; vision-disability-specific by name
AGES: —
COST: —
ROUTE: via TASC directory
URLS: — (named on https://torontoaccessiblesports.ca/, LOADED-OK)
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: LOW
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Disability-specific on its face; settling fact is whether it delivers a Toronto program or is a provincial governing body.
SOURCE_SECTION: 06_snowball.md — C, TASC onward snowball

### 63. Parasport Ontario
KIND: provider
CATCHMENT: Ontario
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named as a TASC member organisation; parasport by name
AGES: —
COST: —
ROUTE: via TASC directory
URLS: — (named on https://torontoaccessiblesports.ca/, LOADED-OK)
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: LOW
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Provincial sport body; settling fact is whether it has a Toronto delivery arm rather than only a governance role.
SOURCE_SECTION: 06_snowball.md — C, TASC onward snowball

### 64. Special Olympics Toronto
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named as a TASC member organisation; intellectual-disability-specific by constitution; finder calls it one of "the two most likely additional Toronto rows"
AGES: —
COST: —
ROUTE: via TASC directory
URLS: — (named on https://torontoaccessiblesports.ca/, LOADED-OK)
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: LOW-MEDIUM — flagged by the finder as a likely row
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Disability-specific and Toronto-named; settling fact is one page load confirming programs, ages and fees.
SOURCE_SECTION: 06_snowball.md — C, TASC onward snowball

### 65. Toronto Family Network
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: "provides support and information to families navigating the education system and other sectors involving their family members with a disability."
AGES: not specified (education focus implies school-age plus transition)
COST: not specified
ROUTE: 416-484-1536 · torontofamilynetwork@gmail.com
URLS: https://family-alliance.com/affiliated-networks/toronto-family-network/ — LOADED-OK
CONTACT: 416-484-1536 · torontofamilynetwork@gmail.com; leads Janis Jaffe-White and Reva Schafer; corroborated independently on ConnectABILITY's family-support-groups list
CURRENCY_EVIDENCE: NONE FOUND — no date on either page
FINDER_CONFIDENCE: LOW-MEDIUM — two independent sources with the same phone number, but no dated evidence it currently runs; volunteer network with a gmail address
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Quoted disability hook and dual sourcing, but zero currency evidence — the settling fact is any dated proof of current operation.
SOURCE_SECTION: 06_snowball.md — C. MEDIUM-CONFIDENCE CANDIDATES

### 66. Family Alliance Ontario
KIND: provider
CATCHMENT: Ontario (hosts affiliated networks including Toronto Family Network)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: parent body of the Toronto Family Network affiliate; disability-family focus inferred from the affiliate description
AGES: —
COST: —
ROUTE: via family-alliance.com
URLS: https://family-alliance.com/affiliated-networks/toronto-family-network/ — LOADED-OK (affiliate page only)
CONTACT: —
CURRENCY_EVIDENCE: none — no date on the page
FINDER_CONFIDENCE: LOW
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Provincial umbrella body with no distinct Toronto service of its own — only the Toronto affiliate (record 65) is the local unit.
SOURCE_SECTION: 06_snowball_hunt.md — Sources walked / web search 2
