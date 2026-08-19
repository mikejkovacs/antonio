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
*(records for axes (a) Indigenous and (b) Francophone append here from `07_sub_indigenous.md` and
`07_sub_francophone.md` when the sub-agents return)*
