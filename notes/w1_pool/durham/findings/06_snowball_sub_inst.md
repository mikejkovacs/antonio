# 06 — Snowball sub-agent: Public Accounts (Durham) + INSTITUTIONS AS PROVIDER SURFACES

Model: claude-opus-5. Sub-agents spawned: NONE (task forbids).
STATUS: **COMPLETE.** Both legs worked. 0 sub-agents. 6 of 20 WebSearch calls used — I did NOT run out of search. Hunt record: `06_snowball_sub_inst_hunt.md`.

---

# LEG 1 — `public-accounts-detailed-schedule-of-payments`, Durham recipients

## Instrument and method (so a verifier can reproduce it)

- CKAN: `https://data.ontario.ca/api/3/action/package_show?id=public-accounts-detailed-schedule-of-payments` → **LOADED-OK**, JSON, `metadata_modified 2025-11-14T15:10:12`. 24 CSV resources, FY2014-15 → **FY2024-25**.
- Pulled the **2024-25 EN** resource (the newest fiscal year published):
  `https://data.ontario.ca/dataset/56c9a95f-c7b6-40ee-a4b8-d2343e51c83d/resource/1677dc37-00e5-437a-bb39-c918b243f9a9/download/1677dc37-00e5-437a-bb39-c918b243f9a9.csv`
  → **LOADED-OK**, 1,931,765 bytes, 15,570 data rows. Columns: `Amount $, Ministry, Category, Payment Detail, Recipient, Statutory, Additional Detail`.
- **ENUMERATED, not grepped** (per the brief's documented place-name-scan miss): I dumped the **full 1,187-recipient MCCSS Transfer Payments list** and read it end to end, then ran a separate all-ministry place-name pass. The full-list read is what caught `New Leaf`, `Crest Support Services (Meadowcrest)` and `Safehope Home` as Durham-name-free candidates, and the all-ministry pass is what caught **Durham Deaf Services Inc** (MLITSD, not MCCSS) and the three **Health**-ministry respiratory/equipment vendors.
- ⚠ **Structural limits of this instrument, stated up front:** (a) the file has **NO address column** — a recipient is placed in Durham by corporate name or by separate first-party check, never by the file; (b) there is a **$120,000 floor** for transfer payments — everything below it is swallowed by the single line `Accounts Under $120,000/Comptes Inférieurs À 120 000$ = $6,269,803,760`, so **a Durham agency's ABSENCE from this file is NOT evidence of anything** (Precious Minds, Aja Support Services and Brodie — all already in this sweep — are absent for exactly this reason); (c) a recipient is the **corporate** entity, so a provincial agency delivering into Durham (Kerry's Place $73.8M, Karis Disability Services $188.2M, Deafblind Ontario Services $23.0M, Reena $73.3M) is indistinguishable here from one that does not.

## ⭐ CURRENCY VALUE — state it explicitly

**A body appearing in the FY2024-25 Detailed Schedule of Payments was operating, and receiving ministry money, in fiscal 2024-25 (1 Apr 2024 – 31 Mar 2025).** That is a **dated, first-party, Government-of-Ontario artifact** — it is exactly the six-test bar's weakest leg (test 6, evidence of current operation), and it is stronger than a live web page, because a page can outlive a program while a payment cannot. It is published by Treasury Board Secretariat and the dataset's own `metadata_modified` is 2025-11-14.

**What it does NOT prove:** it proves the *organisation* was funded, not that any *named program* still runs. Use it as currency evidence for a PROVIDER row; a PROGRAM row still needs its own dated artifact.

## The Durham recipient list — FY2024-25

Amounts are summed across all payment lines for that recipient in that ministry.

### Already in the sweep (currency now upgraded to a dated provincial artifact)

| Recipient (as published) | FY2024-25 $ | Ministry |
|---|---|---|
| Grandview Children's Centre | 136,239,915 | MCCSS |
| Regional Municipality of Durham | 120,924,960 | MCCSS |
| Regional Municipality of Durham | 68,663,201 · 66,001,994 · 40,083,497 · 190,011,163 · 20,898,364 · 16,080,631 | Health · LTC · MMAH · Education · MTO · MLITSD |
| Canopy Support Services | 31,685,198 | MCCSS |
| Lakeridge Health | 725,125,533 · 32,380,320 · 230,658 | Health · LTC · **MCCSS** |
| Ontario Shores Centre for Mental Health Sciences | 164,313,052 | Health |
| Canadian Mental Health Association – Durham | 15,986,254 | Health |
| Community Care Durham | 14,287,083 | Health |
| Durham Community Health Centre | 13,019,723 + 347,336 | Health + MCCSS |
| Brock Community Health Centre | 6,422,939 | Health |
| Abilities Centre | 3,110,323 | MCCSS |
| Alzheimer Society of Durham Region | 2,345,284 | Health |
| Brain Injury Association of Durham Region | 2,196,282 | Health |
| Catholic Family Services of Durham | 897,681 | MCCSS |
| Community Development Council Durham | 160,875 | MLITSD |
| John Howard Society of Durham Region | 976,049 + 208,789 | MCCSS + MLITSD |

### ⭐ NOT already known to the sweep — the payoff of this leg

Checked with `grep -h '^### ' notes/w1_pool/durham/findings/*.md` (362 headings) **and** `grep -i` against `data/local_resources.csv` + `data/programs.csv`. Both empty for every row below.

| # | Recipient (as published) | FY2024-25 $ | Ministry | Why it matters |
|---|---|---|---|---|
| N1 | **Durham Association for Family Resources and Support (DAFRS)** | 9,486,424 | MCCSS | Named in the sweep's prose but **NOT in `data/`** (data=0) — this is the dated funding proof for it |
| N2 | **Participation House Project (Durham Region) Inc** | 6,053,359 | MCCSS | `data/` carries Participation House **Toronto** and **Markham** — different corporations. NEW ROW, not an edit. |
| N3 | **Resources for Exceptional Children and Youth – Durham Region (RECY)** | 6,398,875 + 499,049 | MCCSS + Health | The Health line is the non-obvious one — RECY is funded by TWO ministries |
| N4 | **Lake Ridge Community Support Services** | 1,757,044 | MCCSS | ⚠ **"Lake Ridge" (two words) is a DIFFERENT body from "Lakeridge Health"** — both appear in this file, both are Durham, and confusing them is a live risk |
| N5 | **Durham Family Court Clinic** | 1,654,433 + 160,685 | MCCSS + Health | **Zero sweep hits, zero `data/` hits.** Court-ordered and voluntary child/youth clinical assessment |
| ~~N6~~ | ~~New Leaf: Living and Learning Together Inc~~ | 14,789,016 | MCCSS | ⛔ **STRUCK — NOT A DURHAM BODY.** First-party check (newleaf.ca) places it in north-east York Region and South Simcoe. See the Leg 1 Addendum. Left visible on purpose: it is the worked example of this instrument's failure mode. |
| N7 | **Durham Deaf Services Inc** | 145,865 | **MLITSD** | Found only by the all-ministry pass — it is NOT an MCCSS recipient |
| N8 | **Boys and Girls Club of Durham** | 467,651 + 644,074 | MCCSS + **Tourism, Culture and Sport** | Two ministries; the MTCS line is the recreation-inclusion money |
| N9 | **AIDS Committee of Durham** | 926,426 | Health | Zero sweep hits |
| N10 | **Victorian Order of Nurses Durham Region Community Corporation** | 1,050,000 | Health | ⚠ `data/` carries **VON Hamilton** (`loc_von_hamilton`) only — a separately incorporated branch. NEW ROW, not an edit. |
| N11 | **Durham Medical (1983) Ltd.** | 3,092,424 | Health | A **Health-ministry–paid equipment vendor** in Oshawa — this is the ADP/home-equipment supply layer |
| N12 | **Inspiair Durham Inc.** (Ont. Corp #1000492666) | 478,721 | Health | Home respiratory vendor |
| N13 | **Durham Home Respiratory Services Inc.** (Ont. Corp #002062241) | 335,151 | Health | Home respiratory vendor |
| N14 | **Safehope Home** | 706,372 | MCCSS | Place-name-free; Oshawa-based |
| N15 | **Crest Support Services (Meadowcrest) Inc** | 4,668,745 | MCCSS | Place-name-free candidate |
| N16 | **Durham Family & Cultural Centre** | 695,000 | Citizenship and Multiculturalism | |
| N17 | **Durham Mediation Centre Inc.** | 395,667 | Attorney General | |
| N18 | **Community Living Ajax-Pickering and Whitby** | 10,512,049 | MCCSS | In sweep prose, **`data=0`** |
| N19 | **Community Living Durham North** | 19,703,660 | MCCSS | In sweep prose, **`data=0`** |
| N20 | **Community Living Oshawa/Clarington** | 23,089,382 | MCCSS | In sweep prose, **`data=0`** |
| N21 | **Bethesda-House of Mercy (Bowmanville)** | 988,086 | MCCSS | Clarington. ⚠ See scope note — likely VAW shelter, disability hook unproven |
| N22 | **Pickering Sports Medicine & Wellness Centre** | 480,584 | Health | ⚠ Private clinic — flagged, probably out of scope |
| N23 | Literacy Council of Durham Region / Literacy Network of Durham Region | 129,309 / 163,950 | MLITSD | Adult literacy — disability hook unproven, LEAD only |

### Excluded on scope from this file (recorded so the next agent does not re-walk them)

- **Oshawa Senior Citizens Centre** — $255,685 (Seniors & Accessibility) + $1,543,263 (Health). **65+-only → OUT** per brief scope.
- Durham District School Board ($1.038B), Durham Catholic DSB ($286M), Kawartha Pine Ridge DSB ($488M), PVNC Catholic DSB ($225M) — school boards, Education. Not provider rows; the SEAC/special-education leg is another agent's.
- Durham Regional Police Services Board, Durham Radio, Durham Reporting, Durham-Metro Courier, Brooklin Concrete, Brooklin Kennel, Avison Young/Whitby Town Square, Pickering Square — commercial/other, no disability hook.
- Office of the Chief Electoral Officer lines for "Ajax", "Durham", "Oshawa", "Whitby", "Pickering-Uxbridge" — **these are ELECTORAL DISTRICTS, not bodies.** A naive place-name grep on this file returns them; they are noise.


---

# LEG 2 — INSTITUTIONS AS PROVIDER SURFACES

Method note: institution sites were opened by **sitemap and REST**, not by search.
`ontarioshores.ca/sitemap.xml` (Drupal Simple XML Sitemap) → **LOADED-OK, 217,418 bytes, 1,275 URLs**.
`lakeridgehealth.on.ca/robots.txt` → **LOADED-OK**, and it discloses `Sitemap: https://www.lh.ca/sitemap-xml/` — i.e. **Lakeridge Health has RELAUNCHED onto `lh.ca`** (Umbraco). → **LOADED-OK, 144,275 bytes, 586 URLs.**
`durhamcollege.ca/wp-json/wp/v2/…` → **LOADED-OK** (WordPress REST is open; the `sitemap.xml` is a 45-URL recently-changed feed and is NOT an enumeration).
`ontariotechu.ca/sitemap.xml` → **LOADED-OK but it is a 251-URL curated NAV sitemap, not a page index** — see the hunt record for the workaround.

## ⭐⭐ Ontario Shores — the community-accessible clinic/program set

The sweep carries Ontario Shores as an ORG. Its `/services/` node is a **48-program set** none of which is in the sweep. The four below are the ones that clear the six-test bar for THIS population and are the highest-value:

### Dual Diagnosis Service (DDS) — Ontario Shores
- **What it is:** A 10-bed specialised inpatient unit for adults who have an intellectual/developmental disability AND a mental-health disorder or challenging behaviour — the combination almost nothing else in the region admits.
- **Who runs it:** Ontario Shores Centre for Mental Health Sciences (public specialty psychiatric hospital) — provincial-delivered-locally, Whitby.
- **Which municipality:** Whitby (700 Gordon Street). Serves families across Durham and beyond.
- **Catchment:** In the source's words the unit is defined clinically, not geographically: *"Referrals are accepted from physicians and psychiatrists and will be based on clinical need."* ⚠ **NO geographic scoping clause is published on the service page** — record it as such, do not infer "Durham only."
- **Disability hook (quoted):** *"in-depth assessment by an interprofessional team of professionals for intellectually disabled individuals with mental health disorders and/or challenging behaviours."* And the inclusion criteria: *"Individuals must be between the ages of 18 and 65 years, have an intellectual developmental disorder in the mild to severe range (documentation may be required) that was identified prior to 12 years of age."*
- ⚠ **READ FOR EXCLUSIONS — and there are three hard ones:** (1) **age 18–65 both ends**, so a 17-year-old and a 66-year-old are both out; (2) the disability must have been **identified before age 12** — a late-identified adult is excluded even with the same IQ; (3) **the family cannot self-refer** — only a physician or psychiatrist can. The `accessing-care` page adds the numeric test: *"an intellectual disability (IQ less than 70 or below the 3rd percentile)."*
- **Ages:** 18–65 as published.
- **Cost:** not stated; OHIP-funded hospital inpatient care.
- **How to apply:** family asks their physician/psychiatrist to send a referral via the site's "Make a Referral" route. Typical path published: referral acceptance **1 day to several weeks**; Dual Diagnosis Outreach clinician contacts within a week; **virtual** initial assessment 60–90 min; virtual psychiatric consultation ~90 min; if admitted, stays are *"generally several weeks but typically less than 90 days."*
- **URLs:** `https://www.ontarioshores.ca/services/dual-diagnosis-service` **LOADED-OK** (120,428 bytes, real body quoted above) · `https://www.ontarioshores.ca/accessing-care/condition/accessing-care-intellectual-disabilities` **LOADED-OK** (125,969 bytes) · `https://www.ontarioshores.ca/accessing-care/make-referral-ontario-shores` in sitemap
- **Contact:** 700 Gordon Street, Whitby. (Phone not on the service page — take it from the hospital contact page, not from this one.)
- **Currency evidence:** the service page carries a **dated first-party article, "Don't worry, she's part of 'the fam' now!", July 08, 2026**, about a 23-year-old dual-diagnosis patient — i.e. the program is being written about as running six weeks before this sweep. Reinforced by the FY2024-25 Public Accounts line **Ontario Shores $164,313,052 (Ministry of Health)**.
- **Confidence:** HIGH — first-party service page with full inclusion criteria, a dated 2026 article, and a provincial payment record.
- **Modality + provenance:** Drupal sitemap enumeration of `/services/`; no web search used.
- **Already carried?** `grep -i 'Ontario Shores' data/local_resources.csv data/programs.csv` → **0 hits**. Sweep: Ontario Shores appears as an ORG only; **this clinic is NEW.**

### Dual Diagnosis Outreach — Ontario Shores
- **What it is:** The **community** arm of the above — assessment and psychiatric consultation delivered without admission, plus help connecting to community resources.
- **Who runs it:** Ontario Shores, Whitby.
- **Catchment:** again clinical, not geographic, in the source's words: *"Referrals are accepted from physicians and psychiatrists. Documented proof of intellectual disability may be required."*
- **Disability hook (quoted):** *"provides assessment and psychiatric consultation to individuals with an intellectual developmental disorder and mental health disorder and/or challenging behaviour."*
- ⚠ **A REAL INTERNAL CONTRADICTION, worth carrying as a caveat rather than resolving silently:** the page's **Age** field says *"For ages 18 +"* while its **Inclusion Criteria** in the very next block says *"Individuals between 18-65 years of age…"*. The two do not agree. Treat 18–65 as operative (it matches DDS and the accessing-care page) and flag the discrepancy.
- **Also note the criterion differs from DDS:** here it is *"an intellectual disability (IQ below 70, diagnosed prior to age 18)"* — **prior to 18**, where DDS says **prior to 12**. Two different cut-offs on two pages of the same service line.
- **Ages:** 18–65 (see contradiction above).
- **How to apply:** physician/psychiatrist referral. Delivered **virtually**.
- **URLs:** `https://www.ontarioshores.ca/services/dual-diagnosis-outreach` **LOADED-OK** (119,910 bytes)
- **Currency evidence:** same dated July 08, 2026 article; the accessing-care page describes the current virtual assessment workflow.
- **Confidence:** HIGH.
- **Already carried?** No — 0 hits in `data/`, not in the sweep's 362 headings.

### Vocational Rehabilitation Service (IPS) — Ontario Shores ⭐ SELF-REFERRAL
- **What it is:** Supported competitive employment for adults living with mental illness, on the Individual Placement and Support model.
- **Disability hook (quoted):** *"IPS is an evidence-based approach that supports individuals with mental illness to obtain and maintain employment."*
- ⭐ **Why it matters:** it is on the hospital's **"Services available by Self-Referral"** page — **no physician needed**, which is the opposite of every other Ontario Shores program above.
- **Ages:** *"(18-65 years)"* as published.
- **URLs:** `https://www.ontarioshores.ca/services-available-self-referral` **LOADED-OK** (118,673 bytes) · `https://www.ontarioshores.ca/services/vocational-rehabilitation-services`
- **Confidence:** HIGH for existence/eligibility; MEDIUM on catchment (none published).
- **Already carried?** No.

### Grove School — Secondary School Education Program (Ontario Shores × Durham District School Board)
- **What it is:** Ontario secondary-school credits earned **while in psychiatric treatment**, taught by an Ontario-certified teacher.
- **Who runs it:** *"a partnership between the Ontario Shores Centre for Mental Health Sciences (Ontario Shores) and the Durham District School Board (DDSB)"* — a **named hospital-×-school-board joint program**, exactly the kind of body that appears in no directory.
- **Ages:** *"(17-21 years)"* on the self-referral page; the program page says *"patients under the age of 21."*
- **Access:** listed under **Services available by Self-Referral**.
- **URLs:** `https://www.ontarioshores.ca/services-available-self-referral` **LOADED-OK** · `https://www.ontarioshores.ca/secondary-school-education-program-grove-school` (in sitemap)
- **Already carried?** No. DDSB appears in the sweep only as a school board, not as a partner in this program.

### Also on the Ontario Shores self-referral page (lower priority, recorded so they are not lost)
- **Ontario Structured Psychotherapy Program (OSP)** — 18+, depression/anxiety, self-referral. Provincial program **delivered locally by Ontario Shores**; a sitemap news item, *"Ontario Shores expands availability of structured psychotherapy program"*, and a **French-language landing page** (`/programme-ontarien-de-psychotherapie-structuree`) both exist.
- **Health Care Worker Assist** — 18+, **restricted to health-care and community workers**, so OUT of scope for a general caregiver row; recorded to stop a later agent re-testing it.

### Ontario Shores programs enumerated and JUDGED OUT (so the next agent does not re-walk them)
`geriatric-dementia-unit-gdu`, `geriatric-psychiatry-unit-gpu`, `geriatric-transitional-unit-gtu`, `geriatric-transitional-outreach-gto`, `geriatric-mental-health-clinic`, `durham-region-psychogeriatric-resource-consultation`, `long-term-care-ltc-outreach-team`, `advancement-dementia-care-centre-adcc` — **all seniors/geriatric → 65+ → OUT** per brief scope. The seven **forensic** units (FAU, FARU, FCRU, FPRU, FRU, FTU, forensic outpatient) are court-stream, not family-accessible. `kawartha-lakes-community-clinic`, `york-region-community-clinic`, `york-region-van-outreach-service` are **outside Durham** — recorded because they show Ontario Shores' catchment extends past Durham, which matters for the catchment field.


## ⭐⭐⭐ Lakeridge Health — community-accessible clinics with a disability hook

⚠ **FIRST, A FINDING ABOUT THE HOST ITSELF, and it is a correction to how this sweep addresses Lakeridge:**
`https://www.lakeridgehealth.on.ca/robots.txt` **LOADED-OK** and its own last line reads `Sitemap: https://www.lh.ca/sitemap-xml/`. **Lakeridge Health has relaunched onto `lh.ca` (Umbraco CMS).** Every canonical URL in the sitemap is `www.lh.ca/…`; `lakeridgehealth.on.ca` still resolves and redirects. Per the brief's relaunch rule, **any `lakeridgehealth.on.ca` deep link carried anywhere in this sweep should be re-verified and repointed to `lh.ca` — a 404 there means "URL moved", not "program ended."** 586 URLs enumerated from the sitemap.

Excluded per task instruction (already covered): **Community Respiratory Services** and the **Durham Mental Health Services residential / supportive housing** programs. Excluded on scope: the whole `our-services/seniors-health/` branch (GAIN Clinic, Geriatric Emergency Medicine, Internal Geriatric Consult Team, Seniors and Complex Continuing Care) — **65+**.

### ⭐ Fetal Alcohol Syndrome Diagnostic Clinic — Lakeridge Health
- **What it is:** A multidisciplinary **FASD diagnostic assessment clinic** — the clinic that actually produces the diagnosis, not a navigation service.
- **Who runs it:** Lakeridge Health (public hospital corporation) — regional, at the **Oshawa** hospital site.
- **Which municipality:** Oshawa (assessment site), serving well beyond it.
- **Catchment (source's own words, and it is explicit and multi-regional):** *"Child or youth resides in Scarborough, Durham Region, Haliburton County and City of Kawartha Lakes, Northumberland County, or Peterborough."*
- **Disability hook (quoted):** *"Our FASD Diagnostic Clinic offers FASD assessment services for children from birth to 18 years of age. The clinic is staffed by a multidisciplinary team, including pediatricians, nurses, psychologists, occupational therapists, a clinic coordinator, and support staff."*
- ⚠ **THE GATING EXCLUSION, and it will stop families:** *"Eligibility Criteria for assessment: **Clear confirmation of prenatal alcohol exposure**"*. A child with every FASD feature but **no confirmable maternal-alcohol history is not eligible for assessment here** — which is precisely the situation of many adoptive, kinship and Children's-Aid-involved families. Say this out loud in any row; it is the difference between a useful answer and a wasted six months.
- **Ages:** birth to 18.
- **Cost:** none published (OHIP hospital clinic).
- **How to apply:** *"Referrals for the Clinic can be made by completing the FASD Diagnostic Clinic Ocean e-Referral"* — an **Ocean e-Referral**, i.e. it goes through a clinician, plus a fax route. Clinic hours: *"By appointment only."*
- ⭐ **The onward link that matters:** *"We can also help connect you to the FASD worker in your community. The FASD worker program is available to any family with a child or youth with FASD, or suspected of having FASD."* — **note the contrast: the FASD *worker* has NO prenatal-exposure-confirmation requirement while the diagnostic clinic does.** In Durham that worker is Resources for Exceptional Children and Youth's *FASD Coordination* service, which this sweep already found from the index side. **This page is the first-party corroboration of that link** and it comes from the hospital, not the directory.
- **URLs:** `https://www.lh.ca/our-services/kids-care/fetal-alcohol-syndrome-diagnostic-clinic/` **LOADED-OK** (117,348 bytes, quoted above) · parent `https://www.lh.ca/our-services/kids-care/` in sitemap
- **Contact:** **Tel 905-576-8711 ext. 33798 · Fax referrals to 905-721-4857 · fasd@lh.ca** · Oshawa Hospital, **A Wing, third floor, PARC Clinic registration desk** — with published walking directions from the Hospital Court main lobby. All from the clinic page itself.
- **Currency evidence:** a live named-extension phone, a live clinic email, a current **Ocean e-Referral** route (Ocean is the current Ontario e-referral platform), and the site's own **"Annual Report 2025/2026"** in the same navigation. Reinforced by FY2024-25 Public Accounts: **Lakeridge Health $725,125,533 (Health)**.
- **Confidence:** **HIGH** — first-party clinic page, explicit catchment, explicit eligibility AND exclusion, direct contact block.
- **Modality + provenance:** `robots.txt` → `lh.ca` sitemap → `/our-services/kids-care/`. **Zero web searches used.**
- **Already carried?** `grep -i` on `data/` returns FASD hits, but they are the **program-level FASD rows, not this clinic**; the sweep's FASD hits are RECY's *FASD Coordination* navigation record and Canopy's FASD service. **The DIAGNOSTIC clinic is NEW.**

### ⭐ Feeding and Swallowing Clinic ("FUNN Clinic") — Lakeridge Health
- **What it is:** A paediatric assessment and follow-up clinic for feeding and swallowing difficulty — dysphagia, aspiration risk, tube-to-oral transition — staffed by paediatricians, registered dietitians and occupational therapists.
- **Who runs it:** Lakeridge Health, **Oshawa** site.
- **Catchment (source's words):** *"serves children and youth in Durham Region, from birth to 16 years of age"* — a **clean, Durham-scoped catchment**, unlike the FASD clinic's six-area one.
- **Disability hook (quoted):** referrals are appropriate for *"Oral motor dysfunction – impacting breast/bottle feeding, oral solids (difficulty sucking, chewing, swallowing, gagging, and coughing)"*, *"Patients with high-risk of aspiration"*, and *"Difficulty with transitioning from enteral tube feed to oral feeding - nasogastric (NG) tube or gastrostomy (G) tube."* It performs **videofluoroscopic swallow studies**.
- ⚠⚠ **THE EXCLUSION IS THE MOST IMPORTANT LINE ON THE PAGE, and it excludes a big slice of this population:** *"Exclusion criteria: Lakeridge Health does not have clinical expertise to service **behavioural issues, mental health, or parent/child interaction difficulties related to poor feeding/nutrition**. For the sole purpose of nutrition/dietitian consultation or **picky eating**, the child should be referred to a community dietitian or their family doctor."* — i.e. **the autistic child with severe food selectivity, or the child whose feeding problem is behavioural, is EXPLICITLY OUT.** A row that reads this page only as far as "feeding and swallowing clinic for kids" will send exactly the wrong families.
- **Ages:** birth to 16 (note: **16**, not 18 — one year narrower than the FASD clinic and two short of the usual paediatric boundary).
- **How to apply:** *"The clinic is by appointment only. You will need a referral to be completed by your child's doctor."* Referral form and a questionnaire are linked from the page; there is a site-wide `our-services/referral-forms/` section.
- **URLs:** `https://www.lh.ca/our-services/kids-care/feeding-and-swallowing-clinic/` **LOADED-OK** (120,150 bytes)
- **Contact:** **905-576-8711 ext. 36390** · Lakeridge Health Oshawa, **3A, Rm. 20A**, "FUNN Clinic check-in desk" — with published walking directions from the North entrance.
- **Currency evidence:** live named extension, live referral form + questionnaire links, current site.
- **Confidence:** HIGH.
- **Already carried?** `grep -i "Feeding and Swallowing"` → **0 in `data/`, 0 in the sweep's 362 headings. NEW.**

### ⭐ General Genetics Assessments (Adult and Pediatric) — Lakeridge Health
- **What it is:** The hospital genetics clinic — and its **paediatric arm is a front door to a developmental-disability diagnosis**, which almost no family knows exists locally.
- **Who runs it:** Lakeridge Health.
- **Disability hook — quote it exactly, because this is the line that makes it in-scope:** paediatric *"Indications commonly seen: **Intellectual disability, Global Developmental Delay, Autism Spectrum Disorder**; Birth differences, dysmorphology, poor growth; Family history of genetic disorder."* Adult arm covers *"inherited neurological disorders"*, hereditary kidney disease (*"Polycystic Kidney Disease, Alport syndrome"*), ocular diseases, hereditary heart disease.
- ⚠ **Two hard gates published on the page, and both are refusal conditions:**
  1. *"Previous testing including blood work, metabolic screening, microarray and fragile X if indicated (**referrals without baseline testing will be declined**)"* — so the family's paediatrician must have already run microarray/fragile-X before referring. This is the single most actionable fact on the page.
  2. An explicit **not-seen list**: *"Indications not seen in our clinic: Ehlers Danlos (recommend referral to the EDS clinic at UHN); Hemochromatosis (recommend referral to hematology); Predictive testing for Alzheimer's (unless there is a known family variant); Metabolic conditions (including alpha-1-antitrypsin)."* — **Ehlers-Danlos families are routed OUT of Durham to UHN**, which is a genuinely useful routing fact.
- **Ages:** both — "infants, children, and adolescents" for paediatrics; adults separately.
- **How to apply:** clinician referral, with consult notes, prior testing and supporting documents. A Release of Information consent may be needed to pull relatives' records.
- **URLs:** `https://www.lh.ca/our-services/genetics/general-genetics-assessments-adult-and-pediatric/` **LOADED-OK** (132,730 bytes) · siblings `…/genetics/prenatal-genetics/` and `…/genetics/hereditary-cancer-genetics/` in sitemap
- **Contact:** ⚠ **no phone published on this page** — take it from `https://www.lh.ca/contacts-directory/`, not from here. Recorded as a gap rather than guessed.
- **Currency evidence:** references the current GECKO resource and the current Ontario referral practice; site-wide Annual Report 2025/2026.
- **Confidence:** **HIGH** on existence/eligibility/exclusions; **MEDIUM** overall because **no catchment statement and no phone are published on the page** — both must be filled from the contacts directory before a row ships.
- **Already carried?** `grep -i Genetics` → **0 in `data/`, 0 in the sweep. NEW.**

### ⭐⭐ Durham Amaze — Early Psychosis Intervention (EPI), Lakeridge Health
- **What it is:** A three-year outpatient early-intervention service for a first episode of psychosis, delivered where the young person actually is — *"in-office, at home, at school, or in the community."*
- **Who runs it:** Lakeridge Health. Office at **Whitby Mall**, 1615 Dundas St. E., Lang Tower, 2nd Floor, Unit W-214, Whitby.
- **Which municipality:** Whitby (base), Durham-wide delivery.
- **Catchment:** the program brands itself **"Durham Amaze"** and is *"offered through Lakeridge Health"*; no narrower geographic clause is published.
- ⭐⭐ **Disability hook — and this is the RARE case where the eligibility prose points the INCLUSIVE way, so quote it in full:** *"There will be **no exclusions based on prior psychiatric treatment, substance use, autism, or developmental disability** – provided applicants are able to meaningfully engage in the program. In such cases, eligibility will be determined on a case-by-case basis during an intake assessment."* Most mental-health programs in this landscape exclude developmental disability by silence or by clause; **this one names autism and developmental disability and expressly declines to exclude them.** That is a finding in its own right.
- **Eligibility as published:** *"Be 14–35 years old; Have a diagnosis of a psychotic mental health disorder (affective or non-affective); Be **within five years of initial diagnosis**; Participate voluntarily."*
- ⚠ **The two real exclusions:** *"Psychosis is caused by a medical condition"* and *"Individual has received a cumulative 3 years of service from one or more EPI teams"* — note the second is **cumulative across teams**, so a young person who moved into Durham having used an EPI program elsewhere may already be out.
- **Ages:** 14–35. ⚠ **Straddles the project's 0–65 bound at the young end and runs to 35** — a rare adult-reaching youth program.
- **Cost:** none published; hospital outpatient.
- ⭐ **How to apply — SELF-REFERRAL IS EXPLICITLY ACCEPTED:** *"Referrals will continue to be accepted from: Health-care professionals; Teachers; Family members; **Self-referral**."* External route: **Call 905-440-7534 or toll-free 1-833-392-7363 · Fax 905-440-7560 · CentralConnectMHA@lh.ca**, plus a *"patient self-referral form"* and a *"health care provider e-referral form."*
- **URLs:** `https://www.lh.ca/our-services/mental-health-and-addictions/child-youth-mental-health-services/early-psychosis-intervention/` **LOADED-OK** (130,527 bytes)
- **Contact:** office **905-721-4747 ext. 8**; intake **905-440-7534 / 1-833-392-7363**; Whitby Mall, Lang Tower 2nd Floor Unit W-214 — with published door-by-door directions (*"Standing just outside the main mall entrance (where the Bell Store is)… Do not enter the mall."*).
- **Currency evidence:** the page describes referrals submitted *"through Epic using the standard referral process"* — **Epic is Lakeridge's current clinical information system** (the site carries a `patients-visitors/health-records/epic-cis/` page and a MyChart page), so the workflow described is the live one.
- ⭐ **Side-finding worth its own line: `CentralConnectMHA@lh.ca` / 905-440-7534 / 1-833-392-7363 appears to be a CENTRAL INTAKE for Lakeridge Mental Health & Addictions**, not an EPI-only number. If that holds it is a single front door for a large program set — flagged for a verifier, not claimed.
- **Confidence:** **HIGH.**
- **Already carried?** `grep -i "Early Psychosis"` → **0 in `data/`, 0 in the sweep. NEW.**

### Durham Appraisal and Screening Initiative for Youth (DASIY) — Lakeridge Health
- **What it is:** Voluntary mental-health and substance-use screening for **youth in the criminal justice system**, delivered at the courthouse, with referral onward to community supports and flagging of cases suitable for diversion.
- **Who runs it:** *"a Mental Health and Pinewood Centre staff member at Lakeridge Health"* — a hospital service operating **inside a courthouse**, which is why it appears in no service directory.
- **Which municipality:** Durham (Oshawa courthouse — Youth Court).
- **Disability hook:** screens for *"depression, anxiety, suicide risk, substance use, anger and aggression, somatic complaints, and traumatic experiences"*, and states *"approximately 60–70% of youth in Youth Court experience mental health and/or substance use issues."*
- **Ages:** *"Youth aged 12–18 involved in the criminal justice system."*
- ⭐ **How to apply — no referral needed at all:** *"Referrals can occur at any stage of the court process. The DASIY counsellor will be present at the courthouse **every Tuesday on Youth Court day**. Approach the counsellor at any time, either in person, or use the contact information below."*
- **URLs:** `https://www.lh.ca/our-services/mental-health-and-addictions/navigating-mental-health-the-legal-system/durham-appraisal-and-screening-initiative-for-youth-dasiy/` **LOADED-OK** (118,893 bytes)
- **Contact:** **Samantha Handrigan · shandrigan@lh.ca · 905-721-4747 ext. 31182** — a **named staff member with a direct extension**, published first-party.
- **Currency evidence:** a named current staff contact and a standing weekly schedule.
- **Confidence:** HIGH on existence/route; MEDIUM on currency (a named individual is a currency signal but also the field most likely to go stale — re-check the name before shipping).
- **Already carried?** 0 hits anywhere. **NEW.**

### Stroke – Botox Clinic — Lakeridge Health (spasticity management)
- **What it is:** Botulinum-toxin clinic for post-stroke **spasticity, dystonia, sialorrhea (drooling) and facial spasm** — i.e. it is a *disability-management* clinic, not a stroke-prevention one.
- **Disability hook (quoted):** *"includes, botox for stroke related dystonia sialorrhea, facial spasm and spasticity."*
- **How to apply:** *"a physician's referral is required. Completed Stroke Follow-up Clinic Referral forms can be faxed to 905-721-7797."*
- **URLs:** `https://www.lh.ca/our-services/stroke-care/stroke-botox-clinic/` **LOADED-OK** (117,465 bytes)
- **Contact:** Lakeridge Health Oshawa, 1 Hospital Court, Oshawa L1G 2B9 · **905-576-8711 ext. 33792** · fax 905-721-7797 · G Wing, Room G109 (Stroke Prevention Clinic Reception); drop-off at the **ramped entrance on Parkwood Court**.
- **Confidence:** MEDIUM-HIGH — full contact and route, but **no catchment and no age range published**.
- **Already carried?** `grep -i Botox` → 0 everywhere. **NEW.**

### Amputee Clinic — Lakeridge Health
- **What it is:** Prosthetic-limb readiness assessment, fitting, training and residual/phantom-pain management.
- **Disability hook (quoted):** *"help you improve your mobility and increase your independence by fitting you with an artificial limb"*, including *"Determining whether you are ready for an artificial limb"* and *"Helping you resolve pain or phantom pain in your residual limb."*
- **How to apply:** *"Our clinic sees clients by referrals from a doctor when they need fitting with an artificial limb."* Bring *"Your prosthesis, if you have one"* and exercise clothing.
- ⭐ **Currency evidence is unusually good and it is a RELOCATION notice:** *"**NEW LOCATION: As of September 18, 2023 the Amputee Clinic has moved**"* to **58 Rossland Road West, Oshawa, ON L1G 2V5** — an *offsite* Lakeridge location, main floor, check in at the **Reception Desk in Gym 1**, limited free parking on the west side. A stale directory record pointing at the hospital site would send a family to the wrong building.
- **URLs:** `https://www.lh.ca/our-services/rehabilitation/amputee-clinic/` **LOADED-OK** (114,993 bytes)
- **Contact:** **905-576-8711 Ext. 34355 · lhoarc@lh.ca**
- **Confidence:** MEDIUM-HIGH (no catchment, no ages published; everything else first-party and dated).
- **Already carried?** 0 in `data/`. Sweep has 2 incidental mentions of "amputee", not this clinic. **NEW.**

### Lakeridge Health programs enumerated from the sitemap and NOT yet worked (a seed list, not findings)
All under `https://www.lh.ca/our-services/`, all **in the sitemap (LOADED-OK at the sitemap level)**, each with a plausible disability hook, none in the sweep:
`rehabilitation/`: amputee-rehabilitation · neurological-rehabilitation · emg-clinic · hand-therapy-clinic · musculoskeletal-physiotherapy · reactivation-program · respiratory-rehabilitation · **lakeridge-health-at-home** · cardiac-rehabilitation-program · inpatient-rehabilitation-unit-iru.
`stroke-care/`: outpatient-neurological-rehabilitation · integrated-stroke-unit · stroke-prevention-clinic · stroke-education.
`kids-care/`: paediatric-acute-referral-clinic · paediatric-respiratory-clinic.
`mental-health-and-addictions/`: adult-integrated-mental-health-services-aimhs · mental-health-day-treatment-programs · child-youth-family-program-cyfp · child-adolescent-inpatient-program-caip · eating-disorders-program · assertive-community-treatment-team-actt · community-support-program · mental-health-support-unit · **distress-centre-durham** (Lakeridge runs it) · community-treatment-order-support-cto · concurrent-disorders-court-diversion-program · durham-mental-health-services-court-support-program · durham-mental-health-services-release-from-custody-program.
`addictions-care/`: rapid-access-addiction-medicine-clinic-raam · youth-addiction-services · problem-gambling-gaming-and-technology-use · **support-for-pregnant-and-parenting-women-umbrellas-program** · parent-and-family-member-services · withdrawal-management-services · women-s-residential-addictions-treatment-program · opiate-case-management · back-on-track-impaired-driving-program · addictions-supportive-housing-program · community-treatment-services · **scarborough-community-services** (out-of-Durham delivery — catchment evidence).
Other: `positive-care-clinic/` (+ high-resolution-anoscopy-clinic) · `diabetes-care/` · `genetics/prenatal-genetics/` · `fracture-care/osteoporosis-screening/` · `emergency-and-urgent-care/domestic-violence-and-sexual-assault/` · `about-us/durham-ontario-health-team/`.
⚠ These are **LEADS, not candidates** — I did not load their bodies, so none of them clears the six-test bar yet.


## ⭐ Durham College — student-run clinics open to the PUBLIC

⚠ **Instrument note, and it is a measured blocked-200:** `durhamcollege.ca` page URLs fetched with `curl` return **HTTP 200 with ~21–23 KB of pure navigation chrome and none of the page body** — the content is injected client-side by the page-builder. Reading those 200s as the page would have produced empty findings. **The `wp-json` REST content field carries the real body** (`/wp-json/wp/v2/pages?slug=<slug>&_fields=title,content,modified,link`), it gives a **`modified` date for free**, and it costs no WebSearch budget. The `sitemap.xml` is also a decoy here — it is a 45-URL recently-changed feed, not an index. Per the task I skipped **Community Employment Services** storefronts (another agent's).

### ⭐⭐ DC Kids Speech and Language Clinic — Durham College
- **What it is:** A **public paediatric speech-and-language therapy clinic**: a registered Speech-Language Pathologist assesses each child in week one and writes a therapy plan, then Communicative Disorder Assistant students deliver weekly 30-minute treatment sessions under that SLP's direct supervision. Runs in the fall and winter semesters.
- **Who runs it:** Durham College, Communicative Disorder Assistant (CDA) program, Faculty of Health Sciences — a **college**, i.e. a tier that appears in no service directory as a provider.
- **Which municipality:** **Oshawa** — *"In-person Durham College CDA lab, room A113, Gordon Willey building, Oshawa campus."*
- **Catchment:** ⚠ **none published.** The page states no geographic restriction at all — record that as published, do not infer.
- **Disability hook (quoted):** *"The clinic will offer a fun, exciting and effective intervention for children with speech and/or language delays. Children have the opportunity to improve speech, fluency, phonological awareness, reading, expressive/receptive or **social communication**-related challenges."*
- ⚠ **The eligibility condition, and it is a real gate:** *"Participation is for children with speech and/or language delays **who consent to and can actively participate in therapy with CDA students under the direction of an SLP**."* — a child who cannot actively participate in a supervised-student session is effectively excluded. Also: *"A waitlist will be created and maintained should there be a higher demand for speech language therapy than available."*
- **Ages:** ⚠ **not published** — "children", no range given. A gap a verifier must close by email before a row ships.
- ⭐ **Cost / value — this is the headline:** *"Services are provided with a **one-time registration fee of $40**."* An SLP-supervised block of weekly sessions for a single $40 fee, against a private-practice rate in the low hundreds per session. **Parking is free onsite for program participants.**
- **How to apply:** *"Please complete the intake form and questionnaire and return to speechandlanguageclinic@durhamcollege.ca."* Payment only **after** a place is confirmed — the page warns explicitly: *"Payment should only be made once time of attendance and commencement of the program has been confirmed… please do not proceed with payment until then."*
- **URLs:** page `https://durhamcollege.ca/academic-faculties/faculty-of-health-sciences/dc-kids-speech-and-language-clinic` — **direct curl 200 but NAV-ONLY (blocked-200)**; body obtained **LOADED-OK via `https://durhamcollege.ca/wp-json/wp/v2/pages?slug=dc-kids-speech-and-language-clinic`**.
- **Contact:** **speechandlanguageclinic@durhamcollege.ca** · Durham College CDA lab, room A113, Gordon Willey building, Oshawa campus.
- **Currency evidence:** the REST record's own **`modified: 2024-11-07T18:19:41`**, a live intake email and a live "Pay now" link. ⚠ **Honest limit: that modified date is ~21 months before this sweep.** It is a live maintained page, not a dated 2026 artifact — so currency is GOOD but not the strongest leg. Confirm the current semester's intake by email before shipping.
- **Confidence:** **MEDIUM-HIGH** — first-party body, clear cost, clear route, clear eligibility; held below HIGH by the **missing age range, missing catchment, and 2024 modified date**.
- **Modality + provenance:** `wp-json` search (`?search=DC+Kids`) after the direct page fetch returned nav-only. **Zero WebSearch calls.**
- **Already carried?** `grep -i "Durham College" data/…` → **0 hits in `data/`**; the sweep's 25 "Durham College" mentions are all Community Employment Services / academic. **This clinic is NEW.**

### Dental Clinic — Durham College (public, published fee schedule)
- **What it is:** *"our Dental Clinic, where we are dedicated to providing **affordable dental cleanings to the public**. Our clinic is staffed by skilled dental hygiene students… under the supervision of experienced professionals."*
- **Who runs it:** Durham College Dental Hygiene / Dental Assisting programs, **Oshawa campus** (venue record: *"Oshawa Campus, Dental Hygiene Clinic, Room SW107"*).
- **Cost as published (a real, current fee schedule):** **$40 adults 17+ · $25 ages 13–16 · $15 ages 5–12 · $20 sports mouthguard · $45 whitening trays ($25 refills) · $10 Dental Assisting clinical services.** Covers scaling, polishing, desensitisation, exams/X-rays if required, pit-and-fissure sealants, fluoride, oral-hygiene instruction. Free parking in the **Commencement Lot** with ticket validation (explicitly *not* the Pay-and-Park lot). Online payment; **cash not accepted**.
- ⚠⚠ **THE EXCLUSIONS, and they matter more here than the inclusions:** *"**Walk-in visits and emergency cases are not accommodated** at our clinic. Additionally, we **do not provide restorative dental services or oral surgery**."* and *"The clinic does not provide emergency treatment, extractions, or fillings."*
- ⚠ **The under-published accessibility fact:** *"The majority of clients will require **3-5 appointments** on average to complete care and **all appointments will be 2.5 hours in length**."* For a person with a developmental disability, chronic pain, or a sensory condition, a mandatory **2.5-hour** chair time repeated 3–5 times is the decisive fact about whether this service is usable — and it is buried in the second paragraph.
- **Disability hook:** ⚠ **NONE STATED.** There is no disability stream, no ODSP provision, no support-person clause published. **Per the brief's scope rule this is a generic low-cost service → it is ROUTING KNOWLEDGE, not a row.** I am recording it as a **LEAD**, deliberately, rather than promoting it — but it is a lead worth keeping, because low-cost dental care is a live need for ODSP families and the price list is real.
- **URLs:** `https://durhamcollege.ca/student-life/health-and-wellness/dental-clinic` — **200 but NAV-ONLY**; body **LOADED-OK via `wp-json` `?slug=dental-clinic`**.
- **Currency evidence:** ⭐ the REST record's **`modified: 2026-08-20T13:11:04` — the day before this sweep ran**, plus a current September–December appointment grid (Tue 8:30/1:30; Wed & Thu 8:30/1:30/5:30; closed Mon, Fri, Sat, Sun). This is the single freshest artifact in this whole file.
- **Confidence:** HIGH that it exists and the fees are current; **classified LEAD** on scope, not confidence.
- **Already carried?** No.

### ⚠ DC Kids fine-motor clinic (OTA/PTA × Grandview) — A CURRENCY TRAP, recorded as a WARNING not a find
- The wp-json search surfaces *"DC's OTA/PTA program launches new fine motor clinic, DC Kids"*, describing a clinic *"operating in partnership with **Grandview Children's Centre**"* for *"children between the ages of four and 10 who may benefit from fine motor therapy"*, *"free of charge with a one-time registration fee of $30"*, in the OTA/PTA lab at the Oshawa campus.
- ⛔ **Its REST `modified` date is `2015-01-07`, and the schedule it names is "Monday, January 12 to Saturday, March 21" — of 2015.** The page is live, reads present-tense, names a real partner this sweep already carries, and would pass a careless read. **It FAILS test 6 (evidence of current operation) outright.**
- ⚠ **Note the name collision:** the *live* clinic is **DC Kids Speech and Language** (CDA program); the *2015* one is **DC Kids fine motor** (OTA/PTA program). Same "DC Kids" brand, two different clinics, one current and one eleven years old. **An agent that greps "DC Kids" and takes the first hit will get this wrong.**
- **Disposition:** LEAD requiring a direct-contact currency check. Do **not** author a row from it.

### Durham College — checked and NOT community-facing (recorded so it is not re-walked)
- **Whitby Campus Fitness Centre**, **the FLEX**, and the *"Special Sensory-Friendly 'Music-Free' Day at the FLEX"* event — the sensory-friendly session is genuinely in-population but sits under `student-life/campus-services/sport-and-recreation-services/`; **no public-access statement is published**, so it fails the "can a family in the community access it" test on the evidence available.
- **Bursary for Students with Disabilities** — enrolled DC students only → **OUT** per task scope.
- **Durham College Spa** (massage therapy, esthetics) — public and commercial, **no disability hook published** → OUT.
- **Autism and Behavioural Sciences graduate certificate** — an academic program, not a service.
- **Barrett Centre – Ajax Urban Farm Market Days** — a public event in **Ajax**; no disability hook → out of scope, noted only because it is one of the few genuinely public DC offerings outside Oshawa/Whitby.


## Ontario Tech University — VERIFIED ABSENCE of a community-facing clinic surface (grain and method stated)

**Claim:** at the grain of **everything Ontario Tech publishes on its own web estate**, there is **no standing clinic or program that a family in Durham can access as a member of the community**. Ontario Tech's health services are for enrolled students; its disability-relevant work is **research**, not service.

**Method — four independent legs, not a single fetch:**
1. `https://ontariotechu.ca/robots.txt` **LOADED-OK** (186 bytes) and `https://ontariotechu.ca/sitemap.xml` **LOADED-OK** (3,663 bytes, **251 URLs**) — but ⚠ **that sitemap is a curated NAV map, not a page index.** I enumerated all 251 and every one is About / Academics / Admissions / Campus-services / Current-students. `/campus-services/health-centre/` is the **Campus Health and Wellness Centre — students only**.
2. Subdomain sitemaps: `healthsciences.ontariotechu.ca/sitemap.xml` → **404** (a real Ontario Tech 404 page, `<title>404 - file not found | Faculty of Health Sciences</title>`); `research.ontariotechu.ca/sitemap.xml` → **404**; `ontariotechu.ca/sitemap_index.xml` → **404**. The Faculty of Health Sciences landing page **LOADED-OK** and its full nav is programs and program maps only — Nursing, Medical Laboratory Science, Allied Health, Kinesiology — **no clinic node**.
3. ⭐ **The JS-only search box, solved and then blocked:** `ontariotechu.ca/search-results.php` is a **Google Programmable Search Engine**, `cx=000418773383549209527:e7fgbeqaz14`, rendered client-side. I found the engine and tried its unauthenticated element endpoint `cse.google.com/cse/element/v1?...` — **Google returned HTTP 403 with a bot-detection interstitial on all three queries.** ⛔ **Not pursued further: getting past it would mean defeating bot detection, which is out of bounds.** So this site's search is **closed to automated enumeration**, and I say so rather than reporting the site as swept. This is a **new instance of the brief's "JS-only search box is a REST endpoint you have not found yet" rule where the endpoint IS found and is still unusable** — worth adding to the shared instrument notes.
4. ⛔ **A DEAD HOST, first-party and unambiguous:** the adapted-physical-activity lab that would have been the single best candidate — **Dr. Meghann Lloyd's Motor Behaviour and Physical Activity Lab** at `faculty.ontariotechu.ca/lloyd/` — returns **HTTP 404 with the body "faculty.ontariotechu.ca — This site has been decommissioned."** (1,614 bytes, tested at `/lloyd/index.html`, `/lloyd/`, `/lloyd/students-in-the-lab.html`). **This is NOT bot-blocking** — it is an explicit first-party decommission notice for the whole `faculty.ontariotechu.ca` host. Any lab page under that host cited anywhere is dead.

**What IS there, and why it still is not a row:** Dr. Meghann Lloyd is Ontario Tech's Kinesiology director and a **senior research associate at Grandview Children's Centre** — a genuine Ontario Tech × Grandview link this sweep should know about. Her group's published work includes fundamental-motor-skill interventions for 4-year-olds with autism, motor-skill training for developmental coordination disorder, and a **"Cycle-IN" student-facilitated cycle-skills case study for children with intellectual and developmental disabilities.** I searched specifically for Cycle-IN as a standing program and found **no first-party service page and no intake route** — it is published as an *applied case study*, not an offering. **Research a family cannot enrol in is not a program.**

**Recall loss, stated rather than absorbed:** the ⛔ 211/eMentalHealth family is no longer a discovery instrument, and it is exactly the index that would have carried a university-run community program whose disability hook sits only in eligibility prose. **This absence is weaker than it would have been under the old instrument set, and it is additionally weakened by the CSE being closed.** Treat it as "not published on their own site and not findable by search", not as "does not exist". A phone call to the Faculty of Health Sciences would settle it; I could not.

## Trent University Durham GTA (Oshawa) — VERIFIED ABSENCE, same shape

`https://www.trentu.ca/sitemap.xml` **LOADED-OK** (sitemap index, 157 child sitemaps) → `https://www.trentu.ca/durham/sitemap.xml` **LOADED-OK**, **fully enumerated**. Every support service on the Durham GTA campus sits under `/durham/supports-services/` and is **for enrolled students**: academic advising, academic skills, career services, counselling services (+ peer support), exam centre, First Peoples House of Learning, health benefit plan, peer health educators, **student accessibility services**, student wellness & accessibility (+ food pantry). **Nothing community-facing.** The only outward-facing node is `/durham/about-trent/government-relations-community-partnerships`, which is institutional relations, not a family service. **Absence asserted at the grain of the campus's own complete sitemap.** Same recall caveat as Ontario Tech applies.


---

# LEG 1 ADDENDUM — first-party verification of the new Public-Accounts names, including one CORRECTION TO MY OWN LIST

The Public Accounts file gives corporate name + amount + ministry + fiscal year and nothing else. I spent the remaining budget probing first-party surfaces for the highest-value new names. Results, **including the ones that went against me**:

### ⛔ CORRECTION — **New Leaf: Living and Learning Together Inc. is NOT a Durham body. Strike N6.**
I flagged it in my own table above (`$14,789,016`, MCCSS) as a place-name-free Durham candidate found by reading the full 1,187-row list. **First-party check refutes that.** `https://newleaf.ca/` is live and its own About page places the organisation's 14 properties and 112-acre main farm in **"north-east York Region and South Simcoe Region"** — **not Durham.** The corporation *does* serve exactly this population — *"persons who have an intellectual disability and a dual diagnosis (developmental disability and mental health issue), or developmental disability and other physical/medical complexities since 1984"*, 160+ staff, 110+ people served a year — but **in the wrong geography.**
⚠ **This is the general lesson of the whole leg, and I am putting it against my own error rather than someone else's: the Public Accounts file has NO ADDRESS COLUMN, so a place-name-free recipient is a HYPOTHESIS until a first-party page places it.** Every remaining place-name-free candidate in my table (**N14 Safehope Home, N15 Crest Support Services (Meadowcrest) Inc**) carries the same status and **must not be treated as Durham on my say-so.**

### Durham Family Court Clinic (N5) — corroborated, first-party site NOT found
- **Independently verifiable:** yes — the Region's own directory carries it (`directory.durham.ca/Home/View/durham-family-court-clinic`), plus the FY2024-25 Public Accounts lines **$1,654,433 (MCCSS) + $160,685 (Health)**, i.e. **two ministries**.
- **What it does, and the disability hook is real:** assessment, mediation, counselling and psycho-educational programs for *"children, youth and families who have, or may have, involvement in the legal system"*, addressing *"domestic violence, poverty, addiction and children's mental health issues"*. Named programs include a **Collaborative Day Treatment Program** — *"a treatment based academic program for youth who face barriers in the traditional educational system"* — plus s.34 YCJA assessments, an Intensive Support and Supervision Program, a Youth Court On-site Assessment Program and the Durham Youth Gang Strategy.
- **Contact:** 44 Richmond Street West, Unit 201, Oshawa ON L1G 1C7 · 905-259-4248.
- ⛔ **First-party URL NOT established, and I am reporting the failure rather than substituting a directory record.** Probed and **all dead (`000`, connection failure): `durhamfamilycourtclinic.com`, `durhamfamilycourtclinic.ca`, `dfcc.on.ca`, `durhamfcc.ca`.** ⚠ **`dfcc.ca` DOES return 200/44,145 bytes — and it is the "Diverse Field Crops Cluster", an agri-science research cluster in Saskatchewan.** A verifier who takes that 200 as the clinic's site will publish an agricultural research body as a Durham children's clinic. **Recorded specifically so that does not happen.**
- **Confidence:** MEDIUM. Existence, catchment-by-name, contact and funding are solid; **test 2 (every URL live, parent AND child) is UNMET** because I could not find the first party at all.

### DAFRS (N1) — live but BOT-BLOCKED, not dead
`https://dafrs.com/` → **HTTP 403** to `curl`. Routed through `https://r.jina.ai/https://dafrs.com/` → the proxy returns *"Performing security verification — This website uses a security service to protect against malicious bots."* ⚠ **Per the brief this is bot-blocking of datacentre egress, NOT a defunct organisation** — and the FY2024-25 MCCSS payment of **$9,486,424** is independent, dated proof it was operating. A browser session will get the body; my toolchain could not.

### RECY — Resources for Exceptional Children and Youth, Durham Region (N3)
`https://rfecydurham.com/` → **200, 24,730 bytes, LOADED-OK.** Corroborates the sweep's index-side find and adds the **two-ministry** funding fact from Public Accounts (**MCCSS $6,398,875 + Health $499,049**) — the Health line is the non-obvious one and is new here. ⭐ Independently corroborated a **third** time by Lakeridge Health's FASD clinic page, which points families to *"the FASD worker in your community"*.

### Probed and NOT found (recorded so the next agent does not repeat the guesses)
`lakeridgecss.ca`, `lrcss.ca` (Lake Ridge Community Support Services, N4) · `participationhouse.ca`, `phdurham.ca` (Participation House Project (Durham Region), N2) · `durhamdeaf.ca` (Durham Deaf Services, N7) · `crestsupport.ca`, `crestsupportservices.ca` (N15 — the `.ca` returned **HTTP 525**, a Cloudflare TLS-handshake failure at origin, which is a broken host, not a 404) · `newleafllt.ca`, `safehopehome.com` (**200/212,682 — live**, but Durham placement unverified).
⚠ **Per the brief, a failed domain probe is not evidence of anything — the next step is a REGISTRY (CRA/CanadaHelps, healthline, Wayback CDX), not another domain guess.** I stopped at the probe rather than asserting absence.

