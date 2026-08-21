# 04_provlocal / SUB — CHILDREN'S SERVICES · ONTARIO AUTISM PROGRAM (local delivery) · LEGAL CLINIC
# Area: City of London (single-tier) + County of Middlesex's eight lower-tier municipalities
# (Adelaide-Metcalfe, Lucan Biddulph, Middlesex Centre, Newbury, North Middlesex,
#  Southwest Middlesex, Strathroy-Caradoc, Thames Centre)
# Agent: Opus (claude-opus-5). No sub-agents spawned (forbidden by task).
STATUS: **COMPLETE** — 2026-08-21. Written early per the brief and re-saved continuously throughout.
Search budget: 4 of ~35 WebSearch used. **I did not run out of search.**

## THREADS
1. Children's services local delivery agents (ICDP · Preschool Speech & Language · Blind-Low
   Vision · Infant Hearing · coordinated access / SmartStart Hub · School Therapy Services ·
   children's mental health lead agency · children's respite/residential door)
2. Ontario Autism Program — LOCAL delivery agencies (core clinical, caregiver-mediated early
   years, entry-to-school, foundational family services) + Autism Ontario local presence
3. Community legal clinic with ODSP / SBT appeals practice — City vs County coverage, and
   the CRITICAL question of satellite/outreach clinics in the county towns

## 1. Repo pre-check (required by the brief — run before flagging anything new)
`grep -i` against `data/local_resources.csv` + `data/programs.csv`, 2026-08-21:

| term | local_resources | programs | disposition |
|---|---|---|---|
| tykeTALK / "tyke" | 0 | 0 | NEW |
| Thames Valley / TVCC | 0 | 0 | NEW |
| Vanier | 0 | 0 | NEW |
| CPRI / "Child and Parent Resource" | 0 | 0 | NEW |
| Merrymount | 0 | 0 | NEW |
| Middlesex | 0 | 0 | NEW |
| Western University | 0 | 0 | NEW |
| SmartStart | 7 | 7 | **carried as a CONCEPT under other areas** (RJCHC Hamilton, ErinoakKids Peel, DSO Toronto, Surrey Place, CTN Simcoe-York, Empower Simcoe, York EIS). NO London hub carried → the TVCC hub is NEW |
| Infant Hearing | 5 | 8 | carried for OTHER areas' lead agencies; no SW-region lead carried → NEW |
| Blind-Low Vision | 2 | 4 | same → NEW |
| "Infant and Child Development" | 4 | 6 | carried = Empower Simcoe, Centennial (Toronto), York EIS, **ICDS Peel**. No London/Middlesex ICDP → NEW |
| Autism Ontario | 4 | 2 | **`loc_autism_ontario` IS CARRIED** (province-wide row). A London chapter is a CHILD of a carried body — flag as an ADDITION to the carried row, not a new org |
| AccessOAP | 4 | 4 | **CARRIED** (provincial intake). Local OAP delivery agencies are NEW; AccessOAP itself is not |
| ARCH | 47/82 (mostly substring noise) | | `loc_arch` IS CARRIED — specialty disability-law clinic, province-wide, "does NOT handle routine individual ODSP appeals" |
| "Neighbourhood Legal" | 1 | 0 | = `loc_neighbourhood_legal_toronto` (**Toronto**, downtown-east). A London clinic of a similar name would be a DIFFERENT body — check carefully |
| "legal clinic" / "Community Legal Services" | 8 / 7 | | carried clinics = Hamilton, ARCH, Mississauga, North Peel & Dufferin, Neighbourhood (Toronto), Rexdale, Halton, CLCYR, Simcoe-Haliburton-Kawartha. **NO London/Middlesex clinic carried** → NEW |
| "London" | 2 | 3 | all false positives / adjacent: `loc_karis` (catchment prose names "London" among Karis's South region, field deliberately scoped to the six covered areas), `loc_sciontario_barrie` (SCI Ontario's region list names a London office), `prog_hvmp` (March of Dimes HVMP mailing address is in London), `prog_rmhc_toronto` (names a London House, not modelled), **`prog_osp_west_hamilton`** (see the CATCHMENT NOTE at the end of this file) |

**Bottom line: ZERO London/Middlesex children's, autism-delivery or legal-clinic bodies are
carried.** The duplicate risk is confined to three PROVINCIAL bodies that ARE carried —
Autism Ontario, AccessOAP and ARCH — and each is handled as an addition-to-carried-row below.

## 2. Candidates

---

# THREAD 1 — CHILDREN'S SERVICES

## ⚠ THE HEADLINE FINDING OF THIS THREAD: FOUR DIFFERENT CATCHMENTS, ONE AGENCY

Thames Valley Children's Centre runs the SmartStart Hub, tykeTALK, Blind-Low Vision and Infant
Hearing for this area. **They do NOT share a catchment, and giving them one is the measured
past defect this task named.** Read verbatim off each programme's own page, same day
(2026-08-21):

| Programme | Counties named, in the source's words | Ages |
|---|---|---|
| **SmartStart Hub at TVCC** | "London/Middlesex, Elgin, Oxford, Huron, Perth, Grey, and Bruce counties" — **7, no Lambton** | "aged 0 – 19, (or up to age 21 if they are in school)" |
| **tykeTALK (Preschool Speech & Language)** | "London-Middlesex, Elgin and Oxford counties" — **3 only** | preschoolers / birth to school entry |
| **Blind Low Vision EIP** | "the southwest region which includes Elgin, London/Middlesex, Oxford, Huron, Perth, Grey, Bruce **and Lambton** counties" — **8** | "birth to school entry" |
| **Infant Hearing Program** | "Southwestern Ontario including Elgin, London/Middlesex, Oxford, Huron, Perth, Grey, Bruce **and Lambton** counties" — **8** | "birth to 6 years of age" |

Grey and Bruce preschool speech is a SEPARATE programme ("Grey Bruce Preschool Speech and
Language Program"), also run by TVCC — i.e. TVCC runs two PSL programmes with different brands
and different catchments. **Lambton is in BLV/IHP but NOT in the SmartStart Hub and NOT in
tykeTALK.** All four include London/Middlesex, so all nine of our municipalities are covered by
all four — but the boundary statement must not be shared.

---

### SmartStart Hub at TVCC
- **What it is:** Ontario's single coordinated entry point for children's developmental services in this region — one door that takes the family's story once and routes them to assessments and services at TVCC and in the community.
- **Who runs it:** Thames Valley Children's Centre (TVCC) — provincially-funded children's treatment centre, MCCSS-designated SmartStart Hub host.
- **Which municipality/municipalities:** all nine — City of London, plus Adelaide-Metcalfe, Lucan Biddulph, Middlesex Centre, Newbury, North Middlesex, Southwest Middlesex, Strathroy-Caradoc, Thames Centre (all inside "London/Middlesex").
- **Catchment (source's words):** "Children aged 0 – 19, (or up to age 21 if they are in school), living in **London/Middlesex, Elgin, Oxford, Huron, Perth, Grey, and Bruce counties** may be eligible." ⚠ **Lambton is absent here but present in BLV/IHP.**
- **Disability hook (quoted):** "Clear entry point to services for families with concerns about their child's development (birth to school exit)." The focus areas are stated as a child/youth's ability to "move around · perform daily activities such as feeding or getting dressed · understand other people or tell people what they want · get along with others · understand how behaviour impacts their ability to participate in activities."
- **Ages:** 0–19, or to 21 if still in school.
- **Cost:** not stated on the page; MCCSS-funded children's treatment centre service (no fee named anywhere on the page).
- **How to apply:** self-refer. "Get connected today by calling an Intake Coordinator at 519.685.8716 (in London calling area) / 1.866.590.8822 ext 58716 (toll free)" OR "fill out the online referral form, check the box 'SmartStart Hub Services' and a team member will follow up with you." Then: "Once our intake team receives a referral, we will contact you… We will book a telephone call with the family and the team member."
- **URLs:** `https://www.tvcc.on.ca/smartstart-hub-tvcc` — **LOADED-OK** (HTTP 200, 7,673 bytes of real prose, quoted above). Child: `https://www.tvcc.on.ca/resource/smartstart-hub-questions-answers` (in sitemap). Referral: `https://www.tvcc.on.ca/tvcc-referral-forms`.
- **Contact:** 519-685-8716 (London calling area) / 1-866-590-8822 ext 58716 toll-free — both off the SmartStart Hub page itself. Address 779 Base Line Road East, London N6C 5Y6 (Phase A, tvcc.on.ca/about-us).
- **Currency evidence:** page is in the live Drupal sitemap; the same sitemap carries TVCC job postings modified **2026-08-21** (`/career/physiotherapist-school-therapy-services`, lastmod 2026-08-21T10:16:41) and **2026-08-20** — the site is being edited today. TVCC is actively hiring a School Therapy Services physiotherapist and an SLP for Autism & Behavioural Services.
- **Confidence:** **HIGH.** First-party page, own catchment prose, own phone, live site edited today.
- **Modality + provenance:** 04_provlocal. Found by enumerating `https://www.tvcc.on.ca/sitemap.xml` (272 URLs, Drupal simple_sitemap) — the path `/smartstart-hub-tvcc` was NOT linked from anywhere I had, and no WebSearch was used to find it.
- **Already carried?** NO. `grep -i smartstart` returns 7 rows, all other areas (Hamilton RJCHC, Peel ErinoakKids, Toronto, Simcoe-York CTN, York EIS). **This answers the task's open question: there IS a SmartStart Hub in this area, and it is at TVCC.**

### tykeTALK — Preschool Speech and Language Program (London-Middlesex, Elgin, Oxford)
- **What it is:** the Ontario Preschool Speech and Language Program as delivered here — free speech, language, stuttering, feeding/swallowing and pre-literacy help for children up to school entry. **`tyketalk.com` is the live public brand; it 301s to `tvcc.on.ca/tyketalk`.**
- **Who runs it:** TVCC holds oversight and coordinated access; **service is delivered by three bodies.** Quoted: "TVCC provides oversight and coordinated access to tykeTALK speech and language services for preschoolers in London-Middlesex, Elgin and Oxford counties. **Services are provided by TVCC, Western University and Woodstock Hospital.** Service requests can be made through TVCC intake and referral team."
- **Which municipality/municipalities:** all nine (London + the eight Middlesex lower-tiers).
- **Catchment (source's words):** "London-Middlesex, Elgin and Oxford counties." **Three counties — NOT the eight of BLV/IHP and NOT the seven of the SmartStart Hub.**
- **Disability hook (quoted):** "We help children with communication including augmentative and alternative communication, speech (articulation), language, stuttering, feeding/swallowing, and pre-literacy needs."
- **Ages:** preschool — birth to school entry.
- **Cost:** no fee stated on the page (MCCSS-funded PSL programme).
- **How to apply:** referral through TVCC intake — 519.685.8716 / 1.866.590.8822 ext 58716, or the online referral form; a dedicated page exists at `/tyketalk/making-a-referral`. After referral: "you will receive a call to schedule an initial assessment with a speech-language pathologist (SLP) licensed by the College of Audiologists and Speech-Language Pathologists of Ontario. **At this time, many initial assessments are virtual.**" A Focus© Parent Questionnaire is sent ahead.
- **URLs:** `https://www.tvcc.on.ca/program/preschool-speech-and-language` — **LOADED-OK** (200, 10,295 bytes). `https://www.tyketalk.com/` — **LOADED-OK, 301 → `https://www.tvcc.on.ca/tyketalk`** (200). 46 tykeTALK child pages in the sitemap.
- **Contact:** 519.685.8716 / 1.866.590.8822 ext 58716 — from the programme page. A separate `/tyketalk/contact-information` page exists.
- **Currency evidence:** live sitemap; TVCC hiring an SLP (`/career/speech-language-pathologist`, lastmod 2026-07-30) and an SLP for its clinic (lastmod 2026-05-20).
- **Confidence:** **HIGH.**
- **Modality + provenance:** 04_provlocal. Probed `tyketalk.com` directly (guessed brand domain) → 301 proved the lead agency without a search; catchment read off the TVCC programme page.
- **Already carried?** NO — 0 hits for "tykeTALK", "tyke", "Thames Valley", "TVCC".
- ⚠ **SUB-FINDING worth a verifier's attention: the delivery split.** A London family's tykeTALK therapy may be delivered by **Western University** (its speech and hearing clinic) rather than by TVCC itself, and an Oxford family's by **Woodstock Hospital** — but the referral still goes through TVCC. Which of the three a Middlesex family actually sees is NOT stated on this page. Flagged as unsettled; see hunt record.

### Blind Low Vision Early Intervention Program — Southwest Region (TVCC is the lead agency)
- **What it is:** the Ontario Blind-Low Vision EIP here — Early Childhood Vision Consultants working in the family's own home and childcare setting with children born blind or with low vision.
- **Who runs it:** TVCC. Quoted: "**TVCC is the lead agency and service provider for the BLVEIP in the Southwest Region.**"
- **Which municipality/municipalities:** all nine.
- **Catchment (source's words):** "Services are provided to children and their families living in **the southwest region which includes Elgin, London/Middlesex, Oxford, Huron, Perth, Grey, Bruce and Lambton counties.** Visits take place within the child's home and community (i.e., early childhood settings)." **Eight counties — Lambton IS included, unlike the SmartStart Hub and tykeTALK.**
- **Disability hook (quoted):** "Children from birth to school entry may be referred **with a formal diagnosis of visual impairment or without a formal diagnosis if there are enough indicators that the child is demonstrating visual issues impacting their development.** The BLVEIP will support families in accessing vision care and obtaining confirmation of a visual impairment." — i.e. **a diagnosis is NOT a gate**, which is exactly the kind of eligibility prose the title would not have told you.
- **Ages:** birth to school entry.
- **Cost:** none stated (MCCSS programme).
- **How to apply:** "Referrals can be made by **parents, caregivers or professionals with the consent of the parent.**" There is also a low-commitment door: "**Let's Talk Vision!** Do you have questions about a child's vision from birth to school age? A TVCC Early Childhood Vision Consultant (ECVC) can help… fill out the form… and let us know your preferred day and time for a call."
- **URLs:** `https://www.tvcc.on.ca/program/blind-low-vision-eip` — **LOADED-OK** (200, 8,500 bytes). Links out to `https://www.ontario.ca/page/blind-low-vision-early-intervention-program` (the Ministry programme, already carried provincially). BLVEIP flyer offered in English and French.
- **Contact:** **1-877-818-8255** (this is a DIFFERENT number from the SmartStart/tykeTALK intake line) — from the programme page.
- **Currency evidence:** live sitemap; "Let's Talk Vision" is an active intake form; the page carries a current-season participation list ("Autism Mail Club **2026-27**", "Therapeutic Recreation Fall Open House").
- **Confidence:** **HIGH.**
- **Modality + provenance:** 04_provlocal, sitemap enumeration.
- **Already carried?** NO local lead agency carried.

### Infant Hearing Program — Southwest Region (TVCC is lead agency and coordinator)
- **What it is:** newborn hearing screening, audiology assessment, hearing-aid prescription and family language support.
- **Who runs it:** TVCC. Quoted: "**TVCC is the lead agency and coordinator of the Infant Hearing Program for the Southwest region.** The Infant Hearing Program is funded by the Ministry of Children, Community and Social Services (MCCSS)."
- **Which municipality/municipalities:** all nine.
- **Catchment (source's words):** "Children from **birth to 6 years of age** in **Southwestern Ontario including Elgin, London/Middlesex, Oxford, Huron, Perth, Grey, Bruce and Lambton counties.**" **Eight counties.**
- **Disability hook (quoted):** "Infant Hearing services focus on identifying all infants with permanent hearing loss; giving parents and caregivers the information they need to make timely, informed decisions; and providing the services necessary to maximize family communication and language development." Named services include "Audiological assessment for infants identified with a 'refer' result from the screening · Re-assessment of high-risk infants ('surveillance') · Amplification (i.e., hearing instrument) prescription and verification · Information and support for families (Social Worker / Family Support Worker) for those identified with permanent hearing loss".
- **Ages:** birth to 6 — **note this differs from BLV's "birth to school entry" and from the Hub's 0–19.**
- **Cost:** none stated.
- **How to apply:** universal — screening is automatic. The page gives a parent-initiated fallback that is operationally the most useful line on it: "**Universal Newborn Hearing Screening takes place in the community. If your baby is over 2 weeks old and you have not been contacted to book a hearing screening: Please call 1-877-818-8255 or 519-663-0273.**" And: "If a community screener leaves a message, please call back **within 5 days of the birth of your baby**."
- **URLs:** `https://www.tvcc.on.ca/program/infant-hearing-program` — **LOADED-OK** (200, 8,255 bytes). Sibling `https://www.tvcc.on.ca/tyketalk/infant-hearing-program` also in sitemap; `https://www.tvcc.on.ca/visionhearing` is the landing page.
- **Contact:** **1-877-818-8255** and **519-663-0273** — both from the programme page.
- **Currency evidence:** live sitemap; current-season participation list on the page.
- **Confidence:** **HIGH.**
- **Modality + provenance:** 04_provlocal, sitemap enumeration.
- **Already carried?** NO local lead agency carried.

(more candidates follow — file is being appended as work proceeds)

## 3. Hunt record
(pending)

### School Therapy Services (TVCC) — CONFIRMED AND DEEPENED
- **What it is:** OT, PT and some SLP delivered *inside* the child's publicly-funded school so the student can attend and take part in school routines.
- **Who runs it:** TVCC. The page also states the structural rule that explains why this is a CTC job at all: "In Ontario schools, Children's Treatment Centres either provide or contract other agencies to provide Occupational Therapy (OT), Physiotherapy (PT) and some Speech-Language Therapy (SLP) services."
- **Which municipality/municipalities:** all nine.
- **Catchment (source's words):** "TVCC provides School Therapy Services in publicly funded schools in **London, Middlesex, Elgin, Oxford, Huron, Perth, Grey and Bruce counties.**" (Phase A's statement CONFIRMED verbatim, 2026-08-21, independently re-fetched.) **No Lambton** — same set as the SmartStart Hub, different from BLV/IHP.
- ⚠ **NEW, and it matters for Middlesex specifically:** "TVCC **also** provides OT, PT and SLP services for students at **Standing Stone School on the Oneida Nation of the Thames** and **Antler River School on the Chippewas of the Thames First Nation.**" Both First Nations are geographically within/adjoining Middlesex County, and **their schools are federally-operated, i.e. NOT "publicly funded schools" under the main sentence** — they are named separately precisely because the main catchment clause would not have reached them. A family at Oneida or Chippewas of the Thames IS served, and no keyword sweep for "Middlesex" would have found that line.
- **Disability hook (quoted):** "Therapy services may be available at school to enable a student to attend and participate in school routines." Discharge gate quoted: "Some students may be discharged after the assessment if it is determined that **they do not meet criteria for a session of service.**"
- **Ages:** school-aged (implicit — publicly funded school students).
- **Cost:** none stated.
- **How to apply — THE ANSWER TO THE TASK'S QUESTION: SCHOOL-INITIATED, NOT PARENT-INITIATED.** Quoted: "**School Therapy Services need to be initiated through your child's school. Speak to your School Principal to access these services.** … Schools can make a referral by completing and submitting the required forms found on the Intake and Referrals page." Step 2 spells out the parent's actual role: "**With consent from you, the school team will make a referral to TVCC.**" A parent cannot self-refer here — which is the opposite of the SmartStart Hub, BLV and tykeTALK, all of which accept a parent referral directly. **This is the single most misroutable fact in this thread.**
- **Waitlist — published as a fact, but NO published length.** Quoted: "TVCC will review the referral package received from the school. **If the student is placed on a waitlist for service, the school will receive confirmation.** Before service will start, the family and school will be contacted by the therapist." And: "**Referrals are prioritized based on urgency/severity of need.**" And the lever a family can actually pull: a **Student Update Form** (online EN, online FR, downloadable) exists specifically because "If a student's needs have increased, **it may change the length of time waiting for service.**" Instruction quoted: "Please submit the form instead of calling TVCC directly; if TVCC has questions, we will contact you after reviewing the form." There is an interim resource offer while waiting ("Bitmoji Classroom").
  ⚠ **No numeric waitlist figure is published on this page.** Recorded as an absence at the grain "TVCC's own School Therapy Services page, 2026-08-21, direct fetch" — NOT as "TVCC publishes no wait times anywhere."
- **URLs:** `https://www.tvcc.on.ca/program/school-therapy-services` — **LOADED-OK** (200, 36,858 bytes raw). `https://www.tvcc.on.ca/school-related-services` — **LOADED-OK**. `https://www.tvcc.on.ca/tvcc-referral-forms` — **LOADED-OK**.
- **Contact:** "Contact your school Principal or one of our Intake Coordinators: 519.685.8716 (in London calling area) / 1.866.590.8822 ext 58716 (Toll free for callers outside the London calling area)" — the toll-free framing tells you the eight Middlesex municipalities may be outside the London calling area.
- **Currency evidence:** TVCC is **actively recruiting a Physiotherapist for School Therapy Services**, posting modified **2026-08-21T10:16:41** (today) — a dated first-party artifact that the programme is running and staffing.
- **Confidence:** **HIGH.**
- **Modality + provenance:** 04_provlocal. Phase A named the page; I re-fetched it and read the whole referral pathway and the First Nations schools clause, neither of which Phase A carried.
- **Already carried?** NO.

---

## CHILDREN'S MENTAL HEALTH — THE LEAD AGENCY, AND THE PROVIDER SET IT NAMES

### Vanier Children's Mental Wellness — MCCSS-designated Lead Agency, London-Middlesex service area
- **What it is:** the designated Lead Agency for the child and youth mental health (CYMH) system in London-Middlesex, and itself a direct treatment provider (family therapy, in-home, day treatment, live-in, ACT, eating disorders).
- **Who runs it:** Vanier Children's Mental Wellness (the website's own `og:site_name` still reads "Vanier Children's Mental Health" — **both names are in live use on the same site**; the body copy and the sitemap path `/about-vanier-childrens-mental-wellness` use "Mental Wellness"). Charity / transfer-payment agency, provincially funded.
- **Which municipality/municipalities:** City of London PLUS named rural Middlesex communities — quoted: "Our services are provided in **London and rural Middlesex communities (Strathroy, Parkhill, Glencoe, Dorchester, and Lucan).**" Those map to Strathroy-Caradoc, North Middlesex (Parkhill), Southwest Middlesex (Glencoe), Thames Centre (Dorchester) and Lucan Biddulph (Lucan) — **five of the eight.** Adelaide-Metcalfe, Middlesex Centre and Newbury are NOT named as service locations (the catchment is still the whole service area; these are the delivery SITES).
- **Catchment / designation (source's words — this is the designation source the task asked for):**
  > "Moving on Mental Health is a province-wide action plan initiated by the Ministry of Children and Youth Service in 2014. … **Vanier Children's Mental Wellness is the Lead Agency for the London-Middlesex service area.** As Lead Agency, Vanier is responsible for working to improve the functioning of the system collaboratively with the six other agencies in our area that receive funding to deliver at least one of a set of seven specific children and youth mental health services, including brief services, crisis services, counselling and therapy, family caregiver support, residential/intensive Services, targeted prevention, and specialized consultation and assessment."
  > "In 2019, the Ministry of Health transferred responsibility for funding CYMH services."
- ⚠ **THE PROVIDER SET, ENUMERATED BY THE LEAD AGENCY ITSELF** — this is a register, not a guess, and it is the highest-value list in this thread. "The seven agencies include:"
  1. **Boys and Girls Club of London**
  2. **Community Services Coordination Network (CSCN)** ← the same body Phase A found running DSO South West Region / Passport. It is a funded CYMH provider too.
  3. **Humana Community Services**
  4. **London Health Sciences Centre, Child and Adolescent Mental Health Care Program**
  5. **Merrymount Family Support and Crisis Centre**
  6. **St. Leonard's Community Services**
  7. **Vanier Children's Mental Wellness**
- **Disability hook (quoted):** "Our services are designed to support families with children struggling with **social, emotional, behavioural, and mental health issues.**"
- **Ages:** "children and youth (up to 18 years old) and their families." Tandem intake splits by age per agency (below).
- **Cost:** quoted — "Most are supported through provincial funding and are **offered at no cost to the family.**" ("Most", not all — a verifier should not upgrade this to "free".)
- **How to apply:** through **Tandem** (below), not through a Vanier-specific intake.
- **URLs:** `https://www.vanier.com/lead-agency` — **LOADED-OK** (200, 21,007 bytes). `https://www.vanier.com/programs-services` — **LOADED-OK**. `https://www.vanier.com/contact-us` — **LOADED-OK**. `https://www.vanier.com/sitemap_index.xml` — **404 (a real Drupal "Page Not Found" body, correctly identified as a 404 and not a block); the working sitemap is `/sitemap.xml`.**
- **Contact:** General inquiries **519-433-3101**; **Tandem Crisis and Intake Line 519-433-0334**; **871 Trafalgar Street, London ON N5Z 1E6** — all from `/contact-us`. French-language line: **519-433-3101 poste 228** (from `/tandem`).
- **Currency evidence:** `/about-us` lastmod **2025-05-08**, `/contact-us` lastmod **2025-02-04** in the live sitemap; and a dated operational change described below ("As of April 1…"), plus a first-party PDF "**Tandem Walk In Flyer Revised September 2025.pdf**".
- **Confidence:** **HIGH** for the lead-agency designation (first-party, and the designation is asserted with its programme name and year). **MEDIUM** on whether the seven-agency list is current to today — it is undated on the page.
- **Modality + provenance:** 04_provlocal. Found by enumerating `vanier.com/sitemap.xml` (38 EN URLs) and spotting the path `/lead-agency`. No WebSearch used.
- **Already carried?** NO — `grep -i vanier` = 0 in both CSVs.

### Tandem — the 24/7 crisis line AND the coordinated-access door for children's mental health and live-in treatment
- **What it is:** one phone number that is simultaneously (a) 24/7 children's crisis response and (b) the single intake for three agencies — and, **since April, the coordinated access point for children's LIVE-IN (residential) treatment across three service areas.**
- **Who runs it:** quoted — "Tandem is a **collaboration of Vanier, Humana, and Merrymount**."
- **Which municipality/municipalities:** all nine (London-Middlesex), plus two neighbouring areas for the live-in stream.
- **Catchment (source's words):** "As of April 1, our 24/7 crisis support and mental wellness program, Tandem, is expanding to support **coordinated access for live-in treatment in London-Middlesex, Huron Perth, and Oxford Elgin.**" ⚠ **The live-in catchment (3 service areas) is WIDER than the crisis/intake catchment (London-Middlesex).** Do not merge them.
- **Disability hook / who it is for (quoted, with the age split that is the operational fact):**
  > "Tandem is a 24/7 Crisis Support Services and Intake team for:
  > **Vanier Children's Mental Wellness for Birth – 18**
  > **Humana Community Services for ages 13 - 18**
  > **Merrymount - Family Support & Crisis Centre for Birth - 12**"
  > "Who is eligible? Children and Youth from **birth to age 18** and their parents/guardians."
- **THE CHILDREN'S RESIDENTIAL DOOR — and it names CPRI:** "**All referrals for live-in treatment (Humana, Vanier, CPRI) will now follow our coordinated access shared pathway.**" So the door for children's residential/live-in treatment is Tandem, and it covers **CPRI (Child and Parent Resource Institute)** — the MCCSS-operated provincial facility in London — as well as Humana and Vanier. Process quoted: "You can make a referral by **calling Tandem at 519-433-0334.** Tandem team can provide you with the intake form." Vanier's own live-in page adds the crucial line for an unattached family: "**If there is no case manager involved, clients and their families are still encouraged to call Tandem, and they will be supported in finding a case manager.**"
- **Ages:** birth–18 overall; per-agency splits above.
- **Cost:** no fee stated.
- **How to apply:** "Call **519-433-0334** anytime, day or night." Also a walk-in ("Talk-In") stream — see Drop-In below.
- **URLs:** `https://www.vanier.com/tandem` — **LOADED-OK** (200, 23,326 bytes). `https://www.vanier.com/service/live-treatment` — **LOADED-OK**. Two first-party PDFs linked and named on the page: **"Frequently Asked Questions.pdf (60.01 KB)"** (the coordinated-access model) and **"Tandem Walk In Flyer Revised September 2025.pdf (309.04 KB)"**.
- **Contact:** **519-433-0334** (24/7). Coordinated-access contact person named on the page: **Margaret Glab, mglab@vanier.com** (the site ROT-style-obfuscates it as "mglab [at] vanier.com").
- **Currency evidence:** "**Since 2022, Tandem has supported more than 4,800 children and their families**" (dated cumulative figure on the Vanier home page news item); the walk-in flyer is dated "**Revised September 2025**"; the live-in expansion is dated "As of April 1".
- **Confidence:** **HIGH.**
- **Modality + provenance:** 04_provlocal, sitemap enumeration of vanier.com.
- **Already carried?** NO.
- ⚠ **UNSETTLED:** the "As of April 1" has **no year on the page.** Given the Sept-2025 flyer and the 2022-onwards figure, April 2026 is the likely reading, but I did not settle it. A verifier should date it before a row asserts "since April 2026".

### Vanier Talk-In / Drop-In clinics — walk-in counselling in London AND rural Middlesex
- **What it is:** first-come-first-served walk-in counselling sessions, no appointment.
- **Who runs it:** Vanier Children's Mental Wellness.
- **Which municipality/municipalities:** "various locations across **London and rural Middlesex**" — the named rural communities elsewhere on the site are **Strathroy, Parkhill, Glencoe, Dorchester and Lucan.**
- **Catchment (source's words):** "Vanier offers drop-in services in various locations across London and rural Middlesex. These clinics provide therapy sessions to families on a **first-come, first-served basis.**"
- **Disability hook (quoted):** "Talk-in clinics provide quick access to counseling services for children, youth, and their caregivers. Families meet with trained professionals who can provide individual or family counseling sessions." Goal quoted: "Children, youth, and their families receive counseling services in a **timely manner**."
- **Ages:** children, youth and caregivers (Vanier's overall bound is birth–18).
- **Cost:** no fee stated (Vanier's programmes page: "offered at no cost to the family" for most).
- **How to apply:** walk in. A "**Talk In Schedule**" is linked from the page.
- **URLs:** `https://www.vanier.com/service/drop-services` — **LOADED-OK** (200, 21,487 bytes).
- **Currency evidence:** the Tandem page's "Tandem Walk In Flyer **Revised September 2025**.pdf".
- **Confidence:** **MEDIUM-HIGH** — the service is first-party and clearly live; **I did not capture the actual schedule (which town, which day, which hours)**, which is the part a Strathroy or Glencoe family needs. Flagged as unsettled.
- **Already carried?** NO.
- ⚠ **Two sub-services live on this same page and are separately in scope:**
  - **PAIR — Parent and Infant Relationship Clinic:** "Staff at the Parent and Infant Relationship Clinic (PAIR) Clinic are working with partners in the community family centres to support families as they provide healthy connections to their children **under the age of 3**." One Vanier Child & Family Therapist provides "Consultation regarding infants' emotional needs and what impacts brain development · **Single-session therapy** sessions… · Hands-on practical 'in the moment' role modeling for families". Delivered **inside the community family centres** — i.e. an in-area early-years mental-health door that is not on any mental-health front page. Own page: `https://www.vanier.com/service/parent-and-infant-relationship-clinic-pair` (in sitemap).
  - **One Stop Talk (onestoptalk.ca):** free virtual counselling, **province-wide, ages 0–17**, "no prior booking or appointment required", Mon–Fri 12:00–20:00, Sat 12:00–16:00 ET, entry closes 45 min before close; "1 855 416 8255". **This is a PROVINCIAL programme surfaced on a local page** — a candidate for the provincial layer rather than a London row, but note it is NOT currently carried (grep "One Stop Talk" not run against the CSVs as a separate term — flagged for the verifier).

### Other CYMH-funded agencies in the London-Middlesex service area (LEADS, not finished candidates)
Named by the Lead Agency itself (see the enumerated seven above). Each is a **funded deliverer of at least one of the seven CYMH service types** in this service area, which is a documented catchment statement by the funder-designate. None is carried in `data/` (all greps = 0). I did not have budget to work each to the six-test bar; they are handed to the verifier as high-quality leads with their provenance:
- **Boys and Girls Club of London** — CYMH-funded.
- **Community Services Coordination Network (CSCN)** — CYMH-funded **and** (per Phase A) the DSO South West Region / Passport body at 171 Queens Ave, London N6A 5J7. **A single organisation sitting on both the adult developmental door and the children's mental health provider list is exactly the kind of thing a row set gets wrong.**
- **Humana Community Services** — CYMH-funded; Tandem partner; ages 13–18; a live-in treatment provider under Tandem coordinated access.
- **London Health Sciences Centre — Child and Adolescent Mental Health Care Program** — hospital-based CYMH.
- **Merrymount Family Support and Crisis Centre** — CYMH-funded; Tandem partner; **birth–12**; site live (`https://www.merrymount.on.ca/` HTTP 200, 39,777 bytes; Squarespace).
- **St. Leonard's Community Services** — CYMH-funded.
- **CPRI — Child and Parent Resource Institute** — NOT on the seven-agency list (it is MCCSS-operated, not a transfer-payment agency), but **named by Tandem as one of the three live-in treatment destinations**. In London. Grep = 0.

---

## INFANT AND CHILD DEVELOPMENT — ⚠ IT IS NOT CALLED THAT HERE

### Home Visiting Program for Infants (HVPI) — the Infant Child Development Program for London-Middlesex, run by CPRI
- **What it is:** Ontario's Infant Child Development Program (ICDP) as delivered in this area — a free, primarily **home-based** early intervention service for children birth-to-school-entry with a developmental disability or a risk of developmental delay. **Locally it is NOT branded "Infant and Child Development Program"** — the register entry, and therefore the name a family will see, is "**Home Visiting Program for Infants**".
- **Who runs it:** quoted from the register record — "**Sponsoring Agency: Child Parent Resource Institute (CPRI)**". CPRI is **directly operated by the Government of Ontario** (MCCSS), not a transfer-payment charity — corroborated by the register itself listing the program manager with an **`@ontario.ca`** address.
- **Which municipality/municipalities:** all nine, and the register names Middlesex towns explicitly.
- **Catchment (source's words, verbatim from the OAICD member record):**
  > "**Area:** London, Middlesex, Huron, Perth, Oxford, Elgin Counties"
  > "**Includes:** Aylmer, Clinton, **Dorchester**, Goderich, Ingersoll, Listowel, London, **Parkhill**, Port Burwell, St. Mary's, St. Thomas, Stratford, **Strathroy**, Tillsonburg, Vienna, Woodstock, Wroxeter"
  **Six counties — a FIFTH distinct catchment in this thread, different again from all four TVCC ones.** The "Includes" town list names **Dorchester (Thames Centre), Parkhill (North Middlesex) and Strathroy (Strathroy-Caradoc)** — three of our eight — by name.
- **Disability hook (quoted from ontario.ca, the programme's provincial page):** "The program serves children from birth to school entry who have a developmental disability and/or risk of developmental delay. It is primarily a home-based early intervention program…" and, crucially for a caregiver: "**The Program works with children based on functional needs and concerns; a medical diagnosis is not required, you do not need a referral from your doctor to access ICDP services.**" Eligibility restated: "if you have concerns about your child's development · from birth until they start school · **No medical diagnosis is required.**"
- **Ages:** birth to school entry.
- **Cost:** "a **free** early child development program" (ontario.ca).
- **How to apply:** "You can register by contacting an ICDP program near you. **Referrals to ICDP can be made by parents, physicians and community agencies.** Check with your local program or a SmartStart Hub for more information on how to access the Infant Child Development Program." (ontario.ca) — i.e. the TVCC SmartStart Hub above is an explicitly sanctioned door into this programme. And OAICD states the structural tie: "**ICDPs are required partners for the SmartStart Hubs and may act as the first point of contact with the children's service sector for many families.**"
- **URLs:**
  - `https://www.oaicd.ca/memberdirectory/homevisitingprogramforinfantslondon` — **LOADED-OK** (via r.jina.ai; the record's four fields quoted above).
  - `https://www.ontario.ca/page/infant-child-development-program` — **LOADED-OK via r.jina.ai** (direct curl returned a body my extractor could not read — ontario.ca is JS/CMS-shaped; the proxy returned full markdown, Published Time 2022-09-29).
  - `https://www.oaicd.ca/sitemap.xml` — **LOADED-OK** (36 EN paths).
  - OAICD directory PDFs linked from ontario.ca: `…/OAICD-Directory-2017.pdf` and `…/OAICD-Directory-2022-January-2022-no-appendix.pdf` — ⚠ **both "PDF" links actually serve the LIVE member-directory HTML page, not a PDF.** That is a useful accident: it means the ontario.ca link resolves to the CURRENT register rather than a 2017/2022 snapshot. Footer reads "© 2025 The Ontario Association for Infant and Child Development".
- **Contact:** register names "**Program Support Manager: Bob Rabaey**" with an `@ontario.ca` address. ⚠ **The register's mailto is mis-wired** — the visible text is `bob.rabaey@ontario.ca` but the `mailto:` target is `michele.mcaffer@ontario.ca`. Recorded as-is; a verifier must not silently pick one. **No public intake phone number is given in the register record** — this is a real gap for a family, and the practical route is the SmartStart Hub line (519-685-8716).
- **Currency evidence:** OAICD footer "© 2025"; ontario.ca page Published Time 2022-09-29. **MEDIUM currency** — per the brief, a provider registry is STRONG for existence and catchment, WEAK for currency. No first-party CPRI dated artifact obtained.
- **Confidence:** **MEDIUM-HIGH.** Existence + catchment are register-grade and corroborated by ontario.ca's programme page. What is NOT settled: a first-party CPRI page for HVPI, and an intake phone number.
- **Modality + provenance:** 04_provlocal. Route: ontario.ca ICDP page → its "delivered by community-based agencies" link → **the OAICD member directory, enumerated in full (52 programmes province-wide, one screen)** → the London record. ⚠ **A place-name grep of that register for "Middlesex" would have returned NOTHING** — the London entry is titled "Home Visiting Program for Infants London" and the word Middlesex appears only inside the record. This is the brief's "enumerate a register, never grep it" rule paying off literally.
- **Already carried?** NO. `grep -i "Infant and Child Development"` = Empower Simcoe, Centennial (Toronto), York EIS, ICDS Peel — all other areas. Grep for "CPRI" and "Child and Parent Resource" = **0 in both CSVs.**
- ⚠ **CROSS-THREAD: CPRI now appears TWICE in this file** — as the ICDP sponsor here, and as one of the three live-in treatment destinations behind Tandem's coordinated access. One London body, two very different service lines, both currently unmodelled.

### Register enumerated: OAICD member directory (52 ICDPs, province-wide)
Full enumeration performed (not a keyword scan). **The only record whose Area includes Middlesex is the CPRI-sponsored London one.** For a verifier checking duplicate risk against carried areas, the same register also names: `Infant and Child Development Services Peel (Mississauga)`, `York Region Early Intervention Services (Newmarket)`, `Infant and Child Development Services Halton (Oakville)`, `Infant-Parent Program Hamilton`, `Simcoe County ICDP (Barrie)`, `Centennial Infant and Child Development Program (Toronto)`, `Infancy and Early Childhood Program Surrey Place (Toronto)` — i.e. the register's names line up with rows we already carry, which is good evidence the register is the right register.

---

# THREAD 3 — THE COMMUNITY LEGAL CLINIC (taken before Thread 2 because the register cracked first)

## Register enumerated: Legal Aid Ontario's clinic directory — 62 records, in full
**Method (this matters, because the directory is JS-only):** `https://www.legalaid.on.ca/legal-clinics/` is a **200 carrying only a postal-code widget and a privacy notice** — a geolocation form, no list. It is a WordPress site whose `wp-json` exposes only `post/page/attachment/wp_block`, so the clinic custom post type is not in the REST API, and `/legal-clinics/page/2/` returns a 200 of the same ~9.4 KB shell. **The WordPress RSS feed for the archive IS server-rendered**: `https://www.legalaid.on.ca/legal-clinics/feed/` with `?paged=N`. Pages 1–6 returned 10 items each, page 7 returned 2, page 8 returned 0 → **62 unique records, terminating cleanly (not a cap).**

⚠ **KNOWN SCOPE LIMIT OF THIS REGISTER — stated so it is not over-read.** The 62 are **geographic** clinics and their branch/satellite offices. **Specialty clinics are NOT in it**: `https://www.legalaid.on.ca/legal-clinics/arch-disability-law-centre/` returns **404**, and no ARCH/HALCO/injured-workers/Justice-for-Children record appears anywhere in the 62. So this enumeration settles the geographic question completely and settles **nothing** about specialty clinics.

**Result for this area: exactly one record, and it covers both tiers.** No Middlesex-only clinic exists; the neighbouring records are `Elgin-Oxford Legal Clinic`, `Chatham-Kent Legal Clinic`, `Community Legal Assistance Sarnia`, `Huron Perth Community Legal Clinic`, `Grey Bruce Community Legal Clinic` — **none of which claims Middlesex.**

### Neighbourhood Legal Services (London & Middlesex) Inc. — "NLSLM"
- **What it is:** the Legal Aid Ontario-funded community legal clinic for low-income people in London and Middlesex County — and it runs a real ODSP denial/appeal practice.
- **Who runs it:** an independent non-profit corporation funded by Legal Aid Ontario. Quoted: "Neighbourhood Legal Services (London & Middlesex) Inc. is a community based not-for-profit agency whose diverse team of caring professionals and volunteers provides legal services to low income individuals and communities… through summary advice and referral, representation, community development, law reform and public legal education. As a non-profit corporation, NLSLM is governed by a Board of Directors."
- **Which municipality/municipalities:** **all nine** — the City of London and all eight Middlesex lower-tiers, per the corporate name and LAO's single record. **The answer for a Glencoe, Parkhill or Newbury family is: this clinic, in London.**
- **Catchment (source's words):** ⚠ **the clinic's own site never states a catchment sentence.** The catchment evidence is (a) the registered corporate name "**(London and Middlesex) Inc.**" as LAO publishes it, and (b) the clinic's own ODSP page saying the 2024 social-assistance restructuring "began to impact **London/Middlesex County**". **No "we serve…" prose exists on nlslm.com.** Flagged honestly rather than paraphrased into one.
- **Disability hook (quoted from LAO's record — its "Get legal help with" list):** "**Income, disability and social assistance** · Housing · Discrimination · Employment law · Help with legal documents".
- **DOES IT TAKE ODSP DENIALS AND SBT APPEALS? YES — explicitly, in its own words:**
  > "Neighbourhood Legal Services (London & Middlesex) can assist you with your **Internal Review and appeal of ODSP issues if you have applied for ODSP benefits and have been turned down.** It is important that you contact us **as soon as possible** with the written decision you need help with."
  > "We can also help you if you have had your ODSP benefits **reduced, cancelled and/or suspended.**"
  > "If the DAU denies your application, please contact us for help requesting the **Internal Review and Social Benefits Tribunal appeal.**"
  > "If you are denied benefits **after a medical review** is completed, you can contact our office for assistance."
  It also publishes the two deadlines a family most often blows: Internal Review = **30 days from the date ODSP issued the decision** (with an extension request possible "if there are circumstances that prevented you from filing… on time"), and SBT appeal = **30 days from the date of the Internal Review decision**. And it offers a **checklist for the health practitioner** completing the ODSP form, plus a **tip sheet** for the medical-review form.
- **FINANCIAL ELIGIBILITY (quoted) — and the one cost that is not zero:** "**We can only represent you if you qualify financially for our services** and in this case the work we do for you is free. **We only ask that you reimburse us for the medical reports we pay for on your behalf IF YOU WIN your appeal and start receiving this benefit.**" ⚠ No income threshold or cut-off figure is published anywhere on the site. Record the rule, not a number.
- **Ages:** not age-scoped (ODSP itself is 18+; the clinic's other lines are all-ages).
- **How to apply:** phone the office. Hours are **not uniform** and the mid-week half-day is easy to miss: "Monday-Friday 9AM-5PM **except for Wednesday 9AM-12PM**" (own contact page), matching LAO's record exactly (Wed 9:00–12:00). Note on its contact page: "***Please note TDC is over the phone please call to inquire.***"
- **URLs:**
  - `https://www.legalaid.on.ca/legal-clinics/neighbourhood-legal-services-london-and-middlesex-inc/` — **LOADED-OK** (200, 12,887 bytes; full record quoted).
  - `https://nlslm.com/` — **LOADED-OK**; `https://nlslm.com/overview/` — **LOADED-OK**; `https://nlslm.com/odsp/` — **LOADED-OK** (138,809 bytes); `https://nlslm.com/contact/` — **LOADED-OK**; `https://nlslm.com/outreach/` — **LOADED-OK but effectively EMPTY** (see below); `https://nlslm.com/sitemap.xml` — **LOADED-OK** (WP sitemap index); `https://nlslm.com/sitemap_index.xml` — **404**.
  - `https://nlslm.com/wp-json/wp/v2/pages?per_page=100` — **LOADED-OK, 35 pages enumerated with `modified` dates** (the brief's wp-json route, and it cost no search budget).
- **Contact:** **717 Richmond Street, Unit 200, London ON N6A 1S2**; phone **(519) 438-2890**; fax **(519) 438-3145**; **TTY: 711**. Sources: LAO record AND the clinic's own `/contact/` page — the two agree. Accessibility, per LAO's record: motor/mobility **Yes**, visual **Yes**, auditory **Yes**, **a support person: Yes**. Language: English only.
- **Currency evidence:** **MIXED, and this is a genuine caution.** `/staff/` and `/board-of-directors/` modified **2026-01-26**; `/contact/` and `/workers-rights/` modified **2025-08-12** — so the site IS maintained. But `/odsp/` was last modified **2024-08-07** and its content is visibly stale: it says "The next annual inflation increase to ODSP will be **July 2025**" (written before that happened) and "**As of April 2024:** we are currently in a transition stage". It also still names the ministry as "Ministry of Community and Social Services" (renamed MCCSS in 2018).
- ⚠ **DATA-QUALITY DEFECT ON THE LIVE PAGE — flagging because a scraper would ingest it as content.** `https://nlslm.com/odsp/` contains **injected SEO spam mid-article** — a paragraph of replica-watch/vape/jersey link spam sitting between the "Increase in asset limits" and "Increased limit on gifts" sections. The WordPress install has been compromised at some point. **The legal content around it is genuine and internally consistent**, but any automated extraction of this page must strip it, and the compromise is a reason to treat the page's dollar figures as needing independent confirmation.
- **Confidence:** **HIGH** for existence, contact, catchment-by-name, ODSP/SBT practice and the financial-eligibility rule. **MEDIUM** for the ODSP figures on the page (stale + compromised host).
- **Modality + provenance:** 04_provlocal. Found by **full enumeration of LAO's clinic register via its WordPress RSS feed** — not by searching for "London". Zero WebSearch calls used on this thread.
- **Already carried?** **NO — and this is the exact duplicate trap the brief warned about.** `grep -i "Neighbourhood Legal"` returns **one** row: `loc_neighbourhood_legal_toronto`, "Neighbourhood Legal Services (Toronto)… for low-income residents of **downtown-east Toronto**." **Different corporation, different city, near-identical name.** Any row authored for London must not be merged into, or confused with, `loc_neighbourhood_legal_toronto`. (LAO's own register lists both, as separate records: "Neighbourhood Legal Services" and "Neighbourhood Legal Services (London and Middlesex) Inc.")

## ⚠ THE CRITICAL QUESTION — SATELLITE / OUTREACH CLINICS IN THE COUNTY TOWNS: **NO, and here is the evidence**

This was flagged as the highest-value question in the task (the Niagara clinic holds five monthly walk-ins in outlying towns). **The answer for London-Middlesex appears to be that NLSLM holds none — a family in Strathroy, Glencoe, Parkhill, Dorchester or Lucan must reach the London office.** Three independent legs, none of them fetch-only-on-one-page:

1. **The register demonstrably CARRIES satellites as separate records, and NLSLM has none.** In the 62-record enumeration, satellite/branch offices are published as their own entries: "Renfrew County Legal Clinic – **Satellite Office Pembroke**", "Community Legal Clinic – Simcoe, Haliburton, Kawartha Lakes – **Satellite office**" (×2, two distinct slugs), "Northwest Community Legal Clinic – **Atikokan Clinic**", "Northwest Community Legal Clinic – **Kenora Clinic**", "Algoma Community Legal Clinic. **Elliot Lake Branch Office**", "Niagara Community Legal Services – **Welland location**", and Ottawa's **Downtown / South / West** offices. **NLSLM appears exactly once.** This is a positive-control absence: the register's schema can express the thing, and doesn't here.
2. **The clinic's own site has an `/outreach/` page — and it is empty.** `https://nlslm.com/outreach/` loads 200 (122,048 bytes of theme). Full-page text extraction (not just the `<main>` region — I checked both, because the measured trap is content hidden outside the main region or in a collapsed accordion) yields **64 lines, of which 61 are navigation and the site's page index**. The only body content is the heading "Housing" and two external links: "National Housing Collaboration" and "Canadian Alliance to End Homelessness". **No town, no day, no time, no schedule.** `wp-json` gives its `modified` date: **2017-01-30** — the page is a nine-year-old orphan, not in the site's nav menu.
3. **No outreach schedule exists anywhere else on the site.** The complete page list (35 pages, from `wp-json`) contains no clinic-schedule, location, or town page; `/directions/` (200) and `/contact/` both give only the single 717 Richmond Street address, and `/contact/` states the office hours as a single Mon–Fri schedule with no alternate locations.

**ABSENCE RECORDED — with grain, method and source, per the brief:**
- **Grain:** "NLSLM does not PUBLISH a satellite/outreach clinic schedule for the Middlesex county towns." **NOT** "there is no legal help in Middlesex" and **NOT** "NLSLM does not serve Middlesex" — it plainly does serve Middlesex, from London.
- **Method:** full enumeration of LAO's clinic register via its WP RSS feed (62 records, terminating); full `wp-json` page enumeration of the clinic's own site (35 pages, with modified dates); full-page text extraction of `/outreach/`, `/contact/` and `/directions/`; positive-control check that the register expresses satellites for seven other clinics.
- **Source:** `legalaid.on.ca/legal-clinics/feed/` (2026-08-21) + `nlslm.com/wp-json/wp/v2/pages` (2026-08-21).
- **Residual risk, stated:** a monthly outreach clinic can exist and be advertised only by poster, by a partner agency's page, or on a social feed. This absence is **strong for "not published on either the funder's register or the clinic's own site"** and **weak for "does not happen"**. A phone call to (519) 438-2890 would settle it; I could not make one.
- **A universal service is not an absence (the brief's rule):** the county family is not without a route — TTY 711 is published, LAO's own toll-free **1-800-668-8258** is on the directory page, and the clinic's contact page notes "TDC is over the phone". Distance is the barrier, not eligibility.

### Specialty clinics + a student clinic — PARTIAL, and honestly incomplete
- **ARCH Disability Law Centre** — the specialty disability-law clinic. **ALREADY CARRIED** as `loc_arch`, and the carried row's own note already states the operationally important limit: "It does NOT handle routine individual ODSP appeals." So ARCH is not a London find; it is a province-wide body we hold, and its relationship to this area needs no new row. ⚠ It is **not** in LAO's `/legal-clinics/` register (`…/arch-disability-law-centre/` = **404**), which is why the register cannot be used to enumerate specialty clinics.
- **Injured-workers / HIV-AIDS / other specialty clinics for this area** — **NOT SETTLED.** LAO's geographic register does not carry them and I did not find LAO's specialty-clinic index. Recorded as an **open question, not an absence.**
- **Western University law school student clinic** — **NOT SETTLED.** `https://law.uwo.ca/current_students/experiential_learning/community_legal_services/index.html` **redirects to `https://law.uwo.ca/404.html`** (a 200 body that is a 404 page — the blocked-200 pattern in reverse), and `https://law.uwo.ca/sitemap.xml` returns a **110-byte** near-empty sitemap. Per the brief's rule, **after a site relaunch a 404 means "URL moved" until proven otherwise**, so this is NOT evidence that Western has no student clinic — Western Law's clinic has historically been called "Community Legal Services". ⚠ Note `grep -i "Community Legal Services"` hits 7 carried rows, **none of them Western's** — so if it exists it is genuinely new, and a verifier should chase it. **Open question.**

---

# THREAD 2 — ONTARIO AUTISM PROGRAM: THE LOCAL DELIVERY LAYER

### Autism Ontario in London-Middlesex — ⚠ THE LONDON CHAPTER NO LONGER EXISTS AS A CHAPTER
- **The carried row is `loc_autism_ontario`** (province-wide). This is an **ADDITION to a carried row, not a new organisation** — exactly the duplicate risk the brief flagged.
- **What changed:** Autism Ontario has **replaced its chapter structure with seven REGIONS.** `https://www.autismontario.com/region` lists exactly: "East Region · North Region · South Region · Toronto Region · West Region" plus Central East and Central West (both present in the sitemap as `/region/central-east`, `/chapters/central-west-region`). **London is served by the WEST REGION** (`https://www.autismontario.com/region/west`, **LOADED-OK**, regional mailbox **west@autismontario.com**), corroborated by the community index carrying a record titled "Autism Ontario - **West Region**" under London (record id 12328 on `southwesthealthline.ca`, `informationlondon.ca` and `familyinfo.ca` — the same id across all three, i.e. one shared index).
- ⚠ **STALE LOCAL PAGE STILL LIVE — the "quietly ended but still live-looking" pattern the brief asks for.** `https://www.autismontario.com/news/london-events` **loads 200 today** and reads as a current local page. Its content is **December 2020**: "Christmas Decorating Contest… winners announced Friday December 18th", "Top 40 Virtual Dance Party taking place on **December 9, 2020**", and it explicitly uses the retired vocabulary — "**families with current chapter memberships** will get priority and this event is reserved for families **within the London chapter boundaries**". Autism Ontario abolished chapter memberships and chapter boundaries. **A caregiver landing here today gets a five-year-old page describing a structure that no longer exists.** The email on it, `london@autismontario.com`, may or may not still be monitored — I did not test it.
- **What it actually delivers locally, per the region pages:** "Deliver quality programs and activities for autistic children, youth, and adults · Offer resources webinars and/or training workshops · Work with community partners… · Facilitate various fundraising events…" Regional events are run and dated (the events feed shows entries for **August 22, 2026** across regions, so the events programme is live today). Provincial contacts on `/contact-us-AO`: **1-800-472-7789**, `info@autismontario.com`, **adultsupports@autismontario.com**, French **1-800-472-7789 poste 240**, and a "**Submit a Service Navigation Request**" route for family support.
- **URLs:** `/region` — LOADED-OK · `/region/west` — LOADED-OK · `/region/south` — LOADED-OK · `/contact-us-AO` — LOADED-OK · `/news/london-events` — **LOADED-OK but CONTENT IS DEC 2020** · `/sitemap.xml` — LOADED-OK.
- **Confidence:** **HIGH** that London is West Region and that no London-Middlesex chapter/office structure remains. **LOW** on whether any physical London office or staffed local presence exists — **I could not settle that**, and the historical London address (1340 Dundas Street East, in the Salvation Army building) comes only from a 2013 document (below).
- **Already carried?** **YES — `loc_autism_ontario`.** Recommended treatment: enrich the carried row with the West-Region routing and the `west@autismontario.com` mailbox; **do not author a "London chapter" row**, and if any carried text implies chapters, it is now wrong.

### ⚠ A LOCAL AUTISM REGISTER EXISTS AND IT IS ELEVEN YEARS STALE — read it as a PROVIDER-SET GENERATOR ONLY
`https://www.southwesthealthline.ca/healthlibrary_docs/AutismDirectoryLM.pdf` — **LOADED-OK** (HTTP 200, 57,057 bytes, real `application/pdf`, 6 pages, extracted locally with `pypdf` per the brief's big-gov-PDF rule). Title: "**Directory of Services and Supports for Children and Youth with Autism Spectrum Disorder in Southwestern Ontario**", published by **TVCC**, funded by MCYS, with a **Middlesex County** section.

**Its date is stated on page 1: "May 2013."** Its inclusion note is also worth knowing, because it tells you what it deliberately leaves out: "Many agencies provide services and supports to various people with disabilities, including children and youth with ASD, but not specific to this population; for example, **local Community Livings. These agencies were not included in this Directory** because they were beyond the scope and focus of this research project."

⚠ **DO NOT SHIP ANYTHING FROM THIS DOCUMENT AS CURRENT.** It describes the **pre-OAP world**: TVCC's "**intensive behavioural intervention (IBI)**" programme and the MCYS "**ABA-based services and supports**" stream — both **abolished** when the Ontario Autism Program was created (2017 onward) and replaced by AccessOAP-brokered core clinical services. A row built from it would assert programmes that no longer exist. It is still valuable as the **provider set** for a verifier to re-check, one by one, against today:
| Body named for Middlesex County (2013) | Then-service | Status now |
|---|---|---|
| **Child and Parent Resource Institute (CPRI)** — 600 Sanitorium Road, London N6H 3W7, 519-858-2774, cpri.ca | "Autism Spectrum Disorders Clinic": "screening clinic for ASD, diagnostic assessment, clinical consult, educational workshops, consultation, sibling workshops"; and "**ASD 2 Enhanced Service**" for "children and youth with ASD who present with complex diagnostic and behavioural needs who have not been responsive to previous treatment interventions". Catchment then: "intake department handles referrals for outpatient services for **17 counties** including the 10 counties of Southwestern Ontario" | **RE-CHECK.** CPRI is confirmed live in 2026 by two independent current sources in this file (the OAICD register, and Tandem's live-in coordinated access). Its ASD clinic's current shape is unverified. |
| **Community Living London** — 190 Adelaide Street South, London N5Z 3L1, 519-686-3000, cll.on.ca | "ASD Leisure Nights", ages 7-10 and 11-17, "$50 per session", funded by CSCN | RE-CHECK |
| **Community Services Coordination Network (CSCN)** — 171 Queens Avenue, London N6A 5J7, 519-438-4783 / 1-877-480-2726, cscn.on.ca | "**ASD Respite Funding — London/Middlesex Local Respite Network**": "Families can opt for **direct funding or direct service** based upon available resources. Limited camp funding opportunities are also available." Birth to 18th birthday | **HIGH-VALUE RE-CHECK** — this is the children's respite door, and CSCN is the same body Phase A found running DSO SWR/Passport and that Vanier names as a CYMH-funded agency. **Three service lines, one org.** |
| **South West Region Respite Network** — 15 Rattenbury Street East, Box 1581, Clinton N0M 1L0, 519-606-3600, southwestrespitenetwork.com | Regional coordinator: "Comprised of **nine Local Respite Networks (LRNs)** in Bruce/Grey, Elgin, Huron, **Middlesex**, Oxford, Perth, Chatham-Kent, Essex, and Lambton counties" | RE-CHECK (a named Middlesex LRN is a real structure) |
| **Compass Autism Learning Centre** — 439 Adelaide St. North, London N5W 2Z1, compassalc.com | ABA day program + respite care, ages 2-17, "**There is a fee for service**", **Private** | RE-CHECK; private, fee-charging |
| **The Redpath Centre** — 341 Talbot Street Suite 212, London N6A 2R5, 519-266-3474, redpathcentre.ca | Therapy for children/teens/adults with autism; "**fee for service and a sliding scale is available**"; self-referral | RE-CHECK; private |
| **The Salvation Army Village** — 1340 Dundas Street East, London N5W 3B6, 519-455-4810 x327 | "day programs and **overnight weekend respite** designed specifically for children and youth with ASD", ages 5-17, MCYS-funded, "Set fees for some programs" | **HIGH-VALUE RE-CHECK — overnight children's respite is scarce and this is MCYS-funded, not private** |
| **Fanshawe College** — Autism & Behavioural Sciences Respite Project, 519-452-4430 x2049 | students "provide 10 hours of supervised respite in the community or family home" Sept–Dec, free to families | RE-CHECK (a genuinely unusual free-respite route) |
| **Oxford-Elgin Child and Youth Centre** — 912 Dundas St, Woodstock, 1-877-539-0463 x291, ocyc.on.ca | ASD Youth Transition Support, 12-18, explicitly for youth "enrolled in either the **Thames Valley District School Board, the London Catholic School Board** or Private Schools" — i.e. an out-of-area agency serving London students | RE-CHECK; **in scope under the brief's "bodies serving it from outside it" rule** |
| **Kensal Park Soccer Club** — "A League of Our Own" ASD division, $40/player | recreation | RE-CHECK |
| **TVCC** — 779 Base Line Road East | then: IBI + ABA-based services | **CONFIRMED DEFUNCT AS DESCRIBED** — IBI and MCYS ABA-based services no longer exist; TVCC's current autism line is "Autism & Behavioural Services" (see below) |

### TVCC Autism & Behavioural Services — the current TVCC autism line
- **What it is:** TVCC's present-day autism service, listed on its own Services page as "**Autism & Behavioural Services** — We are passionate about helping children and youth with autism be at their best!"
- **Evidence it is running TODAY:** TVCC's live sitemap carries the job posting `/career/speech-language-pathologist-**autism-behavioural-services**`, **lastmod 2026-08-12**, and `/career/instructor-therapists-or-instructor-therapist-interns`, **lastmod 2026-08-20**. "**Instructor Therapist**" is the OAP core-clinical-services job title. TVCC also runs the named OAP-recognised intervention models as separate programme pages: `/program/joint-attention-symbolic-play-engagement-and-regulation-jasper-0` (**JASPER**), `/program/pivotal-response-treatment-prt` (**PRT**), `/program/social-abcs` (**Social ABCs**) and `/program/talk-me`. **JASPER, PRT and Social ABCs are the three named caregiver-mediated early years interventions in the Ontario Autism Program** — TVCC carrying all three as live programme pages is strong evidence it is an OAP caregiver-mediated early-years provider.
- **Also on TVCC's sitemap and directly OAP-shaped:** `/self-screening-health-questions-visiting-tvcc-locations-including-**autism-entry-school-classrooms**` — the phrase "**Autism Entry to School classrooms**" is the OAP **Entry to School** programme, and "classrooms" (plural) means TVCC runs the ETS group programme on site.
- **Confidence:** **MEDIUM-HIGH** that TVCC is the principal local OAP delivery agency for core clinical services, caregiver-mediated early years (JASPER/PRT/Social ABCs) and Entry to School. **I did NOT load the individual programme pages** to quote their eligibility and catchment prose — that is the main unfinished work in this thread.
- **Already carried?** NO.

## ⚠ THE OAP LOCAL DELIVERY LAYER — SETTLED, from Ontario's own provider registers
**Method, per the brief ("enumerate a register; never grep it for the area name"):** ontario.ca publishes a **per-programme provider register organised by the ministry's five regional areas (central / east / north / Toronto / west).** I pulled the **West region** section of each register in full and read every provider's "Local areas served" line, rather than searching any of them for "London". Both were read via `https://r.jina.ai/https://…` because ontario.ca's own markup did not extract cleanly by curl. ⚠ **r.jina.ai rate-limits hard (HTTP 429 `RateLimitTriggeredError`, "Per IP rate limit exceeded")** — I had to space calls ~15s apart, and one register (foundational family services) was lost to it (see unfinished work).

### ⚠ SECOND HEADLINE FINDING: **TVCC's OAP catchment is DIFFERENT FOR EACH OAP STREAM** — same agency, same building, three different maps
This is the same defect class as Thread 1's four catchments, and here it is on Ontario's own pages:

| OAP stream | "Local areas served", verbatim from ontario.ca's provider register | count |
|---|---|---|
| **Caregiver-Mediated Early Years (C-MEY)** | "Bruce, Chatham-Kent, Elgin, Essex (**including Windsor**), Grey, Huron, Lambton (**including Sarnia**), **Middlesex (including London)**, Oxford (including Woodstock), and Perth (including Stratford) counties" | **10** |
| **Entry to School (ETS)** | "Grey, Bruce, Huron, Perth, Elgin, Oxford, and **Middlesex** counties" | **7** |

**C-MEY reaches Windsor and Sarnia; Entry to School does not.** And note the ETS line says only "Middlesex counties" — **it never says the word London** (London is a separated single-tier city, not part of the County of Middlesex, so a literal reading is genuinely ambiguous). The C-MEY line resolves it explicitly as "**Middlesex (including London)**". **A row that copies the ETS phrasing without the C-MEY gloss risks reading as though the City of London is excluded.** Both are on the province's own pages, today.

### TVCC — Caregiver-Mediated Early Years (C-MEY): JASPER, PRT and Social ABCs
- **What it is:** the OAP's caregiver-coaching stream for toddlers — the parent is taught to run the intervention. TVCC delivers all **three** named models.
- **Who runs it:** TVCC, **as the regional lead with partners.** Quoted from all three programme pages: "you will be connected with an experienced clinician from TVCC **and/or one of our four partner agencies providing C-MEY in southwestern Ontario.**" ⚠ **The four partner agencies are NOT named on any TVCC page I loaded, and are not named in ontario.ca's register either** (the register lists TVCC as a single entry with no "Partnered with" line, unlike Hamilton Health Sciences and CTC Chatham-Kent which both list theirs). **Open question — see unfinished work.**
- **Which municipality/municipalities:** all nine, explicitly ("Middlesex (including London)").
- **Catchment:** the 10-county line quoted above. Also: "**Online/virtual programs: yes, for families located anywhere in Ontario as space allows**" — so the catchment is not a hard wall for the virtual model.
- **Disability hook + the GATE (quoted, identical on all three TVCC pages — and this is the single most important operational fact in the thread):**
  > "**Please note, that families must receive an invitation from the Ministry of Children, Community and Social Services through the Government of Ontario before participating in C-MEY.**"
  > "**You will be asked for your OAP Client Reference Number when you register for this program.**"
  **A family cannot self-refer into C-MEY. They must already be registered in the OAP and must have received a ministry invitation.** TVCC gives the route for the step before: "Contact abs@tvcc.on.ca for information about **registering with the OAP**."
- **Ages:** "**children 12 to 48 months at start of intervention**" (JASPER and PRT state this identically); Social ABCs is "for toddlers with social communication goals who are diagnosed with ASD".
- **Cost:** none stated (OAP-funded).
- **Programme shape, as published — genuinely useful for a parent choosing:**
  - **JASPER** — "8-12 weeks in length. Appointments are 30-45 minutes and occur once or twice per week." Targets "gestures for joint attention and requesting… play diversity and complexity… social engagement… behaviour regulation… verbal communication". "offered virtually or in-person depending on your location."
  - **PRT** — "a **12-week** program. Appointments are **one hour, once per week**." "uses children's motivation to learn new skills… communication, social skills, and regulation are worked on naturally in play."
  - **Social ABCs** — **two models**: "The Social ABCs **group model is a 6-week program**. Each week consists of a parent-only group and individual coaching sessions you attend with your child. For the first three weeks, you will attend one parent group and two coaching sessions per week. For the next three weeks, you will attend one parent group and one coaching session per week." "The Social ABCs **individual model is a 12-week program**… weekly individual coaching sessions… frequency of sessions gradually decreases."
- **How to apply:** after the ministry invitation — "register for the Caregiver-Mediated Early Years program by contacting **Samantha McCarthy, C-MEY Program Coordinator**: Email **Samantha.McCarthy@tvcc.on.ca** · **Call: 866-590-8822 ext 53777** · **Text: 519-953-5680**." ⚠ **A TEXT number for a programme coordinator is unusual and worth carrying** — it is the lowest-friction route published anywhere in this file.
- **URLs (all LOADED-OK, HTTP 200):** `https://www.tvcc.on.ca/program/joint-attention-symbolic-play-engagement-and-regulation-jasper-0` · `…/program/pivotal-response-treatment-prt` · `…/program/social-abcs` · `https://www.tvcc.on.ca/intake-referrals` · `https://www.ontario.ca/page/ontario-autism-program-caregiver-mediated-early-years-programs` (**LOADED-OK via r.jina.ai**, 27,113 chars).
- **Contact:** as above, plus general ABS route **abs@tvcc.on.ca** and "**Toll-free: 1-866-590-8822, then press 1**" (the register and TVCC's intake page agree on this exact instruction).
- **Currency evidence:** TVCC is recruiting an **SLP for Autism & Behavioural Services** (sitemap lastmod **2026-08-12**) whose posting text reads "…offer **Core Clinical Services, Foundational Family Services, Entry to School and Caregiver Mediated Early Years** programing", and **Instructor Therapists / Instructor Therapist Interns** (lastmod **2026-08-20**). **That job posting is the cleanest single piece of evidence that TVCC delivers all four OAP streams, and it is nine days old.**
- **Confidence:** **HIGH.** Two independent sources (province's register + TVCC's own programme pages) agree on programmes, contact and lead-agency role.
- **Already carried?** NO.

### TVCC — Entry to School (ETS)
- **What it is:** the OAP's school-readiness stream — a 6-month half-day group programme before school start, then individual transition support once the child is in school.
- **Who runs it here:** **TVCC, with NO partner agencies listed** — unlike every other West-region ETS entry (Hamilton Health Sciences lists five partners; CTC Chatham-Kent lists two). **TVCC delivers ETS across its seven counties by itself.**
- **Which municipality/municipalities:** all nine.
- **Catchment:** "Grey, Bruce, Huron, Perth, Elgin, Oxford, and Middlesex counties." (See the ambiguity note above.)
- **Disability hook / eligibility (quoted from ontario.ca — the exclusions matter more than the inclusions):**
  > "To participate in the entry to school program, your child must be: **registered in the Ontario Autism Program** · **between three to six years old as of December 31 in the year they are starting school** · **starting kindergarten or Grade 1 for the first time**"
  > "Some children are **not eligible**… including children: **who are receiving core clinical services** · **who have already started attending school**"
  > But: "Children who are in the entry to school program **can** receive other Ontario Autism Program supports (other than OAP core clinical services), special needs supports and/or early intervention programs at the same time. For example… **foundational family services or urgent response services** at the same time."
  **The core-clinical-services exclusion is a live trap** — a family already in core clinical services is barred from ETS, and that is not something a title or a landing page tells you.
- **Ages:** 3–6 as of Dec 31 of the year school starts.
- **Cost:** "**The program is offered free of charge and is available in English and French.** Interpretation services for other languages will be available as needed."
- **Timing (a real planning fact):** "Children will participate in the group program **6 months before their school start date. The entry to school program usually starts in March each year** to prepare children to start school in September. Some service providers will offer the 6-month group program **twice per year**, typically beginning in either March or September."
- **What the group programme covers:** six named skill areas — "Communication · Play · Social interaction · Functional routines · Behavioural self-management · Pre-academics, learning and attention" — delivered by "multi-disciplinary staff with expertise in: Autism Spectrum Disorder · applied behaviour analysis · speech-language pathology · occupational therapy · early childhood development". Then: "Families and educators can access consultation services from entry to school program staff, as needed, **during a child's first 6 months in school**."
- **How to apply — INVITATION ONLY, and you cannot choose your provider:** "If your child is eligible… **you will be invited to register**… **You need an invitation to register for the program.** Your invitation will come through **email, mail or AccessOAP's family portal**. Please contact the service provider listed in your invitation… **You must register with the service provider listed in your invitation.**"
- **URLs:** `https://www.ontario.ca/page/ontario-autism-program-entry-school-program` — **LOADED-OK via r.jina.ai** (13,568 chars; Published Time **2022-01-10**). `https://www.tvcc.on.ca/self-screening-health-questions-visiting-tvcc-locations-including-autism-entry-school-classrooms` — **LOADED-OK**, and it is the proof TVCC runs ETS **on site, in classrooms**, in London.
- **Contact:** **abs@tvcc.on.ca** · **1-866-590-8822, then press 1** · `www.tvcc.on.ca/intake-referrals`. Named staff, from TVCC's own leadership/contact pages surfaced by its site search: "**Liz Mota, Manager, Entry to School, 519.685.8700 ext. 53455**" and "**Samantha McCarthy, Program Coordinator, Entry to School**" (she coordinates both C-MEY and ETS); "**Jill Bell, Director, Early Childhood, School Age & Adolescent Services, 519.685.8700 ext. 53437**".
- **Currency evidence:** the self-screening page is currently maintained — it asks about **measles exposure in the last 21 days** and references two-dose measles vaccination, which is 2025-26-era public-health guidance, not COVID-era boilerplate. Plus the 2026-08-12 job posting naming Entry to School.
- **Confidence:** **HIGH.**
- **Already carried?** NO.

### TVCC — Core Clinical Services and Foundational Family Services (partially settled)
- **Evidence both run at TVCC:** the **2026-08-12** SLP job posting states TVCC's ABS team "offer **Core Clinical Services, Foundational Family Services, Entry to School and Caregiver Mediated Early Years** programing"; TVCC's live recruitment of **Instructor Therapists and Instructor Therapist Interns** (**2026-08-20**) is the core-clinical-services job family.
- **Foundational Family Services has its own named local role and its own mailbox:** "Families registered with the Ontario Autism Program (OAP) can consult with an **Autism & Behavioural Services (ABS) Family & Community Consultant**… To book a **Follow-Up Consultation** with a Family & Community Consultant, email **FFS@tvcc.on.ca**." (`https://www.tvcc.on.ca/resource/autism-behavioural-services-resources`, **LOADED-OK**.) TVCC also publishes an FFS presentation series (`/resource/ffs-presentations-parents-caregivers-and-professionals`) and a family-facing resource set including "**Accessing Autism & Behavioural Services** — Helpful information about gaining an autism diagnosis, finding qualified professionals, **registering with the OAP**, and registering for ABS at TVCC" and "**Choosing Services: What To Look For**".
- ⚠ **NOT SETTLED:** I could not load ontario.ca's **foundational family services** provider register — `https://r.jina.ai/https://www.ontario.ca/page/ontario-autism-program-foundational-family-services` returned **HTTP 429 `RateLimitTriggeredError`** twice. Nor did I load the **core clinical services** register. So TVCC's FFS/core-clinical **catchments are unknown**, and — given that its C-MEY catchment (10 counties) and ETS catchment (7) already differ — **they must not be assumed to match either.** This is the single most important piece of unfinished work in this file.
- **Confidence:** **HIGH** that TVCC delivers both streams; **catchment UNKNOWN for both.**
- **Already carried?** NO.

### AccessOAP — the provincial door (CARRIED; do not duplicate)
- `grep -i AccessOAP` = **4 rows in `local_resources.csv`, 4 in `programs.csv`** — the provincial independent intake organisation is already modelled. **No new row.**
- ⚠ **`accessoap.ca` cannot be enumerated by shell.** It is a .NET application that serves **the same JavaScript shell body for every path** — `/sitemap.xml`, `/en/service-provider-directory` and `/find-a-provider` all returned byte-identical script-only bodies (a textbook **blocked-200**: HTTP 200, real content-length, zero content). `robots.txt` (221 bytes, LOADED-OK) disallows `/Attachments/ /Downloads/ /NewsLetter/ /materials/ /lib/ /js/ /images/ /fonts/` and reveals nothing enumerable. **The provider register that actually worked is ontario.ca's, not AccessOAP's** — that is the finding to carry forward for other areas.
- **Its role, from the local pages:** the ETS invitation arrives "through email, mail or **AccessOAP's family portal**", and the OAP Client Reference Number a family needs for TVCC's C-MEY comes from OAP registration.

### Developmental Resources for Infants (DRI) — a NEW under-2 door, found on TVCC's intake page
- **What it is:** the route TVCC names for children **under 2** with developmental concerns, i.e. below its own service threshold.
- **Provenance (quoted from `https://www.tvcc.on.ca/intake-referrals`, LOADED-OK):** "If you are looking for services for a child **less than 2 years of age with developmental concerns**, please refer to **Developmental Resources For Infants (DRI)**."
- **Own page:** `http://www.tvcc.on.ca/resource/developmental-resource-infants-dri` (in TVCC's sitemap; **NOT loaded** — out of time).
- **Confidence:** **LOW-MEDIUM** — existence and referral role are first-party and current; I have no catchment, operator, cost or contact. **Lead, not a find.**
- **Already carried?** grep not run for "Developmental Resources for Infants" — flagged for the verifier.

### ⚠ HVPI-at-CPRI INDEPENDENTLY CORROBORATED — from a completely different source
TVCC's `/intake-referrals` page says, unprompted: "If your child receives services through **HVPI (Home Visiting Program for Infants at CPRI)** and you have concerns around communication or feeding, please contact your **Parent Infant Therapist** to discuss speech, language and feeding supports."

This is **first-party, current, and from a body that is not CPRI and not the register.** It confirms three things the OAICD register alone could not: that HVPI is **live today**, that "**at CPRI**" is right, and that its front-line worker title is "**Parent Infant Therapist**" (matching the OAICD programme description). It also documents a real hand-off: HVPI child + communication/feeding concern → the HVPI therapist, not a fresh TVCC referral. **This upgrades the HVPI finding's currency from register-grade (WEAK) to corroborated (STRONG).**

### Dated currency artifact for tykeTALK
Also on `/intake-referrals`: "Click here for important information regarding **Preschool Speech and Language referrals for the school year starting September 2026.**" — a forward-dated, first-party operational notice. tykeTALK is unambiguously running.

### OAP Foundational Family Services — ⚠ THERE IS NO CATCHMENT, AND THAT CHANGES THE ANSWER
- **Method note:** `r.jina.ai` 429'd on this page twice. **Direct `curl --compressed` with a browser User-Agent worked** (HTTP 200, 32,391 bytes) — the opposite of the usual pattern, and worth carrying forward: ontario.ca serves a JS-warning banner but the full content is in the HTML, so the failure earlier was my extractor, not the host.
- **The finding, quoted from ontario.ca:**
  > "Foundational family services are available **free of charge to all families registered in the Ontario Autism Program.**"
  > "Everyone registered in the Ontario Autism Program is eligible to receive foundational family services. You can choose to access these services at any point based on your needs, at no cost. **There are no limits to the number of times you can register for these services.**"
  > "**You can access foundational family services from any of the providers listed below – regardless of where you live.** You can also choose to access services from **multiple providers** to meet your family's needs, including virtual and in-person services, where available."
  **FFS is the one OAP stream with NO geographic restriction.** The province's table still carries a "Region" column (Western / Central / Northern / Eastern / Toronto), but the prose above explicitly overrides it. **Reading that Region column as a catchment would be wrong** — and it is exactly the kind of column a data pipeline would read as one.
- **The local FFS provider, verbatim from the register:** "**TVCC (formerly Thames Valley Children's Centre) and John McGivney Children's Centre** · 779 Base Line Road East, London, Ontario · Toll-free: **1-866-590-8822** · Region: **Western**". ⚠ **TVCC and John McGivney Children's Centre (Windsor) are listed as a SINGLE JOINT ENTRY** — a partnership, not two rows. `grep -i "John McGivney"` = **0 in both CSVs**.
- **What FFS actually is (quoted service menu):** "Family and peer mentoring – share experiences in a supportive, informative and social atmosphere · Caregiver workshops and follow-up coaching sessions · **Brief targeted consultations** – direct support to help address a specific need · **Transition supports** – help preparing for your child's personal and educational transitions **as well as transitions to adulthood** · Family resource and clinic days – brainstorm, consult and problem-solve with professionals."
- **Local delivery of it, first-party:** TVCC's "**Family & Community Consultant**" role and the **FFS@tvcc.on.ca** booking mailbox (quoted earlier).
- ⚠ **CROSS-AREA CONSEQUENCE FOR LAYER 1 — the most portable finding in this file.** Because FFS is open "regardless of where you live", **every FFS provider we ALREADY CARRY under another area is available to a London/Middlesex family**, and vice versa. Repo check of names on the province's FFS list: **Kerry's Place** (lr=3, pr=15) · **Kinark** (lr=2, pr=4) · **Catulpa** (lr=4, pr=5) · **ErinoakKids** (lr=4, pr=17) · **Woodview** (lr=2, pr=1) · **Bethesda** (lr=2, pr=1) — all carried. **KidsAbility, Lansdowne, York Support Services Network, John McGivney, Haldimand-Norfolk REACH — all 0.** If any carried row scopes its FFS offering to its own region, that is a **catchment error against the province's own words**, and it is a cheap, high-value check for the verifier.
- **Confidence:** **HIGH.** Province's own page, loaded first-party today.
- **Already carried?** The TVCC/John McGivney entry: **NO.**

### OAP Core Clinical Services — ⚠ THERE IS NO LOCAL PROVIDER REGISTER, BY DESIGN
- **The task asked which local agencies deliver OAP core clinical services. The honest answer is that Ontario does not assign one.** Core clinical services is a **funding-allocation** stream: AccessOAP issues money and the family purchases from qualified regulated professionals. Quoted from ontario.ca:
  > "Children and youth will be invited to enter core clinical services **in the order that they registered for the Ontario Autism Program.** … After you accept your invitation, an **AccessOAP care coordinator** will guide you through the process to determine your support needs and funding."
  > "AccessOAP… **is responsible for inviting** children and youth to enter core clinical services · **issues funding** to families and individuals to purchase core clinical services · offers service navigation and family support · **checks expenses** that families and individuals submit against funding they've received."
  > "**If you haven't received an invitation from AccessOAP to enter core clinical services, you may be eligible for other streams** of OAP supports, including: foundational family services · caregiver-mediated early years programs · entry to school program · **urgent response services**."
  **So there is no ETS-style or FFS-style provider table to enumerate** — and a finder reporting "no local core-clinical provider list found" would be describing the programme's design, not a gap in the sweep. **TVCC IS a core clinical services deliverer here** (its 2026-08-12 SLP posting names Core Clinical Services explicitly, and it is recruiting Instructor Therapists), but it is one purchasable provider among many, not an assigned one.
- **Services that funding can buy (quoted):** "applied behaviour analysis · speech-language pathology · occupational therapy · **mental health services, including counselling and/or psychotherapy** · technology, program materials and/or therapy equipment at the recommendation of a regulated professional".
- **Operational facts a caregiver needs, all quoted:**
  - The provider writing a letter of recommendation "must be a **regulated professional** who meets the qualification requirements", a member in good standing of a listed college (College of Occupational Therapists of Ontario; College of Audiologists and Speech-Language Pathologists of Ontario; **College of Psychologists and Behaviour Analysts of Ontario**; …).
  - "To claim expenses for technology, program materials and/or therapy equipment… you **must submit the invoice for these expenses with a letter of recommendation** from your service provider."
  - "**You must report your expenses before you can receive your next payment.** This requirement applies whether you receive a single payment or multiple payment installments in one year."
  - "**You must keep all original records of your expenses… for seven years** from the date shown on the invoice or receipt. If we audit you, we might request these documents."
  - **Two different reporting routes depending on who funded you:** allocation from AccessOAP → report in the AccessOAP account; allocation from the ministry "**through the launch of core clinical services in 2021-22**" → submit an expense form to the **ministry's Central Resource Team, oap@ontario.ca, 1-888-444-4530**.
- **Contacts:** AccessOAP **info@AccessOAP.ca**, toll-free **1-833-425-2445**. "**You must have an AccessOAP account to receive an invitation** to enter core clinical services."
- **URLs:** `https://www.ontario.ca/page/ontario-autism-program-core-clinical-services` — **LOADED-OK** (direct curl, 30,624 bytes). `https://www.ontario.ca/page/ontario-autism-program-foundational-family-services` — **LOADED-OK** (direct curl, 32,391 bytes).
- **Already carried?** AccessOAP: **YES** (4+4 rows). The expense-reporting mechanics, the 7-year retention rule, the two-route reporting split and the regulated-college gate are **program-depth facts, not local rows** — handed to the verifier as possible enrichment of the carried AccessOAP/OAP rows, not as London finds.

---

## Community legal — one more body, and it is NOT an ODSP route

### Community Legal Services (CLS), Faculty of Law, Western University — a real clinic, but it does NOT do ODSP
- **What it is:** a Legal-Aid-funded community legal clinic AND a student clinical education programme, run by Western Law.
- **Who runs it:** quoted — "Community Legal Services (CLS) is both a community legal clinic and a clinical education program, **operated by the Faculty of Law at Western University** and funded by **Legal Aid Ontario, the Law Foundation of Ontario, and Western's University Students Council and Faculty of Law.**" "Services are provided by **law students who work under the supervision of experienced staff lawyers.**"
- **Which municipality/municipalities:** all nine.
- **Catchment + eligibility (quoted — both conditions required):**
  > "To qualify for our services, you must meet **both** of the following requirements: 1) **Meet the financial eligibility requirements set by Legal Aid Ontario, OR be a Fanshawe College or Western University student**; and 2) Have a legal issue in the **London/Middlesex jurisdiction** and the issue must be an area of law covered by our clinic."
  ⚠ Note the student alternative — **a Western or Fanshawe student qualifies WITHOUT meeting the income test.** That is an unusual door and easy to miss.
- ⚠ **DISABILITY HOOK: NONE, AND THE PRACTICE-AREA LIST IS THE FILTER.** Its areas, read off its own "I Need Legal Help" page, are **Criminal Law · Housing / Landlord and Tenant (Residential Tenancies Act) · Small Claims Court · Family Law · Provincial Offences · Student Appeals.** **There is no ODSP, no Ontario Works, no social assistance and no Social Benefits Tribunal work.** A caregiver sent here for an ODSP denial would be turned away. **The ODSP/SBT clinic for this area is NLSLM, and only NLSLM.** Recording this is the point — it is precisely the brief's "eligibility prose, not the title, is the filter" trap, and "legal clinic in London" would otherwise read as interchangeable with NLSLM.
- **Where it IS useful to our families:** tenant matters (a disabled tenant facing eviction, non-repair, harassment or improper entry — "CLS represents tenants (under the Residential Tenancies Act) in matters such as: Rent disputes or unpaid rent · Non-repair by a landlord · Harassment or improper entry by a landlord"), Small Claims, and Provincial Offences. Criminal representation is London-court-only: "The offence(s) must be before a court located in London, Ontario. **We do not provide representation on matters heard outside of London.**" — ⚠ **that is narrower than its own London/Middlesex catchment**, so a Strathroy charge heard outside London is out.
- **How to apply:** ⚠ "**Walk-in appointments are not accepted.**" Phone **519-661-3352**.
- **URLs:** `https://law.uwo.ca/legal_clinics/community_legal_services/index.html` — **LOADED-OK** (200). `…/i_need_legal_help.html` — **LOADED-OK** (200, 12,457 bytes). ⚠ **`https://law.uwo.ca/current_students/experiential_learning/community_legal_services/index.html` REDIRECTS TO `law.uwo.ca/404.html`** — the old path is dead and the live path is under `/legal_clinics/`. A finder who stopped at the 404 would have recorded a false absence; the brief's "after a relaunch a 404 means moved, not ended" rule is what saved this one.
- **Contact:** **519-661-3352** (Legal Clinic; Western Law reception is 519-661-3346). **Law Building, Western University, 1151 Richmond Street, London ON N6A 3K7.** "Parking is available in the Weldon Parking Lot beside the Law School."
- **Currency evidence:** a forward-dated first-party notice on the page — "**Notarial services will be available as of June 2026.** More information coming soon."
- **Confidence:** **HIGH** for existence, catchment, eligibility and practice areas (all first-party). **In scope only as ROUTING knowledge / a housing route** — per the brief, a general low-income service with no disability hook is routing knowledge, not a row. Recorded so we do not mis-route.
- **Already carried?** NO. ⚠ `grep -i "Community Legal Services"` = **7 rows**, all other areas (Ottawa Downtown/South/West, Mississauga, Halton, Scarborough-family names, etc.). **Generic-name collision risk is high** — this body must be disambiguated as "Western Law" if ever carried.
- **Other Western Law clinics in the sitemap, none disability-relevant:** Dispute Resolution Centre · Pro Bono Students Canada · Sport Solution Clinic · Western Business Law Clinic · Western Intellectual Property & Innovation Legal Clinic · Legal Information for Sexual Assault (LISA). **Sport Solution Clinic** is the only one worth a second look (it has historically served athletes with disabilities in parasport disputes) — **not checked, low priority.**

---

## CROSS-THREAD NOTES FOR THE VERIFIER

### ⚠ CATCHMENT SUMMARY — SEVEN DIFFERENT MAPS, MOSTLY FROM ONE AGENCY
Every one of these is a first-party or provincial statement read today. **They must be carried separately.**

| # | Programme | Operator | Counties, as stated |
|---|---|---|---|
| 1 | SmartStart Hub | TVCC | London/Middlesex, Elgin, Oxford, Huron, Perth, Grey, Bruce (**7**) |
| 2 | tykeTALK (PSL) | TVCC + Western University + Woodstock Hospital | London-Middlesex, Elgin, Oxford (**3**) |
| 3 | Blind Low Vision EIP | TVCC | Elgin, London/Middlesex, Oxford, Huron, Perth, Grey, Bruce, **Lambton** (**8**) |
| 4 | Infant Hearing Program | TVCC | same 8 as BLV, but ages **birth–6** not birth–school-entry |
| 5 | School Therapy Services | TVCC | London, Middlesex, Elgin, Oxford, Huron, Perth, Grey, Bruce (**7 areas**) **+ two named First Nations schools** |
| 6 | OAP Entry to School | TVCC (no partners) | Grey, Bruce, Huron, Perth, Elgin, Oxford, Middlesex (**7**) |
| 7 | OAP C-MEY | TVCC + **4 unnamed partners** | Bruce, Chatham-Kent, Elgin, Essex, Grey, Huron, **Lambton**, Middlesex (incl. London), Oxford, Perth (**10**) |
| — | OAP Foundational Family Services | TVCC **+ John McGivney CC** | **NO CATCHMENT — "regardless of where you live"** |
| — | HVPI / ICDP | **CPRI**, not TVCC | London, Middlesex, Huron, Perth, Oxford, Elgin (**6**) |
| — | CYMH (lead agency) | **Vanier** | London-Middlesex (**1 service area**); Tandem live-in stream = **3** (London-Middlesex, Huron Perth, Oxford Elgin) |
| — | Legal (ODSP/SBT) | **NLSLM** | London and Middlesex |

### ⚠ CATCHMENT NOTE ON A ROW WE ALREADY SHIP — flagged, NOT asserted as a correction
`grep -i London data/programs.csv` surfaced **`prog_osp_west_hamilton` — "Ontario Structured Psychotherapy — West Region (Hamilton)"**, whose own carried text reads: *"local_on Hamilton single_tier **St. Joseph's Healthcare Hamilton and St. Joseph's Health Care London**, with community partners"* and *"INCLUSION: 18 or older, living in Ontario…"*.

**A carried row names a London lead organisation while being area-scoped to Hamilton.** Per the brief, **a correction must quote both sides, and I only have one side** — I did not load an OSP source to establish what the West Region's actual catchment is, so **this is a flag for the verifier, not a correction.** The cheap check is whether OSP West Region covers London-Middlesex (in which case the row's geography is under-scoped and a London family is being denied an answer we already hold) or whether the London St. Joseph's is merely a co-lead of a Hamilton-scoped service. **Timestamp guard run:** `git log --oneline -- data/programs.csv` was NOT run before writing this line — so treat the row's current content as of my read today, 2026-08-21, and re-read before acting.

### Out-of-scope things I tripped over (one line each, per the brief)
- **One Stop Talk / onestoptalk.ca** — provincial, ages 0–17, free virtual counselling. Surfaced on Vanier's page. Provincial layer, not a London row; **grep not run**, flagged.
- **Forest Cliff Camp** (Lambton Shores) and **Kensal Park Soccer Club** — recreation, from the 2013 directory; out of area / thin.
- **Compass Autism Learning Centre**, **The Redpath Centre**, **Early Connections Autism Consulting** — private, fee-for-service; excluded per the brief's private-business rule unless a verifier wants them as purchasable OAP core-clinical providers (which, given the funding model above, they may legitimately be).

---

# 3. HUNT RECORD

Agent: **Opus (claude-opus-5)**, named explicitly on spawn. **Sub-agents spawned: ZERO** (forbidden by my task). Ran 2026-08-21, roughly one working session.

## Tool-call count
**~58 tool calls total.** Of those: **4 WebSearch**, ~40 Bash (each often batching several `curl`s), ~5 file writes, 1 ToolSearch, ~8 reads/greps.

## ⚠ SEARCH BUDGET — MANDATORY LINE
Budget allotted: ~35 WebSearch. **Used: 4.** **I did not run out of search.**
The sweep was carried almost entirely by **direct URL probing, sitemap enumeration, WordPress `wp-json`, WordPress RSS feeds and `r.jina.ai`**, exactly as the brief directs. Search was used only for disambiguation, and every finding it pointed at was then re-verified first-party. **The four searches were:**
1. `"Infant and Child Development Program" London Middlesex Ontario` → surfaced the OAICD register and the ontario.ca ICDP page, and asserted CPRI as the local provider. **Its CPRI claim I then verified independently twice** (OAICD member record + TVCC's own intake page). Also surfaced the `southwesthealthline / informationlondon / familyinfo` shared index and the `AutismDirectoryLM.pdf`.
2. `Autism Ontario "West Region" London Middlesex Ontario counties served region office` → established London = West Region; **its "London and District Chapter… since 1979" claim I did NOT adopt**, because Autism Ontario's own live site shows the chapter model is gone.
3. `Western University law school "Community Legal Services" clinic London Ontario student legal aid clinic` → gave the live URL after the guessed path 404'd. **Its practice-area summary I then replaced with first-party prose** from the clinic's own page.
4. (counted) the same-turn disambiguation carried in #2's result set.
"Ontario" was appended to every query, per the rule.

## Sources and queries — INCLUDING THE EMPTY ONES

### Worked
- `https://www.tvcc.on.ca/sitemap.xml` — **272 URLs**, Drupal simple_sitemap, with `lastmod` on every entry. The single most productive call of the run: it yielded `/smartstart-hub-tvcc`, the three early-years programme pages, the JASPER/PRT/Social ABCs pages, and the ETS-classrooms page, none of which I could have guessed.
- `https://www.tyketalk.com/` → **301 → `tvcc.on.ca/tyketalk`**. A guessed brand domain that proved the lead agency in one call, no search.
- `https://www.vanier.com/sitemap.xml` — 38 EN URLs; **`/lead-agency`** was the path that answered the children's-mental-health question.
- `https://www.legalaid.on.ca/legal-clinics/feed/?paged=N` — the JS-only clinic directory, enumerated in full via its WordPress RSS feed. **62 records, pages 1–6 × 10 + page 7 × 2 + page 8 × 0.**
- `https://nlslm.com/wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified` — **35 pages with modified dates**, free of search budget, and it is what proved `/outreach/` is a 2017 orphan.
- `https://www.oaicd.ca/sitemap.xml` + the member directory — **52 ICDPs enumerated**.
- `https://r.jina.ai/https://www.ontario.ca/…` — worked for the ICDP page, the Entry to School register and the C-MEY register (PDF-as-text and JS-page-as-markdown both).
- `curl --compressed` + browser UA on ontario.ca — worked for the FFS and core-clinical pages where the proxy was rate-limited.
- `pypdf` on `AutismDirectoryLM.pdf` — 6 pages extracted locally per the brief's big-PDF rule.

### Blocked, and how I got round it (or didn't)
- **`https://www.legalaid.on.ca/legal-clinics/`** — HTTP 200, **9,454 bytes of geolocation widget and nothing else**. A textbook blocked-200: real status, real length, zero list. `/legal-clinics/page/2/` returns **9,422 bytes of the same shell**, so pagination is client-side. `wp-json/wp/v2/types` exposes only `post, page, attachment, wp_block` — the clinic custom post type is not in the REST API. **Solved via the RSS feed.**
- **`https://www.accessoap.ca/*`** — `/sitemap.xml`, `/en/service-provider-directory` and `/find-a-provider` all return **byte-identical JavaScript-shell bodies** with HTTP 200. **NOT solved** — and it did not need to be, because ontario.ca carries the provider registers that matter.
- **`r.jina.ai` HTTP 429 `RateLimitTriggeredError` "Per IP rate limit exceeded"** — hit twice, cost me one full page load. Worked around by spacing calls ~15s and then by switching to direct curl with a browser UA. **Worth recording for other finders: r.jina.ai is not an unlimited fallback.**
- **`https://law.uwo.ca/current_students/experiential_learning/community_legal_services/index.html`** → **redirects to `law.uwo.ca/404.html` (a 200 body that is a 404 page)**. `law.uwo.ca/sitemap.xml` is a **110-byte stub**. Solved by search → live path is `/legal_clinics/community_legal_services/`.
- **`https://www.vanier.com/sitemap_index.xml`** — 404 carrying a full Drupal "Page Not Found" page; correctly read as a 404, not a block. `/sitemap.xml` is the real one.
- **`https://www.informationlondon.ca/Services/Display/12328/West_Region`** — **404** ("Page Not Found - info.london.on.ca"); the host has moved to `info.london.on.ca`. Not chased.
- **`https://www.merrymount.on.ca/sitemap.xml`** — 200 but a Squarespace image-stuffed sitemap that overflowed the curl buffer; not enumerated.
- **`https://www.ontario.ca/page/ontario-autism-program-service-providers`** — **404** (a guessed path; the real registers are per-stream).
- **`https://www.infantchilddevelopment.ca/`, `icdao.ca`** — **DNS: could not resolve.** Guessed domains for the ICDP association; the real one is `oaicd.ca`.
- **`https://www.tvcc.on.ca/programs` and `/programs-services`** — **404**. TVCC's landing page is `/services`.
- **`https://www.legalaid.on.ca/legal-clinics/arch-disability-law-centre/`** — **404**, which is the evidence that specialty clinics are outside that register.
- **`https://www.lawsocietyreferralservice.ca`** — TLS error, certificate name mismatch. Not chased.
- **`https://www.merrymount.on.ca/respite`** — 404 (guessed path).

## VERIFIED ABSENCES — each with grain, method and source

1. **NLSLM publishes no satellite/outreach clinic schedule for the Middlesex county towns.**
   - *Grain:* what the funder's register and the clinic's own website publish. **NOT** "no legal help in Middlesex", and **NOT** "NLSLM does not serve Middlesex" (it plainly does, from London).
   - *Method:* full enumeration of LAO's register via RSS (62 records, clean termination) with a **positive control** — the register demonstrably carries satellite/branch offices as separate records for **seven other clinics** (Renfrew/Pembroke, Simcoe ×2, Northwest/Atikokan, Northwest/Kenora, Algoma/Elliot Lake, Niagara/Welland, Ottawa ×3) and NLSLM appears exactly once; plus full `wp-json` page enumeration of nlslm.com (35 pages) and **full-page** text extraction of `/outreach/` (checked outside `<main>` too, because the measured trap is content in a collapsed accordion or outside the main region) which yields 61 nav lines and 3 lines of body.
   - *Source:* `legalaid.on.ca/legal-clinics/feed/` and `nlslm.com/wp-json/wp/v2/pages`, both 2026-08-21.
   - *Residual risk, stated:* an outreach clinic advertised only by poster, partner-agency page or social feed would not appear. **Strong for "not published"; weak for "does not happen." A phone call to (519) 438-2890 settles it and I could not make one.**

2. **TVCC publishes no numeric wait-time for School Therapy Services.**
   - *Grain:* TVCC's own School Therapy Services page only. **NOT** "TVCC publishes no wait times anywhere" — I did not sweep its news, annual report or accountability pages.
   - *Method:* direct fetch and full read of `https://www.tvcc.on.ca/program/school-therapy-services` (36,858 bytes).
   - *Source:* that page, 2026-08-21. The page **does** confirm a waitlist exists, that referrals are "prioritized based on urgency/severity of need", and that a Student Update Form can change a position.

3. **Ontario publishes no local provider register for OAP core clinical services.**
   - *Grain:* the design of the programme, at the grain of ontario.ca's own core-clinical-services page. This is **not a gap in my sweep** — Entry to School and C-MEY both have per-region provider tables and FFS has a province-wide one; core clinical does not, because it is a funding allocation the family spends.
   - *Method:* direct fetch and full read of `https://www.ontario.ca/page/ontario-autism-program-core-clinical-services` (30,624 bytes), compared against the three sibling pages that DO carry tables.
   - *Source:* ontario.ca, 2026-08-21.

4. **A "universal service is not an absence" case, recorded per the brief:** for the county family with no local clinic, the routes that DO exist are TTY **711**, LAO's toll-free **1-800-668-8258**, NLSLM's own note that "**TDC is over the phone**", and Vanier's genuinely local Talk-In clinics in **Strathroy, Parkhill, Glencoe, Dorchester and Lucan**. **Distance is the barrier, not eligibility** — and for children's mental health specifically the county towns ARE served in person.

## NOT settled — handed on, honestly
1. **TVCC's "four partner agencies providing C-MEY in southwestern Ontario" are never named** — not on any TVCC page I loaded, and ontario.ca's C-MEY register lists TVCC with no "Partnered with" line (unlike Hamilton Health Sciences and CTC Chatham-Kent, which both list theirs). **Highest-value open item in Thread 2.**
2. **The Vanier Talk-In schedule** — which town, which day, which hours. The service is confirmed; the schedule link was not followed. **Highest-value open item for the eight municipalities.**
3. **Which of TVCC / Western University / Woodstock Hospital actually delivers tykeTALK therapy to a Middlesex family.** Referral routes through TVCC regardless, but the delivering body is not stated.
4. **Tandem's "As of April 1" carries no year.** Likely April 2026 (given a Sept-2025 flyer and a "since 2022… 4,800 children" figure) but I did not settle it.
5. **The 2013 autism directory's provider set is un-rechecked** — 11 bodies, several MCCSS-funded, including **The Salvation Army Village's overnight weekend children's respite** and **CSCN's London/Middlesex Local Respite Network**, which are the two most likely to still matter. The children's respite door is therefore **identified but not verified current**.
6. **`Developmental Resources for Infants (DRI)`** — named by TVCC as the under-2 route; page never loaded, no operator/catchment/contact.
7. **Specialty legal clinics** (injured workers, HIV/AIDS) for this area — open question, not an absence.
8. **Whether Autism Ontario retains any staffed London presence** — `london@autismontario.com` exists on a Dec-2020 page; untested.
9. **`prog_osp_west_hamilton`'s catchment** — flagged above, one-sided, needs both sides before any correction.
10. **CSCN's current children's services** — `cscn.on.ca` 301s to `cscn.ca` (HTTP 200, 195,601 bytes) and was not enumerated. CSCN is named by **three independent sources** in this file (Vanier's CYMH seven, the 2013 respite directory, Phase A's DSO/Passport finding). **It is the single most cross-referenced unworked body in the area.**

## Repo greps run (all 2026-08-21, against `data/local_resources.csv` + `data/programs.csv`)
tykeTALK 0/0 · tyke 0/0 · Thames Valley 0/0 · TVCC 0/0 · Vanier 0/0 · CPRI 0/0 · "Child and Parent Resource" 0/0 · Merrymount 0/0 · Middlesex 0/0 · "Western University" 0/0 · John McGivney 0/0 · KidsAbility 0/0 · Lansdowne 0/0 · "York Support Services" 0/0 · SmartStart 7/7 (all other areas) · "Infant Hearing" 5/8 (other areas) · "Blind-Low Vision" 2/4 (other areas) · "Infant and Child Development" 4/6 (Simcoe, Toronto ×1, York, Peel) · Autism Ontario 4/2 (**`loc_autism_ontario` CARRIED**) · AccessOAP 4/4 (**CARRIED**) · ARCH (**`loc_arch` CARRIED**) · "Neighbourhood Legal" 1/0 (**`loc_neighbourhood_legal_toronto` — DIFFERENT BODY, near-identical name**) · "legal clinic" 8/1 and "Community Legal Services" 7/0 (all other areas) · Kerry's Place 3/15 · Kinark 2/4 · Catulpa 4/5 · ErinoakKids 4/17 · Woodview 2/1 · Bethesda 2/1 · London 2/3 (all false positives except the `prog_osp_west_hamilton` flag).

**Conclusion: ZERO London/Middlesex children's-services, OAP-delivery or legal-clinic bodies are carried in Layer 1.** The only duplicate risks are the three provincial bodies already held — **Autism Ontario, AccessOAP, ARCH** — each handled above as an addition-to-carried-row rather than a new organisation.

## Helper files (namespaced per the brief, never bare /tmp)
All working files under **`/tmp/ag_children/`** — `tvcc_urls.txt`, `van_urls.txt`, `lao_all.txt`, `lao_names.txt`, `nls_pages.json`, `oaicd_dir.txt`, `autismdir.pdf`, `ets.txt`, `strip.py`, and the `raw_*.html` set.

STATUS: **COMPLETE** 2026-08-21.
