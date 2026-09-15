# Modality 12_pass2_angles — six structurally new ways in (Windsor pass 2)

Primary agent (claude-sonnet-5) worked angle 1 (by-law registers) and angle 2 (procurement /
contract-award / funding-partner enumeration) directly. Two sub-agents (both claude-sonnet-5,
one level deep, no further spawning) worked angle 3+4 (service catalogues + transfer-payment
recipient lists) and angle 5+6 (hospital/college surfaces + French-as-primary-route)
respectively; their raw output is merged in below, each candidate block tagged with which
agent found it. This file is written EARLY and re-saved as sections complete — see the
companion hunt file for full method/limitations.

---

## From the primary agent — angle 2 (procurement / funding-partner enumeration)

### Homelessness and Housing Help Hub (H4)
- **What it is:** A City-run "enriched service centre and inclusive drop-in" for people experiencing homelessness, in the former Windsor Water World building. As of 2024, hours run 8:00 a.m. to midnight, seven days a week including holidays (expanded from a shorter daytime window). Services on-site: hot meals, basic-needs support (food, restrooms, clothing), quiet/safe daytime rest space, health/medical assistance, showers, public computers, recreation programming, and 7-days-a-week healthcare support with allied health professionals from CMHA on-site 4 p.m.–midnight. A partner roster (below) delivers embedded clinical/social services on-site.
- **Who runs it:** City of Windsor, Housing and Children's Services. On-site partners named in the City's own 2024 Annual Report as supporting H4: Housing Information Services, Windsor Essex Community Health Centre, Probation and Parole, John Howard Society, Windsor Family Health Team, Brentwood Recovery Home.
- **Which municipality/municipalities:** Windsor (single site, city-run; per Phase A the City delivers social services for all nine municipalities from its own counters, but this specific physical drop-in is a Windsor-located facility).
- **Catchment:** People experiencing homelessness / housing instability in Windsor-Essex; walk-in, no stated residency screen.
- **Disability hook:** Strong. On-site CMHA (Canadian Mental Health Association) allied-health mental-health support every evening; explicit framing around "people experiencing mental health and/or addiction crises"; the 2024 Annual Report also reports embedded Nurse Practitioner clinical encounters for chronic-wound/limb-health care at H4 (see the Lower Limb Wound Prevention & Treatment Clinic candidate below).
- **Ages:** not age-gated in any source read (adult-framed by context; homelessness service).
- **Cost / value:** free, drop-in.
- **How to apply:** walk in; no application process described. Address: 400 Wyandotte St. E (former Windsor Water World), Windsor. Phone: (519) 253-3806.
- **URLs:** `https://www.citywindsor.ca/residents/housing/housing-with-supports-and-homelessness-prevention/homelessness/housing-hub-h4` — LOADED-OK (curl, 200, 51,761 b). `https://www.citywindsor.ca/newsroom/strengthen-the-core-progress-as-city-homelessness-and-housing-help-hub-expands-services-in-downtown-windsor` — LOADED-OK (curl, 200, 60,878 b). `https://www.citywindsor.ca/newsroom/mayor-drew-dilkens-unveils-vision-for-the-village-at-the-barn-downtown-homelessness-and-housing-help-hub-campus-concept` — LOADED-OK (curl, 200, 79,437 b) — describes a planned PERMANENT replacement facility ("The Village at The Barn," 102 private lockable dwellings in the former Windsor Arena) not yet built; treat current H4 as the operating program and the Village as a future-state lead. 2024 Annual Report PDF: `https://www.citywindsor.ca/documents/residents/housing/housing-with-supports-and-homelessness-prevention/windsor-essex-housing-and-homelessness-plan-and-related-reports/2024-Annual-Report.pdf` — LOADED-OK (curl, 200, 5,734,248 b, pypdf-extracted).
- **Contact:** (519) 253-3806; Kelly Goz, Coordinator Housing Administration and Development, kgoz@citywindsor.ca (facility/planning contact, not client intake).
- **Currency evidence:** 2024 Annual Report (most recent published edition on the City's own Housing and Homelessness Plan reports page as of this session) reports 2024 operating data; the dedicated H4 program page is live, in-nav, describes present-tense operation.
- **Confidence:** high (existence, address, hours, partner roster, and disability-adjacent clinical programming all independently confirmed across three first-party City documents/pages).
- **Modality + provenance:** 12_pass2_angles / angle 2, primary agent — found via a citywindsor.ca sitemap grep for homelessness/grant/investment-adjacent newsroom URLs, confirmed via the dedicated program page and the 2024 Annual Report PDF.
- **Already carried?** `grep -i "housing help hub\|H4 " data/local_resources.csv data/programs.csv notes/w2_pool/windsor/windsor_pool_v2.csv` → no hits as a standalone entity. H4 is mentioned only in passing as one of several intake points inside the existing WEHC-Integrated-Support-Team row (W028)'s "How to apply" text — never itself modelled. New.

### Windsor Team Care Centre — Lower Limb Wound Prevention & Treatment Clinic
- **What it is:** A clinical program under the provincial Lower Limb Preservation Strategy (LLPS), "to reduce avoidable, non-traumatic limb amputations due to vascular disease and diabetes." Offers wound management, individualized treatment plans, patient education, transportation support to/from appointments, and free supplies (diabetic socks, orthopaedic shoes, orthotics, compression socks) to people at high risk of amputation, "particularly those facing barriers related to homelessness, poverty, and chronic illness." Runs a walk-in Nurse Practitioner clinic specifically at H4 (109 walk-in NP encounters reported in 2024) in addition to its home clinic; 252 total NP encounters / 207 unique clients reported in 2024; 85% of referred clients receiving ongoing wound care showed improvement from baseline (PWAT assessment).
- **Who runs it:** Windsor Family Health Team, via its "Windsor Team Care Centre" program.
- **Which municipality/municipalities:** Windsor (home clinic + H4 walk-in hours); catchment beyond Windsor not stated in the source read.
- **Catchment:** People with barriers related to homelessness, poverty and chronic illness at risk of lower-limb amputation from vascular disease/diabetes; the 85%-of-referred-clients figure implies a broader referred population too.
- **Disability hook:** Direct and strong — amputation-risk prevention, mobility preservation, diabetes-related chronic illness.
- **Ages:** not stated.
- **Cost / value:** free.
- **How to apply:** referral (mechanism not detailed in the source read); walk-in NP hours exist at H4.
- **URLs:** 2024 Windsor-Essex Housing and Homelessness Annual Report PDF (as above), the section headed "THE LOWER LIMB PRESERVATION STRATEGY (LLPS)", pypdf-extracted, LOADED-OK. No dedicated Windsor Family Health Team page was opened this session (time cap) — a verifier should look for a first-party site.
- **Contact:** not captured — only reachable in this session via the City's Housing report.
- **Currency evidence:** 2024 Annual Report, most recent edition; reports calendar-2024 operating statistics.
- **Confidence:** medium-high (well evidenced from a first-party City document reporting the partner's own statistics; not independently corroborated on the Windsor Family Health Team's own site).
- **Modality + provenance:** 12_pass2_angles / angle 2, primary agent — found inside the same 2024 Housing and Homelessness Annual Report PDF opened for the H4 partner roster.
- **Already carried?** No hits for "lower limb", "team care centre", "windsor family health team". New.

### Windsor Essex Community Health Centre (weCHC) — merged with sub-agent-1 finding (see below)
See the combined write-up under "Windsor Essex Community Health Centre (weCHC)" in the
sub-agent-1 section — both the primary agent (via the H4 partner roster) and sub-agent 1 (via
its own City sitemap sweep AND independently via Ontario Public Accounts CKAN data)
independently found this organization. Merged facts appear once, below, under sub-agent 1's
entry, with the primary agent's corroboration folded in.

### Brentwood Recovery Home
- **What it is:** A residential addictions-treatment facility ("an integral part of the addictions and mental health continuum") providing "lifelong, compassionate and evidence-informed treatment to people whose primary goal is lifelong recovery from alcohol and drug misuse," plus adult programs, family support, and counselling services.
- **Who runs it:** Brentwood Recovery Home (Windsor non-profit charity).
- **Which municipality/municipalities:** Windsor (facility location); broader intake catchment not confirmed.
- **Catchment:** Adults with substance-use disorder seeking residential recovery treatment; family members via the family-support stream.
- **Disability hook:** Addiction/substance-use disorder and co-occurring mental health, consistent with this project's existing treatment of CMHA and other mental-health/addiction bodies as in-scope.
- **Ages:** adult programs named explicitly.
- **Cost / value:** not captured (intake-referral-form-gated; not opened this session).
- **How to apply:** "Intake Referral Form" on the site (not opened — time cap).
- **URLs:** `https://www.brentwoodrecovery.com/` — LOADED-OK (curl, 200, 177,558 b).
- **Contact:** not captured this session (time cap).
- **Currency evidence:** live, in-nav site with a dated 2026 fundraising event ("Golf Tournament 2026").
- **Confidence:** medium (existence and program shape well evidenced; eligibility/fee/referral mechanics not independently confirmed).
- **Modality + provenance:** 12_pass2_angles / angle 2, primary agent — found as an H4 partner organization named in the City's 2024 Housing and Homelessness Annual Report; confirmed via its own first-party site.
- **Already carried?** No hits. New.

### Pelee Township Municipal Accessibility Plan (by-law) — flagged for completeness, likely scope-out
- **What it is:** The Township's statutory (AODA-driven) Municipal Accessibility Plan, adopted by By-law 1645 and updated/consolidated by By-law 2015-19.
- **Who runs it:** Township of Pelee.
- **Which municipality/municipalities:** Pelee only.
- **Catchment:** Township-wide; a planning/policy document rather than a direct client-facing service.
- **Disability hook:** By definition — but a planning document, not a family-facing program. NOT confirmed to contain a concrete accommodation-request mechanism, because the PDF's text layer did not extract (pypdf returned empty text across all 24 pages — likely a scanned/image PDF, not OCR'd this session).
- **Ages:** n/a. **Cost / value:** n/a. **How to apply:** n/a.
- **URLs:** `https://www.pelee.org/wp-content/uploads/2024/05/By-Law-2015-19-Municipal-Accessibility-Plan.pdf` — LOADED-OK (curl, 200, 556,103 b), text-extraction FAILED (0 chars, image-only PDF).
- **Contact:** not captured.
- **Currency evidence:** by-law register entry dated/modified 2026-08-25.
- **Confidence:** low (existence only; content unread).
- **Modality + provenance:** 12_pass2_angles / angle 1, primary agent — Pelee's full by-laws register page scanned in full (1,051 link/text pairs).
- **Already carried?** No accessibility-plan row exists for any Windsor-area municipality. Likely scope-out (planning document, not a direct service) — recorded for completeness.

---

## From sub-agent 1 (claude-sonnet-5) — angle 3 (service catalogues) + angle 4 (transfer payments)

### Windsor Essex Community Health Centre (weCHC) [merged — found independently by primary agent + sub-agent 1]
- **What it is:** A community health centre (CHC) — multidisciplinary primary care plus a dedicated Mental Health Care team (counselling, education, addiction and other specialty support services). Operates 5 locations: Sandwich (Main Office), Diabetes Wellness/Pickwick (East Windsor), Downtown, Teen Health (all Windsor), and Leamington (33 Princess Street, Unit 450, Leamington, ON N8H 5C5). Also delivers services at community partners' locations across Windsor and Essex County beyond these five sites.
- **Who runs it:** Windsor Essex Community Health Centre, an independent non-profit CHC, majority funded by Ontario Health West.
- **Which municipality/municipalities:** Confirmed sites in Windsor (4) and Leamington (1); broader "surrounding areas" reach via partner-site delivery not independently site-verified.
- **Catchment:** "weCHC serves clients in Windsor, Ontario and the surrounding areas"; eligibility/rostering is per-location — "contact your weCHC location" to confirm eligibility.
- **Disability hook:** Dedicated Mental Health Care program (counselling, addiction, specialty support); Ontario Public Accounts confirms weCHC also carries separate MOH transfer-payment lines for Community Mental Health, Addiction Program, and Child and Youth Mental Health, plus HIV/AIDS/Hepatitis C funding, in both 2023-24 and 2024-25. A Diabetes Wellness site adds a chronic-illness hook (one client testimonial specifically describes living with Type 1 Diabetes). Distinct from CMHA or FSWE (already registered) — this is a primary-care CHC with its own mental-health arm.
- **Ages:** not age-restricted beyond a dedicated "Teen Health" site implying a youth-specific stream; general CHC serves adults and youth.
- **Cost / value:** free — "Ontario Health West largely funds our programs and services allowing us to offer them to our clients at no charge."
- **How to apply:** "Register With Us" / "To find out if you are eligible, contact your weCHC location."
- **URLs:** `https://wechc.org/` — LOADED-OK (curl, 200, 232,712 b); `https://wechc.org/about-us/`. Health Services page (`https://wechc.org/health-services/`) linked but not opened this session (time cap).
- **Contact:** 519-962-2284 (single number, all 5 locations).
- **Currency evidence:** live site, copyright footer "2026." Independently corroborated as an active, multi-program MOH transfer-payment recipient in the Ontario Public Accounts Detailed Schedule of Payments for BOTH 2023-24 and 2024-25 (Community Health Centres funding line $15.48M in 2023-24, plus separate Midwifery, HIV/AIDS/Hep C, Community Mental Health, Addiction Program, and Child and Youth Mental Health line items both years).
- **Confidence:** HIGH.
- **Modality + provenance:** angle 3 (citywindsor.ca sitemap grep did not surface it directly; found by cross-referencing the org name recurring in angle 4's CKAN payments grep) + angle 4 (Ontario Public Accounts CKAN dataset `public-accounts-detailed-schedule-of-payments`, 2023-24 and 2024-25 English CSVs) → live-site direct fetch. Also found independently by the primary agent via the H4 partner roster in the City's own 2024 Housing and Homelessness Annual Report (see above) — three independent routes converge on the same organization.
- **Already carried?** No hits in either CSV or the 145-name register. New.

### Substance Supports in Neighbourhoods Accessed through Police Partnerships (SSNAPP)
- **What it is:** A community-safety-and-wellbeing initiative combining Neighbourhood Safety Plans, a public-education video series (opioid overdose recognition, naloxone administration, Good Samaritan Drug Overdose Act), and community training/engagement events, targeted at mental-health and substance-use crisis response.
- **Who runs it:** Partnership of the City of Windsor (Social Policy & Pathway to Potential), Windsor-Essex County Health Unit (through WECOSS, see below), the Windsor Police Service (WPS), and the Ontario Provincial Police (OPP).
- **Which municipality/municipalities:** Neighbourhood Safety Plans specifically published for Leamington and Essex; the umbrella Windsor Essex Community Safety & Well-Being Plan and the video series are Windsor-Essex-wide.
- **Catchment:** Windsor-Essex-wide initiative with named local plans currently covering Leamington and the Town of Essex.
- **Disability hook:** Direct — mental-health and substance-use crisis recognition/response training for residents (naloxone use, what to do "if someone is experiencing a mental health or substance-use crisis").
- **Ages:** general public, not age-restricted.
- **Cost / value:** free public information/training; Neighbourhood Safety Plans are free downloadable PDFs (English/German/Spanish for Leamington; English for Essex).
- **How to apply:** informational/training resource, not an intake program; plans downloadable from the page.
- **URLs:** `https://www.citywindsor.ca/residents/social-services/social-policy-and-pathway-to-potential/community-safety-and-well-being/ssnapp`; `.../ssnapp/substance-use-and-mental-health-support-and-resources`.
- **Contact:** routed through City of Windsor Social Services (311); no dedicated SSNAPP phone number found.
- **Currency evidence:** live citywindsor.ca page, reachable today with no stale-content banner; footer copyright is template-wide, not page-specific.
- **Confidence:** MEDIUM.
- **Modality + provenance:** angle 3 — City of Windsor sitemap.xml enumeration, keyword grep on "mental-health".
- **Already carried?** No hits. New.

### Windsor-Essex Community Opioid and Substance Strategy (WECOSS) / WEC CONNECT
- **What it is:** WECOSS = a community-based partnership (public health, mental health & addictions, harm reduction, emergency services, social services, Indigenous partners, people with lived/living experience) working to prevent/reduce substance-related harms Windsor-Essex-wide. WEC CONNECT = its own searchable directory/inventory tool of substance-use and mental-health services available to Windsor-Essex County residents (regional/provincial/national), filterable by service type (Hospital and Crisis Supports, Bedded Treatment, Case Management, Psychiatry/Medical Specialist, Individual Counselling/Therapy, etc.) and by "I Need Help Now" / "WE Connect Kids" tracks.
- **Who runs it:** Led by the Windsor-Essex County Health Unit (WECHU).
- **Which municipality/municipalities:** Windsor-Essex-wide.
- **Catchment:** Windsor-Essex County-wide, explicitly.
- **Disability hook:** Direct — substance use disorder and mental health service navigation, incl. crisis and hospital-level psychiatric/addiction supports.
- **Ages:** WEC CONNECT has a separate "WE Connect Kids" track — spans children through adults.
- **Cost / value:** the tool is free to use; underlying services vary (WECOSS "does not endorse or support certain programs or services over others").
- **How to apply:** self-serve filterable directory; also a local 24/7 crisis line: "call the local crisis line at 519-973-4435, call 911, or go to your closest hospital emergency department."
- **URLs:** `https://www.wecoss.ca/`; `https://www.wecoss.ca/wec_connect`.
- **Contact:** local crisis line 519-973-4435 (site-wide banner); run by WECHU.
- **Currency evidence:** live site with a dated alert feed and a "Strategic Focus for 2026–2030" section.
- **Confidence:** MEDIUM-HIGH for WECOSS as an organization; MEDIUM for WEC CONNECT as a "service" (it's a directory/navigation tool, not a direct-service program). Explicitly NOT part of the disallowed 211/eMentalHealth family — a distinct WECHU-run instrument, read as a direct fetch per the brief's exclusion rule, not crawled as a discovery instrument.
- **Modality + provenance:** angle 3 — found via a link on the SSNAPP City of Windsor page, then direct fetch of wecoss.ca and its /wec_connect page.
- **Already carried?** No hits. New.

### Essex County Diversion Program Inc
- **What it is:** Named MCCSS Transfer Payments recipient — "Essex County Diversion Program Inc." Naming convention and funding line match the pattern of mental-health/developmental-disability court diversion programs run elsewhere in Ontario; NOT independently confirmed against the organization's own materials (no live website found).
- **Who runs it:** Essex County Diversion Program Inc (distinct incorporated non-profit).
- **Which municipality/municipalities:** unknown beyond "Essex County" in the name.
- **Catchment:** likely Windsor-Essex-wide or Essex-County-specific (unverified).
- **Disability hook:** plausible (diversion programs of this type typically serve people with mental illness and/or developmental disabilities in contact with the justice system) — NOT independently confirmed, flagged on funding-pattern grounds only.
- **Ages / Cost / How to apply:** unknown.
- **URLs:** none found.
- **Contact:** none found.
- **Currency evidence:** named recipient of MCCSS Transfer Payments in BOTH 2023-24 ($195,166) and 2024-25 ($199,376) — consistent funding, two consecutive fiscal years, suggesting an ongoing program as of the most recently published fiscal year.
- **Confidence:** LOW-MEDIUM.
- **Modality + provenance:** angle 4 — CKAN `public-accounts-detailed-schedule-of-payments`, 2023-24 and 2024-25 English CSVs.
- **Already carried?** No hits. New.

### Mental Health Consumer/Survivor Employment Association of Essex (MHCSEA)
- **What it is:** Named MOH Transfer Payments recipient under "Community Mental Health" — the name strongly suggests a consumer/survivor initiative (CSI), a peer-run mental-health support/employment organization, of the kind typically affiliated with the province-wide PeerWorks (formerly OPDI) network.
- **Who runs it:** unclear — no live website found.
- **Which municipality/municipalities:** unknown; "Essex" in the name suggests Essex County / Windsor-Essex.
- **Catchment:** unverified.
- **Disability hook:** direct if confirmed — peer support/employment support specifically for people with lived experience of mental illness.
- **Ages / Cost / How to apply:** unknown.
- **URLs:** none found.
- **Contact:** none found.
- **Currency evidence:** named MOH "Community Mental Health" transfer-payment recipient in BOTH 2023-24 ($179,300) and 2024-25 ($179,300, unchanged). VERIFIED ABSENCE: fetched PeerWorks (formerly OPDI)'s current member list in full (`https://www.peerworks.org/members/member-list`, ~2,117 lines / ~36,000 chars rendered text) and searched "Windsor"/"Essex" — zero matches as of 2026-09-14. MHCSEA is a currently-funded MOH recipient but is NOT currently listed in the province's main peer-support network directory — a real discrepancy, stated rather than resolved.
- **Confidence:** LOW-MEDIUM.
- **Modality + provenance:** angle 4 — same CKAN dataset/years, cross-checked against PeerWorks/OPDI's own member-list page (a direct fetch, not a search engine).
- **Already carried?** No hits. New.

### Windsor Essex Child/Youth Advocacy Center
- **What it is:** Named Ministry of the Attorney General Transfer Payments recipient — distinct from, and separately funded alongside, "Boost Child & Youth Advocacy Centre" (a Toronto-based CYAC that also receives province-wide/other-region funding in the same fiscal years). Naming pattern matches the Child Advocacy Centre model — trauma-informed, multi-disciplinary support and forensic interviewing for child/youth victims of abuse.
- **Who runs it:** unclear/not independently confirmed — no live website found under domain guesses.
- **Which municipality/municipalities:** "Windsor Essex" in the name; catchment presumed Windsor-Essex-wide.
- **Disability hook:** moderate/plausible — Child Advocacy Centres serve child abuse victims broadly, a population that includes children with disabilities (elevated abuse risk, need for accommodated forensic-interview processes) — inference, not confirmed on the org's own materials.
- **Ages:** children/youth (range unconfirmed).
- **Cost / How to apply:** unknown; presumably referral-based (police, CAS, schools), typical of the CAC model.
- **URLs:** none found.
- **Contact:** none found.
- **Currency evidence:** appears as a named AG transfer-payment recipient in the 2024-25 CSV only ($123,981) — did NOT appear under this exact name in 2023-24 (only "Boost Child & Youth Advocacy Centre" appeared that year). Could mean the Windsor-Essex-specific funding line is new as of FY2024-25, or was folded into the Boost line in 2023-24 — NOT resolved, flagged as an open question.
- **Confidence:** LOW.
- **Modality + provenance:** angle 4 — same CKAN dataset, cross-year comparison.
- **Already carried?** No hits. New.

### Essex County Accessibility Fest-for-All
- **What it is:** An annual, free, public accessibility resource fair/expo — "designed to promote inclusion and accessibility for people of all ages and abilities — through activities, demonstrations, products, services and information," with dozens of accessibility-minded exhibitor booths.
- **Who runs it:** The Essex County Accessibility Advisory Committee (a County of Essex advisory committee).
- **Which municipality/municipalities:** Held in Cottam (Municipality of Lakeshore area) — the 2026 (3rd annual) event was at Gosfield Communications Community Centre, Ridgeview Park, 124 Fox Street, Cottam, ON N0R 1B0.
- **Catchment:** Open to the public, Windsor-Essex-wide draw.
- **Disability hook:** direct — an accessibility/inclusion-themed community event; a Discovery-type venue rather than a direct benefit.
- **Ages:** all ages.
- **Cost / value:** free and open to the public.
- **How to apply:** n/a — drop-in public event.
- **URLs:** `https://www.countyofessex.ca/resident-services/accessibility/fest-for-all/`.
- **Contact:** County of Essex Administration Building, 519-776-6441 ext. 1412.
- **Currency evidence:** live page describes the "third annual" event, "Friday, September 11" 2026 — internally dated and consistent with today's date (2026-09-14), i.e. very recently held.
- **Confidence:** LOW (real and current, but an annual awareness event, not an ongoing service/benefit).
- **Modality + provenance:** angle 3 — County of Essex sitemap-xml enumeration, keyword grep on "accessib".
- **Already carried?** No hits. New.

### Sun Parlor Long-Term Care Home (County of Essex)
- **What it is:** A County of Essex-operated long-term care home.
- **Who runs it:** County of Essex.
- **Which municipality/municipalities:** Leamington.
- **Catchment:** Admissions via the province-wide LTC waitlist/placement system (Ontario Health atHome), not Essex-County-exclusive intake.
- **Disability hook:** indirect — LTC serves people "whose needs can no longer be met at home," which includes some working-age adults with severe disabilities, though the population is overwhelmingly 65+.
- **Ages:** primarily seniors — **sits outside this project's V1 population bounds (Care Receivers ≤ 65; 65+ deferred)**, flagged for completeness rather than as an in-scope recommendation.
- **Cost / value:** standard Ontario LTC co-payment rates (not re-verified).
- **How to apply:** through Ontario Health atHome / the provincial LTC placement process.
- **URLs:** `https://www.countyofessex.ca/resident-services/sun-parlor-long-term-care-home/`; `.../about-our-home/`.
- **Contact:** not captured this pass.
- **Currency evidence:** live page, current County site navigation.
- **Confidence:** LOW (real and current, but likely out of V1 age scope; distinct from the already-registered "County of Essex Residential Services Homes Program," a different, subsidized-retirement-home program described on the same County page).
- **Modality + provenance:** angle 3 — County of Essex sitemap-xml enumeration.
- **Already carried?** No (Residential Services Homes Program IS already registered; Sun Parlor is the distinct County-operated LTC facility).

### Transit Windsor Accessible Service (fixed-route accessibility features)
- **What it is:** Transit Windsor's fixed-route accessible-bus program — policies/equipment for customers using mobility devices on regular (non-Handi-Transit) buses: ramp deployment, kneeling buses, two mobility-device spaces per bus, operator securement assistance, companion/attendant fare rules.
- **Who runs it:** Transit Windsor (City of Windsor).
- **Which municipality/municipalities:** Windsor (Transit Windsor's regular service area).
- **Catchment:** Transit Windsor's fixed-route service area.
- **Disability hook:** direct — mobility-device accessibility on the regular bus network, explicitly positioned as distinct from Handi-Transit ("Fully accessible buses are not intended to replace Handi-Transit service").
- **Ages:** all ages/riders using mobility devices or with difficulty using stairs.
- **Cost / value:** regular Transit Windsor fares apply; companions/attendants also pay fare.
- **How to apply:** n/a — standing service feature.
- **URLs:** `https://www.citywindsor.ca/residents/transit-windsor/about-transit/accessible-service`.
- **Contact:** routed through Transit Windsor / 311.
- **Currency evidence:** live citywindsor.ca page.
- **Confidence:** LOW-MEDIUM (genuinely distinct from Handi-Transit; a standing accessibility feature rather than a discrete benefit — same precedent as the already-registered "City of Windsor Accessible Parking Permit Privileges").
- **Modality + provenance:** angle 3 — City of Windsor sitemap-xml enumeration, keyword grep on "access".
- **Already carried?** No as a distinct entry — Handi-Transit (paratransit) IS already registered; this is the separate fixed-route accessibility service.

---

## Correction to pass-1 candidate W117 — Psychological Services and Research Centre (PSRC)

Sub-agent 2 independently re-found the University of Windsor PSRC while working angle 5 and
initially wrote it up as a new candidate. **As first verifier I caught that this is the SAME
organization already in the register as W117** (sub-agent 2's own grep against
`data/local_resources.csv`/`data/programs.csv` correctly excluded the University of Ottawa's
unrelated equivalent clinic, but did not check it against `windsor_pool_v2.csv` itself, where
W117 already carries this exact org). Not folded in as a new `### ` heading — quoting both
sides here under the pass-1 name instead, per the brief's correction convention.

- **W117 (pass 1) says:** "referral by schools, community agencies, or professionals
  (psychologists, social workers, counsellors, physicians); self-referral not explicitly ruled
  in/out." Cost: "fee-for-service to community members; $10 no-show fee (<24h notice)." Catchment
  drawn from the org's FAQ: "Approximately 70% of PSRC clients are adults and children (ages 6
  and up) from Windsor and Essex county, including refugees and victims of human trafficking."
- **Sub-agent 2 (pass 2, this session) adds/corrects:** "For community members (non-students),
  the PSRC currently offers **psychological assessment services only** — explicitly does NOT
  offer individual psychotherapy to adults from the community (therapy is for enrolled UWindsor
  students only)." And, on the application route: "Referral routes named on-page include family
  doctor, case worker, or a community agency such as Ontario Works or the Learning Disabilities
  Association of Windsor-Essex — **or self-referral directly to the PSRC**" — i.e., sub-agent 2's
  read of the live Community Members/FAQ pages states self-referral IS explicitly permitted,
  resolving W117's "not explicitly ruled in/out" hedge. Also names the current Office Coordinator
  contact (Carolin Lekic, clekic@uwindsor.ca) matching W117's contact field, confirming both
  reads hit the same live page set. Sub-agent 2 did not independently re-confirm the $10 no-show
  fee or the 70%-community-client FAQ statistic (not re-quoted in its read).
- **Net effect for a verifier:** treat W117 as current and corroborated by an independent
  same-session re-fetch; update its "How to apply" field to state self-referral is explicitly
  permitted, and note the psychotherapy-is-student-only exclusion explicitly if not already
  captured elsewhere in the row's full text.

---

## From sub-agent 2 (claude-sonnet-5) — angle 5 (hospital/college surfaces) + angle 6 (French as primary route)

### Regional Children's Centre (RCC) — Walk-in Counselling Clinic
- **What it is:** An accredited children's mental health centre (a distinct HDGH-operated entity, own sub-brand/sub-site) offering a same-day, one-time walk-in counselling session for children/youth, no appointment needed, plus ongoing counselling and therapy (ages 6–12) and a Youth Mobile Clinic embedded in participating high schools (partnership with CMHA and the Windsor-Essex Catholic District School Board — confidential support, health info, parent consultations, walk-in counselling at school).
- **Who runs it:** Hôtel-Dieu Grace Healthcare (HDGH), operating as "Regional Children's Centre" (The George Albert Huot Building).
- **Which municipality/municipalities:** Windsor (site at 3901 Connaught Ave); serves the wider Windsor-Essex catchment.
- **Catchment:** Windsor-Essex (children's mental health centre for "our community"; Youth Mobile Clinic is Windsor-Essex Catholic District School Board schools specifically).
- **Disability hook:** Children's mental health / developmental challenges generally; the walk-in clinic itself is general MH access, but RCC's broader Developmental Services division (next candidate) is explicitly disability-specific.
- **Ages:** Walk-in Counselling Clinic 0–17; Counselling & Therapy Services 6–12.
- **Cost / value:** Not stated as a dollar figure; MOH-funded children's mental health centre pattern (compare JMCC/HDGH programs) — treat as free/no-direct-cost pending explicit confirmation.
- **How to apply:** Walk in during clinic hours, or call 519-257-KIDS (5437). No referral needed for the walk-in clinic.
- **URLs:** `https://rcc.hdgh.org/`; `https://rcc.hdgh.org/counselling-and-therapy`; `https://rcc.hdgh.org/about-us`; entry point `https://hdgh.org/regionalchildrenscentre` (redirects to rcc.hdgh.org).
- **Contact:** 519-257-KIDS (5437); 3901 Connaught Ave, Windsor, ON. Walk-in hours Mon–Thu 8:00a–6:30p (last appt), Fri 8:00a–3:00p (last appt).
- **Currency evidence:** Live fetch 2026-09-14, HTTP 200; page footer "© 2024" (copyright stamp lags content, which reads current).
- **Confidence:** high.
- **Modality + provenance:** angle 5, sub-agent 2 — hdgh.org home-page nav → `/regionalchildrenscentre` redirect chain → rcc.hdgh.org pages read directly.
- **Already carried?** No hits for "Regional Children" in either CSV or the register. JMCC is registered but is a legally distinct organization from HDGH's RCC. New.

### RCC Developmental Services (Coordinated Service Planning / FASD / ASD / Psychological Assessment)
- **What it is:** A cluster of named disability-specific programs under RCC: Coordinated Service Planning (CSP) — a Service Plan Coordinator builds one whole-family plan for kids/youth with complex special needs across providers; FASD Services — information, service-finding help, future planning and peer-family connection for those affected by Fetal Alcohol Spectrum Disorder; Assessment and Consultation — psychological assessments for kids already receiving RCC services; Developmental Services proper — individual/parent-mediated services for kids with a developmental disability plus behavioural/mental-health needs; ASD Services — same model specifically for autism.
- **Who runs it:** Hôtel-Dieu Grace Healthcare, Regional Children's Centre.
- **Which municipality/municipalities:** Windsor-based (3901 Connaught Ave).
- **Catchment:** Delivered across "Bruce-Grey, Chatham-Kent, London-Middlesex, Huron-Perth, Oxford-Elgin, Sarnia-Lambton and Windsor-Essex" — a multi-region MCCSS-funded service, not Windsor-Essex-only. On-page funder disclaimer confirms MCCSS funding.
- **Disability hook:** Explicit and strong — "developmental disabilities, autism, FASD, and other complex needs" is the page's own framing.
- **Ages:** CSP and FASD Services: 0–18, or 19–21 if still in school. Assessment/Consultation and Developmental/ASD Services: 6–17.
- **Cost / value:** Not stated; MCCSS-funded children's service pattern strongly suggests no direct cost, not confirmed on-page.
- **How to apply:** Not detailed beyond general RCC intake — implies referral through RCC's Intake Services / WEConnectKids single point of access, 519-257-KIDS (5437).
- **URLs:** `https://rcc.hdgh.org/developmental-services`.
- **Contact:** 519-257-KIDS (5437); 3901 Connaught Ave, Windsor, ON.
- **Currency evidence:** Live fetch 2026-09-14, HTTP 200.
- **Confidence:** high.
- **Modality + provenance:** angle 5, sub-agent 2 — followed from rcc.hdgh.org/departments.
- **Already carried?** No hits for "Coordinated Service Planning" (8 hits elsewhere in the dataset, none Windsor-Essex-specific) or "Regional Children." New.

### RCC Ontario Autism Program (OAP) Urgent Response Services (URS)
- **What it is:** A short-term, high-priority support stream for OAP-registered families whose autistic child's behaviour poses a risk of harm to themselves, others, or property. Up to 12 weeks of support; a URS Coordinator connects families to professionals and behaviour-management strategies.
- **Who runs it:** Hôtel-Dieu Grace Healthcare, Regional Children's Centre — one of the province's designated OAP URS delivery points.
- **Which municipality/municipalities:** Windsor-based delivery point.
- **Catchment:** Same multi-region catchment as RCC Developmental Services above.
- **Disability hook:** Explicit — autism, OAP registration required, crisis/behavioural-risk focus.
- **Ages:** Not separately stated; implied to track OAP's general child/youth age range.
- **Cost / value:** Provincially funded (OAP), no direct cost implied.
- **How to apply:** Family must already be registered with the Ontario Autism Program; contact via RCC intake, 519-257-KIDS (5437).
- **URLs:** `https://rcc.hdgh.org/developmental-services` (URS described within this same page).
- **Contact:** 519-257-KIDS (5437).
- **Currency evidence:** Live fetch 2026-09-14, HTTP 200.
- **Confidence:** high.
- **Modality + provenance:** angle 5, sub-agent 2 — same page as RCC Developmental Services; called out separately as a named, distinct, province-designed program stream.
- **Already carried?** "JMCC Entry to School (OAP)" is in the register as JMCC's own OAP delivery — this is a structurally different OAP stream (URS, crisis-response) delivered by a different organization (HDGH/RCC, not JMCC). Not a duplicate. New.

### WEConnectKids (single point of access — child & youth mental health/addiction services, Windsor-Essex)
- **What it is:** Centralized intake/navigation connecting children, youth and families to the most appropriate mental-health/addiction service in Windsor-Essex, including a searchable Program Directory filterable by age (0–5, 6–12, 13–17, 18+) and by need (addictions, day treatment, eating disorders, family/caregiver support, assessment, groups, individual counselling, in-home services, parent training, peer support, psychological assessments, respite, service coordination, sexualized behaviours, suicide prevention, etc.). Free. Also signposts SmartStart Hub (developmental concerns) and OneStopTalk.ca (free single-session counselling, ≤17) as onward referral points.
- **Who runs it:** Hôtel-Dieu Grace Healthcare's Regional Children's Centre, as RCC's Intake Services function.
- **Which municipality/municipalities:** Windsor-based hub (3901 Connaught St) serving the county.
- **Catchment:** Windsor-Essex ("we can connect you with resources and support in Windsor-Essex at no cost").
- **Disability hook:** Indirect but structurally important — the front door routing families toward RCC's Developmental Services/ASD/FASD/CSP streams above, and explicitly signposts SmartStart Hub for developmental concerns.
- **Ages:** Directory searchable 0–5/6–12/13–17/18+; self-referral framed "up to age 18."
- **Cost / value:** Free.
- **How to apply:** Call 519-257-5437 (KIDS); self-referral by parents/caregivers or youth, or provider referral.
- **URLs:** `https://www.weconnectkids.org/` (linked from `rcc.hdgh.org/intake-services`).
- **Contact:** 519-257-5437 (KIDS). Hours Mon–Thu 8a–6:30p, Fri 8a–3p.
- **Currency evidence:** Live fetch 2026-09-14, HTTP 200.
- **Confidence:** high.
- **Modality + provenance:** angle 5, sub-agent 2 — external href from rcc.hdgh.org/intake-services, fetched directly.
- **Already carried?** No hits for "WEConnectKids", "SmartStart", "OneStopTalk", "we connect kids." New.

### Mobile Outreach and Support Team (MOST)
- **What it is:** A street-outreach team traveling by accessible van to Downtown and West-End Windsor, delivering basic supplies (food, socks, personal care items, bus vouchers) and connecting people to community services. No appointment necessary; may return as often as needed. Team composition explicitly includes "a driver trained to support those with physical disabilities, a social worker, and an outreach worker." Also responds to 311 calls on homeless encampments.
- **Who runs it:** A four-way partnership — Hôtel-Dieu Grace Healthcare (HDGH), Canadian Mental Health Association – Windsor/Essex County Branch (CMHA WECB), Assisted Living Southwestern Ontario (A.L.S.O.), and Family Services Windsor-Essex (FSWE). Three of the four partner orgs are already independently registered; MOST itself, as the joint program, is not.
- **Which municipality/municipalities:** Windsor (Downtown and West-End specifically named).
- **Catchment:** City of Windsor (downtown/west-end service area, not county-wide as stated on-page).
- **Disability hook:** Explicit — accessible van, driver trained to support people with physical disabilities; serves people with mental health/addiction challenges and people who are street-involved/homeless.
- **Ages:** Not age-restricted.
- **Cost / value:** Free ("Services are free of charge and no appointment is necessary").
- **How to apply:** Walk up to the team when in the service area; no referral, no appointment.
- **URLs:** `https://hdgh.org/MOST`.
- **Contact:** MOST feedback form on-page; no direct phone published (street-outreach team, not office-based).
- **Currency evidence:** Live fetch 2026-09-14, HTTP 200.
- **Confidence:** high.
- **Modality + provenance:** angle 5, sub-agent 2 — hdgh.org/programsservices A–Z href list.
- **Already carried?** No, as a distinct program — its three partner orgs are already registered, but the joint outreach team itself is not. New.

### University of Windsor Psychological Services and Research Centre (PSRC) — DUPLICATE, not folded in as new
See the "Correction to pass-1 candidate W117" section above — sub-agent 2 independently
re-found this exact organization; it is already W117 in the register. Merged as a correction,
not a new row.

### Métis Nation of Ontario — Windsor Office — Community Support Services
- **What it is:** Indigenous (Métis-specific) community support services: (1) general community supports for older adults AND adults with disabilities to help them remain independent at home, plus culturally appropriate services and medical transportation; (2) Friendly Visiting — regular volunteer visits to older adults and **people with disabilities who live alone**, for companionship; (3) Caregiver Support — one-on-one and group support/counselling for caregivers and families.
- **Who runs it:** Métis Nation of Ontario, Windsor Office (Community Support Services Coordinator: Mitchell D'Aloisio).
- **Which municipality/municipalities:** Windsor (Walkerville) office, 600 Tecumseh Rd E, Suite 145.
- **Catchment:** "Windsor-Essex County and Chatham-Kent."
- **Disability hook:** Explicit and direct — "Supports for older adults, and adults with disabilities" and Friendly Visiting named specifically for "older adults and people with disabilities who live alone."
- **Ages:** Not age-restricted beyond the "older adults and adults with disabilities" framing.
- **Cost / value:** "No fee for service — membership not required for any Healing and Wellness Services."
- **How to apply:** "No referral required." Eligibility: self-identify as Métis, not enrolled in any other Indigenous registry, and either historic Métis ancestry or residing in Métis communities.
- **URLs:** `https://eriestclairhealthline.ca/displayService.aspx?id=40868`; org website `www.metisnation.org`.
- **Contact:** 519-948-9908 ext 12; toll-free 1-800-263-4889; fax 519-948-1198; mitchelld@metisnation.org; Mon–Fri 8:30a–4:30p; wheelchair accessible.
- **Currency evidence:** Healthline listing states "This information was last completely updated on January 5, 2026."
- **Confidence:** high.
- **Modality + provenance:** angle 6, sub-agent 2 — found via the healthline's French-filter test on "Caregiver Support Services" for Windsor-Essex (Browser pane, own tab tab-5, ASP.NET postback search not reachable by curl GET); appeared in both the general listing and the French-filtered view.
- **Already carried?** No hits for "Métis"/"Metis Nation" in Windsor/Essex context (the only Métis-related register hit is an unrelated Simcoe/Midland MNO program in `data/programs.csv`). The register's Indigenous-organization names are Caldwell First Nation and CAIFC — neither is Métis Nation of Ontario. New.

### Windsor Regional Hospital HIV Care Program (Tecumseh Byng Program)
- **What it is:** A comprehensive, confidential HIV care clinic: HIV Care Clinic, onsite pharmacy with an HIV-specialist pharmacist, clinical trials, Anonymous HIV Testing Program, and Pre-Exposure Prophylaxis (PrEP) care.
- **Who runs it:** Windsor Regional Hospital.
- **Which municipality/municipalities:** Windsor (10-1275 Walker Road).
- **Catchment:** Not explicitly stated as a geographic boundary; WRH is the region's hospital system, so presumptively Windsor-Essex-wide (inference, not quoted).
- **Disability hook:** Moderate/ambiguous — HIV is treated as an ODSP-qualifying and DTC-relevant chronic condition in some cases, parallel to how this project already carries the Sickle Cell Disease Program (WRH), but the page itself makes no disability framing. Flagged for a deliberate scope judgment, not assumed.
- **Ages:** Not stated (adult program by convention).
- **Cost / value:** Not stated; standard OHIP-covered hospital clinic pattern implied.
- **How to apply:** All services require appointments; phone (519) 254-6115 or email TecumsehByngClinic@wrh.on.ca.
- **URLs:** `https://wrh.on.ca/HIVCareProgram`.
- **Contact:** (519) 254-6115; fax (519) 254-3793; 10-1275 Walker Road, Windsor, ON N8Y 4X9. Clinic hours Mon–Thu 9a–4:30p (closed 12–1p).
- **Currency evidence:** Live fetch 2026-09-14, HTTP 200.
- **Confidence:** medium (genuinely new and well-documented; disability-relevance hook is inferred by analogy rather than stated on-page).
- **Modality + provenance:** angle 5, sub-agent 2 — wrh.on.ca/programsservices A–Z href list.
- **Already carried?** No hits for "HIV" in Windsor context. New.

### HDGH Toldo Outpatient Rehabilitation Centre (Outpatient PT / OT / Speech-Language Pathology)
- **What it is:** Outpatient physiotherapy, occupational therapy, and speech-language pathology for patients with functional/neurological rehabilitation potential whose needs cannot be met by existing community services. Explicit exclusion: not for those already eligible for similar community/auto-insurance/WSIB/government-funded services, or those just maintaining an existing function level.
- **Who runs it:** Hôtel-Dieu Grace Healthcare.
- **Which municipality/municipalities:** Windsor (1453 Prince Rd.).
- **Catchment:** Not explicitly stated as a boundary; regional rehab-centre framing implies Windsor-Essex.
- **Disability hook:** Strong — functional/neurological rehabilitation for people with disabling conditions.
- **Ages:** Not stated.
- **Cost / value:** "Funded by the Ministry of Health. Services are provided without direct costs upon presentation of a valid OHIP card" (a cost applies only if referred onward to the Hand Clinic for splinting).
- **How to apply:** Referral-based; phone 519.257.5207.
- **URLs:** `https://hdgh.org/OutpatientRehab`.
- **Contact:** 519.257.5207; 1453 Prince Rd., Windsor, ON N9C 3Z4; hours Mon–Fri 8:00a–4:00p.
- **Currency evidence:** Live fetch 2026-09-14, HTTP 200.
- **Confidence:** medium.
- **Modality + provenance:** angle 5, sub-agent 2 — hdgh.org/programsservices A–Z href list.
- **Already carried?** No hits for "Toldo Outpatient." (The register's "Toldo" mentions under W100/W101/W118 are coincidental shared-donor-name building references, not this program.) New.

### HDGH Rehabilitation Outreach Team (community stroke rehabilitation)
- **What it is:** Community-based rehabilitation support specifically for stroke survivors and their families, continuing rehabilitation after discharge, tailored to individual goals, for a maximum of 12 weeks.
- **Who runs it:** Hôtel-Dieu Grace Healthcare.
- **Which municipality/municipalities:** Delivered from both the Tayfour Campus (Windsor) and the HDGH Bob Probert Tecumseh Campus (Tecumseh) — reaches at least Windsor and Tecumseh.
- **Catchment:** Not explicitly stated beyond the two campus locations; regional framing implies wider Windsor-Essex reach.
- **Disability hook:** Strong — stroke rehabilitation.
- **Ages:** Not stated.
- **Cost / value:** "Funded by the Ministry of Health. Services are provided without direct costs upon presentation of a valid OHIP card."
- **How to apply:** "Referrals to the Rehab Outreach Program must be made by a physician or nurse practitioner." Not self-referral.
- **URLs:** `https://hdgh.org/rehaboutreach`.
- **Contact:** 519.257.5111 ext. 75116; Dr. Fouad Tayfour Regional Rehabilitation Centre, 1453 Prince Road, Windsor, ON N9C 3Z4; also HDGH Bob Probert Tecumseh Campus, 12420 Lanoue St., Tecumseh, ON N8N 3A5.
- **Currency evidence:** Live fetch 2026-09-14, HTTP 200 (page's `<title>` was empty; content recovered via meta description).
- **Confidence:** medium.
- **Modality + provenance:** angle 5, sub-agent 2 — hdgh.org/programsservices A–Z href list.
- **Already carried?** No hits for "Rehabilitation Outreach." New.

### St. Clair College Dental Clinic
- **What it is:** A teaching dental clinic (Dental Hygiene and Dental Assisting programs) open to the public by appointment, offering hygiene and restorative services at reduced cost under student supervision.
- **Who runs it:** St. Clair College (South Campus, Anthony P. Toldo Centre for Applied Health Sciences).
- **Which municipality/municipalities:** Windsor (South Campus, 2000 Talbot Road West).
- **Catchment:** Not stated as a boundary; open to the general public.
- **Disability hook:** Weak/generic — general-public affordability framing, not disability-specific. Per this project's disability-relevance inclusion rule ("generic low-income = routing knowledge, not rows"), this is a borderline case — flagged for a deliberate judgment call rather than asserted as clearing the bar.
- **Ages:** 18+ generally; 13–17 with parental/guardian consent; children accepted only "with certain age and criteria, call for details."
- **Cost / value:** Reduced-cost (not free) — cash/MasterCard/Visa/debit accepted; a 2021 college news item mentions a past free-service window, not confirmed current.
- **How to apply:** By appointment only; call 519-972-2709 or email dentalclinic@stclaircollege.ca; a "Client Intake Form" is required.
- **URLs:** `https://www.stclaircollege.ca/dental-clinic`.
- **Contact:** 519-972-2709; dentalclinic@stclaircollege.ca; South Campus, 2000 Talbot Road West, Box #34, Windsor, ON N9A 6S4, room F1002.
- **Currency evidence:** Live fetch 2026-09-14, HTTP 200.
- **Confidence:** low (genuinely new and well-documented, but weak/generic disability hook).
- **Modality + provenance:** angle 5, sub-agent 2 — stclaircollege.ca home-page href scan, confirmed via a full 6-page sitemap sweep (~15,000 URLs).
- **Already carried?** No hits (Project SEARCH at St. Clair College is the only existing register entry tied to the college). New.

### HDGH Geriatric Assessment Program (GAP) and Geriatric Mental Health Outreach Team (GMHOT)
- **What it is:** Two related HDGH Specialized Geriatrics programs. GAP: comprehensive geriatric assessment (Tayfour and Tecumseh Campuses). GMHOT: a time-limited outreach team providing comprehensive psychogeriatric assessment, psychoeducation, counselling and psychiatric treatment for older adults living at home, in long-term care, or retirement homes, with significant mental-health issues/behavioural expressions causing functional impairment.
- **Who runs it:** Hôtel-Dieu Grace Healthcare.
- **Which municipality/municipalities:** Windsor (Tayfour Campus) and Tecumseh (Bob Probert Campus) for GAP.
- **Catchment:** Not explicitly stated beyond the two campuses.
- **Disability hook:** Age-based (geriatric) rather than disability-based; functional impairment is a core theme, but the eligibility gate is age/cognitive-decline. **Out-of-scope flag:** this project's memory states V1 serves Care Receivers ≤ 65 (65+ deferred) — GAP/GMHOT's population is squarely 65+/geriatric, so likely out of current V1 population bounds despite being a genuine, disability-adjacent local program.
- **Ages:** Older adults (implied 65+/aging population by program design).
- **Cost / value:** Not stated.
- **How to apply:** GAP: central registration at Tayfour Campus. Referral mechanism not detailed (implied physician/professional referral).
- **URLs:** `https://hdgh.org/geriatricassessmentprogram`; `https://hdgh.org/geriatricmentalhealthoutreach`.
- **Contact:** GAP: 519.257.5111 ext. 75112, fax 519.257.5242, Casgrain Wing 3rd floor, 1453 Prince Road, Windsor, ON N9C 3Z4. Crisis line for families of both programs: 519-973-4435 (MHAUCC), or 1030 Ouellette Ave.
- **Currency evidence:** Live fetch 2026-09-14, HTTP 200.
- **Confidence:** low for V1 (would be medium-high for a future 65+ expansion).
- **Modality + provenance:** angle 5, sub-agent 2 — hdgh.org/programsservices A–Z href list.
- **Already carried?** No hits. New (flagged likely out of V1 age scope).

### HDGH Community Withdrawal Management Services (CWMS)
- **What it is:** Community-based withdrawal support for people 12+ withdrawing from alcohol/other substances at home or in a safe supportive setting, including pre-withdrawal planning, case coordination, and navigation to RAAM clinics or primary care. Delivered by Chemical Dependency Counsellors and Acudetox-certified staff. Distinct from HDGH's inpatient/24-7 Withdrawal Management Services option.
- **Who runs it:** Hôtel-Dieu Grace Healthcare.
- **Which municipality/municipalities:** "Windsor-Essex, including one part-time staff member based in Leamington" — one of the few HDGH programs with an explicit sub-county breakdown.
- **Catchment:** Windsor-Essex (county-wide, with named Leamington presence).
- **Disability hook:** Ambiguous — substance-use disorder is sometimes disability-relevant (some ODSP/DTC-adjacent framings), but the page itself is a standard addictions-service page with no disability framing.
- **Ages:** 12 years of age and older.
- **Cost / value:** Not stated on this page.
- **How to apply:** Individuals are evaluated for best service fit by HDGH staff (intake mechanism not fully detailed).
- **URLs:** `https://hdgh.org/withdrawalmanagement`.
- **Contact:** Not captured (only the first ~2,200 characters of this page's body text were extracted — partial read, time cap).
- **Currency evidence:** Live fetch 2026-09-14, HTTP 200.
- **Confidence:** low.
- **Modality + provenance:** angle 5, sub-agent 2 — hdgh.org/programsservices A–Z href list; partial read only.
- **Already carried?** No hits. New.

### HDGH Positive Parenting Program (Triple P workshops)
- **What it is:** Free virtual Triple P (Positive Parenting Program) seminar series and discussion groups for parents/caregivers of children 0–16, addressing behaviour concerns (disobedience, aggression, anxiety, self-harm, emotional outbursts, etc.), run in cohorts with specific scheduled dates.
- **Who runs it:** Hôtel-Dieu Grace Healthcare (contact: Tammy Drazilov).
- **Which municipality/municipalities:** Virtual/online — not municipality-restricted; registration form accepts any Ontario address.
- **Catchment:** Not geographically restricted per the registration form — likely intended for Windsor-Essex but delivered virtually to anyone who registers.
- **Disability hook:** Weak/generic — behavioural-parenting support, not disability-specific, though children with disabilities/neurodivergence are a plausible subset of the audience.
- **Ages:** Children 0–12 (most groups), 2–12, and 6–16 (Anxious Children series) depending on workshop.
- **Cost / value:** Free (implied — no fee mentioned on the registration form).
- **How to apply:** Online registration form; email Tammy.Drazilov@hdgh.org.
- **URLs:** `https://hdgh.org/positiveparenting`.
- **Contact:** Tammy.Drazilov@hdgh.org.
- **Currency evidence:** Live fetch 2026-09-14, HTTP 200; page lists specific Sept–Nov 2026 session dates.
- **Confidence:** low.
- **Modality + provenance:** angle 5, sub-agent 2 — hdgh.org/programsservices A–Z href list.
- **Already carried?** No hits. New.

## Verified absences (sub-agent 2 — angle 5 + angle 6)

- **St. Clair College — no community-facing speech/hearing or psychology teaching clinic.** Full 6-page sitemap sweep (~15,000 URLs) grepped for clinic/speech/hearing/psycholog/autism/disab/accessib. Only hits: the Dental Clinic (captured above), `/programs/autism-behavioural-science` (an academic credential program, not a service), and `/student-services/accessibility-services*` (enrolled-students-only, out of scope per the brief).
- **University of Windsor — no speech-language-pathology or audiology clinic/program.** Full 2-page sitemap sweep (~5,400 URLs) grepped for speech/audiology/hearing/slp; only unrelated surname matches. Consistent with Ontario SLP programs being concentrated at Western/Toronto/Laurentian/Ottawa, not Windsor.
- **O. Reg. 398/93 (French Language Services Act designation) — full regulation text checked for Windsor-Essex entries** (via r.jina.ai proxy, since ontario.ca/laws requires JS). Grepped ~1,094 lines for all nine municipality names plus HDGH/Providence/Viamonde/Caldwell/Pelee. Results: item 75 (Windsor-Essex Bilingual Legal Clinic, already registered); item 88.1, **Community Support Centre of Essex County** designated specifically for "the North Shore meals on wheels and North Shore friendly visiting programs, switchboard, reception and administration carried out on behalf of the Ministry of Health" — already-registered org, this is a new PER-PROGRAMME depth-fact, not a new row. Item 178's "Hotel Dieu Hospital" reference confirmed as a false positive (the Cornwall hospital, not HDGH Windsor). **No entries found for Windsor Regional Hospital, DSO South West Region, JMCC, or Community Living Windsor/Essex County** as of the live regulation text read 2026-09-14.
- **Csc Providence and Viamonde French-language special-education pages — read directly; depth-confirmation only, no new discrete program.** Both boards' own French special-education pages (individualized plans/PEI, psychology, orthophonie, social work, specialized-education teams) describe standard Ontario school-board special-education categories already implied by the existing "Csc Providence & Viamonde" register entry.
- **CCFWEK (Centre communautaire francophone Windsor-Essex-Kent, ccfwek.org) — enumerated in full, no disability-specific programming.** Newcomer settlement, youth services, socio-cultural activities, employment listings, Franco Lab, community library — a general-purpose francophone settlement/community hub; routing knowledge, not a row, per the disability-relevance inclusion rule.
- **ACFO Windsor-Essex-Chatham-Kent (acfoweck.ca) — enumerated in full, no disability-specific programming.** Cultural festivals, youth space, volunteer circle, newcomer-welcome program. Same conclusion as CCFWEK. Shares an office address/phone with CCFWEK (720 avenue Ouellette, Windsor; 519-948-5545).
- **eriestclairhealthline.ca French-language filter — exists (per-category "View French services" link + per-listing language flag), tested on "Caregiver Support Services" for Windsor-Essex, did not surface anything exclusive to the French view** (identical six-organization result set as the general listing, just language-annotated). The genuinely new find from this exercise (Métis Nation of Ontario) came from reading the ordinary Windsor-Essex result set, not from the French filter narrowing anything. Method note: the site's search/filter is ASP.NET WebForms postback-driven, not reachable by plain curl GET — required the Browser pane (own tab, tabId `tab-5`, passed explicitly on every call).

## Caps and truncations (sub-agent 2, honestly stated)

- HDGH's `withdrawalmanagement` page: only ~2,200 characters of body text extracted (contact details not captured).
- Did not exhaustively fetch every one of HDGH's ~35 or WRH's ~90 A–Z programsservices entries — prioritized names suggesting community-accessible, disability-relevant, non-inpatient-only content; explicitly logged 10 read-but-excluded pages (RENEW, FallPrevention, YourWayForward, MedicalDaycare, IndigenousHealthandWellness, SeniorFriendlyCare, complexmedicalcare, pgsservice [confirmed a false lead — Ontario Centre for Problem Gambling, not Dual Diagnosis despite the slug], mentalhealthandpoliceteams, neuromodulation) so the parent can see what was checked and ruled out versus simply not visited.
- Did not crawl University of Windsor faculty-by-faculty beyond the specific clinic types named in the brief (psychology, speech/hearing) once those were resolved.
- Sub-agent 2's own grep-before-flagging check for PSRC covered `data/local_resources.csv` and `data/programs.csv` but NOT `windsor_pool_v2.csv` — this is why it initially surfaced PSRC as "new" when it was already W117; caught and corrected by the primary agent as first verifier (see the correction section above). Flagging this explicitly as a process note for future passes: **the register CSV itself, not just the two `data/` files, must be grepped before concluding "new."**

## Sub-agent 2 tool-call count

Approximately 45 Bash/curl calls + 7 Browser-pane calls (1 tabs_create + 4 navigate + 2 read,
all on one self-opened tab `tab-5`, tabId passed explicitly every time). **WebSearch calls: 0.**
No further sub-agents spawned (not permitted).

Sub-agent 2's own raw output files (kept for provenance):
`/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/d1561fb5-769a-42df-af39-e6cc319f4b70/scratchpad/w2_12_pass2_angles/sub2_findings.md`
and `sub2_hunt.md`.
