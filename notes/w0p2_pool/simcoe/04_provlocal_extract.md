# Simcoe W0P2 — STRUCTURED EXTRACT of the 04-PROVLOCAL file family
Source files: `simcoe/04_provlocal.md` · `simcoe/04_provlocal_hunt.md` · `simcoe/04_sub_a_adp_lao.md` · `simcoe/04_sub_b_smdhu.md`
Modality: provincial/federal programme → its LOCAL DELIVERY AGENT in Simcoe County, Barrie and Orillia.
Judged ALREADY_CARRIED against `00_inventory_simcoe.md` **and against `data/local_resources.csv` + `data/programs.csv` read directly**. No cross-family dedup attempted.

### 1. EmployNext (powered by Serco) — Employment Ontario Service System Manager, Kitchener-Waterloo-Barrie catchment
KIND: provider
CATCHMENT: "Penetanguishene, Midland, Tay, Tiny, Gravenhurst, Severn, Oro-Medonte, Orillia, Ramara, Wasaga Beach, Collingwood, Springwater, Clearview, Essa, Innisfil, East Gwillimbury, Adjala-Tosorontio, New Tecumseth, Bradford West Gwillimbury, Shelburne, Mono, Orangeville, Minto, Wellington North, Erin, Mapleton, Centre Wellington, Woolwich, Wellesley, Perth East, Wilmot, North Dumfries, Cambridge, Puslinch, Guelph/Eramosa, Guelph." — 15 of the 16 Simcoe members plus Orillia; Barrie omitted from the list despite four Barrie provider sites and the catchment's own name
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a system manager, not a programme; the disability hook is in the providers it contracts
AGES: not published
COST: free (MLITSD-funded)
ROUTE: families do not approach the SSM; they approach a contracted provider, or register at https://kwb.employnext.ca/jobseekers/
URLS: https://employnext.ca/ — LOADED-OK · https://kwb.employnext.ca/ — LOADED-OK · https://kwb.employnext.ca/service-providers/ — LOADED-OK (JS-rendered; read via browser DOM) · https://kwb.employnext.ca/about-us/ — LOADED-OK · https://www.serco.com/na/employnext — 403 · https://employnext.ca/kitchener-waterloo-barrie/ — 404 (guessed; the real form is the subdomain kwb.employnext.ca)
CONTACT: no public SSM phone published — contact form only (logged to the phone ledger)
CURRENCY_EVIDENCE: wp-json `modified` — /about-us/ 2026-06-04, /jobseekers/ 2026-05-29, hiring events to 2026-08-05; County of Simcoe news release 2026-04-21 names "EmployNext powered by Serco" as SSM for Simcoe in the KWB catchment
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: ODSP Employment Supports routes to Employment Ontario (settled by the Toronto critic), and we currently carry no body at all on the Employment Ontario side for Simcoe — so that settled routing dead-ends. This is the row that makes it land somewhere. Two independent sources for the SSM identity; catchment quoted from its own site.
SOURCE_SECTION: 04_provlocal.md — "ITEM 2 — EMPLOYMENT ONTARIO"

### 2. Deaf Access Simcoe Muskoka — Employment Ontario provider, Barrie
KIND: provider
CATCHMENT: Simcoe and Muskoka; office in Barrie; listed in the KWB SSM's own contracted-provider directory
DISABILITY_HOOK: "Deaf Access Simcoe Muskoka is a non-profit organization that works alongside individuals with hearing, speech and communication differences, including culturally Deaf, oral deaf and hard of hearing people, their families, and the community around us. We specialize in offering accessible communication and resources to help people prepare for, find, and succeed in the job they are looking for."
AGES: not published in the directory entry
COST: free — Employment Ontario funded
ROUTE: direct contact; also the destination for an ODSP recipient routed through Employment Ontario
URLS: https://kwb.employnext.ca/service-providers/ — LOADED-OK (browser DOM; the provider cards are absent from a plain fetch)
CONTACT: 11 Victoria St., Suite 214, Barrie ON L4N 6T3 · (705) 728-3577 · TTY (705) 728-3599 · info@deafaccess.ca — all from the SSM's directory card
CURRENCY_EVIDENCE: currently contracted in the SSM's live directory (site modified 2026)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The one Employment Ontario site in Simcoe with a NAMED disability stream, with quoted eligibility prose, a street address, a phone AND a TTY. We carry no Deaf/HoH-specific body for Simcoe at all.
SOURCE_SECTION: 04_provlocal.md — "ITEM 2", Deaf Access entry

### 3. Employment Ontario contracted delivery sites in Simcoe / Barrie / Orillia (14 sites)
KIND: resource
CATCHMENT: Simcoe County, Barrie and Orillia — sites physically located in the area, drawn from the KWB SSM's contracted-provider directory
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE for the generic sites — Employment Ontario is not disability-gated; the disability relevance is that ODSP Employment Supports routes here (settled). Deaf Access (record 2) is the exception with real prose.
AGES: not published
COST: free
ROUTE: walk-in / phone the individual site
URLS: https://kwb.employnext.ca/service-providers/ — LOADED-OK (browser DOM)
CONTACT: Agilec — 21 Bayview Dr Suite 201 Barrie L4N 4Y5, 705-735-0182 · Agilec — 1070 Innisfil Beach Rd Unit 1 Innisfil L9S 4T9, 705-431-6913 · Agilec — 50 Andrew St S Orillia L3V 7T5, 705-325-1203 · Career Centre — 320 Bayfield St Barrie L4M 3C1, 705-735-4906 · CONTACT Community Services — 95 Holland St W Unit 1 Bradford L3Z 2A7, 905-778-9058 · Deaf Access — 11 Victoria St Suite 214 Barrie L4N 6T3, 705-728-3577 · Focus CDC — 46 Wellington St W Unit 2 Alliston L9R 2B8, 705-435-9821 · Focus CDC — 199 Mill St W Unit 5 Angus L3W 0G3, 705-424-6335 · Focus CDC — 1 Market Lane Unit 7 Wasaga Beach L9Z 0B6, 705-429-5543 · Georgian College — 250 West St N (inside Ontario Works) Orillia L3V 8M5, 705-329-3102 · Georgian College — 1 Georgian Dr B105 Barrie L4M 3X9, 705-722-1505 · La Clé — Village Square Mall Midland / 63 rue Main Penetanguishene, 705-549-3116 · TRACKS Employment & Resource Service — 50 Hume St Collingwood L9Y 1V2, 705-444-1580 · YMCA of Simcoe/Muskoka — 334 King St Unit 1 Midland L4R 3M8, 705-528-0845
CURRENCY_EVIDENCE: the SSM's live directory; the Georgian College Orillia site is the April 2026 co-location into the County's Ontario Works office (County news release 2026-04-21)
FINDER_CONFIDENCE: high on the addresses and phones as published; medium on whether each belongs in Layer 1 as its own row
ALREADY_CARRIED: no — none of the 14 appears in the carried inventory
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Generic employment services are routing knowledge, not disability rows, under the inclusion rule — but the ADDRESS LIST is the operational tail that makes the ODSP-ES → Employment Ontario routing usable. Suggest carrying it as detail on the EmployNext row (record 1) rather than 14 rows. Deaf Access ships separately.
SOURCE_SECTION: 04_provlocal.md — "ITEM 2", provider table

### 4. SmartStart Hub at CTN (Children's Treatment Network of Simcoe York) — CELL `smartstart_or_child_access`
KIND: program
CATCHMENT: "You and your child or youth live in Simcoe County or York Region" — Toronto residents explicitly redirected to the SmartStart Hub at Surrey Place
DISABILITY_HOOK: "You have concerns about their development. No diagnosis is needed" · "You are looking for support and services for your child and family"
AGES: "Kids and youth from birth up until their 19th birthday (or until completion of high school)"
COST: "There is no cost for SmartStart Hub services"
ROUTE: call 1-866-377-0286. "Anyone! A referral can come from you, or with parent/guardian permission, a family physician, the education or health care system, children's well-being and welfare agencies, etc."
URLS: https://www.ctnsy.ca/smartstart-hub/ — LOADED-OK · https://www.ctnsy.ca/ — LOADED-OK · https://www.ctnsy.ca/sitemap.xml — 404 · https://www.ctnsy.ca/robots.txt — LOADED-OK · https://www.ctnsy.ca/wp-json/wp/v2/pages — 404 (Kentico, not WordPress)
CONTACT: 1-866-377-0286 · OAPintake@ctnsy.ca. NO Simcoe street address published — the only address on the site is the Privacy Officer's, 13175 Yonge St, Richmond Hill (logged to the phone ledger)
CURRENCY_EVIDENCE: site meta description "CTN supports approximately 42,000 kids and youth with disabilities and developmental needs and their families in Simcoe County and York Region"; the same intake number appears on ontario.ca's OAP tables last updated 2026-05-08
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partly — `loc_ctn_simcoe_york.notes` already says "SmartStart Hub single point of access 1-866-377-0286"; the quoted eligibility/age/cost prose and the no-diagnosis clause are new
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Settles the grid cell `smartstart_or_child_access` for Simcoe = CTNSY (NOT Surrey Place, which is Toronto's — the mapping is never guessable and this one is now nailed). Adds the eligibility prose a program row would need if the orchestrator wants one.
SOURCE_SECTION: 04_provlocal.md — "ITEM 3"

### 5. On Solid Ground Inc. — OAP Caregiver-Mediated Early Years provider (Project ImPACT), Barrie
KIND: provider
CATCHMENT: ontario.ca lists its OAP areas as "York and Simcoe"; its own site: "Serving Barrie - Simcoe County, York Region, Peterborough and The Kawartha's"
DISABILITY_HOOK: "Most children who are 12 to 48 months old and registered in the Ontario Autism Program are eligible to receive caregiver-mediated early years programs." — OAP registration is the diagnosis gate
AGES: 12–48 months for the OAP CMEY stream it is listed for
COST: the OAP CMEY stream is ministry-funded with no fee to the family; the clinic's other services are fee-for-service
ROUTE: OAP families are referred through AccessOAP / the CMEY selection process; the clinic also offers a "complimentary Meet & Greet"
URLS: https://www.ontario.ca/page/ontario-autism-program-caregiver-mediated-early-years-programs — LOADED-OK (names it) · https://www.osgbehaviour.ca/ — LOADED-OK · https://www.osgbehaviour.ca/contact — LOADED-OK
CONTACT: 89 Edgehill Drive, Barrie ON L4N 5W1 · (705) 984-4441 · info@osgbehaviour.ca (East office 354 Charlotte St, Peterborough K9J 3H3) — address from its own contact page; phone matches the ministry table exactly
CURRENCY_EVIDENCE: listed as a current CMEY provider on an ontario.ca page last updated 2026-05-08; its own site carries a live OAP Caregiver Program section
FINDER_CONFIDENCE: high for the OAP designation and the Barrie address; medium on how much of its offering is publicly funded
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A ministry-named OAP delivery agent with a Barrie head office that appears nowhere in our inventory. Note the mixed public/private model in the row's own words so a caregiver is not sent to a fee-for-service door thinking it is funded.
SOURCE_SECTION: 04_provlocal.md — "ITEM 4", On Solid Ground entry

### 6. Mackenzie Health — Barrie site — OAP Foundational Family Services provider
KIND: provider
CATCHMENT: ministry table lists it under Region "Central" with a Barrie service address; YSAN names it as an Entry to School delivery partner across York and Simcoe
DISABILITY_HOOK: "Everyone registered in the Ontario Autism Program is eligible to receive foundational family services."
AGES: OAP-registered children and youth (to 18)
COST: ministry-funded, no fee
ROUTE: via AccessOAP / OAP registration, then the direct line below
URLS: https://www.ontario.ca/page/ontario-autism-program-foundational-family-services — LOADED-OK (names it, with the Barrie address) · https://www.mackenziehealth.ca/programs-services/mental-health/mackenzie-health-autism-services/mackenzie-health-foundational-family-services — listed by the ministry, NOT separately loaded by me
CONTACT: 570 Bryne Dr, Unit H, Barrie, Ontario · 1-888-557-5550 ext. 2242
CURRENCY_EVIDENCE: ontario.ca page last updated 2026-04-02
FINDER_CONFIDENCE: high on the ministry designation and the Barrie address; medium on the site's own hours and intake detail
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A York hospital delivering a funded OAP stream from a Barrie address — exactly the "regional body based elsewhere whose catchment includes this area" case, and absent from our inventory. Held at NEEDS-VERIFICATION only because I did not load its own page; the ministry listing alone is strong but the operational tail is unconfirmed.
SOURCE_SECTION: 04_provlocal.md — "ITEM 4", Mackenzie Health entry

### 7. Simcoe County Infant and Child Development Program — sponsoring agency Empower Simcoe
KIND: correction
CATCHMENT: directory fields, verbatim — `Area: Simcoe County` · `Includes: Alliston, Barrie, Bradford, Collingwood, Innisfil, Midland, Orillia, Penetanguishene`
DISABILITY_HOOK: "Your child is eligible for the program: if you have concerns about your child's development from birth until they start school. No medical diagnosis is required."
AGES: birth until school entry
COST: free
ROUTE: referral to the local programme; in practice the SmartStart Hub (1-866-377-0286) is the front door
URLS: https://www.ontario.ca/page/infant-child-development-program — LOADED-OK (last updated 2026-04-15) · https://www.oaicd.ca/memberdirectory/simcoecountyinfantandchilddevelopmentprogram — LOADED-OK · https://www.oaicd.ca/wp-content/uploads/2017/06/OAICD-Directory-2022-January-2022-no-appendix.pdf — LOADED-OK **but NOT a PDF**: the 2022 PDF path 301s to the live HTML directory. Do not cite it as a 2022 document. · https://oaicd.ca/find-a-program/ — 404
CONTACT: 39 Fraser Court, Barrie, ON L4N 5J5 · 705-726-9082 ext. 2281 · fax 705-720-1083 · Manager Michele Kapteyn ext. 2377 mkapteyn@empowersimcoe.ca · Supervisor Corrie Patton ext. 2292 cpatton@empowersimcoe.ca
CURRENCY_EVIDENCE: the address and main phone match `loc_empower_simcoe`'s carried values exactly, reproduced by an independent provincial association's live directory; ontario.ca ICDP page last updated 2026-04-15
FINDER_CONFIDENCE: high
ALREADY_CARRIED: the AGENCY is carried (`loc_empower_simcoe`); the ICDP designation is NOT — it appears in neither the summary nor the notes, and `administers_programs` is empty
SUGGESTED_DISPOSITION: SHIP
RATIONALE: `prog_icdp` is a carried provincial row with NO Simcoe delivery agent attached, so a Simcoe family asking who to call about their baby's development cannot currently be routed. This attaches it, with an extension and two named staff. Filed as a correction in `00_corrections.md` (C04-1) because the fix is an edit to a carried row.
SOURCE_SECTION: 04_provlocal.md — "ITEM 6"; 00_corrections.md — C04-1

### 8. Simcoe County Preschool Speech and Language Program — RVH confirmed (NOT a correction)
KIND: correction
CATCHMENT: Simcoe County
DISABILITY_HOOK: "You can register for the program if you have concerns about your child's speech or language development. Your child is eligible for this program from birth until they start school."
AGES: birth to school entry
COST: free
ROUTE: direct registration — no diagnosis and no physician referral required
URLS: https://www.ontario.ca/page/preschool-speech-and-language-program — LOADED-OK (last updated 2026-01-20) · https://www.rvh.on.ca/areas-of-care/paediatrics/children-development-services/ — LOADED-OK
CONTACT: 705-739-5696 · toll-free 1-800-675-1979 — both identical to the numbers already carried on `loc_rvh_childrens`
CURRENCY_EVIDENCE: ontario.ca page last updated 2026-01-20 and still naming Royal Victoria Regional Health Centre
FINDER_CONFIDENCE: high
ALREADY_CARRIED: YES — and the carried row is already RIGHT
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: **Recorded as a REFUTED correction on purpose.** I went looking for a PSL correction and the diff killed it: `loc_rvh_childrens` already carries the agency, the service and both phone numbers ontario.ca publishes. The only additions are the official programme name "Simcoe County Preschool Speech and Language Program" and a ministry second source. Hamilton had 5 of 15 finder corrections refuted this way; this one is refuted before it was written.
SOURCE_SECTION: 04_provlocal.md — "ITEM 6"; 00_corrections.md — "REFUTED BY THE DIFF"

### 9. Special Services at Home — administered centrally by MCCSS Central region (Newmarket); no Simcoe local agent
KIND: absence
CATCHMENT: MCCSS Central region serves, verbatim, "Dufferin, Halton, Peel, Simcoe, Waterloo, Wellington, York"
DISABILITY_HOOK: a child must "need extra support, beyond what is expected for their age, because of a physical and/or developmental disability, so that they can take part in daily activities at home and in the community"; "be a resident of Ontario and legally entitled to live in Canada"; "be under 18 years old"; "live at home with their main caregiver or live separately from their main caregiver without support from other government-funded out-of-home (residential) services."
AGES: under 18
COST: n/a (funding programme)
ROUTE: online through TPON (https://www.tpon.gov.on.ca/indiv/#/ssah) or a paper application to the MCCSS regional office. **NOT via Catulpa** — Catulpa administers Passport only
URLS: https://www.ontario.ca/page/special-services-home — LOADED-OK (last updated 2026-04-01) · https://www.ontario.ca/page/regional-offices-ministry-children-community-and-social-services — LOADED-OK (last updated 2026-03-30) · https://www.ontario.ca/page/ministry-children-community-and-social-services-regional-offices — 404 (guessed slug)
CONTACT: MCCSS Central region, 17215 Leslie Street Unit #101, Newmarket ON L3Y 8E4 · 905-868-8900 · TTY 905-715-7759 · toll-free 1-877-669-6658
CURRENCY_EVIDENCE: both ontario.ca pages updated within the last five months (2026-04-01 and 2026-03-30)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: `prog_ssah` is carried provincially; FINDER 02 already logged the Newmarket office from a 211 record (C02-5)
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: The honest answer to "who delivers SSAH in Simcoe" is **nobody local** — and that IS the answer worth carrying, because the plausible wrong answer (Catulpa, the Passport agency) is a real door a caregiver would be sent to. Also upgrades C02-5 from registry-sourced to ministry-sourced and adds the TTY. Carries the routing trap: Simcoe's DSO is Central EAST, its MCCSS regional office is CENTRAL.
SOURCE_SECTION: 04_provlocal.md — "ITEM 7"; 00_corrections.md — C04-7

### 10. Ontario Health atHome School Health Support Services — the public-school THERAPY CARVE-OUT
KIND: correction
CATCHMENT: Simcoe — service description states coverage during school hours September–June and, for Simcoe County, "all areas north of Highway 89"; the three south municipalities fall to the Central branch (split settled, not re-derived)
DISABILITY_HOOK: all three student categories require a valid Ontario health card, registration as a student under the Education Act, and that without support the student "would experience a significant disruption in school attendance, instruction or participation"; home schooling additionally requires "a valid letter of satisfactory instruction from the local school board"
AGES: not specified on the page
COST: free
ROUTE: public and private schools — the school principal or special education representative must refer, and "eligible services will not be initiated until a referral is received from the school and an assessment and care plan have been completed by a care coordinator". Home schooling — parents self-refer on 1-833-515-1234
URLS: https://ontariohealthathome.ca/community-care/school-supports/school-support-services/ — LOADED-OK · https://ontariohealthathome.ca/services/school-health-support-services/ — 301 → /document/school-health-support-services-fact-sheet/ LOADED-OK (page shell only; the fact-sheet PDF itself not extracted) · https://ontariohealthathome.ca/region/central/ — LOADED-OK · https://www.nsmhealthline.ca/displayService.aspx?id=203498 — LOADED-OK
CONTACT: OH atHome NSM 705-721-8010, 15 Sperling Dr Suite 100 Barrie (carried) · home-schooling self-referral 1-833-515-1234 (NEW)
CURRENCY_EVIDENCE: live OH atHome programme page with current referral wording; the "north of Highway 89" line independently corroborates the boundary already logged as ORCHESTRATOR-05, now seen in a school-health rather than a home-care context
FINDER_CONFIDENCE: high on the therapy carve-out and the referral route; medium on the south-municipality question, which is left OPEN
ALREADY_CARRIED: `loc_oh_athome_nsm` is carried and its summary says it arranges "therapies, school-based services" — which reads as though OH atHome is who you call for school OT/PT/SLP
SUGGESTED_DISPOSITION: SHIP
RATIONALE: In a PUBLIC school, Ontario Health atHome states outright that "Therapy services are not offered through Ontario Health atHome" and routes families to the Children's Treatment Centre — CTNSY/RVH in Simcoe. Our current sentence sends a parent to the wrong door for the single most-asked school support. The full therapy list applies only to private schools and home schooling. Filed as C04-5.
SOURCE_SECTION: 04_provlocal.md — "ITEM 8"; 00_corrections.md — C04-5

### 11. Ontario Autism Program Core Clinical Services — no designated local agent
KIND: absence
CATCHMENT: province-wide, family-directed
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE at the local level — Core eligibility is the provincial OAP registration + invitation-to-apply process, already carried on `prog_oap_core`
AGES: as per `prog_oap_core`
COST: allocation-based
ROUTE: a family with a Core allocation chooses any provider; there is no regional assignment
URLS: https://www.ontario.ca/page/ontario-autism-program-service-providers — 404 (guessed slug; no such page) · https://www.accessoap.ca/ — LOADED-OK · https://www.accessoap.ca/service-provider-directory — 200 but resolves to /page-not-found (a soft 404) · https://www.accessoap.ca/find-a-provider — 200 but resolves to /page-not-found (soft 404)
CONTACT: —
CURRENCY_EVIDENCE: ontario.ca publishes per-region provider tables for Foundational Family Services (2026-04-02), Caregiver-Mediated Early Years (2026-05-08) and Entry to School (2026-05-08) — and conspicuously **none for Core**
FINDER_CONFIDENCE: medium — the absence of a ministry table is established, but I did NOT drive AccessOAP's logged-in provider directory in a browser, so this is not a fully verified absence by the sweep's own standard
ALREADY_CARRIED: `prog_oap_core` is carried provincially
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Records that three of the four OAP streams have a named Simcoe agent and the fourth does not, by design. Flagged medium rather than high on purpose — two AccessOAP directory URLs returned soft 404s (HTTP 200 with a not-found body), which is exactly the shape that fools a fetch-only check.
SOURCE_SECTION: 04_provlocal.md — "ITEM 4", Core Clinical Services note

### 12. Which OAP streams our carried Simcoe agencies actually deliver
KIND: correction
CATCHMENT: York Region and Simcoe County (YSAN's own catchment)
DISABILITY_HOOK: Entry to School — a child must be "registered in the Ontario Autism Program", "between three to six years old as of December 31 in the year they are starting school", and "starting kindergarten or Grade 1 for the first time". Caregiver-Mediated Early Years — "Most children who are 12 to 48 months old and registered in the Ontario Autism Program are eligible". Foundational Family Services — "Everyone registered in the Ontario Autism Program is eligible to receive foundational family services."
AGES: FFS all ages in OAP · CMEY 12–48 months · ETS 3–6 as of Dec 31
COST: ministry-funded, no fee
ROUTE: OAPintake@ctnsy.ca · 1-866-377-0286
URLS: https://www.ontario.ca/page/ontario-autism-program-entry-school-program — LOADED-OK · https://www.ontario.ca/page/ontario-autism-program-caregiver-mediated-early-years-programs — LOADED-OK · https://www.ontario.ca/page/ontario-autism-program-foundational-family-services — LOADED-OK · https://www.ysanetwork.ca/entry-to-school/ — LOADED-OK (301 to ysanetwork.ca without www) · https://www.ysanetwork.ca/caregiver-mediated-early-years-services/ — LOADED-OK (same 301)
CONTACT: YSAN / CTN intake 1-866-377-0286 · OAPintake@ctnsy.ca
CURRENCY_EVIDENCE: ontario.ca OAP pages last updated 2026-04-02 and 2026-05-08
FINDER_CONFIDENCE: high
ALREADY_CARRIED: the agencies are all carried; **the stream designations are not**, and `loc_ysan` has an EMPTY phone, intake_url and address
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The ministry's own ETS table names the delivery partners — "Kinark Child and Family Services, Children's Treatment Network, CLH Developmental Support Services, Empower Simcoe, Kerry's Place Autism Services, Mackenzie Health". Four of those six are carried Simcoe rows that say nothing about delivering an OAP stream. This turns "we carry the agency" into "we can tell a family which door delivers which stream". Filed as C04-3 (Catulpa/FFS + ext. 2099) and C04-4 (YSAN's empty fields + its two streams).
SOURCE_SECTION: 04_provlocal.md — "ITEM 4"; 00_corrections.md — C04-3, C04-4

### 13. ErinoakKids serves Simcoe for the OAP CMEY stream — carried row's catchment omits it
KIND: correction
CATCHMENT: ministry table, verbatim — "York, Simcoe, Peel, Halton, Dufferin/Wellington, Waterloo"
DISABILITY_HOOK: "Most children who are 12 to 48 months old and registered in the Ontario Autism Program are eligible to receive caregiver-mediated early years programs."
AGES: 12–48 months for this stream
COST: ministry-funded
ROUTE: intake@erinoakkids.ca · 905-855-2690 ext. 1 · 1-877-374-6625 ext. 1
URLS: https://www.ontario.ca/page/ontario-autism-program-caregiver-mediated-early-years-programs — LOADED-OK
CONTACT: 905-855-2690 ext. 1 · 1-877-374-6625 ext. 1 · intake@erinoakkids.ca
CURRENCY_EVIDENCE: ontario.ca page last updated 2026-05-08
FINDER_CONFIDENCE: high
ALREADY_CARRIED: `loc_erinoakkids` is carried with `serves_municipalities` = the 7 Peel/Halton municipalities and `service_system_region` = "Peel, Halton, Dufferin" — Simcoe and York absent from all fields
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The measured "area-by-area onboarding creates catchment errors on rows we already carry" pattern, caught on a row onboarded during Peel. NEEDS-VERIFICATION rather than SHIP because the reach is **stream-specific** — ErinoakKids delivers one OAP programme into Simcoe; it is NOT a general children's treatment centre here (CTNSY/RVH are), and a blanket catchment extension would be worse than the current omission.
SOURCE_SECTION: 00_corrections.md — C04-2

### 14. Barrie and Orillia are absent from `serves_municipalities` on ALL 22 Simcoe rows
KIND: correction
CATCHMENT: n/a — this is a field-integrity finding read out of our own repo
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — structural
AGES: —
COST: —
ROUTE: —
URLS: https://www.oaicd.ca/memberdirectory/simcoecountyinfantandchilddevelopmentprogram — LOADED-OK (names Barrie and Orillia in the ICDP catchment) · https://www.ctnsy.ca/smartstart-hub/ — LOADED-OK ("Simcoe County or York Region")
CONTACT: —
CURRENCY_EVIDENCE: both sources live 2026-08-19
FINDER_CONFIDENCE: high that the omission is systemic and wrong; the per-row fix still needs adjudication
ALREADY_CARRIED: PARTLY — ORCHESTRATOR-01 covers `loc_oh_athome_nsm` only; ORCHESTRATOR-03 covers the two crosswalk SPINE rows only. **Neither covers the other 21 `serves_municipalities` values.**
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Not one of the 15 Simcoe local_resources rows or 7 Simcoe program rows contains "Barrie" or "Orillia" in `serves_municipalities` — including `loc_county_simcoe_social`, whose own notes say it serves both cities, and `loc_empower_simcoe`, whose own address field names both. Two NEW independent sources name the cities explicitly, so the fix is not an inference from the census boundary. Held at NEEDS-VERIFICATION because a few rows may be genuinely members-only (a member-municipality transit programme should NOT be blanket-extended). Batch as one field sweep; gate consequence is already spelled out in ORCHESTRATOR-03.
SOURCE_SECTION: 00_corrections.md — C04-6

### 15. Simcoe Muskoka District Health Unit (SMDHU) — the body, eight offices
KIND: provider
CATCHMENT: "The Simcoe Muskoka District Health Unit has eight office locations across Simcoe County and the District of Muskoka." Barrie and Orillia are inside the catchment and each has its own office.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE at the organisation level — the hooks live in HBHC and the dental clinic (records 16 and 17)
AGES: all
COST: free
ROUTE: Health Connection 705-721-7520 / 1-877-721-7520, Mon–Fri 8:30–4:30; "Interpretation is available in over 200 languages"; after-hours public health emergencies 1-888-225-7851
URLS: https://www.simcoemuskokahealth.org/HealthUnit/About/Contact/Locations-and-Hours — LOADED-OK · https://www.simcoemuskokahealth.org/HealthUnit/About/Contact.aspx — LOADED-OK · https://www.simcoemuskokahealth.org/Home/About/Contact/OfficeLocations — 200 BUT WRONG BODY (serves the homepage; a dead link in SMDHU's own footer) · https://www.simcoemuskokahealth.org/sitemap.xml — 404
CONTACT: Barrie main 15 Sperling Dr, 705-721-7520, fax 705-721-1495 · Barrie clinic (dental/immunization/sexual health, appointment only) 403-80 Bradford St, 705-721-7520 · Collingwood 280 Pretty River Parkway, 705-445-0804 · Cookstown 2-25 King St South, 705-458-1103 · Midland A-925 Hugel Ave, 705-526-9324 · Orillia 120-169 Front St South, 705-325-9565 · Gravenhurst 2-5 Pineridge Gate, 705-684-9090 (Muskoka) · Huntsville 34 Chaffey St, 705-789-8813 (Muskoka)
CURRENCY_EVIDENCE: live Locations and Hours page with current lunch-closure times per office; HBHC page dated 2026-08-05
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no — `data/local_resources.csv` contains NO public-health-unit row for Simcoe at all
SUGGESTED_DISPOSITION: SHIP
RATIONALE: An entire tier of the system is missing from Layer 1 for this area. The health unit is the delivery agent for HBHC and for publicly funded dental treatment, and it is the enrolment point for Healthy Smiles Ontario — a provincial row we already carry with no Simcoe agent attached. Note there is NO Alliston/New Tecumseth office; south Simcoe is served from Cookstown.
SOURCE_SECTION: 04_sub_b_smdhu.md — "ITEM 3"

### 16. Healthy Babies Healthy Children (HBHC) — Simcoe Muskoka District Health Unit
KIND: program
CATCHMENT: Simcoe + Muskoka (SMDHU's whole catchment, including Barrie and Orillia); no narrower statement on the page
DISABILITY_HOOK: "The HBHC Program may be for you if you are pregnant, have an infant or a pre-school child, and • have concerns about your child's growth and development and need support with how you help your child reach their milestones • would like support with building and maintaining a strong bond and connection with your child • are interested in support with adjusting to postpartum changes and parenthood • need support with understanding your new baby and how to respond to them • would like support meeting your parenting goals • have other needs that make pregnancy and parenting challenging like housing, finances, your own health, being new to Canada"
AGES: "during pregnancy or any time up until children begin school" — prenatal to school entry
COST: free and voluntary — "provides free home visiting services"
ROUTE: SELF-REFERRAL ACCEPTED — "Call HBHC at (705) 721-7520 ext. 6850 OR complete and submit the Online HBHC Referral Form"; provider referral via the completed HBHC Screen faxed to 705-734-9265. GATE, quoted: "Please Note: Referral to the Program does not guarantee Home Visiting Service for Clients. Eligibility for the Home Visiting Program is based on assessments completed by a Public Health Nurse at the time of referral."
URLS: https://www.simcoemuskokahealth.org/HealthUnit/Services/HealthyBabiesHealthyChildren.aspx — LOADED-OK · https://www.simcoemuskokahealth.org/HealthUnit/Services.aspx — LOADED-OK · https://www.simcoemuskokahealth.org/Topics/PP2B — LOADED-OK
CONTACT: 705-721-7520 ext. 6850 · fax 705-734-9265 · toll-free 1-877-721-7520 · 15 Sperling Dr, Barrie
CURRENCY_EVIDENCE: page footer "Updated: August 5, 2026" — two weeks before this sweep
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no — HBHC is not carried as a program row at all
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The earliest-in-life door in the whole landscape, free, self-referrable, with a developmental-concern hook and no diagnosis requirement — and often the first professional to flag a delay. Carry the "referral does not guarantee service" gate with it so the row does not over-promise.
SOURCE_SECTION: 04_sub_b_smdhu.md — "ITEM 1"

### 17. SMDHU Dental Clinics (Barrie + Gravenhurst) — SMDHU treats ODSP and OW adults directly
KIND: program
CATCHMENT: SMDHU catchment (Simcoe + Muskoka), but only TWO treating sites — Barrie and Gravenhurst
DISABILITY_HOOK: "We provide emergency, essential and preventive dental care to eligible children, adults and seniors based on services covered under publicly funded dental programs (OW, ODSP, NIHB, OSDCP and HSO). Services are offered at our clinics in Barrie and Gravenhurst, and an appointment is required." And: "Ontario Disability Support Program (ODSP) – if you are on ODSP you are covered for basic dental care."
AGES: in-scope band 0–64 via HSO / OW / ODSP / NIHB (OSDCP is 65+ and out of scope)
COST: free at point of service with valid coverage; must present "proof of your valid coverage and identification"; dentures under OSDCP carry "a small co-pay"
ROUTE: call 1-877-721-7520 ext. 8818. "Your dental concerns will be triaged with our clinic staff, and you will be booked accordingly, or you may be offered a tele-dentistry consultation appointment with a dentist. Some appointment requests will be added to a waitlist." Caregiver accommodation, quoted: "limit your visit to one caregiver if you are a parent of a young child or a substitute decision maker for a client"
URLS: https://www.simcoemuskokahealth.org/Topics/Dental/Dental-Clinics — LOADED-OK · https://www.simcoemuskokahealth.org/Topics/Dental/FinancialHelp.aspx — LOADED-OK · https://www.simcoemuskokahealth.org/Topics/Dental — LOADED-OK · https://www.simcoemuskokahealth.org/Topics/Dental/Dental-Screening — LOADED-OK
CONTACT: Barrie — 80 Bradford Street, Suite 403, Barrie ON L4N 6S7, "Enter building via door #5" · Gravenhurst — 2-5 Pineridge Gate, Gravenhurst P1P 1Z3 · booking 1-877-721-7520 ext. 8818 · Oral Health fax 705-734-9369
CURRENCY_EVIDENCE: live first-party clinic page describing a current tele-dentistry and waitlist process; CDCP statements are current-generation
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no. `prog_healthy_smiles` is carried provincially with no Simcoe agent; `prog_toronto_public_health_dental` shows we carry this shape for Toronto but not for Simcoe
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Settles the grid cell `public_health_dental` for Simcoe. The decisive line is that an ODSP recipient aged 18–64 can be TREATED at the health unit clinic — a local delivery agent for the ODSP dental benefit that we do not carry, and the direct analogue of the Toronto row we do.
SOURCE_SECTION: 04_sub_b_smdhu.md — "ITEM 2"

### 18. The CDCP × Healthy Smiles Ontario interaction, as SMDHU states it
KIND: resource
CATCHMENT: Simcoe + Muskoka (SMDHU's statement); the underlying interaction is province-wide
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — this is a programme-interaction fact, not a programme
AGES: children under 18 (HSO+CDCP coordination) · adults (SMDHU not a CDCP provider) · 65+ out of scope
COST: —
ROUTE: children — apply to both; adults on CDCP only — "visit the Sunlife website for a list of dental providers that accept CDCP"
URLS: https://www.simcoemuskokahealth.org/Topics/Dental/FinancialHelp.aspx — LOADED-OK
CONTACT: HSO help line 705-721-7520 / 1-877-721-7520 ext. 8804
CURRENCY_EVIDENCE: SMDHU's page reflects the current expanded-CDCP position ("Eligibility for adults continues to expand")
FINDER_CONFIDENCE: high — all three statements are verbatim first-party
ALREADY_CARRIED: `prog_cdcp` and `prog_healthy_smiles` are both carried; the INTERACTION between them is not stated for Simcoe
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Three quoted statements settle a question families actually ask. Children: "Families may apply for both the Healthy Smiles Ontario program and the Canadian Dental Care Plan if eligible and benefits can be coordinated" — HSO is NOT displaced by CDCP. Adults: "SMDHU does not provide services under this plan" — a CDCP-only adult cannot be seen at the health unit clinic and must find a Sun Life participating dentist. That second one is a live routing trap.
SOURCE_SECTION: 04_sub_b_smdhu.md — "THE CDCP × HSO INTERACTION"

### 19. CTNSY Augmentative Communication Consultation Service — ADP-designated AAC clinic, Barrie
KIND: correction
CATCHMENT: "Simcoe County and York Region"
DISABILITY_HOOK: "Face-to-Face Communication: Anyone lacking functional speech to meet his or her everyday communication needs. Written Communication: Any clients being seen for Face-to-face Communication needs who are also lacking functional handwriting to meet their everyday written communication needs."
AGES: "New referrals for children and youth from birth to their 19th birthday. Some support provided to existing clients to age 21 if attending high school."
COST: ADP pays 75% of the approved price; OW, ODSP and ACSD recipients may receive up to 100% for some devices; no income test for ADP itself
ROUTE: "Referrals are accepted from Speech-Language Pathologists (preschool, school board, or private if child is not attending school). Referrals can be initiated by contacting CTN Access at 1-866-377-0286." — FAMILIES CANNOT SELF-REFER
URLS: https://web.cepp.org/wp-content/uploads/2024/09/AAC-Clinic-Mandates-as-of-September-2024.pdf — LOADED-OK (binary; extracted locally with pypdf) · https://www.ctnsy.ca/Program-Services/Augmentative-Communication-Consultation-Services.aspx — printed in the PDF, NOT FETCHED · the parallel September-2025 path — 404
CONTACT: Simcoe Resource Centre, 165 Ferris Lane, Barrie ON L4M 2Y1 · 1-877-719-4795 x2222 · fax 705-719-2405 · referrals via CTN Access 1-866-377-0286
CURRENCY_EVIDENCE: verbatim header on every page of the CEP list — "The information printed here is updated as of September 2024" — with the standing caveat "The service mandates of the AAC clinics listed are updated occasionally. Please call the clinic directly to ensure there are no changes."
FINDER_CONFIDENCE: high for the designation, catchment, ages and referral rule; medium that the mandate is unchanged today (the list is ~2 years old and self-flags drift)
ALREADY_CARRIED: CTNSY is carried as `loc_ctn_simcoe_york`; the ADP AAC authorizer designation is NOT
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The ONLY ADP-designated clinic physically located in Simcoe County, any device class — and `prog_adp` is a carried provincial row with no Simcoe authorizer attached. The SLP-must-refer rule is the operational fact that decides whether a family gets in the door.
SOURCE_SECTION: 04_sub_a_adp_lao.md — §1.1

### 20. Ontario's ADP VENDOR open data (March 2026) — 220 Simcoe sites across 12 device classes
KIND: resource
CATCHMENT: Simcoe County, Barrie and Orillia (City-column match against a 60-name place list)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — these are registries. ADP's own gate is "a long-term physical disability" (6 months or longer)
AGES: all ages
COST: ADP pays 75% of the approved price, client 25%; OW/ODSP/ACSD recipients may receive up to 100% for some devices
ROUTE: authorizer FIRST (adp@ontario.ca / 416-327-8804 / 1-800-268-6021), vendor SECOND — except adult hearing aids and prosthetics, where the assessor and the vendor are often the same body
URLS: https://data.ontario.ca/api/3/action/package_search?q=assistive+devices&rows=20 — LOADED-OK (CKAN API, 12 datasets, all `*_en_march_2026.csv`)
CONTACT: extract saved to `notes/w0p2_pool/simcoe/04_sub_a_adp_vendors_simcoe.csv` (220 rows: category, vendor, device, address, city, postal, telephone, email). Anchors: RVH Barrie 201 Georgian Dr, 705-728-9802 (hearing + cochlear) · PBO Barrie 115 Bell Farm Rd unit 100, 705-737-3021 (the ONLY myoelectric limb site in Simcoe) · Canadian Hearing Services 64 Cedar Point Dr #1412, Barrie, 705-737-3190 (the only TTY site)
CURRENCY_EVIDENCE: the filenames are the dated evidence — every file is `*_en_march_2026.csv`, five months old
FINDER_CONFIDENCE: high — first-party provincial open data read as structured CSV
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: ⚑ CROSS-AREA: **this refutes a conclusion the Toronto sweep carried forward.** "The ministry publishes no ADP list" is true of AUTHORIZERS and FALSE of VENDORS, which are published, current and geocodable — and reachable through the CKAN API at zero WebSearch cost. Recommend DEPTH not SHIP because 220 vendor sites are an operational appendix, not 220 rows; the value is the method and the per-class Simcoe counts.
SOURCE_SECTION: 04_sub_a_adp_lao.md — §1.4, §1.5

### 21. No published ADP AUTHORIZER list, any device class — verified absence
KIND: absence
CATCHMENT: province-wide
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: —
COST: —
ROUTE: the ministry's own device-class pages instruct the reader to email adp@ontario.ca for "a list of registered therapists in your area"
URLS: https://data.ontario.ca/api/3/action/package_search?q=authorizer — LOADED-OK (95 datasets, NONE ADP-related — conservation authorities, school authorities, marriage authorizations)
CONTACT: adp@ontario.ca · 416-327-8804 · 1-800-268-6021
CURRENCY_EVIDENCE: CKAN queried live 2026-08-19; vendor registries for every class were returned in the same enumeration, so the absence is of the authorizer registry specifically, not of ADP data generally
FINDER_CONFIDENCE: high — two independent methods (CKAN enumeration + the ministry's own instruction to email)
ALREADY_CARRIED: `prog_adp` is carried provincially
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Settles the ADP-authorizer question for Simcoe honestly. The one exception is communication aids, where the open data flags individual authorizers and the CEP publishes the clinic list (record 19). Also verified absent: no adult AAC clinic in Simcoe (full enumeration of all 23 designated clinics; Barrie's is paediatric-only) · no facial/ocular prosthetics vendor (0 of 35 province-wide) · no diabetes/insulin-pump, enteral or ostomy vendor registry province-wide, consistent with those classes paying a grant to the person. The four named hospitals other than RVH — Georgian Bay General, Orillia Soldiers' Memorial, Collingwood G&M, Stevenson Memorial — appear in NO ADP vendor registry (method: exhaustive City-column scan of all 13 CSVs, ~4,900 rows); that is not evidence they employ no authorizers.
SOURCE_SECTION: 04_sub_a_adp_lao.md — §1.0, §1.5, §1.6

### 22. Home and Vehicle Modification Program — administered centrally from London; no Simcoe office
KIND: absence
CATCHMENT: "Area Served: Ontario" — one province-wide intake
DISABILITY_HOOK: "A permanent Ontario resident" with "a substantial impairment caused by bodily injury, birth defect or illness that is ongoing and/or recurring and is expected to last one year or more" where "The impairment impedes mobility and results in substantial restriction in activities of daily living."
AGES: no age bar — "enable[s] children and adults with mobility restrictions to continue living in their homes"
COST: "Up to $15,000 lifetime maximum for home modifications, adaptions and devices" · "Up to $15,000 for vehicle modifications every 10 years"; applicants over $35,000 gross annual income may be required to contribute
ROUTE: application forms and guidelines on the MODC website; intake by phone/email to the London HVMP office
URLS: https://www.marchofdimes.ca/en-ca/programs/am/hvmp — LOADED-OK via r.jina.ai (direct WebFetch returned blank/Incapsula) · https://www.ontario.ca/page/home-and-vehicle-modification-program — LOADED-OK (last updated September 21, 2022) · https://www.marchofdimes.ca/en-ca/aboutus/contact — LOADED-OK via r.jina.ai · https://www.centralhealthline.ca/displayservice.aspx?id=14014 — LOADED-OK via curl · https://www.marchofdimes.ca/en-ca/programs/independence/hvmp — 404 (old path) · https://211ontario.ca/service/96510007/ — BLOCKED (Cloudflare interstitial)
CONTACT: 291 King Street, 3rd Floor, London ON N6B 1R8 · 519-642-3700 · toll-free intake 1-877-369-4867 · fax 519-432-4923 · hvmp@marchofdimes.ca · Mon–Fri 9:00–4:30
CURRENCY_EVIDENCE: centralhealthline record "last completely updated on October 1, 2025"; the MODC contact page carries the same London address today
FINDER_CONFIDENCE: high — two independent sources agree on the address and the toll-free intake
ALREADY_CARRIED: `prog_hvmp` is carried provincially
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: The honest answer to "who delivers HVMP in Simcoe" is nobody local — you phone London. Method for the absence: read MODC's own complete office directory (~25 offices) plus the healthline service record; HVMP appears exactly once, as a single London-based province-wide intake. Worth carrying precisely because a caregiver would reasonably expect a regional office.
SOURCE_SECTION: 04_sub_a_adp_lao.md — §2.1

### 23. March of Dimes Canada — Barrie office
KIND: provider
CATCHMENT: not stated on the directory; it is the nearest MODC office to all of Simcoe (the next nearest are Newmarket and Richmond Hill, both York)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE on the contact page — it is an office-directory entry. MODC's programmes are disability-scoped throughout, but this office's programme mix is unconfirmed
AGES: not published
COST: not published
ROUTE: phone the office directly; MODC Employment Services central line 1-833-612-6632 / es@marchofdimes.ca
URLS: https://www.marchofdimes.ca/en-ca/aboutus/contact — LOADED-OK via r.jina.ai · https://www.modcemploymentservices.ca/about-us/contact-us/ — BLOCKED (TLS: "unable to verify the first certificate")
CONTACT: 5 Quarry Ridge Road, Unit 206, Barrie ON L4M 7G1 · (705) 300-0572 · fax (705) 797-1904
CURRENCY_EVIDENCE: live first-party page fetched 2026-08-19
FINDER_CONFIDENCE: high for the address and phone; MEDIUM-LOW for which programmes actually run out of it — the directory labels other entries with a service (Quebec City "Employment Services", Newmarket/Maple/Peterborough "Aphasia and Communication Disabilities Program") and leaves Barrie unlabelled
ALREADY_CARRIED: no. We carry `loc_modc_employment` for HAMILTON only
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A real MODC presence in Simcoe with a verified address and phone, but shipping it without knowing what it delivers would send a caregiver to a door that may not offer what they need. VERIFIED ABSENCE alongside it: no March of Dimes office in Orillia or anywhere else in Simcoe (method: complete first-party directory read end to end).
SOURCE_SECTION: 04_sub_a_adp_lao.md — §2.2

### 24. Legal Aid Ontario — Barrie District Office
KIND: provider
CATCHMENT: established by directory enumeration, not a quoted sentence — the only LAO office within 50 km of Barrie and the only one within 100 km of Orillia (32.44 km). Functionally the district office for all of Simcoe
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE at the office level — LAO offices are financial-eligibility gated, not disability gated. The disability relevance is indirect: LAO is the funder and certificate route behind ODSP and mental-health legal work
AGES: all ages (LAO runs a separate Youth Legal Services stream)
COST: free if you pass LAO's financial eligibility test
ROUTE: call the LAO Client Service Centre 1-800-668-8258 (Mon–Fri 8–5, "help in over 300 languages", live chat 9–5) or use LAO's Service Finder; the district office handles local certificate administration
URLS: https://www.legalaid.on.ca/legal-aid-offices/ — LOADED-OK but JS-only for results; the underlying GET form works (`?location=Barrie%2C%20ON&distance=50` returns server-rendered results) · https://www.legalaid.on.ca/contact/ — LOADED-OK
CONTACT: 85 Bayfield Street, Suite 202, Barrie ON L4M 3A7 · (705) 737-3400 · English + French. LAO general 1-800-668-8258 · 416-979-1446 · TTY 711 · info@lao.on.ca
CURRENCY_EVIDENCE: live first-party directory, footer "Legal Aid Ontario © 2026"; the directory's live "current wait time" widget was rendering
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no — we carry the community legal CLINIC (`loc_simcoe_legal_clinic`), which is a different tier
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Real and verified, but LAO's district office is routing knowledge rather than a disability programme under the inclusion rule. Its value is as context on the clinic row — and record 25 is the finding that actually changes what we tell a caregiver.
SOURCE_SECTION: 04_sub_a_adp_lao.md — §4.1, §4.2

### 25. There is NO ODSP / Social Benefits Tribunal duty counsel — in Simcoe or anywhere in Ontario
KIND: absence
CATCHMENT: province-wide (established from Simcoe outward)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — structural finding about how legal help for ODSP appeals is organised
AGES: —
COST: —
ROUTE: the real route for a Simcoe ODSP appeal is the community legal clinic we already carry — Community Legal Clinic Simcoe/Haliburton/Kawartha Lakes, 71 Colborne St E, Orillia, 705-326-6444
URLS: https://www.legalaid.on.ca/legal-aid-offices/?location=Barrie%2C%20ON&distance=50 — LOADED-OK · same at distance=500 — LOADED-OK (appears to cap/paginate) · LAO `lao_services-sitemap.xml` — LOADED-OK
CONTACT: LAO 1-800-668-8258
CURRENCY_EVIDENCE: live directory, © 2026
FINDER_CONFIDENCE: high for Simcoe; high-medium for the province-wide claim (the 500 km query appears to cap its result set, so step 3 below is strong corroboration rather than an exhaustive census)
ALREADY_CARRIED: no — and nothing carried contradicts it
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Four-step method, not a fetch-only miss: (1) LAO's duty-counsel directory from Barrie at 50 km → 4 results, all Criminal or Family; (2) re-queried at 500 km and enumerated every listing returned (Barrie ×2, Newmarket ×2, Lindsay ×2, Orangeville ×2, North York Family) — every one Criminal or Family; (3) regex scan of the full 500 km result document for `social benefit|odsp|tribunal` → ZERO hits; (4) LAO's own service taxonomy places income-support appeals inside "legal clinics", not duty counsel. **This protects a family from going to the Barrie courthouse expecting help with an ODSP appeal that is not offered there.** Also verified absent: no LAO office and no duty counsel in Orillia, Midland, Collingwood or Alliston (LAO's directory from Orillia at 100 km → "Showing 1 - 1 of 1 results").
SOURCE_SECTION: 04_sub_a_adp_lao.md — §4.3, §4.4

### 26. Regional Perinatal Mental Health Program — Orillia Soldiers' Memorial Hospital
KIND: program
CATCHMENT: "Central Region North", in person and virtually
DISABILITY_HOOK: "intended for individuals 16 years of age or older who are preconception, pregnant or within one year postpartum and at risk of developing psychiatric problems and/or have a history of mental illness and/or experiencing postpartum mood disorders, anxiety disorders, psychotic disorders, or complicated perinatal related bereavement (up to one year after loss) or birth trauma"
AGES: 16 and older
COST: not stated — hospital community mental health services, presumptively OHIP-funded
ROUTE: "Referrals by phone 705-325-2201 ext. 3122, fax 705-325-0450, or in person, and can be made by anyone, including SELF-REFERRALS." Services: "clinical mental health assessments, counselling, psychotherapy, case management, and educational services"
URLS: https://www.simcoemuskokahealth.org/Topics/PP2B/PregnancyBirthPostpartum/HelpAndSupportPerinatalMentalHealth — LOADED-OK
CONTACT: 705-325-2201 ext. 3122 · fax 705-325-0450 · Orillia Soldiers' Memorial Hospital, Community Mental Health Services
CURRENCY_EVIDENCE: live SMDHU directory page; SMDHU carries a standing disclaimer that its list "does not represent a complete listing"
FINDER_CONFIDENCE: medium-high — the eligibility prose is quoted verbatim and is unusually precise, but it comes from SMDHU's curated directory rather than the hospital's own page, which was not loaded
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Clean age band (16+), an explicit diagnosis/risk gate, self-referral accepted and a direct extension — an in-scope mental-health row for Simcoe with real eligibility prose. Held at NEEDS-VERIFICATION only because the source is a curated directory carrying its own completeness disclaimer; one fetch of the hospital's page would settle it.
SOURCE_SECTION: 04_sub_b_smdhu.md — §4b

### 27. SMDHU refers but does not deliver — Infant Hearing, Preschool Speech and Language, Blind-Low Vision, Infant Child Development, and no Nurse-Family Partnership
KIND: absence
CATCHMENT: Simcoe + Muskoka
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — structural
AGES: —
COST: —
ROUTE: each appears on SMDHU's children/parenting referral directory only as an outbound link to a generic ontario.ca page; SMDHU names no local agent and claims no role
URLS: https://www.simcoemuskokahealth.org/Topics/PP2B/RaisingChildren/HelpAndSupportChildrenAndParenting — LOADED-OK · https://www.simcoemuskokahealth.org/Topics/PP2B/NewbornBaby/NewbornTestsCheckUps — LOADED-OK · https://www.simcoemuskokahealth.org/Topics/Vision-Screening — LOADED-OK (resolves to an information page with no SMDHU clinic, phone or screening event)
CONTACT: —
CURRENCY_EVIDENCE: live pages; SMDHU's Services menu lists only four services (Health Connection · Classes, Clinics & Training · HBHC · Inspection Connection)
FINDER_CONFIDENCE: high for hearing/speech/vision/blind-low-vision/ICDP; medium-high for Nurse-Family Partnership (an argument from a well-covered site tree plus the dedicated HBHC page, not a first-party denial — which no health unit would publish)
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: ⚑ This is the exact COMPLEMENT of extract records 7 and 8, reached by a different agent from the opposite direction and agreeing. SMDHU is not the ICDP or PSL agent **because Empower Simcoe and RVH are.** Two independent traces converging is the strongest confidence signal in this file. Also records that vision screening in Simcoe runs through community optometrists via OHIP + Eye See Eye Learn, not the health unit, and that HBHC is SMDHU's ONLY home-visiting programme.
SOURCE_SECTION: 04_sub_b_smdhu.md — "VERIFIED ABSENCES AT SMDHU" 1–5

### 28. Canadian Red Cross Health Equipment Loan Program does not operate in Ontario
KIND: absence
CATCHMENT: the programme's own list — "B.C., Alberta, New Brunswick, PEI, Nova Scotia, Newfoundland and Labrador, as well as the Yukon territory". Ontario is not among them
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — structural
AGES: —
COST: —
ROUTE: n/a in Ontario
URLS: https://www.redcross.ca/how-we-help/community-health-services-in-canada/health-equipment-loan-program — 403 Cloudflare on direct curl AND via r.jina.ai (jina returned only the bot-verification page = a BLOCKED fetch, not a thin page) · https://web.archive.org/web/20260106100929/... — LOADED-OK, 81 KB, full body · Wayback CDX for the URL — LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: snapshot dated 2026-01-06, seven months old; CDX shows the URL 200-ing continuously since 2015-06-18, so it is the long-standing canonical HELP page, not a stub
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: The brief's own premise — "verify whether it still runs in Simcoe or was transferred to another operator" — is refuted at the root: it never ran in Ontario, so there is nothing to transfer. Corroborated by its absence from the loan category of all five Simcoe regional directories. Worth carrying because Red Cross equipment loan is a widely assumed route that does not exist here.
SOURCE_SECTION: 04_sub_a_adp_lao.md — §3.0

### 29. Equipment loan services actually serving Simcoe
KIND: resource
CATCHMENT: ALS Canada — "located outside of [area], but provide service to [area]" for all five Simcoe catchments (Barrie, Collingwood, Orillia, Midland/Penetanguishene, South Simcoe). Medical Mobility Assist — listed under Orillia & Area only
DISABILITY_HOOK: ALS Canada is diagnosis-gated to ALS by the organisation's own scope, but NO-ELIGIBILITY-PROSE is published on the directory card. Medical Mobility Assist publishes "Eligibility / Target Population: No restrictions" — no disability gate at all
AGES: not published for either
COST: ALS Canada not published; Medical Mobility Assist "Donation * for mobility equipment loan items"
ROUTE: ALS Canada 416-497-2267. Medical Mobility Assist — "Call Sarah or Emily for loan cupboard", "Hours vary * call to arrange for pick up or drop off times"
URLS: https://www.nsmhealthline.ca/listServicesDetailed.aspx?id=10829&region=BarrieArea (and &region=CollingwoodArea / OrilliaArea / MidlandArea) — all LOADED-OK via curl · https://www.centralhealthline.ca/listServicesDetailed.aspx?id=10829&region=SouthSimcoe — LOADED-OK via curl · https://www.nsmhealthline.ca/displayService.aspx?id=206138 — LOADED-OK via curl
CONTACT: ALS Canada — 180 Bloor St W Suite 500, Toronto ON M5S 2V6, 416-497-2267 · Medical Mobility Assist "Loan Cupboard" — Scout Hall, 425 John St S, Gravenhurst ON P1P 1J4, Sarah Gray 705-333-2350 / Emily Meikle 705-333-1572, loancupboard@gmail.com, listed "Not Wheelchair Accessible" · Lifemark Seniors Wellness mobile seating clinics, Midland/Penetanguishene, 1-877-696-1620
CURRENCY_EVIDENCE: WEAK — the NSM healthline pages still render a COVID-19 banner pointing at the Ministry's coronavirus site, so the category listings may under-report currently-running local cupboards
FINDER_CONFIDENCE: high that these are what the regional directories list; LOW on ALS Canada's operational detail (no eligibility, cost or intake on the card) and MEDIUM on the Gravenhurst volunteer cupboard
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Thin by the standards of this sweep and honestly labelled. ALS Canada is the only disability-specific loan reaching all of Simcoe but its card carries no operational detail. The Gravenhurst cupboard is real and detailed but is a Muskoka volunteer group with a gmail address, listed for Orillia & Area only, and its "No restrictions" eligibility makes it routing knowledge rather than a disability row. Lifemark is seniors-scoped and likely OUT-OF-SCOPE.
SOURCE_SECTION: 04_sub_a_adp_lao.md — §3.1, §3.2
