# FINDER 07 — STRUCTURED EXTRACT (Simcoe blind-spot categories)
Source files: `07_blindspots.md` · `07_blindspots_hunt.md` · `07_sub_indigenous.md` · `07_sub_francophone.md`
Judged ALREADY_CARRIED against the Simcoe inventory in the task brief AND against `data/local_resources.csv` /
`data/programs.csv` read directly (method finding 6). No cross-finder dedup attempted.

Records 1–17 are the finder's own axes (c) and (d). Records for axes (a) and (b) are appended from the
sub-agent files when they return.

---

### 1. Children's Therapy Services — Orillia Soldiers' Memorial Hospital (OSMH)
KIND: provider
AXIS: earlyon
CATCHMENT: "Simcoe North"
DISABILITY_HOOK: "Children from birth to school entry or 6 years of age who have functional limitations"
AGES: birth to school entry / 6 years
COST: "Covered by OHIP"
ROUTE: "For all Intakes, contact Children's Treatment Network 1-866-377-0286"; direct line 705-325-2201 ext 6753
URLS: https://www.nsmhealthline.ca/displayService.aspx?id=206467 — LOADED-OK · https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK · https://simcoe.ca/residents/children-services/early-intervention/services/ — LOADED-OK · https://centraleastontario.cioc.ca/record/ORI1502?UseCICVw=331 — LOADED-OK but record access restricted from this area
CONTACT: 705-325-2201 ext 6753 · 170 Colbourne St W, Orillia, ON L3V 2Z3 · Mon–Fri 8am–4pm (nsmhealthline.ca); County also publishes 705-558-2260
CURRENCY_EVIDENCE: nsmhealthline record Last Updated June 2, 2026; independently named on the County of Simcoe's current Early Intervention contacts page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Simcoe has TWO children's therapy hospital services and we carry only RVH (Barrie). An Orillia or Midland family routed to the Barrie row is sent to the wrong hospital. Two independent sources agree on service, eligibility, phone and intake route, and one is dated this year.
SOURCE_SECTION: 07_blindspots.md — (c) item 1

### 2. Simcoe County Resource Consultation Services (SCRCS) — CLH Developmental Support Services
KIND: program
AXIS: earlyon
CATCHMENT: Simcoe County; offices in Midland, Alliston, Barrie, Bradford, Collingwood and Orillia; also supports "Indigenous/Métis childcare centres off-reserve and Francophone programs"
DISABILITY_HOOK: "child developmental specialists who work alongside educators to support the inclusion of children with special needs in licensed child care settings"
AGES: children in Early Learning and Childcare Programs, Home Childcare, Before and After School Programs, camps, and approved children's recreation programs
COST: no fee published to families
ROUTE: service request form at clhmidlandonca.formstack.com, or phone/email SCRCS
URLS: https://www.clhmidland.on.ca/lcc/ — LOADED-OK · https://www.scrcs.ca/ — CONNECTION REFUSED (ECONNREFUSED 64.98.135.79:443)
CONTACT: 705-302-0078 · 1-888-399-8394 · info@scrcs.ca · 230 Aberdeen Blvd, Unit 9, Midland, ON L4R 5N4 — from https://www.clhmidland.on.ca/lcc/
CURRENCY_EVIDENCE: live Formstack intake linked from the page; six named current offices; the same 1-888-399-8394 is published as the County's Resource Consultation contact on simcoe.ca
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (CLH DSS is carried as `loc_clh_dss`; this SERVICE, its separate intake, phone and six offices are not)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills the `smartstart_or_child_access` / special-needs-resourcing layer for Simcoe with quoted eligibility prose and a verified intake. The scrcs.ca refusal is a dead brand domain, not a closed program — the service is live on the CLH domain.
SOURCE_SECTION: 07_blindspots.md — (c) item 2

### 3. Quality Inclusive Support Services (QISS) — CLH Developmental Support Services
KIND: program
AXIS: earlyon
CATCHMENT: Simcoe County licensed child care and accredited camp/recreation programs
DISABILITY_HOOK: "funding to enhance their inclusive practices" through supplemental staffing for eligible licensed childcare and accredited camp/recreation programs — PROGRAM-SIDE prose only; no family-facing eligibility published
AGES: child care / camp / recreation age band
COST: funding to the PROGRAM, not the family
ROUTE: the program applies, not the family
URLS: https://www.clhmidland.on.ca/lcc/ — LOADED-OK
CONTACT: 705-302-0078 / 1-888-399-8394 · info@scrcs.ca
CURRENCY_EVIDENCE: current CLH child care page; named on simcoe.ca/childcare/ as Inclusion Support Funding
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Real and current, but the settling fact is the published family-facing eligibility. Without it this is routing knowledge ("ask your child care centre to apply"), not a family-facing row.
SOURCE_SECTION: 07_blindspots.md — (c) item 3

### 4. EarlyON Simcoe North
KIND: provider
AXIS: earlyon
CATCHMENT: "Northern area of Simcoe County" (Midland and Orillia sites)
DISABILITY_HOOK: the drop-in itself has none; the in-scope streams are developmental screening, Indigenous EarlyON programming "through partner Empower Simcoe", and Francophone services "through partner La Clé"
AGES: "Parents and caregivers with children prenatal to 6 years of age"
COST: "There is no cost to attend any of our programs or activities."
ROUTE: drop in; pre-registration site for specialist visits
URLS: https://www.earlyonsimcoenorth.ca/ — LOADED-OK (HubSpot-hosted; /wp-json/ returns site shell, NOT WordPress) · https://simcoe.ca/childcare/ — LOADED-OK
CONTACT: Midland (705) 526-2456 · Orillia (705) 325-1299 — from its own site; no street addresses published
CURRENCY_EVIDENCE: named as a current EarlyON operator on the County's live childcare landing page; live pre-registration system
FINDER_CONFIDENCE: high on existence, catchment, ages, cost and the three streams; low on legal identity and addresses
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The third of Simcoe's three EarlyON operators and the only one not carried — the other two (Empower Simcoe, E3) are held as orgs. Settling facts: legal name / charitable number and the two site addresses. Its Indigenous and Francophone streams make it a bridge row for axes (a) and (b).
SOURCE_SECTION: 07_blindspots.md — (c) item 4

### 5. Centre for Behaviour Health Sciences, Mackenzie Health — Simcoe behaviour management
KIND: provider
AXIS: earlyon
CATCHMENT: named by the County of Simcoe as its Behaviour Management referral for Simcoe children; the published number is a 705 (Simcoe) line, not a York line
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: not stated on the County page
COST: not stated
ROUTE: 705-728-9143
URLS: https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK · Mackenzie Health CBHS own page — NOT LOADED
CONTACT: 705-728-9143 (County of Simcoe Early Intervention contacts page)
CURRENCY_EVIDENCE: page live in simcoe.ca's current page-sitemap (lastmod 2026-08-19)
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A body based outside Simcoe whose catchment the CMSM says includes Simcoe — in scope per the shared brief. The settling fact is the agency's own eligibility prose, which I did not load.
SOURCE_SECTION: 07_blindspots.md — (c) item 6 (delivery map)

### 6. Caregiver Rest & Renewal Program — County of Simcoe long-term care homes
KIND: program
AXIS: earlyon
CATCHMENT: four County homes — Simcoe Manor (Beeton), Georgian Manor (Penetanguishene), Sunset Manor (Collingwood), Trillium Manor (Orillia)
DISABILITY_HOOK: "The person in your care must require 24-hour on-site care, assistance with daily living, and monitoring to ensure their safety and well-being."
AGES: not published; LTC short-stay skews 65+ (V1 scope flag) but the prose is functional, not age-based
COST: "The current daily fee is $44.38"; minimum 2 days (7 at Simcoe Manor); up to 60 days per stay, max 90 days annually
ROUTE: via Ontario Health atHome — Central or North Simcoe Muskoka Short-Stay Placement Coordinator
URLS: https://simcoe.ca/respite/ — LOADED-OK · https://ontariohealthathome.ca/region/north-simcoe-muskoka/ — linked, not loaded · https://ontariohealthathome.ca/region/central/ — linked, not loaded
CONTACT: (705) 735-6901 / 1-800-263-3199 — from https://simcoe.ca/respite/
CURRENCY_EVIDENCE: a current dated fee figure ($44.38/day) — a live fee schedule, the strongest of the six currency tests
FINDER_CONFIDENCE: high on facts; medium on in-scope-ness
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Facts are solid and the fee is current, but the age skew sits against the V1 0–65 bound and the orchestrator should decide. COORDINATION: lives on simcoe.ca and the CMSM finder may also return it — dedupe.
SOURCE_SECTION: 07_blindspots.md — (c) item 7

### 7. respiteservices.com / supportyourway.ca — CLOSED 1 April 2025
KIND: absence
AXIS: fee-for-service
CATCHMENT: was province-wide with per-community host agencies; Simcoe's hosts were Empower Simcoe and Catulpa
DISABILITY_HOOK: n/a (absence)
AGES: —
COST: —
ROUTE: gone. The source directs families to "contact your local host agency" — for Simcoe: Empower Simcoe Family Relief (familyreliefadmin@empowersimcoe.ca) and Catulpa (catulparespite@catulpa.on.ca)
URLS: https://respiteservices.com/index.html — LOADED-OK (HTTP 200, carries the notice) · http://www.supportyourway.ca/Simcoe/respiteservices — 302 REDIRECT to respiteservices.com · https://www.supportyourway.ca/Simcoe/respiteservices — TLS FAILURE on WebFetch, r.jina.ai, curl --tlsv1.2 AND a real Chrome browser
CONTACT: familyreliefadmin@empowersimcoe.ca · catulparespite@catulpa.on.ca
CURRENCY_EVIDENCE: the notice is itself dated — "effective April 1, 2025, this site no longer operational"; host list described as "host sites that have been involved this past year"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Answers the brief's direct question about the live Simcoe respite-matching service — there is none, and the shutdown is stated and dated by the source itself, not inferred from a failed fetch. Confirms and dates the orchestrator's standing fact that Empower Simcoe + Catulpa are the Simcoe hosts.
SOURCE_SECTION: 07_blindspots.md — (d) item 8

### 8. Empower Simcoe — Family Relief Program (respite funding, Residential Respite, Respitality)
KIND: program
AXIS: fee-for-service
CATCHMENT: "The area bounded by Elmvale with Horseshoe Valley Road to the north, 9th line of Oro to the east, Simcoe County boundary to the south, Highway 27 up to Thornton and Base Borden from Highway 27 to 90 on the west."
DISABILITY_HOOK: "Children (under 18 years old) diagnosed with an Intellectual Disability and Adults who are deemed eligible and referred through Developmental Services Ontario and are living at home with their parent/guardian."
AGES: children under 18 (direct application); adults 18+ via DSO
COST: reimbursement funding. Constraints quoted: "This funding only reimburses services for the person being supported, not for the entire family. It covers activities outside of school and work hours and cannot be used for daycare expenses during work hours." Approved uses: "Services of screened respite providers / Residential respite / Registered camps / Community recreational programs / Memberships and lessons"
ROUTE: children — online application form + diagnostic documentation; adults — DSO Central East 1-855-277-2121 / dsocentraleast@yssn.ca; Residential Respite — Respite Coordinator 705-726-9082 ext. 2259
URLS: https://www.empowersimcoe.ca/family-services/ — LOADED-OK via real Chrome browser (WebFetch/curl got Cloudflare 403 managed challenge — a blocked fetch, not a thin page)
CONTACT: 705-726-9082 ext. 2259 · familyreliefadmin@empowersimcoe.ca · familyservicesintake@empowersimcoe.ca · fax 705-720-1083
CURRENCY_EVIDENCE: live application forms; funder/legislation block naming the Social Inclusion Act and the Child and Family Services Act
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (Empower Simcoe carried as `loc_empower_simcoe`; none of these programs are)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Quoted eligibility, a precisely drawn catchment, published funding constraints and a live intake. Respitality (caregiver respite as hotel stays, dinners and memberships) is a programme type nothing in our data resembles.
SOURCE_SECTION: 07_blindspots.md — (d) item 9

### 9. Empower Simcoe's live page still routes families to the dead supportyourway.ca
KIND: correction
AXIS: fee-for-service
CATCHMENT: Simcoe County
DISABILITY_HOOK: n/a
AGES: —
COST: —
ROUTE: the page instructs "Visit supportyourway.ca to connect with a screened respite provider (Community Helper for Active Participation)" — that destination has been dead since 1 April 2025
URLS: https://www.empowersimcoe.ca/family-services/ — LOADED-OK (real browser) · https://respiteservices.com/index.html — LOADED-OK (the closure notice)
CONTACT: use familyreliefadmin@empowersimcoe.ca or the Respite Coordinator 705-726-9082 ext. 2259 instead
CURRENCY_EVIDENCE: both pages read the same day; the closure notice is dated 1 April 2025
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a — this is a fact about the world, not about a row we hold
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Not a correction to `data/` (we carry no such row) but high-value routing knowledge: a Simcoe caregiver following the agency's own current instruction hits a TLS error. Worth carrying so the assistant can route around it.
SOURCE_SECTION: 07_blindspots.md — (d) items 8 and 9

### 10. Empower Simcoe — Family Support Program (incl. Sibshops, youth Let's Socialize)
KIND: program
AXIS: fee-for-service
CATCHMENT: "Barrie, Bradford, Innisfil, Angus, and Base Borden" — a sub-county catchment, NOT all of Simcoe
DISABILITY_HOOK: "Children (under 18 years old) diagnosed with an Intellectual Disability who are living within the family home."
AGES: under 18; Sibshops 8–13; youth Let's Socialize 12–16
COST: not published (funded under the Social Inclusion Act / Child and Family Services Act)
ROUTE: referral form → familyservicesintake@empowersimcoe.ca or fax 705-720-1083 (Attn: Family Services Intake); questions 705-726-9082 ext. 2281
URLS: https://www.empowersimcoe.ca/family-services/ — LOADED-OK (real browser)
CONTACT: 705-726-9082 ext. 2281 · familyservicesintake@empowersimcoe.ca · fax 705-720-1083
CURRENCY_EVIDENCE: live referral form; current funder/legislation block
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Quoted eligibility and a live intake. Sibshops — "designed just for siblings of kids/youth with disabilities or developmental needs" — is a sibling-support row type we hold nothing comparable to for Simcoe. NOTE: the youth "Let's Socialize" (12–16, funded) is a DIFFERENT programme from the adult fee-for-service "Let's Socialize" in record 12 — do not merge.
SOURCE_SECTION: 07_blindspots.md — (d) item 10

### 11. Empower Simcoe — Family Home Program
KIND: program
AXIS: fee-for-service
CATCHMENT: children — "reside in Simcoe County" (all of it); adults — via DSO
DISABILITY_HOOK: "Children and Youth: Must be under 18 years old, have a primary diagnosis of an intellectual disability, and reside in Simcoe County. Adults: Must be 18 years or older with a primary diagnosis of an intellectual disability."
AGES: under 18 and 18+ streams
COST: not published; funded by MCCSS
ROUTE: children — Children's Case Coordination; adults — Developmental Services Ontario
URLS: https://www.empowersimcoe.ca/family-services/ — LOADED-OK (real browser)
CONTACT: via Empower Simcoe 705-726-9082
CURRENCY_EVIDENCE: current funder/legislation block naming the Child and Family Services Act (children's, licensed) and the Services and Supports to Promote the Social Inclusion of Persons with Developmental Disabilities Act, 2008 (adult)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: "An alternative living option for children and adults with intellectual disabilities who cannot or choose not to live with their family" — a residential-alternative row with quoted age-split eligibility. Note the catchment is WIDER than the same agency's Family Support Program.
SOURCE_SECTION: 07_blindspots.md — (d) item 11

### 12. Empower Simcoe — Purchased Services / fee-for-service catalogue
KIND: program
AXIS: fee-for-service
CATCHMENT: Barrie, Orillia, Innisfil (per-programme locations); Grow Your Own Way runs at 40 Fraser Court, Barrie
DISABILITY_HOOK: catalogue framing only — "promoting their social inclusion, independence, and access to various services and opportunities"; individual listings do not restate eligibility
AGES: varies by programme — 18+ (Connect to Adventure, Social & Connections, Creative Movement), 14–18 (March Break Bash, Youth Link, Taste Makers), 8–13 (Sibshops), all ages (Snoezelen Rooms)
COST: PUBLISHED PRICES — Cooking Up Capability $600 · Skills to Thrive $400 · Grow Your Own Way $400 · Ex-Press Yourself $300 · Let's Socialize $150. Staff ratios published 1:3 to 1:5. Snoezelen Rooms bookable online.
ROUTE: feeforservice@empowersimcoe.ca, or the online marketplace linked from the Purchased Services page
URLS: https://www.empowersimcoe.ca/purchased-services/ — LOADED-OK (real browser; /fee-for-service/ redirects here) · https://connectability.ca/directory/listing/cooking-up-capability-1 — LOADED-OK · .../skills-to-thrive-2 — LOADED-OK · .../grow-your-own-way — LOADED-OK · .../lets-socialize — LOADED-OK · .../ex-press-yourself — LOADED-OK
CONTACT: feeforservice@empowersimcoe.ca · 40 Fraser Court, Barrie
CURRENCY_EVIDENCE: published current prices; "Upcoming Dates: October, 2025" on the live catalogue. STALENESS FLAG: the third-party ConnectABILITY listing for Grow Your Own Way gives "May 21st–July 23rd" with no year (21 May was a Tuesday in 2024) — the programme is current on Empower Simcoe's own page, the third-party dates may not be.
FINDER_CONFIDENCE: high on the catalogue and prices; medium on any individual date
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: This is the (d) axis delivered — the programmes a Simcoe family actually buys with Passport funding, with prices, ratios, locations and a dedicated intake address. Nothing comparable is carried for Simcoe.
SOURCE_SECTION: 07_blindspots.md — (d) item 12

### 13. Aspire Community & Developmental Services (Barrie)
KIND: provider
AXIS: fee-for-service
CATCHMENT: "Barrie, Ontario" (directory listing location field); the agency's own site names no catchment
DISABILITY_HOOK: "Aspire Services aims to empower youth and young adults with disabilities and autism to gain independence, connect with their community and rise to their fullest potential." Per-programme functional screen: "This program is suitable for you if: You are motivated to attend · Independent toileting skills · Can learn in a group setting with minimal redirection." Individual coaching adds "Participants must be motivated to attend and learn skills."
AGES: youth and young adults in transition to adulthood
COST: fee-for-service, prices not published; free 30-minute consultation bookable via Calendly
ROUTE: 705-790-2169 · info@aspireservices.ca · contact Becky Kurtz; or book the free consultation
URLS: https://connectability.ca/directory/listing/individual-life-skills-coaching — LOADED-OK (real browser) · https://connectability.ca/directory/listing/life-skills-1 — LOADED-OK (real browser) · http://www.aspireservices.ca/ — LOADED-OK (thin on catchment/eligibility)
CONTACT: 705-790-2169 · info@aspireservices.ca · Becky Kurtz — from the ConnectABILITY listings
CURRENCY_EVIDENCE: live Calendly booking and newsletter signup; two current listings in a provincial fee-for-service directory. WEAKNESS: no dated item on its own site.
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The only genuinely new fee-for-service AGENCY on this axis, and the one with the sharpest published eligibility prose — a textbook case of the MEASURED trap in reverse, where the prose is NARROWER than the title suggests (independent toileting, minimal redirection). Settling facts: stated catchment beyond Barrie, and one dated item on its own site.
SOURCE_SECTION: 07_blindspots.md — (d) item 13

### 14. Catulpa Community Support Services — the Simcoe Direct Support Provider registry
KIND: resource
AXIS: fee-for-service
CATCHMENT: Simcoe County and Port Severn (per passportfunding.ca)
DISABILITY_HOOK: "Passport Program support through Catulpa Community Support Services is available to Simcoe County adults (18 years of age and older) who have been successfully referred through Developmental Services Ontario (DSO), Central East Region."
AGES: 18+
COST: Passport is free; brokers may charge "up to 10 per cent of the amount spent"
ROUTE: "Direct Support Providers register with Catulpa Community Support Services and a Coordinator will provide their profiles to people seeking support" — the list is COORDINATOR-HELD, NOT PUBLISHED. Angie Bridekirk, 705-733-3227 ext. 2235, abridekirk@catulpa.on.ca. Respite: catulparespite@catulpa.on.ca. Direct Funding Workers by surname: A–F Christina Beaudin-Burdick (cburdick@catulpa.on.ca) · G–M Melina McKay (mmckay@catulpa.on.ca) · N–Z Breanna Lucas (blucas@catulpa.on.ca)
URLS: https://www.catulpa.on.ca/programs/passport-program — LOADED-OK · https://passportfunding.ca/agencies/dso-central-east-region — LOADED-OK
CONTACT: 705-733-3227 (ext. 2235 registry / ext. 2515 FASD / ext. 2282 respite south) · abridekirk@catulpa.on.ca · catulparespite@catulpa.on.ca
CURRENCY_EVIDENCE: three named current staff with individual emails and a live surname-based allocation; Webflow header "Last Published: Wed Aug 05 2026"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partially — `loc_catulpa_passport` carries the Passport role only
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: This is the operational answer to "who can I buy services from with Passport money in Simcoe" now that the public registry is dead — and the answer is a phone number, not a URL. The 10% broker cap and the surname-based worker allocation are the kind of operational detail the row currently lacks.
SOURCE_SECTION: 07_blindspots.md — (d) item 15

### 15. `loc_catulpa_passport` understates Catulpa — FASD Initiative and Respite Care (South) are unrecorded
KIND: correction
AXIS: fee-for-service
CATCHMENT: Simcoe County
DISABILITY_HOOK: FASD Initiative — NO-ELIGIBILITY-PROSE (named on the County's contacts table without eligibility); Respite Care (South) — NO-ELIGIBILITY-PROSE
AGES: not stated
COST: not stated
ROUTE: FASD Initiative 705-733-3227 ext. 2515 · Respite Care (South) 705-733-3227 ext. 2282
URLS: https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK
CONTACT: as above
CURRENCY_EVIDENCE: page live in simcoe.ca's current page-sitemap (lastmod 2026-08-19)
FINDER_CONFIDENCE: medium (that Catulpa runs both); low on eligibility, which is unpublished on the County page
ALREADY_CARRIED: no — and the row diffed against is `loc_catulpa_passport`, which currently describes ONLY the Passport role ("Catulpa is the agency that runs the Passport program for Simcoe County — once DSO Central East confirms your adult...")
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Per the corrections file's diff rule, I read the row first: `loc_catulpa_passport` genuinely carries only the Passport role, so this is an under-statement rather than an error. Needs the agency's own pages for eligibility before either becomes a row.
SOURCE_SECTION: 07_blindspots.md — (c) item 6, (d) item 15

### 16. Empower Simcoe is the Simcoe delivery agent for the Infant and Child Development Program
KIND: correction
AXIS: earlyon
CATCHMENT: "Resident of Simcoe County"
DISABILITY_HOOK: "Families with infants or young children who have a developmental delay or are at high risk of experiencing a development delay · Ages zero to school-entry · Resident of Simcoe County."
AGES: birth to school entry
COST: free
ROUTE: 705-726-9082 ext. 2281; referrals by parents or community professionals with parental consent
URLS: https://www.empowersimcoe.ca/family-services/ — LOADED-OK (real browser) · https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK
CONTACT: 705-726-9082 ext. 2281
CURRENCY_EVIDENCE: current County contacts page (sitemap lastmod 2026-08-19) plus the agency's own live programme page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: the PROGRAM is carried as `prog_icdp` (provincial, "A free early-development program for children from birth to school entry who have, or are at risk of, a developmental delay"); the SIMCOE DELIVERY AGENT and phone are not
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Two independent sources (CMSM contacts table + agency page) name Empower Simcoe as the Simcoe ICDP deliverer, with matching phone. Attaching a local delivery agent to a provincial program row is exactly the layer a caregiver needs and the row currently lacks.
SOURCE_SECTION: 07_blindspots.md — (c) items 6 and 11

### 17. Simcoe's early-intervention delivery map (RVH roles, Kerry's Place role, CTN roles, stale LHIN name)
KIND: resource
AXIS: earlyon
CATCHMENT: Simcoe County; EXCEPT Infant Hearing, published as "Simcoe Muskoka Parry Sound" — WIDER than the county
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the County publishes delivery agencies and phones, not eligibility
AGES: infants and preschool for the RVH-delivered programs; "up to school entry or age 5" for psychological assessment
COST: not published on the County page
ROUTE: RVH Children's Development Services 705-739-5696 / 1-800-675-1979 (Blind Low Vision, Feeding Assessment, Infant Hearing, Speech and Language, OT, AAC) · Kerry's Place Autism Consultation 705-713-6808 ext. 350 · Children's Treatment Network 1-866-377-0286 (Feeding, FASD, Recreation, Spasticity, Seating and Mobility) · Empower Simcoe Respite Care North 705-726-9082 ext. 2259
URLS: https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK · https://simcoe.ca/residents/children-services/early-intervention/services/ — LOADED-OK
CONTACT: as above
CURRENCY_EVIDENCE: both pages present in simcoe.ca's live page-sitemap, lastmod 2026-08-19
FINDER_CONFIDENCE: high (that these are the County's current published routes)
ALREADY_CARRIED: RVH (`loc_rvh_childrens`), Kerry's Place (`loc_kerrys_place`) and CTNSY (`loc_ctn_simcoe_york`) are all carried as orgs; NONE of these specific Simcoe program roles or phone extensions are
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A CMSM-published map of who delivers what, with direct extensions — the operational layer our org rows lack. Two things to flag: Infant Hearing's catchment is wider than the county, and the County still names "NSM LHIN" for nursing, a body dissolved into Ontario Health atHome NSM (`loc_oh_athome_nsm`) — a stale name on their page, not an error in ours.
SOURCE_SECTION: 07_blindspots.md — (c) item 6

### 18. ConnectABILITY Fee for Service Program Directory — a standing SOURCE, completely enumerated
KIND: resource
AXIS: fee-for-service
CATCHMENT: nominally province-wide; measured to be overwhelmingly GTA-weighted
DISABILITY_HOOK: lists "Community Participation Support, Caregiver Respite and Person-Directed Planning" services purchasable "through Passport funding or personal payment"
AGES: varies
COST: varies; many listings publish prices
ROUTE: browse by 12 categories (Autism Services, Cooking, Dance, Drama, Employment Training, Fine Arts, Fitness, Independence Skill Building, Music, Respite, Social/Recreational, Administrative)
URLS: https://connectability.ca/directory — LOADED-OK · ?p=1..10&category=0&view=list — all LOADED-OK, COMPLETE ENUMERATION 182/182 · /wp-json/wp/v2/{wpbdp_listing,at_biz_dir,directory,listing,gd_place,job_listing} — ALL 404 · listing detail pages via curl — JS-only, required a real browser
CONTACT: —
CURRENCY_EVIDENCE: listings carry live prices and dates; the two Simcoe organisations both resolve to live sites
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: A source, not a row — but the standing kind. It is the nearest thing to the "fee-for-service DS agency layer" the Toronto critic named, it has NO result cap (contrast the 500 and 145 caps measured elsewhere), and it should be a standing sweep target for every future area. For Simcoe it yielded exactly two organisations out of 182, which is itself the finding.
SOURCE_SECTION: 07_blindspots.md — (d) item 14

### 19. There is no public Simcoe fee-for-service provider directory
KIND: absence
AXIS: fee-for-service
CATCHMENT: Simcoe County
DISABILITY_HOOK: n/a
AGES: —
COST: —
ROUTE: the live route is a phone call — Catulpa's coordinator-held Direct Support Provider registry (record 14), plus Empower Simcoe's own priced catalogue (record 12)
URLS: https://connectability.ca/directory?p=1..10 — LOADED-OK, 182/182 enumerated · https://www.catulpa.on.ca/programs/passport-program — LOADED-OK · https://respiteservices.com/index.html — LOADED-OK
CONTACT: Angie Bridekirk, Catulpa, 705-733-3227 ext. 2235
CURRENCY_EVIDENCE: complete uncapped enumeration of the one provincial directory that exists, cross-read against the Passport agency's own description of how its list works
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: A source-corroborated absence, not a fetch-only one: Catulpa states the list is coordinator-held, and the only public directory contains two Simcoe organisations out of 182. Useful for the assistant to know — the honest answer to a Simcoe family is a phone number, not a link.
SOURCE_SECTION: 07_blindspots.md — (d) items 8, 14, 15

---

# AXIS (a) INDIGENOUS — records 20–27
Merged from `07_sub_indigenous.md` (32 candidates: HIGH 10 · MED-HIGH 3 · MED 14 · LOW-MED 1 · LOW 4).
**Only the SHIP/near-SHIP subset is extracted here — the full 32, plus 9 verified negatives and 8 open
items, are in the sub-agent file, which the critic should read directly.** ALREADY_CARRIED is `no` for
every record on this axis: the project carries zero Indigenous entities.

### 20. Barrie Native Friendship Centre — Life Long Care
KIND: program
AXIS: indigenous
CATCHMENT: urban Barrie; BNFC serves "all Indigenous / Métis people in the area, regardless of legal definition". No residency test published.
DISABILITY_HOOK: "The Life Long Care program provides care and services to all ages with physical disabilities, health issues, developmental disabilities, and who are frail and/or elderly. This program assists participants in stabilizing well-being through wholistic short or long term approach; incorporating the physical, mental, emotional, and spiritual aspects of life."
AGES: "all ages" — explicitly stated, squarely inside the 0–65 bound
COST: not published (do not assert free)
ROUTE: contact the named Program Coordinator directly, or the centre's main line
URLS: https://www.barrienfc.ca/program/life-long-care/ — LOADED-OK · https://www.barrienfc.ca/about/ — LOADED-OK · https://www.barrienfc.ca/ — LOADED-OK
CONTACT: Evelyn Schleihauf, Life Long Care Program Coordinator · (249) 288-9012 · evelyn@bnfc.ca. Centre: 175 Bayfield Street, Barrie ON L4M 3B4 · 705-721-7689 · fax 705-721-7418
CURRENCY_EVIDENCE: named incumbent with direct dial and email; /about/ shows a maintained board with two VACANT posts. WEAKNESS: no dated post newer than 2022-09-12 (WP posts endpoint returns 3 posts).
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The cleanest disability-eligibility sentence found anywhere on this axis, and it says "all ages" — no age-scope argument needed. Urban Indigenous disability care in Barrie, a population the project currently serves with nothing at all.
SOURCE_SECTION: 07_sub_indigenous.md — "Barrie Native Friendship Centre — Life Long Care ★ TOP FIND"

### 21. Dnaagdawenmag Binnoojiiyag Child & Family Services — Education Liaison
KIND: program
AXIS: indigenous
CATCHMENT: member communities include Beausoleil First Nation and Chippewas of Rama First Nation; FIVE offices inside the target geography — Barrie (64 Cedar Pointe Drive, Unit 1405, L4N 5R7) · Midland (175 Yonge St, L4R 2A7) · Beausoleil FN (9 Zhingwak Miikan, Christian Island L9M 0A9) · Cedar Point (3 Dock Lane, Christian Island L9M 0W5) · Rama FN (6036 Rama Road, Suite 300, L3V 6H6). Names "Simcoe Muskoka Family Connexions" as a CAS partner "in our service area".
DISABILITY_HOOK: "We advocate in specialized classroom placements, alternative learning opportunities, increasing or decreasing modified days, visuals, data tracking, modifications, understanding an Individual Education Plan (IEP), relationship building, educating the school on the barriers our youth may be facing, transition planning, attending school meetings, and ensuring the youth and family understand the information given by school board professionals."
AGES: children and youth in the education system; not numerically bounded
COST: not published (funded child-well-being agency service)
ROUTE: 1-844-523-2237 or info@binnoojiiyag.ca; Mon–Fri 8:30am–4:30pm
URLS: https://www.binnoojiiyag.ca/service/education-liason/ — LOADED-OK (note misspelled slug "liason") · /about/communities/ — LOADED-OK · /contact/local-offices/ — LOADED-OK · /contact/ — LOADED-OK · dnaagdawenmag.ca and dbcfs.ca — both curl 000 (dead domains)
CONTACT: 1-844-523-2237 · info@binnoojiiyag.ca · head office 517 Hiawatha Line, Hiawatha ON K9J 0E6
CURRENCY_EVIDENCE: STRONG — WP REST `modified`: /careers/ 2026-08-17 (two days before the sweep), /child-rights/ 2026-07-16, / 2026-07-08. Footer "© 2026".
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Verbatim IEP and special-education-placement advocacy — the exact service an Indigenous family fighting a school placement needs, delivered from five Simcoe addresses. Settles the brief's open question about whether this agency covers Simcoe: emphatically yes.
SOURCE_SECTION: 07_sub_indigenous.md — "Education Liaison ★ TOP FIND"

### 22. Dnaagdawenmag Binnoojiiyag — Jordan's Principle and Post-Majority Care
KIND: program
AXIS: indigenous
CATCHMENT: as record 21 — Beausoleil and Rama are member communities; five in-geography offices
DISABILITY_HOOK: "Our Opportunities & Funding Specialists can act as authorized representatives to help in the following ways: Research applicable funding for First nations, Inuit and Métis children, youth and families; Prepare and submit requests; Access approved products, services and supports; and Submit appeals when requests are denied." The page's own framing: "Jordan River Anderson was born in 1999 with multiple disabilities…"
AGES: children and youth; Post-Majority Care extends past 18 (band not numerically published)
COST: no fee; the value is the ISC funding secured
ROUTE: 1-844-523-2237 / info@binnoojiiyag.ca
URLS: https://www.binnoojiiyag.ca/service/jordans-principle-and-post-majority-care/ — LOADED-OK
CONTACT: 1-844-523-2237 · info@binnoojiiyag.ca
CURRENCY_EVIDENCE: site-wide as record 21 (/careers/ modified 2026-08-17; "© 2026" footer)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: An authorized-representative service that also FILES APPEALS on denied requests — an appeals function nothing in our data covers for any program. NOTE: this is the SECOND independent Jordan's Principle route into Simcoe (record 23 is the first). Model as two front doors, not one.
SOURCE_SECTION: 07_sub_indigenous.md — "Jordan's Principle and Post-Majority Care ★ TOP FIND"

### 23. Beausoleil First Nation — Jordan's Principle Navigator
KIND: program
AXIS: indigenous
CATCHMENT: "it applies to all First Nations children whether they live on or off-reserve"; the post is "Beausoleil First Nation's Jordan's Principle Navigator". BFN is on Christian Island / Chimnissing, in the Township of Tiny, County of Simcoe.
DISABILITY_HOOK: "The Navigators' role is to help identify barriers and bridge any gaps when it comes to accessing services, supports, and acquiring products that meet the needs of our younger generations. I work with individuals and/or families who have Education, Health and Social related requests… Areas covered include: Mental Health / Cultural products, supports and services / Special Education / Recreational therapy / Medical equipment / and more…"
AGES: children and youth ("our younger generations"); Jordan's Principle is under 18 by ISC rule, not stated on the page
COST: no fee; "all requests are evaluated by Indigenous Services Canada on a case-by-case basis"
ROUTE: contact the Navigator directly; she will "explain the application process, compile supporting information, submit applications, connect families with appropriate service providers"
URLS: https://www.chimnissing.ca/jp.html — LOADED-OK · https://www.chimnissing.ca/ — LOADED-OK
CONTACT: Rebecca Monague, Jordan's Principle Navigator, Christian Island ON · rebecca.monague@bfhc.ca · 705-247-2955. Backstop on the same page: Jordan's Principle Call Centre 1-855-JP-CHILD (1-855-572-4453).
CURRENCY_EVIDENCE: parent site carries notices dated 08112026, 06252026, DUNES-JULY-2026, FERRY-SCHEDULE-2026 — content posted 8 days before the sweep
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A named in-community navigator with quoted scope that explicitly includes special education, medical equipment and recreational therapy. The local delivery agent for a federal principle — in scope per the brief, where the federal programme itself is not.
SOURCE_SECTION: 07_sub_indigenous.md — "Beausoleil First Nation — Jordan's Principle Navigator"

### 24. Métis Nation of Ontario — Community Support Services Program (MIDLAND site)
KIND: program
AXIS: indigenous
CATCHMENT: "The CSS Program is available to all Indigenous people who wish to access our services" (NOT Métis-only). Delivered from a list of Métis communities that includes "Midland". Locally anchored by the Georgian Bay Métis Council, 845 King Street Unit 10, Midland ON L4R 0B7.
DISABILITY_HOOK: "CSS Coordinators can also provide support with filling out forms, applying for Old Age Security, the Guarantee Income Supplement, ODSP Forms, and other such needs. CSS Coordinators are there to advocate on their client's behalf to help get them the services they need." Programme focus: "to help people who are elderly and/or chronically ill and who may be experiencing isolation or are having difficulty managing their disease". Caregiver stream: "we provide referrals for respite care and friendly visits to help reduce isolation for both clients and caregivers."
AGES: not age-gated in the eligibility prose — the "and/or chronically ill" limb carries the under-65 population. (MNO's separate Aging at Home Program is the 65+ stream, out of V1 scope.)
COST: no fee published. Medical transport requires "proof of appointment and attendance in the form of a prescription copy, stamped appointment card, doctor's note, discharge papers, or admittance bracelet."
ROUTE: "please contact our Community Support Services Supervisor Caitlyn Morris at 437-449-3112 or email caitlynm@metisnation.org". Provincial line 1-800-263-4889.
URLS: https://www.metisnation.org/programs-and-services/healing-wellness/community-support-services-program/ — LOADED-OK · .../healing-wellness/ — LOADED-OK · .../community-councils/council-contacts/ — LOADED-OK · .../community-councils/community-council-contacts/ — 404 (URL moved; the working slug is /council-contacts/)
CONTACT: Caitlyn Morris 437-449-3112 caitlynm@metisnation.org · MNO 1-800-263-4889 · Georgian Bay Métis Council: Ron Lepage, President, 845 King Street Unit 10, Midland ON L4R 0B7
CURRENCY_EVIDENCE: MNO site footer "© 2026"; same site publishes an AGA 2026 page and a "Housing & Homelessness Action Plan Report 2025–2026"; named incumbents with direct dials
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Lands directly on this product's wedge — a service that HELPS FILL OUT ODSP FORMS, with a named supervisor and a delivery site inside the county. Catchment prose is open to all Indigenous people, not Métis-only, which widens who it serves. The project carries no Métis entity at all.
SOURCE_SECTION: 07_sub_indigenous.md — "Métis Nation of Ontario — Community Support Services Program (Midland site) ★ TOP FIND"

### 25. Mamaway Wiidokdaadwin Indigenous Interprofessional Primary Care Team (BANAC)
KIND: provider
AXIS: indigenous
CATCHMENT: two clinics inside the target geography — Barrie Clinic, 125 Bell Farm Rd Suite 200; Orillia Clinic, 210 Memorial Ave Unit 112A&B. Published "Partnership Primary Care Services" reach Rama Health Centre (705-325-3611), Beausoleil Family Health Centre Nurse Practitioner (705-247-2035), Wahta Mohawks and Moose Deer Point.
DISABILITY_HOOK: "Free, culturally based, face-to-face cognitive behavioural therapy for Indigenous adults experiencing depression, anxiety, and the effects of trauma. Potential clients are assessed for readiness to participate in a CBT program." Also: "Chronic Conditions Support — We offer chronic disease prevention and management support for conditions such as diabetes, high blood pressure, respiratory conditions and much more." And: "Footcare services are available for those living with diabetes as well as those who may require footcare services due to health-related issues and other complications."
AGES: not bounded; CBT stream specifies "Indigenous adults"
COST: CBT is stated "Free"; primary care is OHIP
ROUTE: "If you are looking to become a Primary Care client of Mamaway Wiidokdaadwin, please call our clinics for assistance: Barrie Clinic (705) 721-9554 / Orillia Clinic (705) 259-9520." CBT self-referral 1-877-341-4729 ext. 2883. Non-patients: "you may still be access counselling through external mental health partners of our clinic… Please note that this service cannot be guaranteed."
URLS: https://mamaway.ca/ — LOADED-OK · /clinic-information/ — LOADED-OK · /services-overview/ — LOADED-OK · /mental-health-services/ — LOADED-OK · /contact-us/ — LOADED-OK · mamawaywiidokdaadwin.ca and .com — curl 000 (not the org's domains)
CONTACT: Barrie 705-721-9554 (fax 855-941-2529) · Orillia 705-259-9520 (fax 855-941-2531) · ED 705-229-4211 / edmw@banac.on.ca · hours 8:00am–4:00pm both sites
CURRENCY_EVIDENCE: STRONG — WP REST modified /clinic-information/ 2026-08-07 (12 days before the sweep); the page publishes a live operational fact, "We are currently experiencing a wait time of 2-3 months"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Indigenous primary care with clinics in BOTH separated cities, a priced ("Free") CBT stream with quoted eligibility, and partnership arms reaching both Simcoe First Nations. A live waitlist figure is unusually strong currency evidence.
SOURCE_SECTION: 07_sub_indigenous.md — "Mamaway Wiidokdaadwin ★ TOP FIND"

### 26. Chippewas of Rama First Nation — Independent Living Support Worker Program
KIND: program
AXIS: indigenous
CATCHMENT: Rama Health Centre is "dedicated to providing holistic health services for all community members"; Rama has "1,269 members living off-reserve and 720 living on-reserve (as of December 18th, 2020)". Rama adjoins Orillia in the Township of Ramara.
DISABILITY_HOOK: "Independent Living Support Worker Program — Assists vulnerable clients with life skills to enable them to live in the community." Staff role: "Independent Living Support Worker — Assists vulnerable clients in daily living; counseling and liaises with outside agencies for clients and advocacy."
AGES: not stated; the seniors streams are separately labelled on the same page, so this one is not age-gated
COST: not published
ROUTE: "Telephone: 705-325-3611 — ask to be transferred to the Health Centre." Mon–Fri 8:30am–5:00pm.
URLS: https://www.ramafirstnation.ca/rama-health/ — LOADED-OK via r.jina.ai (parent https://ramafirstnation.ca/ is Cloudflare-403 to curl on every path) · /rama-community-and-family-services/ — LOADED-OK via jina
CONTACT: Rama Health Centre 705-325-3611 · Director of Health and Social Services Leanne McRae Douglas, ext. 1608 / ext. 1601, leannem@ramafirstnation.ca, rfnhealth@ramafirstnation.ca
CURRENCY_EVIDENCE: MEDIUM — named incumbent director with extensions; site actively run (Rama mobile app published; "Support Services Directory" PDF dated July 2023). No 2026-dated item on the health pages themselves.
FINDER_CONFIDENCE: high on eligibility prose and contact; medium on currency
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Quoted eligibility for an independent-living support service on the Simcoe First Nation adjoining Orillia. Settling fact is currency — the health pages carry no 2026 date and a phone re-verify is warranted before shipping. NOTE the jina returns here were confirmed to be real body content (accordion text absent from any nav), not the navigation-chrome false positive of method finding 1.
SOURCE_SECTION: 07_sub_indigenous.md — "Chippewas of Rama First Nation — Rama Health Centre: Independent Living Support Worker Program"

### 27. Enaahtig Healing Lodge — Community Mental Health and Addictions Outreach
KIND: provider
AXIS: indigenous
CATCHMENT: "Services are available in office at home or in the community. Service providers will travel to the individual at a suitable location that works best for them." Offered "to Indigenous individuals and their families." Enaahtig is in the Victoria Harbour / Tay Township area of Simcoe, with a confirmed Orillia mental-health office.
DISABILITY_HOOK: "Child and Youth Mental Health and Addictions Case Management"; "Counselling and Psychotherapy"; "Screening and Comprehensive Assessments"; client groups: "Families affected by mental health challenges. / Persons affected by Concurrent Disorders (a number of different mental health challenges at the same time; i.e. someone affected by a mental illness and a substance abuse problem). / Children, youth and adults needing aftercare."
AGES: children, youth and adults, all named; not numerically bounded. (Separate residential streams publish ages: Youth Wellness 15–18, Youth Cultural Connection 13–15.)
COST: not published — do NOT assert free
ROUTE: a downloadable "Initial Contact Package (ICP)" plus a web enquiry form on the page
URLS: https://www.enaahtig.ca/ — LOADED-OK · https://www.enaahtig.ca/services — LOADED-OK · https://www.enaahtig.ca/locations — LOADED-OK (confirms a Simcoe County mental-health office in Orillia) · /wp-json/ — 301, NOT WordPress (Wix)
CONTACT: NOT CAPTURED from /services — the site publishes a /locations page and web forms instead. Open item.
CURRENCY_EVIDENCE: Wix pages-sitemap lastmod 2026-08-18 — the day before the sweep. CAVEAT: the page still carries COVID-era text ("In response to the COVID-19 pandemic, we have altered program dates").
FINDER_CONFIDENCE: high on service and eligibility prose; medium overall pending a published phone number
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Mobile Indigenous mental-health service that travels to the client — a real access advantage for a rural county — with quoted concurrent-disorders eligibility. Settling fact is a phone number, which is one fetch of /locations away. Its Gladue/Indigenous Peoples' Court arm separately publishes an unusually explicit Simcoe catchment: "All self-identified Indigenous youth and adults with matters in Simcoe County courts… available in Midland, Orillia, Collingwood and Barrie."
SOURCE_SECTION: 07_sub_indigenous.md — "Enaahtig Healing Lodge — Community Mental Health and Addictions Outreach Services"

### 28. Dnaagdawenmag Binnoojiiyag Mental Health & Wellness EXCLUDES Simcoe
KIND: absence
AXIS: indigenous
CATCHMENT: York Region only — despite the agency having five Simcoe offices
DISABILITY_HOOK: n/a (exclusion)
AGES: —
COST: —
ROUTE: none for a Simcoe family — this is a dead end
URLS: https://www.binnoojiiyag.ca/service/child-youth-mental-health-addictions/ — LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: on a site whose /careers/ page was modified 2026-08-17
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: THE MEASURED TRAP, landing exactly as the brief warns. Title and the agency's five Simcoe offices both imply coverage; the eligibility prose refutes it: "This program is currently funded by the United Way Greater Toronto and only available to families living within York Region. We continue to advocate and pursue funding to expand this critical service." A Simcoe family routed here would be turned away — carry the exclusion so the assistant does not send them.
SOURCE_SECTION: 07_sub_indigenous.md — "VERIFIED NEGATIVES" item 2

### 29. BNFC's Akwe:Go and Wasa-Nabin carry NO published disability stream
KIND: absence
AXIS: indigenous
CATCHMENT: urban Indigenous children (Akwe:Go 7–12) and youth (Wasa-Nabin 13–18) in the Barrie area
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — neither page names disability, special needs, developmental delay, or accommodation
AGES: Akwe:Go 7–12; Wasa-Nabin 13–18 (both published)
COST: not published
ROUTE: Paige Burt, Akwe:Go Coordinator, ext. 213, p.burt@bnfc.ca · Blake Riggs, Wasa Nabin Program Worker, (249) 733-5635, b.riggs@bnfc.ca
URLS: https://www.barrienfc.ca/program/akwego/ — LOADED-OK · https://www.barrienfc.ca/program/wasa-nabin/ — LOADED-OK
CONTACT: as above
CURRENCY_EVIDENCE: named incumbents with direct contacts
FINDER_CONFIDENCE: high (that the pages contain no disability eligibility); the programmes plainly exist and are staffed
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: A CORRECTED HYPOTHESIS worth recording so the axis is not re-hunted on it. The brief predicted these OFIFC programmes "often" carry a disability/special-needs stream; both pages were loaded in full and neither does. They belong in the landscape as urban Indigenous 1:1 child/youth support, but they are not disability rows on this evidence. This is a fetch-verified absence on the operator's OWN programme pages — the strongest form short of phoning — but not proof such children are excluded in practice.
SOURCE_SECTION: 07_sub_indigenous.md — "VERIFIED NEGATIVES" item 1

# AXIS (b) FRANCOPHONE — records 30–33

### 30. La Clé — Service d'aide pour les enfants et les jeunes (SEJ)
KIND: program
AXIS: francophone
CATCHMENT: "du comté de Simcoe" — the whole county, stated
DISABILITY_HOOK: "La Clé offre des services de santé mentale aux enfants et aux jeunes du comté de Simcoe jusqu'à l'âge de 18 ans. Grâce à des ateliers et des programmes adaptés nous aidons les enfants, les jeunes, ainsi que leur famille à faire face aux situations difficiles de leur vie." (Gloss: French-language mental-health services for children and youth in Simcoe County up to age 18, with adapted workshops and programmes for the child and family.)
AGES: to 18, stated
COST: the stress workshops are stated "gratuits" (free); the rest is not priced
ROUTE: triplep@lacle.ca (Triple P) · serviceenfance@lacle.ca (stress workshops). Named programmes: Triple P (behaviour management, social skills, self-control — 5 group sessions + 3 phone follow-ups, virtual); Leçons sur le stress / Nos enfants et le stress (grades 1–6, free, virtual); Ateliers de vraie beauté Dove (girls 8–12).
URLS: https://lacle.ca/enfance-famille/sej/ — LOADED-OK · https://lacle.ca/enfance-famille/sej/ateliers-programmes/ — LOADED-OK
CONTACT: Siège social 63 rue Main, C.P. 5099, Penetanguishene ON L9M 2G3 · 705 549-3116 · fax 705 549-6463 · info@lacle.ca. Bureau satellite 2 promenade Marsellus, bureau 5, Barrie ON L4N 0Y4 · 705 725-9755.
CURRENCY_EVIDENCE: site footer © 2026; WP `modified` on sibling pages 2026-08-06 / 08-11 / 08-14
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The francophone children's mental-health service for Simcoe, with quoted eligibility, a county-wide catchment and a published age bound. Penetanguishene is an FLSA-designated area and we carry nothing francophone for it.
SOURCE_SECTION: 07_blindspots.md — (b) item 1

### 31. Parcours en santé mentale des nourrissons et des jeunes enfants du comté de Simcoe
KIND: program
AXIS: francophone
CATCHMENT: "Les principaux organismes du comté de Simcoe…" — a county-wide multi-agency initiative, built with SickKids' infant and early mental health promotion programme
DISABILITY_HOOK: "les problèmes de santé mentale ou les troubles du développement socio-affectif chez les nourrissons et les tout-petits peuvent augmenter leur risque d'avoir des résultats scolaires médiocres et compromettre leur bien-être mental et physique tout au long de leur vie." Domain defined as the child's capacity to "exprimer et réguler ses émotions; nouer des relations étroites et sécurisantes; explorer son environnement."
AGES: 0 to 3.8 years, stated
COST: not published
ROUTE: TWO referral lines, one per language, both published — French: "Pour obtenir un aiguillage vers un service en français, appelez La Clé au 705 549-3116, poste 7162." English: "Pour obtenir un aiguillage vers un service en anglais, appelez le programme « Bébés en santé, enfants en santé » au 705 721-7520, poste 6850."
URLS: https://lacle.ca/enfance-famille/onyva/sante-mentale-infantile/ — LOADED-OK
CONTACT: La Clé 705 549-3116 poste 7162 (FR) · Healthy Babies Healthy Children 705 721-7520 poste 6850 (EN)
CURRENCY_EVIDENCE: page WP `modified` 2025-10-07; site © 2026. Published artefacts: a "Guide de l'utilisateur" and a visual pathway map for Simcoe County.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: NOT ONLY A FRANCOPHONE ROW — this is a county-wide 0–3.8 infant mental-health care pathway with a published ENGLISH referral line, so it belongs to axis (c) as much as (b). Nothing comparable is carried, and the English route (Healthy Babies Healthy Children) does not appear anywhere in the County's own early-intervention delivery map.
SOURCE_SECTION: 07_blindspots.md — (b) item 2

### 32. La Clé — Centre pour l'enfant et la famille ON y va (francophone EarlyON)
KIND: provider
AXIS: francophone
CATCHMENT: sites indicated in Penetanguishene and Collingwood (both named in current job postings for "EPE ON y va"); La Clé is also the francophone delivery partner for EarlyON Simcoe North (Midland/Orillia)
DISABILITY_HOOK: the drop-in itself has none; the in-scope attachment is the Santé mentale infantile stream (record 31), which sits inside the ON y va branch, plus "Prêt pour la maternelle" (kindergarten readiness)
AGES: early years
COST: not established
ROUTE: not transcribed
URLS: https://lacle.ca/enfance-famille/onyva/programme-educatif/ — enumerated via WP REST, WP modified 2026-08-06 · /onyva/comment-sinscrire/ — WP modified 2026-06-09 · /onyva/pretpourlamaternelle/ — enumerated, body NOT individually transcribed
CONTACT: La Clé 705 549-3116 · info@lacle.ca
CURRENCY_EVIDENCE: WP `modified` 2026-08-06 on the programme page; current job postings for EPE ON y va in Penetanguishene and Collingwood dated 2026-06-04
FINDER_CONFIDENCE: high on structure; the specialized-stream detail beyond Santé mentale infantile is NOT established
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The francophone EarlyON for Simcoe, and the partner behind EarlyON Simcoe North's francophone stream — so it appears twice in this sweep from two independent directions. Settling facts: the full site list with addresses, and whether any site carries a specialized developmental stream of its own.
SOURCE_SECTION: 07_blindspots.md — (b) item 3

### 33. Entité 4 — Entité de planification des services de santé en français
KIND: resource
AXIS: francophone
CATCHMENT: Centre-Est, Centre and Simcoe Nord-Muskoka
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a planning body, not a provider
AGES: n/a
COST: n/a
ROUTE: info@entite4.ca
URLS: entite4.ca — NOT LOADED (identified from a search-result summary only)
CONTACT: info@entite4.ca
CURRENCY_EVIDENCE: none captured — I did not load the site
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: A planner, not a service — not a row. Recorded because it is the authoritative source for WHICH local providers are designated or identified under the French Language Services Act, which is the list this axis needs and did not obtain. Penetanguishene is an FLSA-designated area, so that list is the highest-value remaining francophone artefact.
SOURCE_SECTION: 07_blindspots.md — (b) item 4


# AXIS (b) FRANCOPHONE / (c) OVERLAP — WAYPOINT, records 34–35 (finder, post-interruption)

### 34. Waypoint Centre for Mental Health Care — Community Consultation Service, Dual Diagnosis
KIND: program
AXIS: francophone
CATCHMENT: North Simcoe Muskoka; based in Midland
DISABILITY_HOOK: "Individuals who are 16 years of age and older who have a mental health diagnosis, in addition to a diagnosis of intellectual/developmental disability and/or Autism Spectrum Disorder and who are experiencing significant adaptive/behavioural challenges."
AGES: 16 and older
COST: not published
ROUTE: PRIMARY CARE PROVIDERS ONLY — Waypoint Referral Form submitted to Central Intake. A family cannot self-refer.
URLS: https://www.waypointcentre.ca/services/community-consultation-service-dual-diagnosis — LOADED-OK · https://www.waypointcentre.ca/programs_and_services — LOADED-OK (index, href-harvested) · https://www.waypointcentre.ca/programs_and_services/community_consultation_service_dual_diagnosis — 404 (guessed path; real path is /services/<slug>)
CONTACT: 705-549-3181 ext. 2442 · fax 705-526-2426 · Mon–Fri 8am–4pm
CURRENCY_EVIDENCE: published current hours of operation and a live central-intake referral route; site dating 2024–2025 throughout. WEAKNESS: no explicit date stamp on the programme page.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Dual diagnosis — the developmental-disability × mental-health intersection — is core to this project's population and we carry nothing for it in Simcoe. The eligibility prose is unusually precise and names IDD and ASD explicitly. The primary-care-only referral gate is itself a fact a caregiver needs told up front, and is the sort of constraint the assistant currently cannot warn about.
SOURCE_SECTION: 07_blindspots.md — (b) item 5(i)

### 35. Waypoint Centre for Mental Health Care — Family Child & Youth Mental Health Program
KIND: program
AXIS: francophone
CATCHMENT: North Simcoe and Muskoka regions (a service map is published on the page)
DISABILITY_HOOK: "Children and youth coping with mental health conditions", aged "17 years and younger" — a mental-health-condition test, NOT a disability test. Weaker than record 34.
AGES: 17 and younger
COST: not published
ROUTE: physician referral form, OR direct contact by phone/email (a family CAN make contact directly, unlike record 34). Delivered virtually via Ontario Telemedicine Network or phone, or in person at the Community Health Hub, 287 Bayshore Drive, Midland ON L4R 1L3.
URLS: https://www.waypointcentre.ca/services/family-child-youth-mental-health-program — LOADED-OK
CONTACT: 705-549-3181 x 2484 · 1-877-341-4729 x 2484 · fcyp@waypointcentre.ca · 705-526-2462
CURRENCY_EVIDENCE: live appointment scheduling and eConsult services described as available
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: In-geography children's mental health with a published age bound and two access routes, but the eligibility prose does not name disability — it needs a judgement call on whether a mental-health-condition test alone clears the disability-relevance bar. NOTE the toll-free line 1-877-341-4729 is the same number Mamaway Wiidokdaadwin publishes for free CBT self-referral (record 25), so Waypoint appears to be the delivery pipe behind Mamaway's CBT stream.
SOURCE_SECTION: 07_blindspots.md — (b) item 5(ii)

### 36. Enaahtig's Simcoe County office — contact CLOSED (upgrades record 27)
KIND: correction
AXIS: indigenous
CATCHMENT: the operator labels this office "Community Mental Health and Addictions Outreach Services - Simcoe County"
DISABILITY_HOOK: as record 27 (concurrent disorders, child/youth mental health case management)
AGES: as record 27
COST: not published
ROUTE: Intake Coordinator 705-330-4059 ext. 130 · outreachintake@enaahtig.ca
URLS: https://www.enaahtig.ca/locations — LOADED-OK
CONTACT: Community Mental Health & Addictions Outreach — Simcoe County, 334 West Street North, Orillia ON L3V 5E3 · office (705) 330-4059 · intake ext. 130 · outreachintake@enaahtig.ca · Program Manager 705-330-4049 ext. 124 · outreachpm@enaahtig.ca. Admin office & Youth Healing Lodge: 4184 Vasey Road, Victoria Harbour ON L0K 2A0 · (705) 534-3724 · youth intake ext. 256 · youthlodgeintake@enaahtig.ca. Miikanaake Justice Programme: 184 Pillsbury Dr, Midland ON L4R 2S7 · 249-388-2990.
CURRENCY_EVIDENCE: Wix pages-sitemap lastmod 2026-08-18 (the day before the sweep)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Closes the ONLY gap sub-agent A left on record 27 — it could not find a published phone number. The /locations page carries a named Simcoe County office with a street address, a direct intake extension and an intake email, and the operator's own label confirms the catchment. Record 27 should move from NEEDS-VERIFICATION to SHIP on this evidence.
SOURCE_SECTION: 07_blindspots.md — (a) Enaahtig entry, contact line
