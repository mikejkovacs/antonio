# London (City of London + County of Middlesex's eight) — modality 04_provlocal
# Provincial/federal programme → its LOCAL DELIVERY AGENT

STATUS: IN PROGRESS (started 2026-08-21). Written early per the brief; re-saved as work proceeds.

⚠ AREA SHAPE (governs every finding below): the City of London is a single-tier city AND the
CMSM/Service System Manager for the County of Middlesex's eight lower-tier municipalities
(Adelaide-Metcalfe, Lucan Biddulph, Middlesex Centre, Newbury, North Middlesex, Southwest
Middlesex, Strathroy-Caradoc, Thames Centre). **A family in the eight is in MIDDLESEX COUNTY,
never "part of London."** Phase A measured that the designation is not the counter: OW and the
child-care fee subsidy for the eight are delivered by the COUNTY OF MIDDLESEX; social housing
routes to the CITY's Housing Access Centre.

## Repo pre-check (required by the brief)
`grep -i` against `data/local_resources.csv` + `data/programs.csv` for: CSCN, Thames Valley,
TVCC, Middlesex, Hutton, Dale Brain, McCormick, Cheshire, Four Counties, Community Networks of
Specialized Care, Passport agency, DSO. **Result: ZERO London/Middlesex bodies carried.** Two
apparent hits are false positives (a Hamilton-area note that names "Cheshire Independent Living
Services" only to REJECT it as an alias of an Ontario-wide body; a Hamilton note using the
phrase "four counties"). The only Community Networks of Specialized Care row carried is
`loc_cnsc_central_east`. So every entity below is NEW to Layer 1 unless marked otherwise.

(candidates follow)

---

## A. ADP (Assistive Devices Program) — the vendor map, enumerated not grepped

### ADP vendor coverage across the nine municipalities — FULL ENUMERATION of all 13 registries
- **What it is:** ADP is a provincial programme (75% of the cost of most device classes) but it is
  *consumed* locally: a family must physically reach a **registered vendor**. Ontario publishes the
  vendor registries — and only the vendor registries — as open data.
- **Who runs it:** Ministry of Health, Assistive Devices Program (provincial). The local layer is
  the private/retail vendor network.
- **Method (per the brief — enumerate a register, never grep it for the area name):** I pulled the
  CKAN package list from `data.ontario.ca` (`/api/3/action/package_search`), enumerated every ADP
  vendor package, downloaded **all 13 English CSVs** (the French mirrors are duplicates), parsed
  **4,908 vendor rows**, and grouped by the `City` column — 230 distinct city values — then matched
  against the full community-name list for all nine municipalities from Phase A (Strathroy, Mount
  Brydges, Melbourne, Glencoe, Wardsville, Appin, Newbury, Parkhill, Ailsa Craig, Nairn, Lucan,
  Granton, Clandeboye, Ilderton, Komoka, Kilworth, Arva, Delaware, Coldstream, Dorchester,
  Thorndale, Putnam, Nilestown, Mossley, Crampton, Kerwood, Napier, Muncey, and ~20 more hamlets).
- **Refresh date on the registries:** every one of the 13 CSVs carries `last_modified`
  **2026-03-25**, filename stem `…_en_march_2026.csv`. That is the currency evidence, and it is
  **five months old** — treat as STRONG for existence/catchment, WEAK for currency (a vendor that
  closed in June 2026 is still listed).

**Result by device class:**

| ADP device class | vendors in the City of London | vendors anywhere in the eight Middlesex municipalities |
|---|---|---|
| Respiratory equipment & supplies | 50 | **ZERO** |
| Communication aids | 5 | **ZERO** |
| Hearing aids & FM systems | 36 | **7** |
| Cochlear-implant replacement speech processor | 5 | **ZERO** |
| Teletypewriters (TTY) | 1 | **ZERO** |
| Ocular / maxillofacial (facial) prosthetics | 3 | **ZERO** |
| Mobility aids | 53 | **1** |
| Home oxygen therapy | 5 | **ZERO** |
| Pressure garments & pumps | 3 | **ZERO** |
| Custom orthotic braces | 4 | **ZERO** |
| Limb prosthetics — conventional | 4 | **ZERO** |
| Limb prosthetics — myoelectric | 3 | **ZERO** |
| Visual aids | 7 | **ZERO** |

⚠ **ELEVEN of the thirteen device classes have ZERO registered ADP vendor anywhere in Middlesex
County.** Only hearing aids and mobility aids exist outside the city at all.

**Every Middlesex vendor, in full (these are all of them):**

| Vendor | Class | Address | Municipality | Postal | Phone |
|---|---|---|---|---|---|
| Amplifon | Hearing aids | 2135 Dorchester Rd | **Dorchester** (Thames Centre) | N0L 1G2 | 519-494-1132 |
| Amplifon | Hearing aids | 248 Main St | **Glencoe** (Southwest Middlesex) | N0L 1M0 | 519-287-5757 |
| Amplifon | Hearing aids | 9909 Glencoe Dr | **Komoka** (Middlesex Centre) | N0L 1R0 | 519-471-1115 |
| Amplifon | Hearing aids | unit B3, 10 Metcalfe St W | **Strathroy** (Strathroy-Caradoc) | N7G 3Z1 | 519-685-0002 |
| Connect Hearing – Strathroy | Hearing aids | unit A9, 70 Carroll St E | **Strathroy** | N7G 4G2 | 519-205-2007 |
| HearingLife | Hearing aids | unit E, 39 Front St E | **Strathroy** | N7G 1Y5 | 519-245-8406 |
| Ridgetown Hearing Healthcare Inc. | Hearing aids | 77 Anishinaabeg Dr | **Muncey** — ⚠ Chippewas of the Thames First Nation, not an ordinary municipal locality | N0L 1Y0 | 519-289-0325 |
| Paul Bossons Pharmacy Ltd. | Mobility aids (ambulation aids) | 35 Front St W | **Strathroy** | N7G 1X5 | 519-245-3810 |

⚠ **VERIFIED ABSENCE, named per municipality — FOUR of the eight have ZERO ADP vendors of ANY
class: Adelaide-Metcalfe · Lucan Biddulph · Newbury · North Middlesex.**
- **Grain:** the province's own complete vendor registry for each of 13 device classes, City column.
- **Method:** full enumeration of 4,908 rows, not a name grep.
- **Source:** data.ontario.ca CKAN, 13 CSVs, refreshed 2026-03-25.
- **Why this matters here and nowhere else:** cross-referenced against Phase A's transit finding,
  **Adelaide-Metcalfe, Newbury, North Middlesex and Southwest Middlesex are also the four
  municipalities touched by NO County Connect route.** Three of those four (Adelaide-Metcalfe,
  Newbury, North Middlesex) therefore have **neither a vendor nor a bus**. A Newbury family
  (pop. 439) collecting a wheelchair, a CPAP or a walker has no vendor in the village, none in the
  county for that class, and no transit — the nearest of any class is a hearing-aid office in
  Glencoe. **The real answer for them is London (≈55 km) plus VON Accessible Transportation or
  Four Counties Community Transit** (see §F).
- **Confidence: HIGH** for the enumeration and the zero-counts; **medium** for currency (5-month-old
  registry).
- **Already carried?** `grep -i` on `data/local_resources.csv` / `data/programs.csv`: **no ADP
  vendor rows and no London/Middlesex vendor of any kind.** ADP itself is carried as a programme.

### ⚠ ADP AUTHORIZERS — and a correction to my OWN first finding
**I first wrote that Ontario publishes no authorizer list for any device class. That is wrong for
exactly one class, and I only found it by reading the `Device` column of every file rather than
counting rows.** Both sides, plainly:
- **What I wrote first:** "Ontario publishes vendor registries as open data. It publishes **no
  authorizer list** — for any device class."
- **What the data actually says:** twelve of the thirteen CSVs carry only device-type values
  (`Ambulation Aids`, `Seating`, `Wheelchairs (Manual)`, `Wheelchairs (Power)`, `Hearing Aids`,
  `Home Oxygen`, `Orthotic Devices`, …). **The `communication_aids` file does NOT — its `Device`
  column holds exactly two values: `Communication Aids (Clinics)` (43 rows province-wide) and
  `Communication Aids (Individual Authorizers)` (45 rows province-wide).**
- **Corrected finding: Ontario publishes an ADP AUTHORIZER register for ONE device class —
  communication aids — and it is hidden inside a dataset titled "vendors."**

**The London-area communication-aid authorizers and clinics, in full (there are no others in the
service area, and none in Middlesex County):**

| body | role | address | phone |
|---|---|---|---|
| **Thames Valley Children's Centre** | **Clinic** AND **Individual Authorizer** | 779 Base Line Rd E, London | **519-685-8680** |
| **Star Computer Services** | **Clinic** AND **Individual Authorizer** | 5760 Colonel Talbot Rd, London | 519-430-8305 |
| **The University of Western Ontario** | **Individual Authorizer** only | 1201 Western Rd, Elborn College Room 1231, London | 519-661-2021 |

TVCC's own record corroborates it: its **Augmentative Communication** service states "**Assistive
Devices Program – Authorized vendor of government-subsidized assistive devices**" and gives
**519-685-8700 ext 53478 · acs@tvcc.on.ca** with the eligibility written per stream (Face-to-Face
Communication; Face-to-Face – Access; Writing) and "**Referral required**" — non-clients "fill out
[the] questionnaire together with [a] community therapist * families should call if they don't have
a community therapist" (`southwesthealthline.ca/displayService.aspx?id=191768`, last completely
updated **December 3, 2025**).

**For the other twelve classes the original finding stands:** no authorizer register is published,
and `assistive-devices-application-management-adam-system` (the ADP's own application system, which
is where such a register would live) carries **zero resources**. The authorizer is reached through
the clinical route — **TVCC/SAMS for children's seating, Parkwood Institute for adults' (§I), an
audiologist for hearing.**

**Named London vendors for the thin classes** (useful because these are the classes with ZERO
county presence): limb prosthetics — Forest City Prosthetics, Hamilton Prosthetics & Orthotics of
London, London Prosthetics Co., Southwestern Prosthetics and Orthotics · orthotic braces — Creative
Orthotic Solutions, Custom Orthotics of London, + the two above · home oxygen — Breathe Easy,
London Home Respiratory, Medigas, Vitalaire, Western ProResp · lymphedema garments/pumps —
Coulter's Pharmacy, McNiece TENS, Yurek Home Healthcare · **TTY — a SINGLE vendor in the entire
service area: Canadian Hearing Services, 301 Oxford St W Unit 4, 866-518-0000** (see §H) · cochlear
replacement processors — Connect Hearing London Byron, London Audiology Consultants (×2), **London
Health Sciences Centre University Campus Cochlear Implant Program**, UWO · visual aids — Access
Vision Communications, Star Computer Services, and three optometrists including one at St. Joseph's
Ivey Eye Institute.

---

## B. Developmental services — CSCN, DSO SWR, Passport

### ⚠ REFINEMENT TO PHASE A: CSCN and DSO SWR are ONE ADDRESS WITH TWO DIFFERENT PHONE NUMBERS
Phase A wrote the pairing as "**1-519-438-4783 ext. 1, toll-free 1-855-437-6797** — one agency for
all nine". That collapses two lines that CSCN's own contact page keeps apart, and a family that
dials the wrong one gets the wrong queue. **Both sides quoted:**
- **Phase A (our carried note):** "CSCN / DSO = 171 Queens Ave Suite 750, London N6A 5J7,
  1-519-438-4783 ext. 1, toll-free 1-855-437-6797".
- **CSCN's own contact page (`https://www.cscn.ca/contact`, via r.jina.ai, LOADED-OK), verbatim
  and as two separate headed blocks at the SAME address:**
  > "**Community Services Coordination Network** — 171 Queens Avenue, Suite 750, London, Ontario,
  > N6A 5J7 · Phone: 519.438.4783 · Toll-free Phone: **1.877.480.2726**"
  > "**Developmental Services Ontario - South West Region** — 171 Queens Avenue, Suite 750,
  > London, Ontario, N6A 5J7 · Phone: **519.963.1891** · Toll-free Phone: 1.855.437.6797"
- **Verdict:** both numbers Phase A gives are real, but they belong to different services.
  **CSCN/Passport/Children's Intake = 519-438-4783 · 1-877-480-2726.**
  **DSO SWR (the eligibility + application door) = 519-963-1891 · 1-855-437-6797.**
- ⚠ **A live defect on CSCN's own Passport page:** the visible toll-free text reads
  "1-877-480-2726" but the `tel:` href behind it is `tel:1.855.437.6797`, and the visible
  "519-438-4783" sits on `tel:519.963.1891`. **A mobile user tapping the number on
  `cscn.ca/passport-program-1` is dialled to the DSO line, not the Passport line.** Take the
  numbers from `/contact`, not from `/passport-program-1`.

### ⚠ THREE CSCN SERVICE AREAS, NOT ONE — and only one of them is the ten-county area
This is the measured "three different service areas and no row may give them one" trap, and it
fires inside a single agency here. All three quotes are first-party:
- **Passport (`/passport-program-1`):** "Community Services Coordination Network is the Passport
  Agency serving people who live in the following communities: Bruce County · Chatham-Kent · Elgin
  County · Grey County · Huron County · **London-Middlesex** · Oxford County · Perth County ·
  Sarnia-Lambton · Windsor-Essex" — **ten**.
- **DSO South West Region (`/developmental-services-ontario-1`):** "DSO South West Region includes
  **London/Middlesex**, Windsor/Essex, Chatham/Kent, Sarnia/Lambton, Elgin, Oxford, Huron, Perth,
  Grey and Bruce Counties." — **ten**.
- **Children's Services (`/children-s-services`):** "Our Children's Services team offers services
  to the following areas: Elgin County · Huron County · **London-Middlesex** · Oxford County ·
  Perth County" — **FIVE**. Chatham-Kent, Sarnia-Lambton, Windsor-Essex, Grey and Bruce are NOT in
  the children's catchment.
- **All three include London-Middlesex, so all nine municipalities are covered by all three.** The
  distinction matters for a row's catchment field, not for this area's answer.

### Community Services Coordination Network (CSCN) — Passport agency + DSO SWR + Children's Services
- **What it is:** the single non-profit that holds three separate MCCSS mandates for this area —
  Passport agency, DSO application/eligibility office, and children's complex-needs coordination.
- **Who runs it:** CSCN, an MCCSS transfer-payment agency (provincial programme delivered locally).
- **Which municipalities:** **all nine** — City of London and all eight Middlesex municipalities.
  **A Strathroy-Caradoc, Newbury or Parkhill family deals with the SAME London office as a London
  family.** There is no county-tier alternative and no satellite: CSCN's contact page lists five
  locations (London, Owen Sound, Stratford, Windsor — the last three are DSO offices for other
  parts of the region) and **none of them is in Middlesex County.**
- **Passport intake mechanics (the thing the task asked for):** you do **not** apply to CSCN. From
  `passportfunding.ca`: "If you are interested in applying to the Passport Program and live in one
  of the ten county areas … please contact the **DSO South West Region (DSO-SWR)**." So the
  sequence is **DSO SWR confirms developmental-disability eligibility → the person is put forward
  for Passport → CSCN administers the funding**. Passport-side questions afterwards go to CSCN on
  519-438-4783 (its own page: "please leave us your contact information and a detailed message …
  and one of our Passport Coordinators will contact you").
- **Hours:** "Services available from 8:30 a.m. to 4:30 p.m. Monday to Friday" (`/contact`).
- **URLs:** `https://www.cscn.ca/sitemap.xml` LOADED-OK (Wix sitemap index, `pages-sitemap.xml`
  lastmod 2026) · `https://www.cscn.ca/contact` LOADED-OK via r.jina.ai ·
  `https://www.cscn.ca/passport-program-1` LOADED-OK via r.jina.ai (**direct curl + r.jina.ai
  first attempt returned a CAPTCHA warning and an EMPTY body — a sixth blocked-200 variant; a
  second r.jina.ai call returned the full text**) · `https://www.cscn.ca/children-s-services`
  LOADED-OK · `https://www.cscn.ca/developmental-services-ontario-1` LOADED-OK ·
  `https://www.cscn.ca/coordinated-services-planning` LOADED-OK.
- **Currency evidence:** the Wix `pages-sitemap.xml` and `member-profiles` sitemap carry
  **lastmod 2026-08-18** — three days before this pass. The DSO page links a "**DSO 2025-2026 Year
  In Review**" PDF.
- **Confidence: HIGH.**
- **Already carried?** `grep -i CSCN` → **0 hits** in both CSVs. NEW.

### CSCN Children's Services — five distinct provincial programmes delivered from London
All five are first-party from `https://www.cscn.ca/children-s-services` (LOADED-OK). None is
carried in `data/`. **Route for all five: phone CSCN 519-438-4783 / 1-877-480-2726 and "ask for
Children's Intake"** (that phrasing is verbatim from the CSP page).
1. **Coordinated Service Planning (CSP)** — Ontario's named programme for "children and youth with
   complex needs"; CSCN is the local lead. "A dedicated Service Planning Coordinator who will be
   your main point of contact… You won't need to repeat your story or goals to multiple providers."
2. **Residential Placement Advisory Committee (RPAC)** — "Ensuring that children and youth in
   out-of-home care receive the quality of services and support they need."
3. **Access to inpatient services at CPRI** — "Coordinates referrals for developmental disability
   inpatient services at CPRI." ⚠ **CPRI (the Child and Parent Resource Institute) is a
   Ministry-OPERATED facility physically in London** — see §C.
4. **Complex Special Needs (CSN) funding** — "Supports families of children and youth with complex
   special needs."
5. **Future Ready** — "Supporting youth with complex needs as they transition to adulthood" — the
   local 18-transition door.
Plus **FASD Services Coordination** — "Connecting children, youth, and their families affected by
Fetal Alcohol Spectrum Disorder to short term supports."

### ⚠ REACH OUT — the local crisis line, found on CSCN's "Need Help Now" page
- **What it is:** the 24/7 mental-health crisis and information line for this area.
- **Catchment, in CSCN's own words:** "**Elgin, Middlesex, Oxford and London – REACH OUT
  519-433-2023 or 1-866-933-2023**" (`https://www.cscn.ca/need-help-now`, LOADED-OK). One line for
  all nine municipalities.
- **Also on that page — CSCN's own urgent line:** "If you are in urgent need of support (i.e. your
  **unpaid caregiver is no longer able to care for you**, you are homeless, or your well-being is
  at risk), please call us at **1-877-480-2726**." That is the developmental-services urgent-response
  door for this area, and the caregiver-breakdown trigger is stated explicitly.
- **Already carried?** `grep -ic 'REACH OUT'` → 3 hits in local_resources.csv, 1 in programs.csv —
  ⚠ **but `519-433-2023` and `1-877-480-2726` both return ZERO hits**, so the existing hits are the
  English phrase "reach out", not this agency. Treat as NEW; the verifier should confirm.

---

## C. Children's treatment centre — Thames Valley Children's Centre (TVCC)

### ⚠ THE HEADLINE FIND OF THIS MODALITY: **TVCC HAS A SITE IN STRATHROY**
Phase A carried TVCC as one London address (779 Base Line Road East). **It is not one site — it is
nine, and one of them is inside Middlesex County.** From `https://www.tvcc.on.ca/maps-and-directions`
(LOADED-OK, 8,213 bytes, browser UA, direct curl — tvcc.on.ca never blocked me):

| TVCC site | address | phone | in this service area? |
|---|---|---|---|
| **London – South** (main) | 779 Base Line Road East, London N6C 5Y6 | 519.685.8700 · toll-free 1.866.590.8822 | ✅ City of London |
| **London – North** | 745 Fanshawe Park Road West, Unit 4, London N6G 5B4 | 519.930.2533 | ✅ City of London |
| **Strathroy** | **114 Albert St., Strathroy ON N7G 1V5** | **519.245.0999** | ✅ **Strathroy-Caradoc — the only children's-treatment site in Middlesex County** |
| Chatham-Kent | 220 Riverview Drive, Chatham N7M 5Z8 | 519.352.8248 | outside |
| Owen Sound | 1717 Second Ave E, Suite 200 Box 206 N4K 6V4 | 519.370.0777 | outside |
| St. Thomas | 34 Churchill Crescent, St. Thomas N5R 1N9 | 519.633.6388 | outside |
| Sarnia | 1086 Modeland Road, 1020 Building Suite 100 South N7S 6L2 | 519.542.2644 | outside |
| Stratford | 59 Lorne Ave E (Units C&D), Stratford N4Z 1A1 | 519.275.2562 | outside |
| Windsor | 3295 Quality Way, Suite 401, Windsor N8T 3R9 | 519.967.9214 | outside |

**What a family in the EIGHT actually deals with:** the London main site for intake and most
clinics, but **Strathroy for what is delivered there** — and Strathroy is ~35 km closer for a
Strathroy-Caradoc, Southwest Middlesex, Adelaide-Metcalfe or Newbury family. ⚠ I could not
establish **which services run at the Strathroy site**; the page gives address and phone only.
That is the single highest-value unresolved item in this modality — see the hunt record.
- ⚠ Note the Chatham-Kent site is **N7M 5Z8 — the same postal code as the Erie St. Clair
  Ontario Health atHome office** in Phase A's Newbury split. A Newbury family's atHome branch and
  a plausible TVCC site are in the same building complex in Chatham.

### TVCC intake — one door, and parents CAN self-refer
- **Route (verbatim, `https://www.tvcc.on.ca/tvcc-referral-forms`, LOADED-OK):** "Download, print
  and complete the PDF referral form and **fax it to TVCC at 519.685.8705** or mail to TVCC, 779
  Base Line Road E., London ON N6C 5Y6 **Attention: INTAKE**."
- **Three referral tracks, and they use different forms:**
  - "**Self-refer my Child/Youth or Community Referral**" → TVCC Self Referral Form (+ the
    Preschool Speech and Language form if the child is preschool-aged with speech concerns).
    **No physician needed.**
  - "**Physicians Making a Referral**" → TVCC Physicians Referral Form (+ a PABICOP supplementary
    form for the Paediatric Acquired Brain Injury Community Outreach Program).
  - "**Refer for School Therapy Services**" → TVCC STS Referral Form + a discipline form (OT/PT or
    SLP) + Student Background / Update forms.
- **Intake Coordinator: 519.685.8716 (London calling area) · 1.866.590.8822 ext 58716 (toll free).**
  Quoted: "If you have any questions about eligibility criteria, please contact an Intake
  Coordinator at…"
- **Confidence: HIGH.** **Already carried?** `grep -i 'Thames Valley'` / `'TVCC'` → **0 hits.** NEW.

### School Therapy Services — the route is THROUGH THE SCHOOL, not the parent
This is the specific thing the task asked me to settle, and the answer is a constraint a caregiver
needs to hear. From `https://www.tvcc.on.ca/program/school-therapy-services` (LOADED-OK):
- Catchment, first-party: "TVCC provides School Therapy Services in publicly funded schools in
  **London, Middlesex**, Elgin, Oxford, Huron, Perth, Grey and Bruce counties."
- ⚠ Plus, and this is not in Phase A: "**TVCC also provides OT, PT and SLP services for students at
  Standing Stone School on the Oneida Nation of the Thames and Antler River School on the
  Chippewas of the Thames First Nation.**" Both First Nations sit inside the geography of this
  service area (Chippewas of the Thames = the Muncey area within Strathroy-Caradoc).
- ⚠ **A parent cannot self-refer to School Therapy.** Verbatim: "School Therapy Services need to be
  initiated through your child's school. **Speak to your School Principal** to access these
  services." Step 2: "**With consent from you, the school team will make a referral** … Referrals
  are **prioritized based on urgency/severity of need**."
- **Waitlist, in TVCC's own words:** "If the student is **placed on a waitlist for service**, the
  school will receive confirmation. Before service will start, the family and school will be
  contacted by the therapist." ⚠ **No wait time is published anywhere on the site** — and note the
  confirmation goes to the SCHOOL, not the family, so a parent can be waiting without knowing it.
- Structural context TVCC states: "In Ontario schools, Children's Treatment Centres **either
  provide or contract other agencies** to provide OT, PT and some SLP services."

### SmartStart Hub at TVCC — the coordinated-access door, and it covers all nine
- **What it is:** Ontario's SmartStart Hub programme; TVCC holds the designation for this region.
  "a **clear entry point** to services for children and families".
- **Eligibility, verbatim:** "Children aged **0 – 19, (or up to age 21 if they are in school)**,
  living in **London/Middlesex**, Elgin, Oxford, Huron, Perth, Grey, and Bruce counties may be
  eligible."
- **Route:** "calling an Intake Coordinator at **519.685.8716** (in London calling area) /
  **1.866.590.8822 ext 58716** (toll free). Or fill out the online referral form, check the box
  '**SmartStart Hub Services**'."
- **Disability hook:** the hub's stated focus areas are the child's ability to "move around,
  perform daily activities such as feeding or getting dressed, understand other people or tell
  people what they want, get along with others, understand how behaviour impacts their ability to
  participate."
- **URL:** `https://www.tvcc.on.ca/smartstart-hub-tvcc` LOADED-OK. Also
  `/resource/smartstart-hub-questions-answers`.
- **Confidence: HIGH.** So the answer to "is there a SmartStart Hub in this area?" is **YES, at
  TVCC, one hub for all nine municipalities.**

### TVCC Seating and Mobility Service (SAMS) — the paediatric ADP authorizer for this area
This is the local answer to "who authorizes an ADP wheelchair for a child here?", and it closes
half of the ADP authorizer gap in §A.
- **Catchment, verbatim (`https://www.tvcc.on.ca/program/seating-and-mobility`, LOADED-OK):**
  "Seating and Mobility Services (SAMS) covers the Southwestern Ontario Counties of **Middlesex**,
  Elgin, Huron, Perth, Grey, Bruce, Oxford **and the City of London**." — note it names Middlesex
  and London *separately*, exactly the distinction this area needs.
- **Scope:** "assessment and recommendations for seating (positioning) and wheeled mobility devices
  including manual and power wheel chairs". ⚠ **Explicit exclusion, quoted:** "There are other
  mobility aids such as **walkers and crutches, but these are not prescribed through our Seating
  and Mobility Service**."
- **Route:** existing TVCC clients go through their own therapist; **non-clients fill out a TVCC
  Referral form and "Check the box for Seating and Mobility"**, then complete the SAMS referral
  with a community therapist. "If you don't have a community therapist and you need assistance
  completing the questionnaire, contact us at **519-685-8700 ext 53395**."
- **What to expect:** "Initial appointments are **one and a half hours** long… you will meet with
  one or more seating therapists and a **seating technician**."

### TVCC Adaptive Technology Service (ATS) — custom-built equipment, at cost
- "We design and custom make equipment… custom bath seats, slant boards for school work,
  wheelchair trays, and various positioning devices"; modifies "school chairs, standers, bicycles,
  toboggans".
- **Cost, verbatim:** "Equipment customization and fabrication are offered **at cost** for the
  technicians time and the supplies and materials. **TVCC does not make a profit** from the
  equipment." Funding "may be available through … school boards, employer extended benefits,
  **Easter Seals** or Community and Social Services."
- **Contact:** 519-685-8700 ext 53395 · ATS@tvcc.on.ca (`/program/adaptive-technology-ats`,
  LOADED-OK).

### TVCC's other named programmes in this area (enumerated from its sitemap, 272 URLs)
`/program/` nodes, all reachable: preschool-speech-and-language (**tykeTALK**, its own micro-site
at `/tyketalk` with 40+ pages) · infant-hearing-program · blind-low-vision-eip · school-therapy-
services · seating-and-mobility · adaptive-technology-ats · splinting-and-casting · social-work-
service · therapeutic-recreation · adapted-fitness · parent-mentor-service · acquired-brain-injury
(**PABICOP**) · cleft-lip-and-palate · amputee · cerebral-palsy · continence · orthopaedic ·
neuromuscular-clinic · **developmental-paediatric-assessment-clinic** · rett-syndrome ·
spina-bifida · velopharyngeal-dysfunction · torticollis · brachial-plexus · **dental-funding** ·
kids-block · horizons-towards-future (transition) · and the OAP-adjacent behavioural set
(pivotal-response-treatment, JASPER, social-abcs, talk-me).
⚠ **`/program/dental-funding` and `/resource/funding-families` / `/resource/funding-guide` /
`/resource/funding-mobility-equipment` are exactly the "operational tail" this project keeps
missing** — flagged for the verifier, not opened in full here.

---

## D. ODSP, SSAH/ACSD, Ontario Works — from the province's OWN office register

⚠ **Method note that matters for every line below.** Ontario's Social Assistance Office Finder is a
JS app at `http://www.officelocator.mcss.gov.on.ca/` (ontario.ca/page/social-assistance-office-
locations **307-redirects** to it). I found its AJAX endpoint in the page source
(`jx.load("connector.aspx?lang=en_CA&q=" + _search …)`) and drove it directly. **The search term
must be LOWER-CASED** — `doSearchTextBox()` calls `.toLowerCase()` before the request, and the
endpoint returns the "no match" message for `Strathroy` but a full table for `strathroy`. That is a
seventh silent-failure variant: **a correct query in the wrong case returns a polite, confident
"no match" that reads exactly like an absence.** I swept **41 terms** across all nine
municipalities (every settlement name plus the FSAs).
⚠ **The locator sorts by DISTANCE and returns the nearest few offices; it does not assert an
exclusive catchment.** That is why `n6a` (downtown London) returns the Windsor ACSD office and why
`muncey` returns the Sarnia ODSP office. Read it as "these offices exist and this one is closest",
not as "this is your office" — the residency rules in Phase A are the real filter.

### ODSP — ONE office for all nine municipalities, and it is in London
- **London Regional Office (ODSP)** — **217 York Street, Box 5217, Suite 203, London, N6A 5R1** ·
  **(519) 438-5111** · toll-free **1-800-265-4197**.
- **Which municipalities:** returned as the ODSP office for **every one of the 41 terms swept** —
  london, all 17 London FSAs, kerwood, napier, lucan, granton, clandeboye, ilderton, komoka, arva,
  delaware, coldstream, kilworth, newbury, N0L 1Z0, parkhill, ailsa craig, nairn, glencoe,
  wardsville, appin, strathroy, mount brydges, melbourne, muncey, dorchester, thorndale, putnam,
  nilestown.
- ⚠ **VERIFIED ABSENCE: there is NO ODSP office anywhere in Middlesex County.** Grain: the
  province's own per-address office register. Method: 41-term enumeration of the register's AJAX
  endpoint, not a name grep. **A Newbury family drives ~55 km to London; a Parkhill family ~45 km.**
- **The one exception worth naming:** `muncey` returns **both** the London Regional Office and
  **Sarnia Local Office (ODSP), 162 Lochiel St, Suite 100, Sarnia N7T 8H4, (519) 337-3735 /
  1-800-663-7633**. Muncey is Chippewas of the Thames First Nation; the second result is a
  proximity artefact of the sort described above, but a First Nations member may in fact be served
  differently, and I could not settle which.
- **Confidence: HIGH** on the office; **high** on the county-wide absence.
- **Already carried?** the repo carries `loc_odsp_burlington_office` — a DIFFERENT area's office.
  **No London ODSP office is carried.** NEW.

### ⚠ SSAH and ACSD — the local delivery agent, and it is the SAME BUILDING as ODSP
This is the piece the task asked for on SSAH, and the register answers it directly.
- **London (ACSD) Office** — **217 York Street, Suite 203, London N6A 5P9 · PO Box 5217, London
  N6A 5P9** · **519-438-5111** · Fax **519-672-9510** · toll-free **1-800-265-4197** ·
  **acsdssah.london@ontario.ca**.
- **What it is:** the MCCSS regional office that administers **ACSD (Assistance for Children with
  Severe Disabilities)** and **SSAH (Special Services at Home)** for this area — the email address
  the province publishes is literally `acsdssah.london@ontario.ca`, which is why one office answers
  both programmes.
- **Which municipalities:** returned for **all nine**, including every one of the eight county
  towns (kerwood, napier, lucan, granton, clandeboye, ilderton, komoka, arva, delaware, coldstream,
  kilworth, newbury, parkhill, ailsa craig, nairn, glencoe, wardsville, appin, strathroy, mount
  brydges, melbourne, muncey, dorchester, thorndale, putnam, nilestown). **A family in the eight
  deals with the London MCCSS office for SSAH — there is no county-tier alternative.**
- ⚠ **This closes a real gap: neither SSAH nor ACSD has a public "where do I send it" page keyed to
  a municipality; the office finder is the only place the address and the mailbox appear together.**
- **Confidence: HIGH** (first-party provincial register, returned consistently across 26 county
  terms). **Already carried?** `grep` for `acsdssah` / `217 York` → **0 hits.** NEW.

### Ontario Works — the register CORROBORATES Phase A's two-body finding, and adds an address
The finder returns **two OW offices** for essentially every term in this area, which is exactly
Phase A's split rendered by the province itself:
- **County of Middlesex (OW)** — **399 Ridout Street North, London, N6A 2P1** · **519-434-7321
  ext 2** · **1-833-932-2297** · **humanservices@middlesex.ca**
- **London Office (OW)** — **355 Wellington St, Suite 248, P.O. Box 5045, London, N6A 4L6** ·
  **519-661-4520** · **519-661-4889** · **1-833-932-2297**
- ⚠ **Two things Phase A did not have.** (1) **The County of Middlesex's OW office of record is
  physically IN THE CITY OF LONDON** at 399 Ridout St N — the same address as County
  administration — not in Strathroy. Phase A's "offices in Strathroy, London, Parkhill or Glencoe"
  is the County's own list of *interview* locations; the province registers only the London one.
  Both are true; a row must not print one as the other. (2) **`1-833-932-2297` is shared by BOTH
  offices**, so it cannot be used to tell a caller which body holds their file. Phase A attributed
  it to the City alone.
- ⚠ **`humanservices@middlesex.ca` is a live, un-obfuscated County email** — worth noting because
  `middlesex.ca` ROT13-obfuscates its own on-page addresses, so a scrape of the County site records
  `@email` and misses this. The province's register carries the real one.

---

## E. Employment Ontario — the City of London IS the body for the eight

### London Regional Employment Services (LRES) — the Employment Ontario Service System Manager
- **What it is:** the SSM for the **London catchment area**, one of Ontario's 15. Under Employment
  Services Transformation, **Ontario Works Employment Assistance and ODSP Employment Supports are
  folded into Employment Ontario** — which is the settled point in the task brief (the surviving
  ODSP-ES directives are scoped "only for First Nations sites"), and LRES is where they land here.
- **Who runs it:** the **City of London** (municipal, holding a provincial transfer-payment
  agreement) — so this is the one major provincial programme where **the City genuinely is the body
  a Middlesex family deals with**, unlike OW and child-care subsidy.
- **Catchment, first-party and verbatim** (City of London 2024–2027 Business Plan, "London Regional
  Employment Services", `https://london.ca/sites/default/files/2026-02/London%20Regional%20Employment%20Services%20Secured.pdf`,
  read via r.jina.ai, LOADED-OK): "**London Regional Employment Services (LRES) is the lead for
  employment services delivery across the London catchment area that includes the City of London,
  County of Middlesex, St. Thomas–County of Elgin, and County of Oxford.**"
- **Confirming the mandate:** "The City of London has entered into a **Transfer Payment Agreement
  with the Province of Ontario (Ministry of Labour, Immigration, Training and Skills Development)**
  to lead this service area." Budget **$31,967,000 gross per year, 2024–2027, offset 100% by
  provincial revenue — "$0.00 … Of the … Net Property Tax Supported Budget"**.
- **Contact:** **355 Wellington Street, London, ON · 519-661-2525 · LRES@LRESNetwork.ca**
  (footer of every `london.ca/lresnetwork/*` page).
- **URLs:** `https://london.ca/lresnetwork` LOADED-OK 35,581 b ·
  `https://london.ca/lresnetwork/service-providers/county-middlesex` LOADED-OK ·
  `.../city-london` LOADED-OK · `https://london.ca/newsroom/city-london-selected-service-system-manager-london-catchment-area`
  LOADED-OK (dated **Thursday, March 9, 2023**).
  ⚠ **All of these needed a browser User-Agent** — the Phase A "403 is transient, retry it" rule is
  refuted; with a browser UA every london.ca path returned 200 first time. **`london.ca/sitemap.xml`
  is a 299-byte INDEX; paginate `?page=1..3` for the full 3,570 URLs.**
- **Currency evidence:** the Middlesex provider page carries "**Last modified: Wednesday, April 01,
  2026**".
- **Confidence: HIGH.** **Already carried?** `grep -i 'London Regional Employment'` → **0 hits.** NEW.

### ⚠ The four EO providers serving the EIGHT — and three of them have a disability stream
From `https://london.ca/lresnetwork/service-providers/county-middlesex`, whose own opening sentence
enumerates the area correctly: "**The County of Middlesex encompasses the Township of Adelaide
Metcalfe, Township of Lucan Biddulph, Municipality of Middlesex Centre, Municipality of Southwest
Middlesex, Municipality of North Middlesex, Municipality of Strathroy-Caradoc, Municipality of
Thames Centre, and the Village of Newbury.**"

| provider | disability hook (quoted) | where, in the eight | site |
|---|---|---|---|
| **Community Employment Choices** | general — "supports businesses and job seekers in meeting the labour market needs of Middlesex County" | ⚠ **"locations at the Parkhill Library, in Strathroy and the Glencoe Library"** — the only EO storefronts physically inside the county, and two of them are in LIBRARIES | `communityemploymentchoices.ca` |
| **Employment Solutions** | ✅ "**help individuals with disabilities find work**, and help employers create opportunities … case management, job search programs, candidate development and coaching" | serves the county from London | `empsol.ca` |
| **LEADS Employment Services** | ✅ "**Since 1986, LEADS has been providing specialized and customized services for people with disabilities and/or employment-related barriers throughout Southwestern Ontario**" | county-wide | `leadsservices.com` |
| **Youth Opportunities Unlimited (YOU)** | youth-barrier, not disability-specific — "helped lead youth in **London and Middlesex County**… basic needs and housing; access to physical, mental or dental health care" | county-wide | `you.ca` |

⚠ **Community Employment Choices' three county storefronts (Parkhill / Strathroy / Glencoe) are the
single most useful rural-access fact in this section** — and note **Parkhill (North Middlesex) and
Glencoe (Southwest Middlesex) are two of the four municipalities with no transit and no ADP
vendor.** Something real is present in them.

### EO providers in the City of London — five carry an explicit disability mandate
From `https://london.ca/lresnetwork/service-providers/city-london` (LOADED-OK):
- ✅ **ATN Access for Persons with Disabilities Inc.** — "serves people with disabilities and all
  types of barriers" (`atn.ca/find-work`)
- ✅ **Employment Solutions** (`empsol.ca`) — same as above
- ✅ **Hutton House** — "**promotes and supports persons with disabilities** through learning and
  life enhancing programs" (`huttonhouse.com`)
- ✅ **LEADS Employment Services** (`leadsservices.com`)
- ✅ **March of Dimes** — "maximize the independence, personal empowerment, and community
  participation of people with disabilities" (`modcemploymentservices.ca`) — ⚠ **March of Dimes IS
  already carried in `data/` under other areas; this is the duplicate-risk case the brief names.
  Verify the catchment field before authoring anything.**
- General (no disability-specific mandate stated): Collège Boréal (French-language),
  Fanshawe College – Community Employment Services London, Goodwill Career Centre, London Training
  Centre, WIL Employment (`willemployment.ca`), Employment Options (`employmentoptions.ca`),
  Pathways EHC (`pathwaysehc.ca`), Youth Opportunities Unlimited.
- **Already carried?** `grep -i` for LEADS Employment / leadsservices / Youth Opportunities
  Unlimited / Community Employment Choices / empsol → **0 hits each.** All NEW.

---

## F. ⚠ THE RURAL-TRANSPORT THREAD — Phase A's highest-value open item, now largely settled

**Method:** the authoritative index for this area is **`southwesthealthline.ca`**, which its own
footer identifies as "Provided as a health and community service by **Ontario Health atHome**" —
i.e. it is the LHIN-successor's own directory, not a third-party list. Its region for this area is
literally named "**London and Middlesex**" (`index.aspx?region=London`). I drove its **taxonomy**,
not keyword search, per the brief: `listCategories.aspx?id=10012` (Home Health and Community
Supports, 61 nodes) and `id=10014` (People with Disabilities, 22 nodes), then enumerated the two
transportation nodes in full.
⚠ **The brief's two-alphabetical-runs warning is exactly right and the platform labels the break
explicitly**: each listing renders "These services are **located in** London and Middlesex" and
then "These services are **located outside of** London and Middlesex, **but provide service to**
London and Middlesex." Reading them as one list is what turns an out-of-area provider into a local
one — and it is precisely how **Four Counties** would be mis-recorded.

### The complete accessible-transportation set for London and Middlesex (node 10109)
**Located IN London and Middlesex:** Care Ride Mobility (519-281-3351) · **LTC – Community Bus**
(450 Highbury Ave N, 519-451-1347) · **LTC – Specialized Transit** (bookings 519-453-3444) ·
Shuttle Me Health (226-503-4487) · **VON Middlesex-Elgin – Middlesex-DORCHESTER Office** ·
**VON Middlesex-Elgin – Middlesex-STRATHROY Office** · Voyago – Voyageur Medical Transportation
(573 Admiral Court, London, 519-455-4579) · White Wings Home Care and Transportation (519-615-7621).
**Located OUTSIDE but serving in:** **Four Counties Community Transit** · Oneida Nation of the
Thames – Health and Wellness Services – Medical Transportation · Angels of Flight Canada · Emery
Mobility · Hope Air · MedEvac Canada · NUPT · Rapid City Transportation · Unity MedLift.

### ⚠ VON HAS **TWO** MIDDLESEX OFFICES, NOT ONE — Phase A carried only the Strathroy one
| | VON Middlesex-STRATHROY | VON Middlesex-DORCHESTER |
|---|---|---|
| Address | 274 Head St N, Strathroy N7G 4L7 | **Dorchester Community Centre, 2066 Dorchester Rd, Dorchester N0L 1G2** (Thames Centre) |
| Phone | 519-245-3170 | **519-268-7028** · toll-free **1-866-252-1113** · fax 519-268-2972 |
| Contact | **Kelly Noakes – Program Supervisor, 519-245-3170 ext 6410, kelly.noakes@von.ca** | — |
| Accessible + ambulatory available in (verbatim) | "**Strathroy-Caradoc, Thames Centre**, Aylmer, East Elgin, St Thomas and Central Elgin" | "**Dorchester, London, Thorndale and surrounding areas**" |
| Area Served (the index's own field) | "**Elgin and Middlesex**" | "**Rural Middlesex and area**" |
| Eligibility (verbatim) | "Older adults **and adults with disabilities**" | same |
| Fees / booking | "Set fee" · "Call * pre-booking required" | same |
| Record last completely updated | **September 24, 2025** | **June 15, 2026** |
| URL | `southwesthealthline.ca/displayService.aspx?id=10862` LOADED-OK | `…?id=164615` LOADED-OK |

**⚠ CORRECTION to Phase A, both sides quoted.**
- **Phase A carried:** "Operator VON Canada, Middlesex-Elgin, **274 Head St N, Strathroy N7G 4L7**.
  Book 519-245-3170 or 1-800-265-7058 … **Coordinator Liz Dupuis, ext. 248**."
- **VON's own national location page** (`https://von.ca/en/locations/middlesex-elgin`, LOADED-OK,
  11,585 b) now gives the site as: "**London Office: 100-1151 Florence St, London ON N5W 2M7 ·
  Phone: 519-659-2273, option 0 · Toll free: 1 (866) 559-5532, option 0 · Home care:
  1-866-865-6711 · Fax: 519-659-6191**", and names the communities served as "**Elgin · London ·
  Strathroy · Thames Centre**".
- **The Ontario Health atHome directory** gives the transport contact as **Kelly Noakes, Program
  Supervisor, 519-245-3170 ext 6410**, not Liz Dupuis ext 248.
- **Verdict: do NOT ship the Phase A contact.** The Strathroy address and the 519-245-3170 line are
  corroborated by both sources and are safe. **1-800-265-7058 and "Liz Dupuis ext. 248" are
  single-sourced and contradicted by a more recent first-party record — drop them.** The correct
  toll-free numbers are VON's own 1-866-559-5532 (org) and 1-866-252-1113 (Dorchester office).

### ⚠ ANSWERING PHASE A'S OPEN QUESTION about the four transit-less municipalities
Phase A: "The municipal finder could not confirm whether VON and Four Counties actually serve
those four [Adelaide-Metcalfe, Newbury, North Middlesex, Southwest Middlesex]." The answer is
**partly yes and it is uncomfortable**:
- **Southwest Middlesex / Newbury corner — YES, via Four Counties.** Its Area Served field reads
  "**Rodney and area (Parts of Western Middlesex, Elgin, Kent and Lambton)**" and it sits in the
  index's "located outside … but provide service to London and Middlesex" run — i.e. the directory
  itself asserts it serves into this area.
- **Adelaide-Metcalfe and North Middlesex (Parkhill, Ailsa Craig) — NOT NAMED BY ANYONE.**
  ⚠ **VERIFIED ABSENCE.** *Grain:* both transportation taxonomy nodes (Accessible 10109 and
  Non-Accessible/Volunteer 10321) of the Ontario Health atHome directory for the London-and-
  Middlesex region, read in full including both alphabetical runs. *Method:* taxonomy enumeration
  of the region's own index plus each named operator's own record. *Source:*
  `southwesthealthline.ca`, records dated 2025-09 to 2026-06. **No provider in either node is
  located in, or names, Adelaide-Metcalfe, Lucan Biddulph, Middlesex Centre, Newbury, North
  Middlesex or Southwest Middlesex.** The only Middlesex-based operators of any kind are VON
  Strathroy, VON Dorchester and **Dial A Daughter (Strathroy, 519-245-4547 — private/paid, not a
  funded programme)**.
  ⚠ **BUT this is an absence of a NAMED SERVICE, not of a service.** VON Strathroy's own Area
  Served field says "**Elgin and Middlesex**" — county-wide — and VON Dorchester's says "**Rural
  Middlesex and area**". So the honest answer to a Parkhill or Kerwood family is **"VON's stated
  area covers you; its wheelchair-accessible vehicles are stationed in Strathroy-Caradoc, Thames
  Centre and Dorchester and the published lists don't name your town — phone 519-245-3170 and ask
  whether they will come to you, and expect the two-business-day notice rule."** That is a
  different, and much more useful, answer than "there is nothing."

### Four Counties Community Transit System — full record
- **Operator:** Four Counties Health Services (**Middlesex Hospital Alliance**) – Community Support
  Services. **c/o Municipality of West Elgin, 22413 Hoskins Line, Rodney, ON N0L 2C0.**
- **Contact:** **519-358-8129 · 1-800-724-3401 · linda.dunn@mha.tvh.ca** ·
  `www.mhalliance.on.ca/service/outreach-programs/`
- **Accessibility:** "Wheelchair Accessible — Accessible vehicle."
- **Cost, verbatim:** "**$8 one-way or $16 return * will consider special arrangements**."
- **Eligibility, verbatim:** "**Older adults, people with disabilities and anyone needing
  transportation to a medical appointment**."
- **Area Served, verbatim:** "**Rodney and area (Parts of Western Middlesex, Elgin, Kent and
  Lambton)**." **Application:** "Call * pre-booking required." **Hours:** "Hours vary."
- **Record last completely updated: October 21, 2025.**
- ⚠ `https://www.mhalliance.on.ca/sitemap.xml` **404s with a 268,510-byte body** (a WordPress theme
  404 page, not an empty one) — an eighth blocked/misleading-200-family variant. Use the
  healthline record.
- **Confidence: HIGH.** **Already carried?** `grep -i 'Four Counties'` → 1 hit in `programs.csv`,
  **a FALSE POSITIVE** (a Hamilton note using the English phrase "four counties"). NEW.

### London Middlesex Community Support Services Network — the single front door, full record
This is the most valuable navigational row in this modality after TVCC's Strathroy site.
- **What it is, verbatim:** "**Central Intake service offered by Community Support Providers in
  London and Middlesex.** … CSS Central Intake is able to connect individuals to multiple community
  support services **through a single intake**."
- **Area Served:** "**London and Middlesex County**" — all nine municipalities.
- **Eligibility, verbatim (and this is the disability hook):** "**Adults 55 years and older and/or
  adults under 55 with a disability, dementia, acquired brain injury or palliative * supports are
  also available for caregivers.**" ⚠ In-scope for this project precisely because of the
  under-55-with-a-disability limb — a seniors-shaped door with a disability entrance.
- **Application:** "**Call, no referral required** * client residence and services needed will
  determine which agency delivers service."
- **Contact:** **519-673-6617** · fax **519-452-1488** · **lmcssintake@cheshirelondon.ca** ·
  c/o **Cheshire Independent Living Services**, London (Old East). Wheelchair Accessible.
  Administration Mon–Fri 8:30–4:30. **Manager, Community Supports: Shane Smith.**
  **Program registration can be done in French.** Fees "Varies per program/service".
- **Seven service streams, as published:** Meals and Nutrition · Education and Support (adult day
  program, caregiver supports, system navigation) · Safety and Reassurance (incl. PERS, behavioural
  supports, hospital-discharge support) · Health and Wellness · Support in the Home (personal
  supports, **respite and caregiver relief**) · **Transportation** ("Rides to medical and wellness
  appointments. Rides for social activities, errands, and shopping **may be available in some
  instances**") · Intensive Support Programs (assisted living, adult day programs, **overnight and
  day respite**, supportive housing).
- **The 19 participating agencies, verbatim** — this is a ready-made provider set for the whole
  area: Alzheimer Society Southwest Partners – Middlesex · BCG London [sic; BGC London] · Cheshire
  Independent Living Services · Craigwiel Gardens · **Dale Brain Injury Services** · Dearness Home ·
  **Four Counties Health Services** · **Hutton House** · London InterCommunity Health Centre ·
  **McCormick Dementia Services** · Meals on Wheels London · Over 55 (London) · Regional HIV/AIDS
  Connection – John Gordon Home · St. Joseph's Hospice · Salvation Army – Adult Day Program ·
  Southwest Ontario Aboriginal Health Access Centre · **Spinal Cord Injury Ontario – SW Ontario
  Regional Office** · Third Age Outreach – Recreation and Leisure Programs · **VON – London/
  Middlesex**.
- **Record last completely updated: June 9, 2026.** URL
  `southwesthealthline.ca/displayService.aspx?id=192067` LOADED-OK.
- **Confidence: HIGH.** **Already carried?** the only `Cheshire` hits in `data/` are a Hamilton-area
  note that explicitly **rejects** "Cheshire Independent Living Services" as an alias of another
  org. NEW.
- ⚠ **This directly refutes the County's own directory.** Phase A: "the County's own 'Community
  Supports' directory lists County Connect as the ONLY transportation option." The Ontario Health
  atHome directory lists **eight** accessible-transport operators serving this area plus a
  no-referral central intake. **A caregiver relying on middlesex.ca would conclude wrongly.**

---

## G. CPRI — a provincial facility that IS in this area, and a whole tier this project has never held

### Child and Parent Resource Institute (CPRI)
- **What it is:** Ontario's tertiary assessment-and-treatment institute for children and youth with
  complex combinations of developmental disability, autism and severe behavioural/mental-health
  needs — **inpatient and outpatient**.
- **Who runs it — and this is the unusual part:** "**CPRI is directly operated by the Ministry of
  Children, Community and Social Services (MCCSS).**" Not a transfer-payment agency. **A provincial
  programme whose local delivery agent is the province itself, physically in London.**
- **Where:** **600 Sanatorium Rd., London, Ontario N6H 3W7.**
- **Contact:** intake coordination clerk **519-858-2774 ext. 2024** · fax **519-858-2115** ·
  **CPRI.Intake@ontario.ca**.
- **Which municipalities:** London plus the eight — via the **Single Point Access agency**, which
  for this service area is **CSCN** ("Access to Inpatient Services at CPRI — Coordinates referrals
  for developmental disability inpatient services at CPRI", `cscn.ca/children-s-services`). Some
  named programmes state their own catchment; the clearest is:
  > **Home Visiting Program for Infants (HVPI)** — "For children up to age 6 that have or are at
  > risk of having a developmental delay in **London-Middlesex, Oxford, Elgin, Huron and Perth
  > counties**."
- **How to apply (the operational tail):** "All inpatient referrals and some outpatient referrals
  must be made through the **local Single Point Access agency**." "**All referral forms must be
  signed by the child or youth's doctor.**" "Referrals for Inpatient services should be submitted
  through **your county's Single Point Access Agency**." Tertiary Medical Consultation "**will only
  be accepted from a medical specialist**."
- **Ages:** "children and youth **up to age 18**" (Dual Diagnosis Behaviour & Anxiety Clinic: "age
  2 up to age 18").
- **Disability hook, quoted:** "children and youth who experience complex and often co-occurring
  combinations of developmental and mental health challenges. They may have a **dual diagnosis** …
  **CPRI clients are at significant risk of, or have already experienced, displacement from home,
  school and/or their community.**"
- ⚠ **Two constraints a caregiver must be told:** "**All of our services are voluntary**" (informed
  consent required for every part), and "**We do not do risk assessments, emergency or crisis
  intervention or parent or custody assessments**" — CPRI is explicitly NOT the crisis door (that
  is REACH OUT, §B).
- **The named programmes:** Inpatient Services · Agency-to-Agency Community Consultation ·
  Attachment Consultation and Education Service (ACES) · **The Brake Shop** (tic and disinhibition
  disorders: OCD, BFRB) · **Dual Diagnosis Behaviour & Anxiety Clinic** · General Clinical Services
  · **Homeshare** ("For children and youth with multiple disabilities who **aren't able to remain
  with their own families**") · **HVPI** · **Interdisciplinary Autism Services (IAS)** · Mood &
  Anxiety Clinic · **Pratten 1 Complex Care** ("medically fragile and/or dependent on technology";
  the one programme that **accepts outpatient referrals directly**) · Sexual Behaviours Team ·
  Tertiary Medical Consultation Services.
- **URLs:** `https://cpri.ca` **301s to** `https://www.ontario.ca/page/child-and-parent-resource-institute-cpri`
  LOADED-OK 32,592 b · `https://www.ontario.ca/page/make-referral-child-and-parent-resource-institute-cpri`
  LOADED-OK 30,449 b. ⚠ `https://www.ontario.ca/page/child-and-parent-resource-institute` (without
  the `-cpri` suffix) **404s** — the suffix is load-bearing.
- **Currency evidence:** referral page footer "**Updated: April 20, 2026** · Published: July 26,
  2021". Accreditation Canada accredited.
- **Confidence: HIGH.**
- **Already carried?** `grep -ic 'CPRI\|Child and Parent Resource'` → **0 hits in both CSVs.** NEW —
  and it is a provincially-operated tertiary tier the project has never modelled anywhere.

---

## H. Further local delivery agents, from the Ontario Health atHome directory's TAXONOMY

Enumerated `listServices.aspx?id=10448` ("Financial Assistance for People with Disabilities",
**8 in-area + 24 outside-but-serving**) and `id=10286` ("Hearing Aids and Communication Devices",
**31 in-area + 1**). The federal/provincial programmes in the second run (CRA disability tax
credits, RDSP, ADP, Passport, SSAH, Service Canada, Veterans Affairs, Canadian Dental Care Plan)
are all already carried; the **first** run is where the local delivery agents are.

### ⚠ VON Middlesex-Elgin — PASSPORT ADMINISTRATION, at an 8% fee. The biggest operational
### surprise in this modality, and it changes what "the Passport agency" means here.
Phase A and my §B both say CSCN is *the* Passport agency, and that is true — CSCN is the **funder /
administering agency**. But a Passport recipient still has to *manage* the money, and this area has
a named local option for that:
- **Programme:** "Passport Program". **Organisation:** Victorian Order of Nurses – Middlesex-Elgin.
- **Service description, verbatim:** "**Community participation supports and respite supports for
  adults with intellectual disabilities** * plans for support based on each person's needs and
  goals * **help arrange services eligible for the funding including: personalized support plans,
  finding support workers, arranging caregivers respite**."
- ⚠ **Fees, verbatim: "8% administrative fee."** That is a real number that comes straight out of a
  family's Passport allocation, and it appears nowhere on CSCN's or passportfunding.ca's pages.
- **Application, verbatim:** "**Call 519-657-4570 ext 22336 or ext 22353 for program intake.**"
  (A different number from VON's main London line.)
- **Eligibility:** "Adults with intellectual disabilities." **Area Served: "London, Middlesex and
  Elgin"** — all nine municipalities.
- **Address:** 1151 Florence St, Suite 100, London N5W 2M7 · Administration 519-659-2273 ·
  toll-free 1-866-865-6711 · fax 519-659-6191 · Wheelchair Accessible · Mon–Fri 8:30–4:30.
  **Senior Manager, Community Support Services: Cherry Groulx** (cherry.groulx@von.ca);
  **Manager, Home and Community Care: Eric Nigh** (eric.nigh@von.ca).
- **URL:** `von.ca/en/von-care/family-supports-passport-program…` ·
  `southwesthealthline.ca/displayService.aspx?id=134727` LOADED-OK.
- **Currency:** "last completely updated **October 24, 2025**."
- **Confidence: HIGH** on the record; **medium** on my reading that this is fund *administration*
  rather than a second Passport agency — the record's own "Related Service: Ontario. Ministry of
  Community and Social Services – Passport Program" supports the brokerage reading, and CSCN's
  ten-county agency designation is unambiguous. **A verifier should not print "VON is the Passport
  agency."**
- **Already carried?** `grep -i 'VON '` → 3 hits in local_resources, 6 in programs — **none is this
  programme**; check catchment before authoring.

### MCCSS West Region office — the ACSD/SSAH body, with the fields the office finder omits
Cross-corroborates §D from a completely independent index, and adds three things.
- **Organisation:** "Ontario. Ministry of Children, Community and Social Services – **West Region**."
- **Address:** **PO Box 5217, London N6A 5P9** · **street address 217 York St, Suite 203, London**
  (London Central, Wellington St and York St). **Wheelchair Accessible. Mon–Fri 8:30am–5pm.**
- **Contacts:** 519-438-5111 · toll-free 1-800-265-4197 · ⚠ **TTY 519-907-0205** (not on the office
  finder) · fax 519-672-9510 · **mcsinfo@mcys.gov.on.ca** (a second mailbox alongside
  `acsdssah.london@ontario.ca`).
- **"Services and Programs", verbatim: "Assistance for Children with Severe Disabilities · Special
  Services at Home · Youth Justice Services."** That is the province's own statement of what this
  office delivers — **so SSAH and ACSD for all nine municipalities are administered from 217 York
  St, London.**
- **Area Served, verbatim:** "**London, Middlesex**, Elgin, Oxford, Grey, Bruce, Huron, Perth,
  Chatham-Kent, Sarnia-Lambton, Windsor-Essex" — the same ten-county+London shape as DSO SWR and
  CSCN Passport.
- **Fees: "Free."** **Languages: English * French**, "Interpretation available upon request."
- **Currency: "last completely updated June 2, 2026."** URL `…displayService.aspx?id=14064`
  LOADED-OK. **Confidence: HIGH. Already carried? 0 hits. NEW.**

### Canadian Hearing Services – London Region, Communication Devices Program
The local delivery point for ADP-class communication/hearing devices — which matters because §A
found only **5 ADP communication-aid vendors in London and ZERO in Middlesex.**
- **Address:** 301 Oxford St W, Unit 4, London N6H 1S6 · toll-free **1-866-518-0000** ·
  **TTY 1-877-215-9530** · fax 1-855-259-8152 · sales@chs.ca · `chs.ca/shop-chs` ·
  Wheelchair Accessible · Mon–Fri 9am–5pm.
- **Disability hook, verbatim:** "**People with hearing loss, or with an interest in hearing loss.**"
- **Application:** "Call, fax, email * **no referral required**." **Fees:** "Cost of devices vary."
- **Area Served, verbatim:** "**London, Middlesex**, Bruce, Elgin, Grey, Huron, **Lambton**, Oxford,
  and Perth" — ⚠ note this catchment includes **Lambton**, which DSO SWR's and CSCN's do not, and
  excludes Chatham-Kent and Windsor-Essex, which theirs do. **Another distinct catchment; do not
  reuse a neighbouring row's.**
- **Languages: English * French * American Sign Language (ASL).**
- **Currency:** last completely updated **September 9, 2025**. Confidence **HIGH**. NEW.

### Easter Seals Ontario – London Office
- **2265 Oxford St W, Unit 1, London N6K 4P1 · 519-432-9669 ext 221 · 1-888-278-7797** ·
  Wheelchair Accessible. **Public contact: Stacey Law, Development Officer, slaw@easterseals.org.**
- **What it delivers locally:** "Supports for children and youth with physical disabilities ·
  **assistive devices funding** · **incontinence supply grants** · summer camps · scholarships ·
  parent resource information."
- ⚠ **Disability hook is a FILTER, not a label** (the brief's measured trap): "**Children and youth
  with physical disabilities**" — a child with a developmental disability and no physical
  disability does not qualify. **Area Served: "Southwestern Ontario"** (vague — the weakest
  catchment statement I found in this area).
- **Currency:** last completely updated **November 21, 2025**. Confidence **medium-high** (catchment
  is not enumerated). ⚠ **Easter Seals Ontario IS carried in `data/` provincially — this London
  office is the local branch, not a new org. Duplicate risk.**

### Independent Living Centre London and Area (ILCLA)
- **500 South St, Unit 6, London N6B 1C3 · 519-660-4667 · info@ilcla.ca · `ilcla.ca`.**
  **Executive Director: Gigi Aggarwal (ed@ilcla.ca).** Fees: **Free.** Braille or large print on
  request.
- **What it delivers:** "Resource centre for adults with disabilities · information and referral ·
  research and development · independent living skills · peer support · **self-managed attendant
  care – DIRECT FUNDING**." ⚠ **The Direct Funding programme is the operationally significant one**
  — it is the provincial self-managed attendant-services scheme, and this is its local door.
- ⚠ **Eligibility here is BROADER than the brief's measured "Independent Living" trap:** the record
  says "**Adults with a disability, and their families and friends**", not "permanent physical
  disability". **But the Direct Funding programme itself has its own tighter eligibility that this
  record does not state** — a verifier must read Direct Funding's own criteria before shipping.
- **Area Served, verbatim:** "**Kent, Elgin County, Essex County, Huron County, Lambton County,
  Middlesex County**, Oxford County, and Perth County" — ⚠ **it names Middlesex County but does NOT
  name the City of London**, despite being called "London and Area" and being located in London.
  Almost certainly an index artefact, but **do not print "serves London" from this record alone.**
- **Currency: last completely updated August 19, 2026 — two days before this pass.** The freshest
  record I found in the whole area. Confidence **HIGH**. **Already carried? 0 hits. NEW.**

### Also surfaced in the same node, handed on rather than worked (out of my lane)
`PHSS Medical and Complex Care in Community – Family Resource` (id 12139) — the London
complex-care/residential agency; **belongs to the MCCSS sub-agent's seed set.**
`London (City of) – Ontario Renovates Program for Homeowners` (id 192422) and `Municipal Property
Assessment Corporation – Regional Assessment Office 23 (London)` (id 13857) — municipal modality.

---

## I. ⚠ THE ADP AUTHORIZER GAP, CLOSED — the adult side

§A established that Ontario publishes **no ADP authorizer register**, so the authorizer is reached
through a clinic, not a directory. §C gave the paediatric route (TVCC/SAMS, 0–18). This is the
adult one, and it is in London.

### St. Joseph's Health Care London – Parkwood Institute – Adult Wheelchair and Seating Program
- **What it is:** the adult seating and wheeled-mobility clinic for this region, **and its
  therapists hold the ADP authorizer designation**.
- **The load-bearing sentence, verbatim:** "Seating clinic to help improve comfort, posture, and
  the ability to perform daily activities with specialized seating or mobility devices * therapists
  assess and prescribe wheelchairs and related seating equipment to adults with complex seating
  needs * **therapists are registered authorizers with the Assistive Devices Program**."
- **Where:** **550 Wellington Rd, Room B2-125, London** (Parkwood Institute Main Building);
  mail **PO Box 5777, Stn B, London N6A 4V2**. Wheelchair Accessible. Administration Mon–Fri 8–4.
- **Contact:** **519-646-6100 ext 42199** · fax 519-685-4560 ·
  `www.sjhc.london.on.ca/wheelchairseating`.
- **Eligibility, verbatim:** "**Adults who require an assessment for wheelchair or related seating
  * must have a valid OHIP card (or alternate payment plan).**"
- **How to apply, verbatim:** "Client, healthcare professionals, care providers, or family may
  request an assessment * ⚠ **medical referral required for wheelchair/seating assessment**." So a
  family CAN initiate, but a doctor's referral is still needed — a two-part answer that is easy to
  get half-right.
- **Cost:** "Set fees * publicly-funded services available to those who are eligible * funding may
  be available through the Assistive Devices Program." **The clinic's own page adds: "There is no
  fee for the service provided by these therapists."**
- ⚠ **The two operational facts a caregiver most needs, from the clinic's own "What To Expect" page
  (`sjhc.london.on.ca/areas-of-care/rehabilitation/wheelchair-and-seating-program/what-to-expect`,
  LOADED-OK):**
  - "**Please note the process takes several months.**"
  - "The assessment is scheduled by the program secretary who will contact you **approximately
    1 month prior** to the assessment appointment… usually takes **1½ to 2 hours**… conducted by
    **two** Seating Program therapists… includes **you identifying your choice of vendor**."
  - It follows "the **World Health Organization (2008) guidelines** for wheelchair service delivery."
- **Area Served:** "**Southwestern Ontario**" — ⚠ vague, like Easter Seals'. It does not enumerate
  Middlesex. **Confidence HIGH on the programme and the ADP authorizer designation; MEDIUM that a
  Newbury or Parkhill family is inside the catchment** on this record alone. TVCC/SAMS by contrast
  names Middlesex explicitly, so the paediatric side is settled and the adult side is not.
- **Currency:** healthline record "last completely updated **August 20, 2026**" — **the day before
  this pass.** Strongest currency evidence in the area.
- **URLs:** `southwesthealthline.ca/displayService.aspx?id=14630` LOADED-OK ·
  `sjhc.london.on.ca/.../wheelchair-and-seating-program/what-to-expect` LOADED-OK.
- **Already carried?** `grep -i "St. Joseph's Health Care London"` → ⚠ **the shipped row
  `prog_osp_west_hamilton` NAMES "St. Joseph's Health Care London"** (flagged independently by my
  children's sub-agent). That is a Hamilton-scoped row naming a London body — **flagged one-sided,
  not asserted as a defect, per the both-sides rule.** No London seating programme is carried. NEW.

### So the ADP answer for this area, end to end
| step | who, for a family in the EIGHT |
|---|---|
| Authorizer, child 0–18 (seating/wheeled mobility) | **TVCC Seating and Mobility Service (SAMS)**, London — catchment names **Middlesex** explicitly; 519-685-8700 ext 53395 |
| Authorizer, adult (seating/wheeled mobility) | **Parkwood Institute Adult Wheelchair and Seating Program**, London — medical referral required; 519-646-6100 ext 42199 |
| Authorizer, hearing | an audiologist — 7 hearing vendors exist inside the county (§A) |
| Authorizer, all other classes | **no published register**; clinical route only |
| Vendor | **London for 11 of 13 classes** — zero in the county |
| Getting there | VON Strathroy/Dorchester, Four Counties, or LMCSS Network central intake (§F) |

---

## J. ⚠ A DISABILITY EMPLOYMENT OFFICE PHYSICALLY IN MIDDLESEX COUNTY

Found by enumerating a **third** taxonomy node — `listServices.aspx?id=10707` "Employment
Assistance for People with Disabilities" (**14 in-area + 6 outside-but-serving**) — which returned
bodies the LRES provider pages do not list as separate sites.

### LEADS Employment Services — **Strathroy Office**
- **Address: 67 Front St W, Strathroy, ON N7G 1X6** (Frank St and Front St W). **Wheelchair
  Accessible.** Hours: "**By appointment**."
- **Contact:** toll-free **1-866-955-3237** · fax **519-245-5065** · **info2@leadsservices.com** ·
  `www.leadsservices.com`.
- **Eligibility, verbatim — read it, the title is not the filter:** "**People 15 years and older
  with disabilities or employment-related barriers, of legal working age and not attending full
  time school or training; must be resident of Ontario and eligible to work in Canada.**"
  ⚠ Note the exclusion: **not attending full-time school or training** — a 17-year-old in
  secondary school does not qualify.
- **Area Served: "Middlesex County."** Not "London and Middlesex" — **the county specifically.**
- **Cost: Free.** **Application: "Call for appointment."**
- **Currency:** last completely updated **November 6, 2025**. Confidence **HIGH**. NEW (0 grep hits).
- **Why it matters:** the LRES Middlesex page names LEADS as serving the county but gives no county
  address. **A Strathroy-Caradoc, Southwest Middlesex or Adelaide-Metcalfe family does not have to
  go to London for disability employment support.** Together with Community Employment Choices'
  Parkhill/Strathroy/Glencoe storefronts and TVCC's Strathroy site, that is **three separate
  services with a physical presence inside the eight** — a much better answer than the County's own
  directory gives.

### The rest of node 10707, in-area (leads for the verifier, not worked here)
ATN Access for Persons with Disabilities (+ its Supported Employment Services – Integrated stream)
· **Community Living London – Employment Services** · **Crest Support Services – Connections** ·
Goodwill Industries Ontario Great Lakes – Goodwill Career Centre (+ Integrated Employment stream) ·
**Hutton House – Association for Adults with Disabilities – Learning Centre – Integrated…** ·
LEADS (London) · **The LifeSkills Centre** (+ its Employment Skills stream) · **March of Dimes
Canada – Southwest Regional Office – Skill Development and Employment…** · VON Middlesex-Elgin
Passport Program · YMCA of Southwestern Ontario – Wortley Education Centre – Y Opportunities.
Outside-but-serving: CNIB Come To Work · Community Living South Huron · Community Living St Marys
and Area · MCCSS ODSP Employment Supports · **Regional Support Associates** · Service Canada.
⚠ **Regional Support Associates is the specialized-services/dual-diagnosis body — handed to the
MCCSS sub-agent, not worked here.** ⚠ **Community Living London, Crest Support Services, Hutton
House and The LifeSkills Centre are MCCSS transfer-payment agencies — same hand-off.**

---

## K. Two corrections to my OWN sections, made after first-party checks

### ⚠ K1. Community Employment Choices has **FIVE** county locations, not three
- **What I wrote in §E, quoting LRES:** "Community Employment Choices has locations at the
  **Parkhill Library, in Strathroy and the Glencoe Library**." (`london.ca/lresnetwork/service-
  providers/county-middlesex`, last modified 2026-04-01.)
- **What the agency's own site says** (`https://communityemploymentchoices.ca/`, LOADED-OK, 13,527
  bytes, browser UA): its masthead reads "**Strathroy • Parkhill • Lucan • Glencoe • Dorchester**",
  and its job-board location filter offers exactly those five plus "Middlesex County". Head office
  and contact: "**16B Second Street, Strathroy, ON • 519.245.4500 • 1.888.478.2111**". Page title:
  "Community Employment Choices | Employment Services for **Middlesex County** Ontario Canada".
- **Verdict:** the LRES page is **incomplete, not wrong** — it omits **Lucan (Lucan Biddulph)** and
  **Dorchester (Thames Centre)**. **Ship the agency's five, not LRES's three.** That takes the
  count of municipalities with an in-county employment storefront from three to **five of the
  eight**: Strathroy-Caradoc · North Middlesex · Lucan Biddulph · Southwest Middlesex · Thames
  Centre. Only **Adelaide-Metcalfe, Middlesex Centre and Newbury** have none.
- Both services are stated free: "Job Seeker Services are available at no-cost", "Employer Services
  are available at no-cost."
- ⚠ Its job board carries live postings from **Chippewas of the Thames First Nation**, which is
  further evidence the agency operates into the First Nations territory inside Strathroy-Caradoc.

### ⚠ K2. SSAH has TWO local bodies, and §D gave only one of them
My §D established, from the province's own office register, that **SSAH and ACSD are administered
by the MCCSS West Region office, 217 York St Suite 203, London** — and that is correct and current
(record updated **2026-06-02**). But my MCCSS sub-agent, working the respite thread, found the
**application** side, and it is a different body:
- **Archived London-Middlesex SSAH page (respiteservices.com/LondonMiddlesex, ArticleID 1411,
  Wayback capture 2024-04-20), verbatim:** "**How do I apply?** … **Please contact VON
  Middlesex-Elgin at 519-657-4570 to apply for the Special Services at Home Program.**"
- **VON's own LIVE page corroborates the role in 2026:** "Our Special Services at Home Program
  (SSAH) provides personalized support for **children with developmental and/or physical
  disabilities, up until the age of 18** … funded by Ontario's **Ministry of Children, Community
  and Social Services** … **We can help you apply for this funding and support you through every
  step of the process.**"
- **Reading, stated carefully because the two sources have different currency:** the **ministry
  office administers and decides**; **VON Middlesex-Elgin is the local agency that takes the
  application and coordinates the purchased supports.** The ministry side is evidenced live
  (2026-06-02); the VON-as-intake instruction is evidenced from a **2024 archive plus a live but
  less specific VON page.** **Do not print "apply to VON" as the only route** — print both, with
  the ministry's `acsdssah.london@ontario.ca` as the address of record.
- **And the age split a family needs, sourced from the same VON partner record:** "Children (18 and
  under) with a developmental or physical disability … may qualify for **SSAH**. **Adults (18 and
  over) with a developmental disability need to contact Developmental Services Ontario to apply for
  Passport funding.**" → **Children → SSAH. Adults → Passport via DSO SWR (CSCN administers).**
  That is the single most-asked question in this whole area and it is now sourced on both sides.

---

## L. ⚠ THE ANSWER TABLE — what a family in the EIGHT actually deals with, per programme

The point of this modality for this area. Every cell is sourced above. **"City of London" here means
the corporation; "London" alone means the place.**

| provincial / federal programme | the body a family in the EIGHT deals with | where | is it the same as for a City of London family? |
|---|---|---|---|
| **Passport** (funding) | **CSCN** — the Passport agency for London-Middlesex + 9 counties | 171 Queens Ave Ste 750, **London** · 519-438-4783 · 1-877-480-2726 | **Same** |
| **Passport** (applying) | **DSO South West Region**, operated by CSCN | same address · **519-963-1891** · 1-855-437-6797 | **Same** |
| **Passport** (managing the money) | optional: **VON Middlesex-Elgin**, ⚠ **8% administrative fee** | 1151 Florence St Ste 100, London · intake **519-657-4570 ext 22336 / 22353** | **Same** |
| **SSAH** (children ≤18) | **MCCSS West Region** administers; **VON Middlesex-Elgin** takes the application | 217 York St Ste 203, London · `acsdssah.london@ontario.ca` · 519-438-5111 / VON 519-657-4570 | **Same** |
| **ACSD** | **MCCSS West Region** — same office, same mailbox | 217 York St Ste 203, London | **Same** |
| **ODSP** | **London Regional Office** — the only one for all nine | 217 York St Box 5217 Ste 203, London N6A 5R1 · (519) 438-5111 · 1-800-265-4197 | **Same** |
| **Ontario Works** | ⚠ **County of Middlesex**, NOT the City (Phase A; corroborated by the province's register) | 399 Ridout St N, **London** N6A 2P1 · 519-434-7321 ext 2 · humanservices@middlesex.ca | ⚠ **DIFFERENT** — a London family goes to the City, 355 Wellington St Ste 248 |
| **Employment Ontario** (incl. absorbed OW-EA and ODSP-ES) | ⚠ **THE CITY OF LONDON**, as SSM — **London Regional Employment Services** | 355 Wellington St, London · 519-661-2525 · LRES@LRESNetwork.ca | **Same** — and this is the one big programme where the City genuinely is the body for the eight |
| **EO delivery, disability stream** | **LEADS Employment Services – Strathroy Office** (Middlesex County), **Employment Solutions**, **Community Employment Choices** | ⚠ **67 Front St W, Strathroy** · CEC in **Strathroy · Parkhill · Lucan · Glencoe · Dorchester** | ⚠ **DIFFERENT and BETTER** — the county has in-town storefronts the city list doesn't show |
| **Children's treatment centre** | **TVCC** | ⚠ **114 Albert St, Strathroy, 519-245-0999** for the Strathroy site; 779 Base Line Rd E, London for intake | ⚠ **A closer site exists for the county** |
| **SmartStart Hub / coordinated access, 0–19** | **TVCC** | 519-685-8716 · 1-866-590-8822 ext 58716 | **Same** |
| **School therapy (OT/PT/SLP)** | **TVCC** — ⚠ **referral must come from the SCHOOL, not the parent** | in the child's own school | **Same** |
| **Preschool speech (tykeTALK), Infant Hearing, Blind-Low Vision** | **TVCC** — ⚠ **three different catchments** | London | **Same** |
| **Infant and Child Development** | ⚠ **NOT called ICDP here — it is CPRI's "Home Visiting Program for Infants"** | CPRI, 600 Sanatorium Rd, London | **Same** |
| **Ontario Autism Program** | **AccessOAP** provincially; locally **TVCC** (Entry to School, C-MEY, FFS) — ⚠ **a different catchment per stream** | London | **Same** |
| **Children's mental health** | **Vanier Children's Mental Wellness** (MCCSS Lead Agency, London-Middlesex) | ⚠ **walk-in clinics in Strathroy, Parkhill, Glencoe, Dorchester and Lucan** | ⚠ **rural delivery sites exist** |
| **Children's crisis + live-in treatment access** | **Tandem, 519-433-0334, 24/7** | London | **Same** |
| **Adult mental-health crisis** | **REACH OUT, 519-433-2023 / 1-866-933-2023** | phone | **Same** |
| **Developmental-services urgent response** | **CSCN, 1-877-480-2726** — explicitly for "your unpaid caregiver is no longer able to care for you" | phone | **Same** |
| **Dual diagnosis, adults** | **St. Joseph's Parkwood Dual Diagnosis Program**, 12 beds, 18–64, OHIP · Coordinated Access **519-631-6568 ext 48000** | London | **Same** |
| **Dual diagnosis, children** | **CPRI Dual Diagnosis Behaviour & Anxiety Clinic**, ages 2–18 | 600 Sanatorium Rd, London | **Same** |
| **Community Networks of Specialized Care** | **Regional Support Associates** (CNSC South West) — DDJCM is the one self-referral door | London | **Same** |
| **ADP — authorizer, child seating** | **TVCC Seating and Mobility (SAMS)** — catchment names Middlesex explicitly | London · 519-685-8700 ext 53395 | **Same** |
| **ADP — authorizer, adult seating** | **Parkwood Institute Adult Wheelchair and Seating Program** — ⚠ **medical referral required**, "takes several months" | 550 Wellington Rd Rm B2-125, London · 519-646-6100 ext 42199 | **Same** |
| **ADP — authorizer, communication aids** | **TVCC** and **Star Computer Services** (clinics + individual authorizers); **UWO** (individual authorizer only) | London | **Same** |
| **ADP — vendor** | ⚠ **London for 11 of 13 device classes.** Only hearing aids (7) and one mobility vendor exist in the county | Strathroy ×4 · Glencoe · Komoka · Dorchester · Muncey | ⚠ **DIFFERENT — a 45–55 km drive** |
| **Community support services (all streams, incl. respite + rides)** | **London Middlesex CSS Network central intake, 519-673-6617** — **no referral required**, "adults 55+ **and/or adults under 55 with a disability**" | c/o Cheshire Independent Living, London | **Same** |
| **Medical transportation** | **VON Strathroy 519-245-3170** · **VON Dorchester 519-268-7028** · **Four Counties 519-358-8129** for the Newbury/Glencoe corner | Strathroy · Dorchester · Rodney | ⚠ **DIFFERENT — a London family uses LTC Specialized Transit** |
| **Legal — ODSP denials and SBT appeals** | **Neighbourhood Legal Services (London & Middlesex)** — ⚠ **NO satellite clinics in the county towns** | London only | **Same office, much longer trip** |
| **Social housing** | **City of London Housing Access Centre** (Phase A) | London · County Community Navigator 519-930-1012 | **Same** |
| **Child-care fee subsidy** | ⚠ **County of Middlesex** Children's Services (Phase A) | 519-434-7321 ext 2289 | ⚠ **DIFFERENT** |

### The one-sentence version
**For almost every provincial disability programme, a family in the eight deals with exactly the
same London body a City of London family does — the exceptions are Ontario Works and the child-care
fee subsidy (County of Middlesex), and, in the other direction, the handful of services that
actually have a county presence: TVCC's Strathroy site, LEADS' Strathroy office, Community
Employment Choices' five towns, Vanier's five rural walk-in clinics, VON's Strathroy and Dorchester
offices, and Four Counties in the Newbury corner. Everything else is a drive to London.**
