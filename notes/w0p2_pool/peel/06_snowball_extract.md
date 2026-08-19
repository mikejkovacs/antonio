# Peel — Modality 06 AGENCY SNOWBALL — STRUCTURED EXTRACT

Records 1–30 are FINDER 06's own anchor walk. Sub-agent records are appended in their own section at the end.

---

### 1. ErinoakKids Family Support Fund
KIND: program
CATCHMENT: ErinoakKids clients; sites Brampton, Mississauga, Oakville, Orangeville
DISABILITY_HOOK: "The need for financial assistance must result from extraordinary costs directly related to child's illness/disability" · applicant must be "a current ErinoakKids client 0-18 years of age, or a client of the 18+ overnight respite program"
AGES: 0–18 as a client, plus 18+ via the overnight respite program
COST: grants "up to $1,000" (prescribed medication, recreation, respite); "up to $2,000" (emergency needs); "up to $3,000" (equipment). Income test "Household annual income to be under $75,000"; "Families must have exhausted other available financial resources"; "Must not have received a grant from this fund in the preceding 12 months"
ROUTE: staff-mediated — family prints/completes the form "before your next appointment"; an ErinoakKids therapist, social worker, service navigator or respite administrator co-completes and submits. Respite-related → respiteadmin@erinoakkids.ca
URLS: https://erinoakkids.ca/all-services/family-supports/family-support-fund — LOADED-OK · https://erinoakkids.ca/sitemap.xml — LOADED-OK
CONTACT: respiteadmin@erinoakkids.ca; ErinoakKids 905-855-2690 / 1-877-374-6625
CURRENCY_EVIDENCE: current dollar bands + live staff-mediated route on the post-relaunch site tree, which also carries /programs/summer-programs-2026
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (the org is carried; the fund is not)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The direct Peel analogue of the Toronto hospital family-support fund that shipped. Quoted eligibility, quoted dollar bands, named route, named contact — all six tests met.
SOURCE_SECTION: 06_snowball.md — ErinoakKids Family Support Fund

---

### 2. The Darling Home for Kids — Respite Care
KIND: program
CATCHMENT: must "live in the Peel/Halton/Waterloo/Wellington/Dufferin area"
DISABILITY_HOOK: "qualify for enhanced respite funding (i.e. your child's needs have been designated as medically fragile and/or technology dependent)" and "require ongoing, frequent nursing interventions and monitoring on a daily basis for survival". Named examples: tracheostomy care, airway management, oxygen support, tube feeding, catheterization, complex seizure management. Exclusion: children who demonstrate dangerous behaviours.
AGES: "be between the ages of 0-18 years"
COST: "Overnight Stay $25/calendar day"; "Day Program $15/calendar day"
ROUTE: gated 5-step — eligibility screen (all YES required to unlock the form) → application + documentation → 45-day review → intake appointment + facility tour → confirmation
URLS: https://www.darlinghomeforkids.ca/respite-care/ — 403 direct, LOADED-OK via r.jina.ai · https://www.darlinghomeforkids.ca/ — 403 direct, LOADED-OK via r.jina.ai
CONTACT: 905.878.7673 · info@darlinghomeforkids.ca · 5657 15th Side Road, Milton ON L9E 0C8
CURRENCY_EVIDENCE: current published fee schedule + live gated application flow with a stated 45-day review; independently corroborated as a current PCCN network partner
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Out-of-area body with Peel explicitly in its published catchment. Exactly matches the project's medically-fragile/technology-dependent ruling. Fills `respite_provider` with the medical-complexity option Peel lacks.
SOURCE_SECTION: 06_snowball.md — The Darling Home for Kids

---

### 3. Caledon Community Services — Specialized Transportation
KIND: program
CATCHMENT: "Caledon residents only"
DISABILITY_HOOK: for "Caledon seniors 60+" and "Persons with a disability 16+"; also those "unable to drive because of a short or long-term medical disability or are experiencing mobility issues", dialysis patients, TransHelp clients, York Region/Wheel-Trans transfer riders. Eligibility quiz screens: "Are you ages 8-59 without a short term or long term disability and able to travel without a mobility aid?"
AGES: disability stream 16+ on the main page; the quiz branches include "parent-guardian-or-ages-13-59" and screen from age 8 — INCONSISTENT, flag
COST: NOT PUBLISHED (fares unknown)
ROUTE: online "SPECIALIZED TRANSPORTATION APPLICATION" → a transportation specialist calls to review the account → book at bookyourride.ccs4u.org
URLS: https://ccs4u.org/health/transportation — 403 direct, LOADED-OK via r.jina.ai · https://ccs4u.org/health/transportation/eligibility-quiz/age-and-qualifications — LOADED-OK via r.jina.ai · https://ccs4u.org/sitemap.xml — LOADED-OK via r.jina.ai
CONTACT: (905) 584-2300 / 1-833-552-2748 ext. 218 · bookings@ccs4u.org · Evolve Caledon, 4 Industrial Rd, Bolton ON; Mon–Fri 8:30am–4:30pm
CURRENCY_EVIDENCE: live booking portal, live multi-step application funnel, published current office hours
FINDER_CONFIDENCE: high (except fares)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Caledon has no municipal conventional transit; we carry only Region-wide TransHelp. This is the Caledon-specific accessible-transport answer and it explicitly accepts TransHelp and Wheel-Trans transfer riders. Fills `specialized_transit` for Caledon. Fares to be confirmed.
SOURCE_SECTION: 06_snowball.md — Caledon Community Services Specialized Transportation

---

### 4. Caledon Community Services (the organisation)
KIND: provider
CATCHMENT: Caledon
DISABILITY_HOOK: agency-level; per-program prose captured for transportation, respite companionship and assisted living (records 3, 5, 22)
AGES: all
COST: varies
ROUTE: (905) 584-2300
URLS: https://ccs4u.org/ — LOADED-OK via r.jina.ai · https://ccs4u.org/sitemap.xml — LOADED-OK via r.jina.ai (60 URLs, full tree)
CONTACT: (905) 584-2300 · Evolve Caledon, 4 Industrial Rd, Bolton ON
CURRENCY_EVIDENCE: a live 60-URL sitemap with active booking and application portals
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **The single biggest structural gap this modality found.** Caledon is one of Peel's three municipalities and its local service agency is entirely absent from our inventory. Independently pre-validated by the orchestrator (named by BOTH the Town of Caledon accessibility page and the Region of Peel accessible-transit page).
SOURCE_SECTION: 06_snowball.md — Caledon Community Services the wider program set

---

### 5. Caledon Community Services — Respite Companionship
KIND: program
CATCHMENT: Caledon (agency focus "Caledon children, families and seniors"); not stated more precisely
DISABILITY_HOOK: available for "seniors and adults with disabilities"
AGES: adults; no minimum published
COST: "This is a paid service program" — rates NOT published
ROUTE: contact the agency to "access the registry"; workers available "24/7/365" subject to availability
URLS: https://ccs4u.org/health/respite-companionship — 403 direct, LOADED-OK via r.jina.ai
CONTACT: kshadlock@ccs4u.org · (905) 584-2300 Ext. 225
CURRENCY_EVIDENCE: named live staff extension + 24/7/365 availability claim; no date on page
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Clear hook and route; missing rates and the funding route (Passport/SSAH is the obvious payer but unstated). A second, Caledon-specific, PAID respite registry distinct from CDRCP's free Peel-wide one.
SOURCE_SECTION: 06_snowball.md — CCS Respite Companionship

---

### 6. Peel Respite Services — the respite worker REGISTRY (CDRCP / InfoPeel)
KIND: program
CATCHMENT: "Region of Peel" — "(Brampton, Mississauga, Caledon)"
DISABILITY_HOOK: "promotes active living and provides temporary relief from the physical and emotional demands involved in caring for a family member who has a disability"; assists "families of children and adults requiring respite options"
AGES: children and adults
COST: "There is no charge for the use of the database."
ROUTE: two-sided registration — families https://infopeel.ca/caregivereg · providers https://infopeel.ca/providers
URLS: https://infopeel.ca/respite — LOADED-OK · https://respiteservices.com/about-us/ — LOADED-OK
CONTACT: 905-890-9432 · peelrespiteservices@cdrcp.com
CURRENCY_EVIDENCE: live Peel instance; independently named as a surviving regional host on the respiteservices.com wind-down notice
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partly — "Peel Respite Services (CDRCP)" is recorded by another modality
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **Answers the orchestrator's open question.** respiteservices.com carries "effective April 1, 2025, this site no longer operational" (Geneva Centre ended its role as owner/host). The notice names 16 surviving regional hosts and Peel IS among them: "Peel – Child Development Resource Connection Peel". New depth: it is a FREE TWO-SIDED WORKER REGISTRY with two named registration URLs.
SOURCE_SECTION: 06_snowball.md — Peel Respite Services

---

### 7. respiteservices.com is dead as a front door — dated
KIND: correction
CATCHMENT: province-wide
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://respiteservices.com/about-us/ — LOADED-OK · https://www.dsocwr.ca/community-resources/ — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: verbatim "effective April 1, 2025, this site no longer operational"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: SHIP (as a correction)
RATIONALE: **DSO Central West's own /community-resources/ page still links respiteservices.com as a live resource.** If we mirror that we send Peel families to a dead site. Point at infopeel.ca/respite. Also: the notice names Halton's host as CWSDS and Peel's as CDRCP — so CWSDS is NOT the Peel respite registry host, which qualifies the standing "CWSDS serves both Peel and Halton" fact.
SOURCE_SECTION: 00_corrections_06_snowball.md §C4

---

### 8. Applewood Centre for Adult Learning
KIND: program
CATCHMENT: "adults with developmental disabilities in the Peel Region aged 21+"
DISABILITY_HOOK: applicant "Is 21 years of age or older" AND "Has a developmental disability" AND "Can participate safely within group settings" AND "Can transition between rooms, activities, and routines with available staff support" AND "Does not require continuous one-to-one supervision"
AGES: 21+, "no maximum age limit"; transition on-ramp for "students approaching high school graduation"
COST: NOT PUBLISHED — no fee schedule, no Passport mention
ROUTE: Student Application package → individual review for fit → free half-day trial visit
URLS: http://applewoodcentre.com/ — LOADED-OK
CONTACT: info@applewoodcentre.com · (905) 826-6260 · 3566 South Common Court, Mississauga ON L5L 2B1
CURRENCY_EVIDENCE: published current operating hours Mon–Fri 9 AM–4 PM; live application-and-trial process
FINDER_CONFIDENCE: high on population/catchment/eligibility/ages/contact; medium overall (cost unpublished)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Peel carries NO adult day program. Clean quoted eligibility list including an exclusion ("Does not require continuous one-to-one supervision") a caregiver must know up front. Reachable only from Community Living Mississauga's links page.
SOURCE_SECTION: 06_snowball.md — Applewood Centre for Adult Learning

---

### 9. Options Mississauga
KIND: program
CATCHMENT: Mississauga-based (113 Lakeshore Rd W); catchment NOT stated in the source's own words
DISABILITY_HOOK: serves "Adults with intellectual disabilities, developmental delays, and individuals on the autism spectrum", to "Build their employment readiness through hands-on training and real workplace experience"
AGES: adults; range not published
COST: not published for the training programs; the print/courier arm publishes commercial pricing. Funding route NOT stated
ROUTE: not published
URLS: http://www.optionsmississauga.org/ — LOADED-OK · http://www.optionsmississauga.com/ — 302 to the .org
CONTACT: 113 Lakeshore Rd W, Mississauga ON L5H 1E9 · (905) 274-8663; Mon/Wed/Fri 9am–6pm, Tue/Thu 9am–7pm
CURRENCY_EVIDENCE: published current operating hours, a live commercial pricing arm, and a published annual-reports/financial-statements page. Charitable Reg. #13842 0567 RR0001, operating since 1993
FINDER_CONFIDENCE: high on existence/population/contact; medium on route and funding
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Real, dated, registered and clearly in-population, but fails test 3 (no catchment in its own words) and publishes no intake route. One page (/Options-Memberships or /Contact-Us) would likely close both.
SOURCE_SECTION: 06_snowball.md — Options Mississauga

---

### 10. Mary Centre — Peel Region office and day programs
KIND: provider
CATCHMENT: "Toronto, Peel and York Region"; day programs explicitly "Toronto & Peel"
DISABILITY_HOOK: "People with developmental disabilities"; residential stream framed for adults whose families can no longer provide care due to "advancing age, illness or death"
AGES: adults
COST: not published. Passport explicitly accepted — the site's access sequence is review services → DSO referral → "Explore Passport Funding options (available for Mary Centre services)" → contact Mary Centre
ROUTE: DSO Central West referral, then direct
URLS: https://www.marycentre.com/ — LOADED-OK · /dd-day-programs/, /respite-care/, /community-connections/, /planning-with-a-dd-adult/, /faith-inclusion-outreach/ — enumerated, NOT individually loaded
CONTACT: Peel Region Office, 1 Bartley Bull Parkway Suite 18, Brampton ON L6W 3T7 · 905-866-6300 · fax 905-866-6304 · support@marycentre.com
CURRENCY_EVIDENCE: a staffed Peel office with its own phone/fax; current PCCN network partner
FINDER_CONFIDENCE: high on the Peel footprint and Passport route; medium on program detail
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A staffed Brampton office, a stated Peel catchment, day programs and respite, and an explicit Passport route. Fills `developmental_services_agency` and `respite_provider` depth.
SOURCE_SECTION: 06_snowball.md — Mary Centre

---

### 11. Peel Behavioural Services
KIND: program
CATCHMENT: "Region of Peel"
DISABILITY_HOOK: "individuals with developmental disabilities, including individuals with Autism Spectrum Disorder, who are experiencing behavioural difficulties"
AGES: over age 2
COST: no fee stated; language interpretation at no cost to patients
ROUTE: referral — BUT "new referrals are currently paused due to capacity", with the site directing families elsewhere. French service line 905-712-4124 ext. 2201
URLS: https://www.peelbehaviouralservices.ca/ — LOADED-OK; /about-us, /services, /workshops, /links, /referrals, /contact-us enumerated
CONTACT: 905-712-4124 (ext. 2201 French)
CURRENCY_EVIDENCE: a current in-effect operational notice (referral pause; in-person by appointment only) — live-status evidence, not merely a page existing
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (Trillium Health Partners is carried only for Child & Adolescent Mental Health Services)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Peel's specialised behavioural service, hospital-delivered. **The referral pause is operationally critical** — a family told to "get a behaviour assessment" cannot currently enter here. Also carries a French service line (francophone axis).
SOURCE_SECTION: 06_snowball.md — Peel Behavioural Services

---

### 12. Community Living Mississauga — Child and Youth Programs (five programs)
KIND: program
CATCHMENT: ECE service requires the child attend "a licensed care facility in Brampton, Caledon, or Mississauga"; the other four require the participant "reside in Mississauga"
DISABILITY_HOOK: ECE service — "support to facilitate the successful inclusion of children who have a developmental disability into licensed community child care programs". The other four state residency/school/transport criteria and do NOT restate a diagnosis requirement; intake is gated by a developmental-services agency.
AGES: ECE infants–preschool · Summer Teen Activity 13–21 · Children's Summer Support 4–12 · Weekend Respite 13–17 · Futures Summer 16–21
COST: NOT PUBLISHED for any of the five; no Passport/SSAH mention
ROUTE: CLM intake; four of five name Manager of Respite and Leisure Services, 905-542-2694 ext. 2246. ECE service → 905-791-7800 / PIRS@peelregion.ca
URLS: https://www.clmiss.ca/child-and-youth-programs/ — LOADED-OK · https://www.clmiss.ca/wp-sitemap-posts-page-1.xml — LOADED-OK · /weekend-respite-programs/ and /community-base-sites/ — LOADED but CONTENT-EMPTY (accordion anchors)
CONTACT: 905-542-2694 ext. 2246 · 905-542-0987 · info@clmiss.ca · 6695 Millcreek Drive Unit #1, Mississauga ON L5N 5R8
CURRENCY_EVIDENCE: published session structures, hours and a named staff extension; the site carries /2026_agm_attendees_information/
FINDER_CONFIDENCE: high on specs; medium on the hook for programs 2–5
ALREADY_CARRIED: no (the org is carried; none of the five programs is)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Five new program rows under a carried org, with real ages and session detail — including 1:1 camp support (4–12) and weekend teen respite (13–17). Fills `camp_subsidy`/inclusion, `respite_provider` and `adapted_inclusive_recreation`. Two verbatim exclusions to carry: Futures — "Support is offered in a small group setting, individualized support is not provided". Also establishes that **CLM is a delivery arm of Peel Inclusion Resource Services**, a linkage absent from our data.
SOURCE_SECTION: 06_snowball.md — Community Living Mississauga Child and Youth Programs

---

### 13. Family Services of Peel — Adult Protective Services (APS)
KIND: program
CATCHMENT: "Region of Peel (Brampton, Mississauga, Caledon, Bolton)"; must "Reside in Region of Peel"
DISABILITY_HOOK: "Assists individuals 18+ with developmental disabilities or mental health diagnoses to live independently in the community"; requires "Diagnosed with developmental disability or dual diagnosis", "Capable of residing independently with available supports", and voluntary participation in service planning
AGES: 18+
COST: not published. Funders named: United Way, Peel Region, Canada, Ontario, Trillium Foundation
ROUTE: self or any referral — "Call our Intake Department at 905-453-5775" or online form
URLS: https://fspeel.org/developmental-services/ — LOADED-OK · https://fspeel.org/wp-sitemap-posts-page-1.xml — LOADED-OK
CONTACT: Intake 905-453-5775
CURRENCY_EVIDENCE: live intake number, live online intake form, current funder list
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (the org is carried as "Family Services of Peel — Developmental Services"; this named program is not)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Full quoted eligibility and a self-referral route. The APS-vs-SIL route distinction (record 14) is directly actionable for a caregiver.
SOURCE_SECTION: 06_snowball.md — Family Services of Peel APS and SIL

---

### 14. Family Services of Peel — Supported Independent Living (SIL)
KIND: program
CATCHMENT: "Region of Peel (Brampton, Mississauga, Caledon, Bolton)"; must "Reside in Region of Peel"
DISABILITY_HOOK: serves "developmentally disabled adults requiring a set amount of support hours each week to maintain their independent living skills"; requires "Developmental disability and dual diagnosis" and "Deemed eligible/assessed by Developmental Services of Ontario (DSO)" and currently living independently
AGES: 18+
COST: not published
ROUTE: **DSO-GATED** — must be assessed eligible by DSO Central West first (DSO 1-888-941-1121), then FSP
URLS: https://fspeel.org/developmental-services/ — LOADED-OK
CONTACT: Intake 905-453-5775; DSO 1-888-941-1121
CURRENCY_EVIDENCE: as record 13
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The DSO gate is the whole point — SIL cannot be entered directly while APS can. That is exactly the operational distinction the project exists to surface.
SOURCE_SECTION: 06_snowball.md — Family Services of Peel APS and SIL

---

### 15. Family Services of Peel — Employment Services
KIND: program
CATCHMENT: "all residents of Ontario"; office in Mississauga
DISABILITY_HOOK: services specifically support "Individuals on Ontario Disability Support Program"
AGES: "over the age of 16"
COST: "This free employment service began on August 3rd, 2010"
ROUTE: contact the Employment Ontario office directly or visit in person
URLS: https://fspeel.org/employment-services/ — LOADED-OK
CONTACT: 5975 Whittle Road, Unit 300, Mississauga ON L4Z 3N1 · 905-270-2250; Mon–Fri 8:30am–5:00pm
CURRENCY_EVIDENCE: published current hours and a dated service-start; an Employment Ontario-funded site
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Consistent with the SETTLED ruling that non-First-Nations ODSP employment support routes through Employment Ontario — this is a named Peel EO site that explicitly serves ODSP recipients, with an address and phone. Programs: one-on-one career counselling, resumé/cover letter, interview practice, job-readiness camps, skills training.
SOURCE_SECTION: 06_snowball.md (FSP branch)

---

### 16. ErinoakKids — SSAH fund management agency
KIND: administrator
CATCHMENT: ErinoakKids sites Brampton, Mississauga, Oakville, Orangeville; "The webpage doesn't specify a restricted catchment area"
DISABILITY_HOOK: children "under 18 years old" with a physical/developmental disability requiring support beyond typical age expectations; Ontario residents legally entitled to live in Canada, living at home with primary caregivers
AGES: under 18
COST: "No direct charge for families using ErinoakKids as their managing agency"
ROUTE: family applies for SSAH through the Ministry at tpon.gov.on.ca, THEN selects ErinoakKids as managing agency. ErinoakKids processes invoices and provides support services at no charge
URLS: https://erinoakkids.ca/all-services/family-supports/special-services-at-home — LOADED-OK
CONTACT: SSAH Client Financial Service Clerk 905-855-2690 ext. 2467
CURRENCY_EVIDENCE: live page with a named staff role and extension; current TPON application route
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Verbatim — families "will have a choice of having an agency (like ErinoakKids) to manage funds associated with SSAH or to use the Ministry." This is a **payee/fund-administration fact**, precisely the operational layer the project has repeatedly failed to capture from landing pages. A named local SSAH fund manager with a direct extension.
SOURCE_SECTION: 06_snowball.md (ErinoakKids branch)

---

### 17. ErinoakKids — Independent Living Program
KIND: program
CATCHMENT: ErinoakKids clients; program held at the University of Toronto Mississauga campus
DISABILITY_HOOK: "Applicants must be receiving centre-based physiotherapy and/or occupational therapy services at ErinoakKids" (plus must still be attending high school)
AGES: "clients ages 16 - 19"
COST: "$800 program fee"; the ErinoakKids Family Support Fund is explicitly offered as the bridge
ROUTE: online application → independent interview March 21, 2026 → twelve participants selected; "we are still currently accepting applications until spaces fill up!"
URLS: https://erinoakkids.ca/all-services/programs/independent-living-program — LOADED-OK
CONTACT: Andrea Cachia, Life Skills Coordinator, 905-855-2690 ext. 2684
CURRENCY_EVIDENCE: "2026 Program Dates: July 5-15"; interview date March 21 2026; live rolling intake
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: ⚠ Trap-aware: the title says "Independent Living" but the real filter is an active centre-based PT/OT caseload. Strongest currency evidence of any find. Note the fee + fund pairing is a two-row interaction.
SOURCE_SECTION: 06_snowball.md — ErinoakKids Independent Living Program

---

### 18. ErinoakKids — Respite (day + overnight, incl. the 18+ stream)
KIND: program
CATCHMENT: ErinoakKids' four sites — Brampton, Mississauga, Oakville, Orangeville
DISABILITY_HOOK: "respite offers a short-term break for caregivers of children, youth or young adults with complex medical or complex behavioural needs"; the Family Support Fund page independently confirms an "18+ overnight respite program"
AGES: children, youth AND young adults; explicit 18+ overnight stream
COST: not published
ROUTE: registration opens four times a year, "12-14 weeks before the start of the season" (Winter Jan–Mar / Spring Apr–Jun / Summer Jul–Aug / Fall Sep–Dec). Reschedule/cancel 905-855-2690 or 1-877-374-6625 press 3
URLS: https://erinoakkids.ca/all-services/family-supports/respite — LOADED-OK
CONTACT: 905-855-2690 / 1-877-374-6625 press 3 · respiteadmin@erinoakkids.ca
CURRENCY_EVIDENCE: live seasonal registration calendar with a stated 12–14-week lead; the 18+ stream corroborated on a second page
FINDER_CONFIDENCE: high on existence and route; medium on cost
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The 18+ overnight stream inside a CHILDREN's treatment centre is a genuinely surprising fact that crosses the 18 transition. The seasonal 12–14-week registration lead is actionable timing information. The page also names a "Regional Respite Centre" — unresolved.
SOURCE_SECTION: 06_snowball.md — ErinoakKids Respite

---

### 19. ErinoakKids — Assistive Devices Resource Service (ADRS)
KIND: program
CATCHMENT: "Brampton, Mississauga, Oakville, and Orangeville"
DISABILITY_HOOK: stream-specific — writing aids require a "documented physical disability preventing pen/pencil use"; adapted access requires a "physical disability preventing keyboard/mouse use"; face-to-face communication requires "minimum 20 symbols used intentionally across environments"
AGES: writing aids 7–18, "or under 6 with specific criteria"
COST: "Assistive Devices Program (ADP) provides funding for eligible clients"
ROUTE: Online Referral Form, three referral types — Face-to-Face Communication, Writing Aids, Adapted Access. Scope: HOME-based needs, not school-only
URLS: https://erinoakkids.ca/all-services/services/assistive-device-resource-services — LOADED-OK
CONTACT: 905-855-2690 / 1-877-374-6625
CURRENCY_EVIDENCE: live page with a current online referral form and current ADP linkage
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The project holds a recorded absence — "NO published ADP authorizer registry". This is a concrete named local ADP assessment/authorization route for Peel children, which partially answers that absence.
SOURCE_SECTION: 06_snowball.md — ErinoakKids ADRS

---

### 20. ErinoakKids — Transitions Services
KIND: program
CATCHMENT: Brampton, Mississauga, Oakville, Orangeville
DISABILITY_HOOK: "Specialized supports to children/youth who are preparing for a major transition in their life (e.g., transition to school, transition into the adult service system)"; eligibility covers clients approaching age 19 entering adult services or post-secondary, clients transitioning to high school with placement concerns, and "Clients with complex medical needs"
AGES: children/youth; the adult-service transition band is "approaching age 19"
COST: not published
ROUTE: clinician-referred only — "Referrals are made by clinicians already working with the child/youth"; no self-referral. Must already be receiving at least one ErinoakKids service
URLS: https://erinoakkids.ca/all-services/family-supports/transitions-services — LOADED-OK
CONTACT: Jon Greenaway, Transitions Consultant, 905-855-2690, ext. 2420
CURRENCY_EVIDENCE: named current staff role and extension
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The 18-transition is a core project concern and this is Peel's named local transition consultant. The clinician-only gate is important — a family cannot self-refer.
SOURCE_SECTION: 06_snowball.md (ErinoakKids branch)

---

### 21. ErinoakKids — Service Navigation
KIND: program
CATCHMENT: not specified on the page
DISABILITY_HOOK: current ErinoakKids clients "whose children require multiple services at ErinoakKids", "whose needs can be considered complex", and children who "could potentially remain with ErinoakKids past the age of 6 years"
AGES: not specified
COST: not published
ROUTE: "Speak to your clinician for more information" — clinician-gated
URLS: https://erinoakkids.ca/all-services/family-supports/service-navigation — LOADED-OK · child page /service-navigation/government-funding — LOADED-OK
CONTACT: none published for the service itself
CURRENCY_EVIDENCE: live page; no date
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Modest as a row, but its child page is a curated funding index (record 30) and it names the eligibility trigger "could potentially remain with ErinoakKids past the age of 6 years", which is a real service-continuity fact.
SOURCE_SECTION: 06_snowball.md (ErinoakKids branch)

---

### 22. Longo Family Resource Centres (ErinoakKids)
KIND: program
CATCHMENT: "Located at each of our three sites" — Brampton, Mississauga, Oakville (Orangeville peripheral). NOTE the site elsewhere lists FOUR locations; the LFRC is at three
DISABILITY_HOOK: client-gated — serves families receiving ErinoakKids services; the toy lending library is restricted to clients "currently receiving therapy"
AGES: children and their families
COST: facilities free to clients (family lounge, resource library, kitchenette with complimentary beverages, free Wi-Fi, work stations); "Therapeutic items available for purchase"
ROUTE: no application — walk in as a client
URLS: https://erinoakkids.ca/about-us/visiting-our-sites/lfrc — LOADED-OK
CONTACT: Brampton 905-855-2690 ext. 2205 · Mississauga ext. 2401 · Oakville ext. 2480
CURRENCY_EVIDENCE: published current hours "Monday to Friday, 8:30 a.m. to 4:30 p.m.", cashiering 9:00–12:00 and 1:00–4:00
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Modest but concrete — a toy lending library and a therapeutic-equipment retail point with three site-specific extensions. Exactly the practical thing caregivers ask about.
SOURCE_SECTION: 06_snowball.md — Longo Family Resource Centres

---

### 23. Caledon Specialist Clinic
KIND: provider
CATCHMENT: Caledon; "18 King Street East, Unit L9 in the Royal Courtyards", Bolton
DISABILITY_HOOK: the clinic is a venue; three resident clinics are in-scope — "Hear Well Be Well (free hearing clinic)" ages 9+; "CMHA Peel Dufferin addiction medicine clinic"; "Region of Peel dental program for children" up to 17. Also Headwaters obstetrics/gynecology and paediatrics, Dufferin Area FHT diabetes education, Peel Public Health sexual health
AGES: varies — hearing 9+, dental up to 17
COST: "Several programs explicitly offer free or reduced-cost care"; the hearing clinic is free
ROUTE: "Most services require physician or nurse practitioner referral"
URLS: https://ccs4u.org/health/caledon-specialist-clinic — 403 direct, LOADED-OK via r.jina.ai
CONTACT: 905-584-2300 ext. 920 or 905-857-4327 · caledonspecialistclinic@ccs4u.org
CURRENCY_EVIDENCE: a named current clinic roster with a dedicated extension and email
FINDER_CONFIDENCE: high on roster and contact; medium on each resident clinic's eligibility
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Run by CCS in partnership with Headwaters Health Care Centre. Two reasons it matters: it is where **Peel Public Health's children's dental program physically lands in Caledon** (we carry `public_health_dental` but not the Caledon site), and **Hear Well Be Well is a free hearing clinic in Peel** — directly relevant to the Deaf/hard-of-hearing coverage gap.
SOURCE_SECTION: 06_snowball.md — Caledon Specialist Clinic

---

### 24. The Darling Home for Kids — Family Support Program
KIND: program
CATCHMENT: "families...accessing our services" — inherits the Peel/Halton/Waterloo/Wellington/Dufferin catchment
DISABILITY_HOOK: inherited from client status (medically fragile / technology dependent); the program is "specialized services to support the mental health and well-being of the entire family unit throughout their caregiving journey"
AGES: Siblings Connect ages 8-11 and 12-16; Parents Connect across preschool / school-age / transitional youth
COST: not published; no grant or financial-help component
ROUTE: "Contact our Social Worker to learn more about our comprehensive Family Support Program"
URLS: https://www.darlinghomeforkids.ca/family-support-program/ — 403 direct, LOADED-OK via r.jina.ai
CONTACT: 905.878.7673 · info@darlinghomeforkids.ca
CURRENCY_EVIDENCE: named current components with real age bands; no explicit date
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Components: Siblings Connect, Parents Connect, Transitional Aged Youth Support Program, Grief and Bereavement Program, Ongoing Support Services (counselling + healthcare navigation). A **sibling** support program with published age bands is rare and our data carries almost nothing sibling-facing. Eligibility is inherited rather than restated and no intake route is published.
SOURCE_SECTION: 06_snowball.md — Darling Home Family Support Program

---

### 25. Peel Crisis Capacity Network — the 20-partner roster
KIND: provider
CATCHMENT: "Peel Region"
DISABILITY_HOOK: "People and families who have a developmental diagnosis and/or dual diagnosis in times of crisis"
AGES: "children and adults"
COST: not published
ROUTE: referral by "anyone with consent (self, family member, friend or service provider)"; office hours 9:00am–5:00pm weekdays
URLS: https://www.pccn.ca/ — LOADED-OK · https://www.pccn.ca/network-partners/ — LOADED-OK
CONTACT: office hours 905-273-4900 · after-hours 24/7 Crisis Support Peel 905-278-9036 · info@pccn.ca
CURRENCY_EVIDENCE: live partner roster with working partner URLs; the 24/7 number independently published by ErinoakKids and (per another modality) by CMHA Peel Dufferin — three sources agreeing
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (the org). The ROSTER and the business-hours line are not
SUGGESTED_DISPOSITION: SHIP (as depth + correction)
RATIONALE: **The single highest-yield page of this modality.** The roster IS the Peel developmental-services provider map. Nine of the twenty partners were carried by neither us nor any other modality: Karis Disability Services, Darling Home for Kids, Indus Community Services, Kinark Child and Family Services, Mary Centre, Our Place Peel, Peel Behavioural Services, Peel Children's Aid Society, SHIP. Also adds the missing 905-273-4900 business-hours line.
SOURCE_SECTION: 06_snowball.md — Peel Crisis Capacity Network roster

---

### 26. SHIP — Services and Housing In the Province
KIND: provider
CATCHMENT: NOT STATED in the source's own words — UNRESOLVED. PCCN membership is the only Peel evidence
DISABILITY_HOOK: program-level and partial — Community Homes for Opportunity: "people with serious mental illness within the community"; Assertive Community Treatment Teams: "individuals between the ages of 16- 65 who are experiencing great difficulty in accessing or going into the healthcare setting"; Early Psychosis Intervention: "individuals and their families at the first signs and symptoms". Behavioural Supports Ontario is "older adults" and is OUT
AGES: "youth, adults, families and seniors"; ACTT explicitly 16–65
COST: not published; a rent-subsidy stream exists
ROUTE: not published
URLS: https://shipshey.ca/ — 403 direct, LOADED-OK via r.jina.ai · https://shipshey.ca/programs — 403 direct, LOADED-OK via r.jina.ai · /housing, /housing/hansen, /housing/short-stay-crisis — enumerated, NOT loaded
CONTACT: 60 Courtneypark Drive West Unit 2, Mississauga ON L5W 0B3; no phone captured
CURRENCY_EVIDENCE: live site with a current program roster; current PCCN partner. No date captured
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **The largest single uncarried body found.** A Mississauga supportive-housing agency running ACTT, EPI, crisis housing and rent subsidy is a whole missing service class for Peel. Under the project's ruling, serious-mental-illness prose qualifies only where eligibility requires substantial functional impairment — the loaded pages do not carry that prose, and neither does a catchment statement. Three child pages would likely close it.
SOURCE_SECTION: 06_snowball.md — SHIP

---

### 27. Indus Community Services
KIND: provider
CATCHMENT: not stated verbatim on the homepage; Peel-based, current PCCN partner
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the nearest is a seniors framing, "Indus is helping seniors to stay in their home longer than ever, and alleviating pressure on the hospital and long-term care centres", which is out of population on its own. The Family Services page returned only crisis-intervention prose with no disability criterion
AGES: not captured
COST: not captured
ROUTE: not captured
URLS: https://www.induscs.ca/ — 307 direct, LOADED-OK via r.jina.ai · https://www.induscs.ca/family-services/ — LOADED-OK via r.jina.ai (no disability stream) · /health-services/, /apnahealth/, /housingltc/, /community-development/, /employment-services/, /newcomer-services/ — enumerated, NOT loaded
CONTACT: 905-275-2369 · 3038 Hurontario Street Suite 206, Mississauga ON L5B 3B9
CURRENCY_EVIDENCE: live site; current PCCN partner
FINDER_CONFIDENCE: low
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Org confirmed, in-scope program NOT confirmed. Worth finishing: a PCCN member by definition holds developmental-services crisis capacity, so an in-scope stream very likely sits behind /health-services/ or /apnahealth/. Two of seven category pages loaded — this is an incomplete hunt, not an absence.
SOURCE_SECTION: 06_snowball.md — Indus Community Services

---

### 28. Karis Disability Services — Peel footprint unresolved
KIND: provider
CATCHMENT: NOT ESTABLISHED for Peel from the org's own site; PCCN membership is the only Peel evidence
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE at the level the bar requires — only "can help you develop your skills, get involved in your community, try new sports, attend activities during the day, or explore employment and volunteer opportunities"
AGES: not captured
COST: not captured
ROUTE: not captured
URLS: https://karis.org/ — LOADED-OK · https://karis.org/find-support/ — 404 (treat as MOVED, not gone)
CONTACT: 1-519-783-6810 / 1-866-362-6810 · info@karis.org · head office 26 Peppler St, Waterloo ON N2J 3C4
CURRENCY_EVIDENCE: live site; current PCCN partner
FINDER_CONFIDENCE: low
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Fails tests 3 and 4 as loaded. Needs the district/location finder — see BROWSER-NEEDED. A large province-wide DD agency that is a Peel crisis-network partner is very likely operating in Peel.
SOURCE_SECTION: 06_snowball.md — Karis Disability Services

---

### 29. Kinark Autism Services — no published Peel location
KIND: absence
CATCHMENT: publishes locations in "Etobicoke, Markham, Oak Ridges/Richmond Hill, Oshawa" plus "services throughout Simcoe Region". Peel (Mississauga/Brampton) is NOT named
DISABILITY_HOOK: autism services (ABA home/centre/group/virtual/coaching, Connections for Students, foundational family services, summer camps, early years, parent education)
AGES: not stated on the page
COST: "free, confidential" consultation; OAP referenced as a funding route
ROUTE: free consultation via online form or 1-800-283-3377
URLS: https://signup.kinarkautismservices.ca/ — 301 to http://kinarkautismservices.ca/request-a-free-consultation/ — LOADED-OK
CONTACT: 1-800-283-3377 · main office 7271 Warden Ave, Markham ON L3R 5X5
CURRENCY_EVIDENCE: live intake page with a working consultation funnel
FINDER_CONFIDENCE: medium on the absence
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: PHONE
RATIONALE: **NOT a verified absence by this project's standard** — method was a single-page fetch of the org's own intake page, which is a location list rather than an exhaustive catchment statement. Kinark IS a Peel Crisis Capacity Network partner, so it holds Peel crisis capacity while publishing no Peel location; Etobicoke borders Mississauga and is the likely practical site. One phone call resolves it — logged to the phone ledger.
SOURCE_SECTION: 06_snowball.md — Kinark Autism Services

---

### 30. ErinoakKids' curated government-funding index
KIND: program
CATCHMENT: Peel/Halton/Dufferin via ErinoakKids
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE (it is an index page)
AGES: varies
COST: n/a
ROUTE: n/a
URLS: https://erinoakkids.ca/all-services/family-supports/service-navigation/government-funding — LOADED-OK
CONTACT: via ErinoakKids clinician
CURRENCY_EVIDENCE: live curated list with working outbound links
FINDER_CONFIDENCE: high
ALREADY_CARRIED: mostly yes
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Independently corroborates our carried set (DTC, RDSP, SSAH, Enhanced Respite, ACSD, OAP, Easter Seals Access 2 Entertainment) AND confirms **Easter Seals Incontinence Grant Program** — the row that shipped from Toronto — is published as a Peel route, "Ages 3-18 with chronic disabilities causing irreversible incontinence". Most valuable: it states the **regional respite-funding delivery split** — "Brampton, Caledon Community Living (BCCL)" for Brampton/Caledon, "Community Living Mississauga (CLM)" for Mississauga, "Halton Support Services (HSS)" (cwsds.ca) for Halton. That three-way split is a clean structural fact we do not carry.
SOURCE_SECTION: 06_snowball.md (ErinoakKids branch)

---

### 31. DSO Central West Region publishes NO agency roster
KIND: absence
CATCHMENT: Central West Region (incl. Peel)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://www.dsocwr.ca/ — LOADED-OK · https://www.dsocwr.ca/sitemap.xml — LOADED-OK (a sitemap INDEX only) · https://www.dsocwr.ca/community-resources/ — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: full live nav enumerated
FINDER_CONFIDENCE: high for this site
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: The brief predicted the Toronto pattern (a DSO agency listing by service category recovering 37 agencies, 23 uncarried). **It does not replicate.** DSOCWR's entire published tree is about-us / offices / services-and-supports / how-we-can-help / faq / community-resources / four housing pages / contact — no member or funded-agency roster anywhere. Method: full nav enumeration plus the sitemap index. Recorded so it is not re-hunted. Its /community-resources/ page is a 12-item generic provincial list, not an agency map. **The Peel Crisis Capacity Network partner roster (record 25) is the functional substitute.**
SOURCE_SECTION: 06_snowball_hunt.md

---

### 32. Region of Peel publishes no funded-agency roster on its Community Investment pages
KIND: absence
CATCHMENT: Region of Peel
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the grant funds organisations, not families
AGES: n/a
COST: grants to not-for-profits
ROUTE: n/a
URLS: http://peelregion.ca/business/community-partnerships/community-investment-program — LOADED-OK · http://peelregion.ca/business/community-partnerships — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: live pages
FINDER_CONFIDENCE: high for these pages; medium that no roster exists site-wide
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: I went looking for Peel's funded-agency roster as an agency index and it is not published on these pages. The program itself ("Funding for not-for-profit agencies to support their operations, development, and collaborative partnerships", incl. a B3 Funding Framework for "Black-led, Black-focused, and Black-serving" organizations) is OUT of scope as a family-facing benefit. Sub-pages About/Our funds/Applying were not individually loaded, so this is a page-level not site-level absence.
SOURCE_SECTION: 06_snowball.md — Region of Peel Community Investment Program

---

### 33. Our Place Peel
KIND: provider
CATCHMENT: "Region of Peel"
DISABILITY_HOOK: WEAK — strongest prose is "Counselling, assessments, access to resources, and system navigation to youth impacted by substance use and mental health challenges." Does NOT reach "substantial functional impairment in work and self-care"
AGES: "If you are between the ages of 16-24 and need help, please reach out to us."
COST: not published
ROUTE: 905-238-1383 (press 0) or info@ourplacepeel.org
URLS: https://ourplacepeel.org/ — LOADED-OK; /programs/ anchors enumerated
CONTACT: 905-238-1383 · info@ourplacepeel.org · 25 Capston Drive Suite 203, Mississauga ON L5W 0H3
CURRENCY_EVIDENCE: live site with an active intake line; current PCCN partner
FINDER_CONFIDENCE: high on the facts; the SCOPE judgement is the open question
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: My reading is that the hook fails the project's serious-mental-illness ruling. But it IS a PCCN developmental-services network partner, which is genuine counter-evidence — flagging for the verifier rather than deciding it myself. Recorded so it is not re-hunted.
SOURCE_SECTION: 06_snowball.md — Our Place Peel

---

### 34. Caledon Community Services — Assisted Living
KIND: program
CATCHMENT: "Peel Living buildings throughout Caledon or within designated areas of Bolton and Caledon East"
DISABILITY_HOOK: NONE — "eligible seniors" only; no disability criterion published
AGES: seniors
COST: "offered at no charge for eligible seniors"
ROUTE: "Call Ontario Health atHome at 310-2222 (no area code needed) to obtain a referral. Anyone can make a referral on your behalf, with your consent: a doctor, family member or friend."
URLS: https://ccs4u.org/health/assisted-living — LOADED-OK via r.jina.ai
CONTACT: seniors@ccs4u.org · (905) 584-2300 ext. 225
CURRENCY_EVIDENCE: live page; footer names Ontario and Peel Region as supporters
FINDER_CONFIDENCE: high on the facts
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Seniors-only, so out on age. Recorded so it is not re-hunted. TWO facts survive and are worth keeping regardless: **310-2222 is the no-area-code Ontario Health atHome number**, and the service is tied to **Peel Living** buildings — a housing-corporation-to-in-home-support link we do not carry.
SOURCE_SECTION: 06_snowball.md — CCS Assisted Living

---

### 35. Caledon Community Services — Community Caseworkers (The Exchange)
KIND: program
CATCHMENT: Caledon (Mobile Food Pantry serves the whole area; drop-in at Caledon East and Southfields library branches)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — general low-income/community support
AGES: not specified
COST: not specified; "Registration and eligibility apply"
ROUTE: book time with a community caseworker; by appointment only
URLS: https://ccs4u.org/life/the-exchange/community-care-coordination — LOADED-OK via r.jina.ai
CONTACT: 55 Healey Road Unit 10, Bolton ON L7E 5A2 · 905-584-2300 Ext. 201; Mon–Fri 9:00am–4:30pm
CURRENCY_EVIDENCE: published hours; named funders Region of Peel, Amazon Canada, Zonta Club of Brampton-Caledon
FINDER_CONFIDENCE: high on facts
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: No disability hook. Value is as the referral desk that routes Caledon residents onward. Recorded so it is not re-hunted.
SOURCE_SECTION: 06_snowball.md — CCS Community Caseworkers

---

### 36. Para-IT
KIND: provider
CATCHMENT: "Greater Toronto Area (GTA)" — includes Peel by definition but Peel is not named
DISABILITY_HOOK: "Adults with learning challenges that may stem from a Mild Intellectual Disability, Pervasive Developmental Disorder, Asperger's Syndrome, or in some cases collectively referred to as the Autism Spectrum, and adults with dyslexia"
AGES: post-secondary adults; range not published
COST: not published; certification tiered Bronze / Silver / Gold
ROUTE: "Click on the Register button above to book an appointment for a free assessment"
URLS: http://www.para-it.org/ — LOADED-OK · http://www.para-it.com/ — LOADED-OK but a redirect stub only
CONTACT: NONE published on the loaded pages — fails test 5
CURRENCY_EVIDENCE: NONE — no date, no fee schedule, no news item. Fails test 6
FINDER_CONFIDENCE: low
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Unusually specific hook prose, but no contact and no currency evidence, and GTA-wide rather than Peel-local. Note its Indigenous-adults stream — relevant to the Indigenous category if it verifies.
SOURCE_SECTION: 06_snowball.md — Para-IT

---

### 37. i Belong (L'Arche Canada)
KIND: provider
CATCHMENT: none — "No geographic restrictions"
DISABILITY_HOOK: "If you are a young adult with an intellectual disability who wants friends, this website is for you!"
AGES: young adults; no range
COST: free web resource
ROUTE: browse
URLS: http://www.ibelong.ca/ — LOADED-OK
CONTACT: contact page exists; details not shown
CURRENCY_EVIDENCE: "Copyright 2020 L'Arche Canada" — six years stale
FINDER_CONFIDENCE: high on the facts
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Not local, not a service, and stale. Funded by "the Government of Canada's Social Development Partnerships Program – Disability component". Recorded so it is not re-hunted.
SOURCE_SECTION: 06_snowball.md — i Belong

---

### 38. Opportunities Mississauga for 21 Plus (OM21)
KIND: provider
CATCHMENT: Mississauga
DISABILITY_HOOK: "Building Opportunities in Mississauga for adults with intellectual disabilities"
AGES: adults 21+ (per the organisation's purpose); no formal criteria published
COST: not published
ROUTE: not a direct-service intake — a family network. Its Community Base Sites are "Four day activity centers operated with Community Living Mississauga, offering horseback riding, swimming, music, computers, and community walks"
URLS: http://www.om21.ca/ — frameset only · https://www.mybest.ca/om/index.html — LOADED-OK · /mpp.html, /programs.html, /links.html — enumerated, not loaded
CONTACT: om21@mybest.ca; no phone or address published
CURRENCY_EVIDENCE: "As of January 2026, OM21 remains actively operating and recently transitioned to more affordable Canadian hosting" — a dated self-report
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Real, dated, but a family/advocacy network rather than a program (founded 1998 as the "925421+ Family Network"; "represents over 200 families"). Its value is the pointer to **Community Living Mississauga's four Community Base Sites**, a carried org's uncarried day-program service. NOTE: a "Step By Step Initiative" residential/respite home for 12 was PROPOSED and "the proposal not accepted by ministry" — do NOT carry it as a service.
SOURCE_SECTION: 06_snowball.md — OM21

---

### 39. Kids Pathways Peel (KPP)
KIND: program
CATCHMENT: Peel (implied by name and host); NOT stated verbatim — weak on test 3
DISABILITY_HOOK: "Planning and coordination services for families with children and youth who have special needs."
AGES: children and youth; no range published
COST: not stated (host is a free public information service)
ROUTE: direct contact; dedicated referral page at infopeel.ca/KPPref
URLS: https://www.kidspathwayspeel.com/ — 301 to https://infopeel.ca/kpp — LOADED-OK; siblings /kppwhattoexpect, /KPPaboutus, /KPPref, /KPPcontact, /KPPlinks enumerated
CONTACT: 905-890-9432 · contact@infopeel.ca · 75 Watline Avenue Unit #103, Mississauga ON L4Z 3E5; Mon/Wed/Fri 8:30am–5pm, Tue/Thu 8:30am–7:30pm
CURRENCY_EVIDENCE: published current opening hours; a live 301 showing active site maintenance
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: no as a named service (InfoPeel and CDRCP are carried)
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Delivered under InfoPeel / Community Information Partners Peel. Two cross-cutting facts: **905-890-9432 is the same number modality 04 recorded for the Peel French Language Services Directory** (InfoPeel is the shared front desk), and **75 Watline Avenue Unit #103 is the same address as The Indigenous Network** in the finder brief — a shared community-services building, not two separate facts to double-carry.
SOURCE_SECTION: 06_snowball.md — Kids Pathways Peel

---

### 40. Malton Neighbourhood Services / the Mississauga legal clinic satellite
KIND: provider
CATCHMENT: Malton (north Mississauga)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — nothing established
AGES: not established
COST: not established
ROUTE: reportedly a satellite clinic of Mississauga Community Legal Services at 3540 Morning Star Dr, Thursdays 3pm–6pm
URLS: maltonneighbourhoodservices.com — DNS ENOTFOUND (host does not resolve; correct domain unknown)
CONTACT: not established
CURRENCY_EVIDENCE: none
FINDER_CONFIDENCE: low — the satellite fact came from a search snippet and was NOT on the legal clinic's own page that I loaded
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: If it verifies it is genuinely useful — Malton is a distinct underserved Mississauga community and a walk-in ODSP-appeal clinic there is exactly the fact a caregiver cannot find. See BROWSER-NEEDED.
SOURCE_SECTION: 06_snowball.md — Malton Neighbourhood Services

---

### 41. Private accessible-transport operators named by Peel Respite Services
KIND: provider
CATCHMENT: not captured
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: not captured
COST: not captured
ROUTE: not captured
URLS: named on https://infopeel.ca/respite — LOADED-OK; the operators' own sites NOT loaded
CONTACT: not captured
CURRENCY_EVIDENCE: none
FINDER_CONFIDENCE: low
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **Kids Limo**, **Let's Buggy Inc.**, **Wheel Chair Accessible Transit Inc.** Ordinarily private businesses are OUT — recorded because a government-funded Peel service publishes them as the accessible-transport answer alongside TransHelp, which is the same reason the project ships private ADP vendors. Verifier's call.
SOURCE_SECTION: 06_snowball.md — Private accessible-transport operators

---

### 42–48. CORRECTIONS
All seven corrections are written in full in `notes/w0p2_pool/peel/00_corrections_06_snowball.md`:
- **C1** Mississauga Community Legal Services — `www.mississaugalegal.ca` does NOT resolve (DNS); live domain is `mississaugalegalclinic.ca`. Legal Aid Ontario publishes a stale address (130 Dundas St E); the clinic's own site publishes **Unit 104 – 1270 Central Parkway W, Mississauga ON L5C 4P4, 905-896-2050**. Adds hours and the DAU appeal role.
- **C2** North Peel & Dufferin Community Legal Services — website **northpeeldufferinjustice.ca**, 24 Queen St E Suite 700 Brampton L6V 1A3, 905-455-0160 / 1-866-455-0160, info@npdcls.clcj.ca; eligibility "Low income individuals residing in Brampton, Caledon and Dufferin County"; interpretation in 200+ languages.
- **C3** CWSDS — our row understates it. Seven service lines, not one; **Supportive Living Services catchment includes Mississauga**; Dual Diagnosis "people with co-occurring intellectual and mental health challenges"; STATE "persons living with dual diagnosis"; respite intake 905-844-7864 / intake@cwsds.ca; Passport 905-844-8888 Ext. 422 / passport@cwsds.ca.
- **C4** respiteservices.com dead as a front door (see record 7).
- **C5** Community Living Mississauga publishes two stale links (Options .com→.org 302; Kids Pathways Peel →infopeel.ca/kpp 301).
- **C6** `www.bccl.ca` is a **PARKED DOMAIN**; Brampton Caledon Community Living is at **bramptoncaledoncl.ca/en/**.
- **C7** Peel Crisis Capacity Network — we lack the business-hours line **905-273-4900**.
- **C8** A **third** Peel CIOC instance exists: **peel.cioc.ca** (distinct from peelfamilyconnect.cioc.ca), with its own record IDs. Flagged to the orchestrator for modality 02.

---

## SUB-AGENT RECORDS
Sub-agent A (Indigenous + francophone) → `06_sub_a_indigenous_franco.md`
Sub-agent B (fee-for-service DS layer + Deaf/blind/deafblind) → `06_sub_b_ffs_sensory.md`
Both files are on disk and are part of this modality's output. Their candidate blocks and hunt records are written in their own files in the same shape as above; the orchestrator should read them directly rather than have them re-flattened here.
