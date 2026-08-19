# FINDER 04 / SUB-AGENT A — ADP authorizers · March of Dimes HVMP · equipment loan · Legal Aid Ontario
Area: Simcoe County + separated cities of Barrie and Orillia
Research date: 2026-08-19. **COMPLETE** — all four items resolved; hunt record at the end.
Companion data file: `04_sub_a_adp_vendors_simcoe.csv` (220 Simcoe ADP vendor rows, March-2026 provincial open data).

---

## ITEM 1 — ASSISTIVE DEVICES PROGRAM: WHO AUTHORIZES IN SIMCOE

### 1.0 STRUCTURAL FINDING (carried forward from the Toronto sweep, re-confirmed here)
The Ministry of Health does **not** publish a public list of registered ADP authorizers for most device
classes. The routing answer for a Simcoe family is `adp@ontario.ca` / 416-327-8804 / 1-800-268-6021.
The ONE device class with a province-published, enumerable clinic list is **communication aids (AAC)**,
published by the Centralized Equipment Pool (CEP). That list is the basis of §1.1 below.

### 1.1 Children's Treatment Network of Simcoe York — Augmentative Communication Consultation Service
**THE ONLY ADP-DESIGNATED CLINIC PHYSICALLY LOCATED IN SIMCOE COUNTY, ANY DEVICE CLASS.**
- **What it is:** the ADP-designated (GENERAL level) augmentative & alternative communication clinic for
  Simcoe County — it assesses and authorizes ADP-funded communication devices for kids and youth.
- **Who runs it:** Children's Treatment Network of Simcoe York (CTNSY); local children's treatment network.
  (We already carry CTNSY as `loc_ctn_simcoe_york` — the **ADP AAC authorizer designation is the new fact**.)
- **Catchment (source's words):** *"Simcoe County and York Region"*
- **Disability hook (QUOTED):** *"Face-to-Face Communication: Anyone lacking functional speech to meet his or
  her everyday communication needs. Written Communication: Any clients being seen for Face-to-face
  Communication needs who are also lacking functional handwriting to meet their everyday written
  communication needs."*
- **Ages (QUOTED):** *"New referrals for children and youth from birth to their 19th birthday. Some support
  provided to existing clients to age 21 if attending high school."*
- **Cost / value:** ADP 75/25 split (ADP pays 75% of the ADP-approved price). Recipients of OW, ODSP or
  ACSD may receive up to 100% of the approved price depending on device. No income test for ADP itself.
- **How to apply (QUOTED):** *"Referrals are accepted from Speech-Language Pathologists (preschool, school
  board, or private if child is not attending school). Referrals can be initiated by contacting CTN Access
  at 1-866-377-0286."* — i.e. **an SLP must refer; families cannot self-refer**, but CTN Access is the phone door.
- **URLs:**
  - Parent (the designation list): https://web.cepp.org/wp-content/uploads/2024/09/AAC-Clinic-Mandates-as-of-September-2024.pdf — **LOADED-OK** (binary; extracted locally with pypdf)
  - Child: https://www.ctnsy.ca/Program-Services/Augmentative-Communication-Consultation-Services.aspx — printed in the PDF, NOT FETCHED
- **Contact (from the CEP list):** Simcoe Resource Centre, **165 Ferris Lane, Barrie ON L4M 2Y1** ·
  Tel **1-877-719-4795 x2222** · Fax (705) 719-2405. (Second site: Oak Ridges Centre, 13175 Yonge St,
  Richmond Hill L4E 0G6.) Referral line: **CTN Access 1-866-377-0286**.
- **Currency evidence:** verbatim header on every page of the CEP list — *"The information printed here is
  updated as of September 2024."* Standing caveat also verbatim: *"The service mandates of the AAC clinics
  listed are updated occasionally. Please call the clinic directly to ensure there are no changes."*
  A September-2025 successor at the parallel path returned **404**, so Sept-2024 is the current published edition.
- **Confidence:** HIGH for the ADP designation, catchment, ages and referral rule (province-published list);
  MEDIUM that the mandate is unchanged today (list is ~2 yrs old and self-flags drift).
- **Modality + provenance:** tracing the provincial **Assistive Devices Program → communication aids** class;
  the local agent was named in the CEP/ADP province-wide designation PDF, page 1 (GENERAL LEVEL table).

### 1.2 Holland Bloorview CWAS — the EXPANDED-level AAC clinic whose catchment INCLUDES Simcoe
- **What it is:** ADP EXPANDED-level AAC clinic; takes the complex Simcoe paediatric cases CTNSY escalates.
- **Catchment (source's words):** *"Toronto, Durham, York and Simcoe"*
- **Disability hook (QUOTED):** *"works with children and youth who are unable to meet their functional
  face-to-face communication needs through speech alone… Written communication: Primarily based on physical
  difficulty with writing. No specific diagnoses excluded."*
- **Ages (QUOTED):** *"New referrals to 18 years (up to 19th birthday)."*
- **Contact:** 150 Kilgour Road, Toronto ON M4G 1R8 · 416-425-6220 / 1-800-363-2440 · cwas@hollandbloorview.ca
- **Confidence:** HIGH (same province-published list; already corroborated by a Sept-2025 first-party page in the Toronto sweep).
- **NOTE:** this is an out-of-area clinic, but its published catchment names Simcoe, so it is a real Simcoe route.

### 1.3 VERIFIED ABSENCE — no ADP-designated ADULT AAC clinic anywhere in Simcoe/Barrie/Orillia
**Method:** full enumeration of the province-published ADP AAC designation list. All 23 designated clinics
were extracted from the PDF and their addresses read. Ontario's designated AAC clinics are located in:
Chatham, **Barrie (CTNSY)**, North Bay, Toronto (×6: Surrey Place, Toronto Grace, Hennick Bridgepoint,
Holland Bloorview, UHN Bickle, UHN Lyndhurst, West Park), Ottawa (×3: CHEO, St Vincent, Rehab Centre),
Mississauga, Peterborough, Thunder Bay, Kitchener, Hamilton, Kingston, Windsor, Waterloo, St Catharines,
Sarnia, London. **Barrie's CTNSY is paediatric-only.** An adult in Simcoe needing AAC must go to one of the
Ontario-wide adult clinics (Toronto Grace Assistive Technology Clinic, West Park, UHN Toronto Rehab) —
all of which accept self/community referrals with no physician sign-off, except UHN.
This is a real, useful routing fact, not a gap.

---

## ITEM 2 — MARCH OF DIMES CANADA

### 2.1 Home & Vehicle Modification Program (HVMP) — ADMINISTERED CENTRALLY, NO SIMCOE OFFICE
- **What it is:** provincially funded grants for basic home and/or vehicle modifications for people with a
  substantial mobility impairment.
- **Who runs it:** March of Dimes Canada under contract to the Ontario Ministry for Seniors and Accessibility.
- **Catchment (source's words):** *"Area Served: Ontario"* — one province-wide intake, run out of London.
- **Disability hook (QUOTED, ontario.ca):** applicants must be *"A permanent Ontario resident"* with
  *"a substantial impairment caused by bodily injury, birth defect or illness that is ongoing and/or
  recurring and is expected to last one year or more"* where *"The impairment impedes mobility and results
  in substantial restriction in activities of daily living."*
- **Ages:** no age bar — the MODC page says the program *"enable[s] children and adults with mobility
  restrictions to continue living in their homes."*
- **Cost / value (QUOTED, MODC):** *"Up to $15,000 lifetime maximum for home modifications, adaptions and
  devices"* · *"Up to $15,000 for vehicle modifications every 10 years."* Income note (ontario.ca):
  applicants with gross annual income over **$35,000** may be required to contribute toward the cost.
- **How to apply:** application forms + guidelines on the MODC website; intake by phone/email to the
  **London HVMP office** — *"Application forms and program guidelines are available on the website."*
- **URLs:**
  - https://www.marchofdimes.ca/en-ca/programs/am/hvmp — **LOADED-OK via r.jina.ai** (direct WebFetch = blank/Incapsula)
  - https://www.ontario.ca/page/home-and-vehicle-modification-program — **LOADED-OK** (last updated **September 21, 2022**)
  - https://www.marchofdimes.ca/en-ca/aboutus/contact — **LOADED-OK via r.jina.ai**
  - https://www.centralhealthline.ca/displayservice.aspx?id=14014 — **LOADED-OK via curl** (WebFetch got ECONNREFUSED on some healthline hosts)
  - https://www.marchofdimes.ca/en-ca/programs/independence/hvmp — **404** (old path)
  - https://211ontario.ca/service/96510007/... — **BLOCKED** (Cloudflare "Verification" interstitial)
- **Contact (HVMP, from marchofdimes.ca/en-ca/aboutus/contact AND corroborated by centralhealthline):**
  **291 King Street, 3rd Floor, London ON N6B 1R8** · Tel **519-642-3700** · Toll-free intake
  **1-877-369-4867** · Fax 519-432-4923 · **hvmp@marchofdimes.ca** · Hours Mon–Fri 9am–4:30pm.
- **Currency evidence:** centralhealthline record *"last completely updated on October 1, 2025"*; the MODC
  contact page carries the same London address today.
- **Confidence:** HIGH — two independent sources agree on the address and the toll-free intake number.
- **VERIFIED ABSENCE (with method):** there is **no regional HVMP office serving Simcoe**. Method: read
  March of Dimes Canada's own complete office directory (all ~25 offices, Barrie through Quebec City) and
  the healthline service record; HVMP appears exactly once, as a single London-based province-wide intake.
  This is the honest answer to "who delivers HVMP in Simcoe" — nobody local; you phone London.
- **Modality + provenance:** tracing the provincial **HVMP** to its delivery agent; the agent is named on
  MODC's own contact page and the Ontario Health atHome healthline directory.

### 2.2 March of Dimes Canada — Barrie office (the only MODC presence in Simcoe)
- **What it is:** March of Dimes Canada's local Simcoe office.
- **Who runs it:** March of Dimes Canada (provincial/national charity); local branch office.
- **Catchment:** not stated on the contact directory; it is the nearest MODC office to all of Simcoe —
  the directory's other nearby offices are Newmarket and Richmond Hill (both York Region).
- **Disability hook:** NO-ELIGIBILITY-PROSE on the contact page itself (it is an office directory entry).
  MODC's programs are disability-scoped throughout; the office's specific programme mix is unconfirmed.
- **Ages:** not published on the directory.
- **Cost / value:** not published.
- **How to apply:** phone the office directly; MODC Employment Services central line is
  **1-833-612-6632** / es@marchofdimes.ca.
- **URLs:** https://www.marchofdimes.ca/en-ca/aboutus/contact — **LOADED-OK via r.jina.ai**;
  https://www.modcemploymentservices.ca/about-us/contact-us/ — **BLOCKED** (TLS: "unable to verify the first certificate")
- **Contact:** **5 Quarry Ridge Road, Unit 206, Barrie ON L4M 7G1** · Tel **(705) 300-0572** · Fax (705) 797-1904
  — read directly from marchofdimes.ca's Contact Us page.
- **Currency evidence:** live first-party page fetched 2026-08-19.
- **Confidence:** HIGH for the address/phone; **MEDIUM–LOW for which programmes actually run out of it**
  (the directory does not label the Barrie entry with a service, unlike e.g. the Quebec City entry which is
  labelled "Employment Services" and the Newmarket/Maple/Peterborough entries labelled "Aphasia and
  Communication Disabilities Program"). Flag for a follow-up call.
- **VERIFIED ABSENCE:** **no March of Dimes office in Orillia** or anywhere else in Simcoe. Method: read the
  complete first-party office directory end to end; Barrie is the single Simcoe entry.

---

### 1.4 THE BIG ONE — Ontario DOES publish ADP vendor lists as open data, refreshed **March 2026**
This is the single most valuable thing in this report and it changes the Toronto sweep's conclusion in an
important way. **`data.ontario.ca` carries a machine-readable CSV of ADP-registered vendors for every device
class, dated `..._march_2026.csv`.** The Toronto sweep concluded "the ministry publishes no list" — that is
true of **authorizers**, but **false of vendors**, which are published, current, and geocodable by city.

- **Discovery method:** CKAN API — `https://data.ontario.ca/api/3/action/package_search?q=assistive+devices&rows=20`
  → 12 datasets. **LOADED-OK.**
- **Datasets (all LOADED-OK, all `march_2026`):** mobility aid vendors · hearing device vendors (3 files:
  hearing aids/FM, cochlear-implant speech processors, TTY) · home oxygen therapy vendors · respiratory
  equipment and supplies vendors · communication aid vendors · visual aid services · garments/pumps + custom
  orthotic braces vendors · prosthetic limbs vendors (conventional + myoelectric) · facial prosthetics vendors.
- **Currency evidence:** the filenames themselves are the dated evidence — `*_en_march_2026.csv`, i.e. a
  refresh five months old at time of writing.
- **Full Simcoe extract saved to the pool:** `notes/w0p2_pool/simcoe/04_sub_a_adp_vendors_simcoe.csv`
  (220 rows, filtered by the **City column** against a 60-name Simcoe/Barrie/Orillia place list).
- **Caveat that must travel with this data:** these are **VENDORS**, not authorizers — except the communication
  aids file, which explicitly distinguishes `Communication Aids (Clinics)` from
  `Communication Aids (Individual Authorizers)`. For every other class the vendor is who you *buy* from once an
  authorizer has prescribed. The practical route is still: authorizer first (via `adp@ontario.ca`), vendor
  second — though ADP's own guidance notes that for some classes (adult hearing aids, prosthetics) the assessor
  and the vendor are the same body, which the Simcoe hearing data bears out.

**Simcoe counts by device category (distinct sites, City-column match, March 2026 file):**

| Device class | Simcoe sites | Notable |
|---|---|---|
| Hearing aids | **42** | includes **Royal Victoria Regional Health Centre, 201 Georgian Dr, Barrie L4M 6M2, 705-728-9802** |
| Cochlear implant speech processors | 4 | **RVH Barrie** (same address/phone) · The Hearing Clinic Barrie · InTouch Hearing ×2 |
| Mobility (ambulation/seating/manual+power wheelchairs) | 20 | full-service seating+power sites: Align Home Health Care, Motion Barrie, National Seating & Mobility, Superior Home Health Care, HME Ltd, Purehealth Pharmacy (all Barrie); Maximum Mobility & Access Centre + Ontario Wheelchair Access & Mobility (Orillia); Mobility Centre + (Midland); Ontario Home Health (Collingwood); Colton Home Care (Alliston); Wasaga Beach IDA |
| Respiratory (PAP, airway clearance, suction, monitors) | 17 | Royal ProResp has a site **inside RVH — unit 2247, 201 Georgian Dr, Barrie** |
| Home oxygen | 10 | Barrie, Orillia ×3, Collingwood ×2, Alliston ×2, incl. Vitalaire, Medigas, Royal ProResp |
| Visual aids (low-tech) | 7 | all optometry/ophthalmology practices — Barrie ×5, Innisfil, Midland |
| Lymphedema garments/pumps | 4 | Ortho Health, Primary Care Pharmacy, Wellwise (Barrie); Stuart Ellis Pharmacy (Collingwood) |
| Custom orthotic braces | 2 | Orthotics Specialties · PBO Barrie |
| Limb prostheses (conventional) | 1 | **PBO Barrie, unit 100, 115 Bell Farm Rd, Barrie L4M 5G1, 705-737-3021** |
| Limb prostheses (myoelectric) | 1 | PBO Barrie — the ONLY myoelectric site in Simcoe |
| Communication aids | 1 | **CTN Simcoe York, 165 Ferris Lane, Barrie, 705-719-4795** — listed as BOTH clinic and individual authorizer |
| Telecommunication devices (TTY) | 1 | **Canadian Hearing Services, 64 Cedar Point Dr #1412, Barrie L4N 5R7, 705-737-3190** |
| Facial/ocular prosthetics | **0** | VERIFIED ABSENCE — see 1.6 |

- **Disability hook for the whole ADP layer (QUOTED, ontario.ca):** ADP funds devices for people with
  *"a long-term physical disability"* (6 months or longer) — the vendor lists themselves carry
  NO-ELIGIBILITY-PROSE, they are registries.
- **Cost / value:** ADP pays **75%** of the ADP-approved price; client pays 25%. **OW, ODSP and ACSD
  recipients may receive up to 100%** of the approved price for some devices. No income test for ADP itself.
- **Ages:** all ages; several classes (e.g. communication aids via CTNSY) are age-split by clinic mandate.
- **Confidence:** HIGH — first-party provincial open data, March 2026, read as structured CSV.
- **Modality + provenance:** tracing the provincial **ADP** into its Simcoe delivery layer; the local agents
  are named in Ontario's own open-data vendor registries. Found by **CKAN API enumeration**, not web search.

### 1.5 Named hospital sites that ARE in the ADP registries
The task named five candidate hospitals. Result of checking each against the March-2026 ADP vendor registries
(City-column match on the full 13-file set):
- **Royal Victoria Regional Health Centre (Barrie)** — **CONFIRMED**, twice: registered ADP vendor for
  **Hearing Aids** and for **Hearing Implant** (cochlear speech processors), 201 Georgian Dr, Barrie L4M 6M2,
  **705-728-9802**. Also hosts two tenant ADP vendors at the same address: **Royal ProResp Inc.** (respiratory,
  unit 2247) and **Purehealth Pharmacy** (mobility — ambulation, seating, manual + power wheelchairs).
- **Georgian Bay General Hospital (Midland)** — **NOT in any ADP vendor registry.**
- **Orillia Soldiers' Memorial Hospital** — **NOT in any ADP vendor registry.**
- **Collingwood General & Marine Hospital** — **NOT in any ADP vendor registry.**
- **Stevenson Memorial Hospital (Alliston)** — **NOT in any ADP vendor registry.**
**Method for those four absences:** exhaustive City-column scan of all 13 March-2026 vendor CSVs
(≈4,900 province-wide rows) for every Simcoe place name; the only Barrie/Midland/Orillia/Collingwood/Alliston
hospital appearing anywhere is RVH. This does **not** mean those hospitals have no ADP *authorizers* on staff —
authorizers are individuals and are not published (see 1.0). It means they are not ADP *vendors*.

### 1.6 VERIFIED ABSENCES inside the ADP layer
- **No facial/ocular-maxillofacial prosthetics vendor anywhere in Simcoe** (0 of 35 province-wide sites).
  Method: full City-column scan of the March-2026 facial prosthetics CSV.
- **No published per-clinic ADP AUTHORIZER list for mobility, visual, hearing, respiratory, diabetes,
  orthotics/prosthetics, oxygen or enteral/ostomy.** Method: (a) the ministry's own device-class pages instruct
  the reader to email `adp@ontario.ca` for "a list of registered therapists in your area"; (b) CKAN enumeration
  of `data.ontario.ca` returned vendor registries for every class and **no authorizer registry for any class**.
  The one exception is communication aids, where the open data explicitly flags individual authorizers and the
  CEP publishes the clinic list.
- **No diabetes/insulin-pump, enteral-feeding or ostomy VENDOR registry is published at all** (province-wide,
  not just Simcoe). Method: follow-up CKAN queries `q=insulin+pump` (1 result: Diabetes Education Program),
  `q=ostomy` (**0 results**), `q=enteral` (27 results, none ADP-related — beef grading, adoption openness etc.),
  `q=diabetes+supplies` (3 results, all education/finance). This is consistent with how those classes work:
  ADP pays a **grant to the person**, so there is no vendor to register.
- **No ADP AUTHORIZER registry exists as open data for any device class.** Method: CKAN `q=authorizer`
  returned 95 datasets, **none** ADP-related (conservation authorities, school authorities, marriage
  authorizations, out-of-country health services). Combined with the ministry's own "email adp@ontario.ca"
  instruction, this is a solid verified absence, not a fetch failure.

### 1.7 The diabetes layer — where a Simcoe family actually goes for pumps/supplies
No ADP diabetes vendor registry exists, so the operational answer is the **Diabetes Education Programs**,
which Ontario publishes as open data (`diabetes-education-program`, CKAN, **LOADED-OK**).

**Simcoe adult DEPs (7):**
- Adult Diabetes Care Centre — 206-128 Penetang St, Barrie L4M 1V6 · 705-734-3888
- Barrie & Community Family Health Team, Diabetes Education Centre — 3rd Fl, 370 Bayview Dr, Barrie L4N 7L3 · 705-721-0370
- Barrie Community Health Centre / Diabetes Management Centre — 490 Huronia Rd, Barrie L4N 6M2 · 705-734-9690
- LMC Diabetes & Endocrinology — 306-5 Quarry Ridge Rd, Barrie L4M 7G1 · 705-737-0830
- Barrie North Endocrinology — 104-125 Bell Farm Rd, Barrie L4M 6L2 · 705-725-8645
- Georgian Bay Family Health Team — 100-186 Erie St, Collingwood L9Y 4T3 · 705-444-5885
- **Diabetes Education Centre — Orillia Soldiers' Memorial Centre, Orillia L3V 3C8 · 705-325-7611**
  *(this is the one way Orillia Soldiers' Memorial DOES appear in a provincial registry — see 1.5)*

**Simcoe paediatric DEP (1):**
- **RVH Child & Youth Diabetes Centre — Royal Victoria Regional Health Centre, 15A-201 Georgian Dr,
  Barrie L4M 6M2 · 705-728-9090** — the only children's diabetes centre in Simcoe.

- **Disability hook:** NO-ELIGIBILITY-PROSE in the registry (it is a clinic list). Type 1 diabetes requiring
  an insulin pump is the ADP-funded pathway; the DEP is the clinical home for it.
- **Currency evidence — WEAK:** the source files are `...2022-05-18` (adults) and `...2022-04-28` (children).
  **Four years old.** Verify before shipping.
- **Confidence:** MEDIUM — provincial first-party data, but stale; and I did **not** establish that these
  specific centres hold ADP **Insulin Pump Program designation** (Ontario designates pump centres separately
  and that list was not located). Flag as an open follow-up.

---

## ITEM 4 — LEGAL AID ONTARIO IN SIMCOE (done before item 3)

### 4.1 Legal Aid Ontario — Barrie District Office
- **What it is:** LAO's district (area) office for Simcoe County — the certificate-issuing / local
  administration layer of legal aid, distinct from the community legal clinic we already carry.
- **Who runs it:** Legal Aid Ontario (provincial agency); district office tier.
- **Catchment (established by directory enumeration, not a quoted sentence):** it is the **only** LAO office
  within 50 km of Barrie AND the only one within 100 km of Orillia (next nearest results were 0 within
  100 km of Orillia besides Barrie itself, at 32.44 km). Functionally the district office for all of Simcoe.
- **Disability hook:** NO-ELIGIBILITY-PROSE at the office level — LAO offices are financially-eligibility
  gated, not disability gated. The disability relevance is indirect: LAO is the funder/certificate route
  behind ODSP and mental-health legal work. Carry as **routing knowledge**, not as a disability programme.
- **Ages:** all ages (LAO has a separate Youth Legal Services stream).
- **Cost / value:** free if you pass LAO's financial eligibility test.
- **How to apply:** call the LAO Client Service Centre **1-800-668-8258** (Mon–Fri 8 a.m.–5 p.m., "help in
  over 300 languages", live chat 9–5), or use LAO's **Service Finder**; the district office handles local
  certificate administration.
- **URLs:**
  - https://www.legalaid.on.ca/legal-aid-offices/ — **LOADED-OK but JS-only** for results; the underlying
    GET form works: `?location=Barrie%2C%20ON&distance=50` returns server-rendered results.
  - https://www.legalaid.on.ca/contact/ — **LOADED-OK**
- **Contact:** **85 Bayfield Street, Suite 202, Barrie ON L4M 3A7** · **(705) 737-3400** ·
  English + French. Source: LAO's own office directory result card (fetched 2026-08-19).
  LAO general: 1-800-668-8258 · 416-979-1446 · TTY 711 · info@lao.on.ca ·
  mailing Atrium on Bay, 20 Dundas St W, Suite 730, Toronto M5G 2H1.
- **Currency evidence:** live first-party directory, page footer "Legal Aid Ontario © 2026"; the directory's
  live "current wait time" widget was rendering, i.e. the page is actively maintained.
- **Confidence:** HIGH.
- **Modality + provenance:** tracing **Legal Aid Ontario** (provincial) to its Simcoe delivery point; found by
  defeating the JS directory with its own GET query parameters.

### 4.2 Barrie courthouse duty counsel — Criminal + Family only
- **Barrie Criminal Duty Counsel** — 75 Mulcaster Street, Barrie ON L4M 3P2 (the Barrie courthouse).
  No direct phone published on the card; use 1-800-668-8258. English + French.
- **Barrie Superior Court of Justice Family Duty Counsel** — 75 Mulcaster Street, Barrie ON L4M 3P2 ·
  **(800) 668-8258**. English + French.
- **Next nearest:** Newmarket Family Court Duty Counsel and Newmarket Criminal Duty Counsel, both
  50 Eagle Street West, Newmarket L3Y 6B1 · (905) 967-0921 / (905) 836-8580 — 42 km away, York Region.
- **Disability hook:** NO-ELIGIBILITY-PROSE; duty counsel is same-day court help, not disability-scoped.
- **Confidence:** HIGH (first-party directory).

### 4.3 VERIFIED ABSENCE — there is NO ODSP / Social Benefits Tribunal duty counsel, in Simcoe or anywhere
**This is the load-bearing finding for item 4.** A caregiver appealing an ODSP decision does **not** get
LAO duty counsel; they go to the community legal clinic we already carry
(Community Legal Clinic — Simcoe, Haliburton, Kawartha Lakes, 71 Colborne St E, Orillia, 705-326-6444).

**Method (not a fetch-only "not found"):**
1. Queried LAO's own duty-counsel directory at `?location=Barrie%2C%20ON&distance=50` → 4 results, all of
   them **Criminal** or **Family**.
2. Re-queried at `distance=500` and enumerated **every** duty counsel listing the directory returned
   (Barrie ×2, Newmarket ×2, Lindsay ×2, Orangeville ×2, North York Family, plus the generic category
   headings). Every single one is **Criminal Duty Counsel** or **Family Court Duty Counsel**.
3. Regex-scanned the full 500 km result document for `social benefit|odsp|tribunal` — **zero hits**.
   Caveat: the 500 km query appears to cap/paginate its result set, so treat step 3 as strong corroboration
   of a structural fact rather than an exhaustive province-wide census.
4. LAO's own service taxonomy (from its sitemap `lao_services-sitemap.xml`, LOADED-OK) lists its service
   lines as: legal clinics · criminal · immigration/refugee · mental health · youth · domestic abuse ·
   languages · system navigator · summary legal advice · family. **Income-support appeals are not a duty
   counsel line — they sit inside "legal clinics."**

### 4.4 VERIFIED ABSENCE — no LAO office and no duty counsel office in Orillia, Midland, Collingwood or Alliston
**Method:** ran LAO's office directory from Orillia at `distance=100` → *"Showing 1 - 1 of 1 results"*,
the Barrie District Office at 32.44 km. Ran the duty counsel directory from Barrie at `distance=50` →
*"Showing 1 - 4 of 4 results"*, two in Barrie and two in Newmarket. Simcoe's LAO footprint is Barrie-only.

---

## ITEM 3 — EQUIPMENT LOAN / LOAN CUPBOARDS SERVING SIMCOE

### 3.0 THE HEADLINE — Canadian Red Cross HELP does NOT operate in Ontario
- **Verified absence, first-party and dated.** The Canadian Red Cross's own HELP page states the programme
  *"operate[s] in B.C., Alberta, New Brunswick, PEI, Nova Scotia, Newfoundland and Labrador, as well as the
  Yukon territory."* **Ontario is not on that list.** There is therefore no Red Cross loan cupboard in Barrie,
  Orillia, Midland, Collingwood or anywhere in Simcoe, and nothing to "transfer" to another operator.
- **URLs:** https://www.redcross.ca/how-we-help/community-health-services-in-canada/health-equipment-loan-program
  — **403 (Cloudflare)** on direct curl AND via `r.jina.ai` (jina returned only the bot-verification page,
  i.e. a BLOCKED fetch, not a thin page). Read instead from the **Wayback snapshot `20260106100929`** —
  **LOADED-OK**, 81 KB, full body text.
- **Currency evidence:** snapshot dated **2026-01-06**, seven months old; Wayback CDX shows the URL live and
  200-ing continuously since **2015-06-18**, so the page is the long-standing canonical HELP page, not a stub.
- **Corroboration:** the Ontario Health atHome regional health directories carry a
  "Medical Equipment and Supplies – Loans" category for every Simcoe sub-region, and **Red Cross appears in
  none of them** (see 3.1).
- **Confidence:** HIGH.

### 3.1 What the regional directories actually list for Simcoe (the real answer)
**Method:** queried the "Medical Equipment and Supplies – Loans" category on the region's own directories for
**all five** Simcoe catchments — North Simcoe Muskoka healthline for Barrie & Area, Collingwood & Area,
Orillia & Area and Midland/Penetanguishene & Area; Central healthline for South Simcoe. All five **LOADED-OK
via curl** (note: `northsimcoemuskokahealthline.ca` is **dead / connection refused** — the live host is
**`nsmhealthline.ca`**; WebFetch also got ECONNREFUSED where curl succeeded).

The complete set of loan services returned across all five Simcoe catchments:

#### ALS Canada — equipment loan (the only disability-specific loan programme reaching Simcoe)
- **What it is:** ALS Canada's equipment programme, loaned to people living with ALS.
- **Who runs it:** ALS Canada (provincial charity); listed as *"located outside … but provide service to"*
  each of Barrie & Area, Collingwood & Area, Orillia & Area, Midland/Penetanguishene & Area **and** South
  Simcoe — i.e. it is the one loan service with full Simcoe coverage.
- **Catchment (source's words):** *"These services are located outside of [area], but provide service to [area]."*
- **Disability hook:** diagnosis-gated to ALS (the organisation's own scope) — NO-ELIGIBILITY-PROSE published
  on the directory card itself.
- **Contact:** 180 Bloor St W, Suite 500, Toronto ON M5S 2V6 · **416-497-2267**
- **URLs:** https://www.nsmhealthline.ca/listServicesDetailed.aspx?id=10829&region=BarrieArea (and
  `&region=CollingwoodArea`, `&region=OrilliaArea`, `&region=MidlandArea`) — all **LOADED-OK via curl**;
  https://www.centralhealthline.ca/listServicesDetailed.aspx?id=10829&region=SouthSimcoe — **LOADED-OK via curl**
- **Confidence:** HIGH that it is listed as serving Simcoe; **LOW** on the operational detail (the directory
  card gives no eligibility, cost, or intake route). Follow-up needed before shipping.

#### Medical Mobility Assist Equipment Loan Program — "Loan Cupboard"
- **What it is:** a volunteer-run loan cupboard. *"Loans for medical equipment available * assistive devices
  and mobility aids including IV (Intravenous) poles * donations welcomed on return of device used to upgrade
  equipment."* Stock listed: *"wheel chair, walkers, crutches, commodes, bath seats, canes, transfer benches,
  bed rails."*
- **Who runs it:** volunteer group; **not** in Simcoe — meeting location **Scout Hall, 425 John St S,
  Gravenhurst ON P1P 1J4** (Muskoka).
- **Catchment:** listed under **Orillia & Area only** among the Simcoe catchments — NOT under Barrie,
  Collingwood, Midland or South Simcoe. So it is a real but **Orillia-edge-only** option.
- **Disability hook (QUOTED):** *"Eligibility / Target Population: No restrictions"* — **no disability gate
  at all**, which by the project's inclusion rule makes it routing knowledge rather than a disability programme.
- **Ages:** not published.
- **Cost (QUOTED):** *"Donation * for mobility equipment loan items"*
- **How to apply (QUOTED):** *"Call Sarah or Emily for loan cupboard"* — Sarah Gray **705-333-2350**,
  Emily Meikle **705-333-1572** · loancupboard@gmail.com · *"Hours vary * call to arrange for pick up or drop
  off times"* · listed **"Not Wheelchair Accessible."**
- **URL:** https://www.nsmhealthline.ca/displayService.aspx?id=206138 — **LOADED-OK via curl**
- **Confidence:** MEDIUM — the record is real and detailed, but it is a Muskoka volunteer group with gmail
  contact and no institutional backing; verify by phone before shipping.

#### Lifemark Seniors Wellness — Mobile Seating and Mobility Clinics
- Listed as *"located in Midland, Penetanguishene & Area"* · booking line **1-877-696-1620**.
- **Seniors-scoped** by name → likely **OUT OF SCOPE** for a 0–65 care receiver. Recorded, not recommended.

#### Assistive Device Exchange (A.D.E.)
- **What it is (QUOTED):** *"an online database where persons may list assistive devices for sale, give away,
  OR where they may find used assistive devices they need… There is currently no charge for using this service."*
- Promoted at the top of **all five** Simcoe loan pages. URL: www.assistivedeviceexchange.ca — NOT FETCHED.
- Province-wide, not a Simcoe agent. **Confidence: MEDIUM** (directory-listed; live status unverified).

### 3.2 VERIFIED ABSENCES for item 3
- **No hospital-auxiliary loan cupboard** at RVH Barrie, Orillia Soldiers' Memorial, Georgian Bay General,
  Collingwood G&M or Stevenson Memorial appears in any of the five regional loan listings.
  **Method:** read the complete "Medical Equipment and Supplies – Loans" category for all five Simcoe
  catchments end to end; every listed organisation is named above. Caveat: auxiliaries often do not register
  with the directory, so this is an absence **from the directory**, which is weaker than a first-party denial.
  Flag as MEDIUM-strength absence.
- **No MS Canada equipment loan with a Simcoe presence** in any of the five listings.
- **No Red Cross HELP in Ontario at all** — see 3.0, first-party and dated.
- **Directory staleness caveat:** the NSM healthline pages still render a COVID-19 banner pointing at the
  Ministry's coronavirus site, so the category listings may under-report currently-running local cupboards.

---

# HUNT RECORD — Finder 04 / Sub-agent A

## Sources hit (including empty ones)

### Provincial / open data
- `https://data.ontario.ca/api/3/action/package_search?q=assistive+devices&rows=20` — **LOADED-OK**, 12 datasets. **The single highest-yield source in this hunt.**
- 13 ADP vendor CSVs, all `*_en_march_2026.csv` — mobility, hearing aids/FM, hearing implants, TTY, home oxygen, respiratory, communication aids, visual aids, garments+pumps, orthotics, limb prostheses, myoelectric, facial prosthetics — **ALL LOADED-OK** (downloaded via python urllib; ≈4,900 province-wide rows).
- `?q=insulin+pump` (1 hit, not a vendor list) · `?q=ostomy` (**0 hits**) · `?q=enteral` (27 hits, **none ADP**) · `?q=diabetes+supplies` (3 hits, none a vendor list) · `?q=authorizer` (95 hits, **none ADP**) — all **LOADED-OK, all EMPTY for the purpose**.
- Diabetes Education Program CSVs (adults `2022-05-18`, children `2022-04-28`) — **LOADED-OK**, stale.
- `https://www.ontario.ca/page/home-and-vehicle-modification-program` — **LOADED-OK**, last updated 2022-09-21.

### AAC / CEP
- `https://web.cepp.org/wp-content/uploads/2024/09/AAC-Clinic-Mandates-as-of-September-2024.pdf` — **LOADED-OK** (274 KB binary; extracted locally with `pypdf`, 14 pages, 29,405 chars).
- `https://web.cepp.org/wp-content/uploads/2025/09/AAC-Clinic-Mandates-as-of-September-2025.pdf` — **404** (no 2025 edition at the parallel path).

### March of Dimes Canada
- `https://www.marchofdimes.ca/en-ca/aboutus/contact` via `r.jina.ai` — **LOADED-OK**. The winning fetch.
- `https://www.marchofdimes.ca/en-ca/programs/am/hvmp` via `r.jina.ai` — **LOADED-OK** but thin (2.3 KB).
- `https://www.marchofdimes.ca/en-ca/programs/independence/hvmp` — **404** (path from the task brief; superseded by `/programs/am/hvmp`).
- Direct WebFetch on `marchofdimes.ca` — **BLOCKED** (Incapsula; returns blank body).
- `https://www.marchofdimes.ca/sitemap.xml` — **BLOCKED** (Incapsula `_Incapsula_Resource` stub). `/en-ca/sitemap.xml` — **404**.
- Guessed subpaths `programs/am/hvmp/Pages/Eligibility.aspx`, `aboutus/Pages/contact-us.aspx`, `aboutus/contactus`, `Pages/contact.aspx`, `contactus`, `locations`, `aboutus/Pages/Locations.aspx` — **all 404**. Path-guessing on this SharePoint site was a dead end; the search hit gave the real path.
- `https://www.modcemploymentservices.ca/about-us/contact-us/` — **BLOCKED** (TLS: "unable to verify the first certificate").

### Legal Aid Ontario
- `https://www.legalaid.on.ca/contact/` — **LOADED-OK**.
- `https://www.legalaid.on.ca/legal-aid-offices/` and `/duty-counsel-offices/` — **LOADED-OK but JS-only** for results.
- **The unlock:** the directories are GET forms. `?location=Barrie%2C%20ON&distance=50` (and `distance=100`, `distance=500`) returns **server-rendered result cards** with address, phone, languages and lat/long. Ran 4 such queries — **all LOADED-OK**.
- `https://www.legalaid.on.ca/sitemap_index.xml` + `lao_services-sitemap.xml` — **LOADED-OK**; no per-office pages exist (offices are the `lao_legal_aids` custom post type, not in the sitemap).
- `https://www.legalaid.on.ca/wp-json/wp/v2/types` — **LOADED-OK but EMPTY** (only post/page/attachment/wp_block; custom types not REST-exposed).

### Equipment loans
- `https://www.redcross.ca/...` (3 paths) + `sitemap.xml` — **403 Cloudflare**; `r.jina.ai` also returned only the bot-verification page (**BLOCKED**, not thin).
- Wayback CDX API for the HELP page — **LOADED-OK**, 200s continuously since 2015-06-18.
- Wayback snapshot `web/20260106100929` of the HELP page — **LOADED-OK**, 81 KB. This is what settled item 3.
- `https://www.nsmhealthline.ca/listServicesDetailed.aspx?id=10829&region={BarrieArea,CollingwoodArea,OrilliaArea,MidlandArea}` — **all LOADED-OK via curl**.
- `https://www.centralhealthline.ca/listServicesDetailed.aspx?id=10829&region=SouthSimcoe` — **LOADED-OK via curl**.
- `https://www.nsmhealthline.ca/displayService.aspx?id=206138` — **LOADED-OK via curl**.
- `https://www.centralhealthline.ca/displayservice.aspx?id=14014` — **LOADED-OK via curl** (the HVMP record).
- `https://www.centralhealthline.ca/searchResults.aspx?q=march+of+dimes` — **404** (wrong search path).
- `northsimcoemuskokahealthline.ca` and `simcoemuskokahealthline.ca` — **DEAD** (connection refused, http and https). **The live host is `nsmhealthline.ca`.** WebFetch also got `ECONNREFUSED` on healthline hosts where plain `curl` succeeded — curl is the right tool for the healthline network.
- `https://211ontario.ca/service/96510007/...` — **BLOCKED** (Cloudflare "Verification" interstitial).
- `simcoe.cioc.ca`, `simcoecounty.cioc.ca`, `northsimcoe.cioc.ca`, `barrie.cioc.ca` — all **200 but NOT MINED** (ran out of time; flagged as the best unexplored source for a follow-up sweep). `211north.ca` and `211central.ca` — **403**.

## Web searches run (all with "Ontario" appended)
1. `March of Dimes Canada Home and Vehicle Modification Program regional office Barrie Simcoe Ontario` — gave the correct `/programs/am/hvmp` path and the healthline record id.
2. `"March of Dimes" Barrie Ontario office employment services address phone` — gave `modcemploymentservices.ca` and the `aboutus/contact` path.
3. `health equipment loan program Barrie Orillia Midland Simcoe County wheelchair walker loan cupboard Ontario` — gave `nsmhealthline.ca` (the live host) and the loan-category ids.

**WebSearch calls used: 3.**
**ran out of search: no**

**Total tool calls: ~66** (3 WebSearch, 12 WebFetch, ~48 Bash, 3 file writes/edits + 1 CSV copy).

## Verified absences, each with its method
1. **No public ADP AUTHORIZER list for any device class except communication aids.** Method: (a) ministry device-class pages instruct "email adp@ontario.ca for a list of registered therapists in your area"; (b) CKAN `q=authorizer` returned 95 datasets, none ADP.
2. **No ADP-designated ADULT AAC clinic in Simcoe.** Method: extracted and read all 23 clinic records from the province-published CEP designation PDF; Barrie's CTNSY is the only Simcoe clinic and is paediatric-only.
3. **No facial/ocular prosthetics ADP vendor in Simcoe.** Method: City-column scan of the March-2026 facial prosthetics CSV (0 of 35 province-wide sites).
4. **Georgian Bay General, Orillia Soldiers' Memorial, Collingwood G&M and Stevenson Memorial are not ADP vendors.** Method: City-column scan of all 13 March-2026 vendor CSVs for every Simcoe place name; RVH Barrie is the only Simcoe hospital present.
5. **No ostomy / enteral / diabetes-supply ADP vendor registry exists at all.** Method: four targeted CKAN queries, all empty of ADP content.
6. **No March of Dimes regional HVMP office serving Simcoe — administered centrally from London.** Method: read MODC's complete first-party office directory (~25 offices) plus the Ontario Health atHome healthline service record; HVMP appears once, London-based, "Area Served: Ontario".
7. **No March of Dimes office in Orillia or anywhere in Simcoe except Barrie.** Method: same complete first-party directory, read end to end.
8. **No ODSP / Social Benefits Tribunal duty counsel, in Simcoe or in LAO's directory at all.** Method: enumerated every duty counsel listing LAO's own directory returns at distance 50 and 500 (all Criminal or Family), regex-scanned the result document for `social benefit|odsp|tribunal` (**0 hits**), and cross-checked LAO's service taxonomy from its sitemap — income-support appeals sit under "legal clinics", not duty counsel.
9. **No LAO office or duty counsel office in Orillia, Midland, Collingwood or Alliston.** Method: LAO directory from Orillia at distance 100 → "Showing 1 - 1 of 1 results" (Barrie, 32 km); duty counsel from Barrie at distance 50 → "Showing 1 - 4 of 4 results" (Barrie ×2, Newmarket ×2).
10. **Canadian Red Cross HELP does not operate in Ontario.** Method: first-party Red Cross page (Wayback snapshot 2026-01-06) naming the seven provinces/territories it runs in — Ontario is not among them; corroborated by its absence from all five Simcoe loan-category directory listings.
11. **No hospital-auxiliary loan cupboard and no MS Canada equipment loan listed for Simcoe.** Method: read the complete "Medical Equipment and Supplies – Loans" category for all five Simcoe catchments. **MEDIUM strength only** — an absence from a directory that still shows a COVID banner, not a first-party denial.

## What each numbered item resolved to
1. **ADP authorizers in Simcoe** → **PARTLY ENUMERABLE, and better than expected.** Authorizers proper are unpublished individuals (verified absence, method above) — EXCEPT communication aids, where **CTN Simcoe York, 165 Ferris Lane, Barrie, 705-719-4795** is the ADP-designated clinic AND is registered as both clinic and individual authorizer. **But** Ontario publishes ADP-registered **VENDORS** as March-2026 open data, which the Toronto sweep missed: **220 Simcoe vendor rows across 12 device classes**, extracted to `04_sub_a_adp_vendors_simcoe.csv`. **RVH Barrie is a registered ADP vendor for hearing aids and cochlear implant processors.** The other four candidate hospitals are not ADP vendors.
2. **March of Dimes HVMP regional office** → **ADMINISTERED CENTRALLY, NO LOCAL AGENT.** One province-wide intake at 291 King St, 3rd Fl, London ON N6B 1R8 · 1-877-369-4867 · hvmp@marchofdimes.ca. Separately, MODC has exactly one Simcoe office: **5 Quarry Ridge Road, Unit 206, Barrie ON L4M 7G1 · (705) 300-0572** (programme mix unconfirmed). No Orillia office.
3. **Equipment loan cupboards** → **THIN, AND THE PREMISE WAS WRONG.** Red Cross HELP has never/no-longer operated in Ontario at all. What actually serves Simcoe: **ALS Canada** (416-497-2267, listed as serving all five Simcoe catchments), the **Medical Mobility Assist "Loan Cupboard"** in Gravenhurst (705-333-2350 / 705-333-1572, listed for Orillia & Area only, "No restrictions" so no disability gate), **Lifemark Seniors Wellness mobile seating clinics** in Midland (seniors-scoped, likely out of scope), and the province-wide **Assistive Device Exchange** website. `simcoe.cioc.ca` is the unmined follow-up.
4. **Legal Aid Ontario** → **RESOLVED, with a structurally important negative.** **LAO Barrie District Office, 85 Bayfield Street, Suite 202, Barrie ON L4M 3A7 · (705) 737-3400** — the only LAO office within 100 km of Orillia, so the district office for all of Simcoe. Duty counsel at the **Barrie courthouse, 75 Mulcaster Street, Barrie L4M 3P2** — **Criminal** and **Superior Court of Justice Family** only. **There is no ODSP/SBT duty counsel anywhere**; ODSP appeals route to the community legal clinic we already carry.
