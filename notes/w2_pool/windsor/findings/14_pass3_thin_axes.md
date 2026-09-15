# W2 Windsor — Modality 14 (pass 3 of the sweep): thin axes + 44-org snowball

Lead: claude-sonnet-5. Two sub-agents spawned, both claude-sonnet-5, one level deep (declared in
full in `14_pass3_thin_axes_hunt.md`): **jobA_thin_axes** (job A — the five axes pass 1 called
PARTIAL/search-starved) and **jobB_snowball** (job B — one snowball level on the 44 organisations
pass 2 added, register rows W146–W192). No WebSearch was used anywhere in this modality (budget
exhausted, confirmed by both sub-agents and the lead). Today: 2026-09-14.

The lead independently re-fetched the two single-best-finds below before including them — see the
hunt record's "Lead spot-checks" section — both matched the sub-agents' reported byte counts and
quoted content exactly.

---

# JOB A — five thin axes

## Axis 5 — Abuse prevention (DD/cognitive-disability accommodation & exclusion)

### As Safe As Possible

- **What it is:** A free, two-module (Public + Justice) training program educating people with an
  intellectual disability to recognize and avoid victimization from human trafficking and
  exploitation, and educating police/justice partners on how to support them through the justice
  process.
- **Who runs it:** Community Living Essex County (charity), in partnership with the Ontario
  Provincial Police, Legal Assistance of Windsor, and the Windsor-Essex Children's Aid Society.
  Funded by the Ministry of the Solicitor General's "Safer and Vital Communities Grant"; the three
  program scenarios were funded by Caesars Windsor Cares.
- **Which municipality/municipalities:** Not geographically scoped on the page itself beyond "our
  local Police and Justice communities" — CLE's own general catchment (already carried, W041) is
  Essex County generally, with three offices in Essex, Windsor and Leamington. Treat ASAP's own
  reach as CLE's own catchment, not independently re-stated here — a verifier should confirm
  whether it's Essex-County-only or Windsor-Essex-wide.
- **Catchment:** own words: "The ASAP project focuses on educating people with an intellectual
  disability how to recognize and avoid victimization from crimes of human trafficking and
  exploitation and to increase awareness of our local Police and Justice communities..."
- **Disability hook:** direct and explicit — "people with an intellectual disability." Quote:
  "...how to successfully support them to obtain justice" (re: police/justice partners).
- **Ages:** not stated (adult-framed by content, not age-gated on the page).
- **Cost / value:** free. "Two training modules and resources have been created and are available
  below at no cost."
- **How to apply:** self-serve download (PowerPoint presentation, Facilitator Guide PDF, Accordion
  Card PDF, for both the Public and Justice modules) directly from the page; contact for more info:
  Carmela Battisti, cbattisti@communitylivingessex.org, 519-776-6483 ext 262.
- **URLs:** `https://www.communitylivingessex.org/resources/asap/` — LOADED-OK (curl --compressed,
  Chrome UA, 200, 68,378 b, full text read; independently re-confirmed by the lead, identical byte
  count). French version: `https://www.communitylivingessex.org/asap-fr/` — found in the same
  wp-json page listing, not independently re-fetched.
- **Contact:** Carmela Battisti, cbattisti@communitylivingessex.org, 519-776-6483 ext 262.
- **Currency evidence:** page's own JSON-LD: `datePublished: 2021-02-16`, `dateModified:
  2025-08-28` — actively maintained, within the freshness window.
- **Confidence:** high — first-party page, full text read directly, funder/partner names quoted,
  contact person named, recently modified, independently re-verified by the lead.
- **Modality + provenance:** found via `wp-json/wp/v2/pages?per_page=100` enumeration of
  communitylivingessex.org (defeats the site's JS/page-builder rendering) — pass 1 did not run
  this enumeration for CLE.
- **Already carried?** `grep -i "as safe as possible\|ASAP project" data/local_resources.csv
  data/programs.csv notes/w2_pool/windsor/windsor_pool_v2.csv` → 0 hits. NEW. Not the same as
  CLE's org-level row (W041) — its `/resources/asap/` page was not named anywhere in W041's text.
  **Single best find of job A** — a named, disability-specific abuse-prevention EDUCATION program.

### Windsor Regional Hospital Sexual Assault/Domestic Violence Treatment Centre (SA/DVTC)

- **What it is:** A hospital-based 24/7 program combining a Sexual Assault Program, a SAFEKIDS
  (child forensic/medical) program, and a Domestic Violence Program — medical assessment, forensic
  evidence collection, STI/pregnancy prophylaxis, psychological support and referrals.
- **Who runs it:** Windsor Regional Hospital (hospital, provincial-delivered-locally tier);
  response team attends both the Metropolitan and Ouellette campuses.
- **Which municipality/municipalities:** City of Windsor (physical site: Metropolitan Campus, 4th
  Floor East); own words: "for Windsor and Essex County."
- **Catchment:** own words: "The Sexual Assault/Domestic Violence Treatment Center (SA/DVTC) for
  Windsor and Essex County is located at the Windsor Regional Hospital Metropolitan Campus."
- **Disability hook:** NOT DD-specific — own words: "Our services are available to all victims of
  sexual assault regardless of age or gender." No cognitive/intellectual-disability accommodation
  OR exclusion clause is stated anywhere on the page read — the same ambiguous pattern found at
  the two shelters (see hunt record), now confirmed to extend here too.
- **Ages:** not gated ("regardless of age").
- **Cost / value:** not stated; hospital emergency-department-adjacent program (implicitly
  OHIP-covered, not confirmed explicitly on the page).
- **How to apply:** "easily accessed through the Emergency Departments of Windsor Regional
  Hospital, Metropolitan and Ouellette Campuses"; direct line below.
- **URLs:** `https://wrh.on.ca/` — LOADED-OK (curl, 200, 36,811 b) · `https://wrh.on.ca/SADVTC` —
  LOADED-OK (curl, 200, 53,329 b AND independently via Claude Browser MCP, full text read; exact
  case path required — lowercase guesses 404'd).
- **Contact:** SA/DVTC direct line 519-255-2234; main 519-254-5577 ext. 52234; fax 519-985-2655;
  satc@wrh.on.ca; Metropolitan Campus, 4th Floor, 1995 Lens Avenue, Windsor, ON N8W 1L9.
- **Currency evidence:** live, in-nav hospital page; no explicit dated content on this specific
  page, but the domain's freshness is independently established by other already-carried WRH rows
  fetched in the same session.
- **Confidence:** high on existence/catchment/contact; the disability-accommodation question
  remains explicitly unresolved (see above), consistent with the shelters.
- **Modality + provenance:** found via Claude Browser MCP site search on wrh.on.ca's own home
  page; this page's own "Frequently Used Phone Numbers" list independently names and phone-numbers
  a separate "Sexual Assault Crisis Centre — (519) 253-3100" as a referral partner (see hunt
  record — SACC's own domain is still not located, but this is first-party corroboration of its
  existence from a source other than itself).
- **Already carried?** `grep -i "SADVTC\|Sexual Assault.*Domestic Violence Treatment\|Windsor
  Regional Hospital" data/local_resources.csv data/programs.csv
  notes/w2_pool/windsor/windsor_pool_v2.csv` → 0 hits for this specific program (other WRH rows
  exist — MHAUCC/W065, Sickle Cell/W120, Neonatal/W121, HIV Care/W171 — none is this program). NEW.

## Axis 3 — The agency training/workshop layer (family-facing)

### Family Respite Services Respite Training Portal (Autism Parent's Module)

- **What it is:** A free, self-serve online training module for PARENTS/caregivers (not workers) to
  prepare and train their own respite worker to support a child with Autism Spectrum Disorder — 9
  sections covering the child's profile, interviewing/recruiting, orientation, safety, communication
  training, and troubleshooting the relationship.
- **Who runs it:** Family Respite Services Windsor-Essex (charity; the MCCSS-designated SSAH/ACSD
  fund-management agency for this area — already carried org-level as W040).
- **Which municipality/municipalities:** Windsor-Essex (FRS's own general catchment; not
  re-independently stated on this specific sub-page).
- **Catchment:** not restated on this page; inherits FRS's org-wide Windsor-Essex catchment.
- **Disability hook:** explicit — "Respite Workers, Autism and Your Child: A Parent's Module,"
  entirely built around a child's ASD profile: "Prepare a binder and written profile of how ASD
  affects your child."
- **Ages:** not stated (module is family/parent-facing, not child-age-gated).
- **Cost / value:** "This free online resource was designed to assist you..."
- **How to apply:** self-serve, directly on the page — distinct from the worker-facing "Direct
  Support/Respite Provider" page, which IS the worker-recruitment/credentialing pathway pass 1
  correctly flagged as not family-facing.
- **URLs:** `https://familyrespite.org/respite-workers-autism-and-your-child-parents-module` —
  LOADED-OK (Claude Browser MCP; curl/r.jina.ai were both blocked by this host's CDN bot-check —
  browser rendering cleared it, full text read).
- **Contact:** inherits FRS's org-wide contact (519 972 9688 / info@familyrespite.org).
- **Currency evidence:** page is live and in-nav under the site's "Resources" menu alongside other
  actively-maintained items (Payment Submission Calendar dated through March 2027); not
  independently dated itself.
- **Confidence:** medium-high — first-party, full text read, genuinely resolves pass 1's open
  question about whether the "Respite Training Portal" is worker-credentialing or family-facing
  (it is family-facing: a parent uses it to train their OWN worker).
- **Modality + provenance:** Claude Browser MCP navigation of familyrespite.org's "Resources" menu
  (curl-blocked host); this is the specific sub-page pass 1 flagged as unreached.
- **Already carried?** `grep -i "Respite Training Portal\|Parent's Module\|respite-workers-autism"
  data/local_resources.csv data/programs.csv notes/w2_pool/windsor/windsor_pool_v2.csv` → 0 hits.
  NEW — distinct from W040 (FRS org-level row), which does not mention this specific module.

## Axis 2 — DTC (Disability Tax Credit) / RDSP help

### Windsor Family Credit Union (WFCU) Registered Disability Savings Plan (RDSP)

- **What it is:** A standard RDSP investment product, explicitly tied to Disability Tax Credit
  (DTC) eligibility, offered through the credit union's investment-services partner.
- **Who runs it:** WFCU Credit Union (Windsor's largest credit union; financial institution tier),
  product delivered "through Avanti Investment Services, in partnership with Aviso Financial Inc."
- **Which municipality/municipalities:** Windsor (Corporate Head Office: 3000 Marentette Avenue,
  Windsor, Ontario N8X 4G2); WFCU is a Windsor-based institution, branch-specific catchment not
  independently swept this pass.
- **Catchment:** not geographically scoped on the product page itself; inherits WFCU's own
  Windsor-headquartered footprint.
- **Disability hook:** own words, quoted directly: "An RDSP is a savings plan designed to help
  parents and other caregivers save for the long-term financial security of a person who is
  eligible for the disability tax credit (DTC)."
- **Ages:** contributions "can be made until the end of the year in which the beneficiary turns
  59"; lifetime contribution limit $200,000.
- **Cost / value:** "contributions are not tax deductible... withdrawn [amounts] are not included
  as income to the beneficiary when paid out of an RDSP."
- **How to apply:** "Talk to Us About an RDSP" (in-branch/advisor route, per the page's own CTA).
- **URLs:** `https://mywfcu.ca/personal/investing-and-advice/registered-investments/` — LOADED-OK
  (curl --compressed, 200, 42,599 b, RDSP section quoted verbatim). Note: the credit union's
  primary marketing domain `wfcu.ca` now redirects/banners to `myWFCU.ca`.
- **Contact:** Corporate Head Office, 3000 Marentette Avenue, Windsor, Ontario N8X 4G2;
  1-866-500-9328.
- **Currency evidence:** page is live, in-nav, current dividend rate figures shown alongside —
  reads as actively maintained.
- **Confidence:** high — first-party product page, DTC-eligibility language quoted directly,
  contact/address confirmed.
- **Modality + provenance:** found via WFCU's own WordPress site-search (`?s=RDSP`) after the
  plain-curl homepage and guessed URL paths all 404'd — the actual page lives under
  `/personal/investing-and-advice/registered-investments/`, RDSP as one of several products.
- **Already carried?** `grep -i "WFCU\|Windsor Family Credit Union" data/local_resources.csv
  data/programs.csv notes/w2_pool/windsor/windsor_pool_v2.csv` → hits only for "WFCU Centre" (an
  arena) and "WFCU Community Pool" — not the credit union's own RDSP product. NEW.

---

# JOB B — one snowball level on the 44 pass-2 organisations (W149–W192)

## Regional Children's Centre (RCC)

### RCC Assertive Community Treatment for Children (ACT-C)
- **What it is:** A multidisciplinary in-home/in-community team (Social Workers, Child and Youth
  Workers, a Pediatrician, a Nurse, an Occupational Therapist) for families with serious mental
  health and behaviour challenges, ages 6-12.
- **Who runs it:** Regional Children's Centre (RCC), a program of Hôtel-Dieu Grace Healthcare
  (HDGH) — charity/hospital-affiliated, regionally-delivered.
- **Which municipality/municipalities:** Windsor (RCC's physical site at 3901 Connaught Ave);
  RCC's developmental-services page separately states it serves "Bruce-Grey, Chatham-Kent,
  London-Middlesex, Huron-Perth, Oxford-Elgin, Sarnia-Lambton and Windsor-Essex" for OAP-URS
  specifically — ACT-C's own catchment is not separately stated beyond RCC's general service area.
- **Catchment:** Not separately stated for ACT-C; page is titled "Intensive Treatment Services
  Ages 6-12" under rcc.hdgh.org generally.
- **Disability hook:** "ACT-C is a team that helps families with serious mental health and
  behaviour challenges." — mental-health/behavioural, in-population per the project's
  mental-health-inclusive scope.
- **Ages:** 6-12 years.
- **Cost / value:** Not stated (RCC/HDGH programs are provincially funded, no fee stated).
- **How to apply:** Via RCC intake; general RCC intake phone 519-257-KIDS (5437).
- **URLs:** Parent https://rcc.hdgh.org/ (LOADED-OK, 49,906 b) -> child
  https://rcc.hdgh.org/intensive-treatment-children-6-12-years (LOADED-OK, 51,084 b; found via
  sitemap.xml, not in the main nav pass 2 had already fetched).
- **Contact:** 519-257-KIDS (5437); 3901 Connaught Ave, Windsor, Ontario.
- **Currency evidence:** Sitemap.xml `lastmod` 2026-07-22 for this exact URL (fetched 2026-09-14).
- **Confidence:** high — quoted program description, live URL, verifiable contact, but no
  independent age/catchment source beyond RCC's own site.
- **Modality + provenance:** Snowball — RCC's own sitemap.xml (not linked from the pages pass 2
  already had) surfaced this URL; page content directly enumerates 3 named sub-programs.
- **Already carried?** grep of local_resources.csv/programs.csv/windsor_pool_v2.csv for "ACT-C"
  and "Assertive Community Treatment" (Windsor-specific) → no hit — genuinely new sub-programme.

### RCC In-Home Child and Family Services
- **What it is:** Child and Youth Workers (CYWs) provide in-home therapeutic support — coping
  strategies, behaviour regulation, daily-living skills — for children/youth ages 6-12 and their
  families.
- **Who runs it:** RCC / Hôtel-Dieu Grace Healthcare.
- **Which municipality/municipalities:** Windsor (RCC site); regional delivery per RCC's general
  catchment.
- **Catchment:** Not separately stated on this page.
- **Disability hook:** "help parents and caregivers develop coping strategies, regulate
  challenging behaviours, and build daily living skills to best support their child or youth ...
  support positive mental health" — mental-health/behavioural relevance.
- **Ages:** 6-12.
- **Cost / value:** Not stated.
- **How to apply:** RCC intake, 519-257-KIDS (5437).
- **URLs:** https://rcc.hdgh.org/intensive-treatment-children-6-12-years (LOADED-OK, 51,084 b) —
  same parent page as ACT-C above, distinct named sub-section.
- **Contact:** 519-257-KIDS (5437); 3901 Connaught Ave, Windsor.
- **Currency evidence:** Same sitemap lastmod 2026-07-22.
- **Confidence:** medium — real named sub-program with a clear description, but thin on
  independently-verifiable specifics (no separate URL/contact beyond the shared page).
- **Modality + provenance:** Same RCC sitemap snowball as above.
- **Already carried?** grep for "In-Home Child and Family" → no hit in any of the three files —
  new.

### RCC Day Treatment Services
- **What it is:** RCC's "most intensive program" — a day-treatment school-like setting focused on
  mental health and family support for children/youth with serious emotional or behaviour
  challenges, staffed by Social Workers, Child and Youth Workers, Teachers, a Nurse, a Pediatrician
  and Psychologists; education delivered in partnership with two school boards.
- **Who runs it:** RCC/HDGH, in partnership with Greater Essex County District School Board
  (GECDSB) and Conseil Scolaire Providence (CSCP) for the education component.
- **Which municipality/municipalities:** Windsor (RCC site); GECDSB/CSCP are Windsor-Essex-wide
  boards.
- **Catchment:** Not separately stated beyond RCC's general area; the school-board partners
  (GECDSB, CSCP) are Windsor-Essex county-wide boards, implying county-wide catchment for this
  specific program (inferred from partner identity, not a direct catchment quote).
- **Disability hook:** "helps families with children or youth who have serious emotional or
  behaviour challenges. It is used when other services are not enough."
- **Ages:** 6-12.
- **Cost / value:** Not stated (publicly funded).
- **How to apply:** RCC intake, 519-257-KIDS (5437).
- **URLs:** https://rcc.hdgh.org/intensive-treatment-children-6-12-years (LOADED-OK, 51,084 b).
- **Contact:** 519-257-KIDS (5437); 3901 Connaught Ave, Windsor.
- **Currency evidence:** Sitemap lastmod 2026-07-22.
- **Confidence:** high — quoted description, named school-board partnership adds independent
  verifiability, live URL, phone.
- **Modality + provenance:** RCC sitemap snowball.
- **Already carried?** grep for "Day Treatment" hits similarly-named programs elsewhere in Ontario
  (York, Waterloo, Pathstone) in programs.csv — none are this Windsor RCC program. New for
  Windsor.

### RCC Walk-in Counselling Clinic
- **What it is:** Same-day, one-time counselling session for children/youth with no appointment
  needed.
- **Who runs it:** RCC/HDGH.
- **Which municipality/municipalities:** Windsor (3901 Connaught Ave site).
- **Catchment:** Not separately stated; implied RCC's general Windsor-Essex catchment.
- **Disability hook:** "We're here for children and youth who need someone to talk to right away"
  — general mental-health crisis/support access; ages 0-17.
- **Ages:** 0-17.
- **Cost / value:** Not stated; no fee mentioned (publicly funded hospital program).
- **How to apply:** Walk in, no appointment; hours "Monday to Thursday: 8:00 a.m. -6:30 p.m. (last
  appointment time), Friday: 8:00 a.m. - 3:00 p.m. (last appointment time)."
- **URLs:** https://rcc.hdgh.org/counselling-and-therapy (LOADED-OK, 49,647 b).
- **Contact:** 519-257-KIDS (5437); 3901 Connaught Ave, Windsor.
- **Currency evidence:** Site footer "© 2024"; sitemap lastmod for counselling-and-therapy
  2026-07-23 (fetched 2026-09-14).
- **Confidence:** high — clear hours, live URL, phone; quoted eligibility.
- **Modality + provenance:** RCC sitemap snowball (this page wasn't in the task brief's original
  URL list for RCC).
- **Already carried?** grep for "Walk-in Counselling Clinic" only hits the RCC parent row (W165)
  itself — the program itself is not separately carried. New.

### RCC Counselling Services (Ages 6 to 12)
- **What it is:** Short-term individual, family, or group therapy for children ages 6-12 dealing
  with "stress, anxiety, trauma."
- **Who runs it:** RCC/HDGH.
- **Which municipality/municipalities:** Windsor.
- **Catchment:** Not separately stated.
- **Disability hook:** Mental-health treatment for anxiety/trauma — in-population.
- **Ages:** 6-12.
- **Cost / value:** Not stated.
- **How to apply:** RCC intake, 519-257-KIDS (5437).
- **URLs:** https://rcc.hdgh.org/counselling-and-therapy (LOADED-OK, 49,647 b).
- **Contact:** 519-257-KIDS (5437); 3901 Connaught Ave, Windsor.
- **Currency evidence:** Sitemap lastmod 2026-07-23.
- **Confidence:** medium — thin distinguishing detail vs. the Walk-in Clinic on the same page,
  otherwise same sourcing strength.
- **Modality + provenance:** RCC sitemap snowball.
- **Already carried?** grep clean — new.

### RCC Youth Mobile Clinic (YMC)
- **What it is:** An in-school clinic giving students at participating high schools access to a
  social worker or nurse for confidential support, health information, parent consultations,
  walk-in counselling, and community-resource connections.
- **Who runs it:** Three-way partnership — "The YMC is a partnership between Hôtel-Dieu Grace
  Healthcare (HDGH), the Canadian Mental Health Association, and the Windsor-Essex Catholic
  District School Board."
- **Which municipality/municipalities:** Windsor-Essex Catholic District School Board's territory
  — county-wide school board, so nominally all 9 municipalities to the extent WECDSB has schools
  there, though "participating high schools" implies a subset, not stated by name.
- **Catchment:** "We provide students at participating high schools with convenient access..." —
  "participating" (not all) schools; no list of which schools on this page.
- **Disability hook:** Mental-health support access embedded in school setting — in-population.
- **Ages:** High-school age (implicitly ~14-18).
- **Cost / value:** Not stated; free (school-embedded public health service).
- **How to apply:** Through the school; direct phone given.
- **URLs:** https://rcc.hdgh.org/counselling-and-therapy (LOADED-OK, 49,647 b).
- **Contact:** Phone 519-981-9YMC (9962) — distinct from RCC's main 519-257-KIDS line.
- **Currency evidence:** Sitemap lastmod 2026-07-23 for the hosting page.
- **Confidence:** high — three independently-verifiable named partners (HDGH, CMHA, WECDSB), its
  own dedicated phone number.
- **Modality + provenance:** RCC sitemap snowball.
- **Already carried?** grep for "Youth Mobile Clinic" and "YMC" → no hit — new. Note: CMHA
  Windsor-Essex-County itself may already be a separate row (not checked here).

### RCC Developmental Disability Services (Ages 6-17)
- **What it is:** A sub-program (separate from the already-carried ASD Services line) —
  "services for children, youth, and their families with a developmental disability and
  behavioural or mental health concerns," individual and parent-mediated services.
- **Who runs it:** RCC/HDGH.
- **Which municipality/municipalities:** Windsor (site); regional per RCC's general catchment.
- **Catchment:** RCC's OAP-URS catchment ("Bruce-Grey, Chatham-Kent, London-Middlesex, Huron-Perth,
  Oxford-Elgin, Sarnia-Lambton and Windsor-Essex") is not separately restated for this specific
  line — treat as RCC's general catchment, unconfirmed as identical.
- **Disability hook:** "children, youth, and their families with a developmental disability and
  behavioural or mental health concerns." — direct developmental-disability language, distinct
  from the already-carried ASD-specific line.
- **Ages:** 6-17.
- **Cost / value:** Not stated.
- **How to apply:** RCC intake, 519-257-KIDS (5437).
- **URLs:** https://rcc.hdgh.org/developmental-services (LOADED-OK, 54,010 b).
- **Contact:** 519-257-KIDS (5437); 3901 Connaught Ave, Windsor.
- **Currency evidence:** Sitemap lastmod 2026-07-23.
- **Confidence:** medium — **⚠ verifier flag: this line sits immediately beside "Autism Spectrum
  Disorder (ASD) Services — Ages 6-17" on the same page, with near-identical wording. It may be a
  genuine second sub-programme or a paraphrase/duplicate of the already-carried ASD row. Confirm
  distinctness before folding in — do not assume additive.**
- **Modality + provenance:** Re-read of the already-known developmental-services URL, one level
  more carefully than pass 2's summary.
- **Already carried?** grep clean for this exact heading text; likely OVERLAPS conceptually with
  the already-carried ASD Services row.

## Ontario Health atHome — Erie St. Clair

### Ontario Health atHome School Health Support Services
- **What it is:** In-school medical/rehabilitative support enabling students with complex health
  problems and disabilities to attend school, participate in routines and receive instruction
  (nursing, diet/nutrition counselling, information & referral, service coordination).
- **Who runs it:** Ontario Health atHome (provincial home-and-community-care body), delivered
  regionally — provincial-delivered-locally.
- **Which municipality/municipalities:** Not stated by municipality; delivered through the Erie
  St. Clair regional office structure (site URL is the Erie St. Clair region page, but body text
  is a province-wide template — no Windsor-specific paragraph found).
- **Catchment:** Eligibility requires the student "Is registered as a student at a school as
  defined under the Education Act" within the region; no explicit "Erie St. Clair" sentence in the
  body text itself.
- **Disability hook:** "Access to education for students with complex health problems and
  disabilities. Many students with complex health problems and disabilities would not be able to
  attend school without the necessary support we can offer... A large number of students we serve
  have developmental delays."
- **Ages:** School-age (K-12), differs by public/private/homeschool category.
- **Cost / value:** Not stated (publicly funded).
- **How to apply:** "A referral from the student's school principal or special education
  representative is required."
- **URLs:** Parent https://healthcareathome.ca/region/erie-st-clair/ (redirects to
  ontariohealthathome.ca, LOADED-OK 200, 20,752 b) -> child
  https://ontariohealthathome.ca/community-care/school-supports/school-support-services/
  (LOADED-OK 200, 20,510 b).
- **Contact:** 1-833-515-1234 (main toll-free); no Windsor-specific branch address found (the
  "Find Your Local Office" tool is a postal-code JS lookup, not statically fetchable).
- **Currency evidence:** Page is live and current-structured; no explicit date stamp found.
- **Confidence:** medium — content and disability hook are strong and directly quoted, but this is
  a PROVINCE-WIDE templated page, not Erie-St-Clair-specific in its body text; the Windsor branch
  address/phone could not be statically retrieved.
- **Modality + provenance:** Snowball from the org's own site nav, not from task-brief URLs.
- **Already carried?** grep for "School Health Support Services" and "Ontario Health atHome" → no
  hit — new (parent org is an existing pass-2 row; only the child programme is new here).

### Ontario Health atHome Mental Health and Addictions Nursing (school-based)
- **What it is:** Specialized Registered Nurses working in schools to support students with mental
  health/addictions challenges — assessment, medication management liaison, addictions support,
  crisis-to-school transition support.
- **Who runs it:** Ontario Health atHome, delivered in schools.
- **Which municipality/municipalities:** Not stated by municipality.
- **Catchment:** From the WEConnectKids Program Directory listing of this exact program, quoted
  directly: "Any youth, up to the age of 21, who is enrolled in a school within the Erie St. Clair
  region."
- **Disability hook:** "Mental Health and Addictions Nurses provide early intervention,
  psychoeducational support and therapeutic strategies that address specific mental health and
  addiction needs for children and youth."
- **Ages:** Up to age 21 (per WEConnectKids directory listing), students.
- **Cost / value:** Not stated; publicly funded.
- **How to apply:** "Accessible through self-referral, schools, hospitals, family, caregivers,
  health professionals and community agencies." Referral form:
  https://ocean.cognisantmd.com/intake/IntakePortal.html?eReqRef=a8e90d5b-ca29-4a36-95ff-f3b7215c3e5a
- **URLs:** https://ontariohealthathome.ca/community-care/school-supports/mental-health-addictions-nursing/
  (LOADED-OK 200, 17,975 b) and cross-confirmed via https://www.weconnectkids.org/ProgramDirectory
  (LOADED-OK 200, 111,017 b — independently re-fetched by the lead, identical byte count).
- **Contact:** (833) 515-1234, moreinfo@ontariohealthathome.ca.
- **Currency evidence:** Cross-listed as a live, currently-referrable program in the WEConnectKids
  Program Directory (fetched 2026-09-14).
- **Confidence:** high — two independent sources corroborate identical program facts, and the
  directory supplies the Erie-St-Clair-specific catchment quote the org's own page lacked.
- **Modality + provenance:** Cross-referenced snowball.
- **Already carried?** grep clean for "Mental Health and Addictions Nursing" / "Mental Health and
  Addiction Nurses" — new.

## WEConnectKids

### One Stop Talk (Windsor-Essex / HDGH-RCC delivery)
- **What it is:** "Free, confidential service that lets kids and youth get immediate mental health
  support with a registered therapist/clinician" via phone, video or audio call.
- **Who runs it:** One Stop Talk is a registered charity (Charity Registration No. 87040 9489
  RR0001), chatbot "powered by Think Research Corporation"; delivered regionally through local
  lead agencies — in Windsor-Essex, WEConnectKids/HDGH is the local access point.
- **Which municipality/municipalities:** Province-wide service, with a Windsor-Essex-specific
  access route via WEConnectKids.
- **Catchment:** "Currently, our services are available only to those living in Ontario" —
  province-wide, not Windsor-specific; flagged here only because it is the WEConnectKids-published
  access route for Windsor-Essex youth.
- **Disability hook:** Mental-health crisis/same-day-therapy access for children/youth —
  in-population.
- **Ages:** Under 18.
- **Cost / value:** Free.
- **How to apply:** Call 1-855-416-8255 or use the website chat/video/phone; hours "Monday –
  Friday: 12PM – 8PM EST, Saturday: 12PM – 4PM EST."
- **URLs:** Parent https://www.weconnectkids.org/ (LOADED-OK) -> child https://onestoptalk.ca/
  (LOADED-OK 200, 13,379 b).
- **Contact:** 1-855-416-8255; communications@onestoptalk.ca.
- **Currency evidence:** Site footer "© 2026 One Stop Talk" (fetched 2026-09-14).
- **Confidence:** medium — **this is almost certainly the SAME province-wide One Stop Talk program
  already carried in the register (`loc_one_stop_talk`, currently documented as "Halton delivery:
  ROCK and Woodview"). This is not a new organisation — it is evidence that One Stop Talk also has
  a Windsor-Essex delivery/access route via WEConnectKids/HDGH. Recommend an ENRICHMENT to the
  existing `loc_one_stop_talk` row (add HDGH/RCC as a second regional delivery partner) rather than
  a new row.**
- **Modality + provenance:** WEConnectKids Program Directory snowball.
- **Already carried?** YES, as a different-region variant (`loc_one_stop_talk`). Recommend
  enrichment, not a new row.

### Youth Wellness Hub Windsor Essex
- **What it is:** A "one-stop-shop model of care" for youth offering "a multitude of services all
  under one roof in a youth friendly space," with an Intake Clerk who "will help guide the way to
  the proper services."
- **Who runs it:** Not stated by name on this listing (operates as "Youth Wellness Hub Windsor
  Essex," part of the province-wide Youth Wellness Hubs Ontario network by name convention, not
  independently confirmed here) — charity/community, regionally delivered.
- **Which municipality/municipalities:** Not stated beyond "Windsor Essex" in the name.
- **Catchment:** "The Youth Wellness Hub Windsor-Essex offers free services to youth ages 12 to 25
  without a wait list or referral."
- **Disability hook:** General youth mental-health/wellness access, no explicit disability-specific
  language in this listing — thin hook, flagged as medium/low confidence on in-population match.
- **Ages:** 12 to 25.
- **Cost / value:** Free, "without a wait list or referral."
- **How to apply:** Walk in; phone given.
- **URLs:** https://youthhubyqg.com/ (linked from WEConnectKids directory; NOT independently
  fetched — flagged as a test-2 gap).
- **Contact:** 519-800-8640; info@youthhubyqg.com.
- **Currency evidence:** Live entry in an actively-maintained directory (fetched 2026-09-14);
  own-site not independently verified.
- **Confidence:** low-medium — only source is the WEConnectKids directory entry itself (test 2 not
  fully met); disability hook is thin. Flagging as a lead for the verifier rather than a fully
  cleared candidate.
- **Modality + provenance:** WEConnectKids Program Directory snowball.
- **Already carried?** grep clean for "Youth Wellness Hub" (Windsor-specific) — appears new, but
  confidence is capped by the unverified own-site. **The only genuinely new ORGANISATION this
  snowball surfaced** (everything else below is programme-level depth under the 13 known orgs).

## weCHC (Windsor Essex Community Health Centre)

### weCHC AMANI Mental Health & Substance Use Program
- **What it is:** "Coordinated and collaborative care at the Teen Health site where onsite doctors,
  nurses, dieticians and other compassionate professionals work together to provide holistic
  care." Culturally responsive mental-health and substance-use support specifically for Black
  youth. Formerly "Substance Abuse Program for African Canadian and Caribbean Youth (SAPACCY)."
  Services: Assessment & Treatment Planning, Counseling, Psychotherapy, Group Therapy, Caregivers
  Support Group, Case Management/System Navigation, Mental Health Promotion and Prevention.
- **Who runs it:** weCHC — charity/community health centre.
- **Which municipality/municipalities:** Windsor (Teen Health site) and Essex County — "throughout
  Windsor and Essex County."
- **Catchment:** "for Black youth, ages 12–29, alongside their families and caregivers, throughout
  Windsor and Essex County."
- **Disability hook:** Mental-health and substance-use treatment — in-population.
- **Ages:** 12-29.
- **Cost / value:** Not stated; community health centre model implies no-fee/OHIP-funded.
- **How to apply:** "Call 519-253-8481 or email amani@wechc.org to get started."
- **URLs:** Parent https://wechc.org/ (LOADED-OK) -> child
  https://wechc.org/amani-mental-health-substance-use-program/ (URL given in directory; NOT
  independently fetched, content quoted from WEConnectKids directory entry).
- **Contact:** 519-253-8481; amani@wechc.org.
- **Currency evidence:** Live entry in actively-maintained WEConnectKids directory, fetched
  2026-09-14.
- **Confidence:** medium-high — rich quoted detail, verifiable phone/email, but the program's own
  URL was not independently loaded (test 2 partially unmet).
- **Modality + provenance:** WEConnectKids Program Directory snowball, cross-referenced against
  weCHC's own site structure.
- **Already carried?** grep clean for "AMANI" — new.

### weCHC Black Health Coordinated and Collaborative Care
- **What it is:** "Culturally responsive and affirming counselling, education, caregiver support,
  and community connections for Black families," with age-banded service lines: ages 7-12
  (counselling, early intervention, community connections), ages 12-29 (routes to AMANI), Parents
  & Caregivers (education, parenting support, community connections), Pregnant & Postpartum Women
  (counselling, education, community connections).
- **Who runs it:** weCHC.
- **Which municipality/municipalities:** Windsor / Windsor-Essex (Teen Health site named as
  location for related AMANI program; this listing doesn't restate a separate address).
- **Catchment:** Not separately quoted beyond "for Black families" — implied Windsor-Essex per
  weCHC's general service area.
- **Disability hook:** Mental/emotional health support — in-population, plus "Services For Youth
  ages 7-12: Counselling, Early intervention" is directly relevant to developmental/behavioural
  concern navigation.
- **Ages:** 7-29+ (spans children through parents).
- **Cost / value:** Not stated.
- **How to apply:** Phone/email as below.
- **URLs:** https://wechc.org/blackhealth/ (given in directory; not independently fetched).
- **Contact:** 519-253-8481; blackhealth@wechc.org.
- **Currency evidence:** Live WEConnectKids directory entry, fetched 2026-09-14.
- **Confidence:** medium — same caveat as AMANI (own URL not independently loaded).
- **Modality + provenance:** WEConnectKids directory snowball.
- **Already carried?** grep clean — new.

### weCHC Eating Disorder Counselling Program
- **What it is:** Team-based (medical, allied health, counsellors) eating-disorder treatment using
  CBT-E and Family Based Therapy, "interdisciplinary collaboration with a medical team, advocacy,
  education, body psychoeducation, meal time support."
- **Who runs it:** weCHC, "located at the weCHC- Teen Health location."
- **Which municipality/municipalities:** Windsor (Teen Health site, 1361 Ouellette Avenue, Unit
  101).
- **Catchment:** "Services are available to youth residing in Windsor-Essex and are offered in
  person in Windsor, by phone, or through a secure video platform."
- **Disability hook:** Eating disorder is a recognized mental-health condition — direct clinical
  treatment program; overlaps in population with BANA (below) but is a distinct, separate
  provider.
- **Ages:** 12-24.
- **Cost / value:** Not stated; publicly funded community health centre.
- **How to apply:** "youth must have an eating disorder diagnosed by a medical professional... If
  youth are looking to be assessed, and are unable to access primary care, contact Centralized
  Intake at 1-855-969-5530."
- **URLs:** https://wechc.org (general site; directory does not give a dedicated sub-page URL) ->
  cross-checked against https://wechc.org/health-services/ (LOADED-OK 200, 30,991 b).
- **Contact:** Centralized Intake 1-855-969-5530; Teen Health site 1361 Ouellette Avenue, Unit
  101, Windsor, ON N8X 1J6, P: 519-962-2284.
- **Currency evidence:** Live WEConnectKids directory entry, fetched 2026-09-14; Teen Health
  address/phone independently cross-confirmed on wechc.org's own pages (both fetched 2026-09-14).
- **Confidence:** high — two independent weCHC-controlled sources agree on the Teen Health
  address/phone, plus a distinct centralized-intake number.
- **Modality + provenance:** WEConnectKids directory + weCHC own-site cross-check.
- **Already carried?** grep clean for "Eating Disorder" (Windsor-specific) — new. Worth
  cross-checking against BANA for overlap/complementarity, not duplication (see BANA's WEIOP
  candidate below — same underlying partnership, two entry points).

### weCHC General Counselling Program
- **What it is:** Short-term mental-health counselling for ages 12+ with mild-to-moderate mental
  health issues, "self-esteem, depression, anxiety, relationship stressors, school issues, family
  dynamic stressors, self-injury, identify, coping, phobias, and trauma."
- **Who runs it:** weCHC.
- **Which municipality/municipalities:** Windsor and Leamington locations named.
- **Catchment:** "Services are accessible to individuals who reside in Windsor-Essex... in person
  at either our Windsor or Leamington locations, by phone, or through a secure video platform."
- **Disability hook:** Mental-health counselling — in-population.
- **Ages:** 12+ (Teen Health site specifically serves 12-24).
- **Cost / value:** Not stated; publicly funded.
- **How to apply:** "Contact weCHC at 519-962-2284 and speak with the reception team at our Teen
  Health location to initiate a self-referral."
- **URLs:** https://wechc.org (general).
- **Contact:** 519-962-2284; Teen Health, 1361 Ouellette Avenue, Unit 101, Windsor N8X 1J6.
- **Currency evidence:** Live WEConnectKids directory entry, fetched 2026-09-14; address
  cross-confirmed on weCHC's own site.
- **Confidence:** high.
- **Modality + provenance:** WEConnectKids directory + weCHC own-site cross-check.
- **Already carried?** grep clean — new.

### weCHC Youth Addictions Counselling
- **What it is:** Counselling for ages 12-17 "experiencing addiction, have experienced addiction in
  the past, or who have been impacted by a loved one's addiction" — alcohol, drug, smoking/vaping,
  and behavioural addictions (social media, video gaming).
- **Who runs it:** weCHC, "located at the weCHC- Teen Health location."
- **Which municipality/municipalities:** Windsor (Teen Health site).
- **Catchment:** "Services are available to youth residing in Windsor-Essex and are offered in
  person in Windsor, by phone, or through a secure video platform."
- **Disability hook:** Addictions treatment — in-population (substance use / behavioural health).
- **Ages:** 12-17.
- **Cost / value:** Not stated.
- **How to apply:** "Contact weCHC at 519-962-2284... self-referral to the youth addictions
  counselling program."
- **URLs:** https://wechc.org (general).
- **Contact:** 519-962-2284; Teen Health, 1361 Ouellette Avenue, Unit 101, Windsor N8X 1J6.
- **Currency evidence:** Live WEConnectKids directory entry, fetched 2026-09-14.
- **Confidence:** high.
- **Modality + provenance:** WEConnectKids directory + weCHC own-site cross-check.
- **Already carried?** grep clean — new.

## Pozitive Pathways Community Services

### Pozitive Pathways Support Services (full programme)
- **What it is:** "Structured interventions and guidance geared towards Persons Living with HIV
  (PHAs) and those affected." Activities: Case Management, client accompaniment to medical
  appointments, community partner referrals, medication adherence support, government-forms
  assistance, wellness checks, health/wellness presentations, educational workshops, transportation
  support, complementary therapies, food package drop-off, Ensure (meal replacement) distribution,
  Christmas/Thanksgiving dinners for PHAs in Windsor and Chatham, Goodfellow boxes (Christmas),
  peer-led social events, Camp Wendake, "Opening Doors" (currently postponed), World AIDS Day
  Candlelight Vigil.
- **Who runs it:** Pozitive Pathways Community Services — charity.
- **Which municipality/municipalities:** Windsor (office); catchment extends to Chatham-Kent per
  the dinner-program text.
- **Catchment:** "Our Support Services offers structured interventions and guidance geared towards
  Persons Living with HIV (PHAs) and those affected in Windsor-Essex and Chatham-Kent."
- **Disability hook:** HIV/AIDS status — a recognized chronic-illness population; "Persons Living
  with HIV (PHAs)."
- **Ages:** Not age-gated (adult population implied).
- **Cost / value:** Free (donation/charity-funded); "While we do not provide clinical services..."
- **How to apply:** supportservices@pozitivepathways.com.
- **URLs:** https://www.pozitivepathways.com/support-services/ (LOADED-OK, 26,753 b).
- **Contact:** 511 Pelissier Street, Windsor, ON N9A 4L2; Mon-Fri 9:00am-5:00pm; Phone
  519-973-0222; Fax 519-973-7389.
- **Currency evidence:** Site footer "2026 Pozitive Pathways Community Services" (fetched
  2026-09-14).
- **Confidence:** high — full quoted programme list, live URL, address/phone, clear disability
  hook.
- **Modality + provenance:** Direct re-read of the task-brief URL (org already known, page itself
  was not previously mined to programme depth).
- **Already carried?** parent org W179 already carried, but this level of programme detail is new;
  these are informal in-house activities rather than a separately-brandable "programme" — the
  verifier should judge whether this belongs as an enrichment to W179 rather than a new row.

## Bulimia Anorexia Nervosa Association (BANA)

### Windsor Essex Intensive Outpatient Program (WEIOP) for Eating Disorders
- **What it is:** "Launched May 2022 in partnership with the Bulimia Anorexia Nervosa Association
  (BANA), the Windsor Essex Community Health Centre, Teen Health site (weCHC THC) and Windsor
  Regional Hospital (WRH) — the Windsor-Essex Intensive Outpatient Program (WEIOP) for Eating
  Disorders is a first of its kind for this region and is funded through Ontario Health." Offers
  group and individual sessions plus supervised meal support.
- **Who runs it:** Three-way partnership — BANA (charity) + weCHC Teen Health site (community
  health centre) + Windsor Regional Hospital (hospital), Ontario-Health-funded.
- **Which municipality/municipalities:** Windsor (program site at BANA's 1500 Ouellette Ave
  location); serves "residents of Windsor-Essex."
- **Catchment:** "BANA provides a centralized intake service to residents of Windsor-Essex."
- **Disability hook:** "for individuals aged 16 years and older with complex eating disorders" —
  anorexia nervosa, bulimia nervosa, binge eating disorder, and other specified feeding/eating
  disorders.
- **Ages:** 16+.
- **Cost / value:** "Intake services are provided free of charge to all ages."
- **How to apply:** Via BANA intake, toll-free 1-855-969-5530, or online intake form.
- **URLs:** Parent https://www.bana.ca/ (LOADED-OK, 13,052 b) -> child https://bana.ca/weiop/
  (LOADED-OK, 14,007 b; note: `www.bana.ca/windsor-essex-intensive-outpatient-program/` 404'd —
  correct slug is `bana.ca/weiop/`, non-www).
- **Contact:** 1500 Ouellette Avenue #100, Windsor, ON N8X 1K7; Office Phone 519-969-2112; Intake
  Requests 855-969-5530.
- **Currency evidence:** "Launched May 2022," explicit program-launch date; content is
  operationally current (references ongoing group schedule).
- **Confidence:** high — three independently-verifiable named partner orgs, funder named (Ontario
  Health), explicit launch date, verifiable contact.
- **Modality + provenance:** Snowball from BANA's own site nav.
- **Already carried?** grep clean for "WEIOP" and "Windsor Essex Intensive Outpatient" — genuinely
  new. **Cross-reference: this is the SAME program as the "centralized intake" mentioned in
  weCHC's Eating Disorder Counselling entry above — treat as one program with two entry points,
  not two.**

### BANA Clinical Services (Individual Therapy -- CBT-E/CBT-T)
- **What it is:** Outpatient individual eating-disorder treatment using Cognitive Behavioural
  Therapy Enhanced for Eating Disorders (CBT-E) or an abbreviated CBT-T, "to target disordered
  eating, as well as maladaptive cognitions and behaviours around food, eating, weight and shape."
- **Who runs it:** BANA.
- **Which municipality/municipalities:** Windsor (1500 Ouellette Ave office).
- **Catchment:** Not separately restated on this page; implied Windsor-Essex per BANA's general
  catchment.
- **Disability hook:** "BANA offers outpatient, specialized eating disorder treatment programs for
  adults, age 20 and older."
- **Ages:** 20+ (distinct age band from WEIOP's 16+).
- **Cost / value:** "All of BANA's services and programs are free of charge to Ontario residents
  with a valid OHIP card."
- **How to apply:** "Contact (or have your Primary Care Provider contact) BANA's intake department
  — online intake form, or through our toll free number: 1-855-969-5530." Requires an eating
  disorder diagnosis for treatment (not for referral).
- **URLs:** https://bana.ca/clinical-services/ (LOADED-OK, 19,451 b).
- **Contact:** 1500 Ouellette Avenue #100, Windsor N8X 1K7; 519-969-2112; intake 855-969-5530.
- **Currency evidence:** Page dated "2022-01-24" in its own metadata (content is stable clinical-
  program description, not time-sensitive).
- **Confidence:** high — distinct age band from WEIOP, clearly quoted eligibility and cost.
- **Modality + provenance:** BANA site snowball.
- **Already carried?** grep clean — new. Distinct from WEIOP (different age band, different
  intensity/partnership structure).

### BANA Recovery Support Program
- **What it is:** A self-guided, low-barrier entry point — "immediate access to low barrier,
  eating disorder and disordered eating recovery resource and tools," including a "Level of Care
  Self-Assessment" module, not clinician-monitored.
- **Who runs it:** BANA.
- **Which municipality/municipalities:** Windsor (BANA's office); catchment "Ontario residents"
  per the free-service line.
- **Catchment:** Not separately stated as Windsor-specific; positioned as the front door to all
  BANA services.
- **Disability hook:** Eating disorder / disordered eating recovery.
- **Ages:** "If you are over the age of 16, start by completing the Level of Care
  Self-Assessment" — implies 16+ for self-assessment; younger clients presumably route
  differently (not stated).
- **Cost / value:** Free — "All of BANA's services and programs are free of charge to Ontario
  residents with a valid OHIP card."
- **How to apply:** Sign up online; call 519-969-2112 if there are access issues or no primary
  care provider.
- **URLs:** https://bana.ca/intakeservices/ (LOADED-OK, 12,826 b).
- **Contact:** 519-969-2112; 1500 Ouellette Avenue #100, Windsor N8X 1K7.
- **Currency evidence:** Page dated 2025-07-15 in its own metadata.
- **Confidence:** medium — clearly described but is more of an intake/self-help gateway than a
  discrete clinical program; the verifier should judge whether this merits its own row vs. being
  folded into the general BANA intake process (W180).
- **Modality + provenance:** BANA site snowball.
- **Already carried?** grep clean — new, low-priority.

## Mental Health Connections (MHC)

### MHC Family-to-Family Program
- **What it is:** Family/caregiver support and education program — "Mental Health Connections
  offers one on One Sessions, followed up by a support meeting." Explicitly NAMI-affiliated: "MHC
  has been inducted into the NAMI Family-to-Family Hall of Fame."
- **Who runs it:** Mental Health Connections (MHC), Windsor-Essex charity/psychosocial-
  rehabilitation centre.
- **Which municipality/municipalities:** Windsor (370 Erie Street East office); MHC's general
  catchment is "the Windsor-Essex County area."
- **Catchment:** Not separately restated on this specific page; MHC's about-us page states
  "Mental Health Connections provides integrated psychosocial rehabilitation services (recovery
  strategies) in the Windsor-Essex County area to adults living with mental health issues."
- **Disability hook:** "When a diagnosis of a mental health issue is received by a person, it not
  only affects the individual but family members, caregivers and friends as well... family members
  can learn how to understand the issues they are coping with."
- **Ages:** Adult family members/caregivers of adults with mental health issues.
- **Cost / value:** "There are no costs to clients or family members for services at Mental Health
  Connections."
- **How to apply:** Via MHC, 519-256-4854.
- **URLs:** https://mentalhealthconnections.ca/client-programs/family-initiatives (LOADED-OK,
  9,842 b / 2,088 chars cleaned text).
- **Contact:** 370 Erie Street East, Windsor, Ontario N9A 3X3; Phone (519) 256-4854.
- **Currency evidence:** Site is live and current-structured; no explicit date stamp on this page.
- **Confidence:** high — named external accreditation (NAMI Family-to-Family Hall of Fame) is
  independently verifiable, free-of-charge stated explicitly, address/phone confirmed.
- **Modality + provenance:** MHC site nav snowball (client-programs index page revealed 8
  sub-program URLs not individually named in the task brief beyond Vocational Program).
- **Already carried?** grep for "Family-to-Family" hit a DIFFERENT, unrelated Windsor row (W135,
  "Windsor-Essex Family Network general disability family-to-family peer support") — confirmed
  this MHC-specific, NAMI-branded program is distinct and new.

### MHC Healthy Body Classes
- **What it is:** Fitness/nutrition programming — Nutrition Classes, Equipment Workout (at Windsor
  International Aquatic and Training Centre, 3x/week), In-house Equipment Workout, WII Fitness,
  Chair Exercises (for limited mobility), Aqua Fitness Circuit Training, Aikido Classes,
  Yoga/Meditation Classes, Heart Walks, Zumba.
- **Who runs it:** MHC.
- **Which municipality/municipalities:** Windsor (370 Erie St E, plus off-site at Windsor
  International Aquatic and Training Centre).
- **Catchment:** Same as parent MHC — "Windsor-Essex County area."
- **Disability hook:** "Nutrition/Fitness is an important component to physical and mental
  wellness" for MHC's adult mental-health-issue client population; "Chair Exercises are offered
  for persons with limited mobility" is an explicit accessibility/disability accommodation within
  the program.
- **Ages:** Adults (MHC's general client population).
- **Cost / value:** Free (no cost stated, consistent with MHC's general no-cost policy).
- **How to apply:** Through MHC's regular intake/schedule, 519-256-4854.
- **URLs:** https://mentalhealthconnections.ca/client-programs/healthy-body (LOADED-OK, 10,082 b).
- **Contact:** 370 Erie Street East, Windsor N9A 3X3; (519) 256-4854.
- **Currency evidence:** Live, current site structure.
- **Confidence:** medium-high — rich named activity list with an explicit mobility accommodation,
  but this is general wellness programming rather than a distinctly diagnosable clinical service.
- **Modality + provenance:** MHC site nav snowball.
- **Already carried?** grep clean — new.

## Vision Loss Rehabilitation Canada — Windsor

### Vision Loss Rehabilitation Canada -- Windsor site services (Primary + Specialized Services)
- **What it is:** VLRC's Windsor clinic delivers the organization's standard national service
  tiers: **Primary Services** (short-term, ~3 months/~10 sessions — low vision aids and assistive
  technology selection/training e.g. JAWS screen reader, safe meal prep/appliance use, basic
  indoor travel/fall-prevention skills) followed, if needed, by **Specialized Services**
  (longer-term: Essential Skills for Daily Living, Travel and Mobility Instruction [white cane,
  sighted-guide technique, public transit training], Early Intervention Services [for children
  with low vision/blindness], Assistive Technology Services).
- **Who runs it:** Vision Loss Rehabilitation Canada (VLRC), a national charity (partner-linked to
  CNIB) — provincial/national-delivered-locally.
- **Which municipality/municipalities:** Windsor (633 Ouellette Ave, Suite 307).
- **Catchment:** Page states VLRC serves "clients anywhere in Canada by phone, online, in their
  homes or within community locations," with the Windsor clinic as one of many named Ontario
  locations for in-person appointments; no Windsor-Essex-specific catchment restriction quoted.
- **Disability hook:** Vision loss/blindness; "Specialized Services also addresses the needs of
  children, as well as adults with vision loss and a dual diagnosis such as mental health,
  cognitive disease, acquired brain injury, or chronic disease conditions including diabetes or
  cardiac disease."
- **Ages:** All ages — Early Intervention Services specifically serves children.
- **Cost / value:** Not stated on these specific pages.
- **How to apply:** "Refer a patient" via the site; intake through the Contact Centre routing to
  the Windsor office.
- **URLs:** https://visionlossrehab.ca/en/locations (LOADED-OK, 10,534 b) ->
  https://visionlossrehab.ca/en/primary-services-content (LOADED-OK, 9,508 b) ->
  https://visionlossrehab.ca/en/programs-and-services/specialized-services (LOADED-OK, 11,427 b).
- **Contact:** 633 Ouellette Ave, Suite 307, Windsor, ON N9A 4J4; Telephone 1-844-887-8572; Fax
  519-253-4440; Hours Services by Appointment, Monday to Friday, 8:30-4:30.
- **Currency evidence:** Site footer "Copyright © 2026 Vision Loss Rehabilitation Canada"; charitable
  registration no. 708628896RR0001 given.
- **Confidence:** medium-high — the address/contact is Windsor-specific and verified, but the
  SERVICE CONTENT itself is drawn from VLRC's national program pages, not a Windsor-specific
  service list; no evidence the Windsor site's offering differs from the national catalog.
- **Modality + provenance:** Task-brief URL + one-level-deeper snowball into VLRC's own
  service-tier pages.
- **Already carried?** parent org (W182) already carried; this is new DEPTH on the same org —
  likely best treated as an enrichment to W182 rather than a separate row.

## In Honour of the Ones We Love Inc.

### In Honour Speech Therapy Program
- **What it is:** "Our speech program is designed to help any child who is struggling to
  communicate. Each child works on individual goals, with a speech therapist who develops a
  specific program tailored to their needs... We are committed to continuing our mission to assist
  those who may not qualify for regular speech therapy."
- **Who runs it:** In Honour of the Ones We Love Inc. — charity.
- **Which municipality/municipalities:** Windsor/Windsor-Essex (charity's general catchment; not
  separately restated on this page).
- **Catchment:** Not separately quoted on this page beyond the org's general Windsor-Essex
  framing.
- **Disability hook:** Speech/communication difficulty in children; explicitly positioned as a
  gap-filler "to assist those who may not qualify for regular [publicly-funded] speech therapy" —
  serves children who fall outside standard eligibility.
- **Ages:** Children (not further age-banded on this page).
- **Cost / value:** Not explicitly stated as free, but the org is donation-funded and the framing
  implies no-cost access for families who can't get regular therapy.
- **How to apply:** "Contact Tina at 519-816-2857 or email tina@inhonour.ca."
- **URLs:** https://www.inhonour.ca/programs-53/speech-therapy (LOADED-OK, 4,762 b).
- **Contact:** Tina, 519-816-2857, tina@inhonour.ca.
- **Currency evidence:** Site footer "Copyright © 2026."
- **Confidence:** high — direct named contact, clear quoted eligibility niche.
- **Modality + provenance:** In Honour site nav snowball.
- **Already carried?** grep clean — new.

### In Honour "Kids Beating Cancer" Honourable Ninjas Program
- **What it is:** A martial-arts-style therapeutic skills program, originally for children with
  life-threatening illnesses, now explicitly expanded: "We are now embracing children with special
  needs; mental health; and all level of abilities." Teaches self-esteem, confidence, breathing
  techniques for focus/concentration, teamwork.
- **Who runs it:** In Honour of the Ones We Love Inc., delivered at John McGivney Children's
  Centre (JMCC) — a venue partnership with an already-known major disability-services provider
  (JMCC, W046 in the register).
- **Which municipality/municipalities:** Windsor (JMCC Gymnasium).
- **Catchment:** "KBC (Honourable Ninjas) is community based, community focused available at no
  charge to our children and their supportive siblings in Windsor and Essex County!"
- **Disability hook:** "We are now embracing children with special needs; mental health; and all
  level of abilities" — explicit disability inclusion beyond the original cancer-specific framing.
- **Ages:** "Ages 4-11 years."
- **Cost / value:** "Available at no charge to our families."
- **How to apply:** Contact In Honour or call 519-816-2857; weekly classes "Wednesdays at John
  McGivney Children's Centre — Gymnasium, 3945 Matchette Road, Windsor, Ages 4-11 years:
  5:00-5:45 p.m."
- **URLs:** https://www.inhonour.ca/programs-17/kids-beating-cancer-honourable-ninjas (LOADED-OK,
  6,447 b).
- **Contact:** 519-816-2857; venue 3945 Matchette Road, Windsor (JMCC Gymnasium).
- **Currency evidence:** Page references a specific named recent donation ("$10,000 from Motor
  City Community Credit Union and Concentra for the Kids Beating Cancer Honourable Ninjas
  program") — concrete, checkable operational-currency signal.
- **Confidence:** high — specific weekly schedule, exact venue address, free-of-charge, explicit
  disability-inclusion quote.
- **Modality + provenance:** In Honour site nav snowball.
- **Already carried?** grep clean — new.

### Play McGivney (accessible playground)
- **What it is:** "A fully accessible and inclusive space, where children and youth with special
  needs, their families, their friends and the community can play, learn and adventure together."
  In Honour funded/contributed to its construction; "outdoor play stimulates communication,
  cognition, gross and fine motor skills along with social skills augmenting the benefits realized
  from therapy services."
- **Who runs it:** In Honour of the Ones We Love Inc. (funder/contributor), physically located at
  John McGivney Children's Centre.
- **Which municipality/municipalities:** Windsor (JMCC site, 3945 Matchette Road).
- **Catchment:** Not separately quoted; implied Windsor-Essex via JMCC's general catchment.
- **Disability hook:** "Fully accessible and inclusive space, where children and youth with special
  needs... can play, learn and adventure together."
- **Ages:** "Children and youth."
- **Cost / value:** Not stated (public playground, presumably free access).
- **How to apply:** Not an intake-based program — an accessible physical space/playground.
- **URLs:** https://www.inhonour.ca/programs-19/play-mcgivney (LOADED-OK, 4,615 b).
- **Contact:** In Honour's general contact info; physical location at JMCC (3945 Matchette Road,
  Windsor).
- **Currency evidence:** Listed as a current, named program on the live site (fetched 2026-09-14).
- **Confidence:** medium — this is an accessible physical amenity/capital project rather than an
  ongoing service program; the verifier should judge whether it belongs as a distinct row or as a
  detail under the JMCC (W046) or In Honour (W187) parent rows.
- **Modality + provenance:** In Honour site nav snowball.
- **Already carried?** grep clean — new.

## Bryerswood Youth Camp (Optimist Club)

### Bryerswood Youth Camp -- programme list
- **What it is:** A year-round youth camp on 25 acres in Amherstburg (McGregor). Programs:
  Facility Rentals (overnight/day use, tenting areas, meeting space), Duke of Edinburgh's Award
  Centre (in progress — becoming an official Award Centre; youth 14+ for Bronze, 15+ Silver, 16+
  Gold), Equipment Rental (summer/winter sporting equipment), School Day Away Programs (3-hour,
  customizable, school groups), Day Camps (PD days, 9am-4pm, extra-charge early/late care), Summer
  Camp (6-7 weeks, day-camp format, weekly themes and field trips).
- **Who runs it:** Bryerswood Youth Camp Optimist Club — charity/not-for-profit, formed May 2018.
- **Which municipality/municipalities:** Amherstburg (McGregor) site; explicitly serves "the youth
  of Windsor, Essex County and Chatham Kent."
- **Catchment:** "Bryerswood Youth Camp Optimist Club was formed in May 2018 to purchase 25 acres
  on Texas Road in Amherstburg for a year round camp for the youth of Windsor, Essex County and
  Chatham Kent."
- **Disability hook:** THIN/MIXED — homepage tagline claims "Accessible To All," but the SAME
  homepage is actively fundraising to make the Activity Centre physically accessible: "Please help
  us renovate the Activity Centre so that it can be made accessible. We require insulation, a
  heating system and modifications to the building, both to the interior and the exterior so that
  all can access the building and enjoy the use of it." No disability-specific programming or
  accommodation was found described anywhere on the about-us/programs content — this is a general
  youth camp asserting an accessibility aspiration that its own fundraising appeal admits is not
  yet achieved. **Both quotes must travel together — see Enrichments in the hunt record.**
- **Ages:** 4-18.
- **Cost / value:** Not stated in dollar figures anywhere on the site; only qualitative language
  ("small extra charge" for early drop-off/late pickup, "Costs will vary depending on the program
  and options chosen" for School Day Away Programs).
- **How to apply:** Via Reservations & Registrations (nav item, not independently fetched) or
  direct contact.
- **URLs:** https://bryerswood.com/ (LOADED-OK, 47,510 b) and https://bryerswood.com/about-us/
  (LOADED-OK, 47,392 b).
- **Contact:** 6480 Texas Rd, McGregor, ON N0R 1J0; 519-726-6266; info@bryerswood.com.
- **Currency evidence:** "There will be 7 weeks of Summer Camp in 2026" — forward-dated, currently
  operating.
- **Confidence:** low-medium — genuine programme detail is strong, but the disability hook is
  weak/self-contradicted (see quote above); this reads as a general youth-recreation organisation
  actively working TOWARD accessibility rather than a disability-specific program today.
- **Modality + provenance:** Task-brief URLs, read to full depth.
- **Already carried?** parent org (W188) already carried; this is programme depth, and the
  accessibility caveat is the most important addition.

## Up About Down's four unexplored partners

### IndustryMOVERS (Industry Dance Co.) -- Special Needs Dance Classes
- **What it is:** "An adaptive dance program built on our belief that every dancer deserves equal
  opportunities to learn, grow, and shine... support dancers with a wide range of developmental
  and physical abilities... rhythm exploration, motor-skill development, and therapeutic
  movement."
- **Who runs it:** Industry Dance Co. ("Windsor's Hottest Dance Studio") — private dance
  studio/business, not a charity.
- **Which municipality/municipalities:** Windsor (1250 Tecumseh Rd. East).
- **Catchment:** Not separately quoted; implied Windsor per the studio's own branding and address.
- **Disability hook:** "We proudly support dancers with a wide range of developmental and physical
  abilities."
- **Ages:** Not age-gated on this page.
- **Cost / value:** Not stated on this page — a general "Pricing Packages" page exists in the nav
  but was not independently fetched.
- **How to apply:** "REGISTER NOW" button (online registration system, not itself fetched).
- **URLs:** Parent https://www.industrydanceco.ca/specialneedsdanceclasses (LOADED-OK, 220,887 b)
  -> https://www.industrydanceco.ca/contact (LOADED-OK, 220,418 b).
- **Contact:** 1250 Tecumseh Rd. East, Windsor, ON N8W 1B6, Canada; Phone (519) 551-2355;
  industrydanceco.windsor@gmail.com; inquiries@industrydanceco.ca.
- **Currency evidence:** Site footer "2025 Industry Dance Co." (fetched 2026-09-14, one year
  stale but plausibly just an un-updated copyright line — the studio's general offerings pages are
  live and current-structured).
- **Confidence:** medium-high — genuine disability-specific offering, live URLs, address/phone
  confirmed, but no fee published and this is a private for-profit studio rather than a
  charity/publicly funded service.
- **Modality + provenance:** Task-brief URL, read to full depth + one-hop to contact page.
- **Already carried?** Parent org already carried as W189; this is confirmation/depth of the same
  specific class, not a new sub-programme.

### Sunshine Dance Studios -- programmes and fees
- **What it is:** "An inclusive dance studio inspired by those with intellectual disabilities. We
  create accessible and inclusive opportunities for dancers (or non-dancers) to realize their
  potential through creativity, fitness and dance." Founded by Taya Agius, who has a University of
  Windsor honours degree in Disability Studies and started dancing with "Up About Down Windsor
  Essex Down Syndrome Association" (direct, independently stated link between this org and the Up
  About Down seed org).
- **Who runs it:** Sunshine Dance Studios — small private/sole-proprietor dance-fitness studio.
- **Which municipality/municipalities:** Windsor (Forest Glade neighbourhood, per an embedded
  Google Maps link).
- **Catchment:** Not explicitly quoted as a service-area sentence; located in Windsor per
  address/map link, with virtual (Zoom) classes extending reach beyond the physical location.
- **Disability hook:** "Sunshine Dance Studios is a dance fitness studio inspired to have fun and
  create a community for people with intellectual disabilities and their peers... dedicated to
  providing a fun and safe atmosphere for those with intellectual disabilities."
- **Ages:** Not age-gated on the page.
- **Cost / value:** Full fee schedule published: **Organization Classes** (paid by organizations
  for the dancers) $45.00/hr virtual or in-studio; **Drop-In Classes** (paid by individual, no org
  obligation) $10.00 per individual (1hr class), "the last drop-in class of the month will be open
  to the individual's family members and peers"; **Private Lessons** price TBD individually;
  **Backyard or Party Dance Classes** $60.00/hour (varies by location), two weeks' notice
  required.
- **How to apply:** Email hello@sunshinedancestudios.com or call 519-300-3430.
- **URLs:** http://www.sunshinedancestudios.com/ (LOADED-OK, 6,352 b — single-page site, all
  content confirmed present in one fetch).
- **Contact:** Windsor, Ontario, Canada; 519-300-3430; hello@sunshinedancestudios.com.
- **Currency evidence:** Facebook/Instagram links live; no explicit copyright year found, but
  content (fee schedule, Zoom-based virtual classes) reads as current and operationally specific
  rather than stale/archived.
- **Confidence:** high — explicit fee schedule (a rarity in this snowball), clear disability hook,
  verified contact, and an independently-stated organizational link back to the Up About Down seed
  org.
- **Modality + provenance:** Task-brief URL, single fetch (whole site is one page).
- **Already carried?** grep clean beyond the parent org (W190, already carried) — fee schedule and
  Up About Down linkage are new depth.

### Chasing Hazel Foundation -- programme list
- **What it is:** A Down-syndrome-focused family foundation ("Promote an inclusive community.
  Build relationships. Support individuals with Down syndrome.") running six named programs:
  **Adaptive Athlete with All Level CrossFit** (2x/week, inclusive CrossFit for "people of ALL
  abilities"); **Let's Talk: Classroom Visit** (community/school disability-awareness
  presentations); **In-Person Speech Therapy** (partnership with Evolve Speech Therapy,
  one-to-one, for anyone with Down syndrome ages 2+; 8-week in-person block after a virtual
  screening, following a COVID-era pivot away from group format); **Virtual Friendship Group**
  (Zoom-based social/communication skills group for teens and adults with Down syndrome, waitlist
  expected); **Play Group** ("Off to College" Playgroup, ages 0-12 with Down syndrome plus
  siblings, student-volunteer-supervised); **Behaviour Therapy Services** (partnership with
  Virtual Behaviour Services Inc. — In-Home ABA Consultations, 12 weeks/2hrs-weekly with a
  Behaviour Therapist; and Virtual 1:1 Behaviour Consultations with a Board Certified Behaviour
  Analyst, 6 sessions).
- **Who runs it:** Chasing Hazel Foundation — family-founded charity; partners named: Evolve
  Speech Therapy, Virtual Behaviour Services Inc.
- **Which municipality/municipalities:** NOT STATED anywhere on the org's own site — checked
  homepage, Programs, Contact, and About/Our-Story pages explicitly for "Windsor" and "Essex"
  (grepped across all four fetched pages) and found ZERO mentions. The org's Windsor-Essex
  identity in this register rests entirely on its listing on Up About Down's community-partners
  page (an external source, not independently re-confirmed here), not on Chasing Hazel's own
  content.
- **Catchment:** Not stated — see above. Genuine evidence gap.
- **Disability hook:** "Support individuals with Down syndrome" — explicit and central to every
  program.
- **Ages:** Varies by program: Speech Therapy from age 2+; Play Group 0-12; Friendship Group
  teens/adults; CrossFit and Classroom Visits not age-gated.
- **Cost / value:** Not stated for any program (no fees or free-of-charge language found).
- **How to apply:** Via contact form or Facebook; no phone number anywhere on the site.
- **URLs:** https://chasinghazelfoundation.org/ (LOADED-OK, 28,925 b) ->
  https://chasinghazelfoundation.org/pages/programs (LOADED-OK, 28,745 b) ->
  https://chasinghazelfoundation.org/pages/contact (LOADED-OK, 25,446 b) ->
  https://chasinghazelfoundation.org/pages/about-hazel (LOADED-OK, 26,164 b; the register's prior
  "/pages/about" URL was the wrong slug — correct slug is "/pages/about-hazel", found via nav href
  grep, not "/pages/get-involved" which also 404'd).
- **Contact:** No phone or address found anywhere on the site; only a contact webform and
  social-media links.
- **Currency evidence:** "COVID-19 restrictions" language on the Speech Therapy program is
  somewhat dated in framing, though the underlying program (individual in-person sessions) is
  described as the CURRENT operating mode, not a historical note.
- **Confidence:** medium — rich, specific, independently-verifiable programme content (named
  partner orgs, specific session structures), but FAILS test 3 (documented catchment) and test 5
  (verifiable contact — no phone/address) as independently sourced from Chasing Hazel's own site.
  The verifier should treat the Windsor-Essex catchment as inherited from the parent-org listing
  (Up About Down partner page, already the basis for W191) rather than independently re-confirmed
  here.
- **Modality + provenance:** Task-brief URLs, corrected slugs found via nav-href grep.
- **Already carried?** grep clean for all six program names — new depth under an already-carried
  parent (W191).

### Sharing A Purpose (SAP) -- programme description
- **What it is:** "A support services program charity that was created to provide purpose and
  meaning to persons with exceptionalities (disabilities) as youth and adults... daily,
  curriculum-based workshops that help individuals with exceptionalities (disabilities) develop
  the skills needed to live more independently." Structure: Holistic Assessment (intake), Daily
  Workshops (curriculum-based, mornings Mon-Fri), Recreation (afternoons), Make-It-Happen Benefit
  (a funding-assistance program: "we aim to fulfill justified requests such as, resources,
  supplies, or material items for deserving applicants").
- **Who runs it:** Sharing A Purpose — charity; CEO Gabrielle Saroli.
- **Which municipality/municipalities:** Windsor — address found ONLY in the page's embedded
  schema.org LocalBusiness JSON-LD structured data (not in visible body text): "streetAddress":
  "3050 Jefferson Blvd", with geo-coordinates resolving to Windsor, ON.
- **Catchment:** The org's own "Our Vision" text says "connect individuals with exceptionalities
  across Canada" (national aspiration), but the Make-It-Happen Benefit and daily workshop model
  read as a single physical-site program — likely Windsor-local in actual service delivery despite
  the national-framed vision statement. No explicit "Windsor-Essex" catchment sentence found in
  visible text.
- **Disability hook:** "Support Services and Charity for Individuals with Exceptionalities
  (Disabilities)" — explicit and central.
- **Ages:** "youth and adults."
- **Cost / value:** Not stated as free or fee-based on these pages.
- **How to apply:** Via the Workshop Application page; phone 519-819-8274.
- **URLs:** https://sharingapurpose.com/ (LOADED-OK, 25,382 b) ->
  https://sharingapurpose.com/about-us (LOADED-OK, 20,980 b) ->
  https://sharingapurpose.com/workshop-application (LOADED-OK, 18,455 b; the register's prior note
  that this 404'd did not reproduce this session — loaded fine).
- **Contact:** 519-819-8274; Hours Mon-Fri 9:00am-3:00pm, Sat/Sun closed; emails
  sap.gabrielle@outlook.com (CEO) and sapcharity@outlook.com (donations); address 3050 Jefferson
  Blvd (Windsor) per structured data only.
- **Currency evidence:** Site footer "Copyright © 2026 Sharing A Purpose" (fetched 2026-09-14).
- **Confidence:** medium-high — rich programme description and verified phone/hours, but the
  Windsor address comes from structured metadata rather than visible body text, and no explicit
  Windsor-Essex catchment sentence was found (only the address confirms locality).
- **Modality + provenance:** Task-brief URLs, all three loaded successfully this time.
- **Already carried?** grep clean for programme-level detail (Holistic Assessment, Make-It-Happen
  Benefit) — new depth under an already-carried parent (W192).
