# FINDER 06 — AGENCY SNOWBALL — County of Simcoe — findings

STATUS: IN PROGRESS (written early per the brief; re-saved as the hunt proceeds)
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
