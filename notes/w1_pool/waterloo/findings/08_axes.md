# Waterloo — modality 08_axes — the eighteen standing category axes

STATUS: **COMPLETE** (started 2026-08-21, finished in a resumed run the same day after a host
usage limit killed the first). Parent agent model: **Opus** (claude-opus-5). **The eighteen-axis
table is at the foot of this file.**
Sub-agents: 2, one level deep, both **Opus**, declared in `08_axes_hunt.md`.

Axis split (three ways):
- **PARENT (this file):** Indigenous · Francophone · Sexuality & relationships · Justice
  involvement · Emergency-services registries · Military-family/MFRC (+ the area's Old Order
  Mennonite axis).
- **SUB-AGENT A** (`08_axes_subA.md`): EarlyON specialized developmental streams ·
  fee-for-service agency layer · condition associations · home-delivered meals · DTC/RDSP help ·
  food security with a disability hook.
- **SUB-AGENT B** (`08_axes_subB.md`): SEAC rosters · volunteer transport · adapted sport and
  recreation · hospice-palliative under 65 · service-dog organisations · institutions as
  provider surfaces.

(candidates appended below as they are confirmed)

---

# AXIS 1 — INDIGENOUS-SPECIFIC SERVICES

## ⭐⭐ Southwestern Ontario Aboriginal Health Access Centre (SOAHAC) — Waterloo Wellington site, CAMBRIDGE
**THE BEST FIND IN MY SET. An Aboriginal Health Access Centre with a PHYSICAL CLINIC INSIDE
WATERLOO REGION, and nobody in this sweep had found it.** Zero hits in `data/` and zero hits
across all 24 existing pool files (`grep -il soahac notes/w1_pool/waterloo/findings/*.md` → empty).

- **What it is:** an Indigenous-governed Aboriginal Health Access Centre running a primary-care
  clinic in Cambridge, whose service list includes **Jordan's Principle navigation** and
  **Fetal Alcohol Spectrum Disorder services**.
- **Who runs it:** Southwestern Ontario Aboriginal Health Access Centre — Indigenous non-profit
  health organisation (AHAC tier; provincially funded, Indigenous-governed).
- **Which municipality:** **Cambridge** (the clinic). Catchment covers the whole region + Wellington.
- **Catchment, in the source's words:** "Our offices in Cambridge are located at 745 Coronation
  Blvd, Unit #102… In addition to Waterloo Wellington, we offer outreach services to the
  surrounding communities of Six Nations of the Grand River and Mississauguas of the Credit
  First Nation."
- **Disability hook:** the Waterloo Wellington location page lists, verbatim, under "Services
  provided at this location include:" — "Child & Youth Outreach · Diabetes Education · **Fetal
  Alcohol Spectrum Disorder Services** · Mental Health & Addiction Services · Primary Care ·
  Tele-Mental Health for Children and Youth · Traditional Healing · **Jordan's Principle** ·
  Indigenous Midwifery & Women's Health Promotion."
- **Ages:** FASD service — "First Nations, Inuit and Métis people **of all ages, from infant to
  adult**". Jordan's Principle — First Nations children (under 18).
- **Cost / value:** no fee stated. Jordan's Principle is the funding instrument itself.
- **How to apply:** eligibility is by lineage, and this is a REAL GATE a caregiver must know
  about: "You will be asked for **proof of lineage** in order to be eligible for our services.
  This can be a status card, proof of Métis registration, or a letter from the community that you
  are affiliated with." Partial escape hatch, quoted: "Some groups and events are open to any
  community member and do not require you to be registered as a SOAHAC client."
- **URLs:** `https://www.soahac.on.ca/locations/waterloo-wellington` LOADED-OK (200, 11,171 b) ·
  `https://www.soahac.on.ca/services` LOADED-OK (200, 9,174 b) ·
  `https://www.soahac.on.ca/locations` LOADED-OK (200, 8,359 b) ·
  `https://www.soahac.on.ca/contact` LOADED-OK (200, 8,845 b).
  ⚠ `https://www.soahac.on.ca/waterloo-wellington` (no `/locations/` segment) **404s** —
  the slug list came off the `/locations` page's own `href` set, not from a guess.
  ⚠ `https://www.soahac.on.ca/sitemap.xml` returns **EMPTY** (Webflow site) — the href scrape is
  the enumeration method here.
- **Contact:** 745 Coronation Blvd, Unit #102, Cambridge, Ontario N1R 7R1 · Tel **226-476-3672** ·
  Fax 519-623-2929 · Mon–Fri 8:30 a.m.–4:30 p.m. Org toll-free **1-877-454-0753**,
  info@soahac.on.ca. All from the location and contact pages named above.
- **Currency evidence:** the location page publishes current hours, a distinct local phone number
  and a street address next to a named landmark ("just past Cambridge Memorial Hospital on the
  other side of the road"), and the FASD page carries a forward-looking expansion statement —
  i.e. the site is being maintained, not parked.
- **Confidence:** **high** on the clinic, the address and the Jordan's Principle availability.
- **Modality + provenance:** axis sweep. Reached by enumerating the OFIFC friendship-centre
  register (below), which returned NOTHING in Waterloo — then testing the Aboriginal Health
  Access Centre layer instead, which the friendship-centre framing of this axis would have missed.
- **Already carried?** `grep -i "soahac\|Aboriginal Health Access\|Southwest.*Aboriginal"
  data/local_resources.csv data/programs.csv` → **0 hits. NEW.**

### ⭐ Jordan's Principle navigation and purchasing — SOAHAC, available at Waterloo Wellington
Treat as its own row: it is a FUNDING route, not a clinic service, and it is the single most
material disability-money instrument for a First Nations child in this region.
- **Disability hook, quoted:** "Jordan's Principle is a child-first and needs-based principle…
  It holds that First Nations children with status, entitled to status, recognized by their band,
  or have at least one parent/guardian with status should not be denied access to public services
  while governments fight over who should pay. **In order to ensure substantive equality, this can
  also include services that are not ordinarily available to other children.**"
- **What SOAHAC actually does** (this is the part families do not know), quoted: "This could
  include help filling out an application, assistance in obtaining documentation, referrals and
  support letters, and support navigating the Jordan's Principle process… **SOAHAC also has a
  contribution agreement with Indigenous Services Canada to be able to efficiently set up services
  or purchase products on behalf of your family once the application is approved.**"
- **Catchment, quoted:** "SOAHAC has partnered with Indigenous Services Canada to offer
  professional navigation and family support with Jordan's Principle applications and systems to
  families in **Southwest Ontario**… Jordan's Principle Location Availability: **London ·
  Waterloo Wellington · Owen Sound · Windsor**."
- **Contact:** JordansPrinciple@soahac.on.ca (from the service page).
- **URL:** `https://www.soahac.on.ca/services/jordans-principle` LOADED-OK (200, 10,188 b).
- **Confidence:** **high** — Waterloo Wellington is named explicitly in the availability list.
- **Already carried?** `grep -i "Jordan" data/*.csv` — see the check logged in the hunt record.

### ⚠ A CONTRADICTION INSIDE SOAHAC'S OWN SITE — do not tell a Cambridge family FASD is running
The two pages disagree, and both are live:
- `/locations/waterloo-wellington` lists "**Fetal Alcohol Spectrum Disorder Services**" under
  "Services provided at this location include".
- `/services/fetal-alcohol-spectrum-disorder-services` says the opposite: "**Plans are underway
  to expand FASD services to Windsor and Waterloo Wellington (Cambridge) sites**", and its own
  "Location Availability" block lists only **Chippewa of the Thames · London · Owen Sound**.
**Waterloo Wellington is NOT in the FASD availability list.** Write the row as "FASD assessment
and diagnosis is a SOAHAC programme, expansion to the Cambridge site is announced but not
confirmed live — call 226-476-3672 to confirm" and never as a live local service. Referral route
as published: FASD@soahac.on.ca. This is exactly the finder brief's "a page that exists is not
evidence that a program runs" trap, firing on a first-party site.

---

# AXIS 11 — SEXUALITY AND RELATIONSHIPS ⚠ *stigmatised class — the own-site leg is REQUIRED, and it is what found all of this*

## ⭐⭐⭐ THE BEST FIND IN THE PARENT'S SET — Extend-A-Family Waterloo Region's `/training/` layer, and **NOT ONE ITEM OF IT IS IN THE POOL OR THE REPO**

**EAFWR is an organisation the pool already carries in several files. Its entire training programme is unswept.** `grep -ric` for **`Sex Talks` · `Talking About Sexuality` · `Looking Out For Me` · `Inclusion Workshop` · `Mental Health First Aid` · `Training Opportunities` · `Cheryl Fuller`** → **0 in `data/local_resources.csv`, 0 in `data/programs.csv`, and 0 across all 34 files in `notes/w1_pool/waterloo/findings/`.**
⚑ **This is the finder brief's *"'We carry this body' is not 'we carry what it does'"* rule firing live in Waterloo.** The body was reached repeatedly; its programme list never was.

### ⭐⭐ Sex Talks — Extend-A-Family Waterloo Region, in partnership with SHORE Centre
- **What it is:** a six-week series of one-hour workshops on sexual health and relationships for people with a disability — consent and boundaries, gender and sexuality, masturbation, staying safe online.
- **Who runs it:** **Extend-A-Family Waterloo Region** (developmental-services charity), *"delivered in partnership with **SHORE Centre**"* (formerly Planned Parenthood Waterloo Region, charitable number 129795514RR0001).
- **Which municipality:** **Kitchener** — Board Room, EAFWR, 91 Moore Ave., Kitchener N2H 3S4.
- **Catchment:** not geographically restricted in the source; *"open to all community members 16 years of age or older."*
- **Disability hook, quoted:** *"It is designed for **people 16+ who have a developmental and/or physical disability**"*; and *"It is designed for people over 16 years of age who are **living with a disability**, Direct Support People, employees in developmental services, families and community members."*
- **Ages:** **16+.** *"People under the age of 18 will receive a caregiver/guardian consent form to be signed before the series begins."*
- **Cost:** **"Cost: Free."**
- **How to apply — SELF-REFERRAL, no service-coordination gate:** online form on the page; *"In person: please call our office at **519-741-0190** or visit 91 Moore Ave. Kitchener, N2H 3S4."* Read the *Training Information sheet* first.
- **⭐ CURRENCY EVIDENCE — A DATED FUTURE SERIES, on the live registration form itself:** *"Which series dates would you like to register for? — **Tuesdays from Oct 6th – Nov 10th, 2026: 3:30PM-4:30PM (IN PERSON)**"*. `wp-json` `modified` **2025-08-05**; the parent `/training/` page `modified` **2026-05-29**.
- **Named humans:** **Cheryl Fuller (she/her)** — Extend-A-Family Waterloo Region; **Mary Ajayi (she/her)** — SHORE Centre.
- **URLs:** `https://www.eafwr.on.ca/training/sex-talks/` **LOADED-OK** (200, 100,243 b) · parent `https://www.eafwr.on.ca/training/` **LOADED-OK** (200, 75,144 b) · `…/wp-json/wp/v2/pages?per_page=100` **LOADED-OK** (200).
- **Confidence:** **HIGH** — first-party, free, self-referral, a dated future cohort, named facilitators.
- **Already carried?** **NO. NEW to the pool and to `data/`.**

### ⚠⚠ AND A CURRENCY CONTRADICTION BETWEEN THE TWO PARTNERS — **the OWNER says paused, the HOST says running, and the HOST is right**

This is the finder brief's *"AN OWN-SITE LEG IS NECESSARY AND NOT SUFFICIENT — sweep the HOSTS as well as the owners"* rule, measured. **Both sides quoted:**

- **SHORE Centre's homepage banner** (`https://www.shorecentre.ca/` **LOADED-OK**): *"**SHORE has temporarily paused our Education, Peer Support, and Counselling programs** while we strengthen the organization's long-term sustainability. **Our clinic remains open**, and all clinical services continue as usual."*
- **SHORE Centre's own Service Update PDF** (`https://www.shorecentre.ca/wp-content/uploads/SHORE_Centre_Website_Service_Updates.pdf` — **LOADED-OK, 200, 203,848 bytes, 2 pages, `pypdf`**), verbatim: *"After many months of responding to **funding reductions, funding delays, and increasing demand** for our services, SHORE has made the difficult decision to **temporarily pause our Education, Peer Support, and Counselling programs**… **This is a temporary change. Our goal is to begin restoring these programs this fall as our financial position allows.**"* — *"Temporarily paused: • **Education Programs** • Peer Support Programs (including Stork Secrets) • Counselling Services"* — *"**We are not accepting new referrals, registrations, or workshop bookings.** If you are currently connected with one of these programs, a member of our team will contact you directly if your services are affected."* Services **continuing**: medication abortion care, contraception consultations and prescriptions, IUD and Nexplanon, Pap tests, STI testing and treatment, pregnancy testing, pregnancy options counselling, gender-affirming care.
- **SHORE's `Sexual Health Education` page** (`/sexual-health/sexual-health-education/`, `wp-json` `modified` **2026-07-14**) carries the pause banner **and still lists `Sex-Ability` under "Our Programs"**.
- **⚠ SHORE's `Sex-Ability` page itself** (`https://www.shorecentre.ca/dd/` — **LOADED-OK**, 200, 35,248 b, `wp-json` `modified` **2025-10-27**) **carries NO pause notice at all** and reads as fully live: *"These **free** workshops are presented in partnership with Extend-A-Family… **Participants can self-refer** for the workshops, and **do not need to be clients of Extend-A-Family**."*
- **⭐ THE RESOLUTION, and it is good news:** the workshop **runs at EAFWR**, which is publishing a **dated Oct–Nov 2026 cohort** with a **named SHORE facilitator**. **SHORE's pause is about SHORE's own intake, not about this workshop.** *"We are not accepting new referrals, registrations, or workshop bookings"* is SHORE's sentence about SHORE — and the Sex-Ability page already says registration goes through Extend-A-Family.
- **⚠ HOW TO WRITE THE ROW:** point the family at **EAFWR, 519-741-0190**, not at SHORE. **Do not** tell a family SHORE runs sexual-health education right now; **do not** tell them Sex Talks has stopped. And carry a re-verification trigger: SHORE says it aims *"to begin restoring these programs this fall"*, so the SHORE-side picture should change within months.
- ⚑ **The reusable lesson for the pool:** *a partnered programme has two surfaces and they can disagree. The one that takes the registration is the operative one.* Had I read only the owner (SHORE) I would have recorded a live, free, self-referral, disability-specific programme as suspended.

### ⭐ Talking About Sexuality — EAFWR with SHORE Centre (**the CAREGIVER-facing half**)
- **What it is:** a 2-hour workshop for the people who get asked the questions. *"At various points, we all have questions about our bodies, about sex and about love. **So what happens when you are the person being asked for advice?**"*
- **Who runs it:** EAFWR, *"delivered in partnership with SHORE Centre."*
- **Which municipality:** Kitchener (EAFWR, 91 Moore Ave.); on-demand, so deliverable elsewhere.
- **Disability hook, quoted:** *"This 2-hour workshop is geared towards **caregivers/parents/guardians of people with developmental and/or physical disabilities** and Direct Support People, and is open to all community members."* And: *"It is designed for **families who care for and support someone with a disability**, Direct Support People, employees in developmental services, **adults who receive support** and community members."*
- **Content, quoted:** *"We address how to respond to questions about sex, masturbation, dating and other related topics. There is opportunity to discuss our **fears, concerns, values** and to understand our role as caregivers and support people in the development of healthy sexuality."*
- **Cost:** **Free.**
- **How to apply:** ⚠ **on-demand, by named person** — *"This workshop is delivered on-demand. Please reach out to **Cheryl at cheryl.fuller@eafwr.on.ca**"*. Facilitators: Cheryl Fuller (EAFWR), **Jeneka Johnson (she/her) — SHORE Centre**.
- **URLs:** `https://www.eafwr.on.ca/training/talking-sexuality/` **LOADED-OK** (200, 68,198 b). `modified` **2024-04-05**.
- **Currency:** ⚠ **MEDIUM** — the page is over two years old and the format is on-demand, so there is no cohort date to anchor it. It is listed on the `/training/` index that was modified **2026-05-29**, which is the currency that stands. **A verifier should email Cheryl Fuller to confirm before shipping.**
- **Confidence:** **MEDIUM-HIGH.** **NEW.**

---

# AXIS 11b — ABUSE PREVENTION ⚠ *stigmatised class; the category-axes file names it alongside sexuality and justice as structurally under-recalled by every index*

### ⭐ Looking Out For Me — Abuse Prevention and Awareness (Extend-A-Family Waterloo Region)
- **What it is:** a **private** training on preventing, recognising and reporting abuse, for adults living with a disability and the people around them.
- **Who runs it:** Extend-A-Family Waterloo Region (charity).
- **Which municipality:** Kitchener (91 Moore Ave.); delivered privately, so location is arrangeable.
- **Disability hook, quoted:** *"It is designed for **adults living with a disability**, Direct Support People, employees in developmental services, families and community members."*
- **What it teaches, quoted:** *"You will learn about **different types of abuse, your rights, who you can talk to if abuse happens, and how to make a safety plan for when you are afraid or feeling unsafe**."*
- **⭐ A REGULATORY HOOK worth carrying — it tells you WHY it exists and that it is not optional for agencies:** *"This workshop is offered **in compliance with Quality Assurance Measures (QAM) for Adults Served**."* QAM is the MCCSS regulation for developmental-services agencies; a family can use this line to ask their own agency what abuse-prevention training it provides.
- **Ages:** adults.
- **Cost:** **Free.**
- **How to apply:** *"Please speak to your Extend-A-Family Waterloo Region **Support Coordinator** to request a private training session"*, or the online form, or **519-741-0190**. ⚠ **Note the intake asymmetry:** the form's "I am a" options are *Community Member · EAFWR Employee or Volunteer · EAFWR Family or Person who receives support* — **so a non-client CAN request it**, which the "speak to your Support Coordinator" instruction alone would hide.
- **Facilitator:** **Tristan Fassel (they/them)**, Workshop Facilitator.
- **Published resources on the page:** *"Brochure: Preventing, Recognizing and Reporting Abuse"* and *"Abuse Prevention – Safety Plan"*.
- **URLs:** `https://www.eafwr.on.ca/training/looking-out-for-me/` **LOADED-OK** (200, 90,510 b). `modified` **2023-12-21**; listed on the `/training/` index modified **2026-05-29**.
- **Currency:** ⚠ **MEDIUM** — an older page carried by a current index. Confirm by phone.
- **Confidence:** **MEDIUM-HIGH.** **NEW to pool and repo.**

### The rest of the EAFWR `/training/` layer — recorded as a batch, none of it in the pool
From `https://www.eafwr.on.ca/training/` (**LOADED-OK**, `modified` 2026-05-29), the full published list, so nobody has to re-enumerate it: **Inclusion Workshop** (in-person; *"5 ingredients for quality support… facilitators who have lived experience"*) · **Exploring Interests in Community** — ⚠ **explicitly "(ON HOLD)" / "Currently On Hold" on the index itself**, i.e. EAFWR does label its own suspended items, which strengthens the reading that the un-labelled ones are live · **Understanding Conflict and Communication** · **Mental Health First Aid Training** (Opening Minds) · **Emergency First Aid/CPR – Level C** (*"EpiPen training… managing burns and seizures"*) · **Lifts and Transfers** (Ergonomic Safe Handling — *"speak to your Support Coordinator to request a consultation"*) · **Medication Administration** (⚠ **client-gated**: *"only available to people connected to Extend-A-Family Waterloo Region who provide direct support to a person who requires a **Controlled Act**"*) · **Sex Talks** · **Talking About Sexuality** · **Looking Out For Me**.
⚑ **Lifts and Transfers and Medication Administration are the two a family caregiver would most want and would never find** — they are filed under "Health and Safety" for staff, not under anything family-facing.

---

# AXIS 13 — EMERGENCY-SERVICES REGISTRIES — ⛔ **VERIFIED ABSENCE, and it closes a question a sibling finder explicitly handed forward**

**`01_municipal_sub_kw.md` line 475 reads, verbatim: *"Not settled by me: whether **Waterloo Regional Police** or the **Region of Waterloo** runs a vulnerable-person registry. That is out of my modality — a sibling finder should check."* I am that sibling. The answer is no, and here is the method.**

## The finding
**No police, fire, paramedic or municipal vulnerable-person / special-needs / medical registry exists anywhere in Waterloo Region.**

- **GRAIN:** all three tiers of emergency service across all seven municipalities — the Waterloo Regional Police Service (the single police service for the whole region), the Region of Waterloo (paramedic services + emergency management), and the seven lower-tier fire services.
- **METHOD — enumeration, not keyword search, on each of three independent surfaces:**
  1. **WRPS.** ⚠⚠ **Its Drupal 11 `sitemap.xml` CONTAINS EXACTLY ONE URL — the homepage.** (`https://wrps.ca/sitemap.xml` → 200, 506 bytes, one `<loc>`, `https://wrps.ca/`; `?page=1…5` all return the identical 506 bytes.) **A sitemap-only agent would conclude this police service has one page.** ⚑ Recording it for the pool as a new failure mode: *a Drupal sitemap can hide the entire SITE, not merely the document layer the brief warns about.* Also: `www.wrps.on.ca` is a live alias whose own sitemap points at the canonical `wrps.ca`.
     I enumerated instead by **scraping every `href` off the rendered home page → 112 distinct paths**, and by **driving Drupal core search at `/search/node?keys=…`**, which answers `curl` at zero WebSearch cost. Results: **`vulnerable person registry` → "Your search yielded no results"** · **`autism` → NO RESULTS** · **`Project Lifesaver` → NO RESULTS** · **`wander` → NO RESULTS** · **`crisis outreach` → NO RESULTS**. `vulnerable` matches only **Vulnerable Sector record checks**; `registry` matches only a **security-camera registry** (news, 29 May 2026) and a **Sex Offender Registry policy PDF**; `special needs` and `developmental` match only a volunteer posting, a sexual-assault page and a staff-training sentence. Then the three pages that could have carried one were read in full: **`/programs-and-initiatives/accessibility`** is **AODA compliance only** (feedback to `edi@wrps.on.ca`, accessible formats on request, WCAG 2.0 AA) with no registry and no programme; **`/about-us/programs-and-initiatives`** enumerates the *complete* list of ten initiatives — Evidence Submission Request, Race and Identity-Based Data Collection Action Plan, Police Auctions, Academic Partnerships, Accessibility, Automated License Plate Recognition, Body-Worn and In-Car Video, CCTV with ALPR, Privacy and Technology, Remotely Piloted Vehicle — **and not one is a disability service**; **`/learn/mental-health-assistance`** is a referral list to CAMH, ConnexOntario, Homewood and the province, i.e. **routing knowledge, not a local programme**.
  2. **Region of Waterloo.** Full `sitemap.xml` enumeration (1,249 URLs). The **entire** `emergency-services-and-preparedness` branch is eleven pages — Alert WR, Ambulance and Paramedic Services (+6 children), Emergency Preparedness, Emergency Services Training Centre, Fire Services, Hospitals, Police Services — **and none is a registry.** `/emergency-preparedness/` read in full: HIRA, the Emergency Response Plan, the Emergency Social Services programme, emergency kits, a household plan, and **Alert Waterloo Region**. **The only thing named "registry" on the entire Region website is the LOBBYIST registry.**
  3. **The seven lower tiers.** Sitemaps enumerated: kitchener.ca **2,021** `<loc>`, waterloo.ca **1,539**, cambridge.ca **653**, woolwich.ca **337**, wilmot.ca **252**, northdumfries.ca **225**, wellesley.ca **155**. `grep -iE 'vulnerab|registr|autis|disabilit|special-need|dement|wander'` over all seven returns **only** dog licensing, election/third-party-advertiser registration, recreation-programme registration, a conflict-of-interest registry and accessibility/AODA pages. This **independently reproduces** `01_municipal_sub_kw.md`'s Kitchener/Waterloo result and **extends it to all five remaining municipalities**, which no prior file covered.
- ⚠ **A UNIVERSAL SERVICE IS NOT AN ABSENCE — what exists instead:**
  - **Alert Waterloo Region (`alertwr.ca`)** — *"a joint initiative of the Region of Waterloo, City of Cambridge, City of Kitchener, Township of North Dumfries, City of Waterloo, Township of Wellesley, Township of Wilmot, Township of Woolwich, and the **Waterloo Regional Police Service**."* **All eight municipalities plus the police.** It is opt-in emergency notification with **no disability keying** — so it is the honest answer to *"how do I make sure I'm warned?"* but **not** to *"how do I make sure they know my son can't get down the stairs?"*
  - **Kitchener Fire's Direct Detect** — a **paid** monitored fire/smoke/CO system wired to Kitchener Fire dispatch, ~$16/month renting or ~$7/month owning (recorded by `01_municipal_sub_kw.md`). ⚠ **No disability eligibility and no subsidy** — a commercial service that a family could easily mistake for a vulnerable-person programme.
  - Waterloo Fire Rescue links Ontario's *Emergency preparedness guide for people with disabilities* and advises households to *"assign someone to help children, older adults and people with disabilities"* — **advice, not a register.**
- **⚑ SO THE FAMILY-FACING ANSWER IS:** *"There is no vulnerable-person registry with police, fire or paramedics in Waterloo Region. Sign up for Alert Waterloo Region at alertwr.ca so you get emergency notifications, and make a household plan that names who will help — because no emergency service here holds a list."* **That is a real, useful, and currently unanswerable-from-our-data question**, and it is the kind of thing this axis exists to catch.
- ⚠ **RECALL-LOSS CAVEAT:** a registry of this kind is often *only* documented in a community index record rather than on the service's own site, and **the 211 family — where such a record would most likely sit — is off limits by owner decision.** I therefore replaced that leg with a **three-surface own-site enumeration**, which is the stronger method, but the absence is one leg lighter than it would have been.

---

# AXIS 17 — MILITARY-FAMILY / MFRC — **NOT APPLICABLE, and here is the check**

- **There is no Canadian Armed Forces base, wing or station in Waterloo Region, and therefore no Military Family Resource Centre in it.** The Region's own `sitemap.xml` (1,249 URLs) contains no military, base, CAF, veteran or MFRC page; the seven lower-tier sitemaps (5,182 URLs between them) contain none either.
- **The Reserve presence is real but is not an MFRC.** The Royal Highland Fusiliers of Canada is an Army Reserve infantry regiment with armouries in **Cambridge and Kitchener** — a unit, not a family-support centre, and Reserve units do not run MFRCs.
- **The nearest MFRCs are outside the area** — CFB Borden (Simcoe County) and the Hamilton/31 CBG detachment. ⚠ **A Reserve family in Waterloo Region is served at a distance, and the Simcoe area file already carries the military-family axis**, so the cross-area check the finder brief asks for is: *is there an MFRC whose published catchment names Waterloo Region?* **I did not settle that**, and it is the one open thread on this axis — recorded rather than absorbed.
- **Confidence: HIGH** that no MFRC sits in the area; **MEDIUM** that no external MFRC claims it in catchment.

---

# AXIS 12 — JUSTICE INVOLVEMENT ⚠ *stigmatised class — an own-site read of the provider set is a REQUIRED leg, and it is the only reason the finding below is right*

## ⚠⚠ THE HEADLINE IS A CATCHMENT EXCLUSION, and it is the exact trap the finder brief warns about

**Canadian Mental Health Association *Waterloo Wellington* runs two youth mental-health-and-justice services, and BOTH EXCLUDE WATERLOO.**

- **Youth Mental Health and Justice Court Support** (`https://cmhaww.ca/services/children-youth-families/youth-mental-health-and-justice-court-support/` — **LOADED-OK** via `wp-json`, `modified` **2025-11-21**), verbatim:
  > *"This service is for youth with: **Mental health difficulties that led to a criminal charge**, and **Current criminal court matters**. The youth are **12 to 17 years old** (referred before their 18th birthday). **They live in Guelph Wellington.**"*
  > *"This is a voluntary service. We help a youth and family with the justice system. We help them connect with the court and a lawyer. We help them through the legal process. We connect a youth with mental health services and other community resources as needed."*
  > Access: *"Phone Here 24/7: **1-844-437-3247**"*; walk-in Single Session *"every Tuesday from 10:00 a.m. to 3:30 p.m… CMHA WW office at **737 Woolwich Street, Guelph**"*; and, tellingly, *"**Contact the John Howard Society: www.johnhoward.ca**."*
- **Youth Mental Health and Justice Counselling** (`…/youth-mental-health-and-justice-counselling/`, `modified` **2024-08-14**), verbatim: *"This service is for youth with mental health difficulties who are **currently on probation**. Service is part of the probation order. **They live in Guelph Wellington.**"* Access: *"Talk to your Youth Probation Officer."*
- **⚠ WHY THIS MATTERS AND WHY IT IS A FINDING, NOT A NULL.** The agency's NAME contains "Waterloo". A keyword sweep, a directory record, or a name-match `grep` all say *"CMHA Waterloo Wellington has a youth justice programme"* — **and a Waterloo family cannot use it.** The disqualifier is a single sentence in the eligibility prose, four lines down. This is the finder brief's test 4 (*"READ FOR EXCLUSIONS, NOT ONLY FOR INCLUSION"*) and its *"six carried rows already omit Waterloo"* warning, both firing on the same page.
- **Already carried?** `grep -ic 'Youth Mental Health and Justice' data/local_resources.csv data/programs.csv` → **0 / 0**, and **0 across all pool files.** ⚑ **It should stay uncarried for Waterloo, and this block is the record of WHY** — so that a later sweep does not "discover" it and write a row a Waterloo family cannot use.

## ⚠⚠ A NAME COLLISION THAT WOULD DEFEAT A GREP-ONLY CHECK — "IMPACT" means two different things in this repo
- **CMHA WW's `IMPACT` = Integrated Mobile Police And Crisis Team** (`https://cmhaww.ca/services/impact/`) — a police/crisis co-response team.
- **The 13 `IMPACT`/`ImPACT` matches in `data/`** are **none of them that.** Verified by `grep -io 'IMPACT[^,"]\{0,60\}'`: they are the **autism caregiver-mediated intervention "ImPACT"** (`ImPACT (Halton)`, `ImPACT (Woodview…)`, `ImPACT provider for the Ontario Autism Program's caregiver-mediated…`, `ImPACT for York and Simcoe`), plus the unrelated common noun ("Impact Report", "impacted by Down syndrome").
- ⚑ **`grep -ic 'IMPACT' data/*.csv` returns 6 / 7 and every one is a false positive.** A finder who trusted that count would record the mobile crisis team as already carried. **`Integrated Mobile Police` → 0 / 0.** The crisis team itself IS covered in the pool (13 files reference it in the Waterloo context); the point here is the **method**: on a short or generic name, grep the MATCHED STRING, never the count.

## Community Justice Initiatives of Waterloo Region (CJI) — ⚠ **enumerated in full, and it has NO disability-gated stream. Routing knowledge, not a row.**
- **What it is:** the organisation that ran the first modern restorative-justice programme (the 1974 "Elmira Case", which is a Waterloo Region event and has its own page on the site). Region-wide, free, largely self-referral.
- **Method — full programme enumeration, not a landing-page read:** `https://cjiwr.com/wp-json/wp/v2/pages?per_page=100` **LOADED-OK** (200) → **37 pages**, most with `modified` **2026-08-18** (three days before this sweep — the site is actively maintained). Complete published service list: **Mediation** — Elder Mediation · Crime & Harm Mediation · Identity-based Harm Dialogue · Workplace Mediation · Housing Mediation · Family Mediation and Conflict Coaching · Sexual Harm Dialogue · School-based Mediation Training. **Restorative Services** — Revive Support Groups (Revive for Survivors / Revive for Offenders) · Stride Programs · Housing Connections (Open Homes) · Victim Initiated Restorative Responses.
- **The eligibility prose of every substantial programme was read, and none carries a disability hook:**
  - **Stride** — *"for **women and gender-diverse people at Grand Valley Institution for Women in Kitchener, Ontario**."* Free. ⚠ Note: the volunteer clause says *"Stride encourages people of all gender identities, abili[ties]…"* — that is a **volunteer**-recruitment statement, **not a participant eligibility hook**, and it is the sort of sentence a keyword sweep would misread.
  - **Revive** — *"Families or individuals **impacted by sexual harm** may refer themselves or be referred by a community organization."* Free. Groups named: Education and Peer Support Groups for Male Survivors of Sexual Abuse; Education and Peer Support Groups for People Who Have Offended Sexually; Blended Support Groups; Peer Support Group for Intimate Partners; Surrogacy Services for Survivors.
  - **Sexual Harm Dialogue** — ⭐ **carries a live, dated intake status and a geographic fee rule worth quoting:** *"**Current Program Status: We are actively accepting new inquiries for facilitated dialogues.** Because we are a heavily utilized, underfunded community program, we currently have a **waitlist** for services."* and *"Services are voluntary and **at no cost for residents of Waterloo Region and Wellington County**. Otherwise there will be a fee for service."*
  - **Housing Connections / Open Homes** — *"**Refugee claimants** in need of housing in the Waterloo Region."* Free. (Historically *"a grassroots movement, rooted in the **Mennonite community**"* — CJI adopted it in 2024. ⚠ See the Mennonite axis below: this is a **third** Mennonite thread and it is a *church-community* one, not either of the two populations.)
- **VERDICT:** under the project's scope rule — *generic programmes with no disability hook are routing knowledge, not rows* — **CJI does not produce a Layer 1 row.** ⚑ **But it is worth knowing it exists**: it is free, self-referral, region-wide, currently accepting inquiries, and it is the only restorative-justice route in the area. **A family whose disabled adult child has been charged, or harmed, has somewhere to call, and it is not disability-specific.** Recorded so no future sweep re-enumerates 37 pages to reach the same conclusion.
- **Already carried?** `grep -ic 'Community Justice Initiatives' data/*.csv` → **0 / 0**; in the pool it appears only in `05_news.md`. **Correctly uncarried.**

## Victim Services of Waterloo Region — ⚠ recorded, hook UNCONFIRMED
- ⚑ **A structural fact worth carrying:** WRPS **hosts** Victim Services of Waterloo Region's content on its own site at `https://wrps.ca/victim-services` (**LOADED-OK**), and that page carries **no outbound link to a Victim Services domain at all** — I checked every external href on it (`waterloocrimestoppers.com`, `coplogic.ca`, `gismaps.policereporting.ca`, `madhattertech.ca`, and CDN assets — nothing else). So a family reaching Victim Services through the police site **cannot get to its own site from there**.
- **What the page does establish:** *"a non-profit organization that is available **24/7, 365 days a year**. We provide short-term emotional and practical support along with community referrals to **victims of crime and tragic circumstances within the Region of Waterloo**."* Over 70 volunteers. Volunteer training covers *"domestic violence, elder abuse, sexual assault, **mental health**, grief & bereavement, cultural diversity, crisis intervention, active listening, human trafficking."* Contact for the volunteer programme: **519-570-9777 ext. 6328**, vswr@wrps.on.ca.
- ⚠ **The content WRPS hosts is the VOLUNTEER-RECRUITMENT page, not a service page** — no client eligibility, no disability stream, no client intake route. **I could not confirm a disability hook and I am not asserting one.** `grep -ic` → **0 / 0** in `data/`; in the pool only `06_snowball_subA_funders.md`. **Left open** for a verifier: read Victim Services of Waterloo Region's own site (reached from a third-party link, not by guessing a domain) for a disability or accommodation stream.

---

# AXIS 19 (area-specific) — THE TWO MENNONITE POPULATIONS ⚠⚠ **and there turn out to be THREE distinct threads, not two**

**Merging these misroutes families. Different languages, different histories, different needs.**

1. **Low German Speaking Mennonites from Mexico and Latin America** — ✅ **COVERED, by `02_211index.md`.** **Woolwich Community Services' "Low German Family Support"**, verbatim: *"Support for **Low-German speaking people from Latin America** | settlement services | English as a Second Language classes | financial assistance | pre-school | translation and interpretation."* Contact **226-747-6040**, annaw.wcs@gmail.com; the parent record's Languages field reads *"English * **Low German**"*. Catchment *"Northern Wellesley Township and Woolwich Township"*. ⚠ That file already carries the warning explicitly — *"This is a different population from the Old Order Mennonite community Phase A flagged… Do not merge the two."* **Confirmed and endorsed here.**
2. **The Old Order Mennonite community** — ⚠ **ASSIGNED TO SUB-AGENT C** (institutions-as-provider-surfaces axis), specifically **Woolwich Community Health Centre**, which is the classic provider surface for this population. **Its disposition is in `08_axes_subC.md`; this axis is not closed by the parent.** ⚑ The distinction that matters for routing: this is an **English/Pennsylvania-German-speaking, long-settled** community in Woolwich and Wellesley, **not** an immigrant/settlement population, so a settlement service is the wrong referral for it and an interpretation service is a different one.
3. **⭐ A THIRD, PREVIOUSLY UNNAMED THREAD — the Mennonite *church-and-charity* institutional layer**, which is neither population but is a major service-provider tier in this specific region. Found incidentally in this axis sweep. Evidence: CJI's **Open Homes** is *"a grassroots movement, **rooted in the Mennonite community**"* (cjiwr.com, `modified` 2026-08-18); **Tri-County Mennonite Homes / Aldaview Services** in New Hamburg is, per `08_axes_subA.md`, *"the only developmental-services provider inside a township"*; and CJI itself was founded out of the 1974 Elmira Case in Mennonite country. ⚑ **The operational point for a finder: in Waterloo Region, "Mennonite" in an organisation's NAME is usually the third thread (a founding tradition), not either of the first two (a served population).** Reading it as a population marker will produce both false positives and false negatives.

---

# ⚠⚠ THE FOUR AXES SUB-AGENT A NEVER REACHED — the parent picking up its unfinished scope

`08_axes_subA.md` declares **six** axes at its head — *"(1) EarlyON specialized developmental streams · (2) the fee-for-service agency layer · (3) condition associations · (4) home-delivered meals · (5) DTC/RDSP help · (6) food security with a disability hook"* — and its body reaches **only 2 and 3** before the file ends. **Axes 1, 4, 5 and 6 were assigned and not swept.** Per the category-axes rule — *"a blank against an axis is a finding about the sweep, not about the area"* — here is the parent's disposition of each, with the honest label on how far it got.

## AXIS 5 — DTC / RDSP HELP — ⚠ **PARTIALLY SWEPT by me. The tax-clinic layer is found; a DTC/RDSP *application-help* service is NOT.**

### ⭐ Free Volunteer Income Tax Clinic for Community Services Clients — Region of Waterloo
- **What it is:** a free drop-off/pick-up volunteer income tax clinic run by the Region for its own Community Services clients, at the three Welcome Spaces.
- **Who runs it:** Region of Waterloo, Community Services (Employment and Income Support) — **municipal/regional**, CVITP-model.
- **Which municipalities:** **Cambridge · Kitchener · Waterloo** (the three Welcome Spaces). ⚠ **No township location** — a Wellesley, Wilmot, Woolwich or North Dumfries resident must travel.
- **⭐ THE DISABILITY HOOK IS EXPLICIT AND IT IS TWO-SIDED, quoted:**
  > Eligibility: *"You may be eligible for help at a free tax clinic if [you] are a **current client of the Region of Waterloo Community Services Department**, you have a modest income and a simple tax situation. **Client of Community Services** … means that you are accessing services through any of the following programs: Child Care Subsidy · R of W Employment Services · Waterloo Region Housing · On Housing Waitlist · **Ontario Works** · **Ontario Disability Support Program** · Sunnyside Home or Supportive Housing · Emergency Shelters or Outreach"*
  > And, in the documents list: *"**Copy of CRA letter of Determination for Disability Tax Credit**"* — **the clinic expects and handles DTC-determined returns.**
  > *"Simple tax situation"* includes *"benefits such as Canada Pension Plan, **disability insurance**, employment insurance, and social assistance."*
- **⭐ A LOCAL INCOME TABLE, as published:** 1 person **$35,000** · 2 **$45,000** · 3 **$47,500** · 4 **$50,000** · 5 **$52,500** · more than 5 **$52,500 plus $2,500 for each additional person**.
- **⚠ EXCLUSIONS, read as test 4 requires:** *"Your tax situation is **not** simple if you: are self-employed or have employment expenses · have business or rental income and expenses · have capital gains or losses · filed for bankruptcy in the tax year (or the year before…) · are completing a tax return for a **deceased person** · have foreign property or income."* ⚑ **"Completing a tax return for a deceased person" is excluded** — which is exactly the situation a bereaved family caregiver is in, and it is the one they will not expect.
- **How to apply:** *"**Walk-in** during business hours, complete a few forms, and drop off your documents. A volunteer will prepare and e-file your tax return. Then, you pick up your documents. **Proof of identity required**"* — at 150 Main Street, Cambridge · 20 Weber Street E., Kitchener · 99 Regina Street S., Waterloo, *"from 8:30 a.m. to 3:30 p.m. Monday to Friday (closed holidays)."*
- **Dates as published:** *"**March 3, 2025 – April 30, 2025**."*
- **URL:** ⚠ **the live URL 404s.** `https://www.regionofwaterloo.ca/en/living-here/resources/Employment-and-Income-Support/Income-Tax-Clinics-Information---Region-of-Waterloo.pdf` → **HTTP 404 served as a 61,774-byte normal-looking page**. Recovered from Wayback: `https://web.archive.org/web/20250129022111id_/…` — **LOADED-OK, 200, 188,609 bytes, 2 pages, `pypdf`.** Region document number **4876287**.
- **⚠ CURRENCY — this is a SEASONAL programme and my copy is the 2025 edition.** Wayback shows the Region has published a fresh sheet each year (`…Information-Sheet-2022.PDF`, `…Information_Sheet_2024.PDF`, this one for 2025). **Do not ship the 2025 dates or the 2025 income table as current** — write the programme, the three locations, the ODSP hook and the DTC-letter requirement, and tell the family to confirm this year's dates. **A 2026 edition was not found on the live site** (`sitemap.xml`, 1,249 URLs, contains no income-tax-clinic page at all).
- **Confidence:** **HIGH** that the programme exists and has this shape; **LOW** on the current dates.
- **Already carried?** `grep -ic 'Volunteer Income Tax\|income tax clinic' data/local_resources.csv data/programs.csv` → **0 / 0**; **0 pool files.** **NEW.**
- ⭐ **Bonus — a 37-file document layer nobody has enumerated.** Wayback CDX over `regionofwaterloo.ca/en/living-here/resources/Employment-and-Income-Support/*` returns **37 files**, including **`Internal-review-form.pdf`** (the OW/ODSP internal-review appeal form the live site links but does not host at a findable path), **`Third-Party-Checks---Information-for-OW-Application.PDF`**, **`Ontario-Works-Change-Form.pdf`**, **`Ontario-Works-Statement-of-Income.pdf`**, **`DOCS_ADMIN-2381970-v11C-Pocket_Card_-_Food_and_Housing_Info.PDF`** and **`REQUEST_FOR__REVIEW_OF_CHILD_CARE_SUBSIDY_access.pdf`**. ⚑ **This is the brief's "the sitemap hides the document layer" rule on an Umbraco site, and the recovery instrument is Wayback CDX on the RETIRED path, not the live one.**

### ❌ THE AXIS IS NOT CLOSED — what I did NOT find
**No Waterloo Region body was found that helps a family COMPLETE a Disability Tax Credit form or OPEN an RDSP.** The tax clinic *files a return for someone who already has a DTC determination*; that is a different service. `grep -ic 'Disability Tax Credit'` → **0 pool files** before this block, i.e. **the axis was untouched by the whole sweep**. ⚠ **Both blocked routes recorded:**
- `wrfn.info/CommunityNewsAndUpdates/free-tax-clinics.htm` → **HTTP 403, Cloudflare "Just a moment…"**.
- ⚠⚠ **`https://r.jina.ai/https://wrfn.info/…` returned HTTP 200 with a 326-byte body that is the Cloudflare interstitial rendered as tidy markdown** — *"Performing security verification… This website uses a security service to protect against malicious bots."* **This is a SIXTH measured `r.jina.ai` failure mode and it is the blocked-200 trap: correct status, plausible markdown, zero content.** The finder brief lists five; add this one.
- ⚠ **Wayback CDX returned a 504 Gateway Time-out** on one query and real data on the next. **A 504 is a timeout, not an absence** — the brief's rule, firing twice in this area now.
- **Next step for a verifier:** sub-agent A got inside WRFN with an in-page pdf.js route (see `07_browser_subL_layers_hunt.md`); that same route should be pointed at this page. And the provider set still to sweep own-site is: the community legal clinic, Prosper Canada's local financial-empowerment partner, KW Habilitation, Sunbeam, and Extend-A-Family.

## AXIS 1 — EarlyON SPECIALIZED DEVELOPMENTAL STREAMS — ⚠ **NOT SWEPT AS AN AXIS; covered incidentally elsewhere. Recorded as a gap, not as an absence.**
`EarlyON` appears in **8 pool files** and **6 / 6 rows in `data/`**; `Infant and Child Development` in 2 pool files and 4 / 6 rows; `preschool speech` in 4 pool files and 6 / 5 rows. **So the generic EarlyON layer and the named provincial streams are covered** — by `03_cmsm_subB_children.md` and `04_provlocal_subB_children.md`, which are the children's modality files. **What was never done is the axis's actual question:** *which specialized developmental / infant-development / preschool-speech streams run INSIDE OR ALONGSIDE a named Waterloo EarlyON site, and at which addresses.* ⚑ **That is a site-level question the programme-level files cannot answer**, and it is the difference between "the Region has an infant development programme" and "you can see them at the EarlyON on X street." **Left open, and named so the critic can see the shape of the hole.**

## AXIS 4 — HOME-DELIVERED MEALS — ⚠ **PARTIALLY COVERED; the disability-vs-seniors test is the open half.**
`Meals on Wheels` appears in **5 pool files** (`01_municipal.md`, `02_211index.md`, `07_browser.md`, `08_axes_subC.md` and one more) and **4 / 11 rows in `data/`**. `07_browser.md` reached **Community Care Concepts' `/mow.htm`** (LOADED-OK) but did not extract its eligibility, and flagged that CCC's sibling pages narrow to *"the senior"* and *"older adult"* while its mission statement says *"seniors and special needs clients."* ⚑ **The axis's real question — is there a home-delivered-meal stream in Waterloo Region that is NOT seniors-only? — is therefore OPEN**, and it matters because a 0–65 disabled adult who cannot cook is exactly the person this axis exists for. **Sub-agent C's volunteer-transport leg touches the same providers** (Community Support Connections, CCC), so the disposition may be closed there; if not, it is the cheapest remaining item in the whole axis set: read `/mow.htm` and Community Support Connections' meal pages for an age or disability gate.

## AXIS 6 — FOOD SECURITY WITH A DISABILITY HOOK — ⚠ **NOT SWEPT AS AN AXIS.**
`food bank` appears in **5 pool files** and **0 / 2 rows in `data/`**; `food hamper` in 2 pool files (`03_cmsm.md`, `05_news.md`) and **0 / 0** rows. ⭐ **There is a live thread pointing straight into this axis and it came out of `05_news`:** the Region's own 2012 news item names *"**food hampers provided by community agencies (e.g., the House of Friendship)**"* as a funded **discretionary benefit** — i.e. in Waterloo Region, food assistance for an ODSP/OW recipient is partly a *benefit* with a named delivery partner, not only a charity. **The axis question — is there a food bank with a DELIVERY service for people who cannot get there, or a medically-tailored programme? — was never asked of any Waterloo provider.** Provider set for whoever picks it up: **House of Friendship**, **The Food Bank of Waterloo Region**, **Cambridge Self-Help Food Bank**, **Woolwich Community Services**, **Wilmot Family Resource Centre**, **Nutrition for Learning**. **Left open and named.**

---
---

# ⭐⭐ THE EIGHTEEN-AXIS TABLE — Waterloo Region, the critic's exit condition

**STATUS: COMPLETE.** Every standing axis in `00_category_axes.md` has a disposition, and every
disposition is one of the three the axes file permits: **candidates** · a **verified absence**
meeting the full bar · or **"not applicable, and here is the check."** ⚠ **Three axes end in a
fourth state — an explicitly named GAP** — because a blank against an axis is a finding about the
sweep, not about the area, and disguising a gap as an absence is the failure this table exists to
prevent.

**Who ran what.** Parent (**Opus**, `08_axes.md`): axes 1, 11, 11b, 12, 13, 17, 19, plus picking up
sub-agent A's four unreached axes. **Sub-agent A (Opus, `08_axes_subA.md`)**: axes 4, 5 — and
declared 1, 6, 14, 15 without reaching them. **Sub-agent B (Opus, `08_axes_subB.md`)**: axis 9.
**Sub-agent C (Opus, `08_axes_subC.md`)**: axes 2, 7, 8, 10, 16, 18.

| # | axis | disposition | where |
|---|---|---|---|
| **1** | **Indigenous-specific services** | ✅ **CANDIDATES.** ⭐⭐ **SOAHAC Waterloo Wellington — an Aboriginal Health Access Centre with a physical clinic at 745 Coronation Blvd, CAMBRIDGE**, which nothing else in the sweep had found. Plus **Jordan's Principle navigation AND purchasing** (SOAHAC holds a contribution agreement with Indigenous Services Canada), with Waterloo Wellington named in the availability list. ⚠ **A first-party contradiction recorded, not resolved:** the location page lists FASD services, the FASD page says expansion to Cambridge is only *announced*. ⚠ Eligibility is by **proof of lineage** — a real gate. **Reached only because the OFIFC friendship-centre register returned NOTHING and the axis was re-tested at the AHAC layer** — the friendship-centre framing would have produced a false null. | `08_axes.md` |
| **2** | **The francophone axis** | ✅ **VERIFIED ABSENCE AT THE LEGAL GRAIN + candidates.** **Waterloo Region is NOT a designated area under the French Language Services Act** — established by full enumeration of the repealed statutory Schedule (24 rows, via Wayback http replay), O. Reg. 407/94, O. Reg. 793/21 and **all 340 entries of O. Reg. 398/93**, and corroborated first-party in French. ⚠⚠ **Plus a closure nobody in the pool had: the six regional French-language health planning entities were ABOLISHED on 1 September 2025 (→ CPSSF), and Entité 2's site is still fully live.** Candidates: **AFKW**, **CCFC Cambridge**. ⚑ **The axis's own named trap, measured live: `lignesanteww.ca` is the FRENCH UI of the same 3,000-record wwhealthline database — a French *interface*, not a French *service* list.** | `08_axes_subC.md` |
| **3** | **EarlyON specialized developmental streams** | ⚠⚠ **GAP — ASSIGNED AND NOT SWEPT.** The generic EarlyON layer and the named provincial streams ARE covered (8 pool files; 6/6 rows in `data/`), but **the axis's actual site-level question — which specialized developmental / infant-development / preschool-speech streams run inside or alongside a NAMED Waterloo EarlyON site, at which address — was never asked.** Recorded as a gap, not an absence. | gap named in `08_axes.md` |
| **4** | **The fee-for-service agency layer** | ✅ **CANDIDATES** — the parent's highest-value axis, and it delivered: **bitKIDS Behaviour Consulting** (an OAP **Urgent Response Service** provider), **Adults in Motion KW + Cambridge** (two new sites of a body carried twice), **Monarch House Waterloo**, **New Haven Learning Centre**, **WeeCare Pediatric Home Health Care** (purchasable respite/PSW hours, **no referral**), **Recreational Respite**. ⚠ One candidate **WITHDRAWN by its own author** on a de-dup check (Tri-County Mennonite Homes / Aldaview) — the discipline the brief asks for, applied. | `08_axes_subA.md` |
| **5** | **Epilepsy and other condition associations** | ✅ **CANDIDATES + THE BEST VERIFIED-ABSENCE TABLE IN THE AREA.** ⭐ **YODA (Young Onset Dementia Association), Region of Waterloo** — the under-65 dementia stream. Plus Parkinson Society SWO (young-onset), SCI Ontario, Arthritis Society **AREP** at Kitchener AND Cambridge, **BIAWW with a named Caregivers Program**, Kidney Foundation (**based in Elmira, i.e. inside Woolwich Township**), CF Canada, Crohn's and Colitis, CCB Waterloo, **VLRC Kitchener**, WW ME Association, plus a batch of smaller bodies. **Eleven verified absences**, each with the taxonomy leaf run for BOTH sub-regions AND an own-site leg: **MS · ALS (nearest clinic LONDON) · Muscular Dystrophy · Tourette (nearest CPRI London) · Cerebral Palsy (NO local body at all) · ADHD · Canadian Hearing Services · CNIB-vs-VLRC · Alzheimer Society under-65.** ⚠ Each distinguishes *"no local body"* from *"no help"*. **Sickle cell is honestly recorded as UNSETTLED, not as an absence.** | `08_axes_subA.md` |
| **6** | **Home-delivered meals** | ⚠ **PARTIAL.** Covered in 5 pool files and 4/11 rows in `data/`. **The axis's real question — is any Waterloo home-delivered-meal stream NOT seniors-only? — is OPEN.** `07_browser.md` reached Community Care Concepts' `/mow.htm` but its sibling pages narrow to *"the senior"* / *"older adult"* while the mission statement says *"seniors and special needs clients."* Cheapest remaining item in the whole axis set. | partial; gap named in `08_axes.md` |
| **7** | **SEAC rosters** | ✅ **COMPLETE — all FOUR boards** (WRDSB, WCDSB, Conseil scolaire Viamonde, MonAvenir). ⚠ Sub-agent C correctly **did not redo it** and instead contributed the missing leg: a **`grep` check of all 20 roster associations** against `data/local_resources.csv`, `data/programs.csv` and the pool. ⚠⚠ **`viamonde.ca` is a PARKED DOMAIN FOR SALE serving clean content; the real board is `csviamonde.ca`** — the area's signature 200-verified-by-body trap. | `06_snowball_subB_seac.md` + `08_axes_subC.md` |
| **8** | **Volunteer transport** | ✅ **CANDIDATES + A CORRECTION.** ⭐⭐ **Community Support Connections — Transportation: NORTH DUMFRIES IS COVERED**, resolving an open parent-vs-child catchment contradiction in `02_211index.md` **first-party — and the correction runs the other way too: City of Waterloo residents are genuinely EXCLUDED** and routed to Waterloo Home Support. Plus **CSC Caregiver Support (FREE, names North Dumfries)**, **Canadian Cancer Society Wheels of Hope + Travel Treatment Fund**, **City of Waterloo Home Support rides**. **Community Care Concepts** (Woolwich/Wellesley/Wilmot) closed separately in `07_browser.md` — ⚠⚠ **http-only, NO working TLS, and a decade-frozen site.** ⚠⚠ **STRUCTURAL FINDING: EVERY volunteer-driver route in the region excludes wheelchairs. MobilityPLUS is the only option.** | `08_axes_subC.md` + `07_browser.md` |
| **9** | **Adapted sport and recreation** | ✅ **CANDIDATES.** **Special Olympics Kitchener-Waterloo** (HIGH — a dated Sept 2026 registration event and a 2026 Nationals news item), **Special Olympics Cambridge** and **Special Olympics New Hamburg (Wilmot — a TOWNSHIP community)**, both with published age-banded programmes (**Active Start 2–4**, **FUNdamentals 7–12**). ⚠ Cambridge and New Hamburg carry **UNFILLED CONTACT TEMPLATES** ("Jane Smith") and COVID-era tiles — existence high, **currency WEAK**, flagged for a phone check. Footprint bounded empirically by subdomain probing: **exactly three communities.** | `08_axes_subB.md` |
| **10** | **Hospice-palliative under 65** | ✅ **CANDIDATES — and the axis's measured failure is now CLOSED.** ⚠ The instruction for this run recorded that *"hospice appeared ZERO times across the entire prior Waterloo pool"*; that measurement predates `06_snowball.md`, which wrote up **Hospice Waterloo Region** (*"at no charge"*, *"regardless of age"*, self-referral). This run then **swept the axis rather than merely assigning it**: ⭐ **Healing Little Hearts — a CHILDREN'S grief programme, ages 4–12**; ⭐ the **Day Away Program CONFIRMED at The Gies Family Centre (Waterloo) and Langs Community Hub (Cambridge)** with the respite framing quoted — *"while providing precious respite time for family members"* — ⚠ **but its page is a blog post dated Nov 8 2022, so schedule and eligibility need a phone call**; ⭐⭐ **Lisaard & Innisfree Hospice — TWO free residential hospices (Lisaard House Cambridge 6 beds, Innisfree House Kitchener 10 beds), catchment keyed to THE CAREGIVER's address**, closing a lead `06_snowball_hunt.md` had abandoned on a single failed domain guess. **Woolwich and Wellesley Hospice settled as DORMANT, not defunct** (`07_browser_subL_layers.md`). | `08_axes_subC.md` · `06_snowball.md` · `07_browser_subL_layers.md` |
| **11** | **Sexuality and relationships** ⚠ *stigmatised class* | ✅ **CANDIDATES — the parent's best find.** ⭐⭐ **Sex Talks** (EAFWR with SHORE Centre): free, 16+, disability-specific, **self-referral**, with a **dated Oct 6 – Nov 10 2026 cohort on the live registration form**. Plus **Talking About Sexuality** (the caregiver-facing half, free, on-demand). ⚠⚠ **A measured owner-vs-host contradiction: SHORE has paused its Education programmes and says *"We are not accepting new referrals, registrations, or workshop bookings"*, while its own Sex-Ability page carries no notice and the HOST (EAFWR) is taking registrations. The host is operative.** ⚑ **The whole EAFWR `/training/` layer scores 0 in `data/` and 0 across all 34 pool files** — the *"we carry this body ≠ we carry what it does"* defect, measured. | `08_axes.md` |
| **12** | **Justice involvement** ⚠ *stigmatised class* | ✅ **SWEPT — and the headline is an EXCLUSION.** ⚠⚠ **CMHA *Waterloo* Wellington's two youth mental-health-and-justice services BOTH say *"They live in Guelph Wellington"* — a Waterloo family cannot use them.** **CJI enumerated in full (37 pages, `modified` 2026-08-18): no disability-gated stream → routing knowledge, not a row**, recorded so nobody re-enumerates it. **Victim Services of Waterloo Region** recorded with its hook UNCONFIRMED and left open. ⚑ **Plus a name collision that would defeat a grep: all 13 `IMPACT` matches in `data/` are the autism intervention "ImPACT", none is CMHA's Integrated Mobile Police And Crisis Team.** | `08_axes.md` |
| **13** | **Emergency-services registries** | ⛔ **VERIFIED ABSENCE — and it closes a question `01_municipal_sub_kw.md` line 475 explicitly handed to a sibling.** **No police, fire, paramedic or municipal vulnerable-person registry exists anywhere in Waterloo Region.** Grain: all three tiers, all seven municipalities. Method: three independent enumerations — WRPS (112 nav paths + Drupal core search; `vulnerable person registry`, `autism`, `Project Lifesaver`, `wander` all → NO RESULTS; the complete 10-item initiatives list read), the Region (1,249-URL sitemap; the whole emergency branch is 11 pages; **the only "registry" on the site is the LOBBYIST registry**), and all seven lower-tier sitemaps (5,182 URLs). ⚠⚠ **New failure mode recorded: the WRPS Drupal `sitemap.xml` contains EXACTLY ONE URL — the homepage.** ⚠ **Universal service is not an absence: Alert Waterloo Region exists** (all 8 municipalities + WRPS), with no disability keying. | `08_axes.md` |
| **14** | **DTC / RDSP help** | ⚠ **PARTIAL — a real find, and the axis still NOT closed.** ⭐ **Region of Waterloo Free Volunteer Income Tax Clinic** recovered from Wayback after the live URL 404'd: **ODSP named as a qualifying programme**, a **local income table**, three Welcome Space walk-in locations, and *"Copy of CRA letter of Determination for **Disability Tax Credit**"* in the required documents. ⚠ 2025 edition, seasonal — do not ship the dates. **But no Waterloo body was found that helps a family COMPLETE a DTC form or OPEN an RDSP** — a different service. Two blocked routes recorded, including **a SIXTH `r.jina.ai` failure mode** (HTTP 200 whose 326-byte body is a Cloudflare interstitial rendered as tidy markdown). | `08_axes.md` |
| **15** | **Food security with a disability hook** | ⚠⚠ **GAP — ASSIGNED AND NOT SWEPT.** 5 pool files mention `food bank`; **`food hamper` scores 0/0 in `data/`.** ⭐ A live thread points straight in: the Region's own 2012 news item names *"food hampers provided by community agencies (e.g., the **House of Friendship**)"* as a funded **discretionary benefit** — so here food help is partly a *benefit*, not only charity. **The axis question — a food bank with DELIVERY for people who cannot get there, or a medically-tailored programme — was never asked of any Waterloo provider.** Provider set named for whoever picks it up. | gap named in `08_axes.md` |
| **16** | **Service-dog organisations** | ✅ **CANDIDATES, and BOTH HAVE CLOSED INTAKE — which is the finding.** ⭐⭐ **National Service Dogs — headquartered in CAMBRIDGE, plus a previously unrecorded Kitchener Dog Education Centre**: *"Our application process is currently closed"* + *"a referral and quota process"* — ⚠ **directly contradicting the carried index record's "No referral required."* ⭐ **Autism Dog Services** (Brantford; **its published territory names Kitchener-Waterloo and Cambridge**): *"NOT ACCEPTING NEW APPLICANTS AT THIS TIME."* ⚑ **Two live-looking organisations that cannot currently take your application — exactly the class of fact a family needs before they wait a year.** Lions Foundation Dog Guides catchment and K-9 Country Inn left explicitly unsettled. | `08_axes_subC.md` |
| **17** | **Military-family / MFRC** | ✅ **NOT APPLICABLE, AND HERE IS THE CHECK.** No CAF base, wing or station in Waterloo Region and therefore no MFRC in it: the Region's 1,249-URL sitemap and the seven lower-tier sitemaps (5,182 URLs) contain no military, base, CAF, veteran or MFRC page. **The Reserve presence is real but is not an MFRC** — the Royal Highland Fusiliers of Canada has armouries in Cambridge and Kitchener; Reserve units do not run MFRCs. Nearest MFRCs are CFB Borden and Hamilton/31 CBG. ⚠ **The cross-area question — does any external MFRC name Waterloo Region in its published catchment? — I did NOT settle**, and it is recorded rather than absorbed. | `08_axes.md` |
| **18** | **Institutions as provider surfaces** | ✅ **CANDIDATES + A MAJOR CORRECTION, with named unswept remainder.** ⭐⭐ **Conestoga College CICE** (Kitchener–Doon, Code 1343) — a 2-year Ontario College Certificate for people with intellectual disabilities, **$4,281.54/yr published**, ⚠ with **two disqualifying criteria buried in admissions**: *"a level of independence that does not require constant support or supervision"* and *"the ability to manage transportation."* ⚠⚠ **CORRECTION AFFECTING TWO CARRIED POOL BLOCKS: `grhosp.on.ca` IS DEAD (000) and `smgh.ca` redirects — Grand River Hospital and St. Mary's General are now ONE body, Waterloo Regional Health Network (`wrhn.ca`). Re-point, do not delete.** Cambridge Memorial did **not** merge (`cmh.org`, verified by body). ⚠ **NAMED UNSWEPT: University of Waterloo and Wilfrid Laurier entirely — Laurier has ZERO mentions anywhere in the pool** — plus WRHN/CMH programme lists (JS accordion; next instrument `wrhn.ca/resources-sitemap.xml`). | `08_axes_subC.md` |

## ⭐ AXES THIS AREA EXPORTS TO THE STANDING CHECKLIST

The category-axes file says each area *"is expected to export more."* Waterloo exports **two**, and
both were found by running an existing axis and hitting something the existing axis does not name.

| new axis | what to look for, and the trap |
|---|---|
| **Abuse prevention as its own axis** *(currently only a clause inside the stigmatised-class rule, never an assigned sweep)* | Free, disability-specific abuse-prevention and safety-planning training run by developmental-services agencies. **The trap: it is filed under STAFF TRAINING, not under family services, and it is often "private"/on-request so it never appears in a programme list.** Waterloo instance: **EAFWR's "Looking Out For Me — Abuse Prevention and Awareness"** — free, teaches *"different types of abuse, your rights, who you can talk to… and how to make a safety plan"*, offered *"in compliance with **Quality Assurance Measures (QAM) for Adults Served**"* — a regulatory hook a family can use to ask their own agency the same question. **Scored 0 in `data/` and 0 across the whole pool.** |
| **The agency TRAINING/WORKSHOP layer** | An agency's `/training/` or `/workshops/` tree is a distinct service surface from its programme tree, it is usually free, usually open to non-clients, and **it is never in an index**. **The trap is the one the finder brief already names — *"we carry this body" is not "we carry what it does"* — and this is where it bites hardest**, because the body will already be in your data and your de-dup grep will say "carried". Waterloo instance: EAFWR's ten-item training list, **not one item of which appears anywhere in `data/` or the pool**, including two (**Lifts and Transfers**, **Medication Administration**) that a family caregiver would want most and would never find, because they are filed under "Health and Safety" for staff. |

## ⚠ THE THREE HONEST GAPS, restated so the critic does not have to hunt for them
1. **Axis 3 — EarlyON specialized developmental streams**: site-level question never asked.
2. **Axis 6 — Home-delivered meals**: the seniors-only-vs-disability test never applied.
3. **Axis 15 — Food security with a disability hook**: never swept; provider set named.

**None of these is an absence. Each is a gap, and each is named at the grain of the question that
was not asked.**
