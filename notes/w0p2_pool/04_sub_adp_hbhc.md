# Toronto local delivery agents — ADP authorizers / HBHC / HVMP

Research date: 2026-08-18. Tools: WebSearch + WebFetch only (no browser). WebSearch budget was exhausted
mid-task (200/200 for the session); everything after that point was direct WebFetch on known/derived URLs.

---

## PART A — ASSISTIVE DEVICES PROGRAM (ADP): TORONTO AUTHORIZERS

### A0. STRUCTURAL FINDING — READ THIS FIRST (it changes what "the authorizer list" can be)

**The Ministry of Health does NOT publish a public list of registered ADP authorizers.** This is confirmed
from the ministry's own pages, and the same instruction repeats verbatim across device classes: to find an
authorizer you must **email `adp@ontario.ca`** and ask for a list for your area.

Quoted, per class, from ontario.ca (all fetched LOADED-OK):

- Mobility aids: authorizer must be an *"Occupational therapist or physiotherapist registered with the ADP"*;
  to find one, email ADP *"a list of registered therapists in your area."*
- Communication aids: *"If you need help finding a speech-language pathologist or occupational therapist,
  email us at adp@ontario.ca."*
- Hearing devices: *"Email us at adp@ontario.ca for the name of an ADP-registered audiologist in your area."*
- Visual aids: *"Please email us at adp@ontario.ca for a list of registered specialists or workers near you."*
- ADP-for-health-care-professionals page describes the authorizer as *"the gatekeeper to the program"*, working
  in *"hospitals, home care agencies, or private practice"*, and notes that *"in some device categories, such as
  adult hearing aids or prosthetic devices, the assessor may also be the vendor."*

Consequences for Layer 1:
1. For **communication aids (AAC)** there IS a real, named, province-published clinic list (the CEP list below) —
   this is the one device class where the Toronto authorizer set is fully enumerable.
2. For **mobility, visual, hearing, respiratory, diabetes, orthotics/prosthetics, oxygen, enteral** the authorizer
   is an *individual registered clinician*, not a listed clinic. The routing answer for a Toronto caregiver is
   "email adp@ontario.ca / call 416-327-8804" plus the named hospital clinics below, not a directory.
3. The healthline "ADP Authorizers for Mobility" directory pages are **mislabelled** — see A1. They list vendors.

**ADP central contact:** adp@ontario.ca · 416-327-8804 · toll-free 1-800-268-6021 · TTY 1-800-387-5559.
**Funding rule (all classes):** ADP pays 75% of the ADP-set price; the client pays 25%. Recipients of **Ontario
Works, ODSP, or Assistance for Children with Severe Disabilities** may get *"100% of the approved price"*
depending on the device. Income is NOT tested for ADP itself.
**Currency evidence:** ontario.ca/page/assistive-devices-program last updated **March 26, 2026**;
mobility-aids **July 10, 2025**; communication-aids **February 18, 2026**; visual-aids **February 18, 2026**;
hearing-devices **March 2, 2026**; ADP-for-health-care-professionals **March 26, 2026**.

URLs (all LOADED-OK):
- https://www.ontario.ca/page/assistive-devices-program — LOADED-OK
- https://www.ontario.ca/document/assistive-devices-program-health-care-professionals — LOADED-OK
- https://www.ontario.ca/page/mobility-aids — LOADED-OK
- https://www.ontario.ca/page/communication-aids — LOADED-OK
- https://www.ontario.ca/page/hearing-devices — LOADED-OK
- https://www.ontario.ca/page/visual-aids — LOADED-OK
- Device-class page paths confirmed from the ADP hub: /page/mobility-aids, /page/hearing-devices,
  /page/visual-aids, /page/communication-aids, /page/get-support-for-diabetes-equipment-and-supplies,
  /page/respiratory-equipment-and-supplies, /page/home-oxygen-therapy, /page/enteral-feeding-and-ostomy,
  /page/garments-pumps-and-braces, /page/breast-prostheses-and-artificial-limbs (NOT individually fetched —
  search budget ran out; the four fetched all carried the same "email adp@ontario.ca" routing.)

**Confidence: HIGH** — four independent ministry pages state the same thing in the same words, all dated 2025–2026.

---

### A1. NEGATIVE FINDING — the healthline "ADP Authorizers for Mobility" pages do not list authorizers

- https://www.torontocentralhealthline.ca/listServices.aspx?id=11231 — **LOADED-OK**. Title: *"Assistive Devices
  Program (ADP) Authorizers for Mobility - Toronto Central"*. The three records returned are all **equipment
  vendors**, not clinical authorizers: **HME Home Medical Equipment** (77 St Regis Cres S, Toronto M3J 1Y6,
  416-633-9333, French service); **Hunt's Healthcare** (109 Woodbine Downs Blvd Unit 7, Toronto M9W 6Y1,
  416-798-1303); **Silver Cross – Toronto** (14 Goodmark Place, Toronto M9W 6R1, 416-755-1164).
- https://www.torontocentralhealthline.ca/listServicesDetailed.aspx?id=402562&region=TorontoCentral —
  **LOADED-OK** but returns **no records**; it is a landing page that self-describes as *"a listing of Assistive
  Devices Program (ADP) authorizers for mobility devices in the community OR vendors who will connect patients
  with ADP authorizers for mobility devices in the community."*

So the healthline category conflates authorizer and vendor, and in Toronto it resolves to vendors only.
Do **not** ingest these three as authorizers. They are legitimate as *ADP-registered mobility vendors* and as a
practical route ("a vendor will connect you to an authorizer"), which is how the directory itself frames it.

**Confidence: HIGH** (read the pages directly). **How found:** WebSearch → healthline → direct fetch.

---

### A2. COMMUNICATION AIDS (AAC) — the one enumerable Toronto authorizer set

**Source artefact:** *"Ontario Augmentative and Alternative Communication Services designated by the Assistive
Devices Program"*, published by the Centralized Equipment Pool (CEP), 14 pages.
URL: https://web.cepp.org/wp-content/uploads/2024/09/AAC-Clinic-Mandates-as-of-September-2024.pdf — **LOADED-OK**
(binary PDF; WebFetch could not parse it, so it was extracted locally with pypdf).
**Currency evidence (verbatim header on every page):** *"The information printed here is updated as of September
2024."* Plus the standing caveat: *"The service mandates of the AAC clinics listed are updated occasionally.
Please call the clinic directly to ensure there are no changes."*

ADP splits AAC clinics into **GENERAL LEVEL** and **EXPANDED LEVEL**. Five Toronto clinics appear.

#### A2.1 Surrey Place — Augmentative Communication and Writing Aids Program  *(GENERAL level)*
- **What it is:** ADP-designated AAC clinic; authorizes ADP communication aids (face-to-face + writing aids).
- **Who runs it:** Surrey Place.
- **Catchment (source's words):** *"City of Toronto"*
- **Disability hook (quoted):** *"Clients must have a diagnosis of intellectual disability, or suspected
  intellectual disability for clients under the age of 6. Adult clients must be registered with Developmental
  Services Ontario to access services."*
- **Ages:** *"All Ages"*
- **Cost:** ADP 75/25 (see A0). No clinic fee documented.
- **How to apply:** *"Referrals accepted from Speech-Language Pathologists for Face-to-Face Communication and
  Occupational Therapists for Writing Aids. Referral information and forms can be found on our website."*
- **Contact:** 2 Surrey Place, Toronto ON M5S 2C2 · Tel (416) 925-5141 · Fax (416) 925-3402
- **URL:** www.surreyplace.ca/services/augmentative-communication-writing-aids-program — NOT FETCHED
- **Confidence: HIGH** for the ADP designation and mandate (province-published list, Sept 2024); **MEDIUM** that
  the mandate is unchanged today (list is ~2 yrs old and self-flags drift).
- **NOTE for Layer 1:** the DSO-registration requirement for adults is a hard gate worth carrying — it means an
  adult with an intellectual disability who is not DSO-registered gets bounced here.

#### A2.2 Assistive Technology Clinic (ATC), Toronto Grace Health Centre  *(GENERAL level)*
- **Who runs it:** Toronto Grace Health Centre.
- **Catchment (source's words):** *"Adult clients from across Ontario. Services will be provided either in-clinic
  or virtually, as appropriate for each client."*
- **Disability hook (quoted):** *"Face-to-Face Communication: Anyone whose speech does not meet his or her daily
  communcation needs. Written Communication: Anyone with a long-term physical disability whose writing does not
  meet his or her daily functional written communication needs and/or requires adapted access for computers.
  Exclusions: Individuals with congenital conditions, developmental disabilities, or severe cognitive impairments
  are excluded."*
- **Ages:** *"18 years of age and older"*
- **How to apply:** *"Referrals for outpatients do not require a physician's referral. Self-referrals and
  community referrals are accepted."* Form at https://assistivetechnologyclinic.ca/referrals/ ; fax 416-784-5600.
- **Contact:** 650 Church St, Toronto ON M4Y 2G5 · Tel (416) 784-3600 · Fax (416) 784-5600
- **URL:** https://assistivetechnologyclinic.ca/ — NOT FETCHED
- **Confidence: HIGH** (province-published, Sept 2024).
- **NOTE:** the exclusion clause is the mirror image of Surrey Place's inclusion clause — together they partition
  the adult Toronto AAC population. This pairing is exactly the kind of routing knowledge worth carrying.

#### A2.3 Hennick Bridgepoint Hospital AAC Clinic — Sinai Health  *(EXPANDED level)*
- **Catchment (source's words):** *"Referrals will be accepted from across Ontario; however clients must be able
  to travel to our clinic for service."*
- **Disability hook (quoted):** serves *"Bridgepoint's CCC inpatients and active outpatients with acquired or
  congenital conditions"*; for face-to-face the client must *"Demonstrate motivation to communicate · Has a
  reliable YES/NO system · Is able to consistently choose between 3 photos/picture symbols · Is able to use at
  least 20 symbols (e.g., words, signs, pictures) intentionally, appropriately and spontaneously"*. Also:
  *"Referrals with a diagnosis of Developmental Disability or Autism Spectrum Disorder will be screened for
  eligibility."*
- **Ages:** *"18 years of age and older"*
- **How to apply:** *"1. Complete the GTA Rehab Network Outpatient/Ambulatory Rehab Referral Form — requires a
  physician's signature. 2. Complete the Applicant Information Form."* Fax to 416-461-2089.
- **Contact:** 1 Bridgepoint Drive, Toronto ON M4M 2B5 · Tel 416-461-8252 ext. 2278 · Fax 416-461-2089
- **URL:** https://www.bridgepointhealth.ca/en/what-we-do/AAC_clinic.asp — NOT FETCHED
- **Confidence: HIGH** for designation; **MEDIUM** on the URL still resolving (Sinai rebranded to "Hennick
  Bridgepoint" and the .asp path looks legacy).

#### A2.4 Holland Bloorview Kids Rehabilitation Hospital — Communication & Writing Aids Service (CWAS)  *(EXPANDED)*
- **Catchment (source's words):** *"Toronto, Durham, York and Simcoe"*
- **Disability hook (quoted, CEP list):** *"Face-to-face communication: … works with children and youth who are
  unable to meet their functional face-to-face communication needs through speech alone. … Written communication:
  Primarily based on physical difficulty with writing. No specific diagnoses excluded."*
- **Ages:** *"New referrals to 18 years (up to 19th birthday)."*
- **How to apply:** *"Referrals are accepted from: physicians, nurse practitioners, speech language pathologists,
  occupational therapists physiotherapists and psychologists"*, then *"a screening process that includes an
  initial phone call with the caregiver."*
- **Contact:** 150 Kilgour Road, Toronto ON M4G 1R8 · Tel 416-425-6220 / 1-800-363-2440 · Fax (416) 425-9177 ·
  cwas@hollandbloorview.ca
- **URL:** https://hollandbloorview.ca/services/programs-services/augmentative-and-alternative-communication —
  **LOADED-OK**
- **Currency evidence (STRONG, second source):** the live Holland Bloorview page states *"The communication and
  writing aids service (CWAS) is an expanded level clinic with the Assistive Devices Program (ADP)"* and
  *"Referral criteria and forms last updated: September 2025"* — i.e. the CEP designation is corroborated by a
  2025-dated first-party page.
- **Confidence: HIGH** (two independent sources, one dated Sept 2025).

#### A2.5 Toronto Rehabilitation Institute (UHN) — AAC Clinic (Bickle) + Assistive Technology Services (Lyndhurst)  *(EXPANDED)*
- **Catchment (source's words):** *"Inpatients: All inpatients or day hospital patients of the Toronto
  Rehabilitation Institute with acquired conditions. Outpatients: Individuals with acquired conditions who can
  travel to the clinic or who have access to videoconferencing."*
- **Disability hook (quoted):** *"Face-to-face communication: Adults with acquired conditions whose speech or
  language are unable to meet their day-to-day needs."* Lyndhurst (writing only) serves *"(1) clients with spinal
  cord injury or related neurological impairments and (2) adults with physical disabilities who have school
  and/or employment related goals."*
- **Ages:** *"18 years of age and older"*
- **Contact:** Bickle Centre, 130 Dunn Ave, Toronto ON M6K 2R7 · Tel (416) 597-3028 · Fax (416) 597-7019 ·
  loralee.maclean@uhn.ca — AND — Lyndhurst Centre, 520 Sutherland Dr, Toronto ON M4G 3V9 · Tel (416) 597-3422 ·
  Fax (416) 422-5216 · Anita.Salehoun@uhn.ca (contact Carol Scovil ext. 6204)
- **URLs (legacy paths from the 2024 PDF, NOT FETCHED — flag for verification):**
  www.uhn.ca/TorontoRehab/PatientsFamilies/Clinics_Tests/AAAC_Clinic ·
  www.uhn.ca/TorontoRehab/PatientsFamilies/Clinics_Tests/Spinal_Cord_Service
- **Confidence: HIGH** for designation; **LOW–MEDIUM** for the named staff contacts (individuals move; PDF is 2024).

#### A2.6 West Park Healthcare Centre — AAC Clinic  *(EXPANDED)*
- **Catchment (source's words):** *"Ontario-wide; Virtual care available but clients must be able to travel to
  West Park for at least one assessment visit."*
- **Disability hook (quoted):** *"Outpatients: Adults with a congenital physical disability. Inpatients / past
  clients of West Park: Adults with any disability or diagnosis."*
- **Ages:** *"18 years of age and older"*
- **How to apply:** *"Physician referrals are not required; self-referrals and community referrals are accepted."*
  Referral inquiry line **416-243-3600 ext. 34679**.
- **Contact:** 170 Emmett Avenue, Toronto ON M6M 2J5 · Tel 416-243-3600 ext. 30200 · Fax 416-243-3662
- **URL:** https://www.westpark.org/en/Services/AAC — **BLOCKED / connection refused** (ECONNREFUSED
  208.67.144.145:443). Record as unverified-live; the host refused the connection rather than 403'ing.
- **Confidence: HIGH** for designation (province-published); **UNVERIFIED** that the page is currently live.
- **NOTE:** West Park + Toronto Grace + Bridgepoint all take **self/community referrals with no physician sign-off**
  — that is the single most actionable fact in this whole AAC set for a caregiver.

#### A2.7 Centralized Equipment Pool (CEP) — the plumbing behind AAC authorization
- **What it is:** *"a leasing, recycling and purchasing program, which services Augmentative and Alternative
  Communication (AAC) Clinics and Individual Authorizers across Ontario."*
- **Who runs it:** operated under **Holland Bloorview Kids Rehabilitation Hospital**; *"established in 1991 by the
  Assistive Devices Program of the Ministry of Health."*
- **Catchment:** Ontario-wide; serves *"individuals with physical disabilities of all ages"* who are eligible
  Ontario residents.
- **How to apply:** **you cannot self-refer to CEP.** Clients are assessed, prescribed and dispensed through an
  AAC Clinic or an Individual Authorizer; CEP supplies the equipment behind them.
- **Contact:** 57 Colville Road, North York ON M6M 2Y2. (⚠ a 2023 CEP document gives **20 Banigan Drive, Toronto
  M4H 1E9** — addresses disagree across CEP's own documents; verify before publishing.)
- **URL:** https://web.cepp.org/about/ — **LOADED-OK**
- **Confidence: MEDIUM-HIGH** — content is clear, but the address conflict is unresolved and the page carries no
  visible last-updated date.

#### A2.8 Not-a-Toronto-clinic but adjacent (recorded so nobody re-hunts it)
**ErinoakKids Assistive Devices Resource Service** (1230 Central Parkway West, Mississauga L5C 0A5,
905-855-2690) is the EXPANDED-level paediatric AAC clinic for *"Halton Peel Dufferin County"* — explicitly **not**
Toronto. Children's Treatment Network of Simcoe York covers *"Simcoe County and York Region"*. If a Toronto
family lives on a boundary, Holland Bloorview is the Toronto/Durham/York/Simcoe paediatric clinic.

---

### A3. OTHER DEVICE CLASSES — named Toronto ADP-authorizing services found

#### A3.1 Holland Bloorview — Orthotics & Prosthetics service (orthotics class)
- **What it is:** hospital orthotics/prosthetics service that both assesses and dispenses under ADP.
- **Cost (quoted context):** ADP *"pay 75 per cent of the device cost directly to the vendor"*; the client pays the
  remaining 25% *"unless fully covered"* through **ODSP, Ontario Works, Assistance for Children with Severe
  Disabilities, or private insurance.**
- **Ages:** paediatric **and** adult clients accepted.
- **How to apply:** health-professional referral required; referral form online.
- **Contact:** 416-424-3826 · toll-free 1-800-363-2440 · fax 416-424-3821 · oandp@hollandbloorview.ca
- **URL:** https://hollandbloorview.ca/services/programs-services/orthotics — **LOADED-OK**
- **Currency evidence (dated):** *"Effective September 15, 2025, Holland Bloorview-issued orthotic devices will be
  subject to a pricing increase."* — a dated, forward-looking operational notice = the service is live.
- **Confidence: HIGH.**

#### A3.2 Mobility / seating — NOT RESOLVED to a Toronto clinic list
No public Toronto seating-clinic register was found. Two attempts failed:
- https://www.gtarehabnetwork.ca/resources/seating-clinics — **404**
- https://www.ontario.ca/page/insulin-pumps-and-supplies-children-and-adults — **404**
The GTA Rehab Network *is* implicated as the referral rail (Bridgepoint requires the *"GTA Rehab Network
Outpatient/Ambulatory Rehab Referral Form"*), so a GTA Rehab Network clinic directory probably exists at some
other path — worth one more hunt with search budget available.
**Routing answer that IS solid:** mobility authorizer = an ADP-registered OT or PT; get names by emailing
adp@ontario.ca. Holland Bloorview, West Park, UHN Toronto Rehab and Bridgepoint all employ such clinicians.

#### A3.3 Hearing / visual / respiratory / oxygen / diabetes / enteral — authorizer identity, no Toronto list
- **Hearing:** ADP-registered **audiologist**; in adult hearing aids *"the assessor may also be the vendor"*, so
  the practical Toronto answer is a registered hearing clinic. Amounts (Mar 2 2026): hearing aids 75% up to
  **$500 per side**; FM systems up to **$1,350**; cochlear implant processors up to **$5,444**; BAHA sound
  processors **$3,000–$3,900**; printing TTY 75% up to **$393.75**.
- **Visual aids:** authorizer varies by aid type — *"ophthalmologist"* / *"optometrist"* for optical aids;
  *"vision rehabilitation worker"* for non-mounted; *"specialist teacher of the blind, rehabilitation teacher"*
  for reading/writing aids; *"orientation and mobility instructor"* for mobility; and high-tech systems need a
  *"high technology authorizer located at ADP designated centres"*. **That last phrase implies a designated-centre
  list for high-tech visual aids exists — it was not located and is the single biggest remaining gap in Part A.**
  Eligibility: *"long-term low vision or blindness in at least one eye that can't be corrected with surgery,
  regular glasses or contact lenses."*
- **Diabetes / respiratory / home oxygen / enteral / garments-braces / prostheses:** page paths confirmed (A0) but
  not fetched — search budget exhausted. **Gap, explicitly not verified.**
- **Confidence: HIGH** on authorizer profession and amounts (2026-dated ministry pages); **N/A** on Toronto lists
  because none are published.

**404s recorded (wrong-guess URLs, for the log):** /page/diabetic-equipment-and-supplies,
/page/hearing-aids-and-devices, /page/insulin-pumps-and-supplies-children-and-adults — the real paths are
/page/get-support-for-diabetes-equipment-and-supplies and /page/hearing-devices.

---

## PART B — HEALTHY BABIES HEALTHY CHILDREN (HBHC) IN TORONTO

### B1. HBHC — Toronto delivery
- **Name:** Healthy Babies Healthy Children (HBHC) Program — Toronto.
- **What it is:** *"A free, confidential, and voluntary home-visiting program that provides support in healthy
  pregnancies, building positive relationships with your child, and promoting growth and development, while
  connecting to resources and programs."* Services delivered: home visiting, breastfeeding support, health
  teaching on child development and parenting, referrals to community programs, service coordination.
- **Who runs it:** **Toronto Public Health** (City of Toronto), unit = *Child and Youth Health and Development*.
  Provincially: *"funded by the government of Ontario and delivered by your local public health unit."*
  Front-line staff are **Public Health Nurses** (registered nurses specialising in child health and development)
  and **Family Home Visitors** (trained in child growth and development, drawn from diverse cultural backgrounds).
- **Catchment (source's words):** eligibility requires *"Living in Toronto"*. The healthline record's area-served
  field oddly narrows to *"Toronto (Old Toronto)"* — treat that as a directory artefact; the City's own criterion
  is the whole city.
- **Disability hook (quoted eligibility prose):** HBHC has **no disability-specific gate**, but two of its
  "meet at least one" criteria are the developmental hook:
  - *"Healthcare professional has concerns about the health and well-being of the client, family and/or child."*
  - *"Client has concerns or questions about the child's health and development, parenting, parent-child
    relationship."*
  The remaining criteria are: *"Newcomer to Canada, here less than three years and having their first baby in
  Canada."* · *"Client has a limited informal and/or formal support system."* · *"Client has a history of or is
  experiencing physical and/or mental health illness or symptoms that are impacting capacity to parent or cope
  with pregnancy."* · *"Client is facing challenging life situations or life stressors such as homelessness,
  domestic violence, child protection concerns, no OHIP."*
  Baseline requirements (all must hold): *"Living in Toronto"* · *"Pregnant or actively parenting a baby/child who
  is three years old and younger"* · *"The legal guardian of the child(ren)"* · *"Available for home visits during
  the program's hours of operation."*
  **Screening instrument:** the provincial page names the *"Early Years Check-In questionnaire to identify
  concerns about how your child is developing"* — this is the developmental-surveillance component, and it is the
  mechanism by which HBHC becomes an early-identification front door into the disability system.
- **Ages:** prenatal through *"birth up until a child's third birthday"*; a child can enter HBHC up to the third
  birthday. (Note the provincial page uses looser wording — a child *"who hasn't started school yet"* — so the
  hard 0–3 gate is the **Toronto** rule; carry Toronto's.)
- **Cost:** free. *"The program is free, voluntary and offered province wide."*
- **How to apply:** two routes. (1) **Regulated health-care and social-service providers** refer via Toronto Public
  Health's **Online Referral Form**. (2) **Everyone else — including families self-referring —** contacts Toronto
  Public Health directly at **416-338-7600**, or eChat with a Public Health Nurse.
- **Contact:** Toronto Public Health, Child and Youth Health and Development, 277 Victoria St, Toronto ON M5B 2L6 ·
  **416-338-7600** · TTY 416-392-0658 · PublicHealth@toronto.ca · Mon–Fri 8:30–16:30 · wheelchair accessible ·
  after-hours 3-1-1 (or 416-392-2489 from outside the city).
- **URLs:**
  - https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/patient-referrals/healthy-babies-healthy-children-hbhc-program/ — **LOADED-OK**
  - https://www.torontocentralhealthline.ca/displayService.aspx?id=218789 — **LOADED-OK**
  - https://www.ontario.ca/page/healthy-babies-healthy-children-program — **LOADED-OK**
  - https://www.ontario.ca/page/healthy-babies-healthy-children — **404** (wrong guess; the `-program` suffix is correct)
- **Currency evidence (dated, three independent):** toronto.ca page **last modified October 3, 2025** ·
  healthline record **last updated February 23, 2026** · ontario.ca provincial page **last updated April 15, 2026**.
  Three separate 2025–2026 dates on three hosts = the programme is unambiguously running.
- **Confidence: HIGH.**
- **How found:** WebSearch "Healthy Babies Healthy Children Toronto Public Health Ontario program referral" →
  toronto.ca professional-referral page → healthline record → provincial page (path corrected after a 404).

### B2. Related Toronto HBHC delivery partner (lead, not verified)
**Strides Toronto — "Babies Best Start / Healthy Babies Healthy Children"**
(https://stridestoronto.ca/program-service/babies-best-start-healthy-babies-healthy-children/) surfaced in search
as a Toronto agency running an HBHC-branded service, which suggests TPH sub-contracts or co-delivers the Family
Home Visitor stream. **NOT FETCHED — search budget exhausted.** Worth one fetch next pass; if real, it is a
second Toronto delivery agent for the same provincial programme and materially changes the routing answer.
**Confidence: LOW** (search-snippet only).

---

## PART C — ONTARIO HOME AND VEHICLE MODIFICATION PROGRAM (HVMP)

### C1. HVMP — Toronto (province-wide, single administrator)
- **Name:** Home and Vehicle Modification Program (HVMP) / "Ontario Home & Vehicle Modification Program".
- **What it is:** *"Financial assistance towards the cost of basic home or vehicle modifications"* to reduce safety
  risk and let people stay in their homes, keep working, and participate in the community.
- **Who runs it:** **funded/administered by the Ontario Ministry for Seniors and Accessibility**, with
  **March of Dimes Canada as the service coordinator** delivering it. There is **no Toronto-specific delivery
  agent** — March of Dimes runs it centrally out of London (intake) with a North York office; Toronto residents
  apply to the same central intake as everyone else in Ontario.
- **Catchment (source's words):** Ontario (province-wide). Applicant must *"Be a permanent Ontario Resident.
  Temporary residents and visitors (e.g. tourists, students, foreign workers on a work permit, etc.) are not
  eligible."*
- **Disability hook (quoted eligibility prose):**
  - Ontario.ca: *"A person with a substantial impairment caused by bodily injury, birth defect or illness that is
    ongoing and/or recurring and is expected to last one year or more"* AND *"The impairment impedes mobility and
    results in substantial restriction in activities of daily living"*.
  - March of Dimes (current, richer): applicant must *"Have a permanent, ongoing, or recurring disability that
    impedes mobility and results in substantial restrictions in activities of daily living (eating, bathing,
    toileting, transferring, and mobility) and/or getting in and out of your home to access essential medical care
    or community services."*
- **Ages:** no age limit stated on any source fetched.
- **Cost / INCOME TEST (this is the part most summaries get wrong — HVMP *is* income-tested, unlike ADP):**
  after-tax household income bands by number of **adults** in the home —

  | Adults in household | Minimum (after-tax) | Maximum (after-tax) |
  |---|---|---|
  | 1 | $38,000 | $54,000 |
  | 2 | $54,000 | $65,000 |
  | 3 | $65,000 | $71,000 |
  | 4+ | $71,000 | $71,000 |

  Below the minimum → full funding. Between minimum and maximum → applicant must contribute. At or above the
  maximum → **ineligible**.
- **Funding maximums:** ⚠ **NOT confirmed from a current source.** The current March of Dimes "What We Fund" page
  states no dollar caps. A 211/CIOC record gives **up to $15,000 lifetime for home modifications** and **up to
  $15,000 every ten years for vehicle modifications** — but that record is **dated 09 Mar 2020**. Treat the
  $15,000/$15,000 figures as **stale and unverified**; do not publish them without a fresh source (the FAQ PDF
  linked off the HVMP FAQ page is the likely home for the current numbers).
- **CURRENT STATUS — is it open? (the thing you asked me to be careful about):**
  **It is open and accepting applications — but funding is explicitly not guaranteed.** No closure, suspension or
  waitlist notice appears on any page fetched. The operative caveat, verbatim from March of Dimes:
  *"There is no guarantee for funding upon application to HVMP. Funding will depend on the dollars available and
  eligibility of the request."* Applications are **prioritised by assessed need**, not first-come-first-served.
  There is also a hard **seasonal window**: *"Applications for outdoor lifts and ramps (with concrete work) are
  only accepted from April 1 to October 31."*
  → For Layer 1 the honest framing is **"open, discretionary, budget-limited, need-prioritised"** — not "open" and
  not "waitlisted".
- **What is funded:** assistive devices (lifts, environmental controls); home adaptations (ramps, stairlifts,
  automatic door openers, roll-in showers); home modifications (door widening, kitchen rearrangement, wet rooms);
  vehicle modifications (hand controls, seating solutions, wheelchair lifts/ramps).
- **What is NOT funded:** concrete ramps; vertical platform lifts in rental situations; **any work already done**
  (prior approval is mandatory — no retroactive reimbursement); construction defects (water damage, mould, code
  violations) which remain the homeowner's responsibility; tile/grout showers (only zero-threshold roll-in showers).
- **How to apply:** review the eligibility criteria and the information package for your funding category →
  download, print and complete the application form → gather supporting documents → submit the complete package by
  mail, email or fax. Required documents: signed application form; **proof of income (Notice of Assessment, SIN
  blacked out)**; **disability verification (OT assessment or March of Dimes verification form)**; **price quote
  from a registered vendor with cost breakdown**; proof of home ownership or rental (property tax bill, landlord
  letter, or condo board approval); for some equipment, pre-installation photos, drawings and measurements. If the
  applicant owns the home, *"a Notice of Assessment for each homeowner listed on the property tax bill"* is
  required for stairlifts, ramps, lifts, tub modifications or construction.
  **Hard warning, verbatim:** *"Incomplete applications packages will not be processed for funding. One attempt
  will be made to secure missing information."* And: approval must precede any work; payment goes to the vendor.
- **Contact:** intake toll-free **1-877-369-4867** · **hvmp@marchofdimes.ca** · fax 519-432-4923 ·
  mailing address (current, per March of Dimes) **March of Dimes Canada, 595 Bradley Ave Unit 202, London ON
  N6E 3Z8**. ⚠ The healthline record still shows the older **291 King St, 3rd Floor, London ON N6B 1R8** and
  519-642-3700 — **the address moved; use 595 Bradley Ave.** Hours Mon–Fri 09:00–16:30.
- **URLs:**
  - https://www.ontario.ca/page/home-and-vehicle-modification-program — **LOADED-OK** (last updated **Sept 21, 2022**)
  - https://www.marchofdimes.ca/en-ca/programs/am/hvmp/Pages/HVMP-How-to-Apply.aspx — **JS-only** direct
    (WebFetch returned an empty body); **LOADED-OK via https://r.jina.ai/** proxy
  - https://www.marchofdimes.ca/en-ca/programs/am/hvmp/Pages/HVMP-Eligibility.aspx — **LOADED-OK via r.jina.ai**
  - https://www.marchofdimes.ca/en-ca/programs/am/hvmp/Pages/HVMP-Funding.aspx — **LOADED-OK via r.jina.ai**
  - https://www.marchofdimes.ca/en-ca/programs/am/hvmp/Pages/HVMP-FAQ.aspx — **LOADED-OK via r.jina.ai** (thin;
    real content is in a linked FAQ PDF, not fetched)
  - https://www.marchofdimes.ca/en-ca/programs/am/hvmp/Pages/default.aspx — **LOADED-OK via r.jina.ai** (used to
    recover the correct child-page hrefs)
  - Wrong-guess paths that **404'd**: .../HVMP-Eligibility-Criteria.aspx and .../HVMP-What-We-Fund.aspx (the real
    slugs are `HVMP-Eligibility.aspx` and `HVMP-Funding.aspx`)
  - https://www.torontocentralhealthline.ca/displayservice.aspx?id=14014 — **LOADED-OK** (record last updated
    **October 1, 2025**)
  - https://peel.cioc.ca/record/CDR1538?UseCICVw=48 — **LOADED-OK** (record last updated **09 Mar 2020** — stale)
  - https://211ontario.ca/service/72738266/... — **JS-only / bot-challenged**: body returned only the word
    "Verification" (Cloudflare interstitial). Not usable via WebFetch.
- **Currency evidence (dated):** healthline service record **updated October 1, 2025** confirming active intake and
  the 1-877-369-4867 line; the March of Dimes HVMP pages are live and internally consistent (income bands,
  document list, seasonal window) though undated; ontario.ca is **stale (Sept 21, 2022)** and lacks amounts and
  the income test entirely — **do not model HVMP from the ontario.ca page alone, it is missing the income test**.
- **Confidence: HIGH** on administrator, eligibility, income bands, application mechanics and open-but-discretionary
  status. **LOW** on the dollar maximums ($15,000/$15,000 is a 2020 figure only). **MEDIUM** on "currently
  accepting" — inferred from live intake pages + an Oct 2025 directory record + the absence of any closure notice,
  rather than from a dated "we are open" statement.
- **How found:** WebSearch "Ontario Home and Vehicle Modification Program March of Dimes Canada 2026 applications
  status" → ontario.ca + March of Dimes + healthline; March of Dimes needed the r.jina.ai proxy throughout.

---

## OPEN GAPS (explicitly not closed)
1. **Visual aids "ADP designated centres"** for high-tech systems — the ministry's own wording implies a list; not
   found. Biggest Part A hole.
2. **Diabetes / respiratory / home oxygen / enteral / garments-braces / prostheses** ontario.ca pages — paths
   confirmed, pages not fetched (search budget). No Toronto authorizer info gathered for these six classes.
3. **Toronto seating & mobility clinic directory** — GTA Rehab Network is the likely publisher (it owns the
   referral form Bridgepoint uses); its seating-clinic page 404'd at the guessed path.
4. **HVMP current dollar maximums** — need the FAQ PDF linked from HVMP-FAQ.aspx.
5. **Strides Toronto** as a possible second HBHC delivery agent in Toronto — one fetch away.
6. **West Park's AAC page** refused the connection; re-try.
7. **CEP address conflict** — 57 Colville Road (about page) vs 20 Banigan Drive (2023 CEP doc).

---

## HUNT LOG

### Searches run (WebSearch) — 4 total, budget then exhausted at 200/200 for the session
1. `Assistive Devices Program authorizer Toronto Ontario list registered authorizer` → returned the healthline
   ADP-authorizer category pages (id=11231, id=402562), ontario.ca ADP hub + register-an-authorizer page,
   forms.mgcs.gov.on.ca, assistivedevicesprogram.ca, 211north. **Productive** — gave both healthline entry points.
2. `Healthy Babies Healthy Children Toronto Public Health Ontario program referral` → toronto.ca HBHC
   professional-referral page, healthline id=218789, Strides Toronto, several non-Toronto health units.
   **Productive.**
3. `Ontario Home and Vehicle Modification Program March of Dimes Canada 2026 applications status` → ontario.ca
   HVMP, marchofdimes How-to-Apply, healthline id=14014, peel.cioc.ca, 211ontario, grantedai. **Productive**, but
   returned **no** current-status statement — which is itself the finding.
4. `Holland Bloorview ADP authorizer seating clinic Toronto Ontario Assistive Devices Program` → **the jackpot**:
   surfaced the CEP AAC-clinic-mandates PDF, web.cepp.org, Holland Bloorview AAC + orthotics pages, OSOT seating
   resource. This one query produced most of Part A.
5. `March of Dimes Home Vehicle Modification Program HVMP waitlist not accepting applications Ontario 2025` →
   **REFUSED — web search budget exhausted (200/200)**. Returned nothing. Everything after this point was
   WebFetch-only on known or derived URLs. This is why gaps 1–3 above are open.

### Blocked / failed URLs
- `https://www.westpark.org/en/Services/AAC` — **connection refused** (ECONNREFUSED 208.67.144.145:443)
- `https://211ontario.ca/service/72738266/...` — **JS-only / bot challenge**, body was just "Verification"
- `https://www.marchofdimes.ca/.../HVMP-How-to-Apply.aspx` — direct fetch returned an **empty body** (JS-rendered);
  succeeded via `https://r.jina.ai/https://...`. All March of Dimes pages needed the proxy.
- `https://web.cepp.org/wp-content/uploads/2024/09/AAC-Clinic-Mandates-as-of-September-2024.pdf` — fetched OK but
  WebFetch **could not parse the PDF** (returned raw compressed stream); extracted locally with `pypdf`
  (`pdftotext` was not installed). Text at
  `/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/c864a0a8-1540-44b4-bf22-a734b18ad49d/scratchpad/aac.txt`
- **404s (all wrong-guess paths, corrected where noted):**
  `ontario.ca/page/insulin-pumps-and-supplies-children-and-adults` ·
  `ontario.ca/page/diabetic-equipment-and-supplies` (→ `/page/get-support-for-diabetes-equipment-and-supplies`) ·
  `ontario.ca/page/hearing-aids-and-devices` (→ `/page/hearing-devices`) ·
  `ontario.ca/page/healthy-babies-healthy-children` (→ `/page/healthy-babies-healthy-children-program`) ·
  `gtarehabnetwork.ca/resources/seating-clinics` ·
  `marchofdimes.ca/.../HVMP-Eligibility-Criteria.aspx` (→ `HVMP-Eligibility.aspx`) ·
  `marchofdimes.ca/.../HVMP-What-We-Fund.aspx` (→ `HVMP-Funding.aspx`)

### Pages successfully loaded (36 WebFetch calls, ~28 productive)
ontario.ca: ADP hub (×2), ADP-for-health-care-professionals, mobility-aids, communication-aids, hearing-devices,
visual-aids, HVMP, healthy-babies-healthy-children-program.
toronto.ca: HBHC professional-referral page (×2, second for the full verbatim criteria list).
torontocentralhealthline.ca: listServices id=11231, listServicesDetailed id=402562, displayservice id=14014 (HVMP),
displayService id=218789 (HBHC).
marchofdimes.ca via r.jina.ai: hvmp default (×2), How-to-Apply, Eligibility, Funding, FAQ.
hollandbloorview.ca: AAC/CWAS, orthotics, ADP family-resource page (empty shell).
web.cepp.org: about, AAC-clinic-mandates PDF.
peel.cioc.ca: HVMP record.

### Approximate tool-call count
**~45 total** — 1 ToolSearch, 4 Bash (mkdir, PDF extraction ×2, grep), 4 WebSearch (3 productive + 1 refused),
36 WebFetch.
