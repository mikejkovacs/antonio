# FINDER 09 — STRUCTURED EXTRACT — francophone gap-fill, County of Simcoe

### 1. Centre de santé communautaire CHIGAMIK Community Health Centre (Midland)
KIND: provider
AXIS: francophone
CATCHMENT: "Habiter dans la zone de service qui comprend Midland, Penetanguishene, le canton de Tiny ou le canton de Tay. Si vous préférez recevoir les services en français ou que vous en avez besoin, vous devez habiter dans la zone de service ou dans la plus vaste région de Simcoe Muskoka."
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE at org level — the org-level framing is health-general. In-population hooks sit at programme level (records 1a, 1b).
AGES: not published at org level (single-session counselling is 12+)
COST: "Nul besoin d'être client inscrit de Chigamik pour participer aux programmes gratuits — tous sont les bienvenus!" — community programmes free
ROUTE: Formulaire d'admission aux soins primaires (waitlist 12 months–2 years, position not disclosed); community programmes via an online registration system, no enrolment needed
URLS: https://www.chigamik.ca/fr/a-notre-sujet/accreditations-certifications — LOADED-OK · https://www.chigamik.ca/fr/a-notre-sujet/devenez-client — LOADED-OK · https://www.chigamik.ca/fr/carrefour-sante-communautaire-2 — LOADED-OK · https://www.chigamik.ca/fr/wp-json/wp/v2/pages?per_page=100 — LOADED-OK (39 pages) · https://chigamik.ca/ — LOADED-OK but content-free to a fetcher
CONTACT: 287, promenade Bayshore, Midland ON L4R 0H1 · 705-527-4154
CURRENCY_EVIDENCE: WP `modified` 2026-08-18 (Carrefour), 2026-08-12 (board), 2026-08-10 (client experience); FLSA designation is a statutory fact in a regulation amended in 2025
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: ⚑ **ADJ-15 CONDITION ACTIONED 2026-08-19 — the regulation paragraph, verbatim, so a build session can re-judge without leaving the register:** O. Reg. 398/93 ¶35.0.2 designates *"Centre de santé communautaire Chigamik Community Health Centre in respect of the following programs carried out on behalf of the Ministry of Health: i. Primary Care Services. ii. Community Outreach, **French Language System Navigation**, Mental Health and Addictions Counselling, Physiotherapy and Nutrition Services. iii. Administration and Management."* Corroborated by the agency: *"Chigamik est un organisme désigné pour les services en français… il a reçu la désignation des services en français du gouvernement de l'Ontario"*. **The hook is the statutory French Language System Navigation service — navigation is the service, the disability hook is the population navigated for (ADJ-15's class rule, same footing as the carried 211 bodies).** Catchment note that carries the row: anglophone catchment is north-Simcoe core, but **the whole of Simcoe Muskoka if you need service in French** — so a Barrie or Orillia francophone family IS in catchment. — The francophone community health centre for north Simcoe, FLSA-designated by regulation with the designation corroborated on the agency's own page. Absent from `data/` and from every prior Simcoe finder. The wider-catchment-for-francophones rule is a routing fact a caregiver cannot get anywhere else.
SOURCE_SECTION: 09_francophone_gapfill.md §1

### 1a. Chigamik — Navigation du système en français (designated service)
KIND: program
AXIS: francophone
CATCHMENT: "Les services de navigation du système en français sont offerts aux résidents qui habitent dans la zone de service du RLISS de Simcoe Nord Muskoka." (stale body name: RLISS/LHIN dissolved; geography = North Simcoe Muskoka)
DISABILITY_HOOK: "Si vous éprouvez des difficultés dans les domaines de la santé, de l'alimentation, des finances, du logement, de l'éducation, de l'emploi, de la santé mentale et plus, et que vous êtes à la recherche d'autres personnes qui parlent le français, veuillez communiquer avec la navigatrice du système en français." — NOTE: functional-need + language, NOT diagnosis. The words handicap/incapacité/besoins particuliers do not appear.
AGES: not published
COST: not published (CHC community services are free)
ROUTE: published referral form ("Formulaire des services de navigation du système en français (FR)"); self or professional referral; 705-527-4154 poste 7258. Escalation when no local French provider exists: "nous vous mettront en contact avec des professionnels qui parlent le français par le biais des services du Réseau Télémédecine Ontario."
URLS: https://www.chigamik.ca/fr/services/allied-health/navigation-du-systeme-en-francais — LOADED-OK
CONTACT: 705-527-4154 poste 7258 · navigator named as Céleste Lalonde in La Clé's directory; a 2020s ONFR piece names Anne Gamble as Chigamik's French-language navigator — NAME DRIFT, verify before publishing a person's name
CURRENCY_EVIDENCE: named in O. Reg. 398/93 ¶35.0.2 as "French Language System Navigation" — a designated service by statute
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A statutorily designated French-language navigator covering health, food, finances, housing, education, employment and mental health for North Simcoe Muskoka. Directly on Antonio's own job. The in-population fit is functional rather than diagnostic and is flagged rather than asserted.
SOURCE_SECTION: 09_francophone_gapfill.md §1a

### 1b. Chigamik — Counseling à séance unique (single-session counselling)
KIND: program
AXIS: francophone
CATCHMENT: "vous devez habiter la région de Simcoe Nord Muskoka"
DISABILITY_HOOK: "Admissibilité : Pour accéder à ce service gratuit, vous devez habiter la région de Simcoe Nord Muskoka et être âgé de 12 ans ou plus." Explicit exclusion: "Le service ne vise pas à être une ressource pour les personnes aux prises avec une crise de santé mentale."
AGES: 12+
COST: free ("ce service gratuit")
ROUTE: online registration form; mental-health intake worker phones within three business days; phone or secure video
URLS: https://www.chigamik.ca/fr/services/allied-health/counseling-a-seance-unique — LOADED-OK
CONTACT: 705-527-4154 · sibling adult programme: Cassandra Forget, cassandra.forget@chigamik.ca, 705.527.4154 x 7247
CURRENCY_EVIDENCE: WP modified 2025-11-20 (single session), 2026-03-31 (mental-health counselling)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Facts are solid and quoted; the in-population question is the same mental-health-vs-disability boundary finder 07 flagged on Waypoint's FCYP. The orchestrator should rule once for both. NOTE the sibling adult counselling programme is gated to Chigamik primary-care clients, and that roster is 12 months–2 years deep — a closed door dressed as an open one.
SOURCE_SECTION: 09_francophone_gapfill.md §1b

### 2. Carrefour santé communautaire / Community Health Hub, 287 Bayshore Dr, Midland
KIND: resource
AXIS: francophone
CATCHMENT: Midland (a shared site, not a service with its own catchment)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: n/a
COST: n/a
ROUTE: 705 527-4154
URLS: https://www.chigamik.ca/fr/carrefour-sante-communautaire-2 — LOADED-OK
CONTACT: 705 527-4154 · 287, promenade Bayshore, Midland
CURRENCY_EVIDENCE: WP modified 2026-08-18
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Publishes the tenant list of the address finder 07 reached twice without getting it. Surfaces two entities nobody has swept — Catholic Family Services of Simcoe County (runs the Rapid Access Mental Health Counselling Clinic) and RVH's ARTT rapid-access addictions clinic — plus the youth wellness hub. Each needs its own eligibility pass.
SOURCE_SECTION: 09_francophone_gapfill.md §2

### 2a. Carrefour bien-être pour les jeunes de Simcoe Nord / North Simcoe Youth Wellness Hub
KIND: program
AXIS: francophone
CATCHMENT: Simcoe Nord; located in the Carrefour santé communautaire, 287 promenade Bayshore, Midland
DISABILITY_HOOK: "C'est un guichet-unique pour les jeunes de 12 à 25 ans." — age gate only; services are mental health, substance use, traditional healing, peer support, employment/education support, primary-care connection. NOT disability-specific.
AGES: 12–25
COST: not published
ROUTE: "appeler ou expédier un texto à la Ligne carrefour 705 427-5639", or a service-request form; a navigator then routes the client
URLS: https://www.chigamik.ca/fr/services/allied-health/soutien-des-jeunes — LOADED-OK
CONTACT: 705 427-5639 (call or text)
CURRENCY_EVIDENCE: page modified 2023-03-06 (older); corroborated as a current tenant on the 2026-08-18 Carrefour page
FINDER_CONFIDENCE: high on facts
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Finder 07 listed this unpursued and recorded its age band as "12–15" from Waypoint's index; the French page says 12 to 25. See correction 09-D. In-population is mental-health/substance-use, not disability — same boundary call as 1b.
SOURCE_SECTION: 09_francophone_gapfill.md §2a

### 3. Colibri — Centre des femmes francophones du comté de Simcoe (Barrie)
KIND: provider
AXIS: francophone
CATCHMENT: comté de Simcoe (in the corporate name and the FLSA entry)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — eligibility is "femmes francophones qui ont vécu ou vivent de la violence conjugale et/ou sexuelle". No disability, handicap, accessibility or special-needs language anywhere on the site.
AGES: adult women; separate programming for "filles de la 7e à la 12e année"
COST: "Tous les services et programmes du Colibri sont gratuits et confidentiels"
ROUTE: 705-797-2060 · Fem'aide 24/7 1-877-336-2433
URLS: https://www.centrecolibri.ca/ — LOADED-OK · https://www.ontario.ca/laws/regulation/930398 (¶82) — LOADED-OK via r.jina.ai
CONTACT: 92, avenue Caplan, Barrie ON L4N 9J2 · 705-797-2060 · 1-877-797-2060 · info@centrecolibri.ca. NOTE address drift: 211/CIOC records still carry 80 rue Bradford, bureau 340.
CURRENCY_EVIDENCE: FLSA designation live in O. Reg. 398/93 (amended 2025)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: One of only three Simcoe entries in the FLSA register, so it is recorded so the axis is not re-hunted on it — but a francophone organisation's existence is not a row. No disability hook, checked specifically. VAW counselling with no disability stream.
SOURCE_SECTION: 09_francophone_gapfill.md §3

### 4. Autism Society Ontario — Ontario Autism Service Navigation Program is FLSA-designated
KIND: correction
AXIS: francophone
CATCHMENT: province-wide (the designation carries no geographic limit), therefore reaches Simcoe
DISABILITY_HOOK: "Autism Society Ontario in respect of the Ontario Autism Service Navigation Program carried out on behalf of the Ministry of Children, Community and Social Services." — autism, unambiguously in-population
AGES: OAP age band
COST: n/a
ROUTE: existing AccessOAP / Autism Ontario routes
URLS: https://www.ontario.ca/laws/regulation/930398 (¶16) — LOADED-OK via r.jina.ai · https://www.ontario.ca/page/government-services-french — LOADED-OK
CONTACT: n/a (statutory fact)
CURRENCY_EVIDENCE: O. Reg. 398/93 consolidation amended through O. Reg. 332/25 and O. Reg. 181/25
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes — `loc_autism_ontario` is carried, but with no French-language or FLSA fact
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A francophone Simcoe family navigating the Ontario Autism Program has a statutory right to that navigation in French. Nothing in our data says so. Enrichment to a carried row — see correction 09-A.
SOURCE_SECTION: 09_francophone_gapfill.md §4

### 5. Ontario Health atHome is FLSA-designated, with no restriction
KIND: correction
AXIS: francophone
CATCHMENT: province-wide, unqualified — therefore North Simcoe Muskoka
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE (the designation attaches to the organisation, not to an eligibility test)
AGES: n/a
COST: n/a
ROUTE: existing OH atHome routes
URLS: https://www.ontario.ca/laws/regulation/930398 (¶158) — LOADED-OK via r.jina.ai
CONTACT: n/a
CURRENCY_EVIDENCE: same 2025-amended consolidation
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes — `loc_oh_athome_nsm`
SUGGESTED_DISPOSITION: SHIP
RATIONALE: ¶158 is a bare entry — "Ontario Health atHome." — with no "but only in respect of" qualifier, unlike most health entries. French-language home and community care is designated province-wide. Independently corroborated: the vice-president of CSC MonAvenir's special-education committee represents "Santé à domicile Ontario". See correction 09-C.
SOURCE_SECTION: 09_francophone_gapfill.md §5

### 6. Georgian Bay General Hospital / Hôpital général de la baie Georgienne (Midland)
KIND: provider
AXIS: francophone
CATCHMENT: Midland / north Simcoe (hospital catchment, not stated in the regulation)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. Designation scope verbatim: "but only in respect of the ambulatory care program and the finance, human resources and telecommunications services carried out on behalf of the Ministry of Health."
AGES: not published
COST: OHIP
ROUTE: not pursued
URLS: https://www.ontario.ca/laws/regulation/930398 (¶118.0.1) — LOADED-OK via r.jina.ai
CONTACT: not obtained
CURRENCY_EVIDENCE: statutory register, 2025-amended
FINDER_CONFIDENCE: high on the designation; low on any service
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The designation is AMBULATORY CARE ONLY — inpatient is not designated. This is the precise version of "the Midland hospital serves French speakers" and it is narrower than that sentence. GBGH's outpatient programme list was not swept for an in-population community service; hand to a verifier with the scope limit attached.
SOURCE_SECTION: 09_francophone_gapfill.md §6

### 7. entite4.ca is a dead domain
KIND: correction
AXIS: francophone
CATCHMENT: n/a
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://entite4.ca/ — TLS cert-name mismatch (altnames belong to an unrelated reseller) · https://www.entite4.ca/ — same · http://entite4.ca/ — LOADED-OK, 200, body is the Parallels H-Sphere default server page (4,054 bytes) · https://francosantesud.ca/en/ — LOADED-OK · https://francosantesud.ca/en/communities/region-centre-centre-est-simcoe-nord-muskoka/ — 404
CONTACT: info@entite4.ca — DO NOT PUBLISH without a check
CURRENCY_EVIDENCE: DNS A 198.144.150.45 for apex and www; Last-Modified 2026-08-19 on the parked page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (finder 07 recorded it as a source, not a row)
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Verified dead domain, not a blocked fetch — a 200 with a hosting-panel default body. Corrects finder 07's item 4 ("medium — I did not load entite4.ca itself"). The organisation may still exist: Chigamik's own designation text still names Entité 4 as a partner. The narrow claim is that its web presence is gone and its published email is unverified. Successor surface francosantesud.ca no longer carries a region page either.
SOURCE_SECTION: 09_francophone_gapfill.md §7

### 8. CMHA Simcoe County — Services de navigation en français / La Navigatrice régionale francophone
KIND: program
AXIS: francophone
CATCHMENT: "régionale" — Simcoe County (CMHA Simcoe County Branch territory)
DISABILITY_HOOK: "La Navigatrice régionale francophone offre un soutien aux personnes et familles qui recherchent des services en français dans les domaines de la santé mentale et le traitement des dépendances." Services verbatim: "Soutien individuel ou de groupe (gestion de cas) pour naviguer le système de santé · Ateliers sur des sujets reliés à la santé mentale ou la toxicomanie · Soutien aux membres de famille · Aiguillage vers les ressources communautaires". NOT disability-specific — mental health and addictions.
AGES: not published
COST: not published
ROUTE: direct contact with the named navigator
URLS: https://cmhastarttalking.ca/8648-2/ — LOADED-OK · https://cmhastarttalking.ca/about-cmha/our-programs-and-services/ — LOADED-OK · https://cmhastarttalking.ca/wp-json/wp/v2/pages/8648 — 404 (it is a `post`, not a `page`)
CONTACT: Catherine Cloutier, 705-527-8738 poste 1413, ccloutier@cmhastarttalking.ca · branch head office 128 Anne St South, Barrie ON L4N 6A2, (705) 726-5033, 1-800-461-4319, charity 118834126 RR0001
CURRENCY_EVIDENCE: site footer © 2026; a named staff member with direct extension and email. WEAKNESS: newest document linked on the page is the Rapport Annuel 2022-2023.
FINDER_CONFIDENCE: high on existence/prose/contact/parent; medium on currency
ALREADY_CARRIED: no — CMHA Simcoe County is absent from `data/` entirely (only CMHA Halton Region Branch is carried)
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A SECOND francophone navigator for Simcoe, on a different axis from Chigamik's, inside an uncarried agency. "Soutien aux membres de famille" is a caregiver-facing line. Verify the navigator is still in post (the 2022-23 annual report is the staleness flag) and settle the mental-health-vs-disability boundary. CMHA Simcoe's separate Dual Diagnosis case-management programme is a SECOND Simcoe dual-diagnosis front door alongside Waypoint's — model as two, not one.
SOURCE_SECTION: 09_francophone_gapfill.md §8

### 9. Barrie CHC and South Georgian Bay CHC — French-language partnership with Chigamik
KIND: provider
AXIS: francophone
CATCHMENT: not obtained (neither site loaded)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: not obtained
COST: not obtained
ROUTE: not obtained
URLS: https://ici.radio-canada.ca/nouvelle/1058322/services-francais-ontario-midland-barrie-chigamik-south-georgian-bay — NOT LOADED (search-result summary only)
CONTACT: not obtained
CURRENCY_EVIDENCE: none obtained — this is a lead, not a find
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Two community health centres serving Simcoe that no finder has touched, surfaced only by a French-language search. Neither is in O. Reg. 398/93 (register grepped for `barrie` and `georgian bay`), so Chigamik is the only designated CHC of the three. Honest status: the partnership and the three names are corroborated; I did not load either CHC's own site.
SOURCE_SECTION: 09_francophone_gapfill.md §9

### 10. French-capability statements on Simcoe early-intervention services (County's own French guide)
KIND: resource
AXIS: francophone
CATCHMENT: County of Simcoe
DISABILITY_HOOK: (SCRCS/CLH, verbatim) "Les enfants qui ont besoin d'une aide au développement et qui fréquentent un programme de garderie agréé jusqu'à l'entrée à l'école sont admissibles à ce service."
AGES: birth to school entry
COST: "Les services sont gratuits et financés par le comté de Simcoe, le ministère de l'Éducation, le ministère des Services à l'enfance et des Services sociaux et communautaires, le ministère de la Santé et des Soins de longue durée."
ROUTE: Empower Simcoe 705 726-9082 x 2281 (ICDP) · CLH/SCRCS 1 888 399-8394 (resource consultation) · La Clé 1 877 316-6449 / 705 725-9755
URLS: https://www.clhmidland.on.ca/wp-content/uploads/Guide-des-parents-sur-les-Services-dintervention-pre%CC%81coce-du-comte%CC%81-de-Simcoe.pdf — LOADED-OK (1,128,488 bytes, 32 pp, extracted with pypdf) · the `interventio%CC%81n` accent variant of the same URL — 404
CONTACT: as above
CURRENCY_EVIDENCE: the County's live French parent guide, hosted on CLH's current site
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partly — the services are in the pool from finder 07; the French-capability facts are not
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Adds a language attribute to services already being shipped: Empower Simcoe ICDP "offerts en français et en anglais"; CLH/SCRCS "dans les deux langues"; the whole early-intervention system "Des services en français sont disponibles." Also carries the honest limit the guide itself states for everything else — "Certains services peuvent être offerts en français" — which must not be read as designation. Also yields La Clé's uncarried toll-free line (see phone ledger).
SOURCE_SECTION: 09_francophone_gapfill.md §10

### 11. Waypoint is NOT an FLSA-designated French-language provider
KIND: absence
AXIS: francophone
CATCHMENT: n/a
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://www.ontario.ca/laws/regulation/930398 — LOADED-OK, grep for `waypoint|mental health centre|centre de santé mentale` returns ZERO over 64,914 bytes · https://www.waypointcentre.ca/fr — 404 (404 page renders the full English nav, so the site is healthy and simply has no /fr) · https://fr.waypoint.hosted.medcreate.com/ — CONNECTION FAILURE (curl exit 000, no HTTP response) — a stale search-index entry for a decommissioned CMS
CONTACT: n/a
CURRENCY_EVIDENCE: register amended through O. Reg. 332/25 and 181/25
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Settles the question finder 07 flagged and correctly refused to assert. Method is a statutory register plus two independent URL probes, not one failed fetch. The register DOES contain Penetanguishene (¶29) and Midland (¶118.0.1) entities, so this is not a geography artefact. Waypoint serves a designated area; it is not a designated provider. Say the narrower thing.
SOURCE_SECTION: 09_francophone_gapfill.md §11

### 12. No Simcoe francophone association sits on either French school board's special-education committee
KIND: absence
AXIS: francophone
CATCHMENT: CSC MonAvenir (Niagara→Peterborough incl. Simcoe) · CS Viamonde (Windsor→Peterborough incl. Simcoe)
DISABILITY_HOOK: (mandate, verbatim) "étudie et fait des recommandations au Conseil sur toutes les questions touchant la création, l'élaboration et la prestation de programmes d'enseignement et de services à l'intention des élèves en difficulté du Conseil"; "En vertu du Règlement 464/97, le CCÉS est composé de douze membres dont trois conseillers ou conseillères scolaires et neuf représentantes et représentants d'associations ou de la communauté."
AGES: school age
COST: n/a
ROUTE: MonAvenir CCÉS meets the 3rd Wednesday monthly; open call for candidates for the mandate ending November 2030, to Chantal Perron
URLS: https://cscmonavenir.ca/comite-consultatif-de-leducation-en-specialisee/ — LOADED-OK via WP REST · https://cscmonavenir.ca/comite-consultatif-pour-lenfance-en-difficulte — 403 to WebFetch · https://csviamonde.ca/services/enfance-en-difficulte — LOADED-OK but the "Plan annuel 2026-2027" and "Guide des parents" links have EMPTY href attributes (JS-only) · https://csviamonde.ca/wp-json/wp/v2/pages — 404 (Viamonde is NOT WordPress) · https://csviamonde.ca/sitemap/pages/sitemap.xml — LOADED-OK
CONTACT: Chantal Perron (MonAvenir, agente aux relations corporatives), fax 416-397-6576
CURRENCY_EVIDENCE: MonAvenir CCÉS page WP modified 2026-08-12; nomination forms uploaded under /wp-content/uploads/2026/08/
FINDER_CONFIDENCE: high on MonAvenir; medium on Viamonde (JS-only, not a verified absence)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: The York/Halton SEAC play does not repeat on the French boards. MonAvenir's full published membership — Dorothée Petit-Pas, Arlette Kasongo-Chima (Santé à domicile Ontario), Estelle Ah-Kiow, Melinda Chartrand, Joanne Bovine (Contact Niagara), Manoushka Aimable (Programme La Passerelle 6-17, Centre francophone du Grand Toronto) — contains NO Simcoe-based association, and only 6 of 12 statutory seats are filled. Viamonde publishes no membership at all. Recorded so the axis is not re-hunted here. Loose end: Viamonde's "Plan annuel 2026-2027 pour les élèves ayant des besoins particuliers" is JS-gated and unread.
SOURCE_SECTION: 09_francophone_gapfill.md §12
