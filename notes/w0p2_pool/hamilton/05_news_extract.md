# Hamilton — FINDER 05 (local news + council/staff reports) — structured extract

One record per candidate/correction. `DISABILITY_HOOK` carries the mandatory
NO-ELIGIBILITY-PROSE flag where the source gives none.

Source sections referenced below live in `05_news.md`.

---

### 1. HSR Fare Assist — discount is 50% and the programme is permanent (not a 30% pilot)
KIND: correction
CATCHMENT: City of Hamilton residents
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE for disability as such — the programme is income-tested, and that is the point of the correction. Quoted: "Hamilton residents with household incomes below the Low-Income Measure qualify for a 50% Fare Assist discount on single-ride PRESTO fares for themselves and their family. Eligibility is based on Total Household Income, regardless of income source." The disability relevance is explicit elsewhere on the same page: "The discount applies to both conventional and accessible transit. This means it also applies to trips taken on DARTS vehicles." And the income-source list names "the Ontario Disability Support Program (ODSP), the Canada Pension Plan disability benefit (CPP Disability) … Workplace Safety and Insurance Board (WSIB)".
AGES: household-wide; "spouse and children ages 13-17"; "Children 12-and-under ride free with PRESTO"; "individuals aged 18 or 19 who have not yet filed a tax return may also qualify"
COST: 50% off single-ride PRESTO fares (was 30%). Not valid on monthly or annual passes. Approval lasts one year; re-apply annually. Fare capping after 11 paid PRESTO trips per week.
ROUTE: apply online or in person through Ontario Works or the HSR Customer Service Office
URLS: https://www.hamilton.ca/home-neighbourhood/hsr/fares/hsr-fare-assist (LOADED-OK) · https://www.hamilton.ca/city-council/news-notices/news-releases/hamilton-makes-fare-assist-program-permanent (LOADED-OK) · https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=443647 (LOADED-OK, memo PW25020)
CONTACT: 905-528-4200 · HSR Customer Service — from the Fare Assist page
CURRENCY_EVIDENCE: media release published 2025-12-11 (page date modified 2025-12-11); memo PW25020 dated 2025-04-08; live page states "Effective January 1, 2026"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (`prog_hsr_fare_assist`)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Two dated City sources agree, and the stored pilot end date (2026-06-30) is now in the past, so a stale row is wrong in both directions. The DARTS applicability sentence is the single most useful new fact for our population.
SOURCE_SECTION: 05_news.md § ENDED / CHANGED → "CORRECTION — HSR Fare Assist"

### 2. Temporary Transit Fare Special Program (personal mobility device / CNIB cardholders) — ENDED
KIND: absence
CATCHMENT: City of Hamilton (HSR riders)
DISABILITY_HOOK: quoted — "persons who use a personal mobility device (PMD), such as a wheelchair, scooter, walker, and CNIB cardholders". This was a disability-STATUS door with no income test on its face.
AGES: not published
COST: n/a — programme suspended
ROUTE: n/a — riders are routed to Fare Assist, which is income-tested
URLS: https://www.hamilton.ca/home-neighbourhood/hsr/fares/hsr-fare-assist (LOADED-OK — the suspension is stated on the successor programme's own page)
CONTACT: 905-528-4200 · HSR Customer Service
CURRENCY_EVIDENCE: "suspended" effective 2026-01-01, stated on the live Fare Assist page and echoed as "replaces" in the 2025-12-11 media release
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Record as an absence-with-history, not a row. The consequence is real and asymmetric: a disabled Hamilton rider ABOVE the LIM lost their only fare concession on 2026-01-01. A family asking "is there a wheelchair/CNIB transit discount?" must be told no, and told why.
SOURCE_SECTION: 05_news.md § ENDED — Temporary Transit Fare Special Program

### 3. Affordable Transit Pass (Ontario Works recipients) — ENDED
KIND: absence
CATCHMENT: City of Hamilton (HSR riders on Ontario Works)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the door was OW receipt, not disability
AGES: not published
COST: n/a — suspended
ROUTE: n/a — routed to Fare Assist
URLS: https://www.hamilton.ca/home-neighbourhood/hsr/fares/hsr-fare-assist (LOADED-OK)
CONTACT: 905-528-4200 · HSR Customer Service
CURRENCY_EVIDENCE: suspended effective 2026-01-01, per the live successor page and the 2025-12-11 release
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Lower impact than record 2 (income-tested before and after), but any stored reference to an "Affordable Transit Pass" for OW recipients is now wrong.
SOURCE_SECTION: 05_news.md § ENDED — Affordable Transit Pass

### 4. Hamilton Public Health Dental Health Bus (adult) — ENDED, with a live-looking alert page still up
KIND: absence
CATCHMENT: City of Hamilton; the bus served five named community sites — Norman Pinky Lewis (192 Wentworth St N), Neighbour to Neighbour Centre (28 Athens St), Kiwanis Boys and Girls Club (45 Ellis Ave), Dominic Agostino Riverdale Community Centre (150 Violet Ave), Central Memorial (93 West Ave S)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE for disability — the door was "residents of Hamilton who have no other form of dental insurance and cannot afford dental care in the community". In scope only as the delivery arm of a carried municipal dental row.
AGES: adults
COST: free (100% municipal levy funded); 2024 budget $428,126
ROUTE: was walk-up at the five sites; now "Please call the Dental Clinic at 905-546-2489"
URLS: https://www.hamilton.ca/alert/dental-health-bus-closed-due-ongoing-mechanical-issues (LOADED-OK — STILL PUBLISHED, dated 2023-04-14, says "closed", implying temporary) · https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=413570 (LOADED-OK, BOH24020, 10pp) · DocumentId=413571 (LOADED-OK, Appendix A)
CONTACT: 905-546-2489 (Dental Clinic, from the alert page)
CURRENCY_EVIDENCE: BOH24020 to Public Health Committee, 2024-07-10, recommending disposal of the vehicle; the underlying failure dated August 2023
FINDER_CONFIDENCE: high on the disposal decision; medium that no successor mobile adult service exists
ALREADY_CARRIED: no (the bus itself); the Adult Dental programme IS carried as `prog_hamilton_adult_dental_clinic`
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: The textbook shape this modality exists to catch — a City page that still says "closed due to ongoing mechanical issues" for a vehicle Council approved for disposal fifteen months later. Also corrects correction C6 in one respect: the monthly Dominic Agostino bus is the SENIORS Oral Health Bus, a different vehicle, not the adult service.
SOURCE_SECTION: 05_news.md § ENDED — Dental Health Bus

### 5. Accessible Taxi Financial Incentive Program (City of Hamilton) — COLLAPSING, not yet ended
KIND: correction
CATCHMENT: City of Hamilton
DISABILITY_HOOK: quoted — the ACPD letter frames it throughout as accessible on-demand transport for "people with disabilities", invoking "the Accessibility for Ontarians with Disabilities Act requirement to provide equivalent accessible service"
AGES: not applicable
COST: the incentive is paid to taxi operators, not to riders; riders pay fares (and may use Taxi Scrip)
ROUTE: n/a for families — this is a supply-side programme
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=478153 (LOADED-OK, motion) · DocumentId=478154 (LOADED-OK, letter/Appendix A)
CONTACT: routed via ACPD / City Licensing and By-law; no public intake
CURRENCY_EVIDENCE: ACPD motion and letter to Mayor and Council, 2025-12-09, with counts dated September 2025
FINDER_CONFIDENCE: high on the facts and figures; LOW that the programme is already dead — do not state that
ALREADY_CARRIED: no; bears on `prog_hamilton_taxi_scrip`
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Attach as a CAVEAT to Taxi Scrip rather than as a row. ~45 accessible taxis pre-pandemic → ~12 as at Dec 2025; "By 2027, all accessible taxis currently on the road will have aged out of service." Scrip is only worth what there are vehicles to spend it on. The promised Q2 2026 Schedule 25 review was not found — see record 16.
SOURCE_SECTION: 05_news.md § COLLAPSING — Accessible Taxi Financial Incentive Program

### 6. Advisory Committee for Persons with Disabilities → Accessibility Committee for Persons with Disabilities — RENAMED
KIND: correction
CATCHMENT: City of Hamilton
DISABILITY_HOOK: quoted (the body's own name) — "Accessibility Committee for Persons with Disabilities"
AGES: n/a
COST: n/a
ROUTE: public delegations to the committee; meetings published on the City meeting portal
URLS: https://pub-hamilton.escribemeetings.com/ (LOADED-OK — both names appear in the site's own committee dropdown, which is the trap)
CONTACT: City Clerk / Legislative Coordinator via the meeting portal
CURRENCY_EVIDENCE: agenda item "Changing the Name of the Advisory Committee for Persons with Disabilities (ACPD) to Accessibility Committee for Persons with Disabilities (ACPD)"; meeting counts from the eScribe API — Advisory: 1 meeting in 2024 (2024-01-09), 0 in 2025, 0 in 2026; Accessibility: 11 in 2024 (from 2024-02-13), 12 in 2025, 8 in 2026 (latest 2026-08-11)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The acronym ACPD is unchanged, so the rename is invisible unless you look at meeting counts. Both names persist in the City's own dropdown and the stale one returns a silent empty result. This is a routing fact worth carrying so it is not re-derived every sweep.
SOURCE_SECTION: 05_news.md § RENAMED — ACPD

### 7. Public Health Committee → Board of Health (Hamilton) — RENAMED / RESTRUCTURED
KIND: correction
CATCHMENT: City of Hamilton
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a governance body, not a service
AGES: n/a
COST: n/a
ROUTE: public delegations; meetings on the City meeting portal
URLS: https://pub-hamilton.escribemeetings.com/ (LOADED-OK)
CONTACT: City Clerk via the meeting portal
CURRENCY_EVIDENCE: eScribe API meeting counts — Public Health Committee: 12 in 2024, 0 in 2025, 0 in 2026; Board of Health (Hamilton): 0 in 2024, 6 in 2025, 7 in 2026. Corroborating agenda items: "Invitation to Dr. Richardson to Discuss Board of Health Changes and the Needs of Persons with Disabilities in Hamilton"; "Board of Health Governance and the Needs of Persons with Disabilities in Hamilton"
FINDER_CONFIDENCE: high on the change-over; medium on its legal character (rename vs restructure) — the governance report itself was not read
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Routing knowledge. BOH-numbered reports before 2025 sit under "Public Health Committee"; a search under "Board of Health" for 2024 returns a silent empty.
SOURCE_SECTION: 05_news.md § RENAMED — Public Health Committee

### 8. TEAD Therapeutic Riding Centre — therapeutic riding, clinical services, and a participant subsidy
KIND: program
CATCHMENT: not stated by the source; the centre is a 98-acre farm in Mount Hope, within the City of Hamilton — CATCHMENT UNVERIFIED
DISABILITY_HOOK: quoted — "Therapeutic riding lessons are offered morning, afternoons and evenings, 6 days a week to support more than 120 riders with a disability." Summer camp: "fully integrated" for "children with or without disabilities."
AGES: not published on the programs page
COST: lessons are fee-based (fees not published on the pages loaded). Subsidy, quoted: "Occasionally, TEAD is able to offer subsidies to participants in need. Our ability to do this depends on any grants given to us, therefore subsidies are not always available."
ROUTE: New Rider Application to start; for the subsidy, submit the TEAD Subsidy Request Form + TEAD Subsidy Policy to troton@tead.on.ca "before registration begins" — "new forms must be submitted before each session"
URLS: https://www.tead.on.ca/subsidies (LOADED-OK) · https://tead.on.ca/programs (LOADED-OK) · https://tead.ca/ (DNS FAIL — not the live domain)
CONTACT: troton@tead.on.ca (programs, camp, subsidies) · clinical@tead.on.ca (clinical) — from tead.on.ca/programs. No phone or address on the pages loaded.
CURRENCY_EVIDENCE: City Enrichment Fund 2026 award to the SUBSIDY line specifically — "SAL - E4 · TEAD Therapeutic Riding Centre · Subsidies · rating B · 2025 $3,750 · 2026 recommended $3,750", report dated 2026-05-20; site footer "© 2026"
FINDER_CONFIDENCE: high on the organisation and its programmes; medium on the subsidy as a dependable benefit
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Disability-specific, family-facing, and it carries its own fee subsidy — the exact shape of an in-scope row. Also delivers OT, SLP and psychotherapy alongside riding. The City funded the subsidy line in two consecutive years, which is unusually good currency evidence for a small charity. MUST ship with TEAD's own caveat that subsidies are not always available, and needs a catchment and a phone number added.
SOURCE_SECTION: 05_news.md § NEW CANDIDATES — TEAD

### 9. Royal Hamilton Yacht Club — Able Sail
KIND: program
CATCHMENT: Hamilton area (per Parasport Ontario; the club is at 555 Bay Street North, Hamilton)
DISABILITY_HOOK: quoted — "Royal Hamilton Able Sail is a sailing program for individuals with a physical or developmental disability, age 8 and up."
AGES: quoted — "age 8 and up"
COST: not published on the pages loaded
ROUTE: contact the club — sail@rhyc.ca / 905-528-8464
URLS: https://www.rhyc.ca/able-sail- (LOADED-OK, but the programme body was truncated — contact block and "© 2026" footer confirmed) · https://parasportontario.ca/clubs/the-royal-hamilton-yacht-club (LOADED-OK — this is where the eligibility prose came from)
CONTACT: 905-528-8464 · sail@rhyc.ca · 555 Bay Street North, Hamilton, Ontario, L8L 1H1 — from rhyc.ca/able-sail-
CURRENCY_EVIDENCE: CEF 2026 award — "SAL - E2 · Royal Hamilton Yacht Club · RHYC Able Sail · rating A · 2025 $5,753 · 2026 recommended $5,753", report dated 2026-05-20; RHYC site footer "© 2026 Royal Hamilton Yacht Club"
FINDER_CONFIDENCE: high — funded twice in the City's Accessibility stream, and the eligibility prose is confirmed on an independent source (Parasport Ontario), satisfying the "exists on a source that is not itself" test
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Explicit physical-or-developmental-disability eligibility, an age floor of 8, adapted boats and transfer lifts, running since 2001. Fees still need to be captured before it is described to a family.
SOURCE_SECTION: 05_news.md § NEW CANDIDATES — RHYC Able Sail

### 10. S.W.A.M. Hamilton — 1-on-1 swimming lessons for children with disabilities
KIND: program
CATCHMENT: Hamilton — delivered at "Boys and Girls Club Hamilton-Halton Pool, located at 45 Ellis Avenue, Hamilton, ON"
DISABILITY_HOOK: quoted — "Affordable and inclusive 1-on-1 swimming lessons for children with disabilities"
AGES: "children" — no numeric band published. UNVERIFIED.
COST: not published on the page; the programme describes itself as "affordable"
ROUTE: quoted — "Registration is done on a first come, first serve basis" via the "S.W.A.M. Hamilton Winter 2026 Registration Link" (a Google Form on the page)
URLS: https://www.swamcanada.ca/swam-hamilton (LOADED-OK)
CONTACT: hamilton@swamcanada.ca · Instagram @swamhamilton · Facebook "SWAM Hamilton"
CURRENCY_EVIDENCE: "Winter 2026" registration open on the page as at 2026-08-19
FINDER_CONFIDENCE: medium-high — explicit disability eligibility, a named venue and an open current-season registration; but no fee, no age band, and no phone
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: 1-on-1 adapted swim instruction for disabled children is a high-demand, thinly-supplied service and we carry nothing like it for Hamilton. Needs fees and an age band before it can be described. Note the venue, 45 Ellis Avenue, is the same Boys and Girls Club site the disposed Dental Health Bus used to serve.
SOURCE_SECTION: 05_news.md § NEW CANDIDATES (surfaced while verifying the Hamilton Aquatic Club lead)

### 11. Hamilton Brain Injury Association (HBIA)
KIND: provider
CATCHMENT: quoted — "persons with acquired brain injuries in Hamilton"; services open to people in Hamilton "who have an acquired brain injury, and their friends and families"
DISABILITY_HOOK: quoted — "Dedicated to improving the lives of persons with acquired brain injuries in Hamilton."
AGES: adults; no numeric band published — UNVERIFIED
COST: "free drop-in groups and clubs"
ROUTE: Participant Referral Form on the site; programme calendar published
URLS: https://www.hbia.ca/ (LOADED-OK) · https://www.hamiltonbraininjury.org/ (DNS FAIL — not a live domain)
CONTACT: B-20 King St W, Stoney Creek · 289-442-4023 — ⚠ TAKEN FROM 211/Red Book SEARCH SUMMARIES, NOT FROM A PAGE I LOADED. Must be confirmed on hbia.ca before shipping.
CURRENCY_EVIDENCE: City Enrichment Fund MULTI-YEAR grantee — "MYF - CS - F4 · Hamilton Brain Injury Association · Community Services - Community Capacity Grows · rating A · 2025 $18,800 · 2026 recommended $18,800", report dated 2026-05-20
FINDER_CONFIDENCE: high on existence and current operation (multi-year City funding is strong evidence of a going concern); medium on the published contact details
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Acquired brain injury is a population NONE of the 27 carried Hamilton organisations covers. Free peer support, family support and spouse support, founded 1986. The address/phone must be re-sourced from the org's own site first.
SOURCE_SECTION: 05_news.md § NEW CANDIDATES — HBIA

### 12. Down Syndrome Association of Hamilton — O.W.L.S. and Owlets
KIND: program
CATCHMENT: individuals with Down syndrome "and their families in the Hamilton and surrounding areas"
DISABILITY_HOOK: quoted — O.W.L.S. is "a literacy and SLP led speech program for individuals with Down syndrome of all ages."
AGES: quoted — Owlets "Ages 0-8 are welcome"; O.W.L.S. "ages 8 and older"
COST: quoted — "Thanks to our generous donors, we provide this program free to our members." Membership free for adults with Down syndrome; $25/year for families.
ROUTE: waitlist registration on the OWLS page; "We encourage you to email contactus@dsah.ca if you haven't attended before."
URLS: https://dsah.ca/owls/ (LOADED-OK) · https://dsah.ca/ (LOADED-OK) · https://dsahamilton.ca/ (DNS FAIL)
CONTACT: contactus@dsah.ca — from the OWLS page. No phone or address on the pages loaded.
CURRENCY_EVIDENCE: the OWLS page is live and states groups meet "Thursday evenings" and are "Currently Waitlisted". ⚠ The 2026 CEF application was REFUSED — "CS - H26 · The Down Syndrome Association of Hamilton · O.W.L.S. · rating D · 2025 CEF funding $0 · request $11,000 · 2026 recommended $0" (2026-05-20).
FINDER_CONFIDENCE: high that the association and OWLS exist and are family-facing; medium on capacity
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Ages 0-8 and 8+, free to members, explicit Down syndrome eligibility — clean in-scope. But it MUST ship carrying the waitlist, because the honest answer to a parent is "this exists, it is free, and there is a queue." The $0-in-both-years City funding is context for that queue, not evidence the programme ended.
SOURCE_SECTION: 05_news.md § NEW CANDIDATES — DSAH

### 13. Canada Disability Benefit Outreach in Hamilton — Hamilton Roundtable for Poverty Reduction, via Hamilton Community Legal Clinic
KIND: program
CATCHMENT: Hamilton (the grant is City Enrichment Fund, City of Hamilton)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE from the deliverer. The only disability wording is the funded project's own title, "Canada Disability Benefit Outreach in Hamilton", and the benefit it targets is disability-scoped by statute. Per the six-test bar this is NOT sufficient to describe eligibility to a family.
AGES: not published
COST: free to residents (outreach). City award: request $14,500 · 2026 recommended $5,408 · rating A · 2025 CEF funding $0 (new in 2026)
ROUTE: unknown — no public intake route located. This is the gap.
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=492572 (LOADED-OK, 47pp, the grant register)
CONTACT: not located; the host legal entity in the register is the Hamilton Community Legal Clinic, already carried as `loc_hamilton_legal_clinic`
CURRENCY_EVIDENCE: funded in the 2026 CEF round, report dated 2026-05-20; independently corroborated by an ACPD agenda item — "Tom Cooper, Hamilton Roundtable for Poverty Reduction, respecting a potential partnership with ACPD to develop outreach and education material to inform about the upcoming Canada Disability Benefit"
FINDER_CONFIDENCE: high that it is funded and new in 2026; medium-low on what a family can actually access
ALREADY_CARRIED: no (the programme); its host organisation IS carried
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Highest-leverage lead in this file relative to effort remaining. The Canada Disability Benefit is the newest thing our entire population is trying to navigate, and this is a funded, Hamilton-specific, 2026-new helper for it, hosted by an organisation we already carry. One phone call to the legal clinic likely converts it to SHIP.
SOURCE_SECTION: 05_news.md § NEW CANDIDATES — Canada Disability Benefit Outreach

### 14. City Enrichment Fund — "SAL - E Accessibility" stream (and SAL - D Sport Development/Inclusion)
KIND: intake_routing
CATCHMENT: City of Hamilton
DISABILITY_HOOK: the stream is named "Accessibility" and the Community Services program area states its adjudicators bring "lived experience and subject matter expertise in the areas of homelessness, children, youth, seniors, community capacity building, intimate partner violence, and persons with disabilities sectors." The stream funds organisations, not individuals — families do not apply.
AGES: n/a
COST: 2026 SAL-E Accessibility budget $28,500, 4 applications, 4 funded, $19,497 recommended. SAL-D Sport Development/Inclusion budget $281,175, 40 applications, $153,181 recommended. Community Services program area budget $3,032,564, 167 applications.
ROUTE: organisational grant application to the City; NOT a family-facing route
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=492576 (LOADED-OK, Appendix F, Program Area Details) · DocumentId=492572 (LOADED-OK, Appendix A, the grantee register)
CONTACT: City of Hamilton Grants; reports go to the Grants Sub-Committee
CURRENCY_EVIDENCE: GRA26003 to Grants Sub-Committee, 2026-05-20; prior-year equivalent GRA25003, 2025-05-14
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (record 27 of `03_cmsm_extract.md` covers the CEF Community Services stream; the SAL Accessibility stream is not covered)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Not a row for families, but a METHOD finding worth carrying: the CEF grantee register is the most reliable dated index of which small Hamilton disability organisations are currently operating, and its Accessibility stream is where adapted recreation lives. Records 8, 9 and 15 all came out of four lines of it.
SOURCE_SECTION: 05_news.md § NEW CANDIDATES — preamble

### 15. Saltfleet Stoney Creek Soccer Club — "SSC - Special Needs & All Abilities Program"
KIND: program
CATCHMENT: Stoney Creek (a former municipality now within the City of Hamilton)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — only the funded project's registered title names special needs. Eligibility prose not loaded.
AGES: not published
COST: not published; City award 2025 $5,794 · 2026 recommended $5,794
ROUTE: not located
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=492572 (LOADED-OK)
CONTACT: not located
CURRENCY_EVIDENCE: CEF 2026 — "SAL - D27 · Saltfleet Stoney Creek Soccer Club Inc · rating A · 2025 $5,794 · 2026 recommended $5,794", report dated 2026-05-20
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Funded two years running under a title that names the population, but no eligibility prose, fees, ages or contact. Cheap to settle; do not describe it to a family until settled.
SOURCE_SECTION: 05_news.md § NEW CANDIDATES — Saltfleet Stoney Creek Soccer Club

### 16. Hamilton Aquatic Club — "HAC Para Ready Program"
KIND: program
CATCHMENT: Hamilton
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — and a targeted search of the club's own material did NOT surface a para programme. The City placed the grant in its Accessibility stream; the club's public pages describe swim school and junior competitive streams.
AGES: not published
COST: not published; City award 2025 $4,200 · 2026 recommended $4,200
ROUTE: not located
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=492572 (LOADED-OK) · https://www.hacswim.ca/page/about (not loaded directly by me — seen only in search results)
CONTACT: not located
CURRENCY_EVIDENCE: CEF 2026 — "SAL - E3 · Hamilton Aquatic Club · HAC Para Ready Program · rating B · 2025 $4,200 · 2026 recommended $4,200", 2026-05-20
FINDER_CONFIDENCE: low-medium — funded twice in the Accessibility stream, but unconfirmed on the club's own site
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Deliberately NOT upgraded. The measured trap is titles that do not survive their eligibility prose, and here the club's own public description does not mention para swimming at all. Record 10 (S.W.A.M. Hamilton) surfaced while checking this one and is the stronger candidate.
SOURCE_SECTION: 05_news.md § NEW CANDIDATES — Hamilton Aquatic Club

### 17. Flamborough Dundas Soccer Club — "Sport & Active Lifestyles"
KIND: program
CATCHMENT: Flamborough / Dundas (former municipalities within the City of Hamilton)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the application title is entirely generic. The ONLY disability signal is that the City placed the award in the CEF Accessibility stream.
AGES: not published
COST: not published; 2025 $5,794 · 2026 recommended $5,794
ROUTE: not located
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=492572 (LOADED-OK)
CONTACT: not located
CURRENCY_EVIDENCE: CEF 2026 — "SAL - E1 · rating A · 2025 $5,794 · request $27,900 · 2026 recommended $5,794", 2026-05-20
FINDER_CONFIDENCE: low
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Flagged rather than claimed. Recorded only so a later pass does not have to re-derive the SAL-E stream membership.
SOURCE_SECTION: 05_news.md § NEW CANDIDATES — Flamborough Dundas Soccer Club

### 18. ATS/DARTS — new points-based Late Cancellation and No-Show policy, replacing the 2005 policy
KIND: correction
CATCHMENT: City of Hamilton (ATS registrants)
DISABILITY_HOOK: inherits from ATS registration itself; the policy applies to registered ATS customers. Quoted purpose: "to address patterns of misuse through escalating consequences up to and including suspension of service."
AGES: n/a
COST: no financial penalty — quoted, a "2004 Human Rights Tribunal of Ontario settlement eliminated financial penalties for this type of policy". The penalty is service suspension.
ROUTE: enforcement by ATS staff via the booking software; an appeal panel with a terms of reference "to be drafted"
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=457898 (LOADED-OK, memo PW25049) · DocumentId=457897 (presentation, not extracted)
CONTACT: Michelle Martin, Manager, Public Works, Transit / Accessible Transportation Services (named author/submitter)
CURRENCY_EVIDENCE: memo PW25049 to ACPD, dated 2025-07-08; enforcement "targeting the beginning of Q3 2025"
FINDER_CONFIDENCE: high that the policy exists and is a genuine gap in what we carry; the commencement date is NOT confirmed
ALREADY_CARRIED: no — correction C8 covers ATS eligibility mechanics but nothing on no-shows
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Two facts change outcomes for a DARTS-dependent family: (1) cancelling ON TIME, however often, is no longer penalised — the old frequency-based rule punished it; (2) no-shows escalate to suspension of service, with an appeal. Must be phrased as approved-in-2025-with-enforcement-targeted-from-Q3-2025, not as a live enforcement date.
SOURCE_SECTION: 05_news.md § DEPTH — ATS Late Cancellation and No-Show policy

### 19. ATS Eligibility Appeal Policy and Procedure — formal document numbers
KIND: correction
CATCHMENT: City of Hamilton (ATS applicants)
DISABILITY_HOOK: inherits from ATS eligibility, which correction C8 already quotes as "not based on a particular disability or income level"
AGES: n/a
COST: free
ROUTE: the published ATS appeal process
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=403074 (LOADED-OK, 2pp — "ATS Eligibility Appeal Policy (PW-TR-ATS-Y-002-006)") · DocumentId=403075 ("ATS Eligibility Appeal Procedure (PW-TR-ATS-P-006-006)")
CONTACT: Accessible Transportation Services, City of Hamilton
CURRENCY_EVIDENCE: tabled at ACPD 2024-04-09
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partially — C8 notes "a published appeals route" without the citable identifiers
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Policy number PW-TR-ATS-Y-002-006 and procedure number PW-TR-ATS-P-006-006 are the citable handles for an appeal. Useful precisely when a family is told informally that there is no appeal.
SOURCE_SECTION: 05_news.md § DEPTH — ATS Eligibility Appeal policy

### 20. Snow Clearing Subsidy — $450 CONFIRMED at 2026-05-07, plus the by-law number
KIND: correction
CATCHMENT: City of Hamilton
DISABILITY_HOOK: quoted — "the City offers a $450 Snow Clearing Subsidy for low-income seniors and residents with disabilities to hire help with snow removal"
AGES: 65+ and/or physical disability (per correction C5, unchanged)
COST: $450 (paid as two instalments of $225 per C5)
ROUTE: unchanged — Special Supports, 905-546-2590
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=491140 (LOADED-OK, 6pp, CCR SAC 26-001)
CONTACT: Special Supports 905-546-2590 (from C5, not re-sourced here)
CURRENCY_EVIDENCE: Citizen Committee Report CCR SAC 26-001, Seniors Advisory Committee to Emergency & Community Services Committee, 2026-05-07
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (`prog_hamilton_snow_clearing_subsidy`)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: This is a CONFIRMATION, not a correction — exactly what the standing "frozen figures" fact predicts. It independently corroborates correction C5's $450 from a more recent City document. New detail worth adding: the duty is Snow Removal By-law 03-296, "within 24 hours of the cessation of a Winter Storm Event". Also gives the City's own figure of "approximately 155,850 people aged 15 and over identify as living with disabilities" in Hamilton.
SOURCE_SECTION: 05_news.md § DEPTH — Snow Clearing Subsidy confirmed

### 21. Taxi Scrip / ATS — City RFI on Transportation Network Companies (18 submissions)
KIND: correction
CATCHMENT: City of Hamilton
DISABILITY_HOOK: quoted — the RFI sought companies able "to provide door-to-door transportation options for persons with disabilities"
AGES: n/a
COST: n/a
ROUTE: n/a — market research, not a service
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=473058 (LOADED-OK, memo PW25093)
CONTACT: Accessible Transportation Services, City of Hamilton
CURRENCY_EVIDENCE: memo PW25093 to ACPD, 2025-11-11; RFI issued March 2025; Communication Update HSR2501, 2025-03-27
FINDER_CONFIDENCE: high on the facts
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Changes nothing a family can use today. Record as a forward-looking caveat on Taxi Scrip and ATS. The memo is explicit: "the RFI process is a market research exercise and not a competitive procurement process." It names the two services a future procurement would complement — "the shared-ride door-to-door service and the Taxi Scrip program".
SOURCE_SECTION: 05_news.md § DEPTH — Taxi Scrip / TNC RFI

### 22. HSR myRide on-demand transit — expansion and a VOLUNTARY co-mingled option for disabled riders
KIND: program
CATCHMENT: currently Waterdown; new zones planned 2027 — "Mount Hope" and "Stoney Creek"
DISABILITY_HOOK: quoted from the recommendation — "Customers with disabilities are invited to try the service and provide feedback · NO trips will be mandatory during this period"
AGES: n/a
COST: standard HSR fares; Fare Assist's 50% discount applies to conventional and accessible transit
ROUTE: on-demand booking; not yet available to ATS customers as a substitute
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=491526 (LOADED-OK, 14pp) · https://www.hamilton.ca/home-neighbourhood/hsr/schedule-route-tools/hsr-myride-demand (found via sitemap, NOT LOADED by me)
CONTACT: HSR Customer Service 905-528-4200
CURRENCY_EVIDENCE: "Expanding MyRide: Pathway to an Integrated Transit Pilot Project", HSR presentation to ACPD, 2026-05-12
FINDER_CONFIDENCE: high on the report contents; low that anything here is usable by a family today
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Future-dated, so it must be phrased true in both windows: as of 2026-05-12 the City committed to a voluntary, non-mandatory co-mingled option, with a recommendation report to Public Works in July 2026 (not located) and new zones in 2027. The "NO trips will be mandatory" line is the direct answer to the fear a DARTS-dependent family has when they hear "integration". Whether myRide itself belongs in Layer 1 as a transit option is unsettled.
SOURCE_SECTION: 05_news.md § DEPTH — myRide

### 23. Hamilton's citizen advisory committees are being dissolved into Community Liaison Groups — ACPD has NOT been
KIND: intake_routing
CATCHMENT: City of Hamilton
DISABILITY_HOOK: the surviving body is the Accessibility Committee for Persons with Disabilities; the dissolved peers are not disability bodies
AGES: n/a
COST: n/a
ROUTE: public delegation to ACPD remains available
URLS: https://pub-hamilton.escribemeetings.com/ (LOADED-OK)
CONTACT: City Clerk via the meeting portal
CURRENCY_EVIDENCE: transition reports found for the Seniors Advisory Committee (HSC26017), Hamilton Veterans Committee (PED25215), Committee Against Racism, LGBTQ Advisory Committee, and Food Advisory Committee (BOH26011), plus a "Transforming Civic Engagement - Community Liaison Groups" report. ACPD is absent from that list and met 8 times in 2026, most recently 2026-08-11.
FINDER_CONFIDENCE: high on the meeting counts and on ACPD's absence from the transition reports found; medium that ACPD is not slated for a future transition
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: ACPD is the single most productive public venue in Hamilton for disability service facts — most of this file came through it. Worth recording that it survived a restructure that removed several peer committees, and worth re-checking on the next sweep.
SOURCE_SECTION: 05_news.md § GOVERNANCE

### 24. Community Paramedicine Long-Term Care programme — made permanent 2026-04-01
KIND: program
CATCHMENT: City of Hamilton (Hamilton Paramedic Service)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE. The report states no resident-facing eligibility criteria at all; the only population wording is "Hamilton seniors and vulnerable populations", and the programme name scopes it to long-term care.
AGES: not stated; the programme's LTC framing points at 65+
COST: free to clients; 100% Ministry of Health funded, $1,994,350/yr to Hamilton, 12 FTEs (9 Community Paramedics)
ROUTE: not stated in the report
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=499769 (LOADED-OK, 7pp, HSC26057)
CONTACT: Hamilton Paramedic Service; medical direction via HHS Centre for Paramedic Education and Research Outreach
CURRENCY_EVIDENCE: HSC26057 to Emergency and Community Services Committee, 2026-07-09; permanence effective 2026-04-01; province announced $89M ongoing on 2025-08-05
FINDER_CONFIDENCE: high on the funding facts; the in-scope question is unresolved
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Recorded so a later pass does not re-find it, and so the scope question is answered from evidence rather than from the name. Per the brief's test 4 I will not infer a disability hook from a title, and the only stated population is seniors. If a future pass finds under-65 eligibility prose, this flips to NEEDS-VERIFICATION.
SOURCE_SECTION: 05_news.md § GOVERNANCE — Community Paramedicine

### 25. CNIB Hamilton Mobile Hub — funded by the City in 2025, absent from the 2026 register
KIND: correction
CATCHMENT: Hamilton
DISABILITY_HOOK: CNIB serves people who are blind or partially sighted; NO ELIGIBILITY PROSE was loaded for the Mobile Hub specifically
AGES: not published
COST: City award 2025 $7,883 (request $10,000, rating C)
ROUTE: not located
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=451541 (LOADED-OK, 2025 register) · DocumentId=492572 (LOADED-OK, 2026 register — searched for "CNIB" and "National Institute for the Blind", NO MATCH)
CONTACT: not located
CURRENCY_EVIDENCE: 2025 CEF — "CS - G10 · Canadian National Institute for the Blind · CNIB Hamilton Mobile Hub · rating C · 2025 recommended $7,883". No 2026 entry.
FINDER_CONFIDENCE: low that anything changed
ALREADY_CARRIED: CNIB Hamilton is carried (`04_provlocal_extract.md` #36); the Mobile Hub as a distinct programme is not
SUGGESTED_DISPOSITION: PHONE
RATIONALE: ⚠ EXPLICITLY NOT A FINDING. Absence from a grant register means the organisation did not apply, applied under another name, or was not listed — it does NOT mean the programme ended. This is precisely the false-correction shape the Toronto run measured at ~1 in 3. Do NOT record the Mobile Hub as ended on this evidence. One call to CNIB Hamilton settles it.
SOURCE_SECTION: 05_news.md § LEADS I COULD NOT SETTLE

### 26. Discretionary Benefits System Replacement — contract extension on the system behind Special Supports
KIND: correction
CATCHMENT: City of Hamilton
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — administrative plumbing, not a service
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: not fetched — agenda item only
CONTACT: n/a
CURRENCY_EVIDENCE: agenda item "Purchase Order Increase and Service Contract Extension: Discretionary Benefits System Replacement (City Wide)", Emergency and Community Services Committee
FINDER_CONFIDENCE: high that the item exists; the report was NOT read
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Lead only, no claim made. Recorded because a system replacement under `prog_hamilton_special_supports` is a plausible future cause of intake changes, and a later sweep should know the item exists.
SOURCE_SECTION: 05_news.md § DEPTH — Discretionary Benefits System Replacement

### 27. Residential Care Facility Subsidy Program — replacement model APPROVED Dec 2025, current programme runs to at least April 2028
KIND: correction
CATCHMENT: City of Hamilton — "45 Residential Care Facilities, with a total of 803 contracted beds"
DISABILITY_HOOK: quoted — "Current residents include people with mental health and addiction challenges, developmental disabilities, acquired brain injuries, histories of homelessness and senior adults."
AGES: 18+ (per correction C10); the report names both working-age disabled residents and senior adults
COST: City pays the operator "a per diem basis of $65 a day". Resident contributes income and "are able to keep a personal use allowance of $150 per month (to help with items not covered by their stay), and their remaining income is paid to the Owner/Operator". 100% funded by the Provincial Homelessness Prevention Program; allocation $8.7M.
ROUTE: unchanged today — admission to a facility first, operator refers to the subsidy (per correction C10). PLANNED change: intake integrated into Hamilton's Coordinated Access system using VI-SPDAT/SPDAT acuity assessment and By-Name Data. NOT YET IN FORCE.
URLS: https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=477310 (LOADED-OK, HSC25022(a), 8pp) · https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=503340 (LOADED-OK, HSC25022(b), 12pp) · DocumentId=477311 (HSC25022(a) Appendix B — 2024 Coroner's Inquest recommendations) · DocumentId=503341 (HSC25022(b) Appendix A — project schedule)
CONTACT: rcfsubsidy@hamilton.ca (from correction C10, not re-sourced here)
CURRENCY_EVIDENCE: HSC25022(a) to General Issues Committee 2025-12-03 (Council approved December 2025); HSC25022(b) to General Issues Committee 2026-07-29 — three weeks before this sweep
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (`prog_hamilton_rcf_subsidy`)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The highest-value item in this file. Three things our row almost certainly lacks: (1) the $150/month personal use allowance — a resident on ODSP keeps $150 and nothing else, which is the fact that most changes a family's expectations; (2) the programme is 100% PROVINCIALLY funded through the Homelessness Prevention Program, with continued funding explicitly conditional on alignment; (3) a replacement model is APPROVED but does not launch until April 2028, so the current rules stand. Phrase true in both windows: "Council approved a tiered Housing with Related Supports model in December 2025; the current Residential Care Facility Subsidy Program continues until it is replaced, with launch for early-adopter operators targeted for April 2028." Do NOT say the programme has changed. Also sharpens correction C10's facility count to an exact, dated 45 facilities / 803 beds.
SOURCE_SECTION: 05_news.md § LATE ADDITION
