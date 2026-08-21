# 06 SNOWBALL — SUB-AGENT B (health / mental health / rehab agency snowball) — Niagara, Ontario
Status: **COMPLETE** (written early per brief; re-saved four times during the run)
Model: claude-opus-5. No sub-agents spawned (forbidden by task).
Started 2026-08-21.

**How to read this file.** Every block says which of the two kinds it is:
- **(a) NEW ORGANISATION** — a body named on a bigger agency's resource/partner page that no
  earlier Niagara pass reported.
- **(b) NEW PROGRAM INSIDE A REPORTED AGENCY** — the agency is already reported *as a body* by an
  earlier pass; what is new here is a named, referrable programme with quoted eligibility.

---

# CANDIDATES (six-test bar met)

## (b) Pathstone Mental Health — THE PROGRAM SET, with age gates and fees

**Provenance:** the agency was already reported as a BODY by `03_cmsm.md` (line 1233) and
`02_211index.md`. What follows is new: the **26-item programme list**, pulled from the WordPress
custom post type `wp-json/wp/v2/service?per_page=100` (200, 9,397 bytes, real JSON bodies — not a
nav-only render). Earlier passes reached the agency and its site addresses; none reached this list.
**Domain correction for the tree: `pathstone.ca` does NOT resolve (curl exit 6 / HTTP 000). The
live domain is `pathstonementalhealth.ca` (HTTP 200, 63,242 bytes).**

- **Already carried?** `grep -ic` on `data/local_resources.csv` + `data/programs.csv`: **0 hits**
  for Pathstone, and **0 hits** for every programme name below (`Fear Busters`, `Taming Sneaky`,
  `Live-In Treatment`, `Family Support Provider`, `TAPP`, `Niagara Youth Court`, `Horse Sense`,
  `Agnihotri`). `Circle of Security` has 1 hit in `programs.csv` but not as a Niagara row.

### (b1) Family Support Provider Program (FSP) ⭐ — the caregiver-facing one
- **What it is:** a non-clinical peer navigator, staffed by a parent with lived experience of
  Niagara's child/youth mental-health system, assigned to a family to reduce caregiver strain.
- **Who runs it:** Pathstone Mental Health (charity; MCCSS/MoH-funded lead agency).
- **Municipalities:** Niagara region-wide (sites in St. Catharines, Thorold, Welland, Niagara Falls).
- **Catchment (source's words):** "children, youth, and families in the Niagara region."
- **Disability hook (quoted):** *"The Family Support Provider (FSP) plays a crucial role in
  improving access to services and enhancing the capacity of families dealing with mental illness in
  their children and youth. This position, filled by a family member with lived experience in child
  and youth mental health services in Niagara, provides peer-level understanding and functional
  support, not clinical intervention."* And: *"Its primary goal is to reduce caregiver strain by
  working with families to identify and address stressors."*
- **⚠ Exclusion read, not just inclusion:** the page states it explicitly — *"The FSP program is not
  clinical."* It is **not** a therapy route and cannot substitute for one.
- **Ages:** child/youth (Pathstone's mandate is 0–18 across the site).
- **Cost:** not published on this page; all Pathstone core services are publicly funded.
- **How to apply:** via Pathstone's single point of access — 905-688-6850, or the "Access Mental
  Health Support" route on the site. Crisis line **1-800-263-4944**.
- **URLs:** `https://pathstonementalhealth.ca/service/family-support-provider-program/` **LOADED-OK**
  (via the REST body); parent `https://pathstonementalhealth.ca/services/` **LOADED-OK**.
- **Contact:** 905-688-6850; Branscombe Centre, 1338 Fourth Ave., St. Catharines L2S 0G1 (address
  from `03_cmsm.md`, corroborated by `/contact/`).
- **Currency evidence:** `modified` **2025-10-31** on the REST record.
- **Confidence:** HIGH — first-party, dated, eligibility prose quoted.
- **Modality:** agency snowball → wp-json CPT enumeration. No WebSearch used.

### (b2) Live In Treatment Services (LITS) — Rotary House, NIAGARA FALLS
- **What it is:** residential (live-on-site) intensive mental-health treatment for youth.
- **Quoted:** *"Our Live-In Treatment Services (LITS) program, located at Rotary House in Niagara
  Falls, is an intensive treatment model where youth live on-site and engage in mental health
  goal-related treatment."*
- **Site:** Rotary House, 6432 Thorold Stone Rd., Niagara Falls L2J 1B3.
- **URL:** `https://pathstonementalhealth.ca/service/lits/` **LOADED-OK** (REST body). Modified 2024-01-23.
- **Confidence:** HIGH. **Already carried?** 0 hits.

### (b3) Day Treatment ⭐ — and this is a NOT-REGION-WIDE fact
- **What it is:** treatment delivered inside specialised classrooms, replacing regular school.
- **Quoted, and this is the catchment detail no regional page states:** *"For children up to Grade 8,
  classes are held at our Mountainview site or **two community schools**, while youth from Grade 9 to
  12 attend classrooms at **six different secondary schools throughout Niagara**. The program
  duration is tailored to individual treatment needs, generally spanning one school year."*
- **Disability hook (quoted):** *"clients facing challenges with mental health that may be
  exacerbated by trauma demonstrated by behavioural and/or social-emotional lagging skills, and
  potentially, learning areas that hinder academic progress and socialization within the school
  setting."*
- **Ages:** Grade-banded — up to Grade 8 at Mountainview (Thorold/Welland), Grades 9–12 at six
  secondary schools.
- **URL:** `https://pathstonementalhealth.ca/service/day-treatment/` **LOADED-OK**, modified 2025-09-29.
- **Confidence:** HIGH. **Already carried?** 0 hits.

### (b4) Outreach Services — three intensive IN-HOME programmes, 12–20 weeks
- **Quoted:** *"Outreach Services includes our 3 intensive in-home counselling programs… Intensive
  in-home programs provide children, youth and caregivers support within thier [sic] home and
  community. Services may take the form of consultation, caregiver mitigated support and coaching,
  counselling, therapy, and/or behaviour management… **Duration is 12-20 weeks.**"*
- **URL:** `https://pathstonementalhealth.ca/service/outreach-services/` **LOADED-OK**, mod 2025-09-29.
- **Confidence:** HIGH. **Already carried?** 0 hits.

### (b5) High Risk Suicidal and High Risk Violence — ⚠ REFERRAL IS NOT SELF-REFERRAL
- **Quoted:** *"The High Risk program serves children and youth identified at an elevated risk of
  suicide and/or harm to others. **Typically referred by community partners including hospitals,
  schools, police, or child welfare**, these youth receive intensive, individualized services."*
- **This is the exclusion read:** a family cannot walk into this one; the route is through an
  institution. That is the routing answer a caregiver needs.
- **URL:** `https://pathstonementalhealth.ca/service/high-risk/` **LOADED-OK**, mod 2025-10-14.
- **Confidence:** HIGH. **Already carried?** 0 hits.

### (b6) The named clinics/groups — every one has a HARD AGE BAND (this is the useful part)
All **LOADED-OK** from the same REST enumeration; every quote is verbatim.

| Programme | Age band as published | Diagnosis / hook, quoted |
|---|---|---|
| **Taming Sneaky Fears** | "children aged 4-7" | "identified with **anxiety and/or selective mutism**"; nine weeks, CBT |
| **Fear Busters** | "children and youth ages 8-12" | anxiety; 6 sessions + 2 family follow-ups, CBT |
| **Level Up** | "ages 13-17" | anxiety; mirrors Fear Busters |
| **VENT (Validation, Empathy, Nurturing Techniques)** | "family members of children aged **4-10**" | ⭐ "**diagnosed with ADHD**" — a diagnosis-gated programme; 3 weeks |
| **STAR (Strategies, Teaching and Relationships)** | "family members of children aged 4-10" | "demonstrating externalizing behaviours"; 3 weeks |
| **Collaborative Problem Solving (CPS)** | "children and youth ages 11-17" | challenging behaviour; six sessions |
| **Infant and Young Child Mental Health Clinic (Circle of Security Parenting Program)** | "children aged **0-3**", "designed for **adults only**" | attachment; eight weeks |
| **Creative Kids and Families** | "children ages 4-7" | "who have experienced **early trauma, including pre-verbal trauma**"; 2 + 10 family sessions |
| **Individual Counselling and Therapy** | "children from **4-6** years of age **and their families**" | "identified as needing behaviour-focused counselling, for example, Cognitive Behaviour Therapy (CBT), Attachment, Regulation and Competency (ARC)" |
| **Lifestyle Wellness Clinic** | "families of children **0-12** years of age" | ⭐ "**Families can self-refer to attend this clinic**" — the only self-referral route named on the whole services surface. 4 in-person sessions + telephone coaching. Run "in partnership with Dr. Agnihotri" |
| **Sexualized Treatment Outpatient Program (STOP)** | children/youth | "exhibiting sexual behaviour problems or who have been charged with a sexual offence" |
| **TAPP-C Fire Involved Program** | "available to children and youth **prior to their 18th birthday**" | fire-setting; "the mental health portion of the Arson Prevention Program for Children (TAPP-C) as developed by the Centre for Addictions and Mental Health in Toronto" |
| **Youth Mental Health Court Work – EIP** | youth in the youth criminal justice system | "present with **mental health, addictions and/or developmental issues**" |

- **Confidence:** HIGH on every row — REST bodies, first-party, `modified` dates 2024-01 to 2026-04.
- **Already carried?** 0 hits for each name in `data/`.

### (b7) ⭐ THE TWO PAID PATHSTONE PROGRAMMES — a published fee, which is rare
- **Divorce and Separation Workshop for Children: Ages 8-11 and 12-16** — *"**Cost: $30 Per child**.
  To register call **905-688-6850 x 258**."* Limited to 10 per date. Dated session list runs
  Oct 30 → Jun 25 (mod 2025-09-30).
- **Divorce and Separation – New Beginnings Workshop for Adults** — *"**Cost: $30**… Workshops run
  virtually from 6-8pm."* Dated list runs **2025 – October 21, November 18, December 16; 2026 –
  January 20, February 17, March 17, April 21, May 19, June 16**. That dated 2026 list is itself the
  currency evidence for the whole Pathstone surface.
- **Supervised Parenting Time Niagara (SPTN)** — has its own **published fee schedule** at
  `https://pathstonementalhealth.ca/sptn-fees/` and application at `/sptn-application/`.
  ⚠ **Scope call: I am NOT proposing SPTN as a candidate** — it is a family-court supervision
  service with no disability hook in its eligibility prose. Recorded so a later pass does not
  re-chase it.
- **URLs:** `/service/divorce-and-separation-children/`, `/service/divorce-separation/` — both
  **LOADED-OK**. **Already carried?** 0 hits.

---

## (a) NEW ORGANISATIONS named on Pathstone's own resource page

Source: `https://pathstonementalhealth.ca/resource/helpful-internal-external-resources/`
**LOADED-OK** via `wp-json/wp/v2/resource` (200, 3,462 bytes), modified **2024-01-24**.
⚠ **Currency caveat: 2024-01-24 is the page's own `modified` date, so this list is ~19 months
stale as a directory.** Each body below is therefore chased to its OWN site before being called a
candidate; the ones I could not chase are in LEADS, not here.

## (a) ⭐⭐ Family Mental Health Support Network of Niagara (FSN) — THE BEST FIND OF THIS LEG
**Kind: (a) NEW ORGANISATION.** Named on **Niagara Health's** own mental-health partner directory,
under the heading "Family Support Niagara". **0 grep hits in `data/local_resources.csv`,
`data/programs.csv`, AND 0 hits in every one of the 19 prior Niagara findings files.** Nothing in
this sweep had reached it.

- **What it is:** a small Niagara charity that runs **free** education workshops and support groups
  **for the caregiver**, not the patient — the family member of someone with serious mental illness.
- **Who runs it:** Family Mental Health Support Network of Niagara (charity). *"The Family Mental
  Health Support Network of Niagara was born out of the passion and vision of five compassionate
  local families."*
- **Which municipalities:** Niagara region-wide; programmes are on **Zoom** plus walking groups at
  changing Niagara Region trail locations, so no municipality is excluded by travel.
- **Catchment (source's words):** Niagara Health's directory — *"provides mental health education
  and support groups for **Niagara families** who have a family member (older teenager or adult)
  dealing with a serious mental health problem and/or co-occurring disorder."* Own site: *"Supporting
  Niagara's Families since 1996"* / *"Serving Niagara since 1996."*
- **Disability hook (quoted):** *"We provide free workshops to help caregivers understand mental
  illness, treatments, and available mental health services in Niagara."* And the 9-week workshop:
  *"tailored specifically for caregivers, offers a comprehensive exploration of mental health issues,
  mental disorders, and substance abuse… insights into various conditions, including **anxiety,
  depression, bipolar disorder, and schizophrenia**. The program also covers an introduction to
  CBT/DBT techniques, suicide awareness, and essential communication skills."*
- **⚠ The exclusion read:** the client is the **family member**, and the ill relative must be an
  *"older teenager or adult."* A parent of a young child is **not** this service's population —
  that is Pathstone. Stated by Niagara Health, not by FSN's own site.
- **Ages:** not gated for the caregiver; the ill relative is "older teenager or adult."
- **Cost:** *"All workshops are free. Registration is required."* (Niagara Health directory.)
- **How to apply:** self-register per programme on the site; **905-894-6808**;
  `contact@familysupportniagara.com`.
- **Named programmes, all first-party, all currently open:**
  - **"Understanding Psychosis and Psychotic Disorders for Caregivers"** — *"New Webinar! …
    Registration Now Open!"*
  - **9-Week Coping Skills Workshop** — *"Starting **Wednesday, September 10th at 7:00 PM on
    Zoom**."* ⚠ **Internal inconsistency in the source:** the heading says nine weeks, the body says
    *"Over **seven** weeks."* Flagging it rather than picking one.
  - **Mindfulness & Meditation Practice Group** — *"Every Monday at 7:00 PM on Zoom."*
  - **Weekly Nature Walking Group** — *"Saturdays at 10:30 AM | Locations change weekly"*;
    *"Our walks support recovery and help develop coping skills."*
  - **Forest Bathing** — *"Stay tuned for the registration link, coming soon!"* (not yet open).
  - A **Counselling** page exists in the nav (terms not read this pass — see LEADS).
- **URLs:** `https://www.familysupportniagara.com/` **LOADED-OK** (Squarespace, real body);
  parent that named it, `https://www.niagarahealth.on.ca/site/mental-health-community-partners`
  **LOADED-OK** (11,181 bytes, real body).
- **Contact:** 905-894-6808 (from the Niagara Health directory);
  `contact@familysupportniagara.com` and Facebook `/FamilySupportNiagara` (from its own site).
- **Currency evidence:** *"Starting **Wednesday, September 10th**"* — a forward-dated 2026 session,
  the strongest currency artifact available. Second: the psychosis webinar is announced as newly open.
- **Confidence:** **HIGH.** Independently verifiable (named by Niagara Health, a body that is not
  itself), both URLs loaded by body, catchment stated, disability hook quoted, contact published,
  dated forward session.
- **Modality + provenance:** agency snowball — Niagara Health sitemap (`/site/sitemap`, 2,994 URLs)
  → the un-navigated page `/site/mental-health-community-partners` → FSN's own site. **No WebSearch.**
- **Already carried?** `grep -ic` on both CSVs: **0 / 0**. `grep -il` across
  `notes/w1_pool/niagara/findings/*.md`: **0 files**.

---

## (a) ⭐ Mental Health and Addictions Access Line (Niagara) — the ADULT front door
**Kind: (a) NEW ORGANISATION / system entity.** The `Access Line` string does hit
`data/local_resources.csv` once and `01_municipal_sub_east.md` — **but the carried rows are
`loc_yssn_streamlined_access` (York) and `loc_intac_hamilton` (Hamilton), not Niagara.** Verified by
reading the rows, per the catchment-check rule.

- **What it is:** one 24/7 number that is the single door into adult mental-health and addiction
  services across Niagara, with a warm transfer and a follow-up loop.
- **Who runs it:** operated through CMHA Niagara's number (`1-866-550-5205`, the same line as COAST
  and Safe Beds), published by **Niagara Health** as a partnership.
- **Catchment / eligibility (quoted verbatim):**
  - *"First point of access to mental health and addictions services in Niagara"*
  - *"Telephone support available 24/7 for information and a warm transfer to services"*
  - *"Available for anyone **16 and older** looking for services **for themselves or a loved one**"*
  - *"**In partnership with 16 mental health and addictions local service providers**"*
  - *"The Access line **follows up with agencies after each transfer** to ensure connection to service"*
- **⭐ Why this matters for a caregiver:** "for themselves **or a loved one**" — the line is
  explicitly open to the family member, not only the patient. That is rare and is exactly the
  routing fact a caregiver needs.
- **Ages:** 16+. Under 16 routes to Pathstone (1-800-263-4944).
- **Cost:** free.
- **How to apply:** call **1-866-550-5205 – Press 2**.
- **URL:** `https://www.niagarahealth.on.ca/site/mental-health-community-partners` **LOADED-OK**.
- **Currency evidence:** the same page carries a news item dated **Aug 21st, 2026** (today) in its
  live footer block.
- **Confidence:** HIGH.
- **Already carried?** Niagara: **0**. (Hits are York + Hamilton rows — checked, not assumed.)

---

## (a) ⭐ Distress Centre Niagara — FOUR SEPARATE LINES, ONE PER GROUP OF MUNICIPALITIES
**Kind: (a) NEW ORGANISATION.** 0 hits in `data/`; the string "Distress Centre" appears once in
`04_provlocal.md` but no candidate block exists for it.

- **What it is:** the region's 24/7 volunteer-answered crisis and distress line.
- **⭐ The finding no regional page states:** it is **not one number**. Niagara Health publishes four,
  each keyed to named municipalities:
  | Line | Municipalities, in the source's words |
  |---|---|
  | **905-688-3711** | "St. Catharines, Niagara Falls and Area" |
  | **905-734-1212** | "Port Colborne, Wainfleet and Area" |
  | **905-382-0689** | "Fort Erie and Area" |
  | **905-563-6674** | "Grimsby, West Lincoln" |
- **⚠⚠ TWO FIRST-PARTY SOURCES DISAGREE ON WHERE *WELLAND* GOES.** Niagara Health's directory
  assigns 905-734-1212 to *"Port Colborne, Wainfleet and Area"* with no mention of Welland.
  **CASON's April-2026 Community Resources PDF** assigns the same number to *"Welland, Port
  Colborne, Wainfleet"* and assigns *"Niagara Falls, St. Catharines"* to 905-688-3711.
  **Neither source names Thorold, Lincoln, Pelham or Niagara-on-the-Lake at all** — those four
  municipalities fall into an unnamed "and Area." A caregiver in Thorold cannot tell which line is
  theirs. **This is a real gap, not a transcription error on my part** — both texts are quoted above.
- **Disability hook:** *"Provides 24/7 free, confidential telephone crisis support and intervention
  for anyone in the Niagara Region."* Mental-health crisis support; no diagnosis gate.
- **Ages:** none published.
- **Cost:** free.
- **URLs:** `https://www.niagarahealth.on.ca/site/mental-health-community-partners` **LOADED-OK**;
  own site `https://www.distresscentreniagara.com/` **LOADED-OK** (15,640 bytes, HubSpot CMS — it
  surfaces only the St. Catharines number 905.688.3711 in its header, which is itself the point:
  **the org's own front page does not publish the other three lines**).
- **Currency evidence:** the CASON directory carrying the same four numbers is dated **April 2026**
  (`/wp-content/uploads/2026/04/Community-Resources.pdf`), and Niagara Health's page is live today.
- **Confidence:** HIGH on the four numbers (two independent first-party sources agree on three of
  four); **MEDIUM on Welland's assignment** — flagged, not resolved.
- **Already carried?** 0 / 0.

---

## (b) CMHA Niagara — three programmes with quoted eligibility
**Kind: (b).** CMHA Niagara is reported as a body by earlier passes (`02_211index.md` has its Real
Work Program). These three programmes are not.
⚠ **Domain note for the tree: `cmhaniagara.ca` is NOT the live host — it is `niagara.cmha.ca`
(HTTP 200).** The site is WordPress and `wp-json/wp/v2/pages?per_page=100` returns **52 real page
records** (its `program` custom post type exists but returns **`n=0`** — an empty CPT, so the
programmes live on ordinary pages).

### (b1) SafeBeds — short-term residential, and it is NOT a hospital bed
- **Quoted:** *"SafeBeds offers an alternative to hospitalization for individuals with a mental
  illness experiencing a crisis and unable to stay in their current living situation. SafeBeds is a
  **voluntary, non-medical facility** providing services 24/7… The **average stay at SafeBeds is 3
  to 5 days**."*
- **⚠ Exclusions, quoted:** *"To access this program, individuals must be **16 years or older** and
  in a **self-identified** crisis. They must be **agreeable to the facility and program rules** and
  to working on recovery focused goals. They must present **no health or safety risks to themselves
  or others**."* — i.e. a person in active danger is explicitly **outside** this programme.
- **What you get:** *"crisis support, counselling, coping strategies, safety planning and recovery
  planning… basic living needs including meals, clothing and personal care items during their stay."*
- **How to apply:** `1-866-550-5205 ext 2` (from the CASON April-2026 directory).
- **URL:** `https://niagara.cmha.ca/safe-beds/` **LOADED-OK** (real body). Page `modified`
  **2022-09-28** per wp-json — ⚠ **the page itself is four years stale**; currency comes from the
  April-2026 CASON directory listing it as live, not from the page.
- **Confidence:** MEDIUM-HIGH (content HIGH, page-currency WEAK, corroborated by a 2026 directory).
- **Already carried?** `Safe Beds` hits 4 rows in `local_resources.csv` — **all other areas**, none Niagara.

### (b2) COAST — Crisis Outreach & Support Team (CMHA Niagara)
- **Quoted (CASON directory, April 2026):** *"24/7 immediate telephone counselling, **on-site crisis
  & outreach intervention** as needed. **For ages 16+.** Call: 1-866-550-5205."*
- **Already carried?** `COAST` hits `prog_coast_hamilton` and `loc_coast_halton` — **Hamilton and
  Halton. COAST Niagara is new.** Checked by reading both rows, not by the string.
- **Confidence:** MEDIUM — the quote is from a partner's directory, and I did not find a dedicated
  first-party COAST page on `niagara.cmha.ca` in the 52-page wp-json enumeration. **Verifier action:
  confirm COAST Niagara on CMHA Niagara's `/find-help/` or by phone.**

### (b3) Ontario Structured Psychotherapy (OSP) — free CBT, delivered locally by CMHA Niagara
- **Quoted:** *"CMHA Niagara is proud to be a partner and service delivery site of Ontario
  Structured Psychotherapy (OSP) in the province's **West Region**… The Ontario Structured
  Psychotherapy (OSP) program provides access to **free**, evidence-based psychotherapy… for
  individuals **18+** with **depression, anxiety and anxiety-related concerns**… Many clients will
  begin with treatments that combine self-led strategies, such as the **BounceBack program**…
  Additional services include structured group or one-on-one therapy, virtually or in person."*
- **⚠ Exclusion read:** the indication is narrow — depression and anxiety only, **18+**. It is not a
  general psychotherapy route and not open to youth.
- **URLs:** `https://niagara.cmha.ca/programs-services/` **LOADED-OK** (real body, `modified`
  **2025-06-24**); referral partner `https://ospwest.ca` (not loaded this pass).
- **Confidence:** HIGH. **Already carried?** OSP: 0 hits for a Niagara delivery site.

### ⚠ A DATA DEFECT ON CMHA'S OWN NATIONAL BRANCH LIST
The province-switcher rendered into every `niagara.cmha.ca` page lists, under **Ontario**,
`[Niagara Branch -> https://asghar.ca/]` — an unrelated third-party domain. The correct link
(`https://niagara.cmha.ca/`) appears separately under a "Niagara" province heading. Quoted from the
raw page body of both `/programs-services/` and `/safe-beds/`. **Do not ingest `asghar.ca`.**

---

## (b) ⭐ Community Addiction Services of Niagara (CASON) — Addiction Supportive Housing (ASH)
**Kind: (b).** CASON is named as a body in `03_cmsm.md` (a funding line). The ASH programme, its
eligibility list and its exclusions are new — **0 hits for "Addiction Supportive Housing" anywhere.**

- **What it is:** case-managed supportive housing for people whose substance use is costing them
  their housing.
- **Who runs it:** Community Addiction Services of Niagara (charity), 60 James St., Suite 401,
  St. Catharines L2R 7E7.
- **Catchment:** Niagara — and it names the boundary: *"If a client is **outside of Niagara** they
  will be required to attend their information session at the CASON main office."* So out-of-region
  clients are accepted with a travel condition, not refused.
- **Disability hook / eligibility, quoted in full (this is the "Primary Eligibility Requirements"
  list verbatim):**
  - *"Currently engaged in abstinence-based recovery"*
  - *"History of multiple entries in treatment"*
  - *"Currently at risk of homelessness including inadequate housing"*
  - *"Experiencing concern related to substance, gambling, or gaming"*
  - ⚠⚠ *"**Not experiencing a serious mental illness and/or a severe Acquired Brain Injury**"*
- **⚠⚠ THIS IS THE MEASURED TRAP, FOUND AGAIN.** A supportive-housing programme that looks perfect
  for this population **excludes serious mental illness and severe ABI outright.** A concurrent-
  disorders client and an ABI client are both out. Any row built from the title or the summary alone
  would be wrong in the most harmful direction.
- **Further admission criteria, quoted:** *"A strong desire to live independently… Ability to
  participate in **self-management of unit and basic home maintenance** with assistance… Ability to
  **manage personal health care**… **Legitimate income source**… **No impending jail terms**
  (otherwise go on wait list)… **No imminent danger to self, staff or other participants**"*, plus
  *"refraining from smoking inside the housing units."*
- **Also stated:** *"Please note: Addiction Supportive Housing (ASH) is **not emergency housing**."*
- **How to apply:** *"Referrals can be made by a client or by another service provider"* → file by
  date received → contacted when a spot opens → Information Session → pre-ASH session with a Housing
  Case Manager → *"bring pertinent information to verify income and citizenship status (such as a
  birth certificate and a **cheque stub from Ontario Works**)."*
- **URLs:** `https://cason.ca/addictions-supportive-housing-program-ash/` **LOADED-OK**;
  application PDF `https://cason.ca/wp-content/uploads/2026/06/ASH-APPLICATION-2026.pdf`
  (link present on the page; not fetched).
- **Contact:** 905-684-1183 · `info@cason.ca`.
- **Currency evidence:** page `modified` **2026-06-11** (wp-json), and the application form's own
  path is `/2026/06/ASH-APPLICATION-**2026**.pdf`.
- **Confidence:** HIGH.
- **Already carried?** 0 / 0.

---

## (a) ⭐⭐ West Niagara Mental Health Team — A WEST-NIAGARA-ONLY CATCHMENT
**Kind: (a) NEW ORGANISATION.** Found on **CASON's partner list** as "West Lincoln Mental Health
Program". **0 hits in `data/`, and 0 hits in all 19 prior Niagara findings files** under any of
"West Lincoln Mental Health", "West Niagara Mental Health" or "westniagaramentalhealth".
**This is exactly the "not region-wide" body the task asked for.**

- **What it is:** a hospital-based outpatient psychiatric clinic serving only the west end of
  Niagara, with psychiatrists, social workers, OTs, a dietitian and nursing.
- **Who runs it:** funded at **West Lincoln Memorial Hospital by the Ministry of Health and
  Long-Term Care in 1997**; started 1996 by *"a consortium of individuals from the West Lincoln
  Memorial Hospital Board of Directors, Executive Director, **St. Joseph's Healthcare**, **The Region
  of Niagara Public Health Mental Health Team**, and local family physicians."* (Hospital tier.)
- **Which municipalities:** **Grimsby** (clinic address), and it serves "the West Niagara area" —
  which in Niagara means Grimsby, Lincoln and West Lincoln. ⚠ **The precise boundary is published
  ONLY AS AN IMAGE.** The `/referral` page carries a heading *"The geographic area of West Niagara"*
  followed by a Squarespace image (`.../1454687180989-C6TK1OZUCTFIKA7ZULH9/image-asset.png`,
  1199×924) **with an empty `alt` attribute**. There is no text list of municipalities anywhere on
  the site. Recorded as a gap, not guessed.
- **Catchment (source's words):** *"If you are a family physician or medical practitioner working in
  **the West Niagara area** and need advice or assistance with a patient…"* and *"Most mental health
  services are structured to meet the needs of a particular community. It is usually best to receive
  mental health services that are close to your home."*
- **Disability hook + the age bands, quoted verbatim — this is the useful part:**
  - **Early Psychosis Intervention [EPI] (ages 14-35):** *"Individuals who have a new onset of
    unusual perceptual experiences (i.e. auditory hallucinations, unusual beliefs, and disorganized
    actions) and have had **less than 6 months** of treatment with antipsychotic medications. People
    requiring these services are rapidly triaged with a **target of being seen within 10 days of
    referral**."*
  - **Transition Age Based Care (ages 16-25):** *"individual who moving into young adulthood who have
    previously had mental health services as children, have not had treatment yet, or those who have
    complex and difficult problems making a transition to adult services challenging."*
  - **Adult Services (ages >16):** *"Adult mental health services begin for people age 16 who do not
    meet criteria for Transition Age treatment or early psychosis intervention."*
  - **Substance use services – Adult (>ages 25)** and **Substance use services – Transition age youth
    (ages 16-25):** *"Adults who have both high mental health and high substance use disorders (or
    medical problems from substance use)… specialized services at the clinic."*
- **⚠⚠ EXCLUSIONS, QUOTED VERBATIM — read this before referring anyone:**
  *"We do **not** provide **insurance, disability, parenting capacity, late onset psychiatric
  disorders, brain injury services, primary substance abuse disorder, primary eating disorders
  treatment, or forensic** consultations/assessments."*
  Three of those matter enormously to this project's population: **it will not do a disability
  assessment** (so it is not an ODSP/DTC form route), **it will not take a brain injury**, and
  **it will not take a primary eating disorder** (that is NEDOP, below).
- **Group programmes named:** DBT MultiFamily (Tuesday PM), UP Group (Wednesday 1–3 PM), DBT Skills
  (Thursday AM), plus a **DBT Family Connections** video set — a *family*-facing DBT resource.
- **Cost:** OHIP-funded hospital outpatient service; no fee published.
- **How to apply:** *"If you have a family physician, it is best to have your family physician refer
  you to us… Your family physician can obtain one of our referral forms by calling us. The referral
  form can then be **faxed to us (905)309-4446**."* And the escape hatch, quoted: *"If you do not
  have a family physician or there is some other problem that is getting in the way… simply call us
  and we will help you find a solution. We are **not well equipped for 'drop-in' services**."*
- **URLs (all **LOADED-OK**, Squarespace, real bodies):** `https://www.westniagaramentalhealth.com/`
  · `/what-we-do` · `/referral` · `/partners` · `/contact` · `/epi` · `/retirement` ·
  `/sitemap.xml` (19 URLs). ⚠ `/community-connections`, `/dbtmf`, `/up-group` and `/aboutus`
  returned **empty content bodies** — they are in the nav but render nothing to a fetch; treat as
  **JS-only / empty**, not as absences.
- **Contact:** **169 Main Street East, Grimsby, Ontario L3M 1P2** · **T: (905) 945-2253 x11440** ·
  **F: (905) 309-4446**. ⚠ The site publishes **two different postal codes for the same address** —
  `L3M 1P2` in the site footer and `L3M 1P3` on `/contact`. Flagged, not resolved.
- **Currency evidence — two independent dated artifacts:**
  1. The home page banner: *"**We Have Moved Location to the NEW West Lincoln Memorial Hospital
     Site**"*, with wayfinding through the new building's Emergency Department. The new WLMH is a
     recent build, so this is a current-year notice.
  2. A retirement notice for **Dr. Stephen Webb** — *"after 40 years of dedicated medical service.
     Since 1996, Dr. Webb has provided psychiatric treatment, consultation, and leadership at the
     West Niagara Mental Health Program at West Lincoln Memorial Hospital"* — with a live REDCap
     survey link at `redc.phri.ca`.
- **Confidence:** **HIGH** on existence, catchment-in-words, exclusions, ages and contact.
  **MEDIUM** on the exact municipal boundary (image-only).
- **Modality + provenance:** agency snowball — CASON `/about/partners/` → its own Squarespace site
  → `/sitemap.xml`. **No WebSearch.**
- **Already carried?** 0 / 0 / 0.

---

## (b) ⭐ Pathstone Walk-In Clinic — the eligibility list, quoted, and it is unusually plain
**Kind: (b).** Pathstone is a reported body; this eligibility text is published by **Niagara Health**,
not by Pathstone, and is not in any prior findings file.

- **Quoted verbatim:** *"Those between the ages of **six and 17** years old can come to the walk-in
  clinic if they are: Feeling sad, worried or angry / Having fights with your parents / Being bullied
  / Dealing with a personal issue / Feeling like you might hurt yourself / Suffering because someone
  has hurt you / Getting in trouble at school, home or in the community / Feeling like you are being
  treated unfairly / **Or if there is anything else on your mind!**"*
- **⭐ The under-6 route, quoted:** *"Parents and caregivers can **also** use the walk-in clinic for
  children **under the age of six**, if they are concerned about child related ages and stages, are
  constantly arguing with their child or are worried about their child's social and emotional
  challenges."* — i.e. **the caregiver can attend without the child.**
- **Cost / barriers, quoted:** *"One-on-one therapy with a Pathstone Mental Health Therapist.
  **No Appointment * No fee * No Health Card required**."*
- **When/where (Niagara Health's version):** *"Every Tuesday, Wednesday and Thursday, 9:30 – 4:30 pm
  (last appointment will be taken at 3:30 pm). Location: Branscombe Mental Health Centre, 1338 Fourth
  Avenue in St. Catharines."*
- **⚠ THREE first-party sources disagree on SCALE, and I settled it.** Niagara Health describes
  **one** clinic at Branscombe on three days. CASON's **April-2026** directory says *"**10 walk-in
  clinics throughout Niagara (Monday-Friday)**."* Pathstone's own `/walk-in-clinics/` page is
  `modified` **2026-08-20 — yesterday, the most recent modification on its entire site** — so it is
  the authority. Its body renders **client-side** and a plain `curl` returns nav only; **one
  `https://r.jina.ai/https://…` call returned the complete list.**

### ⭐⭐ THE ACTUAL PER-MUNICIPALITY WALK-IN MAP (first-party, `modified` 2026-08-20)
| Municipality | In-person site | Days / hours, verbatim |
|---|---|---|
| **St. Catharines** | **The Pen Centre (Starbucks Entrance)** | *"Monday-Thursday 10:00am - 8:00pm; Friday 10:00am - 6:00pm"* |
| **St. Catharines** | **The Branscombe Centre**, 1338 Fourth Ave | *"Monday-Thursday 8:30am - 6:00pm; Friday 8:30am - 4:30pm"* |
| **Welland** | **The Seaway Mall (Near Cineplex Odeon Entrance)** | *"Monday 10:00am - 6:00pm"* — **one day a week** |
| **Pelham / Fonthill** | **Meridian Community Centre** | *"Wednesday 10:00am - 6:00pm"* — **one day a week** |
| **Niagara Falls** | **The MacBain Community Centre**, 7150 Montrose Rd | *"Thursday 10:00am - 6:00pm"* — **one day a week** |
| **Fort Erie** | ⚠ **NONE — virtual only** | *"Please connect with our offices at 905.688.6850 ext 9 to arrange a virtual session OR connect through One Stop Talk."* |
| **Grimsby** | ⚠ **NONE — virtual only** | same sentence, verbatim |
| **Beamsville / Lincoln** | ⚠ **NONE — virtual only** | same sentence, verbatim |
| **Port Colborne · Thorold · Wainfleet · West Lincoln · Niagara-on-the-Lake** | **not named at all** | ⚠ these four+one are absent from the page — *"not named"*, which is weaker than *"excluded"* |

- **⚠ So CASON's "10 walk-in clinics" is WRONG as of 2026-08-20: there are FIVE in-person sites in
  THREE municipalities**, three of them open one day a week. Do not ingest the "10" figure.
- **The virtual route, quoted:** *"We also provide **virtual walk in appointments Monday-Friday
  12:00 pm – 8:00 pm; and Saturday 12:00 pm – 4:00 pm** through our partnership with **One Stop
  Talk**"* (`onestoptalk.ca`). ⚠ `One Stop Talk` has **1 hit in each CSV** — check whether the
  carried row's catchment already covers Niagara before authoring anything.
- **Access rules, quoted:** *"**There is no cost, no referral, and no health card needed to access
  Walk-In Clinics services.**"* · *"To receive a one-on-one session with a Pathstone counsellor, **no
  appointments are necessary. Families are served on a first come, first served basis.** There is an
  option to prebook an appointment by calling **905.688.6850 ext. 9**."*
- **Currency evidence:** `modified` **2026-08-20**; the page's own icon asset is dated `/2026/08/`.
- **Confidence:** **HIGH** — first-party, dated yesterday, and it corrects two other sources.
- **Already carried?** 0 for a Niagara walk-in clinic.

---

## (b) Niagara Health — three community-accessible clinics a FAMILY can reach
**Kind: (b) — the institution is a provider surface, and these three pass the "can a family in the
community access it?" test.** All three are named in **CASON's April-2026 Community Resources PDF**
(LOADED-OK, `https://cason.ca/wp-content/uploads/2026/04/Community-Resources.pdf`, HTTP 200,
552,003 bytes, 26 pages, extracted locally with `pypdf`), and all three have their own page in
Niagara Health's `/site/sitemap` (LOADED-OK, 125,434 bytes, 2,994 URLs).

### (b1) ⭐ RAAM — Rapid Access Addiction Medicine Clinics — WALK-IN, and the days differ per site
- **Quoted, verbatim, and this is the not-region-wide fact:**
  - *"**St. Catharines hospital** – Outpatient Walk-in Clinic: **Thursdays 9 to 11 a.m**"*
  - *"**Niagara Falls Hospital** – Outpatient Mental Health Unit Walk-in Clinic: **Wednesdays 9 to 11 a.m**"*
  - *"**Welland Hospital** – MacLean Building Walk-in Clinic: **Fridays 9 to 11 a.m**"*
  - *"**Mental Health and Addictions Services Site, Partnership with Canadian Mental Health
    Association**, 264 Welland Avenue, St. Catharines (next to Goldencare Pharmacy) Walk-in Clinic:
    **Mondays 9 to 11 a.m and Wednesdays from 1 to 3 p.m.**"*
- **How to apply:** walk in — or *"Phone: 905-378-4647 ext. 49463 between 9 a.m. and 1 p.m."*
- **⚠ Note for the routing answer:** there is **no RAAM clinic in Fort Erie, Port Colborne,
  Grimsby, Lincoln, West Lincoln, Wainfleet, Pelham, Thorold or NOTL.** Four sites, three cities.
- **URL:** the Niagara Health sitemap exposes `/site/addictionrecoveryservices` and
  `/site/mental-health-addictions`; ⚠ a plain fetch of `/site/addictionrecoveryservices` returned
  **nav-only** (the body did not render to `curl`) — so the schedule above stands on the CASON PDF
  alone, first-party-from-a-partner. **Verifier action: confirm in a browser.**
- **Confidence:** **MEDIUM** — dated April-2026 source, but the operator's own page did not render.
- **Already carried?** `RAAM` / `Rapid Access Addiction`: **0 / 0**, and 0 in all prior findings.

### (b2) NEDOP — the Niagara eating-disorder outpatient programme
- **Quoted:** *"The National Eating Disorder Information Centre (NEDIC) provides information,
  referrals and support… Services include; **group therapy, individual therapy, outpatient
  management**. **Referral form must be completed by a primary care provider.**"*
  Contact: *"Phone: (905) 378-4647 ext. 32532 · Fax: (905) 834-7761 · Email:
  **nedop@niagarahealth.on.ca**"*
- **⚠ Exclusion read:** **no self-referral** — a primary care provider must complete the form. This
  is the counterpart to West Niagara Mental Health's *"we do not provide… primary eating disorders
  treatment"* — together they give the complete routing answer for an eating disorder in Niagara.
- **URL:** `/site/eating-disorder-program` present in the Niagara Health sitemap (LOADED-OK as a
  sitemap entry; page body not separately fetched).
- **Confidence:** MEDIUM-HIGH. **Already carried?** `NEDOP` 0, `Eating Disorder` 0 in `data/`.

### (b3) Hepatitis C Care Clinic — SELF-REFERRAL, and it travels to you
- **Quoted:** *"Many locations throughout Niagara Region. Registered nurses, outreach worker and
  social worker will meet with you at one of their clinics **or community partner locations**. They
  can conduct Hepatitis C testing at this visit and get results in **5 – 20 minutes**. Also offers
  treatment, case management, counselling and support, education and workshops. **Self-referrals
  welcome.**"* Contact: *"905.378.4647 ext. 32554 · HCCC@niagarahealth.on.ca"*
- **URL:** `/site/hepatitis-c-care` present in the Niagara Health sitemap.
- **Confidence:** MEDIUM-HIGH. **Already carried?** 0 / 0.

### (b4) Niagara Region Mental Health — Geriatric Case Management — ⭐ 60+, so 60–65 IS IN BAND
- **Quoted:** *"Services for individuals **60 years of age and older**. Education, support and
  counselling regarding mental illness, medication management and connection to community resources.
  **Are not in a long-term care facility.**"* Call 905-688-2854 ext 7262.
- **Scope note:** the brief's rule is that a programme reaching 60–65 is in scope. The exclusion
  *"not in a long-term care facility"* is quoted because it is a real gate.
- **Already carried?** 0 in `data/`; the string appears in `03_cmsm.md` but as a Region service line,
  not as a block with this eligibility.

### (b5) Oak Centre — the WELLAND clubhouse, not just the Port Colborne satellite
- Earlier passes (`02_211index.md`, `01_municipal.md`) reported **the Lake House in Port Colborne**.
  Niagara Health's directory gives the **main clubhouse** and its hours, quoted:
  *"Oak Centre is a **psychosocial rehabilitation program following the clubhouse approach** for
  people with **serious and ongoing mental health issues**. Offering comprehensive support including
  employment, education, housing, crisis, etc… Services are available for individuals **16 years of
  age and older**. Monday, Tuesday, Thursday, Friday 8:30 a.m. to 4 p.m.; **Wednesday 8:30 a.m. to
  8 p.m.**; **3rd Saturday of the month 11 a.m. to 3 p.m.** Location: **24 Dorothy St., Welland, ON
  L3B 3V7**. Call: 905-788-3010. Satellite clubhouse in Port Colborne: the Lake House, 168 Catharine
  Street, Port Colborne, ON L3K 4K6. Telephone 905-834-4300."*
- **This is an EXTENSION of a reported body, not a new one** — recorded because the Welland address,
  the 16+ gate and the evening/Saturday hours are the access facts a family needs.

---

## (a) Bodies named on the CASON April-2026 directory with a real disability hook — NEW, first-party pending
These are **(a) NEW ORGANISATIONS** by the grep test (0 in `data/`, 0 in prior findings unless
noted), sourced from a dated first-party partner directory. I have **not** loaded each one's own
site, so by the six-test bar they sit here with **MEDIUM** confidence and an explicit "chase this".

- **Victim Services of Niagara** — 0 / 0. Quoted: *"**Victim Quick Response Program (VQRP)**: timely
  **financial assistance** to victims of violent crimes"*; also VCAO on-scene crisis intervention and
  **MTERS**, *"GPS enabled intervention strategy to enhance safety of high-risk individuals."*
  Crisis Response Line 905-682-2626. **A cash benefit with a named programme — worth a verifier's
  time.**
- **Birchway Niagara** — ⭐ **SOUTH NIAGARA ONLY.** Quoted: *"Previously known as **Nova House &
  Women's Place of South Niagara**… Services **South Niagara (Niagara Falls, Fort Erie, Welland,
  Pelham, Port Colborne and surrounding areas)**."* A **rename** finding: `01_municipal_sub_east.md`
  and `03_cmsm.md` carry "Women's Place of South Niagara"; **that name is retired.**
- **Gillian's Place** — ⭐ **NORTH NIAGARA ONLY.** Quoted: *"Services **North Niagara (St. Catharines,
  Grimsby, Beamsville, Lincoln and surrounding areas)**."* Together with Birchway this is a clean
  north/south split of the region — a fact no regional page states.
  ⚠⚠ **THE SOURCE CONTRADICTS ITSELF ON THE TWO PHONE NUMBERS.** CASON p.4 gives Gillian's Place
  905-684-8331 and Birchway 905-356-5800; CASON pp.7–8 gives Gillian's Place 905-356-5800 and
  Birchway 905-684-8331. **The numbers are swapped between two pages of the same PDF.** Do not
  ingest either pairing without a first-party check.
- **Niagara Sexual Assault Centre (also known as CARSA)** — 0 / 0. 24/7 crisis line 905-682-4584;
  *"ongoing individual and group counselling. French services available."*
- **Nightlight (Niagara Falls)** — 0 / 0. *"24/7 shelter for youth **age 16-30**… Open to all genders
  … Other programs include; youth transitional housing for men, outreach services."* 905-358-3678.
- **The Raft (St. Catharines)** — 0 in `data/`. *"24/7 hostel shelter for youth **ages 16-24**…
  shelter diversion, outreach, transition support."* 905-984-4365.
- **Abbey House, Niagara-on-the-Lake (Niagara Regional Native Centre)** — 0 / 0.
  *"Transitional residence for Indigenous women (with or without children) who are experiencing a
  crisis."* 905-688-6484. ⭐ **A NOTL-located service — NOTL has very little.**
- **Housing Help Centre (Community Care St. Catharines)** — 0 / 0 for the centre. Quoted services
  include *"**Money management – Trusteeship Service (including youth 16-24)**"*, *"**ID clinic** for
  vulnerable people without a permanent address"*, *"**Assistance with discharge from institutions**"*,
  *"Receiving mail for people without a permanent address"*, *"**Assistance with OESP**."*
  **Trusteeship + discharge-from-institution + ID clinic are all disability-adjacent operational
  services this project does not carry for Niagara.** 905-984-8955 · housing@communitycarestca.ca.
- **Safer House** — 0 / 0. *"24/7 service. Immediate crisis housing for individuals who have been
  involved in a sexually exploitative situation."* 905-988-3528 / 905-682-2626 ext 5000.
- **Niagara Assertive Street Outreach (NASO)** — 0 / 0. *"Engages individuals experiencing
  unsheltered homelessness to promote, connect and coordinate access to supports. Monday-Friday
  7am-11pm, Saturday-Sunday 9am-11pm."*
- **ABC (A Better Choice)** — 0 / 0. Runs at **264 Welland Ave, St. Catharines**, phone 905-378-1075,
  email **ABC@niagarahealth.on.ca** (so it is a Niagara Health programme). Quoted: *"Provides
  intensive case management to pregnant and/or parenting women with substance use issues and their
  family units (**ages 0 to 6 years**)."* CASON's own partnership page adds: *"ABC and CASON present
  a collaborative **Nine Week Day Treatment Program** for mothers and their pre-school children."*
- **Strive Niagara (Welland)** — 0 in `data/`. *"assisting and fostering the independence of young
  families pursuing an education through the provision of quality child care and other necessary
  supports"*; listed services include **crisis intervention, home visits, 1-on-1 and group
  counselling**. 285 East Main St, Welland · 905-735-2566.
- **Body Brave** — 0 / 0. **Not Niagara-based but reaches into it and the terms are excellent:**
  *"Virtual support services available for **ages 14+**; virtual treatment services available for
  **ages 17+**. All services are **free OR covered by OHIP, no diagnosis or referral is required**."*
  Given NEDOP requires a physician referral, this is the **self-referral alternative** for an eating
  disorder in Niagara. Under the brief's rule, a body outside the area whose catchment includes it
  is IN scope — say so explicitly: **it is in scope, and it is not Niagara-based.**

---

## (a) Named on Hotel Dieu Shaver's AAC community-partner page — a page reachable ONLY via sitemap
Source: `https://www.hoteldieushaver.org/site/outpatient-aac-communitypartners` **LOADED-OK**
(real body — the partner names render server-side). This page is **not linked from any HDS menu**;
it exists only in `/sitemap.xml`.

**Full list as published:** Align Home Health Care · ALS Canada · ALS Clinic at Hamilton Health
Sciences · Bethesda Clinical Services · Brain Injury Community Re-Entry (BICR) · Home and Community
Care Support Services · Hospice Niagara · March of Dimes (MOD) · **Niagara Aphasia Centre** ·
**Niagara Palliative Care Outreach Team** · PBO Niagara · Rexall Home Health Care.

- **Niagara Palliative Care Outreach Team** — **0 hits in `data/`, 0 hits in all prior Niagara
  findings.** A named clinical outreach team; **palliative care reaches well under 65**, so it is in
  band. **No standalone domain found; I did not settle its operator.** → LEADS.
- **Niagara Aphasia Centre** — 0 in `data/` as a Niagara body (the `aphasia` hits are Hamilton's
  `prog_sam_aphasia` and York's `prog_york_adult_day_programs` — checked by reading the rows).
  `03_cmsm.md` mentions a **"Niagara Aphasia Programme"** (*"supportive conversation groups online
  for individuals living with aphasia"*, no age gate) as a lower-priority item. **HDS names it as
  a CENTRE, which is a different claim from a programme.** `niagaraaphasiacentre.ca` does **not
  resolve** (HTTP 000). → LEADS; needs a registry step, not another domain probe.
- **Also on the page — HDS's own outpatient set, with its referral rule quoted:**
  *"**All admissions into Hotel Dieu Shaver's outpatient programs require a physician referral.**
  The outpatient referral form can be downloaded here. **All referrals are screened for
  appropriateness.**"* The set: Audiology & Hearing Aid Clinic · Neurology (**Central Nervous System
  (CNS) Program**, **Parkinson's Rehab Program**, Speech-Language Pathology, **Stroke Program**) ·
  Orthopedics (**Amputee Program**, **Hand & Upper Extremity Program**, **Trauma Program**) ·
  Specialty (**Augmentative & Alternative Communication Clinic**, **Cancer Rehab Program**, South
  Niagara Health & Wellness Centre). ⚠ **The AAC clinic and the Audiology clinic are already
  reported** (`02_211index.md`, `04_provlocal.md`). **The Amputee, Hand & Upper Extremity, Trauma,
  CNS, Parkinson's and Cancer Rehab programmes are 0-hit and are named referrable programmes** —
  (b)-class items a verifier can take straight from `/site/outpatient-programs` **LOADED-OK**.
- **HDS Specialty Services — a caregiver-facing item hiding in a clinical page.** From
  `https://www.hoteldieushaver.org/site/specialty-services` **LOADED-OK**, the Therapeutic Recreation
  activity list includes a **"Caregiver Support Group"** and a **"Coffee Hour (Peer Support Group)"**,
  alongside Art Therapy, Pet Therapy, Cycling Group and Community Outings. Also a **Therapeutic
  Pool** — *"Therapeutic applications include neurological disorders, spine pain, musculoskeletal
  pain, postoperative orthopedic rehabilitation, **pediatric disabilities**, and pressure ulcers"* —
  and a **simulated Apartment** for OT-taught daily-living practice.
  ⚠ **Scope honesty: these read as INPATIENT amenities, not community-accessible programmes.** The
  page does not say a community caregiver may attend the support group. **Recorded as a LEAD, with
  the ambiguity stated, rather than counted as a candidate.**

---

## (a) Named on CASON's own partner page — NEW by grep, chased where a domain existed
`https://cason.ca/about/partners/` **LOADED-OK**. Bodies with **0 hits in `data/` AND 0 in prior
Niagara findings**, all with live domains I probed:

| Body | Domain probe | Disposition |
|---|---|---|
| **John Howard Society of Niagara** | `jhs-niagara.com` **200, 17,207 b** | ⭐ Runs **R.I.S.E / Pathways (Reducing Incidents of Suspension and Expulsion)** with DSBN + CASON — quoted: *"Youth Substance Use Counsellors supports individuals with setting goals, identifying triggers and developing healthy coping strategies to support their recovery."* Also named as a **Youth Wellness Hub (Welland Site)** host. **LEAD → strong; own site not enumerated this pass.** |
| **Niagara Regional Native Centre** | `nrnc.ca` **200, 23,001 b** | Runs **Abbey House** (above) and an **event directory** of healing circles; quoted: *"Do not have to be Indigenous to attend."* **LEAD → strong.** |
| **ARID Recovery Homes** | `aridhomes.ca` **200, 21,824 b** | Recovery housing. **LEAD.** |
| **Segue Clinic (Niagara Falls site)** | `segueclinic.com` **200, 19,992 b** (http→https) | **LEAD.** |
| **Wayside House (St. Catharines)** | CASON links it only to a **healthline** record (`hnhbhealthline.ca/displayservice.aspx?id=182422`), not to an own site | **LEAD** — a directory record was never permitted as the stored URL. |
| **Niagara North Family Health Team (Virgil)** | `niagaranorthfht.ca` **200, 21,142 b** | The task named FHT directories as a target. **LEAD → chase for a community-program directory.** |
| **Smithville Medical Centre Family Health Team** | `smithvillefht.ca` (not probed) | Already surfaced in 4 prior findings files as a body. Not new. |
| **AccessLine Niagara** | `accesslineniagara.com` **200, 11,328 b** | Almost certainly the web front of the Mental Health and Addictions Access Line above. **LEAD → merge.** |
| **Start Me Up Niagara** | `startmeupniagara.ca` **200** | In `02_211index.md`. Not new as a body. |
| **Hope Centre (Welland)**, **Southridge**, **YWCA Niagara**, **Fort Erie Native Friendship Centre**, **Gillian's Place** | — | Already in prior findings files. Not new. |

---

---

---

## (a) ⭐⭐ Niagara Ontario Health Team (NOHT-ÉSON) — AND ITS PUBLIC "RESOURCE NAVIGATOR"
**Kind: (a) NEW ORGANISATION — and this is the biggest structural miss in the Niagara sweep so far.**
`grep -ic "noht-eson\|Niagara Ontario Health Team"` on both CSVs: **0 / 0**. `grep -il` across all
19 prior Niagara findings files: **0 files.** No modality in this sweep had reached it.

- **What it is:** Niagara's Ontario Health Team — the system-integration body for the region — which
  publishes a **curated, first-party, category-by-category directory of Niagara health and community
  services** aimed at the public.
- **Catchment (source's words):** *"The Resource Navigator is your front door to local and provincial
  services and will help you search for health and social resources in your community."* Region-wide.
- **Why it matters to this project specifically:** it has a **Caregiver Supports** category, a
  **Rehabilitation and Pain Management** category, a **Mobility Resources** category, a **Chronic
  Diseases Care / Management** category and a **Children & Youth** category — and it is **not** a 211
  property, so it is entirely outside the owner's 2026-08-21 stop. It is a **replacement discovery
  instrument for exactly the recall the 211 stop removed.**
- **URLs (all **LOADED-OK**, real bodies):**
  - `https://noht-eson.ca/resourcenavigator/` (55,112 bytes)
  - `https://noht-eson.ca/wp-json/wp/v2/pages?per_page=100` → **`x-wp-total: 83`**, and **24 of the
    83 are Resource Navigator category pages**, each with a `modified` date. Full list below.
  - A **French mirror** exists: `https://noht-eson.ca/fr/explorateur-de-ressources/proches-aidants/`
- **The 24 category pages, with their `modified` dates (this is the enumeration a verifier should
  work through):**

  | Category | modified |
  |---|---|
  | `/resourcenavigator/caregivers/` **Caregiver Supports** | **2026-08-18** |
  | `/resourcenavigator/older-adult-care/` | **2026-08-18** |
  | `/resourcenavigator/palliative-care-end-of-life-care/` | **2026-08-18** |
  | `/resourcenavigator/chronic-diseases-care-management/` | **2026-08-18** |
  | `/resourcenavigator/doctornurse/` | 2026-02-11 |
  | `/resourcenavigator/` | 2026-02-10 |
  | `/resourcenavigator/mental-health-addictions/` | 2024-10-03 |
  | `/resourcenavigator/transportation/` · `/mobility/` · `/healthy-living/` · `/dental-health/` · `/newcomers/` | 2024-10-01 |
  | `/resourcenavigator/parenting-families-support/` · `/2slgbtq/` · `/basic-needs-and-social-supports/` · `/rehabilitation_pain/` · `/french-health-and-community-services/` · `/indigenous-health-and-community-services/` · `/home-community/` · `/urgent-crisis/` | 2024-09-30 |
  | `/resourcenavigator/children-youth/` | 2024-04-22 |
  | `/resourcenavigator/hospital-services/` | 2023-03-01 |
  | `/resourcenavigator/pain-management/` | 2023-02-24 |

- ⚠ **A TOOLING TRAP, MEASURED HERE — pass this on.** The Resource Navigator's outbound "Learn More"
  links are written with **single-quoted** `href='…'` (Enfold/Avia theme). A `grep -oE 'href="[^"]+"'`
  returns **nothing but the theme's own chrome** and reads exactly like "this page links nowhere."
  The correct extraction is `grep -oE "href='[^']+'"`. I hit this and it cost a full round trip.
  ⚠ **Second trap on the same site:** guessing category slugs from the visible link text produces
  404s that render as *"Sorry, the post you are looking for is not available"* — the real slugs are
  `rehabilitation_pain` (underscore), `caregivers` (not `caregiver-support`) and
  `mental-health-addictions` (no "and"). **Use the wp-json enumeration, not the visible labels.**
- **Currency evidence:** four category pages modified **2026-08-18, three days ago**; news items dated
  **July 9, 2026** ("Primary Care Expansion Comes to Niagara") and **June 19, 2026**.
- **Confidence:** **HIGH.**
- **Modality + provenance:** WebSearch for the Palliative Care Outreach Team surfaced
  `noht-eson.ca/resourcenavigator/…` in the result list → direct fetch → wp-json enumeration.
- **Already carried?** 0 / 0 / 0.

### ⭐ What the Caregiver Supports page actually names (verbatim, `modified` 2026-08-18)
Six entries, with their outbound targets:
| Named | Target | Status |
|---|---|---|
| Alzheimer Society of Niagara Region | `alzheimer.ca/niagara/` | reported by `02_211index.md` |
| **Community Palliative Care and Wellness** | **`cpcw.ca`** | ⭐ **0 hits in `data/`, 0 in prior findings — NEW.** → LEADS (own site not loaded) |
| Hospice Niagara | `hospiceniagara.ca` | reported |
| **Niagara North Family Health Team – Care for the Caregiver Group** | `niagaranorthfht.ca/programs/care-for-the-caregiver` | ⭐ **0 / 0 — NEW.** See below |
| The Ontario Caregiver Organization (Helpline 1-833-416-2273) | `ontariocaregiver.ca` | provincial |
| Young Caregivers Association | `youngcaregivers.ca` | reported by `01_municipal` |

---

## (b) ⭐ Niagara North Family Health Team — Care for the Caregiver Group, and the OT programme
**Kind: (b)** — the FHT is named as a body on CASON's partner list, but no prior pass reported any of
its programmes. **`grep -ic "Care for the Caregiver"`: 0 / 0; 0 prior findings files.**

### (b1) Care for the Caregiver Group — ⚠ NAMED, BUT ITS CALENDAR IS EMPTY RIGHT NOW
- **URL:** `https://niagaranorthfht.ca/programs/care-for-the-caregiver` **LOADED-OK**.
- **⚠ What the page actually shows:** an events calendar reading **"0 events found… There are no
  upcoming events."** Two named recurring series are linked from it —
  `/series/eat-well-live-better` and **`/series/dct-support-group-walk-talk`** ("DCT Support Group:
  Walk & Talk").
- **This is exactly the "live-looking page for a programme that may have quietly stopped" case the
  brief names.** Under the brief's own rule a fetch-only empty calendar is **not** a verified
  absence — the group may simply be between cohorts. **Recorded honestly: named, currently showing
  no sessions, needs a phone call.** Contact `gcfht@niagaranorthfht.ca`.
- **Confidence:** **LOW on current operation**, HIGH on the programme name existing.

### (b2) Occupational Therapy Program — ⚠ THE EXCLUSION IS THE HEADLINE
- **Quoted, and this is the gate:** *"✓ This service is **open to all patients of the Niagara North
  Family Health Team**."* — **rostered patients only.** A Niagara family not rostered to this FHT
  cannot use it, however well it fits.
- **Disability hook (quoted "WHO SHOULD BE REFERRED TO OT?"):** *"Activities of Daily
  Living/Instrumental Activities of Daily Living · Fall Prevention/Home Safety · Energy Conservation
  (management of physical activity) · Sleep Hygiene (abnormal sleep patterns) · Chronic Pain ·
  Anxiety/Depression (associated with pain, mobility and/or decreased engagement in activities) ·
  Stress Management · **Child Health (printing, sensory, self-regulation needs for school aged
  children)**."*
- ⭐ **That last line is a paediatric OT route inside a family health team** — sensory and
  self-regulation support for school-aged children, which families normally chase through the
  children's treatment centre or privately.
- **How to apply:** *"Speak to your Family Doctor about a referral to our OT or give us a call."*
- **Contact:** **Virgil / Niagara-on-the-Lake — 289.272.0180.**
- **URL:** `https://niagaranorthfht.ca/programs/occupational-therapy` **LOADED-OK**.
- **Currency:** site footer "© 2026". **Confidence:** HIGH on terms, MEDIUM on currency.
- **Already carried?** 0 / 0.
- **Sibling programmes on the same site, all 0-hit, all reachable at `/programs/<slug>`:**
  `memory-clinic`, `diabetes`, `breathing`, `foot-care`. Same rostered-patient gate applies.

---

## (a) ⭐⭐ Bridges Community Health Centre — Physiotherapy and Exercise — THREE MUNICIPALITIES ONLY
**Kind: (a)/(b) hybrid — the CHC appears once in `01_municipal_sub_east.md`; the programme and its
catchment sentence are new. 0 hits in `data/`.**

- **What it is:** free physiotherapy at a community health centre, with a **self-referral** route.
- **⭐ Catchment, verbatim from the site's own masthead:** *"**Serving the communities of Fort Erie,
  Port Colborne and Wainfleet**"* — **three of twelve municipalities.** This is the single cleanest
  not-region-wide catchment statement I found.
- **Disability hook / eligibility (quoted):** *"Bridges Community Health Centre offers **free
  physiotherapy services to residents who do not have third-party health insurance**. The program
  aims to offer one-on-one service to treat physical conditions that would benefit from
  physiotherapy… **You can refer yourself** or be referred by a doctor or nurse practitioner using
  the intake forms below."*
- **⚠ The gate is INSURANCE STATUS, not diagnosis.** A person with workplace or spousal extended
  health coverage is **excluded** even with a qualifying physical condition. That is an unusual and
  decision-changing eligibility rule and it is easy to miss.
- **Also on the page:** *"Exercise classes at both the Fort Erie and Port Colborne locations are
  **open to the entire community**"* — a universal service, which the brief says is a finding in its
  own right and not an absence. Plus a named clinician: *"Alicia Trevisonn, Physiotherapist has
  recommendations for fall prevention"* with a linked PDF.
- **Cost:** free.
- **URLs:** `https://www.bridgeschc.ca/physiotherapyandexercise` **LOADED-OK**; parent
  `https://www.bridgeschc.ca/` **LOADED-OK** (132,982 bytes). ⚠ **`bridgeschc.ca` is a Wix site —
  `wp-json` 404s (840 bytes); do not read that 404 as a block.**
- **Contact (from the page footer):** `info@bridgeschc.ca` · **1485 Garrison Road, Fort Erie, ON
  L2A 1P8 — (P) 905.871.7621 (F) 905.871.9135** · **380 Elm Street, Port Colborne, ON L3K 4P2 —
  (P) 289.479.5017 (F) 905.835.7756**. (CASON's April-2026 directory carries the same two addresses
  and phones — two independent sources agree.)
- **Currency evidence:** CASON's **April 2026** directory lists it live, with the same numbers.
- **Confidence:** **HIGH.**
- **Already carried?** 0 / 0.
- **Sibling programme on the same CHC, 0-hit:** `bridgeschc.ca/diabetes-education` (named on NOHT's
  chronic-disease page). CASON's directory adds the CHC's own population statement: *"Particular
  focus on needs of seniors, children and youth, newcomers to Canada and families or individuals
  with low income."*

---

## (b) ⭐ Welland McMaster Family Health Team — Chronic Pain Management Program
**Kind: (a) NEW ORGANISATION + its programme.** `grep -ic "Welland McMaster"`: **0 / 0**; 0 prior
findings files.

- **What it is:** a two-professional chronic-pain programme (occupational therapist + pharmacist).
- **Quoted:** *"Our **Occupational Therapist and Pharmacist** provide education and intervention to
  individuals living with chronic pain to improve self-management of their condition. Responsible
  management of medications, education regarding non-medical alternatives, and dietary modifications
  are intervention strategies. Key in assisting individuals living with chronic pain is the ability
  to apply strategies within their daily living routines that improve functioning and quality of
  life."*
- **The two components, quoted:** *"**Occupational Therapy Individualized Intervention**: within an
  occupational framework, the Occupational Therapist evaluates chronic pain impacts to functions of
  daily living…"* and *"**Pharmaceutical Medication Review**: pharmacist will assess patient's
  medications for appropriateness and recommend alternative pain management strategies. **An opioid
  treatment agreement will also be reviewed and urine screen completed, if necessary.**"*
- **⚠ Read that last clause.** A person entering this programme may be asked to sign an opioid
  treatment agreement and give a urine screen. That is a real condition of participation and it
  belongs with the row.
- **Municipality:** **Welland** — 555 Prince Charles Dr N, Welland, ON L3C 6B5.
- **How to apply:** *"please call WMFHT Reception at **905-704-3660**."*
- **URL:** `https://wellandmcmasterfht.com/page.php?id=chronicpain` **LOADED-OK**.
- **Currency:** *"All Material Copyright © 2026"*; the site links a live event calendar
  (`/eventcalendar.php`).
- **Confidence:** MEDIUM-HIGH — first-party and clear, but the page does not state whether
  non-rostered patients may attend (every other FHT programme found here is rostered-only).
- **Already carried?** 0 / 0.
- **Siblings on the same site, 0-hit:** `?id=cardio`, `?id=memory`.

---

## (b) ⭐ Niagara Region — Mobile Integrated Health Model of Care (community paramedicine)
**Kind: (b)** — Niagara Region is reported many times; this EMS programme is not.
`grep -ic "Mobile Integrated Health"`: **0 / 0**; 0 prior findings files.

- **What it is:** community paramedics who visit people at home instead of transporting them, with
  three named specialist teams.
- **Quoted purpose:** *"Enable vulnerable, at-risk individuals and older adults to live safely in
  their own homes · Reduce avoidable use of ambulance and emergency services · … Reduce or delay
  critical care hospital stays or long-term care wait times."* Delivered *"in the patient's home or
  where they're at"*, *"Available **24 hours per day, seven days a week**."*
- **⚠⚠ THE ELIGIBILITY IS NARROW AND IT IS EASY TO OVERSTATE THIS PROGRAMME.** Verbatim:
  *"**Have visited the emergency department at least five times in the previous year**"* OR *"**Are
  on a wait list for long-term care or waiting for an assessment to be eligible for long-term
  care**."* And the referral line is headed *"**For health care professionals only** — Primary care
  physicians, Home and Community Care Support Services, and allied agencies may refer eligible
  patients to the Community Paramedic High User and Long-Term Care programs."* **A family cannot
  self-refer.**
- **⭐ The three teams, and two of them are directly in-population:**
  - **Falls intervention team** — *"Staffed with a **paramedic and an occupational therapist**"*;
    *"use available lifting equipment to safely lift patients off the ground"*; *"Complete falls
    risk screening, mobility, functional and environmental assessments to prevent the risk of future
    falls."*
  - **Mental health and addictions response team** — *"responds to 9-1-1 calls to better address the
    demand for non-life-threatening mental health and addictions challenges in real time."*
  - **Community assessment response team** — home visits instead of transport, plus *"Help navigate
    the options in their local community."*
  - Plus a **certified emergency registered nurse embedded in the EMS dispatch centre** who takes
    transferred 9-1-1 calls: *"Will direct you where to go to best meet your needs. For example,
    this could be a walk-in clinic, pharmacy or visit to your family physician."*
- **Contact:** **905-984-5050 ext. 2800**. Referral form:
  `/living/health_wellness/ems/pdf/paramedic-home-visit-referral.pdf`.
- **URL:** `https://www.niagararegion.ca/living/health_wellness/ems/mobile-integrated-health.aspx`
  **LOADED-OK** (real body; the page carries a live "winter weather service disruptions" banner).
- **Confidence:** HIGH on content. **Already carried?** 0 / 0.

---

## (b) ⭐ Hospice Niagara — Palliative Care Outreach Team (PCOT), and it counsels the FAMILY
**Kind: (b).** Hospice Niagara appears in `02_211index.md` and `03_cmsm.md` as a body; **PCOT is
0-hit in `data/` and 0-hit in every prior findings file.** It was named on **Hotel Dieu Shaver's**
AAC partner page — a page reachable only through HDS's sitemap.

- **What it is:** a home-visiting specialist palliative team.
- **Quoted:** *"Our Palliative Care Outreach Team of specialists provides personalized medical and
  emotional supports for people **and family members, in the comfort of your home**… Our team is a
  partnership with you, your doctors and other health care professionals."*
- **⭐ The caregiver line, quoted:** *"**My family and friends need support too** — Could your
  children, partner, another family member or friend benefit from talking about their own feelings?
  **We offer supportive counselling for family and friends.**"* And: *"Our counsellors have training
  in palliative care, **crisis support, grief and loss**, the dying process and much more."*
- **Team composition, quoted:** *"palliative care physician, nurse practitioner or registered nurse,
  a **psychosocial bereavement counsellor** and a **clinical navigator**."*
- **Ages:** **none published** — so under the brief's rule this is IN band, not a seniors service.
- **How to apply:** *"ask your family doctor or Care Coordinator if a referral to Hospice Niagara's
  Palliative Care Outreach program would be beneficial… You can call **905-684-9441** to speak with
  a Care Coordinator"*, or an on-site short form. Family/friend counselling is referred the same way.
- **URLs:** `https://www.hospiceniagara.ca/palliative-care-outreach-team/` **LOADED-OK**;
  `https://www.hospiceniagara.ca/` **LOADED-OK** (30,130 bytes).
  ⚠ `https://www.hospiceniagara.ca/sitemap_index.xml` → **404** (an HTML error page, 14,364 bytes —
  a body that reads like content but is a 404; caught by reading it). `wp-json/wp/v2/pages` → **404**.
- **Contact:** The Stabler Centre, **403 Ontario Street, Unit 2, St. Catharines, ON L2N 1L5**;
  905-684-9441; Fax (905) 984-8242. Charitable Registration **89971 6294 RR0001**.
- **Currency evidence:** third-party first-party corroboration — an **Ontario Health atHome**
  referral form for the Niagara PCOT exists at
  `ontariohealthathome.ca/document/niagara-palliative-care-outreach-team-referral-form/`, and the
  HNHB Behavioural Supports Ontario directory carries the same team.
- **Confidence:** HIGH.
- **⭐ Related, and NOT settled:** the same search surfaced a **"Hamilton Health Sciences – Niagara
  West Palliative Care Team"** — i.e. a **second, west-Niagara-specific palliative team run from
  Hamilton**, separate from Hospice Niagara's region-wide PCOT. **0 hits in `data/` and 0 in prior
  findings.** → LEADS.

---

## (b) NCIL (Niagara Centre for Independent Living) — the FOUR programmes, with eligibility
**Kind: (b).** NCIL is reported as a body by `02_211index.md` (which already has Work Link and
Direct Funding at the healthline level). What is new here is the **first-party eligibility prose**
off NCIL's own site — which `02_211index.md` could not reach, because **`ncil.ca` 406s a bare curl**.

### ⚠ THE 406 IS SOLVED — record this for the tree
`https://www.ncil.ca/` returns **200** to a bare `curl --compressed`, but
`https://www.ncil.ca/sitemap.xml` and `https://www.ncil.ca/wp-json/…` both return **HTTP 406, 300
bytes**. The identical requests with a **desktop Chrome User-Agent plus `Accept:` and
`Accept-Language:` headers** return **200 with real bodies**. No proxy and no browser needed.
**The root probe is the trap: it 200s either way and makes the site look open when its subpaths are
not.** The wp-json enumeration then shows NCIL is a **four-page site**: `/`, `/who-we-are/`,
`/services-support/`, `/contact-us/` (root `modified` **2025-06-19**, who-we-are **2025-11-07**).

### ⭐ (b1) NCIL Advocacy Services — this is a BENEFITS-NAVIGATION service and it is 0-hit
Quoted list of what advocacy staff actually do — reproduced because it is precisely this project's
subject matter:
- *"**Financial stability**: Assistance with **ODSP applications, discretionary benefits, CPP
  disability applications, LTD applications, Veteran's Affairs Canada, disability tax credit,
  RDSPs** and related advocacy."*
- *"**Transportation/ Mobility**: Applications for **Niagara Specialized Transit, Paratransit
  systems, service dogs, accessing ADP for assistive devices, OMOD transportation, home modification
  programs**."*
- *"**Housing services**: Partner with other agencies, we specialize in accessible housing services,
  **referrals to Niagara Renovates Program**, and educate individuals, builders/landlords."*
- *"**Individual Advocacy**: … assistance with obtaining & navigating health care/community care
  systems, short term counselling & referral."*
- *"**Community Connection**: Refer and connect to community services… refer to most appropriate
  service provider for housing, crisis services with **'warm transfers' whenever possible**."*
- Funding, quoted: *"This program is funded in part by **United Way Niagara**… and the Ontario
  Ministry of Children, Community & Social Services."*
- **Contact:** 905-684-7111 **x 222**. Meeting place, quoted: *"We can meet you in our **main office
  in St. Catharines or at a location suitable to you within the Niagara Region**."*
- **Confidence:** HIGH. **Already carried?** 0 for the advocacy programme.

### (b2) Direct Funding Self-Managed Attendant Services — ⚠ THE EXCLUSIONS ARE HARD
- **Eligibility, verbatim:** *"You can apply for Direct Funding if: You are **16 or over**; You are a
  resident of Ontario, with a **valid Ontario Health Card**; You require attendant services due to a
  **permanent PHYSICAL disability**; **You can direct your own care**."*
- **⚠⚠ Both of the last two are exclusions in disguise.** *"permanent physical disability"* rules out
  a developmental or cognitive primary diagnosis, and *"you can direct your own care"* rules out
  anyone who cannot self-manage. **This is the same measured trap the brief names** and it lands on
  a large part of this project's population.
- **⭐ Catchment, and it crosses areas:** *"Niagara Centre for Independent Living provides
  information and support to **Self-Managers in Niagara, Brant, Haldimand and Norfolk**."* Programme
  itself is *"funded by the Ministry of Health and Long Term Care and **administered by the Centre
  for Independent Living in Toronto**"* — so NCIL is the local support arm, not the administrator.
- **Contact:** *"call **Anne Marie at 905-684-7111 x 231**."*

### (b3) Work Link Employment Services
- **Quoted:** *"Work Link provides **free** individually tailored employment assistance to **adults
  with disabilities** in the Niagara Region… **Satellite locations to suit your needs throughout
  Niagara**… Accessing your eligibility for **retraining under Better Jobs Ontario**… Discussing
  workplace accommodations… Referral to NCIL Advocacy staff to provide in-house wrap-around
  support."* Funded *"in part by the Government of Canada and the Government of Ontario."*
  905-684-7111 **x 222**.

### (b4) Peer / Community Participation Support — ⚠ DSO-GATED
- **Quoted:** *"Providing local community interaction opportunities for **adults with developmental
  disabilities**. **This program accepts referrals through Developmental Services Ontario.**"*
  Funded *"fully by Ontario Ministry of Children, Community & Social Services."* 905-684-7111 **x 225**.
- **The gate is the finding:** no self-referral; the door is DSO-HNR.
- **URLs:** `https://www.ncil.ca/services-support/` **LOADED-OK (with browser UA)**.
- **Contact / address:** **122 Queenston Street, St. Catharines, Ontario, L2R 2Z3** · 905-684-7111
  x 222 · **administration@abilityforlife.ca**.
  ⚠ **Note the email domain: `abilityforlife.ca`, not `ncil.ca`.** `02_211index.md` already flagged
  `abilityforlife.ca`; this confirms it first-party from NCIL's own footer. Two live domains, one
  organisation.

---

## (b) ⭐⭐ Brain Injury Community Re-Entry (Niagara) — RURAL SERVICES, a Lake-Erie-shore-only programme
**Kind: (b).** BICR is reported as a body by `02_211index.md`. **`grep -ic "Rural Services"`: 0 / 0**;
0 prior findings files. **`bicr.org` has no `/sitemap.xml` (404, 594 bytes) and no `wp-json`** — the
site is flat `.shtml`, so the method is a link-scan of the home page (38 internal paths recovered).

### (b1) Rural Services — the catchment sentence is the finding
- **Quoted verbatim:** *"The Niagara Region is a diverse geographical area that has many smaller
  outlying communities with **limited programming, services and transportation systems** when
  compared to the larger centers within the region. For this reason, BICR has dedicated resources to
  provide services **along the rural shore of Lake Erie from Fort Erie to Wainfleet**. These services
  include: Group programming **in partnership with the Brain Injury Association of Fort Erie
  (BIAFE)**, is provided **two days per week (Mondays and Tuesdays)**. Group activities include
  cooking, guest speakers from the community, pet therapy, activation activities, social outings and
  group learning opportunities."*
- **⭐ "From Fort Erie to Wainfleet" is a sub-regional catchment** — Fort Erie, Port Colborne,
  Wainfleet — and the page states the *reason* (no transport, thin services), which is itself the
  routing insight.
- **Partner:** **Brain Injury Association of Fort Erie (BIAFE)** — already surfaced by
  `02_211index.md` (905-871-7789) as a separate municipality-specific body; **this is the first
  first-party evidence of what BIAFE actually delivers**, and it is joint with BICR.
- **URL:** `https://bicr.org/services/rural-services.shtml` **LOADED-OK**.
- **Confidence:** HIGH. **Already carried?** 0 / 0.

### (b2) ⚠ BICR ELIGIBILITY — read the whole thing, it excludes more than it admits
Verbatim from `https://bicr.org/services/eligibility/index.shtml` **LOADED-OK**:
- *"**Age Criteria: Individuals who are 18 years of age or older. Consideration is given to
  individuals 16 to 18 years of age.**"*
- *"**You must reside in Niagara Region.**"*
- *"Individuals must **engage in working toward a mutually agreed upon goal**."*
- *"The person has the **ability to participate and benefit from a rehabilitation program**. This
  includes formulating realistic mutually negotiated SMART goals…"*
- *"**Significant psychiatric challenges should be managed and should not preclude the individual
  from being able to participate in services.**"* — a soft but real mental-health exclusion.
- *"**Specialized nursing needs are addressed by other professional agencies.**"*
- *"BICR recognizes that **none of its existing supports are long term in nature** when medical,
  physical, or specialized care needs of the individual surpass the agency's scope of services."*
- **Waitlist, quoted:** *"There are times when, due to large number of applications, **a waiting list
  exists**. It is important to contact BICR early… When there is a waiting period for services, the
  Intake Coordinator will refer the individual to Case Coordination Services."*
- **How to apply:** Intake Referral form at `/services/eligibility/application.shtml`
  (**en français** at `/application-fr.shtml` — BICR is one of the few Niagara bodies with a French
  intake form). Intake Coordinator sends written material and screens for suitability.

### (b3) Supported Independent Living (the "Apartment Program") — NIAGARA FALLS, RENT GEARED TO INCOME
- **Quoted:** *"Based in the **city of Niagara Falls** this program provides transitional living
  opportunities for participants. Each individual lives in their own apartment with **rental costs
  geared to income**. A separate apartment is maintained for staff. Hours of support are based on the
  requirements of the participant… designed to help participants become more independent… over a
  period of **18 to 24 months**."*
- **⚠ It is transitional, not permanent** — 18–24 months is a stated limit, which changes how a
  family should plan around it.
- **URL:** `https://bicr.org/services/apartment-program.shtml` **LOADED-OK**.
- **Already carried?** `Supported Independent Living` hits 11 rows in `local_resources.csv` — **all
  other areas**; BICR's is new. Checked by reading, not by the string.

### (b4) Community Outreach Support Services (COSS) and Recreation / Leisure
- **COSS, quoted:** *"provides support to individuals living in the community. Each person receives
  individualized support from a **Case Facilitator**… Support to complete daily activities, e.g.
  budgeting, groceries, meal plans, cooking, household chores. Strategies to improve learning,
  problem solving and memory limitations."*
- **Recreation, quoted:** programming happens *"within a large open space called **THE HUB**"* and
  includes *"Art classes, Cooking sessions, Pre-Employment classes with supporting volunteering
  opportunities, Model Railway Club, Casino Games, **Music Therapy**, Music Trivia sessions, Cafe
  group, Fitness sessions, Pub Games, Education classes on understanding the brain, **Pet therapy**,
  themed dances, Movie-making sessions and **Laughter Yoga**."* Plus **WRAP (Work, Rest and Play)**,
  *"this group operates in partnership with the **Niagara Parks Commission**. BICR participants
  volunteer weekly to assist in seeding in greenhouses and maintaining gardens on the grounds."*
- **⭐ CURRENCY EVIDENCE FOR THE WHOLE AGENCY — two dated 2026 artifacts on the site:**
  `/resources/newsletters/pdf/newsletter-brainwaves/Brainwaves Summer 2026.pdf` and
  `/resources/pdf/leisure-guide/Learning and Leisure Summer 2026.pdf`. The leisure guide is described
  as *"the agency's **quarterly** publication"* with a Recreation Calendar. **A Summer 2026 quarterly
  is the strongest currency artifact found on any agency in this leg.**
- **Full service list (each its own page, each 0-hit as a named programme):** Apartment Program ·
  Educational Services · Residential Services · Vocational Program · Social Work Services ·
  Psychological Services · Community Outreach Support · Personal Effectiveness Training (P.E.T.) ·
  Rural Services · Volunteer Services · Recreational / Leisure Services · Case Coordination.

---

## (b) ⭐ Consumer/Survivor Initiative of Niagara (CSI Niagara) — FOUR MUNICIPALITIES, and a directory
**Kind: (b).** `03_cmsm.md` surfaced the agency from a provincial funding line (*"Consumer/Survivor
Initiative Of Niagara — $190,045"*). **0 hits in `data/`.** What is new here is the **first-party
site**, its programme detail and its **sub-regional catchment**.

- **What it is:** a peer-run (consumer/survivor-driven) mental-health self-help organisation.
- **Which municipalities — and it is NOT region-wide:** the organisation's own site scopes its
  flagship resource to *"programs and services in **Niagara Falls, Port Colborne, St. Catharines,
  and Welland**."*
- **Disability hook:** peer support for people living with ongoing mental-health challenges;
  services are built around **WRAP (Wellness Recovery Action Plan)** — quoted: *"CSI Niagara works
  with groups of **6-to-12 people** to develop a Wellness Recover[y] Action Plan"* — and the
  **Ontario Common Assessment of Need (OCAN)**.
- **Ages:** 16+ (per the healthline/registry record; **not stated on the org's own pages I loaded** —
  flagged rather than asserted).
- **⭐ "The Help Book"** — quoted: *"CSI Niagara has developed **'The Help Book'**, a valuable
  resource booklet with information about programs and services in Niagara Falls, Port Colborne,
  St. Catharines, and Welland."* **This is another curated local directory the sweep has not
  harvested.** → a verifier should obtain it.
- **French:** the site is bilingual and states the Help Book's French translation is in progress —
  *"Veuillez noter: la traduction française de « le livre d'aide » est en cours."*
- **How to apply:** intake by phone/email, **or via the Access Line 1-866-550-5205** (per the
  registry record) — which corroborates the Access Line block above from a second direction.
- **URLs:** `http://www.initiativeniagara.ca/eng/csiniagara-peersupport` **LOADED-OK** (31,528
  bytes, real body). Children: `/eng/csiniagara-calendar`, `/eng/csiniagara-peersupport-wrap`,
  `/eng/csiniagara-peersupport-ocan`.
  ⚠⚠ **THE SITE HAS NO WORKING TLS.** `https://www.initiativeniagara.ca/` fails with
  `curl: (35) LibreSSL/3.3.6: error:1404B410:SSL routines:ST_CONNECT:sslv3 alert handshake failure`.
  **HTTP works; HTTPS does not.** Per the brief this is a host property, not evidence the body is
  dead — but **any stored URL for this org must be `http://`, and a fetcher that force-upgrades to
  HTTPS will record a false death.** This is a live data-quality hazard for our own pipeline.
- **Currency evidence:** the site's own footer — *"**Last update | dernière mise à jour :
  2025-05-05**"* — plus the 2024-25 provincial funding line already in `03_cmsm.md`.
- **Corporate identity, quoted:** *"Incorporated on February 10, 1997… Ontario Corporation Number:
  **1169248**"*; *"CSI Niagara is funded by the **Ontario Ministry of Health**."*
- **Confidence:** **HIGH** on existence, catchment, funder and programme model; **MEDIUM** on the
  16+ age gate (registry-sourced, not on the pages I loaded).
- **Modality + provenance:** the agency name came from `03_cmsm.md`'s funding table; **one WebSearch**
  found the own-domain, which the funding table does not carry.

---

# CORRECTIONS TO CARRIED ROWS (both sides quoted, per the brief)

### ⭐ `prog_osp_west_hamilton` — the catchment is too narrow: CMHA NIAGARA IS A DELIVERY SITE
- **What we carry** (`data/programs.csv`, timestamp guard: `git log --oneline -1 -- data/programs.csv`
  → `4e8bb65 York accessible parking…`): id `prog_osp_west_hamilton`, name **"Ontario Structured
  Psychotherapy — West Region (Hamilton)"**, `jurisdiction_level=local_on`, **`area=Hamilton`**,
  `area_type=single_tier`, delivered by *"St. Joseph's Healthcare Hamilton and St. Joseph's Health
  Care London, with community partners."*
- **What the source says** (`https://niagara.cmha.ca/programs-services/`, LOADED-OK, `modified`
  2025-06-24): *"**CMHA Niagara is proud to be a partner and service delivery site of Ontario
  Structured Psychotherapy (OSP) in the province's West Region.**"*
- **The difference:** we scope the row to Hamilton as a single-tier area. The West Region has a
  Niagara delivery site. **This is a catchment widening, not a new row** — and the row's excellent
  exclusion list (*"YOU HAVE MODERATE OR SEVERE COGNITIVE IMPAIRMENT"*) should travel with it into
  Niagara unchanged.
- **Confidence:** HIGH.

### `Women's Place of South Niagara` — the name is RETIRED
- **What prior findings carry:** `01_municipal_sub_east.md` and `03_cmsm.md` both name **"Women's
  Place of South Niagara."** (0 hits in `data/` — this is a correction to the sweep, not to shipped
  data.)
- **What the source says** (CASON Community Resources PDF, April 2026, p.8): *"**Birchway Niagara**,
  Niagara Falls — **Previously known as Nova House & Women's Place of South Niagara**."*
- **The difference:** two predecessor names, one live successor. Per the brief's rule I looked for
  the successor before recording anything as gone — `birchway.ca` is live and is linked from NOHT's
  urgent/crisis page.

### `Niagara Aphasia Programme` — HDS calls it a "Centre"; the Region runs it, and it is 55+
- **What prior findings carry:** `03_cmsm.md` lists a **"Niagara Aphasia Program"** — *"supportive
  conversation groups online for individuals living with aphasia"*, **"no age gate stated."**
- **What the sources say:** **Hotel Dieu Shaver's** AAC partner page names it as **"Niagara Aphasia
  Centre"** (a body). A search of the operator resolves it to **Niagara Region's Seniors Community
  Programs**, based at the **Gilmore Community Hub**, phone **905-984-2621 / 1-877-212-3922**, and
  **"designed for older adults ages 55 years and up."**
- **The difference:** (i) HDS's name is drift — it is a **programme of the Region**, not a standalone
  centre; (ii) the *"no age gate stated"* reading is wrong — **there is a 55+ design**. Under the
  brief's rule 55–65 is still **in band**, so it stays in scope — but the row must say 55+.
- ⚠ **Confidence MEDIUM: the 55+ figure comes from a search summary, not from a page I loaded.**
  `niagaraaphasiacentre.ca` does **not resolve** (HTTP 000). **Verifier action: confirm on
  `niagararegion.ca/living/seniors/community-programs.aspx`.**

---

# LEADS (below the six-test bar — NOT candidates)

- **HOPE — "Helping Others Parent Effectively"** — an ADHD **parent/caregiver** support group, named
  and described on Pathstone's resource page: *"a parent/ professional-led support group for parents
  and caregivers of children/teens with ADHD. At HOPE meetings you can receive education, share
  concerns and suggestions and learn advocacy skills in a non judgemental setting with others who
  are living daily with similar ADHD challenges."* The link points **inward** to
  `pathstonementalhealth.ca/resource/attention-deficit-hyperactivity-disorder-adhd-group/`, which is
  **not in the `resource` CPT enumeration (only 2 records exist)** — so the target is gone or
  unpublished. **0 grep hits in `data/` and 0 in every prior Niagara findings file.** Status:
  a real named caregiver programme, currency unproven. Chase pending below.
- **PBO Niagara** (`pbogroup.ca/locations/pbo-niagara/`, wp-json 200, modified **2026-07-29**) —
  a **private** prosthetics & orthotics clinic, named on Hotel Dieu Shaver's AAC community-partner
  list. Private business ⇒ out of scope as a row, **but** it is the sort of body that appears on the
  ADP vendor registry, which `04_provlocal.md` already worked. Recorded, not proposed.
- **Rexall Home Health Care**, **Align Home Health Care** — private vendors on the same HDS partner
  list. Out of scope (private businesses). `Align Home` = 0 hits anywhere; recorded so it is not
  re-chased.

---

- **Community Palliative Care and Wellness (`cpcw.ca`)** — named on NOHT's Caregiver Supports page
  (modified 2026-08-18). **0 / 0.** Own site not loaded this pass. May or may not be the same body as
  the "NOTL Community Palliative Care Service" in `01_municipal.md` — **do not merge them without
  checking**; `01_municipal.md`'s is NOTL-scoped and this one is listed region-wide.
- **Hamilton Health Sciences – Niagara West Palliative Care Team** — surfaced in a search result set
  alongside Hospice Niagara's region-wide PCOT. **0 / 0.** ⭐ A *west-Niagara-specific* clinical team
  run from outside the region is exactly the in-scope-from-outside case; **worth a verifier's time.**
- **Niagara Aphasia Centre** — HDS names it as a body; the operator resolves to Niagara Region
  Seniors Community Programs (see CORRECTIONS). `niagaraaphasiacentre.ca` does not resolve.
- **Youth Resources Niagara** — named inside Pathstone's Youth Mental Health Court Work programme
  description as a community partner. **0 / 0 everywhere.** `youthresourcesniagara.com` **does not
  resolve (HTTP 000)**. Per the brief the next step is a **registry**, not another domain probe —
  not done this pass.
- **Horse Sense for Kids** — Pathstone partner delivering **equine-assisted therapy**; quoted:
  *"Pathstone and Horse Sense for Kids are partnering to provide equine assisted therapies for
  children, youth, and families in the Niagara Region. Currently, our clients who participate in our
  **Day Treatment** programming are able to attend."* ⚠ **The access route is through Pathstone Day
  Treatment, not open referral** — that is the honest read. `horsesenseforkids.ca` **does not
  resolve (HTTP 000)**. **0 / 0.**
- **Dr. Agnihotri (Lifestyle Medicine, community paediatrician)** — a named Pathstone partner with a
  dedicated referral route (*"Get a Referral to Dr. Agnihotri"*). **0 / 0.** A private practice, so
  likely out of scope as a row — but the **Lifestyle Wellness Clinic** it powers is a Pathstone
  programme with **self-referral**, which is in scope and is recorded above.
- **NYCSI (Niagara Youth Court Screening Initiative)** — named in Pathstone's court-work programme:
  *"involved with the NYCSI… screening process at **all youth court dates in both St. Catharines and
  Welland court locations**."* **0 / 0.** A screening mechanism, not a service a family applies to.
- **The Lions Foundation of Canada Dog Guides** — a Pathstone partner providing a **facility support
  dog** ("Zane"). The dog is Pathstone's, not a client's — **this is NOT a service-dog route for a
  family** and should not be recorded as one. Noted so nobody mis-reads it.
- **John Howard Society of Niagara** (`jhs-niagara.com`, 200) — runs **R.I.S.E / Pathways** with DSBN
  and CASON, and hosts the **Youth Wellness Hub Welland site**. Own site not enumerated. **0 / 0.**
- **Niagara Regional Native Centre** (`nrnc.ca`, 200) — runs **Abbey House** (NOTL transitional
  residence for Indigenous women in crisis) and an **event directory** of healing circles, quoted:
  *"Do not have to be Indigenous to attend."* **0 / 0.**
- **ARID Recovery Homes** (`aridhomes.ca`, 200) · **Segue Clinic** (`segueclinic.com`, 200) ·
  **Wayside House** (only a healthline record on CASON's list) — all **0 / 0**, all recovery/addiction
  housing or clinics, none enumerated.
- **AccessLine Niagara** (`accesslineniagara.com`, 200, 11,328 bytes) — almost certainly the web
  front of the Mental Health and Addictions Access Line. **Merge, don't duplicate.**
- **Wellspring Niagara** (`wellspring.ca/niagara/`) — cancer support, named on NOHT's chronic-disease
  page. ⚠ **Blocked: the host returns a Cloudflare "Checking your browser…" interstitial to `curl` —
  a 200 that is not content.** Recorded per the false-200 rule. **0 in `data/`**; appears in
  `06_snowball_subA_funders.md`.
- **MINT Memory Clinic** (`mintmemory.ca`) · **Heart Niagara** (`heartniagara.com`) · **Pain Care
  Clinic** (`paincareclinics.com`) · **Niagara Medical Group FHT** (`niagaramedicalgroup.com`, runs
  an **Arthritis Society Occupational and Physiotherapy** programme) · **Portage Medical FHT**
  (`portagemedicalfht.ca` — diabetes + memory clinic) · **Smithville FHT**
  (`smithvillefht.ca/our-clinic/programs/`) — **all 0 hits in `data/`**, all named on NOHT's
  chronic-disease page, none loaded. **Every FHT programme found in this leg was rostered-patients-
  only, so assume that gate until a page says otherwise.**
- **Niagara Falls Community Health Centre** — ⚠ **two domains.** `niagarafallschc.ca` returns 200 but
  only **16,936 bytes and no `wp-json`**; NOHT links the CHC's programme at **`nfchc.ca`**
  (`/kinesologyandoccupationaltherapy` — note the misspelling is in the real URL). **Use `nfchc.ca`.**
  CASON's April-2026 directory describes it: *"Non-profit, community governed, multi-service health
  centre that provides primary health care… at **no cost**. Some services include **mental health
  counselling**, general practitioners, 2SLGBTQ+ worker & supports, dental, nutrition, groups."*
  905-356-4222. **0 hits in `data/`.**
- **Niagara Health — Stroke Centre · Cardiac Health and Rehabilitation · Geriatric Assessment
  Program · Cancer Care/Oncology · Diabetes Education Centre · Asthma Clinics · Kidney Care Program ·
  Lung Diagnostic Assessment Program · Complex Care** — all present as `/site/<slug>` pages in
  Niagara Health's sitemap, all **0 hits in `data/`**, none fetched individually. The sitemap
  (2,994 URLs) is the enumeration; a verifier can work it directly.
- **Hotel Dieu Shaver inpatient/specialty extras** — Therapeutic Recreation's **"Caregiver Support
  Group"** and **"Coffee Hour (Peer Support Group)"**, the **Therapeutic Pool** (*"pediatric
  disabilities"* named among its applications) and the **simulated Apartment**. ⚠ These read as
  **inpatient amenities**; the page does not say a community caregiver may attend. **Lead, with the
  ambiguity stated.**
- **Performance Mobility** and **Silver Cross Stores (St. Catharines)** — the only two entries on
  NOHT's entire **Mobility Resources** page. Both **private retailers** ⇒ out of scope as rows.
  ⚠ **But record the finding itself: NOHT's public mobility-equipment page names TWO PRIVATE STORES
  AND NOTHING ELSE** — no loan cupboard, no ADP explainer, no funding route. That is a real gap in
  the region's own front door and a place where this project can be better than the local system.
- **Age Friendly Niagara** (`agefriendlyniagara.com`) — an "Older Adult InfoLink" directory surfaced
  in search. Mostly 55+/65+, so largely out of band, but it is another non-211 local index.
- **Boys and Girls Club of Niagara youth housing** (`bgcn.ca/programs/youth-housing/`), **Gatekeepers**
  (`niagararegion.ca/living/seniors/gatekeepers.aspx`), **Métis Nation of Ontario mental health and
  addictions**, **Feed Niagara**, **Niagara Sexual Assault Centre** (`niagarasexualassaultcentre.com`)
  — all linked from NOHT's Urgent/Crisis page; dispositions above or already in prior findings.
- **HOPE — "Helping Others Parent Effectively"** (ADHD caregiver group) — see the earlier lead;
  Pathstone's link points at a `resource` CPT record that **no longer exists in the enumeration**.

---

# HUNT RECORD

Run date **2026-08-21**. Model **claude-opus-5**. **Sub-agents spawned: NONE** (forbidden by task).
Approximate wall time: one continuous session. **Tool calls: ~66. WebSearch calls: 4.**

## **I ran out of search: no.**
I used **4 of my 25-call WebSearch allowance**, and the whole leg was otherwise driven by direct URL
probing, `wp-json` REST enumeration, `sitemap.xml` and one `r.jina.ai` proxy call. Nothing in this
leg was blocked by search budget. **What I ran out of was not search — it was breadth: the NOHT
Resource Navigator alone has 24 category pages and I read 6.**

## Method, in the order it actually ran
1. Read the finder brief in full. Enumerated existing Niagara findings headings (19 files) to build a
   dedupe baseline *before* touching a single agency site.
2. Wrote the output file with a stub, per the write-early rule, and re-saved it three more times
   during the run (after Pathstone, after the NOHT/BICR/NCIL wave, after the leads).
3. Probed all named agency domains in batches with `curl --compressed -L -o /dev/null -w`, recording
   status **and body size** for every one.
4. For each live host: `wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified` first, then
   `wp-json/wp/v2/types` to find custom post types, then `sitemap.xml`, then a raw link-scan.
5. Went straight for the pages that name OTHER organisations — partner lists, resource pages,
   community-partner directories — and chased each named body one level onto its own site.
6. `grep -ic` against `data/local_resources.csv` + `data/programs.csv` and `grep -il` against
   `notes/w1_pool/niagara/findings/*.md` for **every** name before flagging it, and **read the
   matching rows** wherever a string hit, rather than trusting the string.

## The wp-json / custom-post-type leg — this is where the value was
| Host | `wp/v2/pages` | Custom post types found | Yield |
|---|---|---|---|
| `pathstonementalhealth.ca` | **200, 66 pages** | `event_listing`, `annual-reports`, `career`, `news`, **`resource`**, **`service`** | ⭐⭐ `service` returned **26 full programme records with `content`** — the single richest pull of the leg. `resource` returned only **2** records, one of which is the whole external-resource directory. |
| `niagara.cmha.ca` | **200, 52 pages** | `program`, `event`, `award`, `brochure`, `mec-events`, `wpsl_stores` | ⚠ **`program` returned `n=0` — an empty CPT.** The programmes live on ordinary pages. **A registered-but-empty CPT is a silent zero**; had I stopped there I would have recorded CMHA Niagara as having no programmes. |
| `cason.ca` | **200, 47 pages** | — | ⭐ Exposed `about/partners`, `partnership-programs`, `addictions-supportive-housing-program-ash`, and a page whose slug is a mangled URL (`https-cason-ca-wp-content-uploads-2026-04-community-resources-pdf`) that fronts a **26-page community directory PDF**. |
| `positivelivingniagara.com` | **200, 51 pages** | — | Harm reduction / HIV; `about/funders-partners`, `priority-populations`, CTS, PrEP clinic, SHaRP. Not chased to candidate depth this pass. |
| `noht-eson.ca` | **200, `x-wp-total: 83`** | — | ⭐⭐ **24 Resource Navigator category pages with `modified` dates.** |
| `pbogroup.ca` | **200, 26 pages** | — | Private prosthetics/orthotics chain; `locations/pbo-niagara` modified 2026-07-29. Out of scope. |
| `www.ncil.ca` | **406 → 200 with browser UA**, 4 pages | — | See the 406 finding. |
| `bicr.org` | **no wp-json, no sitemap** | — | Flat `.shtml`; recovered 38 internal paths by link-scanning the home page. |
| `www.bridgeschc.ca` | **404 (840 b)** | — | Wix, not WordPress. The 404 is not a block. |
| `www.hospiceniagara.ca` | **404 (14,364 b)** | — | ⚠ The 404 body is a styled HTML error page — it looks like content. `sitemap_index.xml` likewise 404s. |
| `www.niagarafallschc.ca` | **200 but not JSON, 16,936 b** | — | Wrong domain; the live programme host is `nfchc.ca`. |
| `www.distresscentreniagara.com` | **not JSON** | — | HubSpot CMS. |
| `www.westniagaramentalhealth.com` | **not JSON** | — | Squarespace; `sitemap.xml` gave 19 URLs, and the nav gave 8 more the sitemap omits. |

## Every source and query I ran, including the empty ones
**Direct probes that returned a live body:** `bicr.org` (200) · `niagara.cmha.ca` (200) ·
`www.ncil.ca` root (200) · `www.hoteldieushaver.org` (+`sitemap.xml`, 200, 64 non-blog URLs) ·
`pathstonementalhealth.ca` (200) · `www.bridgeschc.ca` (200, 132,982 b) · `www.niagarafallschc.ca`
(200, 16,936 b) · `www.hospiceniagara.ca` (200, 30,130 b) · `positivelivingniagara.com` (200) ·
`pbogroup.ca` (200) · `www.distresscentreniagara.com` (200, 15,640 b) · `www.eccdc.org` (200) ·
`cason.ca` (200) · `alzheimer.ca/niagara` (200, via `alzheimerniagara.ca` redirect) ·
`www.niagarahealth.on.ca/site/sitemap` (200, **125,434 b, 2,994 URLs**) ·
`www.westniagaramentalhealth.com` (200) · `www.jhs-niagara.com` (200) · `niagaranorthfht.ca` (200) ·
`aridhomes.ca` (200) · `segueclinic.com` (200, http→https) · `nrnc.ca` (200) ·
`accesslineniagara.com` (200) · `www.startmeupniagara.ca` (200) · `www.familysupportniagara.com`
(200) · `noht-eson.ca` (200) · `wellandmcmasterfht.com` (200) ·
`www.initiativeniagara.ca` **over HTTP only** (200, 31,528 b).

**EMPTY / FAILED PROBES — every one:**
| URL | Result | Handling |
|---|---|---|
| `https://www.pathstone.ca/` | **HTTP 000** — does not resolve | Settled by finding the live domain `pathstonementalhealth.ca`; no registry step needed |
| `https://www.gatewayniagara.ca/` | **HTTP 000** | ⚠ **Gateway Residential and Community Support Services of Niagara was on my task list and I did NOT settle its domain.** Per the brief the next step is a registry, not another probe. **NOT DONE — stated plainly.** |
| `https://casoncommunity.ca/` | **HTTP 000** | Wrong guess; correct host is `cason.ca` |
| `https://www.cssn.ca/` | **HTTP 000** — and BICR's partner page still links `http://www.cssn.ca` | ⚠ **Community Support Services of Niagara's domain does not resolve.** CSSN is on my task list, is on prior findings (`Happy in my Home`, `Snow Buddies`, volunteer driver transport), and carries **$2,332,197** in provincial funding per `03_cmsm.md`. **A dead domain on a funded agency is a finding in itself — and a stale link on BICR's live page.** NOT settled by registry. |
| `https://csinitiative.ca/` | **HTTP 000** | Resolved via search → real host is `initiativeniagara.ca` |
| `https://niagaraaphasiacentre.ca/` | **HTTP 000** | Resolved via search to a Niagara Region programme |
| `https://www.youthresourcesniagara.com/` | **HTTP 000** | Unresolved → LEADS |
| `https://horsesenseforkids.ca/` | **HTTP 000** | Unresolved → LEADS |
| `https://www.earlyyearsniagara.org/` | **HTTP 000** | Not chased (children's-services silo, covered by `03_cmsm_sub2`) |
| `https://www.initiativeniagara.ca/` | **curl (35) TLS handshake failure** | HTTP works. **Host has no working TLS** — recorded as a pipeline hazard, not a death |
| `https://www.ncil.ca/sitemap.xml` and `/wp-json/…` | **HTTP 406, 300 b** | **Solved with a desktop Chrome UA + Accept headers → 200** |
| `https://bicr.org/sitemap.xml` | **404, 594 b** | Link-scanned the home page instead (38 paths) |
| `https://www.hospiceniagara.ca/sitemap_index.xml` | **404 with a styled HTML body, 14,364 b** | Caught by reading the body, not the status |
| `https://www.niagarapolice.ca/en/what-we-do/coast.aspx` | **200 carrying "Page Not Found"** | ⚠ **A false 200.** The page itself says *"This is most likely because we've launched our **new website**."* Per the brief, **after a relaunch a 404 means "URL moved," never "programme ended"** — COAST is not recorded as gone; the NRP link is recorded as rotten. |
| `https://wellspring.ca/niagara/` | **200 carrying "Checking your browser…"** | ⚠ **Cloudflare interstitial — a false 200.** Recorded as blocked |
| `noht-eson.ca/resourcenavigator/caregiver-support/`, `/rehabilitation-and-pain-management/` | **404 rendered as "Sorry, the post you are looking for is not available"** | My guessed slugs. Real slugs came from wp-json: `caregivers`, `rehabilitation_pain` |
| `niagara.cmha.ca/wp-json/wp/v2/program` | **200, `n=0`** | An empty registered CPT — a silent zero |
| `pathstonementalhealth.ca/walk-in-clinics/` via plain `curl` | **200, nav-only body** | Solved with `https://r.jina.ai/https://…` which returned the full client-rendered clinic list |
| `westniagaramentalhealth.com/community-connections`, `/dbtmf`, `/up-group`, `/aboutus` | **200, empty content** | In the nav, render nothing to a fetch. **Recorded as empty, NOT as absences** |
| `niagaranorthfht.ca/programs/care-for-the-caregiver` | **200, "0 events found"** | **Recorded as unproven currency, not as a verified absence** |
| `grep -oE 'href="[^"]+"'` on any NOHT page | **returned only theme chrome** | The Enfold theme writes `href='…'` in single quotes. Fixed with `href='[^']+'` |

## WebSearch log — all 4, every one with "Ontario" or an unambiguous Niagara term appended
1. `"Niagara Aphasia Centre" Ontario` → no such body; surfaced "Niagara Aphasia Program" + phones.
2. `"Niagara Aphasia Program" 905-984-2621 Ontario who runs` → resolved the operator to **Niagara
   Region Seniors Community Programs, Gilmore Community Hub, "older adults ages 55 years and up."**
3. `"Niagara Palliative Care Outreach Team" Ontario` → resolved PCOT to **Hospice Niagara**, and
   surfaced both `noht-eson.ca/resourcenavigator/` (which became the biggest find of the leg) and a
   separate **Hamilton Health Sciences – Niagara West Palliative Care Team**.
4. `"Consumer/Survivor Initiative" Niagara Ontario peer support mental health St. Catharines` →
   resolved the live own-domain `initiativeniagara.ca` and the four-municipality catchment.

⛔ **211 STOP — OBSERVED.** I did **not** navigate, fetch or enumerate `211ontario.ca`,
`niagara.211centralsouth.ca` or `ementalhealth.ca` at any point. Search engines returned URLs on
those hosts in results 1, 3 and 4 above; **I did not follow any of them**, and no fact in this file
is sourced from them. Where a search *summary* carried a fact I could not verify first-party (CSI
Niagara's 16+ gate; the aphasia programme's 55+ design) I have said so in the block and marked
confidence down.

⚠ **STATING THE RECALL LOSS, per the brief.** This modality's normal safety net for "which small
bodies exist in this area" was the 211 index. Without it, my discovery of *organisations* ran
entirely through **partner and resource pages published by larger agencies**. That biases toward
bodies that are well-connected enough to appear on someone else's page, and **systematically misses
the small, unaffiliated body whose disability hook sits only in its own eligibility prose** — the
37%/76% class the brief measures. **Two mitigations I did find and would hand to the next area:**
the **Niagara Ontario Health Team Resource Navigator** (`noht-eson.ca`, 24 curated category pages,
not a 211 property) and the **dated agency-published PDF directory** (CASON's 26-page April-2026
Community Resources booklet). Both are outside the stop and both produced first-party bodies.

## Verified absences — with grain and method
1. **`niagara.cmha.ca` publishes no dedicated COAST page.** *Grain:* the complete `wp/v2/pages`
   enumeration, **all 52 records**, plus `wp/v2/types` (which showed the `program` CPT is empty).
   *Method:* full REST enumeration, not keyword search. *What this does and does not mean:* COAST
   Niagara demonstrably **exists** (Niagara Health's directory and CASON's April-2026 booklet both
   carry it at 1-866-550-5205); what is absent is a first-party CMHA page for it. **This is an
   absence about a WEB PAGE, not about a service.**
2. **Niagara Health's public `/site/sitemap` contains no page for a young-onset dementia programme.**
   *Grain:* all 2,994 URLs in the sitemap. *Method:* filtered the full URL list. *Caveat:* this
   settles Niagara Health only. **It does NOT settle the Alzheimer Society of Niagara Region**, whose
   own site I did not enumerate — so the task's young-onset-dementia question is **NOT answered**.
3. **NOHT's Mobility Resources page names only two bodies, both private retailers.** *Grain:* the
   entire `/resourcenavigator/mobility/` page. *Method:* full outbound-link extraction (single-quote
   corrected). This is a **universal-service-style finding**: the region's own front door offers no
   public equipment-funding route on that page.
4. **Pathstone runs no in-person walk-in clinic in Port Colborne, Thorold, Wainfleet, West Lincoln or
   Niagara-on-the-Lake, and only virtual service in Fort Erie, Grimsby and Beamsville/Lincoln.**
   *Grain:* the complete municipality list rendered on `/walk-in-clinics/`. *Method:* `r.jina.ai`
   proxy read of the client-rendered page — the five in-person sites and the three virtual-only
   municipalities are named, and the other four are not named at all. ⚠ **The last four are "not
   named," which is weaker than "excluded" — I have not asserted they are excluded.**
5. **There is no RAAM clinic outside St. Catharines, Niagara Falls and Welland.** *Grain:* the four
   sites listed in CASON's April-2026 directory. *Method:* dated partner directory. ⚠ **Weak grain —
   this is a partner's list, not Niagara Health's own page, which did not render to `curl`.**

## What I did NOT reach — stated plainly so no one reads this leg as converged
- **Gateway Residential and Community Support Services of Niagara** — domain unresolved, **no
  registry step attempted.** On my task list. **NOT DONE.**
- **Community Support Services of Niagara (CSSN)** — `cssn.ca` does not resolve. On my task list.
  **NOT DONE**, and the dead domain is itself worth chasing.
- **Alzheimer Society of Niagara Region** — reached only as a link target. **The young-onset dementia
  question in my task is UNANSWERED.** Its own programme guide exists at
  `alzheimer.ca/niagara/sites/niagara/files/documents/program-guide-niagara.pdf` (surfaced in search,
  **not fetched**) — that PDF is the obvious next step.
- **Positive Living Niagara** — 51 pages enumerated, **zero fetched**. Its `about/funders-partners`
  and `priority-populations` pages are unread snowball surfaces.
- **18 of NOHT's 24 Resource Navigator categories** — including `children-youth`,
  `basic-needs-and-social-supports`, `transportation`, `2slgbtq`, `parenting-families-support`,
  `indigenous-health-and-community-services`, `french-health-and-community-services`,
  `older-adult-care`, `palliative-care-end-of-life-care` and `mental-health-addictions`. **This is
  the largest unworked surface I found and I would hand it to a dedicated agent.**
- **CASON's 26-page Community Resources PDF, pages 23–26** (libraries and misc) — skimmed, not mined.
- **CSI Niagara's "The Help Book"** — named, not obtained.
- **Niagara Health's individual clinic pages** — `/site/stroke-centre`, `/cardiac-health-and-
  rehabilitation`, `/geriatric-assessment-program`, `/eating-disorder-program`, `/hepatitis-c-care`,
  `/addictionrecoveryservices`, `/childandadolescentoutpatient`, `/diabetes-education-centre`,
  `/asthma-clinics`, `/kidney-care-program`, `/lung-diagnostic-assessment-program`. **Three of these
  I fetched and got a nav-only render** — they need a browser or the jina proxy.
- **Bridges CHC and Niagara Falls CHC beyond one programme each.**
- **The Pathstone `/innovative-partnerships/`, `/peer-to-peer-support/`, `/family-engagement/` and
  `/lead-agency/` pages** — all render client-side to `curl`; only `/walk-in-clinics/` was worth a
  proxy call from my budget.

## Tooling findings worth propagating to the tree
1. **`ncil.ca`'s HTTP 406 is a User-Agent block, and a browser UA alone clears it.** Bare `curl
   --compressed` gets **406, 300 bytes** on `/sitemap.xml` and on `/wp-json/…`; the identical
   request with a desktop Chrome UA + `Accept:`/`Accept-Language:` headers returns **200 with a real
   JSON body**. No proxy, no browser needed. **The root `/` 200s either way — so the root probe is
   the misleading one:** it looks like the site is open when the subpaths are not.
2. **`pathstone.ca` does not resolve** (HTTP 000). The live domain is **`pathstonementalhealth.ca`**.
3. **`cmhaniagara.ca` is not the live host** — it is `niagara.cmha.ca`.
4. **`bicr.org` has no `/sitemap.xml`** (404, 594 bytes) and no `wp-json` — link-scan only.
5. **Hotel Dieu Shaver publishes a real `/sitemap.xml`** (200, 6,490 bytes, 64 non-blog URLs) on the
   Tymbrel CMS, and it exposes `outpatient-aac-communitypartners` — **a partner list that is not
   linked from any menu.** Same CMS as Niagara Health, whose `/site/sitemap` is an HTML page listing
   **2,994 URLs**. ⭐ **Tymbrel sites: go to the sitemap first, always — both of this leg's biggest
   partner-directory finds were sitemap-only pages.**
6. ⭐ **A registered-but-EMPTY WordPress custom post type is a silent zero.** `niagara.cmha.ca`
   declares a `program` CPT and `wp/v2/program` returns `n=0` while the programmes sit on ordinary
   pages. **Always enumerate `wp/v2/pages` as well as the CPT**, and never read `n=0` as "no
   programmes."
7. ⭐ **The Enfold/Avia WordPress theme writes `href='…'` in SINGLE quotes.** A double-quote link
   extraction returns only theme chrome and reads exactly like "this page links nowhere."
8. ⭐ **Do not guess WordPress slugs from visible link text.** On `noht-eson.ca` the labels
   "Caregiver Support" and "Rehabilitation and Pain Management" map to `caregivers` and
   `rehabilitation_pain` (underscore). The 404 renders as friendly prose, not as an error.
9. **`x-wp-total` on a `?per_page=1` HEAD request gives the exact page count for free** before you
   decide whether to page.
10. **`https://r.jina.ai/https://…` cleanly rendered a client-side WordPress page** that plain `curl`
    returned nav-only (Pathstone's walk-in clinic map). One call, complete result.
11. **A styled 404 body can be 14 KB.** `hospiceniagara.ca/sitemap_index.xml` returns a full HTML
    error page. **Size is not a proxy for success** — read the body.
12. ⚠ **A host with broken TLS will be recorded as dead by any fetcher that upgrades to HTTPS.**
    `initiativeniagara.ca` serves fine over HTTP and fails the TLS handshake. This is a hazard for
    our own freshness pipeline, not just for this sweep.
