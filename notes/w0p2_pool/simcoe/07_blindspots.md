# FINDER 07 — SIMCOE BLIND-SPOT CATEGORIES
(a) Indigenous · (b) Francophone · (c) EarlyON specialized streams · (d) Fee-for-service DS agencies

STATUS: IN PROGRESS — written early per brief, re-saved as work proceeds.

Sub-agents: A = Indigenous axis (07_sub_indigenous.md), B = Francophone axis (07_sub_francophone.md). Both `model: opus`, one level deep, no grandchildren. Their findings are merged into sections (a) and (b) below when they return.

---

## (a) INDIGENOUS-SPECIFIC SERVICES

PRE-CHECK (finder, not sub-agent): `grep -i "beausoleil|chippewas|rama|native friendship|enaahtig|métis|metis|jordan" data/local_resources.csv data/programs.csv` returns ZERO Indigenous entities anywhere in the project's data. The axis is 100% uncovered before this sweep.

*(sub-agent A results pending)*

---

## (b) THE FRANCOPHONE AXIS

PRE-CHECK (finder): the only French-language rows in `data/` are the two school boards, and BOTH are scoped to Hamilton only:
- `loc_csviamonde_specialed` — Conseil scolaire Viamonde, `serves_municipalities = Hamilton`, `service_system_region = Region-wide (Ontario peninsula / Greater Golden Horseshoe)`
- `loc_cscmonavenir_specialed` — Conseil scolaire catholique MonAvenir, `serves_municipalities = Hamilton`, `service_system_region = Region-wide (Niagara to Peterborough)`
Both rows' own notes say "REGION-WIDE (Hamilton is within territory, not Hamilton-specific)" — so if either board's territory covers Simcoe, `serves_municipalities` is a catchment UNDER-STATEMENT and a correction. Sub-agent B was briefed to settle this with evidence. No other francophone entity is carried.

*(sub-agent B results pending)*

---

## (c) EarlyON SPECIALIZED STREAMS + EARLY-INTERVENTION DELIVERY AGENCIES

### Special Needs Resourcing Collaborative (SNRC) — Simcoe County
- **What it is:** the County-convened collaborative that puts Resource Consultants, Speech-Language Pathologists and Occupational Therapists into licensed child care, EarlyON and recreation programs across Simcoe so children with special needs can take part.
- **Who runs it:** convened by County of Simcoe Children's Services (CMSM); delivered by member agencies (CLH Developmental Support Services is the named Resource Consultation deliverer, operating as SCRCS).
- **Catchment:** "collaborates with ELCC programs across Simcoe County"
- **Disability hook:** "foster inclusive environments, promote safe participation and ensure equitable access to programming for all children" — this is the County's framing; the OPERATIONAL eligibility prose sits on the delivery agency (SCRCS, below), which is the stronger row.
- **Ages:** early learning and child care age band (0 to school entry, plus before/after-school and camp)
- **Cost / value:** no fee published to families
- **How to apply:** through the child's licensed child care / EarlyON program, or directly to SCRCS
- **URLs:** https://simcoe.ca/childcare/ — LOADED-OK (names SNRC and its staffing) · https://simcoe.ca/residents/children-services/early-intervention/ — LOADED-OK · https://simcoe.ca/childcare/special-needs-resourcing/ — 404 (guessed path, does not exist)
- **Contact:** via SCRCS (below); County of Simcoe Children's Services 705-722-3132 / 1-800-263-3199
- **Currency evidence:** page live in the current simcoe.ca `page-sitemap.xml` with `lastmod` 2026-08-19; the childcare landing page currently names all three EarlyON operators and the SNRC staffing model
- **Confidence:** medium — the collaborative is real and current, but its own eligibility prose is thin; the substantive row is SCRCS
- **Modality + provenance:** simcoe.ca/childcare/ → "Special Needs Resourcing" block; then sitemap enumeration of simcoe.ca/page-sitemap.xml
- **New?** YES — nothing comparable in the inventory. Fills a gap the inventory's `smartstart_or_child_access` cell only partly touches.

### Simcoe County Resource Consultation Services (SCRCS) — delivered by CLH Developmental Support Services
- **What it is:** the county-wide Resource Consultation service — child development specialists who work alongside educators so children with special needs can be included in licensed child care, home child care, before/after-school programs, camps and approved recreation programs.
- **Who runs it:** CLH Developmental Support Services (local DS agency, already carried as an ORGANISATION — this SERVICE is not carried), operating under the SCRCS brand with its own domain and its own intake.
- **Catchment:** serves Simcoe County, with offices in Midland, Alliston, Barrie, Bradford, Collingwood and Orillia; the page states it also supports "Indigenous/Métis childcare centres off-reserve and Francophone programs" — a direct intersection with axes (a) and (b).
- **Disability hook:** Resource Consultants are "child developmental specialists who work alongside educators to support the inclusion of children with special needs in licensed child care settings."
- **Ages:** children in Early Learning and Childcare Programs, Home Childcare, Before and After School Programs, camps, and approved children's recreation programs
- **Cost / value:** no fee published to families
- **How to apply:** service request form at clhmidlandonca.formstack.com, or phone/email SCRCS directly
- **URLs:** https://www.clhmidland.on.ca/lcc/ — LOADED-OK · https://www.scrcs.ca/ — CONNECTION REFUSED (ECONNREFUSED 64.98.135.79:443) — the brand domain does not currently serve; the service itself is live on the CLH domain. **NOT a program closure** — the CLH page is current and carries the intake.
- **Contact:** 705-302-0078 / 1-888-399-8394 · info@scrcs.ca · 230 Aberdeen Blvd, Unit 9, Midland, ON L4R 5N4 — all from https://www.clhmidland.on.ca/lcc/
- **Currency evidence:** live Formstack intake form linked from the page; six named current office locations; named as the County's Resource Consultation deliverer on simcoe.ca's current Early Intervention contact list (705-302-0078 / 1-888-399-8394)
- **Confidence:** high — two independent sources (County contact list + agency's own page) name the same service and the same phone
- **Modality + provenance:** simcoe.ca/childcare/ named CLH as the Inclusion Support deliverer → followed to clhmidland.on.ca/lcc/
- **New?** YES as a service. CLH DSS is carried as an org (`loc_clh_dss`) but this child-care inclusion service, its separate SCRCS intake, its phone and its six offices are not.

### Quality Inclusive Support Services (QISS) — CLH Developmental Support Services
- **What it is:** supplemental-staffing funding paid to a licensed child care, camp or recreation program so a child with additional support needs can attend.
- **Who runs it:** CLH Developmental Support Services (the Inclusion Support Funding deliverer for the County of Simcoe)
- **Catchment:** Simcoe County licensed child care and accredited camp/recreation programs (same catchment as SCRCS)
- **Disability hook:** provides "funding to enhance their inclusive practices" through supplemental staffing for eligible licensed childcare and accredited camp/recreation programs — this is program-side funding, so the family-facing hook is indirect. FLAGGED: needs the published eligibility criteria before this can ship as a family-facing row.
- **Ages:** child care / camp / recreation age band
- **Cost / value:** funding to the PROGRAM, not to the family
- **How to apply:** the PROGRAM applies, not the family — application required
- **URLs:** https://www.clhmidland.on.ca/lcc/ — LOADED-OK
- **Contact:** 705-302-0078 / 1-888-399-8394 · info@scrcs.ca
- **Currency evidence:** current CLH child care page; named on simcoe.ca/childcare/ as Inclusion Support Funding
- **Confidence:** medium — real and current, but the family-facing eligibility prose is not published
- **Modality + provenance:** as SCRCS above
- **New?** YES

### Children's Therapy Services — Orillia Soldiers' Memorial Hospital (OSMH)
- **What it is:** the hospital-based children's therapy service for the Orillia/north-east Simcoe part of the county — occupational therapy, physiotherapy, speech, feeding, social work and psychological assessment for children.
- **Who runs it:** Orillia Soldiers' Memorial Hospital (hospital tier)
- **Catchment:** named by the County of Simcoe as the Early Intervention provider for these services alongside RVH (Barrie) — a NORTH-EAST SIMCOE / ORILLIA counterpart to RVH's Barrie service. Exact stated catchment NOT yet transcribed from OSMH's own page — flagged.
- **Disability hook:** NOT YET QUOTED from the source — the County's contact table names the services but not the eligibility. FLAGGED as the settling fact.
- **Ages:** children; "Psychological Assessment — up to school entry or age 5" per the County's services page
- **Cost / value:** not published on the County page
- **How to apply:** 705-325-2201 ext. 6753 (the County's published number for every OSMH Children's Therapy service); the County also publishes 705-558-2260 for "Children's Therapy Services, OSMH" at-a-glance
- **URLs:** https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK · https://simcoe.ca/residents/children-services/early-intervention/services/ — LOADED-OK · OSMH's own service page — NOT YET LOADED
- **Contact:** 705-325-2201 ext. 6753 and 705-558-2260, both from the County's Early Intervention contacts page
- **Currency evidence:** page live in simcoe.ca's current page-sitemap (`lastmod` 2026-08-19)
- **Confidence:** medium-high that the service exists and is current (a CMSM publishes it as its referral route); LOW on catchment and eligibility until OSMH's own page is read
- **Modality + provenance:** simcoe.ca Early Intervention contacts table
- **New?** YES — the inventory carries RVH Children's Development Services (Barrie) but NOT OSMH. Simcoe has TWO children's therapy hospital services, and only one is carried. This is the single biggest (c)-axis gap.

### Centre for Behaviour Health Sciences — Mackenzie Health (behaviour management for Simcoe children)
- **What it is:** the specialised behaviour-management service the County of Simcoe refers children to.
- **Who runs it:** Mackenzie Health (York Region hospital) — a body based OUTSIDE Simcoe whose catchment the County says includes Simcoe. IN SCOPE per the shared brief.
- **Catchment:** named by the County of Simcoe as its Behaviour Management referral for Simcoe children; the Simcoe-specific phone published is 705-728-9143 (a 705/Barrie number, i.e. a local Simcoe presence, not a York number)
- **Disability hook:** NOT YET QUOTED — flagged as the settling fact.
- **Ages:** not stated on the County page
- **Cost / value:** not stated
- **How to apply:** 705-728-9143
- **URLs:** https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK · Mackenzie Health CBHS page — NOT YET LOADED
- **Contact:** 705-728-9143 (County of Simcoe Early Intervention contacts page)
- **Currency evidence:** current County page
- **Confidence:** medium — existence and Simcoe referral route are solid; eligibility unread
- **Modality + provenance:** simcoe.ca Early Intervention contacts table
- **New?** YES — not in the inventory.

### Infant and Child Development Program (Simcoe) — delivered by EMPOWER SIMCOE
- **What it is:** the local delivery of the provincial Infant and Child Development Program for Simcoe County.
- **Who runs it:** Empower Simcoe (carried as an org; this delivery role is not recorded)
- **Catchment:** Simcoe County (County of Simcoe's own Early Intervention list)
- **Disability hook:** the provincial program's own hook (children who have or are at risk of developmental delay) — the project already carries `prog_icdp` as a PROVINCIAL program with no local delivery agent named for Simcoe.
- **Ages:** birth to school entry
- **Cost / value:** free
- **How to apply:** 705-726-9082 ext. 2281
- **URLs:** https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK
- **Contact:** 705-726-9082 ext. 2281
- **Currency evidence:** current County page
- **Confidence:** high (that Empower Simcoe is the Simcoe ICDP deliverer)
- **Modality + provenance:** simcoe.ca Early Intervention contacts table
- **New?** The PROGRAM is carried provincially (`prog_icdp`); the SIMCOE DELIVERY AGENT + phone is not. → CORRECTION / enrichment, not a new row.

### Preschool Speech and Language + Blind-Low Vision + Infant Hearing + AAC (Simcoe) — delivered by RVH Children's Development Services
- **What it is:** the four provincial early-childhood screening/therapy programs, all delivered in Simcoe by RVH.
- **Who runs it:** Royal Victoria Regional Health Centre, Children's Development Services (carried as `loc_rvh_childrens`)
- **Catchment:** Simcoe County per the County's Early Intervention list; Infant Hearing is published as "Simcoe Muskoka Parry Sound" (a WIDER catchment than the county)
- **Disability hook:** the provincial programs' own hooks; `prog_preschool_speech_language` is already carried provincially.
- **Ages:** infants and preschool
- **Cost / value:** free
- **How to apply:** 705-739-5696 / 1-800-675-1979 (one number for all four)
- **URLs:** https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK
- **Contact:** 705-739-5696 / 1-800-675-1979
- **Currency evidence:** current County page
- **Confidence:** high
- **Modality + provenance:** simcoe.ca Early Intervention contacts table
- **New?** RVH is carried; the FOUR named program roles + the toll-free intake are enrichment. Note Infant Hearing's catchment is Simcoe **Muskoka Parry Sound**, not Simcoe alone.

### FASD Initiative (Simcoe) — delivered by CATULPA
- **What it is:** the fetal-alcohol-spectrum-disorder initiative for Simcoe County.
- **Who runs it:** Catulpa Community Support Services (carried, but only in its Passport role)
- **Catchment:** Simcoe County
- **Disability hook:** FASD-specific by definition; eligibility prose NOT yet quoted from Catulpa's own page — flagged.
- **Ages:** not stated on the County page
- **Cost / value:** not stated
- **How to apply:** 705-733-3227 ext. 2515
- **URLs:** https://simcoe.ca/residents/children-services/early-intervention/contacts/ — LOADED-OK
- **Contact:** 705-733-3227 ext. 2515
- **Currency evidence:** current County page
- **Confidence:** medium
- **Modality + provenance:** simcoe.ca Early Intervention contacts table
- **New?** YES — Catulpa is carried ONLY as the Passport agency (`loc_catulpa_passport`). Its FASD, respite-south and CHAP roles are all unrecorded. That row understates the agency materially.

### EarlyON operators for Simcoe County — the three delivery agencies
- **What it is:** the County of Simcoe (CMSM) contracts EarlyON Child and Family Centre delivery to three independent agencies, each with a geographic slice.
- **Who runs it:** (1) **Empower Simcoe** — Barrie & Bradford Area; (2) **EarlyON Simcoe North** — Midland & Orillia Area; (3) **E3 Community Services** — Collingwood & Alliston Area.
- **Catchment:** as above; the County states the three are "independently operated and governed by their respective Board of Directors"
- **Disability hook:** the generic EarlyON drop-in has NO disability hook and is OUT of scope on its own. The IN-SCOPE layer is the specialized resourcing attached to these sites — i.e. SCRCS/QISS above, which the County says covers "ELCC programs across Simcoe County."
- **Ages:** children up to six and their parents/caregivers
- **Cost / value:** free drop-in
- **How to apply:** drop in
- **URLs:** https://simcoe.ca/childcare/ — LOADED-OK · https://www.empowersimcoe.ca/earlyon-child-family-centres/ — 403 (Cloudflare managed challenge; WordPress REST also challenged — a BLOCKED fetch, not a thin page) · https://www.earlyonsimcoenorth.ca/ — HubSpot-hosted, `/wp-json/` returns the site shell (NOT WordPress) · https://e3.ca/earlyon/ — not yet loaded
- **Contact:** —
- **Currency evidence:** all three named on the County's current childcare landing page
- **Confidence:** high on the three-operator structure
- **Modality + provenance:** simcoe.ca/childcare/
- **New?** Empower Simcoe and E3 are carried as orgs; **EarlyON Simcoe North is NOT carried at all** and is a distinct incorporated agency serving Midland & Orillia. Its parent organisation is still unsettled.

### Caregiver Rest & Renewal Program — County of Simcoe long-term care homes
- **What it is:** short-stay respite beds in the County's four long-term care homes so a family caregiver can get a break.
- **Who runs it:** County of Simcoe (LTC division); admission administered through Ontario Health atHome
- **Catchment:** four County homes — Simcoe Manor (Beeton), Georgian Manor (Penetanguishene), Sunset Manor (Collingwood), Trillium Manor (Orillia)
- **Disability hook:** "The person in your care must require 24-hour on-site care, assistance with daily living, and monitoring to ensure their safety and well-being." Eligibility is determined by assessment by a doctor, nurse practitioner or primary care provider.
- **Ages:** not published; LTC short-stay in Ontario is adult. **SCOPE FLAG:** the practical population skews 65+, which is out of the project's V1 bound. The eligibility prose itself is functional, not age-based, so an under-65 adult meeting it is not excluded on the page.
- **Cost / value:** "The current daily fee is $44.38", payable in full at check-in
- **How to apply:** via Ontario Health atHome — Central or North Simcoe Muskoka Short-Stay Placement Coordinator
- **URLs:** https://simcoe.ca/respite/ — LOADED-OK · https://ontariohealthathome.ca/region/north-simcoe-muskoka/ — linked, not loaded · https://ontariohealthathome.ca/region/central/ — linked, not loaded
- **Contact:** County of Simcoe (705) 735-6901 / 1-800-263-3199, from https://simcoe.ca/respite/
- **Currency evidence:** a CURRENT dated fee figure ($44.38/day) — a live fee schedule is the strongest currency evidence in the six tests
- **Confidence:** high on facts; medium on in-scope-ness because of the age skew
- **Modality + provenance:** search → simcoe.ca/respite/
- **New?** YES. **COORDINATION NOTE: this sits on simcoe.ca and the CMSM finder may also return it — dedupe at the orchestrator.**

---

## (d) FEE-FOR-SERVICE DEVELOPMENTAL SERVICES AGENCIES SERVING SIMCOE

### Support Your Way (supportyourway.ca/Simcoe) — the live successor to respiteservices.com for Simcoe
- **What it is:** the live respite / direct-support-provider matching registry for Simcoe County — where a family with Passport funding finds someone to buy services from.
- **Who runs it:** hosted for Simcoe by Catulpa Community Support Services (the Passport agency) — with Empower Simcoe named as the other Simcoe host on the respiteservices.com closure page (per the orchestrator's standing cross-area fact). **The brief asked me to verify what the live service is TODAY: it is supportyourway.ca/Simcoe, and the Simcoe coordinator is named.**
- **Catchment:** Simcoe County
- **Disability hook:** the CHAP (Community Helpers for Active Participation) Program "facilitates the connection of adults with disabilities with registered Direct Support Providers" — quoted at second hand via search result summary, NOT yet from the page itself. FLAGGED.
- **Ages:** adults (CHAP); respite listings broader
- **Cost / value:** the registry is free; the PROVIDERS are fee-for-service, paid from Passport funding
- **How to apply:** "Passport recipients interested in this service may contact the Coordinator, Angie Bridekirk, Catulpa Community Support Services directly at 705-733-3227 ext. 2235 or abridekirk@catulpa.on.ca"
- **URLs:** https://www.supportyourway.ca/Simcoe/index.aspx?ArticleID=3778&lang=en-CA — **TLS FAILURE** (`SSL routines: TLSV1_ALERT_INTERNAL_ERROR` via WebFetch; `net::ERR_SSL_PROTOCOL_ERROR` via r.jina.ai; empty body via curl --tlsv1.2). Three independent transports failed on TLS, so this is a TRANSPORT block, not a dead page — a real browser is the required method. · https://www.supportyourway.ca/Simcoe/respiteservices — same TLS failure
- **Contact:** Angie Bridekirk, Catulpa, 705-733-3227 ext. 2235, abridekirk@catulpa.on.ca
- **Currency evidence:** pending — must come from the page itself
- **Confidence:** medium pending a browser load
- **Modality + provenance:** targeted search for the Simcoe Passport purchase-of-service route
- **New?** YES — no respite-matching registry is carried for Simcoe.

*(work continuing)*
