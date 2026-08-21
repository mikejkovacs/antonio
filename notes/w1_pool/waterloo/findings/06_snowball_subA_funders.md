# 06_snowball sub-agent A (Opus) — FUNDER LEG — Waterloo Region
**Modality:** grantee / transfer-payment lists → the named organisation's own site.
**Started 2026-08-21. FILE WRITTEN EARLY AND RE-SAVED AS WORK PROCEEDS.**

Primary instrument: **Ontario Public Accounts, Detailed Schedule of Payments** (data.ontario.ca CKAN,
`public-accounts-detailed-schedule-of-payments`), FY **2024-25** and **2023-24** English CSVs.
Every dollar figure below is a real row in that register — it is simultaneously the provenance AND
the currency evidence (a ministry paid this body in the fiscal year named).

---

### Starling Community Services (formerly Lutherwood)
- **What it is:** The provincially-designated **Lead Agency for child and youth mental health in
  Waterloo Region** — it plans and gatekeeps the whole children's-mental-health system here — and it
  also runs the region's employment services and housing/eviction-prevention services.
- **Who runs it:** Starling Community Services, a charity, funded by MOH (child & youth mental
  health), MCCSS and MLITSD. Charity tier; provincially-designated system role.
- **Which municipality/municipalities:** Waterloo (Children's Mental Health Centre, 285 Benjamin Rd)
  and Cambridge (Front Door, 35 Dickson St); mandate covers **all seven** Waterloo Region municipalities.
- **Catchment:** in the source's words — *"the Ontario Government selected Lutherwood (now Starling
  Community Services) as the Lead Agency for child and youth mental health services for Waterloo
  Region… responsible for the planning of, access to, and quality of children's mental health
  services across Waterloo Region."* (`/mentalhealth/lead-agency`)
- **Disability hook:** child and youth **mental health** is the service itself, stated by the source:
  Front Door is *"the first place to go in Waterloo Region when a child or youth is experiencing
  mental health, emotional or behavioral challenges"* and lists *"parenting support, emotional
  well-being, self harm or suicidal thoughts, behavior concerns, school difficulties, or peer
  struggles."* Also runs **Day Treatment JR / SR**, **Woodlands** and **Birchlands** live-in
  treatment, an **Intensive Support & Resource Coordination Program (ISRCP)**, an **Integrated
  Support Team**, and a **Children's Mental Health Systems Advisor (CMHSA)** *"to help you navigate
  complex needs."*
- **Ages:** *"parents/caregivers with children and youth up to 18 years of age"*; the video
  transcript is more precise — *"from birth up to their 18th birthday."* Employment services list a
  separate youth stream *"ages 15-30."*
- **Cost / value:** *"our free services"* (Front Door transcript, quoted).
- **How to apply:** self-referral **by phone**, no professional referral needed. *"The best way to
  reach Front Door is by phone."* → **519-749-2932**, Mon–Fri 8:30–4:30; or email
  **familycompass@starlingcs.ca**.
- **URLs:**
  - `https://www.lutherwood.ca/` → **301 to `https://starlingcs.ca/`** (LOADED-OK, 19,978 bytes).
    ⚠ **The old domain still resolves and redirects — do not treat a `lutherwood.ca` link as dead.**
  - `https://starlingcs.ca/` — LOADED-OK 200; `<title>` = *"Starling Community Services (formerly
    Lutherwood) - Waterloo Region"*.
  - `https://starlingcs.ca/mentalhealth/lead-agency` — LOADED-OK 200, 16,387 bytes.
  - `https://starlingcs.ca/mentalhealth/program-directory/community-services/front-door` — LOADED-OK
    200, 17,394 bytes.
  - `https://starlingcs.ca/contact-us/mental-health-locations` — LOADED-OK 200, 15,859 bytes.
  - `https://starlingcs.ca/sitemap.xml` — LOADED-OK, **`lastmod 2026-08-21T10:19:46-04:00` (today)**.
- **Contact:** Front Door **519-749-2932**, `familycompass@starlingcs.ca`; Front Door – Cambridge,
  **35 Dickson St, Cambridge ON N1R 7A6** (*"By Appointment Only. Call 519-749-2932 and press '1'"*);
  Children's Mental Health Centre, **285 Benjamin Rd, Waterloo ON N2J 3Z4, 519-884-1470**, Mon–Fri
  8:30–5:00. All from `/contact-us/mental-health-locations` and `/…/front-door`.
- **Currency evidence:** Public Accounts **2024-25: $9,282,081** from Ministry of Health, payment
  detail **"Child And Youth Mental Health"**; plus **$1,321,379** MCCSS and **$1,175,882** MLITSD in
  the same year (2023-24: $8,203,417 + $3,350,930 + $954,369). Site sitemap `lastmod` is today.
- **Confidence:** **high**. Register + own site + a designated statutory role, all agreeing.
- **Modality + provenance:** Named in the Public Accounts register as "Lutherwood"; the funder leg
  then went to the named organisation's own site, where the rebrand and the lead-agency role surfaced.
- **Already carried?** `grep -ic Lutherwood data/local_resources.csv data/programs.csv` → **0 and 0**.
  `grep -ic Starling` → 0. **NOT CARRIED. NEW — and it is the single-point-of-entry for child and
  youth mental health in the entire region.**

#### ⚠ Sub-finding: the rest of the region's child-and-youth-mental-health core providers, named by the lead agency
The lead-agency page names the other **seven core service providers** on the Advisory Council —
this is an authoritative, first-party provider register for this service system:
**Camino · Cambridge Memorial Hospital · Family & Children's Services of the Waterloo Region ·
WRHN @ Midtown · Langs · Wilmot Family Resource Centre · White Owl Native Ancestry Association**
(plus the Ministry, the LHIN, both school boards, and Waterloo Regional Police).
Langs is already in the pool. The others are pursued below / flagged as leads.

---

### Camino Wellbeing + Mental Health — FASD Diagnostic Clinic and FASD Classroom
- **What it is:** Waterloo Region's **FASD (Fetal Alcohol Spectrum Disorder) diagnostic clinic** and a
  **specialised FASD classroom** — a full diagnostic assessment pathway plus a school setting for
  children and youth with FASD, both run by one charity.
- **Who runs it:** Camino Wellbeing + Mental Health (charity). Camino is the successor body to
  **Carizon** and Mosaic Counselling — `carizon.ca` is now **NXDOMAIN** (verified: `host carizon.ca`
  → `not found: 3(NXDOMAIN)`), so a stale Carizon link in any of our data will not resolve. The FASD
  Diagnostic Clinic is run *"In collaboration with Plexus."*
- **Which municipality/municipalities:** offices in **Kitchener** (480 Charles St E; 400 Queen St S;
  645 Westmount Rd E; 60 Paulander Dr), **Waterloo** (231 Herbert St; 45F Amos Ave) and **Cambridge**
  (150 Ainslie St N, plus a partner location in Downtown Galt). Service area is the whole region.
- **Catchment:** in the source's words — *"complete assessments, recommendations, and assistance with
  referral to community programs for children and youth (up to age 17) **in Waterloo Region**."*
- **Disability hook (quoted):** *"Fetal Alcohol Spectrum Disorder (FASD) refers to the effects on the
  brain and body of individuals prenatally exposed to alcohol. Each person with FASD is unique, with
  their own strengths and challenges."* And for the classroom: *"Our specialized FASD classroom
  provides the setting and support students need to learn and grow. Children and youth with FASD
  often struggle to succeed in the mainstream education system."*
- **Ages:** diagnostic clinic **up to age 17**. The classroom accepts *"New high school students…
  through referral, prior to the start of a new school year."* (⚠ an intake WINDOW, not rolling
  intake — a caregiver who misses it waits a year.) Camino's youth stream generally is 12–21.
- **Cost / value:** organisation-wide policy, quoted: *"ensuring no one is turned away due to an
  inability to pay for services."* No fee is published on the FASD page itself.
- **How to apply:** FASD clinic — *"Learn more or register"* from the FASD page. Classroom — **by
  referral only, before the school year starts.** General front door: Wayfinding Team,
  **519-743-6333** / `intake@caminowellbeing.ca`.
- **URLs:**
  - `https://caminowellbeing.ca/` → 301 `https://www.caminowellbeing.ca/` — LOADED-OK 200, 15,358 bytes.
  - `https://www.caminowellbeing.ca/services/supports-for-fasd` — LOADED-OK 200, 11,907 bytes.
  - `https://www.caminowellbeing.ca/about/contact` — LOADED-OK 200, 14,092 bytes.
  - `https://www.caminowellbeing.ca/sitemap.xml` — 200 but an **EMPTY `<sitemapindex/>`**; page URLs
    had to be harvested from the homepage's own `href`s instead. Recorded so nobody re-tries it.
  - `https://www.carizon.ca/` — **DNS NXDOMAIN** (predecessor name; live successor is Camino, so this
    is a rename, NOT a dissolution).
- **Contact:** General **(519) 743-6333**, `info@caminowellbeing.ca`; intake `intake@caminowellbeing.ca`;
  mailing **400 Queen St S, Kitchener ON N2G 1W7**. All from `/about/contact`.
- **Currency evidence:** site banner reads *"Registration is now open for Camino's **Fall 2026**
  Groups!"*; Camino is named as a current core child-and-youth-mental-health service provider on
  Starling's lead-agency page; and it is named as an onsite counselling partner on Community
  Healthcaring KW's `/onsite-partners` page.
- **Confidence:** **high**.
- **Modality + provenance:** reached from the **lead-agency provider list** on Starling's site
  (`/mentalhealth/lead-agency`), which was itself reached from the Public Accounts register entry
  for Lutherwood.
- **Already carried?** `grep -ic Carizon` and `grep -ic Camino` against `data/local_resources.csv`
  and `data/programs.csv` → **0 / 0**. **NOT CARRIED. NEW.**

---

### Community Healthcaring Kitchener-Waterloo — and its onsite ODSP/OW navigator
- **What it is:** A Community Health Centre in downtown Kitchener that **hosts other systems' workers
  on site** — including a social-assistance navigator, a Home and Community Care coordinator, and a
  hospital respiratory therapist — so a family can reach several systems in one building.
- **Who runs it:** Community Healthcaring Kitchener-Waterloo (charity CHC, MOH-funded). ⚠ **It is the
  RENAMED successor of Kitchener Downtown Community Health Centre** — the Public Accounts register
  shows the change across two fiscal years (see currency evidence).
- **Which municipality/municipalities:** Kitchener (44 Francis St S; refugee-health site at 310 King
  St E), serving Kitchener–Waterloo.
- **Catchment:** Kitchener-Waterloo residents facing barriers to access (the Centre's own framing);
  the site does not publish a formal municipal catchment sentence — recorded as a gap, not invented.
- **Disability hook (quoted):** the **Onsite Partners** page carries an *"ODSP – Navigator"* heading:
  *"Community Healthcaring Kitchener-Waterloo is pleased to host an Ontario Works Caseworker who
  helps clients navigate social assistance benefits."* Plus a Home and Community Care Coordinator
  whose listed supports are *"Occupational Therapy · Physio Therapy · Personal Support Worker · SW ·
  SLP · Nursing (wound care, IV meds…) · Nursing Clinic · Palliative Care Support"*, and *"St. Mary's
  General Hospital – Respiratory Therapist… Respiratory testing and education as an extension to St.
  Mary's Airway Clinic."*
- **⚠ DEFECT ON THE CENTRE'S OWN PAGE:** the heading says **ODSP** but the sentence underneath says
  **Ontario Works**. These are different programs with different caseworkers. Do not silently pick
  one — carry the contradiction, and route a caregiver to phone and ask.
- **Ages:** not published on these pages. Do not infer.
- **Cost / value:** not published; CHC services are generally without fee. Not asserted here.
- **How to apply:** ⚠ **an exclusion the title does not reveal:** *"Community Healthcaring
  Kitchener-Waterloo is **not a walk-in clinic**… The following services are provided **for rostered
  clients of the Centre**."* So the onsite partners are reachable via rostering, not by dropping in.
- **URLs:**
  - `https://healthcaringkw.org/` — LOADED-OK (sitemap enumerated, 22 content pages).
  - `https://healthcaringkw.org/primary-health-care` — LOADED-OK 200, 7,594 bytes.
  - `https://healthcaringkw.org/onsite-partners` — LOADED-OK 200, 7,798 bytes.
  - ⚠ **Guessed domains that are NOT this body — recorded so nobody repeats them:**
    `communityhealthcaring.ca` **NXDOMAIN**, `communityhealthcaringkw.ca` **NXDOMAIN**,
    `kdchc.ca` **NXDOMAIN**, `kdchc.org` DNS timeout. The live domain is `healthcaringkw.org`.
- **Contact:** **44 Francis Street South, Kitchener ON N2G 2A2**; refugee-health site **310 King
  Street East**. (Street addresses from the Centre's own pages; the phone 519-745-4404 appeared in a
  search-result summary and is **NOT** taken as first-party verified here.)
- **Currency evidence:** Public Accounts **2024-25: $8,170,985** (payment detail *"Community Health
  Centres"*) **+ $136,500** (*"Community Mental Health"*) paid to **"Community Healthcaring
  Kitchener-Waterloo"**; the **2023-24** register pays the same amounts-in-kind to **"Kitchener
  Downtown Community Health Centre (O/A …)"** — $6,849,835 CHC + $136,500 Community Mental Health +
  $4,697,287 Midwifery Services. **The rename is dated by the register itself.**
- **Confidence:** **medium-high** — entity, URLs, funding and the onsite-partner list are solid; the
  catchment sentence and the ages are not published, and the page contradicts itself on ODSP vs OW.
- **Modality + provenance:** Public Accounts register (name-change spotted by diffing FY24-25 against
  FY23-24 recipients) → the body's own site.
- **Already carried?** `grep -ic Healthcaring` / `grep -ic "Kitchener Downtown"` → **0 / 0**. NEW.

---

### Here 24/7 — the coordinated-access front door for addictions, mental health and crisis
- **What it is:** One phone number that is the **single intake point for the whole adult
  mental-health/addictions/crisis sector** across Waterloo Wellington — a caregiver does not have to
  work out which of ten or eleven agencies to call. **24 hours a day, 365 days a year.**
- **Who runs it:** Canadian Mental Health Association Waterloo Wellington (CMHA WW) is the lead
  agency; the service is a coordinated-access partnership. Charity tier, provincially funded.
- **Which municipality/municipalities:** all of Waterloo Region (Kitchener, Waterloo, Cambridge and
  the four townships) plus Guelph and Wellington County.
- **Catchment:** in the source's words — *"We are your front door to the addictions, mental health,
  and crisis services provided by 11 agencies across Waterloo Wellington."* (here247.ca homepage)
- **Disability hook:** mental illness and substance-use disorder are the service. The referral route
  is universal: *"Anyone can make a referral to Here 24/7… you're welcome to submit a referral
  directly to us or support your client to call us or **walk-in**."*
- **Ages:** not bounded on the front page. A separate line, **Here4Kids (1-844-454-3711)**, is *"the
  access point for children up to age 6"* — ⚠ but CMHA's own words limit it to **"in Guelph
  Wellington"**, i.e. **Here4Kids does NOT cover Waterloo Region**. For Waterloo children and youth
  the equivalent door is Starling's **Front Door, 519-749-2932** (above). *Two different front doors
  by age AND by county — this is exactly the kind of split a caregiver gets wrong.*
- **Cost / value:** free; no fee published or implied.
- **How to apply:** call **1-844-437-3247 (1-844-HERE-247)**, or text/call **9-8-8** for suicide
  crisis, or walk in during posted hours at CMHA WW offices.
- **URLs:**
  - `https://here247.ca/` — LOADED-OK 200, 19,569 bytes.
  - `https://here247.ca/about-here247/our-partners/` — LOADED-OK 200, 10,579 bytes, **but the partner
    NAMES are JS-rendered and absent from the HTML** — the page renders only the framing sentence.
    Marked **JS-only** for the list itself.
  - `https://here247.ca/about-here247/walk-in-locations/` — LOADED-OK 200, 12,633 bytes; the location
    list is a **JS store-locator widget**, addresses not in the HTML. **JS-only.**
  - `https://cmhaww.ca/find-help/` — LOADED-OK 200, 18,160 bytes.
- **⚠ INTERNAL INCONSISTENCY ON ITS OWN SITE:** the homepage says *"11 agencies"*; the Our Partners
  page says *"the coordinated access service for **10** addictions and mental health service
  providers."* Carry the discrepancy, do not average it.
- **Contact:** **1-844-437-3247**; alternate local number published in a service notice:
  **519-821-3582**. From here247.ca.
- **Currency evidence:** Public Accounts **2024-25: $28,528,289** to CMHA Waterloo Wellington under
  payment detail *"Community Mental Health"*, plus **$5,029,651** *"Child And Youth Mental Health"*,
  **$588,277** *"Community And Priority Services"*, **$380,567** *"Community Support Services"* and
  **$10,191,991** from MCCSS — **$44.7M in one fiscal year.** The `9-8-8` integration is dated on the
  site (Nov 30, 2023).
- **Confidence:** **high** for the service, the number and the catchment; **low** for the partner
  roster and walk-in addresses, which the site will not render without JS.
- **Modality + provenance:** Public Accounts register (CMHA WW is one of the largest MOH transfer
  payments in the region) → cmhaww.ca → here247.ca.
- **Already carried?** `grep -ic here247 / "Here 24/7" / 437-3247` on `data/local_resources.csv` and
  `data/programs.csv` → **0 everywhere. NOT CARRIED. NEW.**

---

### CMHA Waterloo Wellington — FACTT (Flexible Assertive Community Treatment Team)
- **What it is:** A multidisciplinary team that goes to the person, for adults with severe and
  persistent mental illness, dialling support up and down as needs change.
- **Who runs it:** CMHA Waterloo Wellington (charity).
- **Which municipality/municipalities:** quoted — *"residents living in Waterloo Wellington
  (**Kitchener, Waterloo, Cambridge**, Guelph Wellington)."* ⚠ **The four townships (North Dumfries,
  Wellesley, Wilmot, Woolwich) are NOT named** in that sentence. Record the omission; do not assume
  it either way.
- **Catchment:** as quoted immediately above — the source's own words.
- **Disability hook (quoted, and this is the eligibility prose, not the title):** *"it is available
  to individuals who are: Between 18 years of age and 65 up · Experiencing **severe and persistent
  mental health issues with or without other complex challenges that limit their ability to function
  on a daily basis**."*
- **Ages:** published verbatim as *"Between 18 years of age and 65 up"* — the sentence is garbled on
  the page itself. It reads as an 18–65 band, which sits inside our 0–65 population. Quoted rather
  than tidied, because a tidied version would be our invention.
- **Cost / value:** none published; no fee mentioned.
- **How to apply:** *"call Here 24/7 at 1-844-HERE-247 (437-3247) or visit www.here247.ca."*
- **URLs:** `https://cmhaww.ca/programs/fact-flexible-assertive-community-treatment-team/` —
  LOADED-OK 200, 17,262 bytes, page-dated **Apr 6, 2022**.
  `https://cmhaww.ca/program-sitemap.xml` — LOADED-OK, **lastmod 2026-08-20** (22 program pages).
- **Contact:** via Here 24/7, 1-844-437-3247.
- **Currency evidence:** the CMHA WW MOH transfer payments above; program sitemap modified yesterday.
- **Confidence:** **high**.
- **Already carried?** `grep -ic CMHA` returns 7/8 hits — **all Halton, Hamilton, Toronto and York
  bodies. No Waterloo Wellington branch. NEW.**

### ⚠⚠ CMHA WW Supportive Housing — THE EXCLUSION TRAP, LIVE IN THIS AREA
The page sits under a **Waterloo-Wellington** brand and a `/programs/supportive-housing/` path, and a
name-based sweep would file it as Waterloo supportive housing. **Its own body text does not.** Quoted:
> *"It is a collaborative partnership with: Stonehenge Therapeutic Community · Thresholds Homes and
> Supports · Dunara Homes for Recovery Inc. · The County of Wellington; and Private landlords,
> offering safe, subsidized, long term and transitional housing options **across Guelph and
> Wellington**."*
Every named partner and the only named geography are **Wellington, not Waterloo**. Do **not** record
CMHA WW supportive housing as a Waterloo Region housing option on the strength of the brand or the
URL. `https://cmhaww.ca/programs/supportive-housing/` — LOADED-OK 200, 16,608 bytes, page-dated
**Jun 18, 2018** (⚠ eight years stale as displayed).

### CMHA WW — Mental Health and Justice Services (with a Waterloo-only sub-clause)
Quoted: *"advocacy and individual assistance in accessing community resources and services to
individuals experiencing mental health concerns who are also **charged with a criminal offence** in
the Waterloo and Wellington… bail support, mental health court, drug treatment court and mental
health diversion for youth and adults are offered **at the discretion of the Crown Attorney and
Judiciary**. **Probation support and coordination is available to adults only in Waterloo Region.**"*
Two published booklets: *Mental Health, the Justice System and You*, and (with Lutherwood, March 2016)
*Navigating the Youth Justice & Mental Health Systems*. Access via Here 24/7.
`https://cmhaww.ca/programs/mental-health-and-justice-services/` — LOADED-OK 200, 17,204 bytes.

### CMHA WW — adult-with-a-disability abuse reporting route
`https://cmhaww.ca/find-help/` carries a distinct, disability-specific item, quoted:
*"Have You Witnessed and/or Suspect Abuse of an Adult with a Disability? Report suspected or
witnessed abuse of adults with **developmental disabilities**."* Flagged for the orchestrator — this
is a reporting/safeguarding route, and a caregiver-facing one.

---

### Hidden Acres Mennonite Camp — LINC (year-round disability programming) and SYAC
- **What it is:** A year-round **day programme and overnight retreat for young adults with
  disabilities**, running Mondays and Tuesdays September–May, plus a summer life-skills programme
  and overnight fall/winter retreats. The OTF grant record describes it in the applicant's own words
  as *"providing families with needed **respite care**."*
- **Who runs it:** Hidden Acres Mennonite Camp and Retreat Centre — a charity, a member of Mennonite
  Camping Association, Ontario Camps Association and CCI Canada.
- **Which municipality/municipalities:** ⚠ **BASED OUTSIDE WATERLOO REGION.** The mailing address is
  *"1921 Line 37, New Hamburg, ON N3A 4B5"* but the camp's own contact page says *"**Replace 'New
  Hamburg' with 'Perth East' in GPS**"* — the site is physically in **Perth East, Perth County**,
  with a New Hamburg (Wilmot) postal address. **Its catchment reaches into Waterloo Region** and the
  camp says so by publishing printable directions *"from Kitchener"* and *"from Waterloo."* Flagging
  this explicitly as the brief requires.
- **Catchment:** the camp publishes no formal catchment sentence. What it publishes is the driving
  directions above. Recorded as-is; not inflated into a claim it does not make.
- **Disability hook (quoted):** *"Our vision for LINC is to use its programs as a place of connection
  and growth for **young adults with special needs**."* And: *"LINC is the new name for our
  **year round disability programming**."* Retreats: *"a multi day, overnight experience for **young
  adults with disabilities**, to provide a break from their regular routines."*
- **⚠⚠ THE EXCLUSIONS — and they are decisive, and they are nowhere in the title:**
  > *"We will have a **4:1 camper to staff ratio** and therefore will **NOT** have the same level of
  > support that SYAC affords. Campers will need to be able to **participate fully with this level of
  > support, be generally independent in the washroom and not have any aggressive behaviors**."*
  > *"Our skills program… is geared towards those who are **already experiencing some independence in
  > their daily life**. Examples would be having a part-time job, taking public transportation on
  > their own, volunteering independently or semi-independently."*
  A family whose adult child needs 1:1 support, personal care, or has behaviours that challenge is
  **excluded by the published policy**. The camp points those families to its separate **SYAC**
  programme, which *"won't change and will remain a part of our summer camp."*
- **Ages:** **18+** for LINC Connect and LINC Skills, stated on the page.
- **Cost / value:** *"The price for each day is **$110/day**. You can sign up for as many or as few of
  the days as you'd like."* *"We are limiting registration to **8 participants a day**."* Campers
  bring their own snacks and lunches. Cancellation for medical reasons → refund, carry-forward, or
  donation, camper's choice.
- **How to apply:** online registration links on the LINC page; day programme runs 9:30 am–4:30 pm.
- **URLs:**
  - `https://www.hiddenacres.ca/` → 301 `https://hiddenacres.ca/` — LOADED-OK 200, 26,167 bytes.
  - `https://hiddenacres.ca/programs/linc` — LOADED-OK 200, 27,740 bytes.
  - `https://hiddenacres.ca/about/contact-maps` — LOADED-OK 200, 25,844 bytes.
- **Contact:** LINC Coordinator **Cassie Lebold, cassie@hiddenacres.ca**, or the camp at
  **519-625-8602**; general `info@hiddenacres.ca`; **1921 Line 37, New Hamburg ON N3A 4B5**. All from
  `/programs/linc` and `/about/contact-maps`.
- **Currency evidence:** two independent dated signals — **OTF Resilient Communities Fund grant,
  FY2023-2024, $63,300 over 18 months**, described by the applicant as *"expanding our Community and
  Life Skills program for young adults with disabilities, providing families with needed respite
  care"*, population served *"People living with disabilities"*; **and** the live page advertising
  *"Our **2026 Fall Retreat will be October 23-25**."*
- **Confidence:** **high** on the programme, the exclusions, the price and the contact; **medium** on
  catchment, because the camp states none — only that it draws from Kitchener and Waterloo.
- **Modality + provenance:** the **OTF Open Data full grant file** (`otf.ca/document/664` →
  `OTF-Grants_since2000.csv`, 29,046,257 bytes), filtered to recipient cities in Waterloo Region and
  a disability signal → the camp's own site.
- **Already carried?** `grep -ic "Hidden Acres"` on `data/local_resources.csv` and `data/programs.csv`
  → **0 / 0**; and `grep -il "hidden acres"` across every `notes/w1_pool/waterloo/findings/*.md` →
  **no file. NEW, and new to the whole W1 pool.**

---

### Brain Injury Association Waterloo-Wellington — funder-confirmed, plus a DOMAIN CORRECTION
- **Status:** ⚠ **Already in the W1 pool** — `02_211index.md` carries it as *"Brain Injury Association
  Waterloo Wellington (213743) + Caregivers Program"*. Recording here only what the funder leg adds.
- **What the funder leg adds — dated proof of current operation, twice:**
  - OTF **FY2024-2025**, Community Investments **Seed grant $93,500 over 12 months**: *"implement
    'BrAIn AId', a new AI-enhanced support service to improve connections and empowerment for brain
    injury **survivors and caregivers**."* Population served: *"People living with disabilities."*
  - OTF **FY2021-2022**, Resilient Communities Fund **$89,100 over 12 months**.
- **⚠ DOMAIN CORRECTION:** the live domain is **`https://www.biaww.org/`**, not `.com`.
  `https://biaww.com/` and `https://www.biaww.com/` both **301 to `https://www.biaww.org/`**
  (LOADED-OK 200, 30,410 / 30,436 bytes). `https://braininjuryww.ca/` — **does not resolve** (a
  guessed domain; recorded so nobody records it as the org's site).
- **Already carried in `data/`?** `grep -i "Brain Injury Association" data/local_resources.csv` → the
  only Association row is **`loc_hbia` — Hamilton**. **No Waterloo-Wellington row in `data/`.**

---

### Huntington Society of Canada — head office is in Waterloo
- **Status:** in the W1 pool via `02_211index.md`; `grep -ic Huntington data/programs.csv` → **1 hit,
  0 in `local_resources.csv`.** Recorded here for the funder-leg currency evidence only.
- **Currency evidence:** OTF **FY2023-2024** Resilient Communities Fund **$55,000 over 12 months**,
  recipient city **Waterloo**, population served *"People living with disabilities"*.
- **URL:** `https://www.huntingtonsociety.ca/` — LOADED-OK 200, 34,956 bytes.
- **Why it matters for this area specifically:** the OTF register records the recipient city as
  **Waterloo** — this is a national disease-specific body whose head office sits inside our
  geography. Worth a catchment check by the orchestrator rather than a new row from me.

---

### HopeSpring Cancer Support Centre
- **What it is:** A free, community-based cancer support centre in Waterloo Region — counselling, wigs
  and camisoles, exercise, relaxation, family/youth and artistic-expression programs — **with an
  explicit, separate front door for caregivers.**
- **Who runs it:** HopeSpring Cancer Support Centre, a charity. *"Providing programs, services and
  hope to those affected by cancer for over 30 years."*
- **Which municipality/municipalities:** Waterloo Region (its funders are the Waterloo Region
  Community Foundation's Community Funds); catchment extends beyond.
- **Catchment:** in the source's words — *"your neighbours in **Waterloo, Wellington, Perth, Grey,
  Bruce Counties, Saugeen First Nation, Chippewas Anwasah Unceded First Nation**, and beyond."*
- **Disability hook (quoted):** *"a community-based, charitable organization dedicated to supporting
  individuals and families impacted by cancer. From diagnosis onward, we provide emotional,
  practical, and psychosocial support."* Its own navigation splits by role, and one of the four is
  **"I'm a caregiver, supporter, or family member"** — a caregiver-facing service in its own right.
  Scope note: serious/life-limiting illness, consistent with the hospice rows already in Layer 1.
- **Ages:** not published as a bound; programming explicitly includes **"family/youth."**
- **Cost / value:** repeated three times on the page — *"**Free** Support"*, *"**Free** Programs"*,
  *"**Free** resources"*, and *"always-free information, emotional support, and community-based
  programs."*
- **How to apply:** self-referral via the role-based entry points on the home page ("I'm living with
  or have been through cancer" / "I'm a caregiver, supporter, or family member").
- **URLs:** `https://hopespring.ca/` — LOADED-OK 200, 59,160 bytes.
- **Contact:** `marketing@hopespring.ca` is the only address published on the page read; the phone
  and street address were not on it. **Recorded as a gap, not guessed.**
- **Currency evidence:** named in the **WRCF 2026 Community Grants recipient list, dated July 8,
  2026** (one of 58 organisations sharing $1.2M); the site is advertising a current event
  (*"Registration for this year's Pars 'N Stars event is now open"*).
- **Confidence:** **medium** — entity, catchment, cost and caregiver framing are first-party and
  clear; **no verifiable phone or address was found on the page loaded**, which is test 5 unmet.
  Promote to high once a contact page is read.
- **Modality + provenance:** Waterloo Region Community Foundation 2026 Community Grants list →
  own site.
- **Already carried?** `grep -ic HopeSpring data/local_resources.csv` → **0**; no mention in any
  `notes/w1_pool/waterloo/findings/*.md`. **NEW to the pool.**

---

### Thresholds Homes and Supports — ALREADY IN THE POOL, but with an eligibility EXCLUSION the pool does not carry
- **Status:** `02_211index.md` already carries *"Thresholds Homes and Supports (214725) — 236
  Victoria St N Unit 2A, Kitchener N2H 5C8."* I am **not** claiming it as new. What follows is the
  eligibility prose, which is decisive and which I did not find in any sibling file.
- **⚠⚠ THE EXCLUSION — Housing and Support Services (HSS).** Quoted verbatim from
  `https://www.thresholdssupports.ca/housingsupport/`:
  > *"have a primary diagnosis or clinical impression of one or more of the following **serious and
  > persistent mental health illnesses for at least two years**: Schizophrenia spectrum or other
  > psychotic disorders; Bipolar or related disorders; Anxiety or Depressive disorders; **meet at
  > least 3 of the 5 categories of functional disability, as a result of mental illness NOT primarily
  > relating to an acquired brain injury or developmental disability**"*
  This is the exact trap the brief names: a supportive-housing programme that **excludes a
  developmental disability or an acquired brain injury as the primary driver**. A family reading the
  title would never see it. The programme is tagged for **Guelph Wellington · Waterloo Region ·
  Dufferin Caledon**, and *"Referrals for this program are made through **1-844-HERE247
  (1-844-437-3247)**"* — which is Here 24/7 again.
- **ENP (Extraordinary Needs Program)** — tagged **Guelph Wellington · Waterloo Region**; homes *"are
  located in **Kitchener or Guelph**."* This one goes the OTHER way: it explicitly INCLUDES *"acquired
  brain injury, dual diagnosis, concurrent disorder, difficult to support behaviour"* — but excludes
  people whose *"primary barrier(s) to housing stability… are… related to a diagnosis of **dementia or
  a physical disability or an acute medical condition**"*, and requires the person to be **currently
  in hospital and designated Alternate Level of Care (ALC)** and/or 6+ admissions. Referral: Amber
  Krulicki, Team Lead, **519-742-3191 ext. 1471**, fax 519-742-5232, `akrulicki@thresholdssupports.ca`.
- **Crisis Stabilization Beds — a Waterloo Region service the pool should not miss.** Quoted:
  *"voluntary and non-medical short term stays with 24-hour supportive care for those in crisis.
  Located at the rear of our property at **298 Lawrence Avenue in Kitchener**, the program serves as
  an alternate to a hospital emergency room."* Eligibility: *"are **18 years of age and older**; are
  in the **Region of Waterloo or County of Wellington**; are experiencing a mental health and/or
  psychosocial crisis; are able to maintain safety of self and others (in a congregate setting)."*
  Screening by phone **(519) 579-0751**; *"they can be admitted on the **same day**"*; *"average
  length of stay is approximately **five (5) days**."*
- **Warming Centre** — 298 Lawrence Ave, Kitchener, *"open daily throughout the winter season from
  **7 pm to 7am**"*, 18+, *"live in the Region of Waterloo"*; call **First Connect 519-624-9133** or
  the centre **519-579-5009**, *"but walk-ins are also welcome."*
- **⚠ Transitional Housing is Guelph-only:** *"Our only transitional housing site currently is located
  in Guelph"*, and referrals go through **Wellington County's** Housing Stability Department. Do not
  carry it as a Waterloo option.
- **⚠ DOMAIN CORRECTION:** `thresholdshomes.ca` and `www.thresholdshomes.ca` **do not resolve**. The
  live domain is **`https://www.thresholdssupports.ca/`** (`/housingsupport/` LOADED-OK 200, 87,079
  bytes; `/crisissupport/` LOADED-OK 200, 84,179 bytes).
- **This also RESOLVES the CMHA supportive-housing question above:** CMHA WW lists Thresholds as a
  Guelph-and-Wellington housing partner, but Thresholds' own pages tag HSS and ENP for **Waterloo
  Region** as well. The CMHA page is the incomplete one — but note that it is CMHA's programme that
  is Wellington-only, not Thresholds' organisation.
- **Currency evidence:** named in the **WRCF 2026 Community Grants list (July 8, 2026)**.
- **`data/` check:** `grep -ic Thresholds data/local_resources.csv` → **0** (the 15 hits in
  `programs.csv` are the word "thresholds" in income-test prose, not this body).

---

## ⭐ STRUCTURAL FINDING — the two community foundations in my brief NO LONGER EXIST SEPARATELY
My brief asked me to walk **Kitchener Waterloo Community Foundation** and **Cambridge & North
Dumfries Community Foundation** as two separate grantee lists. **They have merged.** Quoted from
`https://www.wrcf.ca/news/grant-stream-results-2026` (LOADED-OK 200, 36,091 bytes, dated
**July 8, 2026**):
> *"As of June 2026, WRCF has distributed $100 million in grants since its inception in 1984, which
> includes the combined impact of the **Cambridge & North Dumfries Community Foundation, Kitchener
> Waterloo Community Foundation, and WRCF**."*
Mechanically confirmed too: `https://www.kwcf.ca/` **301s to `https://www.wrcf.ca/`** (200, 52,059
bytes). `https://www.cndcf.ca/` **does not resolve** — and per the registries-settle-liveness rule I
went to a registry (WRCF's own dated press release) rather than another domain probe, and found the
**live successor** before recording anything as dissolved. The old funds survive as named funds
inside WRCF: *"the **Cambridge Community Fund, North Dumfries Community Fund**, and Waterloo Region
Community Fund held at WRCF."*
**Consequence for the runbook:** one grantee list, not three. Contact for the grants team:
`grants@wrcf.ca`; Lynne Short, VP, **519-725-1806 x 204**, `lynne@wrcf.ca`.

### The WRCF 2026 grantee list itself (dated July 8, 2026 — a strong currency instrument for 58 bodies at once)
$1.84M to 97 organisations across three streams; the **Community Grants** stream alone put **$1.2M
into 58 charities**. Bodies on that list that are disability-relevant and **already in the W1 pool**
— so this list is dated proof they were operating in July 2026: Brain Injury Association
Waterloo-Wellington · Camino Wellbeing + Mental Health · Community Healthcaring Kitchener-Waterloo ·
Hospice Waterloo Region · Interfaith Counselling Centre · KW AccessAbility · Langs · Porchlight
Counselling and Addiction Services · Spectrum · Thresholds Homes and Supports · Child Witness Centre ·
Victim Services of Waterloo Region · Women's Crisis Services of Waterloo Region.

---

## LEADS — short of the six-test bar, recorded so they are not lost
Each of these is a real, funder-named body; what is missing is the **disability-relevance prose from
the source** (test 4), or a first-party contact (test 5).

- **Strong Start** (`https://strongstart.ca/` — LOADED-OK 200, but only 13,342 bytes, mostly chrome).
  WRCF 2026 Community Grants recipient. A children's literacy charity — the question is whether its
  own eligibility prose names reading difficulties/learning disability. **Not verified. Do not carry
  on the name.**
- **The Literacy Group of Waterloo Region** (`https://theliteracygroup.com/` — LOADED-OK 200, 70,860
  bytes; **519-743-6090**, `info@tlgwr.ca`, from the page header). United Way files it under the
  issue area *"Literacy, Employment Skills **& Assistive Devices**"* — that phrase is the United
  Way's, not the agency's. Public Accounts pays it **$387,337 (MLITSD, FY24-25)**. Adult literacy is
  a common route for adults with learning disabilities, but **the agency's own disability prose was
  not read.** LEAD.
- **Sanguen Health Centre** (Waterloo). Two OTF grants — FY2024-25 $100,000 Seed and FY2021-22
  $149,600 RCF — both population *"People living with mental health challenges/ addiction"*, age
  *"Adults (25-64)"*. WRCF 2026 recipient. Harm reduction / community health. Not in `data/`, not in
  the pool. **Site not yet loaded.**
- **Interfaith Counselling Centre** (`https://www.interfaithcounselling.ca/` — LOADED-OK 200, 191,700
  bytes). **23B Church Street, New Hamburg ON N3A 1J1; 519-662-3092; fax 519-662-4313;
  admin@interfaithcounselling.ca.** Own words: *"Serving **Wilmot & Surrounding Areas**"* — a
  **township** body, which is where our coverage is thinnest. A member of the United Way's *Mental
  Health & Addictions Counselling Collaborative of Waterloo Region*. ⚠ **But its published service
  descriptions are generic counselling — no disability-specific eligibility prose was found**, so it
  fails test 4 as read. Already named in `01_municipal.md` and `06_snowball_subB_seac.md`.
- **Shalom Counselling Services** (`https://shalomcounselling.org/` — LOADED-OK 200, 75,412 bytes).
  **9 Avondale Ave S, Waterloo ON N2L 2B5; 519-886-9690.** *"individuals, couples, families, and
  groups from **ages 16 and up**"*; sliding scale — *"**9 out of 10** people seen by Shalom's
  counsellors benefit from a **reduction in fees**"*. Same collaborative. Same test-4 gap.
- **The Mental Health & Addictions Counselling Collaborative of Waterloo Region** — not an agency but
  a **funded network of six**: Porchlight, Camino, Interfaith Counselling Centre, Muslim Social
  Services, Shalom Counselling, Woolwich Counselling. Named as a single General Operating Support
  line on the United Way's funded-partner table. Worth carrying as a routing fact even if the
  members are carried individually.
- **Ray of Hope Inc** (Kitchener). Public Accounts FY24-25: **$1,490,884 MOH, payment detail
  "Addiction Program"**, plus **$4,502,547 MCCSS**. ⚠ `rayofhope.ca` and `www.rayofhope.ca` are
  **unreachable at origin from two independent paths** — `curl` returns `000` and `r.jina.ai` returns
  `net::ERR_ADDRESS_UNREACHABLE`. DNS resolves to a registrar-parking IP. **I am NOT recording this
  body as defunct** — the province paid it $6M in the last closed fiscal year. The DOMAIN is the
  problem, not the organisation. Needs a registry (CRA charity listing / healthline) to settle.
- **White Owl Native Ancestry Association** — named by Starling as one of the eight core child-and-
  youth-mental-health providers. `whiteowl.ca` resolves to a registrar IP and returns `000`. Same
  treatment: **domain unverified, body not disproved.**
- **KidsAbility School Authority** — a **separate legal entity** from KidsAbility Centre for Child
  Development, funded by the **Ministry of Education** ($4,453,719 FY24-25; $3,766,999 FY23-24). A
  provincially-funded school authority for children with disabilities. KidsAbility itself is already
  in the pool; **this second entity is not**, and a school authority is a different thing to a
  treatment centre. Register-only finding — no site page read for it.
- **Conestoga College** — **$288,883 from MCCSS** in FY24-25 ($379,990 in FY23-24), with `Payment
  Detail: No Value`. MCCSS money to a college is unusual and is very often a developmental-services
  or supported-employment line. Worth one targeted look. Register-only.
- **Woolwich Counselling Centre** (`https://woolwichcounselling.org/` — LOADED-OK 200, 181,150 bytes;
  **519-669-8651**, `info@woolwichcounselling.org`; page-sitemap `lastmod` **2026-08-21**, today).
  Publishes **"ADHD Services"** and **"Music Therapy"** in its own navigation — that ADHD line is a
  genuine disability hook and it serves the **townships**. Quoted offer: *"Try your first session for
  **free** at Woolwich Counselling Centre if you are a resident of **Woolwich or Wellesley
  Township**! This applies to all clients who have no other funding sources."* ⚠ Its MCCSS transfer
  payment **disappears between FY23-24 ($336,593) and FY24-25 ($0)** — an open question about the
  funding route, NOT evidence of closure, since the site was modified today and United Way funds it.
  **Promote to a find once the ADHD Services page itself is read.**
- **oneROOF Youth Services · Argus Residence for Young People · Marillac Place · YW Kitchener-
  Waterloo · Cambridge Shelter Corporation · A Better Tent City · Kind Minds Family Wellness ·
  Crow Shield Lodge · Thrive HIV Prevention & Support (formerly ACCKWA) · Muslim Social Services** —
  all United Way and/or WRCF funded, all Waterloo Region, **none in `data/` and none in the W1 pool**.
  Youth homelessness and shelter bodies routinely carry mental-health and addiction supports, and
  A Better Tent City's OTF grant names *"People living with mental health challenges/ addiction"*
  outright. Not pursued for lack of time; **flagged as the highest-yield remaining shelf.**

---

## EDITS TO CARRIED ROWS
No edit to a carried `data/` row is warranted from this leg. Every body I verified is **absent** from
`data/local_resources.csv` and `data/programs.csv`, not mis-scoped in them. Recorded explicitly so
the orchestrator does not go looking:
- `grep -ic` on `data/local_resources.csv` + `data/programs.csv` returned **0 / 0** for: Lutherwood,
  Starling, Camino, Carizon, Healthcaring, "Kitchener Downtown", here247, "Here 24/7", 437-3247,
  "Hidden Acres", HopeSpring, Thresholds (as an organisation), "School Authority", "Woolwich
  Counsel", "Family Counsel", Conestoga, oneROOF, Argus, Marillac, Interfaith, Shalom, ACCKWA,
  Sanguen, "Local Housing".
- `grep -ic CMHA` returns 7 + 8 hits — **all Halton, Hamilton, Toronto and York.** No Waterloo
  Wellington branch row exists to edit.
- `grep -i "Brain Injury Association" data/local_resources.csv` → the only row is **`loc_hbia`,
  Hamilton.** Again an absence, not a mis-scoped catchment.
- Two **domain corrections** that will bite whoever writes the rows, both quoted both-sides above:
  Brain Injury Association WW is **`biaww.org`**, not `.com`; Thresholds is
  **`thresholdssupports.ca`**, not `thresholdshomes.ca`.
