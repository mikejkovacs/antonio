# 07_browser sub-agent — Lakeridge Health relaunch (`lh.ca`) + Durham Region document layer

**Agent:** sub-agent of `07_browser`, DURHAM. **Model: claude-opus-5 (Opus), named explicitly.**
**Status:** IN PROGRESS — re-saved as I go.
**Tooling:** `curl --compressed` only. **No `mcp__Claude_Browser__*` used** (sibling owns that instance). Zero WebSearch calls so far.

---

## ⭐ THE HEADLINE INSTRUMENT FINDING — the relaunch is a DOMAIN redirect with NO path map

`lakeridgehealth.on.ca` 301s to `www.lh.ca` **preserving the path verbatim**. There is no per-page
redirect map. So:

| probe | result |
|---|---|
| `https://www.lakeridgehealth.on.ca/` | **HTTP 200**, final `https://www.lh.ca/`, 115,191 bytes, 1 redirect |
| `https://www.lakeridgehealth.on.ca/robots.txt` | **200**, final `https://www.lh.ca/robots.txt`, 150 bytes |
| `https://www.lakeridgehealth.on.ca/sitemap.xml` | **200**, final `https://www.lh.ca/sitemap.xml`, 144,275 bytes |
| `https://www.lakeridgehealth.on.ca/en/ourservices/mental-health.asp` | **404**, final `https://www.lh.ca/en/ourservices/mental-health.asp`, 37,807 bytes (genuine `<title>Not Found 404 \| Lakeridge Health</title>`) |

**Consequence for the verifier:** *every* legacy `/en/ourservices/*.asp` deep link this project might
ever meet will 404, and the 404 is served by the NEW site. Per the brief's relaunch rule that means
**"URL moved", never "programme ended"** — and I have confirmed by content that all the legacy
service pages I checked have live successors. See the **URL REPOINT TABLE** at the bottom.

**CMS:** Umbraco + uSkinned "**GovStack**" (`Made with Govstack` in the footer; assets on
`media-002-ca.cdn.govstack.com/lh-016-ca/…`; `robots.txt` disallows `/umbraco/`). **NOT WordPress —
`wp-json` does not exist here**; `/sitemap_index.xml` and `/wp-sitemap.xml` both return the site's
own 404 page with a 200-looking body (blocked-200 variant: a 404 page served at ~37 KB reads like
content). Verify by `<title>`, not by size.

### ⚠ SECOND INSTRUMENT FINDING — **the sitemap is NOT the full enumeration; the NAV is**

`https://www.lh.ca/sitemap-xml/` → **LOADED-OK, 144,275 bytes, 586 `<loc>`** (293 non-news pages).
But the rendered "View Full Menu" block on any interior page carries service entries the sitemap
**does not list**, because they are anchor links into a long page or unsitemapped children:

- `…/durham-mental-health-services/#CrisisServices` — **Crisis Services**
- `…/durham-mental-health-services/#FamilySupport` — **Family & Caregiver Support**
- `…/durham-mental-health-services/#SeniorsProgram` — **Seniors Program**
- `…/durham-mental-health-services/#IndigenousMentalHealthOutreach` — **Indigenous Mental Health Outreach**
- `…/durham-mental-health-services/` — **Hospital to Home Program (H2H)**
- `/our-services/kids-care/` → a **Mental Health and Addiction** child entry
- `https://www.lh.ca/about-us/annual-report/20252026-annual-report/` — **NOT in the sitemap at all** (LOADED-OK 168,881 bytes)
- `/about-us/credentialed-staff/…` → **Refer a Patient**
- Cancer Prevention and Screening → offsite `https://cercp.ca/`

**A sitemap-only sweep of `lh.ca` misses the single richest disability page on the site** (the DMHS
page, 155,235 bytes / ~25,000 chars of programme prose, five distinct programmes inside it).

---

## ⭐⭐ THE PATTERN THE VERIFIER MOST NEEDS — Durham's adult mental-health outpatient layer
## systematically EXCLUDES developmental/intellectual disability. Two doors do not.

Read as eligibility prose, first-party, all quoted below. This is the brief's "read for exclusions"
test and Lakeridge fails it four times over:

| programme | exclusion, verbatim |
|---|---|
| **DMHS Supportive Housing** | *"The program cannot accommodate individuals who have a significant cognitive/intellectual impairment as a primary diagnosis or who are in need of ongoing medical services"* |
| **AIMHS** (adult outpatient) | *"Moderate/severe impairment of cognitive function (for example due to dementia, acquired brain injury, developmental or intellectual disabilities)."* |
| **ACTT** | *"Individuals with a primary diagnosis other than a DSM Axis 1 psychotic mental health disorder. For example a primary diagnosis of personality disorder, substance use, anxiety, depression, developmental disability, or other organic disorders which are all more appropriately treated by other services."* |
| **Mental Health Day Treatment (all sites)** | *"Significant language, literacy, memory, or cognitive impairment(s)."* |

**The two doors that DO take them:**

| programme | inclusion, verbatim |
|---|---|
| **Durham Amaze — Early Psychosis Intervention** | *"There will be no exclusions based on prior psychiatric treatment, substance use, autism, or developmental disability – provided applicants are able to meaningfully engage in the program."* |
| **DMHS Community Support Program — Dual Diagnosis stream** | *"Dual Diagnosis – individuals with a developmental disability and mental health problems."* |

This is exactly the trap the brief warns about, found four times on one hospital's site. **Any row
authored for AIMHS / ACTT / MHDT / DMHS supportive housing must carry the exclusion**, or Antonio
will route a dual-diagnosis family into a programme that will turn them away.

---

## Candidates

### Durham Amaze — Early Psychosis Intervention (EPI), Lakeridge Health
- **What it is:** An outpatient early-intervention service for a first episode of psychosis, delivering up to three years of care in-office, at home, at school or in the community.
- **Who runs it:** Lakeridge Health (public hospital corporation) — hospital-delivered, Durham-wide.
- **Which municipality/municipalities:** Office in **Whitby**; serves Durham Region.
- **Catchment:** *"an outpatient, early intervention service for individuals 14-35 years of age offered through Lakeridge Health"* (the page names no geographic limit; Lakeridge's catchment is Durham Region).
- **Disability hook (quoted):** ⭐ *"There will be no exclusions based on prior psychiatric treatment, substance use, autism, or developmental disability – provided applicants are able to meaningfully engage in the program. In such cases, eligibility will be determined on a case-by-case basis during an intake assessment."* Plus: *"Have a diagnosis of a psychotic mental health disorder (affective or non-affective)"*, *"Be within five years of initial diagnosis"*.
- **Exclusions (quoted):** *"Individuals are Ineligible if: Psychosis is caused by a medical condition / Individual has received a cumulative 3 years of service from one or more EPI teams"*.
- **Ages:** **14–35**. (In-scope band 14–65 partially; 0–65 rule satisfied for 14–35.)
- **Cost / value:** Not stated on the page; hospital outpatient mental health in Ontario is OHIP-covered (Pinewood's sibling page states *"Services are covered by OHIP*"*).
- **How to apply:** *"Referrals will continue to be accepted from: Health-care professionals / Teachers / Family members / Self-referral"* — via **Central Connect**: call 905-440-7534 or 1-833-392-7363, fax 905-440-7560, email CentralConnectMHA@lh.ca, or the patient self-referral form / health-care provider e-referral form.
- **URLs:** parent `https://www.lh.ca/our-services/mental-health-and-addictions/child-youth-mental-health-services/` **LOADED-OK** (60,311 bytes) · child `https://www.lh.ca/our-services/mental-health-and-addictions/child-youth-mental-health-services/early-psychosis-intervention/` **LOADED-OK** (130,527 bytes)
- **Contact:** Whitby Mall, 1615 Dundas St. E., Lang Tower, 2nd Floor, Unit W-214, Whitby, ON. **Phone 905-721-4747 ext. 8.** (Taken from the EPI page itself; the page even gives walking directions — *"Standing just outside the main mall entrance (where the Bell Store is)… Do not enter the mall."*)
- **Currency evidence:** sitemap `<lastmod>2026-05-13</lastmod>`; page describes a *recently* centralised intake (*"We have moved to a centralized intake process with Central Connect"* on sibling pages).
- **Confidence:** **HIGH** — first-party, dated, eligibility + exclusions + address + phone all published.
- **Modality + provenance:** `lh.ca` sitemap enumeration → child-youth branch → direct fetch.
- **Already carried?** `grep -ic 'Amaze' data/local_resources.csv data/programs.csv` → **0 / 0. NEW.** (`Early Psychosis` → 0/0 too.)

### Child, Youth & Family Program (CYFP) — including the Intensive Ambulatory Program (IAP) day-treatment SCHOOL
- **What it is:** Lakeridge's outpatient children's mental-health programme (ages 5–18), and inside it an **8-week day-treatment school** for youth too unwell to attend school.
- **Who runs it:** Lakeridge Health — at the **Oshawa** hospital.
- **Which municipality/municipalities:** Oshawa (delivery); Durham Region (catchment).
- **Catchment:** *"The Child, Youth and Family Program (CYFP) at Lakeridge Health Oshawa provides a range of outpatient mental health services for children and adolescents."*
- **Disability hook (quoted):** *"provides compassionate and evidence-based mental health care to children and youth aged 5 to 18, as well as their caregivers"*; the IAP is *"an intensive, 8-week assessment and stabilization program for youth who are unable to attend school or function in the community due to severe mental health symptoms."*
- **Ages:** **5–18**.
- **Cost / value:** not stated (hospital outpatient).
- **How to apply:** *"Referrals are accepted through Central Connect with a physician's referral."* ⚠ **IAP referrals are internal only** — *"Referrals for the IAP are primarily made internally, through other CYFP programs."* A family cannot self-refer into the day school.
- **URLs:** `https://www.lh.ca/our-services/mental-health-and-addictions/child-youth-mental-health-services/child-youth-family-program-cyfp/` **LOADED-OK** (120,114 bytes)
- **Contact:** Central Connect 905-440-7534 / 1-833-392-7363 · CentralConnectMHA@lh.ca (from the same page).
- **Currency evidence:** sitemap `<lastmod>2025-08-28</lastmod>`; team list names *"grove school teachers"* i.e. the school is staffed.
- **Confidence:** **HIGH** for the programme, **MEDIUM** for the IAP's current intake volume (no dated schedule published).
- **Modality + provenance:** sitemap → child-youth branch.
- **Already carried?** 0 hits for Lakeridge anywhere in `data/`. **NEW.**
- ⭐ **Repoint note:** the old site had this as a *separate* service page, `/en/ourservices/Intensive-Ambulatory-Program.asp`. It did **not** end — it was folded into the CYFP page.

### DMHS Family Support Program — the caregiver programme
- **What it is:** A named support programme **for the family caregivers of adults with mental illness** — five distinct service streams, not a leaflet.
- **Who runs it:** Durham Mental Health Services, now part of **Lakeridge Health** (charitable not-for-profit integrated into the hospital's Mental Health & Addictions programme).
- **Which municipality/municipalities:** Durham Region — DMHS *"offers a range of mental health services, at locations spread throughout the Durham Region."*
- **Catchment (quoted):** *"Services available to Family Caregivers in Durham Region 16 years of age or older"*.
- **Disability hook (quoted):** *"Family Support Program offers services to the family caregivers of ADULTS with mental health issues. Our goal is to reduce stress by providing meaningful help to Supporters."*
- **The five streams, as published:** (1) **Individual Support Meetings** — *"By appointment only, Intake required"*; (2) **Family Peer Support Groups** — *"Members are expected to commit to the full 10-week cycle"*; (3) **Family Empowerment Workshops** — *"'stand alone' events"*; (4) **Family Education Nights** — *"drop-in events… All caregivers welcome - no Intake required"*; (5) **Suicide Survivors Groups** — *"for those whose loss took place at least three months ago"*.
- **Ages:** caregiver must be 16+; the person they support is an **adult**.
- **Cost / value:** *"Our services are free and confidential."* (DMHS page, top.)
- **How to apply:** Central Connect — CentralConnectMHA@lh.ca · 905-440-7534 or 1-833-392-7363.
- **URLs:** `https://www.lh.ca/our-services/mental-health-and-addictions/durham-mental-health-services/` **LOADED-OK** (155,235 bytes) — anchor `#FamilySupport`. ⚠ **Not in the sitemap as its own URL.**
- **Contact:** as above, from the same page.
- **Currency evidence:** sitemap `<lastmod>2025-09-24</lastmod>` on the DMHS page.
- **Confidence:** **HIGH.**
- **Modality + provenance:** nav-menu diff against the sitemap (the sitemap alone would have missed it).
- **Already carried?** `Durham Mental Health` → **0 / 0. NEW.**
- ⚠ Note for the verifier: the drop-in **Family Education Nights** stream needs **no intake** — that is the lowest-friction caregiver door in Durham found so far.

### DMHS Community Support Program — with a **Dual Diagnosis** stream and a **Transitional Aged Youth** stream
- **What it is:** Community-based intensive case management so people with mental illness can live in the community; individualised.
- **Who runs it:** Durham Mental Health Services / Lakeridge Health.
- **Which municipality/municipalities:** Durham Region-wide.
- **Catchment / eligibility (quoted):** *"Residents of Durham Region 16 years of age and older, living with mental health problems, who want support services in the community."* ⚠ **under-16 excluded.**
- **Disability hook (quoted):** *"Dual Diagnosis – individuals with a developmental disability and mental health problems."* and *"Transitional Aged Youth – youth between the ages of 16 – 24 who are newly diagnosed and/or new to the mental health system."* Also *"Forensic Transitional Case Management … in partnership with Ontario Shores"* and *"Homeless/Rent Supplement - operating from the lens of 'Ho[u]sing First'"*.
- **Ages:** **16+**.
- **Cost / value:** *"Our services are free and confidential."*
- **How to apply:** Central Connect (905-440-7534 / 1-833-392-7363 / CentralConnectMHA@lh.ca).
- **URLs:** `https://www.lh.ca/our-services/mental-health-and-addictions/community-mental-health-supports/community-support-program/` **LOADED-OK** (118,195 bytes) · richer duplicate at `…/durham-mental-health-services/` **LOADED-OK**
- **Contact:** as above.
- **Currency evidence:** sitemap `<lastmod>2025-10-14</lastmod>`.
- **Confidence:** **HIGH.**
- **Modality + provenance:** sitemap.
- **Already carried?** **NEW.**
- ⭐ **This is the ONE Lakeridge adult community door that explicitly takes developmental disability.** Route dual-diagnosis families here, not to ACTT/AIMHS/MHDT.

### DMHS Supportive Housing + Rent Supplement Program
- **What it is:** A graduated supportive-housing ladder (high / medium / low support) plus a rent supplement, for adults with serious mental illness.
- **Who runs it:** DMHS / Lakeridge Health.
- **Which municipality/municipalities:** **Whitby** named (McKay House); other houses named without a town — *"Scott, Skene, Sims and Ballantyne"* (medium), *"Smith and Barlow"* (low).
- **Catchment:** Durham Region (DMHS agency-wide statement).
- **Disability hook (quoted):** *"Individuals between the ages of 16 and up with a serious, long-standing mental illness"*.
- **⛔ EXCLUSION (quoted) — this is the brief's measured trap, confirmed first-party:** *"The program cannot accommodate individuals who have a significant cognitive/intellectual impairment as a primary diagnosis or who are in need of ongoing medical services"*. Also *"Those who are willing and able to live cooperatively with others"*.
- **Ages:** **16+**.
- **Cost / value:** **Rent Supplement Program** — *"The goal of this program is to assist people with mental health challenges to secure housing that is safe and affordable. A rent supplement, plus housing support, is available."* (no dollar figure published).
- **How to apply:** Central Connect · patient self-referral form / provider e-referral form.
- **URLs:** `https://www.lh.ca/our-services/mental-health-and-addictions/supportive-housing-programs/` **LOADED-OK 200 but CONTENT-EMPTY** — the two accordion tiles ("Addictions Supportive Housing Programs", "Residential Programs") render with **empty bodies**; only the Central Connect contact block has text. **The real prose lives at** `…/durham-mental-health-services/` **LOADED-OK** under "Residential Programs". (This corroborates `03_cmsm_sub_ow`'s observation and now supplies the missing text.)
- **Contact:** 905-440-7534 / 1-833-392-7363 · fax 905-440-7560 · CentralConnectMHA@lh.ca.
- **Currency evidence:** sitemap `<lastmod>2025-09-24</lastmod>`.
- **Confidence:** **HIGH** on eligibility and exclusion; **MEDIUM** on which municipality each house sits in (only McKay House/Whitby is located).
- **Already carried?** **NEW.**

### DMHS Crisis Services — Crisis C.A.L.L. Line, mobile crisis, crisis beds, Mental Health Safe Beds
- **What it is:** Durham's 24/7 mental-health crisis line, a mobile crisis team, short-stay crisis beds, and **Safe Beds as an alternative to incarceration**.
- **Who runs it:** DMHS / Lakeridge Health.
- **Which municipality/municipalities:** Durham Region-wide.
- **Catchment / ages (quoted):** *"Telephone support is available toll free, 24 hours per day, to support the individual (16+) in crisis and/or their supports"*; *"Anyone, aged 16+, in the community can access through the DMHS C.A.L.L"*.
- **Disability hook (quoted):** *"Mental Health Safe Beds - This program provides short-term residential crisis beds for individuals living with mental health problems, who are in contact with the justice system. The program offers a safe alternative (where appropriate) to incarceration or hospitalization."*
- **Ages:** **16+** (both the line and the mobile team).
- **Cost / value:** *"Available 24/7 – free and confidential support"*.
- **How to apply:** **Crisis C.A.L.L. Line 905-666-0483 / 1-800-742-1890 (toll-free), 24/7.** Mobile service Mon–Fri.
- **URLs:** `…/durham-mental-health-services/` **LOADED-OK** (anchor `#CrisisServices`) · `https://www.lh.ca/our-services/mental-health-and-addictions/mental-health-crisis-support/` (in sitemap, `<lastmod>2025-09-26</lastmod>`)
- **Contact:** as above.
- **Currency evidence:** `<lastmod>2025-09-24</lastmod>`.
- **Confidence:** **HIGH.**
- **Already carried?** **NEW.**
- ⚠ **A genuine gap for this project's population:** the crisis line's own floor is **16+**. Under-16 crisis is routed elsewhere (see Distress Centre Durham below, which publishes no age floor).

### Distress Centre Durham (operated within Lakeridge Health's MH&A programme)
- **What it is:** A 24/7 volunteer-staffed distress/help line.
- **Who runs it:** listed as a Lakeridge Health MH&A service — `/our-services/mental-health-and-addictions/distress-centre-durham/`.
- **Which municipality/municipalities:** Durham Region.
- **Catchment:** Durham Region (parent page).
- **Disability hook (quoted):** *"These specially trained responder volunteers provide: Emotional support and encouragement; Crisis management; Suicide risk assessment; Community resource/referral information; and Emergency intervention."*
- **Ages:** **no age floor published** — unlike the C.A.L.L. Line's 16+.
- **Cost:** *"Available 24/7 – free and confidential support"*.
- **How to apply:** **905-430-2522 / 1-800-452-0688 (toll-free)**, 24/7.
- **URLs:** `https://www.lh.ca/our-services/mental-health-and-addictions/distress-centre-durham/` (sitemap `<lastmod>2025-08-29</lastmod>`) · volunteer child page `…/volunteer-with-dcd/` (`2025-08-26`)
- **Currency evidence:** two dated sitemap entries, plus the number is repeated on the DMHS page.
- **Confidence:** **HIGH** for existence/contact; **MEDIUM** that no age floor applies (absence of a stated floor is not a stated absence of one).
- **Already carried?** `Distress Centre Durham` → **0 / 0. NEW.**

### Fetal Alcohol Syndrome Diagnostic Clinic — Lakeridge Health (with the **FASD worker** connection)
- **What it is:** A multidisciplinary FASD **diagnostic** clinic — the body that produces the diagnosis — plus a route to the community FASD worker.
- **Who runs it:** Lakeridge Health, **Oshawa Hospital**, *"A Wing at the PARC Clinic registration desk"*.
- **Which municipality:** Oshawa (site).
- **Catchment (quoted) — ⭐ FIVE service areas, far wider than Durham:** *"Child or youth resides in **Scarborough, Durham Region, Haliburton County and City of Kawartha Lakes, Northumberland County, or Peterborough**"*.
- **Disability hook (quoted):** *"Our FASD Diagnostic Clinic offers FASD assessment services for children from birth to 18 years of age."* Plus *"We can also help connect you to the FASD worker in your community. The FASD worker program is available to any family with a child or youth with FASD, or suspected of having FASD."*
- **⛔ Eligibility gate (quoted):** *"Clear confirmation of prenatal alcohol exposure"* — **no confirmed exposure, no assessment.** That is the hard filter and it is not obvious from the name.
- **Ages:** **birth–18**.
- **Cost:** not stated (hospital clinic).
- **How to apply:** *"Referrals for the Clinic can be made by completing the FASD Diagnostic Clinic Ocean e-Referral"*; fax referrals to 905-721-4857.
- **URLs:** parent `https://www.lh.ca/our-services/kids-care/` **LOADED-OK** (139,288 bytes) · child `https://www.lh.ca/our-services/kids-care/fetal-alcohol-syndrome-diagnostic-clinic/` **LOADED-OK** (117,348 bytes)
- **Contact:** **Tel 905-576-8711 ext. 33798 · Fax 905-721-4857 · fasd@lh.ca**; Oshawa Hospital, A Wing, PARC Clinic desk, 3rd floor. *"Clinic Hours: By appointment only."*
- **Currency evidence:** sitemap `<lastmod>2025-09-26</lastmod>`; live Ocean e-referral route.
- **Confidence:** **HIGH.**
- **Already carried?** `Lakeridge` → 0/0. Existing FASD rows in `data/` are **Halton FASD Collaborative**, **Camp Unity**, **De dwa da dehs nye>s** (Hamilton) — none is this clinic and none has this catchment. **NEW.**
- ⚠ **Cross-area value:** this clinic's catchment includes **Scarborough**, i.e. part of the already-shipped **Toronto** area. A Toronto family seeking FASD diagnosis is served from Oshawa. Worth a Toronto-area cross-reference row, not just a Durham one. `06_snowball_sub_inst` flagged this clinic but did **not** report the five-area catchment or the prenatal-exposure gate.

### Durham Appraisal and Screening Initiative for Youth (DASIY)
- **What it is:** Mental-health/substance-use screening of **every youth in the criminal justice system**, delivered in the courthouse.
- **Who runs it:** Lakeridge Health Mental Health + Pinewood Centre staff.
- **Which municipality:** the Durham courthouse (Oshawa) — *"The DASIY counsellor will be present at the courthouse every Tuesday on Youth Court day."*
- **Catchment:** Durham youth court.
- **Disability hook (quoted):** *"this process is used to identify issues such as depression, anxiety, suicide risk, substance use, anger and aggression, somatic complaints, and traumatic experiences. Based on the results, and in collaboration with the youth, appropriate community referrals will be facilitated."*
- **Ages / inclusion (quoted):** *"Inclusionary Criteria: Youth aged 12–18 involved in the criminal justice system."*
- **Cost:** free (voluntary hospital service).
- **How to apply:** *"Referrals can occur at any stage of the court process… Approach the counsellor at any time, either in person"* — **named worker: Samantha Handrigan, shandrigan@lh.ca, 905.721.4747 ext. 31182.**
- **URLs:** `https://www.lh.ca/our-services/mental-health-and-addictions/navigating-mental-health-the-legal-system/durham-appraisal-and-screening-initiative-for-youth-dasiy/` **LOADED-OK** (118,893 bytes)
- **Currency evidence:** sitemap `<lastmod>**2026-07-23**</lastmod>` — one of the most recently edited pages on the site, and a named living staff contact.
- **Confidence:** **HIGH.**
- **Already carried?** **NEW.**

### Pinewood Centre — Parent and Family Member Services (incl. COSA, children of a substance-using adult)
- **What it is:** Assessment, groups and short-term case management for **family members of someone with substance-use problems**, including a stream for the **child** of a using adult.
- **Who runs it:** Pinewood Centre (Lakeridge Health addictions service).
- **Which municipality:** Durham Region (Pinewood sites); Central Connect intake.
- **Catchment:** Durham Region (Lakeridge MH&A).
- **Disability hook (quoted):** *"Individual short-term services are also available for a child of a substance using adult (COSA) between the ages of 12-18."* and *"The Parents Group is an eight-session program… Topics include education regarding substance use and symptoms of mental health concerns…"*
- **Ages:** COSA **12–18**; adult family-member groups 18+.
- **Cost / value (quoted) — ⭐ a real cost fact:** *"Services are covered by OHIP\* and are confidential. \*The Back on Track Program is not covered by OHIP."* **Back on Track (impaired-driving remedial) is the one Lakeridge MH&A programme that is NOT OHIP-covered** — that is a fee exposure a family will meet and it is stated only in a footnote.
- **How to apply:** Central Connect 905-440-7534 / 1-833-392-7363 · CentralConnectMHA@lh.ca · self-referral form.
- **URLs:** `https://www.lh.ca/our-services/mental-health-and-addictions/addictions-care/parent-and-family-member-services/` **LOADED-OK** (119,219 bytes)
- **Currency evidence:** sitemap `<lastmod>2025-08-28</lastmod>`.
- **Confidence:** **HIGH.**
- **Already carried?** `Pinewood` → **0 / 0. NEW.**

### Complex Continuing Care — Lakeridge Health (Bowmanville + Whitby) ⚠ **CORRECTION to a sibling finder**
- **What it is:** A temporary inpatient care setting for people with complex, non-urgent medical needs, bridging to the next care setting.
- **Who runs it:** Lakeridge Health.
- **Which municipality/municipalities:** **Bowmanville** (Clarington) — units 1 South and 2 South, 47 Liberty Street S — and **Whitby** — units 4 East and 4 West, 300 Gordon Street.
- **Catchment:** Durham Region (hospital corporation).
- **Disability hook (quoted):** *"Complex Continuing Care (CCC) is a temporary care setting to support patients with complex and non-urgent medical care needs transition to their next stage of care."* Team includes *"nurses, personal support workers, physiotherapists, occupational therapists, social workers, dietitians, physician, pharmacists, recreation therapists, and spiritual health practitioners."*
- **Ages:** ⚠ **NO AGE LIMIT IS PUBLISHED ON THIS PAGE.** The page sits under a `/our-services/seniors-health/` URL path but its prose states no age restriction.
- **Cost / value (quoted):** *"**Co-payment will apply to all patients as per the Ministry of Health**."* — a real, unavoidable charge and the single most decision-relevant sentence on the page.
- **How to apply:** via hospital transfer (no public intake route published).
- **URLs:** `https://www.lh.ca/our-services/seniors-health/seniors-and-complex-continuing-care/` **LOADED-OK** (118,207 bytes)
- **Contact:** Bowmanville 905-623-3331 · Whitby 905-668-6831 (both on the page).
- **Currency evidence:** sitemap `<lastmod>2025-09-26</lastmod>`.
- **Confidence:** **MEDIUM-HIGH** — high on the facts, medium on scope because no age is stated either way.
- **Already carried?** **NEW.**
- ⚠⚠ **CORRECTION, quoting both sides.** `notes/w1_pool/durham/findings/06_snowball_sub_inst.md` line ~163 states: *"Excluded on scope: the whole `our-services/seniors-health/` branch (GAIN Clinic, Geriatric Emergency Medicine, Internal Geriatric Consult Team, Seniors and Complex Continuing Care) — **65+**."* The CCC page's own text says only: *"Complex Continuing Care (CCC) is a temporary care setting to support patients with complex and non-urgent medical care needs…"* — **no age appears anywhere on it.** The 65+ exclusion was inferred from the URL path, which is precisely the failure the brief names (*"not the URL path either: three in-scope 18+ Toronto programs sit under `/seniors-services/` URLs"*). **CCC should be re-examined for the 0–65 population, not dropped.** (I did not check GAIN / GEM / IGCT — those three do name geriatrics in their titles.)

### Lakeridge Health at Home (LH@Home) and the Reactivation Program — both Bayshore partnerships
- **What it is:** Two time-limited post-discharge rehab programmes: one in the patient's own home, one in a transitional care unit inside a long-term-care home.
- **Who runs it:** Lakeridge Health **in partnership with Bayshore HealthCare** (private provider). Reactivation is *"at the Transitional Care Unit located within **Traditions of Durham**"*.
- **Which municipality:** LH@Home — patient's home, Durham. Reactivation — Traditions of Durham (Oshawa).
- **Catchment:** Lakeridge dischargees.
- **Disability hook (quoted):** LH@Home *"delivers time-limited restorative support to patients when discharged from hospital. Th[is] enables patients to continue their recovery journey and access rehabilitative care in their own home."* Reactivation: *"supports patients, who no longer need to be in hospital, access to rehabiliative care… The interprofessional team… includes nurses, personal support workers, physiotherapists, occupational therapists, rehabiliative assistances, dietitians, and recreation therapists."*
- **Ages:** not stated.
- **Cost:** not stated.
- **How to apply:** **no public intake route** — hospital-initiated at discharge only. (Worth saying plainly to a caregiver: you cannot apply, you can only ask the discharge planner.)
- **URLs:** `https://www.lh.ca/our-services/rehabilitation/lakeridge-health-at-home/` **LOADED-OK** (113,677) · `https://www.lh.ca/our-services/rehabilitation/reactivation-program/` **LOADED-OK** (114,520)
- **Currency evidence:** sitemap `<lastmod>2025-09-26</lastmod>` and `2025-09-18`.
- **Confidence:** **MEDIUM** — real and dated, but thin pages with no eligibility, ages, or cost.
- **Already carried?** `Bayshore` → 1 hit in each file (a different area's row) — **check catchment before authoring**; the Lakeridge partnership itself is **NEW**.

### Hospital to Home (H2H) — Lakeridge + Pinewood + DMHS + CMHA integrated transition team
- **What it is:** An integrated team working the inpatient units and the ED to link people to community mental-health supports **before** discharge.
- **Who runs it (quoted):** *"The Hospital to Home team is an integrated team including Lakeridge Health (including Pinewood and Durham Mental Health Services) and Canadian Mental Health Association."*
- **Which municipality:** *"Services provided in-person at LHO and LHAP"* — **Lakeridge Health Oshawa** and **Lakeridge Health Ajax Pickering**.
- **Catchment:** those two hospital sites.
- **Disability hook (quoted):** *"supports inpatient units as well as in the Emergency Department to ensure timely availability and accessibility of community mental health supports… the team also supports the transition from inpatient to outpatient by linking the individual to community supports prior to discharge."*
- **Ages:** not stated.
- **Cost:** free (hospital).
- **How to apply:** in-hospital; peer-support referrals *"via Epic, 'after visit procedures', 'Hospital to Home', 'Peer Support', email at chcull@lh.ca. or phone call - ext. 36154"*.
- **URLs:** `…/durham-mental-health-services/` **LOADED-OK** — ⚠ **H2H has NO page of its own and is NOT in the sitemap.**
- **Contact:** Chris Cull, DMHS Peer Support Specialist, chcull@lh.ca, ext. 36154.
- **Currency evidence:** `<lastmod>2025-09-24</lastmod>`; named living staff member.
- **Confidence:** **MEDIUM-HIGH** (first-party, named staff, but only two paragraphs).
- **Already carried?** **NEW.**

### DMHS Indigenous Addiction and Mental Health Outreach
- **What it is:** A single named outreach worker providing mental-health navigation and holistic support to First Nation, Métis and Inuit community members.
- **Who runs it:** DMHS / Lakeridge Health.
- **Which municipality:** Durham Region.
- **Catchment (quoted):** *"self-identified First Nation, Metis, and Inuit (FNIM) members of the community who require assistance with mental health recovery."*
- **Disability hook (quoted):** *"provides support and community service navigation to self-identified First Nation, Metis, and Inuit (FNIM) members of the community who require assistance with mental health recovery."*
- **Ages:** not stated.
- **Cost:** free.
- **How to apply:** *"contact Connie Spencer at 905-439-0268 or cspencer@lh.ca"*.
- **URLs:** `…/durham-mental-health-services/#IndigenousMentalHealthOutreach` **LOADED-OK** — ⚠ not a sitemap URL.
- **Currency evidence:** `<lastmod>2025-09-24</lastmod>`; named worker with a direct line.
- **Confidence:** **MEDIUM-HIGH** — a one-person programme; verify the person is still in post before shipping.
- **Already carried?** **NEW.**

### Durham Ontario Health Team — Lakeridge's role, and the 19-signatory partner list
- **What it is:** Durham's OHT — the integrated-care partnership; useful to this project mainly as a **validated provider list for Durham**.
- **Who runs it:** a partnership; Lakeridge Health hosts the page. *"Lakeridge Health is a proud member of the Durham OHT."*
- **Catchment (quoted):** *"broad support from more than 70 health-care partners across Durham Region"*; *"the core Durham OHT partnership group is comprised of 19 signatory organizations"*.
- **Disability hook:** indirect — the partner list is the hook. Named partners include **Alzheimer Society Durham Region · Brock Community Health Centre · Carea Community Health Centre · CBI Health Group · Clarington Family Health Organization · Community Advantage Rehabilitation · Community Care Durham · Complex Injury Rehab Inc. · Durham Mental Health Services · Grandview Children's Centre · Lakeridge Health · March of Dimes Canada · Medical Associates of Port Perry · North Durham Family Health Team · Oshawa Clinic Group · Partners in Community Nursing · SE Health · The Regional Municipality of Durham · Victorian Order of Nurses for Canada, Ontario Branch, Durham Site (VON DURHAM)**.
- **Dates (quoted):** *"The Ministry of Health (MOH) announced the province's first OHTs in December 2020. The Durham OHT was among this group."*
- **How to apply:** n/a — **contact: Lisa Kitchen, Director, Durham OHT, submissions@doht.ca**.
- **URLs:** `https://www.lh.ca/about-us/durham-ontario-health-team/` **LOADED-OK** (66,139 bytes); offsite `doht.ca` **not probed by me**.
- **Currency evidence:** sitemap `<lastmod>2025-09-16</lastmod>`; *"Please continue to watch this page for updates"*.
- **Confidence:** **HIGH** for the list; **not itself a family-facing programme**.
- **Already carried?** `Ontario Health Team` → **0 / 0.**
- ⭐ **Use:** this is a 19-name **cross-check list** against the sweep's provider set. **Complex Injury Rehab Inc.**, **Community Advantage Rehabilitation**, **Partners in Community Nursing**, **Medical Associates of Port Perry** and **North Durham Family Health Team** are the ones I did not see elsewhere in the Durham pool.

---

## URL REPOINT TABLE

Every `lakeridgehealth.on.ca` URL that appears anywhere in `notes/w1_pool/durham/`, plus the legacy
service paths recovered from Wayback CDX that a verifier is most likely to meet.

**Method used throughout:** direct `curl --compressed -L` against the old URL (recording final URL +
status), then content-match against the `lh.ca` sitemap and a body read of the successor.

### A — URLs actually present in this wave's pool

| OLD URL | NEW URL / GONE / BLOCKED | how verified | quoted proof line from the new page |
|---|---|---|---|
| `https://www.lakeridgehealth.on.ca` (bare, 6 occurrences — `02_211index` stores it as the DMHS record's URL) | **REPOINT → `https://www.lh.ca/`** | curl -L: HTTP 200, final `https://www.lh.ca/`, 115,191 bytes, 1 redirect | site title `Lakeridge Health`; footer *"© 2026 Lakeridge Health … Made with Govstack"* |
| `https://www.lakeridgehealth.on.ca/robots.txt` (3) | **REPOINT → `https://www.lh.ca/robots.txt`** | curl -L: 200, 150 bytes | *"Sitemap: https://www.lh.ca/sitemap-xml/"* |
| `https://www.lakeridgehealth.on.ca/sitemap.xml` (2) | **REPOINT → `https://www.lh.ca/sitemap-xml/`** (the `.xml` form also serves) | curl -L: 200, 144,275 bytes, 586 `<loc>` | `<loc>https://www.lh.ca/our-services/mental-health-and-addictions/</loc><lastmod>2025-11-18</lastmod>` |
| `https://www.lakeridgehealth.on.ca/en/ourservices/mental-health.asp` (1, in `03_cmsm_sub_ow_hunt.md`) | **REPOINT → `https://www.lh.ca/our-services/mental-health-and-addictions/`** — **NOT gone** | old URL 404s at `lh.ca` (title *"Not Found 404 \| Lakeridge Health"*); successor confirmed by content | successor branch carries 30+ live children incl. *"Adult Integrated Mental Health Services (AIMHS)"*, *"Assertive Community Treatment Team (ACTT)"* |
| `https://dmhs.ca/` (legacy DMHS domain, cited in `03_cmsm_sub_ow_hunt.md`) | **ALIVE — serves the Lakeridge DMHS page** (reported 200 / 155,235 bytes by the sibling finder; **byte-identical in size to my `lh.ca` fetch of `…/durham-mental-health-services/`, 155,235 bytes** — same content) | size match against my own fetch | *"Durham Mental Health Services (DMHS) is a charitable not-for-profit agency providing services and supports to individuals and families…"* |

**Headline: 4 repointed · 0 gone · 0 blocked · 1 legacy domain confirmed alive.**
**No `lakeridgehealth.on.ca` URL in this wave turned out to be a dead programme.** The relaunch rule
held in every case.

### B — legacy service paths recovered from Wayback CDX (500 unique `/en/ourservices/` URLs enumerated)

CDX call: `curl --compressed 'https://web.archive.org/cdx/search/cdx?url=lakeridgehealth.on.ca%2Fen%2Fourservices%2F&matchType=prefix&fl=original&collapse=urlkey&limit=500'` → **500 rows** (the limit was hit, so this is a sample, not an enumeration). Mapped the disability-relevant ones:

| OLD legacy path | NEW URL / status | note |
|---|---|---|
| `/en/ourservices/Adult-Mental-Health.asp` | → `/our-services/mental-health-and-addictions/adult-outpatient-mental-health-services/` | renamed, alive |
| `/en/ourservices/Child---Adolescent-Inpatient-Program--CAIP-.asp` | → `/our-services/mental-health-and-addictions/child-youth-mental-health-services/child-adolescent-inpatient-program-caip/` | alive |
| `/en/ourservices/childyouthandfamilyprogram.asp` | → `…/child-youth-family-program-cyfp/` | alive |
| `/en/ourservices/Intensive-Ambulatory-Program.asp` | → **FOLDED INTO** `…/child-youth-family-program-cyfp/` (section "Intensive Ambulatory Program (IAP) - Day Treatment School Program") | ⭐ **not ended — absorbed.** A path-only check would have called this dead. |
| `/en/ourservices/Child-and-Youth-Outpatients.asp` | → `…/child-youth-mental-health-services/` | alive |
| `/en/ourservices/earlypsychosisintervention.asp` | → `…/early-psychosis-intervention/` | alive, rebranded **"Durham Amaze"** |
| `/en/ourservices/eatingdisordersprogram.asp` | → `…/eating-disorders-program/` | alive |
| `/en/ourservices/daytreatmentprogram.asp` | → `…/adult-outpatient-mental-health-services/mental-health-day-treatment-programs/` | alive |
| `/en/ourservices/Pinewood-Centre-for-Addictions.asp` · `Pinewood-Centre-Addictions-Support-Services.asp` · `Mental-Health---Pinewood-Centre.asp` | → **no single Pinewood page** on `lh.ca`; Pinewood survives as the **brand inside** `/our-services/mental-health-and-addictions/addictions-care/*` (12 children) | ⚠ **name is being retired from the URL layer.** Anyone searching "Pinewood" on `lh.ca` finds prose, not a page. |
| `/en/ourservices/Community-Respiratory-Services.asp` | → `/our-services/rehabilitation/community-respiratory-services/` | alive |
| `/en/ourservices/complexcontinuingcare.asp` | → `/our-services/seniors-health/seniors-and-complex-continuing-care/` | alive — **and the move under `/seniors-health/` is what caused a sibling finder to drop it as 65+** |
| `/en/ourservices/amputeeprostheticclinic.asp` | → `/our-services/rehabilitation/amputee-clinic/` + `/amputee-rehabilitation/` (**split into two**) | alive |
| `/en/ourservices/Neurological_Rehabilitation.asp` | → `/our-services/rehabilitation/neurological-rehabilitation/` + `/our-services/stroke-care/outpatient-neurological-rehabilitation/` | alive |
| `/en/ourservices/feedingandswallowingclinic.asp` | → `/our-services/kids-care/feeding-and-swallowing-clinic/` | alive |
| `/en/ourservices/PARC-Clinic.asp` | → `/our-services/kids-care/paediatric-acute-referral-clinic/` | alive |
| `/en/ourservices/geriatricassessmentandrehabilitation.asp` · `geriatricclinic.asp` | → `/our-services/seniors-health/gain-clinic/` | alive (out of scope on age) |
| `/en/ourservices/Centre-for-Complex-Diabetes-Care.asp` | ⚠ **NO successor page with that name.** `lh.ca` has only `/our-services/diabetes-care/` (`<lastmod>2026-08-04</lastmod>`) | **UNSETTLED — flagged, not asserted.** A named "Centre for Complex Diabetes Care" existed; whether it still runs under the generic Diabetes Care page needs a body read I did not complete. Do **not** record as ended. |
| `/en/ourservices/crisisintervention.asp` | → `…/mental-health-crisis-support/` and `…/durham-mental-health-services/#CrisisServices` | alive |
| `/en/ourservices/Back-on-Track-Impaired-Driving.asp` | → `/our-services/mental-health-and-addictions/addictions-care/back-on-track-impaired-driving-program/` | alive; **now flagged NOT OHIP-covered** |
| `/en/ourservices/Problem-Gambling.asp` | → `…/addictions-care/problem-gambling-gaming-and-technology-use/` | alive, **scope widened to gaming and technology use** |

---

## Section 2 — Durham Region document layer (`durham.ca`)
*(Job 2 — see the hunt record; results below.)*

PENDING.
