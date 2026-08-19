# FINDER 06 — AGENCY SNOWBALL — County of Simcoe — findings

STATUS: COMPLETE (2026-08-19)
Method: walk each anchor's partner lists / referral pages / resource guides / funder lists, then
one level deeper on anything new. WordPress + Webflow structure enumeration first, WebSearch last.

---

## §0. THE BIGGEST THING I FOUND — a SYSTEMIC catchment defect across all 15 Simcoe rows

**Not one of the 15 Simcoe `local_resources` rows carries `Barrie` or `Orillia` in
`serves_municipalities`.** The orchestrator found this on ONE row (`loc_oh_athome_nsm`,
ORCHESTRATOR-01). It is not one row — it is **every** row.

Verified by reading `data/local_resources.csv` directly:

| resource_id | Barrie? | Orillia? |
|---|---|---|
| loc_dso_central_east | no | no |
| loc_ctn_simcoe_york | no | no |
| loc_ysan | no | no |
| loc_catulpa_passport | no | no |
| loc_empower_simcoe | no | no |
| loc_clh_dss | no | no |
| loc_e3_community | no | no |
| loc_oh_athome_nsm | no | no *(already logged as ORCHESTRATOR-01)* |
| loc_simcoe_legal_clinic | no | no |
| loc_county_simcoe_social | no | no |
| loc_cnsc_central_east | no | no |
| loc_kinark_central_east | no | no |
| loc_rvh_childrens | no | no |
| loc_community_reach | no | no |
| loc_class_south_simcoe | no | no *(correctly narrow — south Simcoe only)* |

Barrie (pop. ~150k) and Orillia (~33k) are the **first- and second-largest population centres of
the service area**. A Barrie family matches *none* of the fifteen Simcoe rows on municipality.

Four of the fifteen are legitimately narrow (`loc_class_south_simcoe`, `loc_clh_dss`,
`loc_e3_community`, `loc_community_reach`). The other eleven are county-wide bodies and the
omission is a straight defect. **Filed to `00_corrections.md` as SNOWBALL-06-A with the per-row
diff and per-row evidence.**

---

## §1. CATULPA — anchor 2. The single richest anchor. (`catulpa.on.ca`, Webflow, not WordPress)

Catulpa is carried ONLY as `loc_catulpa_passport`, a `program_administrator` row for Passport.
Its own site publishes **fourteen distinct programmes**, of which we carry one. Structure was
enumerated from the root nav (Webflow, no sitemap.xml — `/sitemap.xml` 404s), giving the full
`/programs/*` path list without a single WebSearch call.

Site currency: the Webflow build comment on every page reads
`Last Published: Wed Aug 05 2026 17:08:57 GMT+0000` — 14 days before this sweep.

### 1a. Catulpa Children's Respite Services  ← the respite question the brief set me
- **What it is:** county respite FUNDING plus respite-worker matching for families of school-age
  children with a developmental disability — the live local route after respiteservices.com closed.
- **Who runs it:** Catulpa Community Support Services (transfer-payment agency, not government).
- **Catchment:** *"available to families residing in Orillia, Midland, Collingwood, Alliston, and
  surrounding areas"* — note **Orillia named explicitly**, reinforcing §0.
- **Disability hook (quoted):** *"who have a school-age child (up to 18 years of age) with a
  confirmed diagnosis of a developmental disability (IQ below 70)"*
- **Ages:** school-age to 18. **Cost:** *"Funding is provided by the Ministry of Children,
  Community, and Social Services. There is no fee for this service."*
- **How to apply:** *"New applications are accepted on an ongoing basis"*; download the funding
  application, attach *"confirmation of diagnosis from a medical professional"*, mail to
  Catulpa, 165 Ferris Lane, Barrie ON L4M 2Y1, Attn: Children's Respite Program Coordinator.
  *"A Renewal Application and Family Respite Plan must be completed each year."*
  Waitlist prose is published: *"In some cases, funding may not be immediately available, and it
  may be necessary for you to be placed on a waitlist."*
- **THE respiteservices.com SUCCESSION FACT — published on this page, in Catulpa's own words:**
  *"As of April 1st, 2025, this site will no longer be operational. The Geneva Centre for Autism,
  which has hosted the site since its launch, has made the difficult decision to conclude its role
  in maintaining this service… If you are currently using this service through Catulpa, please
  reach out directly to the appropriate contact listed below"* —
  **Children's Services:** Whitney Moore, Children's Services Intake, Respite and Program
  Assistant, wmoore@catulpa.on.ca, (705) 733-3227 ext. 2335
  **Adult Services:** Angie Bridekirk, Direct Support Facilitator in Adult Services,
  abridekirk@catulpa.on.ca, (705) 733-3227 ext. 2235
  This is the **named human successor route** to the dead province-wide matching site. It also
  states plainly that *"respite workers are self-employed and are not pre-screened by Catulpa"* —
  an operational fact a caregiver needs and would not guess.
- **URLs:** `https://www.catulpa.on.ca/programs/childrens-respite-services` — LOADED-OK (200,
  192,699 bytes) · application PDF at `dropbox.npacit.ca` (link present, not fetched)
- **Currency:** page carries the Aug 5 2026 Webflow publish stamp; the April 1 2025 closure notice
  is still the live banner.
- **Confidence:** HIGH. **New?** yes. **Provenance:** anchor 2, Catulpa's own programme page.

### 1b. Catulpa Family Resource Program (incl. Brief Resource Service + enhanced respite funding)
- **What it is:** case management for families of school-age children with an intellectual
  disability — builds an Individual Family Service Plan, attends school case conferences, and
  **administers a second, enhanced respite funding stream**.
- **Disability hook (quoted):** *"The child/youth must have an intellectual disability and may or
  may not accompany another diagnosis, such as Autism Spectrum Disorder, Fetal Alcohol Spectrum
  Disorder"* + *"Eligibility is based on a psychological assessment with a full-scale IQ of 70 or
  below"*.
  ← **note the measured trap in reverse: this one's TITLE is generic ("Family Resource") and its
  eligibility is a hard IQ-70 gate. Title would have mis-sorted it either way.**
- **Enhanced respite (quoted):** *"Administers enhanced respite funding for children/youth who
  qualify for the Family Resource Program, as well as a respite need and a plan to use the
  funding."* — a **distinct** money stream from 1a.
- **Catchment:** *"Designated service areas: Alliston, Orillia, Midland, Collingwood, and
  surrounding areas"*. **Ages:** school-age to 18. **Cost:** free.
- **Route:** 705-735-6826 or 1-877-803-3227.
- **URLs:** `https://www.catulpa.on.ca/programs/family-resource-services` — LOADED-OK
- **Confidence:** HIGH. **New?** yes.

### 1c. Catulpa Adult Protective Service Worker (APSW) Program + APSW Resource Days
- **What it is:** voluntary one-to-one support for adults with a developmental disability living,
  or working toward living, independently — housing search, budgeting, transit skills, short-term
  emotional support, respite navigation.
- **Disability hook (quoted):** *"Adults (18 years of age and older) who have a developmental
  disability, are living independently or have an immediate goal to live independently and have
  been deemed eligible by Developmental Services of Ontario may be referred"*.
- **Catchment / sites (quoted):** *"Offices are located in Midland, Collingwood, Orillia, Barrie,
  and Alliston/Bradford."* ← **Barrie AND Orillia named in the source. Direct §0 evidence.**
- **Cost:** *"There is no fee for this service."* **Ages:** 18+.
- **Route:** referral **through DSO Central East** — (905) 953-0796 / 1-855-277-2121 /
  dsocentraleast@yssn.ca.
- **The un-guessable sub-service — APSW Resource Days:** *"Adult Protective Service Worker
  Resource Days are available to individuals who have been deemed eligible by Developmental
  Services Ontario **or have formerly received service from** the Adult Protective Service Worker
  Program… Catulpa currently hosts Adult Protective Service Worker Resource Days once per month in
  Barrie, Alliston, Collingwood, Orillia, and Midland… Adults (18 years of age and older), family
  members, and allies are welcome to attend… sessions are by appointment only."*
  Contact: Nina Page, Program Assistant, (705) 733-3227 x2232, npage@catulpa.on.ca.
  **This is a drop-in advice door for people who are NOT current clients** — exactly the kind of
  affordance a caregiver never finds, and it names Barrie and Orillia again.
- **URLs:** `https://www.catulpa.on.ca/programs/adult-protective-service-worker-program` — LOADED-OK
- **Confidence:** HIGH. **New?** yes.

### 1d. "Navigating Children's Services — Service Delivery, Eligibility, and Referrals Guide"
**A 16-page family/partner resource guide, PDF, footer-stamped `Updated May 2026`.** This is the
hospital-family-resource-guide surface type that the Toronto sweep measured as highest-yield, and
it behaved the same way here: it carries **published eligibility prose for eight programmes** in
one document.

- **URL:** `https://cdn.prod.website-files.com/68652d6595eb27fa05eed385/6a15ba057aabd8f866ed0d73__Final%20Digital%20MAY%2026_Children%27s%20Services%20Guide%20for%20Web%20(PDF)%20.pdf`
  — LOADED-OK (200, 8,583,659 bytes, `application/pdf`, 16 pages, extracted locally with `pypdf`).
- **Linked from:** the Children's Respite page and the site footer ("Children's Services Guide").
- **Catulpa's own footprint, quoted:** *"With more than 100 staff, we have offices in Alliston,
  **Barrie**, Bradford, Campbellford, Collingwood, Lindsay (City of Kawartha Lakes), Midland,
  Newmarket, **Orillia**, and Whitby."* ← the definitive §0 citation, and it also shows Catulpa's
  real reach exceeds Simcoe (Kawartha Lakes / Northumberland / Durham / York).

Programmes the guide documents with quotable eligibility (all **Catchment: Simcoe County**, all
free, all new to us):

| Programme | Quoted eligibility | Route |
|---|---|---|
| **Coordinated Service Planning** | *"Child/youth with multiple or complex needs who may not meet other service eligibility criteria"*; to 18, *"or 21 years if still in school"* | CTN 1-866-377-0286 / ctnsy.ca |
| **FASD Key Services & Supports** | *"Suspected or diagnosed with Fetal Alcohol Spectrum Disorder (FASD)"*; *"Designated service area: Simcoe County and York Region"*; to 18 (21 if in school) | CTN 1-866-377-0286 |
| **OAP Foundational Family Services** | *"Registered with the Ontario Autism Program"* + *"families who require short-term support in navigating systems, resources, funding, school supports"*; *"Services can be accessed multiple times up to the 18th birthday"* | OAPFFS@catulpa.on.ca or CTN |
| **OAP Urgent Response Services** | *"eligible children and youth with Autism who are experiencing one or more key high-risk behaviours that have developed or increased in the past 14 days"*; the ten behaviours are enumerated (aggression, property destruction, violent thinking, fire setting, harm to animals, risk of exploitation, self-injurious behaviours, suicidal thoughts or behaviours, inappropriate sexual behaviours, flight risk); *"Timeline for service is 12 weeks with no waitlist"* | CTN 1-866-377-0286 |
| **Intensive Service Coordination** | *"Children/youth up to the age of 19 with highly complex social, emotional, developmental and physical needs requiring services and/or supports that exceed present service delivery beyond the capacity of the local system"* | ISC intake line 1-705-733-3227 ext. 2294 |
| **The WrapAround Process** | *"Must be actively involved with and referred by Simcoe Muskoka Family Connexions"*; *"If family identifies as Indigenous, they or a service partner may refer"*; *"No diagnosis necessary"*; 12–18 months | via Simcoe Muskoka Family Connexions, or self-refer if Indigenous: 705-733-3227 ext. 2335 |

Two operational facts worth carrying on their own: OAP-URS has **"no waitlist"** and a hard
14-day-onset gate; and WrapAround has an **Indigenous self-referral bypass** around the child
protection gatekeeper. Neither is inferable from a programme name.

*(CAPC / MotherCare / Baby Steps / Next Step are also in the guide but are income-gated
0–6 parenting programmes with NO disability hook — OUT OF SCOPE, noted per the brief.)*

### 1e. Catulpa's partner-links page — the snowball payload
`https://www.catulpa.on.ca/faq-partner-links` — LOADED-OK. A long curated index under headings
*Adult Services · Children's Services · Community Information · FASD · Funding Programs ·
Immigrant and Newcomers Services · Inclusive Recreation Options*. **A partner list is a name, not
eligibility** — everything harvested here is carried below at the confidence its OWN page
supports, and marked NEEDS-VERIFICATION where I could not open that page.

⚠ **Freshness caveat I am flagging honestly:** the top of this page is COVID-era (2020 links,
"Temporary Changes"), so the page itself is stale even though the site republished 2026-08-05.
The org NAMES on it are still the right leads; the LINKS are not evidence of current operation.

Named on it and **NOT carried by us** (each pursued below):
Deaf Access Simcoe Muskoka · Simcoe Community Services · Community Living Huronia · Camphill ·
Christian Horizons · CMHA (Simcoe County) · Catholic Family Services of Simcoe County ·
New Path Youth and Family Services · Mikey's Place for Autism Resource Centre ·
Centre for Behavioural Health Sciences – Barrie · Simcoe Muskoka Family Connexions ·
Alliance Youth Services Inc. · Down Syndrome Association of Simcoe County ·
Autism Ontario Simcoe County · Enaahtig Healing Lodge · Barrie Native Friendship Centre ·
Georgian Bay Native Friendship Centre · Borden Family Resource Centre · The Gilbert Centre ·
Stevenson Memorial Hospital · Orillia Soldiers' Memorial Hospital · Information Barrie ·
Information Orillia · Information South Simcoe · Boys and Girls Club of Midland ·
Blooming Acres · Stonegate Farms Therapeutic Riding · Innisfil Snow Dogs ·
Elmvale Bears Sledge Hockey · Barrie Minor Hockey Special Needs Division ·
New Strides Day Camp · YMCA of Simcoe Muskoka

*(Out of scope from the same list and noted so the critic can see I read them: Ontario/Canada-wide
funders — Easter Seals, Jumpstart, KidSport, AMICI, Kids in Camp, Chai Lifeline, Holland Bloorview
Family Support Fund, Jennifer Ashley Foundation, Ontario Federation for Cerebral Palsy Activity
Funding, Kerry's Place Respite Flex Funding — the province-wide funder register is a standing
built fact. Provincial umbrellas — OACL, OASIS, OPADD, FASD ONE, ParaSport ON — are not local
delivery agents. Out-of-area camps are not Simcoe entities.)*

### 1f. Catulpa — other structural facts
- **Fee posture, quoted:** *"Is there a cost for your service? No, there is no cost for any of our
  services."*
- **What Catulpa is NOT, quoted** — useful negative routing: *"Do you have Group Homes or Day
  Programs? No, we don't but we work closely with agencies that do provide these services for
  people with developmental and physical disabilities."* A caregiver asking Catulpa for a day
  programme must be routed elsewhere.
- **Waitlists, quoted:** *"Some of our programs do have wait lists… we will try to help you on a
  short-term basis if you can't wait. Call Catulpa for more information at (705) 733-3227."*
- **Funders:** MCCSS · Public Health Agency of Canada · **County of Simcoe**
  (`/our-funders` — LOADED-OK). The County-of-Simcoe funding line is a lead for the anchor-14
  grantee list.
- Board catchment, quoted: *"Individuals residing in the County of Simcoe or the Region of York"*.

---

*(further anchors below — file is being re-saved as the hunt proceeds)*

---

## §2. DEAF ACCESS SIMCOE MUSKOKA — closes a gap flagged since the Toronto sweep

**"NO Deaf-serving org is carried for ANY of our six areas"** was the standing gap. **Simcoe's is
live, Barrie-based, and reached by snowball from Catulpa's Adult Services partner list.**

- **What it is:** community-based non-profit providing counselling, service coordination, ASL-English
  interpreting and employment support to deaf, deafened and hard-of-hearing people and their families.
- **Who runs it:** Deaf Access Simcoe Muskoka (independent non-profit). **Charitable No: 11896 5771 RR0001**
  — published in the site footer, an independently checkable registry identifier.
- **Catchment (its own words):** *"individuals with adaptive communication needs, and their families
  from across the region"*; service pages say *"in Simcoe County and Muskoka"* and *"throughout
  Simcoe County and Muskoka"* (repeated on both the CSS and interpreting pages).
- **Disability hook (quoted):** *"Our community is made up of those who are culturally Deaf, deaf or
  hard of hearing, those experiencing sudden or progressive loss of hearing or speech, individuals
  with adaptive communication needs, and their families."*
- **URLs:** `https://www.deafaccess.ca/` — LOADED-OK (200) · `/community-support-services/` ·
  `/employment-services/` · `/interpreting-notetaking/` · `/about-us/` · `/contact/` ·
  `/outreach-education/` · `/sign-language-courses/` — **all LOADED-OK (200)**.
  Structure enumerated from `sitemap_index.xml` (200) — Yoast, `lastmod 2026-03-31`. Its
  `/wp-json/wp/v2/pages` route returns `rest_no_route` (404) — the REST route is disabled, so the
  sitemap was the enumeration path. *(Recording the negative so nobody re-probes it.)*
- **Contact:** (705) 728-3577 · **TTY: (705) 728-3599** · F: (705) 728-7613 · info@deafaccess.ca
  · 11 Victoria Street, Suite 214, Barrie, Ontario L4N 6T3 (footer, every page).
  ⚠ **Discrepancy to resolve before shipping:** the FRENCH footer on the same pages gives a
  *different* address — *20 Anne St. South, Unit 9, Barrie, Ontario L4N 2C6* — same phones. One of
  the two is stale. **Do not ship an address without a phone check.** Logged to the phone ledger.
- **Currency evidence:** homepage carries *"Community Picnic – Saturday, June 6, 2026"* posted
  *"Sari Russell, 31 March, 2026"*; sitemap `lastmod` 2026-03-31.
- **Confidence:** HIGH on the org and its services; MEDIUM on the address (see discrepancy).
- **Provenance:** anchor 2 (Catulpa) → `/faq-partner-links` → *Adult Services* → "Deaf Access
  Simcoe Muskoka". **Not reachable by directory search — exactly the modality's signature.**

Three separately-shippable services, each with its own quoted scope:

**2a. Community Support Services (CSS)** — *"Our Community Support Services counsellors support
teens and adults living with hearing loss, and their families in Simcoe County and Muskoka."*
Staff *"are fluent in American Sign Language, English and French"*. Includes *"LITERACY support,
including filling out forms and applications"*, *"Short-term COUNSELLING, crisis intervention and
referrals"*, *"COORDINATION of complex services"*, *"ADVOCACY for individuals"*. And the
dual-disability line that makes it matter to us: *"Specialized services can be made available to
meet the needs of individuals with hearing loss and additional considerations (developmental,
behavioural, adaptive communication), including support to their families and/or caregivers."*
**Ages: teens and adults.** *(A "Programs for Seniors" page also exists — 65+, OUT OF SCOPE, noted.)*

**2b. Employment Services** — *"consultants specialize in working with individuals who have
identified hearing loss as a barrier to finding or maintaining employment."* **Carries a
device-funding function we would otherwise miss:** *"Obtain FUNDING to purchase necessary
assistive hearing and/or visual alerting devices (including hearing aids and cochlear implant
processors), interpreting or notetaking services."* Also job coaching, accommodation advocacy,
employer prescreening.

**2c. ASL–English Interpreting (incl. EMERGENCY interpreting)** — *"Our qualified, professional
Interpreters provide communication access in a variety of settings throughout Simcoe County and
Muskoka."* Medical/mental-health interpreting *"for hospitals, medical clinics and in-home care"*,
with *"male/female interpreter selections, and interpreter consistency for ongoing care"*.
**Emergency stream, defined in the source:** *"A sudden and unforeseen crisis that requires
immediate attention"* — hospital emergency visits, after-hours urgent medical clinic visits, crisis
centre visits, shelter admissions, police/fire/ambulance interactions, child welfare occurrences.
Sign-language classes for employers are explicitly *"(fee for service)"*.

---

## §3. SIMCOE COUNTY RESOURCE CONSULTATION SERVICES (SCRCS) — county-wide childcare inclusion

Reached by snowball from anchor 3 (CLH), whose page index exposed an `/scrcs` section.

- **What it is:** child developmental specialists embedded in licensed child care, camps and
  approved recreation programs so a child with special needs can be included.
- **Who runs it:** *"SCRCS is a program of CLH Developmental Support Services"* — but it operates
  county-wide under its own name, phone and brand, which is why it is invisible if you only carry
  CLH as a north-Simcoe provider.
- **Catchment (quoted):** *"in licensed Before and After school programs in **Simcoe County**"*;
  **offices Midland, Alliston, Barrie, Bradford** ← more §0 evidence (Barrie).
- **Disability hook (quoted):** *"support the inclusion of children with special needs in licensed
  child care settings, including home childcare, camps and approved children's recreation programs"*.
- **COST (quoted):** *"at no additional cost to parents/guardians"*.
- **What it actually does (quoted):** *"providing childcare educators with program adaptation
  strategies; professional learning experiences; developing individual program plans; conducting
  developmental screens; providing referrals to community agencies; providing information and
  resources for parents; and, obtaining specialized equipment as required."*
  ← **"obtaining specialized equipment as required"** is an equipment route a caregiver would never
  guess sits inside a childcare programme.
- **Dose (quoted):** *"Child-specific consultation is tailored to address the unique goals of each
  child, offering **up to six visits over a 4 to 6-week period**."*
- **Equity streams (quoted):** *"Francophone and Indigenous Resource Consultants are available to
  provide cultural supports within the scope of Resource Consultation services."*
- **URLs:** `https://www.clhmidland.on.ca/scrcs` — LOADED-OK (200; wp-json `modified` **2026-04-30**).
  ⚠ `https://scrcs.ca/` — **DNS/connect FAILURE** (`Failed to connect to scrcs.ca port 443`). The
  email `info@scrcs.ca` on the live page implies the domain exists for mail. **I am NOT calling
  scrcs.ca dead** (measured rule: a failed domain probe is not a death certificate) — the programme
  is demonstrably live on CLH's own site with an April 2026 modified date. Flagged for a phone check.
- **Contact:** 230 Aberdeen Blvd, Unit 9, Midland, Ontario L4R 5N4 · 705-302-0078 ·
  1-888-399-8394 · info@scrcs.ca (all from the `/scrcs` page).
- **Confidence:** HIGH on the programme, MEDIUM on the standalone domain. **New?** yes.

---

## §4. CLH DEVELOPMENTAL SUPPORT SERVICES (anchor 3) — five uncarried programmes

`clhmidland.on.ca` is WordPress; the full page index came from
`/wp-json/wp/v2/pages?per_page=100&_fields=title,link,modified` (200) — no WebSearch spent.
Home `modified` **2026-08-12**, a week before this sweep.

**4a. Supported Employment Program (SEP)** — *"assists individuals 18 years of age and older who
have developmental support needs to explore different careers and develop the necessary skills to
be successfully employed."* Includes *"One-on-one job site co-ops with one of our job coaches"* and
*"Certificate training in WHIMIS, Worker Health and Safety, and Accessibility for Ontarians with
Disabilities Act."* **Route:** *"These services are accessed through Developmental Services Ontario
(1-855-277-2121)."* — `/adult-services/supported-employment-program-sep` LOADED-OK.
**This is a supported-employment agency serving Simcoe, which the brief asked me to hunt.**

**4b. Host Family Provider (HFP)** — a residential option that is neither a group home nor SIL:
*"The Host Family provides an accommodation option for adults with developmental support needs who,
for a variety of reasons, cannot or choose not to live with their family… designed to enable a
person to live as an integral member of an alternative family setting and is supported by an
approved Host Family."* *"All placements are monitored and supervised by designated CLH DSS staff."*
— `/adult-services/family-home-program` LOADED-OK. **A distinct housing modality we carry nowhere.**

**4c. Community Participation Supports (CPS)** — the adult day programme the brief asked for:
*"offered Monday to Friday to individuals living in the **Midland, Penetanguishene, Tiny, and Tay**
area."* Route via DSO 1-855-277-2121. — `/adult-services/community-participation-supports` LOADED-OK.
**Contains a county-wide sub-find:** *"**MY Day, MY Way Virtual Calendar** — Agencies throughout
the Simcoe County region have come together to offer virtual programs Monday to Friday. Each day,
virtual activities are available for individuals to learn, grow, and expand their social circle."*
← a **cross-agency, county-wide virtual day programme**, named nowhere else I looked.

**4d. Summer TAY Camp** — *"Summer TAY Camp is run during the months of July and August for teens
with developmental support needs between the ages of **14-25**. This camp is facilitated by CLH
Developmental Support Services staff and is **fully funded by CLH Foundation through "camp card"
donations**."* — `/youth-services/teen-camp` LOADED-OK (`modified` 2025-05-27).
**A free camp with a charity-funded cost structure and an unusual 14–25 age band that straddles the
18 transition.** Exactly the kind of row a family never finds.

**4e. Supported Living Homes (SLH) / Supported Independent Living (SIL) / Transitional Age Youth
Group / Entry to School / Licensed Childcare Resources** — all present in the page index with
2025–2026 `modified` dates. **NEEDS-VERIFICATION**: I enumerated them but did not open each, so I
am not quoting eligibility for them. Named honestly rather than inflated.

---

## §5. CLASS (anchor 4) — the Passages FEE-FOR-SERVICE programme

`class.on.ca` WordPress index via wp-json (200). `/services/fee-for-service` LOADED-OK,
`modified` **2025-11-24**; site news `modified` 2026-08-17.

- **What it is:** **Passages**, a fee-for-service day/skills programme families buy directly —
  the natural destination for Passport dollars, and a real answer to "what can my adult child do
  during the day if they have no allocated funding".
- **Disability hook (quoted):** *"Passages Program is a fee for service program that supports
  people with an **intellectual disability** to build on strengths and interests by exploring
  meaningful opportunities in the community. It focuses on independence, social skills, employment,
  volunteering and recreational activities."*
- **Ages (quoted):** *"offered for both adults and youth"*.
- **COST — quoted, and important because it is a RULE rather than a number:**
  *"Fee for Service programs mean that people can access and pay for programs and supports directly
  from a service provider such as CLASS as required. **Fees an Agency charges will vary based on the
  needs of people supported at the time of their intake meeting** with a specific Agency. Rates with
  a Non-Profit Agency can vary depending on the needs of people supported and group sizes. **Staff
  ratios can vary greatly for each person and will also have a bearing on cost.**"* and
  *"**Fees are based on level of support required.**"*
  → **No published price. That is itself the shippable fact** — a caregiver must go to an intake
  meeting to learn the cost. Do not invent a number.
- **Named courses (quoted):** *"Facilitating Youth Involvement (FYI) · Relationship group ·
  Internet safety · Home alone course · Ethics of touch workshop · Connections (youth transitions) ·
  Behaviour management"*.
- **Also on the page:** a **Rec Desk** community activity calendar with paid classes and a login
  ( *"If you wish to sign-up for these paid classes please reach out to us"* ), and a separate
  **Employment Supports Program**.
- **Snowball lead named here:** *"Access to the **Centre for Behaviour Health Sciences** if
  required"* — CBHS is also named on Catulpa's partner list. Two independent anchors name it and we
  carry nothing like it. **NEEDS-VERIFICATION** (`cbhs.ca` and `cbhsbarrie.ca` both fail DNS).
- **Confidence:** HIGH. **New?** yes.

---

## §6. YSAN (anchor 13) — the provider roster, and a regional body serving Simcoe from outside

`ysanetwork.ca/providers/` — LOADED-OK, wp-json `modified` **2026-06-30**. Ten-agency roster read
in full. Network-wide cost rule, quoted: *"Services are available to all children and youth with
Autism Spectrum Disorder (ASD) registered in the Ontario Autism Program (OAP) at **no cost**."*

**The find: MACKENZIE HEALTH delivers autism services INTO Simcoe on a dedicated Simcoe line.**
- Quoted: *"Mackenzie Health has been delivering autism services in Ontario for more than 40 years…
  Our highly qualified team consists of Registered Behaviour Analysts, program coordinators,
  consultants/senior therapists, and instructor therapists."*
- **Catchment as YSAN publishes it: "York Region and Simcoe County"**, with **two separate phone
  numbers — York: 1-888-557-5550 · Simcoe: 1-888-577-6955.**
- **We carry no Mackenzie Health row at all.** It is a body based outside the area whose catchment
  includes it — **explicitly in scope** per the brief. It is named in `loc_ysan`'s `notes` prose but
  that is not a row, and the dedicated Simcoe intake number is not recorded anywhere.
- **Confidence:** HIGH that it serves Simcoe (YSAN is the coordinated-access network itself, and
  publishes a Simcoe-specific number). MEDIUM on which specific OAP streams — I did not open
  Mackenzie Health's own site. **NEEDS-VERIFICATION on stream detail; the Simcoe phone is solid.**

Roster cross-check against what we carry: Catulpa ✓, CTN ✓, CLH ✓, Empower Simcoe ✓, Kerry's Place ✓
(York-scoped), Kinark ✓, RVH ✓, YSSN ✓ — **Mackenzie Health ✗ (not carried)** and **Oak Valley
Health ✗** (Oak Valley's Child Development Programs is published as **York Region only**, so it is
correctly out of Simcoe scope — recording the negative so nobody re-hunts it).

Catulpa's roster entry also restates its footprint: *"Currently extending support and services in
The County of Simcoe, York Region, Durham Region, City of Kawartha Lakes, Haliburton, Peterborough
and Northumberland Counties… offices in Alliston, **Barrie**, Campbellford, Collingwood, Lindsay,
Midland, Newmarket, **Orillia** and Whitby."* — a THIRD independent citation for §0.

---

## §7. E3 (anchor 5) — a soft-404 that is NOT a dead programme

`e3.ca` wp-json index (200) lists a page titled **"Respite"** at `https://e3.ca/respite/`
(`modified` 2025-10-01). **Fetching it returns 200 but serves the HOMEPAGE body**, not respite
content. Per method finding 1 and the bare-200 rule, **I am recording this as a soft-404 / content
gap, NOT as "E3 respite ended."** The page object still exists in the CMS with an Oct-2025 modified
date. Someone with browser access should re-open it; it is a live lead, not a death.

E3's own scope, quoted from the served page: *"E3 Community Services is a non-profit, registered
charitable organization proudly serving Simcoe County… people of all abilities, both adults and
children… **Collingwood, Wasaga Beach, Stayner, and the surrounding areas of South Georgian Bay**"*
and *"dedicated to empowering people with **developmental disabilities**"*. Footer `© 2026`.
Its index also exposes `/supported-independent-living/`, `/community-access/`, `/earlyon/`,
`/additional-resources/`, `/registration/` and a **Collingwood ReUse Centre** — all enumerated,
none opened. **NEEDS-VERIFICATION, named honestly.**

---

## §8. COMMUNITY LEGAL CLINIC (anchor 10) — its referral list yields ODSP/OW office geography

`/community/community-resources/` — LOADED-OK. ⚠ **Freshness caveat: wp-json `modified`
2018-08-13.** Everything below is therefore **NEEDS-VERIFICATION on the address**, though the
*existence* of these offices is not in doubt.

- **ODSP offices serving Simcoe** — we carry an ODSP office row for Halton
  (`loc_odsp_burlington_office`) and **none for Simcoe**:
  **Barrie** — 34 Simcoe Street, Barrie ON L4N 6T4 · Tel (705) 737-1311 · Toll-free 1-800-461-7551
  · **TDD/TTY (705) 737-9601** · Fax (705) 737-4197
  **Orillia** — Unit 8 – 425 West Street North, PO Box 98, Orillia ON L3V 6H9 · (705) 325-7408 ·
  Toll-free 1-800-565-9871 · TTY (705) 325-3887
- **Ontario Works offices — six locations, one phone (705) 722-3132 for all:** Midhurst
  (administration, 1110 Hwy 26 West), **Barrie** (136 Bayfield St, 4th Floor), **Orillia**
  (50 Andrew St S, 2nd Floor), Alliston (46 Wellington St), Collingwood (186 Hurontario St Unit 1),
  Midland (334 King St Unit 3). We carry `loc_county_simcoe_social` with only the Midhurst address.
  **The five service-counter locations are a genuine addition** — and two of them are Barrie and
  Orillia (§0 again).
- **Housing Resource Centres** — Tel (705) 739-0485; locations **North Orillia** (35 West Street),
  **Collingwood** (105-115 Hurontario Street), **Midland** (522 Elizabeth Street).
  ⚠ *35 West Street, Orillia is also Empower Simcoe's published Orillia address* — the two may be
  co-located or the record may be stale. Flagged, not asserted.
- The clinic's own `/services/who-is-eligible/` page exists (`modified` 2018-09-12) — enumerated,
  not opened.

---

## §9. DSO CENTRAL EAST (anchor 11) — catchment confirmed from the DSO's own page

`https://www.dsontario.ca/agencies/dso-central-east` — LOADED-OK. DSO CER publishes its own
service area as: **"Port Severn · York · Kawartha Lakes · Simcoe · Peterborough · Northumberland ·
Haliburton · Durham"** — i.e. **Simcoe entire**, not a subset. Administered by YSSN; funded by
MCCSS; found in compliance with O. Reg. 299/10 under SIPDDA. Main office 240 Edward St., Unit 3,
Aurora L4G 3S9 · 1-855-277-2121 / 905-953-0796 · **TTY 905-898-1609** · dsocentraleast@yssn.ca ·
office hours Mon–Fri 8:30–4:30.
The **TTY number and the office hours are not in our row**; the eight-area catchment is direct
support for the §0 correction on `loc_dso_central_east`.
The page also advertises a **"DSO Housing Toolkit"** and a **transition-planning** resource set —
enumerated, not opened; NEEDS-VERIFICATION.

## §10. COMMUNITY NETWORKS OF SPECIALIZED CARE — CENTRAL EAST (anchor 12)

`community-networks.ca/about-us/` — LOADED-OK. Mandate quoted: *"to provide direct complex
coordination to adults with developmental disabilities with high supports and complex care needs,
or who require appropriate diversion from the Justice System"*. Two named functions our row does
not spell out: **"Complex Support Coordination and Health Care Facilitation"** and **"Dual
Diagnosis Justice Case Management"** — *"Cross-sector coordination support to divert people with a
developmental disability or dual diagnosis in conflict with the law"*. Also *"provincial
coordination of videoconferencing and French Language specialized resources"*.
**A justice-diversion route for a dually-diagnosed adult is a high-stakes thing to be able to name.**
`/wp-json/wp/v2/pages` returned a shape my parser rejected — re-probe needed; the HTML loaded fine.

---

## §11. CTNSY (anchor 7) — the richest single anchor after Catulpa

`ctnsy.ca` is **ASP.NET, not WordPress** — `/wp-json` n/a and `/sitemap.xml` 404s. Structure was
enumerated from the root nav's `.aspx` link set. *(Recording this so nobody wastes probes: the two
obvious guesses `/partners` and `/about-us` both 404; the real paths are `/Our-Partners.aspx` and
`/About-Us.aspx` — the same "guessed paths fail where enumeration succeeds" lesson as Empower Simcoe.)*
Currency: the site-wide events panel lists sessions dated **August 20, 2026**.

### 11a. CTN Equipment Loan Program — the equipment cupboard the brief asked for
**The eligibility clause is the whole point:** *"Recreation equipment can be borrowed for two weeks
by families living in **Simcoe County or York Region** who have kids and youth with disabilities or
developmental needs, **regardless of CTN status**."* — **a family does NOT have to be a CTN client.**

Three tiers, three loan periods, three different gates:
| tier | period | gate |
|---|---|---|
| Recreation | 2 weeks | any Simcoe/York family with a disabled child, **regardless of CTN status**; email `equipment@ctnsy.ca` |
| Therapy | up to 12 weeks | *"families who are actively receiving OT/PT services through CTN"* |
| Complex clinical | **up to one year** | *"families of kids and youth who receive OT/PT services through CTN"* |

Named inventory: Hippocampe · Snow Coach · sledges for adapted skating and hockey · Polar Ski Sets ·
adapted bikes and adult trikes · Stab Fixe bike wheel stabiliser · Freewheel for manual wheelchairs ·
We Carry Kevan backpack · The Overcomer · GRIT Freedom Chair · **Mobi-Chair floating wheelchair** ·
adapted bath seats · therapy balls · GoTo Vinyl Seat · Movin' Sit cushions · Hokki stools ·
**walkers, wheelchairs, standers, adapted chairs**. Plus an *"Indigo Love of Reading Book Library"*.
**Stored and picked up at "our Barrie and Richmond Hill sites"** — §0 again.
- `https://www.ctnsy.ca/Program-Services/Equipment-Loan-Program.aspx` — LOADED-OK
- **Confidence:** HIGH. **New?** yes.

### 11b. CTN Family Fund — a local hardship fund with a non-obvious route
- **Quoted:** *"The CTN Family Fund helps address some of these pressures by providing modest,
  financial support for essential needs not fully funded through other sources. Support may be used
  for items such as **transportation to appointments, therapeutic or safety equipment and some
  medications**."*
- **THE OPERATIONAL FACT: the family cannot self-apply.** *"If you are a family that would like to
  apply for support from the CTN Family Fund, please **talk with one of your current service
  providers**."* Providers apply via the Family Fund Policy and Application Form on the Network Hub.
  A caregiver told only "there is a fund" would try to apply directly and fail.
- Registered charity **830649141RR001**; `CTNfamilyfund@ctnsy.ca`; 13175 Yonge St., Richmond Hill.
- Amount is *"modest"* and *"limited"* and is **never quantified — do not invent a figure.**
- `https://www.ctnsy.ca/About-Us/CTN-Family-Fund.aspx` — LOADED-OK. **Confidence:** HIGH. **New?** yes.

### 11c. CTN partner roster — resolves the CBHS lead
`/Our-Partners.aspx` — LOADED-OK. **The payoff: "Mackenzie Health, Centre for Behaviour Health
Sciences."** Catulpa's partner list and CLASS's fee-for-service page each name a "Centre for
Behaviour Health Sciences" with no address, and `cbhs.ca`/`cbhsbarrie.ca` both fail DNS. **CTN's
roster resolves it — CBHS is part of Mackenzie Health**, the same body YSAN publishes with a
dedicated Simcoe line. Two anchors raised the lead; a third closed it. That is the modality working.

Also named and **not carried**: **Orillia Soldiers' Memorial Hospital, Children's Therapy Services**
(in Orillia) · **Barrie Paediatric Associates** · **Orillia Paediatric Teaching Associates** — all
three in the two cities our rows exclude. **NEEDS-VERIFICATION** — a roster entry is a name, and I
did not open their own pages.
Probable private clinics, flagged for a scope call rather than guessed at: 1to1 Rehab · Boomerang
Health · Closing the Gap Healthcare · RNS Health Care Services · Speech Specialists · The Speech
Clinic · Monarch House. York-side or out-of-area: KidsAbility · Southlake · Oak Valley · York
Region EIS · York Catholic DSB · ErinoakKids (carried elsewhere).

### 11d. CTN "Financial Support" index — mostly a useful NEGATIVE
`/Online-Resource-Centre/Financial-Support.aspx` — LOADED-OK. The great majority of what the local
children's network tells families about money **we already carry** (ADP, ACSD, SSAH, DSO, DTC, CDB,
RDSP, MODC Home and Vehicle Modification, Easter Seals, Autism Ontario reimbursement funds, Ontario
Electricity Support, Hydro One Low Income). **That is a coverage confirmation worth recording.**
**The one discrepancy: it lists "Recreation Subsidy- City of Barrie".** We carry recreation fee
assistance for Collingwood, Tiny and Oro-Medonte and **nothing for Barrie** — the largest city in
the area. Flagged for whoever owns barrie.ca; I am not claiming the row.
Unfamiliar funders to check against the register: Noah's Club House · Glowing Heart Charity ·
Waves of Change for Autism · Dayforce Cares.

---

## §12. ONTARIO HEALTH atHOME NSM (anchor 15) — current wait-time and waitlist DATA

Enumerated from `ontariohealthathome.ca/wp-json/wp/v2/pages?per_page=100` (200).

**12a. NSM wait times and waitlists — dated June 30, 2026.**
`/region/north-simcoe-muskoka/nsm-waitlists/` — LOADED-OK (`modified` 2025-10-22; the DATA on it is
stamped **June 30, 2026**).
- Percentage of **NSM** patients receiving care within five days: **Nursing 94.5% · Personal support
  for patients with complex needs 92.6%.**
- **Number of NSM patients on a waitlist as of June 30, 2026: Nursing 0 · Nutritional Services 0 ·
  Occupational Therapy 15 · Personal Support Services 42 · Physiotherapy 0 · Social Work 0 ·
  Speech-Language Pathology 0.**
- The service standard, quoted: *"the ministries of Health and Long-Term Care introduced a measure
  for access to timely care – a five-day wait time for home nursing visits and personal support
  visits for patients with complex care needs."*
- **This is exactly the kind of concrete, dated, locally-scoped operational fact a caregiver cannot
  get anywhere else**, and it attaches to a row we already carry. NSM's waitlists are strikingly
  short next to neighbouring regions (HNHB has 565 waiting for OT; Champlain 1,681 for physio).

**12b. Adult Day Programs — an ABI hook, via a body we already carry.**
`/supportive-living/adult-day-programs/` — LOADED-OK. Quoted: *"Adult day programs provide a
partial or full day of supervised programming in a community group setting, outside the home for
adults who are living in the community, including those with Alzheimer's disease and other related
dementias, and **physical disabilities**. **Some programs are also designed for those recovering
from stroke or brain injury.**"* Benefit framing names caregivers directly: *"offer **respite for
families and caregivers** to avoid caregiver burden and enjoy a break."* Eligibility begins
*"live at home… are having difficulty with daily living activities… would benefit from a small
group, social, recreational and supportive atmos[phere]"*.
- **This is the closest thing to an ABI service route I found**, and it arrives through a body we
  already carry rather than through a dedicated ABI provider. **The dedicated Simcoe ABI provider
  remains UNFOUND by me** — see the hunt record; I handed it to sub-agent B rather than leave it.
- OH atHome's nav also exposes **Assisted Living · Supportive Housing · School Health Support
  Services** (`modified` 2026-04-28) — enumerated, not opened. NEEDS-VERIFICATION.

---

## §13. SUB-AGENT B — the named-org verification pass (SPAWNED SUCCESSFULLY, not refused)

Dispatched against the organisations Catulpa's and CLASS's partner lists NAMED but did not qualify.
**Both my sub-agents spawned without a concurrency refusal** — recording that explicitly, since a
sibling finder had both requests refused and the critic needs to tell "swept and empty" from
"unswept because I could not spawn". Sub-agent B used 6 WebSearch calls of a ~200 agent-tree ceiling
and did **not** run out.

### 13a. ⭐ BRAIN INJURY SERVICES MUSKOKA SIMCOE — fills a category we carry for ZERO areas
**I verified the category claim against `data/` myself rather than taking it on trust:** grepping
`local_resources.csv` and `programs.csv` for `brain injury|acquired brain` returns **two rows, and
neither is an ABI provider** — `loc_pace_independent_living` (Toronto attendant care, mentions
neurological conditions) and `loc_cota` (Toronto, lists brain injury among several populations).
**There is no dedicated ABI provider for any of our six areas.** This closes that.

- **Eligibility, quoted:** *"Primary diagnosis of an Acquired Brain Injury (ABI) with medical
  documentation · Between 16 and 65 years of age… · Reside in Simcoe Muskoka."*
  ← **note the age band is 16–65, which sits exactly inside our 0–65 population bound.**
- **Cost:** free — *"funded through Ontario Health Central Region"*. MOH-funded since 1992.
- **Where:** day programmes in **Barrie, Orillia, Collingwood and Midland** — §0 evidence again.
- **Route:** self-referral accepted. It also fronts a single-door **NSM ABI Collaborative**
  (System Navigator **705-734-2178 ext 228**) spanning Ontario Health atHome, York-Simcoe Brain
  Injury Services and March of Dimes.
- `braininjuryservices.ca` — LOADED-OK per sub-agent B.
- ⚠ **Address conflict on its own site:** `/contact-us` says 121 Wellington St W, `/faq` says
  21 Essa Rd. **Ship phone and email, omit the street, or phone.** Logged to the ledger.
- **Confidence:** HIGH on the service and eligibility; MEDIUM on the address.

**Verified absence, refuted cleanly:** `abinetwork.ca` resolves but is the **Toronto** ABI Network,
hosted at UHN, mission scoped to *"the Greater Toronto Area"* — **out of catchment for Simcoe.**
A domain that resolves is not a local service. Its directory does, however, hand us the ABI
analogues for our other areas: **BIAPH (Peel & Halton) · BIAYR (York) · BIAD (Durham) ·
BIST (Toronto) · OBIA 1-800-263-5404** — a cross-area lead worth passing on.

### 13b. CNIB Community Hub Barrie — the blind/low-vision gap, partially closed
Same category check, same result: grepping for `cnib|low vision|blindness` returns
`loc_cela` (print disability, national) and `loc_canadian_helen_keller_centre` (deafblind, Toronto).
**No blind/low-vision serving org for any area.**
- Catchment *"Muskoka and Simcoe"*; eligibility *"People impacted by blindness and low vision, and
  their families"*; free; **90 Collier St Unit 5, Barrie**.
- ⚠ **Directory-sourced, not read off cnib.ca** — the record is nsmhealthline's (Ontario Health
  atHome-operated, updated 2025-09-24). **NEEDS-VERIFICATION against CNIB's own page before shipping.**
- ⚠ **And it only half-closes the gap:** sub-agent B found **no Vision Loss Rehabilitation Canada
  site for Simcoe**. CNIB does peer and community support; **VLRC does the OHIP-funded rehab**.
  Shipping CNIB alone tells half the story. Flagged, not papered over.

### 13c. CMHA Simcoe County Branch — ship-ready WITH a catchment trap
Four programmes with quoted eligibility. **The caveat is the important part:** CMHA's national
branch list names a **separate "York Region and South Simcoe Branch"**, and CMHA Simcoe County
Branch's own ACT Team eligibility covers only *"Barrie, Collingwood, Orillia, Midland and Penetang"*.
**A naive county-wide CMHA row would misroute south-Simcoe families.** Its supportive-housing row
also carries a capability gate of exactly the shape the measured trap warns about —
*"able to manage your self-care with some supervision"* — i.e. the eligibility prose excludes people
the programme's name would seem to include.

### 13d. Down Syndrome Association of Simcoe County (dsasc.ca) — real cash bursaries. Ship-ready.
### 13e. Camphill Communities Ontario — sits in **Essa Township (Angus)** and Barrie
Not the fee-based private residential I suspected: an accredited MCCSS-sector agency, access **via
DSO** per its own resources page. **Cost is unpublished** — ship *"access via DSO; costs not
published"* rather than asserting free.
### 13f. New Path Youth and Family Services — the CYMH **Lead Agency** for Simcoe County
Borderline on our bar: gated on mental-health need, **not** on disability, with no named disability
or complex-needs stream. **Recommend shipping as the child-and-youth-mental-health lead-agency
ROUTING fact, not as a disability programme.** Flagged for the orchestrator rather than decided.
### 13g. Catholic Family Services of Simcoe County · The Gilbert Centre — **no disability hook, OUT OF SCOPE** (one line each, as instructed).

### 13h. Three name-resolutions that produced NO new rows — and one that REFUTES nothing
- **Simcoe Community Services → renamed EMPOWER SIMCOE.** Couchiching OHT's partner page states it
  verbatim: *"Empower Simcoe, formerly known as Simcoe Community Services… established in 1953 by
  parents wishing to offer their children with intellectual disabilities an alternative to
  institutional placement."* **Our `loc_empower_simcoe` prose ALREADY says "(formerly Simcoe
  Community Services)". Our row was already right.** Recording this as a REFUTED lead, in the
  spirit of the diff rule — the finder corrected the world, not us.
- **Community Living Huronia → CONFIRMED = CLH DSS** (`loc_clh_dss`). CLH's own history page traces
  it to the 1960 "Huronia Association", *"known over time by several different names"*, still at
  339 Olive St Midland. Already carried. No new row. *(This is method finding 11 landing: the
  "missing org" had merged/renamed into a live successor we already hold.)*
- **Mikey's Place for Autism — VERIFIED DEATH, registry-dated.** Not a fetch failure. WHOIS returns
  *"No match"* for mikeysplaceforautism.com (unregistered); the 211/CIOC record is restricted as
  possibly *"no longer offered"*; and the decisive step was **driving a browser to the org's own
  Facebook page**, whose pinned post is its Board's release: *"January 24th, 2021 — Mikey's Place
  Suspending Operations."* It names its own successors — **Kerry's Place (we carry it) and Autism
  Ontario (we carry it)**. **Method named, per the brief: browser-driven first-party confirmation
  plus a registry negative, not a curl 404.**

### 13i. ⭐ SPIN-OFF LEAD — Waypoint Centre for Mental Health Care (Penetanguishene)
**I verified this myself: grepping `data/` for `waypoint` returns 0 hits in both
`local_resources.csv` and `programs.csv`.** A **provincial forensic and specialised mental-health
hospital physically inside Simcoe County**, with CLH running Pineview and Beacon House alongside it.
This is a likely real gap and nobody on this sweep owns it. **NEEDS-VERIFICATION — handed on.**

### 13j. Tooling intelligence from sub-agent B, for siblings
- **`empowersimcoe.ca` is Cloudflare-challenged AND `r.jina.ai` is challenged for that host too** —
  so the standard proxy escape does NOT work here. **Browser required.** (This extends the brief's
  note, which only said curl 403s.)
- **`211ontario.ca` / `search211.ca` run Turnstile CAPTCHA on every path including wp-json** —
  do not burn calls there. **`nsmhealthline.ca` and the `cioc.ca` regional directories are open to
  plain curl.** *(Finder 02 owns `cc.search211.ca`; this is a note for whoever hits the others.)*

---

## §14. SUB-AGENT A — Empower Simcoe (anchor 1) and RVH (anchor 8)

Spawned successfully. ~38 tool calls, **WebSearch 0 — no cap hit**; everything came from the
anchors' own sites, REST APIs and hosted PDFs.

### 14a. ⚠ TWO NEGATIVE RESULTS I am reporting as prominently as the positives

**(i) The Empower Simcoe annual-report partner/funder list does not exist as a list.**
There is **no annual-report PDF** — zero pdf/issuu/flipbook hrefs across 308K of page HTML. The
"Funders and Partners" block is a **logo carousel with `href="#"` and `alt="Brand Name 01..05"`**;
the only identifiable entities come from five image *filenames* — Community Living Ontario, OASIS,
MCCSS, County of Simcoe, CQL. The fuller `/partners/` page is 12 entries and is **vendors** (Stripo,
ComVida, Let's Roam), a law firm, sector bodies, and the two funders we already carry.
**No new Simcoe service organisations.** My brief nominated this as a high-priority surface; it was
empty, and I am saying so rather than padding. **Nobody should re-sweep it.**

**(ii) The Toronto family-resource-guide precedent DID NOT replicate at RVH.**
This matters because the brief told me to prioritise RVH on the strength of that measured Toronto
result (3 shippable rows from one hospital guide). **There is no paediatric guide and no
child/family handbook at RVH.** Method, so this counts as a verified absence rather than a failed
fetch: sub-agent A enumerated the **entire media library across 9 keywords**, the **whole 76-entry
`sb_aoc` custom post type**, and **both pages of the 138-page list**. `/areas-of-care/resources-
downloads/` is a real page with a genuinely empty body, last modified **2021**.
What exists instead are two **adult** guides — an 8-page "Community Resources and Self-Management
Information" (RVH-1899, Dec 2022) and a mental-health resource list — **both name-only, no
eligibility prose, so every org in them is a lead, not a find.** ⚠ The Dec-2022 document still says
**"NSM LHIN" and "CCAC"**, bodies that no longer exist — **treat every URL in it as stale.**
**Conclusion for the method log: the hospital-guide surface is high-yield where it exists, but its
existence is hospital-specific and must not be assumed.**

### 14b. Empower Simcoe CSS Day Services — the adult day programme WITH FEES
- **Eligibility, verbatim:** *"Must be 18 years or older / Must have an intellectual disability /
  Must be referred by Developmental Services Ontario."*
- **Where:** Barrie (40 Fraser Court) and Orillia; *"approximately 360 adults"*. §0 again.
- **THE FEES — the thing the brief asked for and the thing nobody publishes:** day activities are
  sold individually through Empower Simcoe's marketplace; **most are $0, paid ones run $5–$40.**
  Named programmes carry real prices:
  | programme | cost | ages |
  |---|---|---|
  | Youth Link | **$10–25** | 14–18 |
  | Summer Adventures Camp | **$350–385** | — |
  | **SibShops** | **$0** | 8–13, **siblings *without* developmental needs** |
  | Snoezelen rooms | **$0** | — |
  | OAP Brief Consultation Package | **$1,500** (RBA, in-home) | — |
  **SibShops is a striking find: a free programme for the NON-disabled siblings of a disabled child.**
  Sibling support is a caregiver need we carry nothing for anywhere.
- Method note worth keeping: `marketplace.empowersimcoe.ca` carries the same WAF, but its
  **WooCommerce Store API (`/wp-json/wc/store/v1/products`) works same-origin — 2,018 products with
  live prices.** That is how the fee schedule was obtained.
- ⚠ **Unresolved contradiction on their own page:** the Orillia site is given as **both "35 West
  Street" and "4 King Street"**. *(Note this collides with §8 — the legal clinic's stale list puts a
  Housing Resource Centre at 35 West Street, Orillia too.)* Do not ship an Orillia address.

### 14c. Empower Simcoe residential — SIL, group homes, treatment home, residential respite
- **Supported Living:** 165 adults across **36 locations**, support from 24hr down to 4hrs/week.
- **Supported Independent Living:** 147 adults, *"minimum of 4 hours per week and no overnight
  support"*, four-point criteria, DSO intake.
- **Lakeshore Ridge Treatment Home** — 6 residents, ABA, **opened 2022**.
- **O'Brien House** retirement living, 10 beds, *"Designed for Adults 55+"* — **narrowly in scope**
  (55+ is not 65+), flagged as borderline rather than silently included or dropped.
- **Residential Respite** — with a precise geographic boundary and fee-for-service costing.
**This is the supported-independent-living and group-home operator detail the brief asked for,
beyond the five DS agencies we carry.**

### 14d. Empower Simcoe Regional Housing Support — CORRECTLY EXCLUDED
Eligibility verbatim: *"…members of the community of Simcoe County. Support is offered to community
members at risk of homelessness, experiencing homelessness or experiencing rental and/or utilities
arrears."* **No disability hook.** Under the standing inclusion rule that is **routing knowledge,
not a row** — recording the exclusion explicitly, with the prose, so the decision is visible and is
not re-litigated. All four **Housing Resource Centre addresses + drop-in schedules** were captured
anyway as a real intake surface — *and these supersede the 2018-stale legal-clinic list in §8.*

### 14e. Four Empower Simcoe programmes not previously mined
**Family Home Program · Family Support Program · Infant and Child Development · Youth Program** —
surfaced from the annual report's programme list. NEEDS-VERIFICATION on eligibility.

### 14f. RVH Children's Development Services — the anchor page WAS the high-yield surface
- **Catchment:** Simcoe County. **Cost: *"Our services are free"*,** with six funders named.
  **Seven satellite office addresses** captured.
- **Full verbatim eligibility for five sub-programmes.** Highlights:
  - **FACS (Feeding Assessment and Consultation)** — the most precise eligibility on either site:
    a nine-clause list, under 19, **physician referral via the CTN form**.
  - **Blind-Low Vision** — *accepts referrals **before diagnosis is confirmed***. An unusually open
    door, and exactly the sort of clause families never learn.
  - **Infant Hearing** — catchment is **wider than Simcoe: Simcoe–Muskoka–Parry Sound**.
  - **Neonatal Follow-Up** — **NICU-referral-only.** Worth carrying precisely so a caregiver is
    *not* sent to phone it.
  - ⚠ **Occupational Therapy is named in the programme list but has NO accordion section, no
    eligibility and no intake route** — NEEDS-VERIFICATION.
- **RVH Rehabilitation Day Program** (brochure RVH-1894; page modified six days before this sweep) —
  18+, subacute stroke within 3 months or lower-limb amputation, **ten-clause admission criteria**
  including a named township catchment and an explicit exclusion: *"persons requiring the use of a
  mechanical lift are not eligible."* **An exclusion clause is as valuable as an inclusion clause.**

### 14g. Leads out of RVH's adult resource guides (name-only — LEADS, not finds)
- **VON Simcoe** — adult day program, in-home **and weekend overnight respite**. **Not carried.**
  Weekend overnight respite is rare and specifically valuable. NEEDS-VERIFICATION.
- **Independent Living Services Simcoe** — already found by a sibling finder; corroborated here
  from a second, independent surface (attendant care, supportive housing, **Accessibility Resource
  Centre** — the last of those is new).
- **Brain Injury Services Simcoe Muskoka** — **independently corroborates sub-agent B's §13a find
  from a completely different anchor.** Two unrelated surfaces naming it raises my confidence.

### 14h. ⚠ A CONTRADICTION I am escalating rather than resolving — `supportyourway.ca`
Sub-agent A reports `supportyourway.ca` as *"the screened-respite-provider registry Family Relief
funding is spent against"* — i.e. **live and load-bearing** for Empower Simcoe's Family Relief money.
**But my brief states, and Catulpa's own page states, that respiteservices.com / SupportYourWay.ca
ceased operating on 2025-04-01** (Geneva Centre for Autism concluding its hosting role).
**These cannot both be true as stated.** Possibilities: the domain was revived under new ownership;
Empower Simcoe's page is stale and still points families at a dead registry; or the two are
different services with confusingly similar names. **This is high-stakes** — if Empower Simcoe is
directing Family Relief recipients to a dead registry, that is a live failure moment, and it is
also the single thread that determines what we tell every Simcoe family about finding a respite
worker. **UNRESOLVED. Flagged for the orchestrator and logged to the phone ledger.**
*(Note the contrast: Catulpa handled the same closure by publishing two named humans with
extensions — §1a. Empower Simcoe appears not to have.)*
