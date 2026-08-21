# 06_snowball sub-agent B (Opus) — THE SCHOOL-BOARD / SEAC LEG — Waterloo Region
Status: COMPLETE
Date: 2026-08-21

## Summary
Four boards worked: WRDSB (403 cleared via `r.jina.ai`), WCDSB (loads clean; its `wp-json` search is
open), Conseil scolaire Viamonde (`csviamonde.ca` — parked-domain trap avoided) and Csc MonAvenir
(`/nos-ecoles/` trap avoided via `wp-json`).

**6 FINDS at HIGH confidence, 2 at MEDIUM, 4 EDITS to carried rows, 4 verified absences.**

Best three: (1) the **WRDSB ECPP roster 2025-2026** — eight care-and-treatment providers, **none of
which is in Layer 1 at all**; (2) the **WWDSS Passport Funding Preparation Bursary**, which pays for
the psychological assessment a young adult needs to qualify for Passport at 18 — a documented cost
barrier Layer 1 answers nowhere; (3) the **Counselling Collaborative of Waterloo Region's autism
stream**, whose published payment options include **Ontario Autism Program core funding** — a use of
OAP money Layer 1 does not carry.

The single highest-yield artifact in this modality was not a roster page but the **"Association
Reports" block in each monthly WRDSB SEAC minute PDF** — a dated, first-party programme calendar for
every member association. All four WWDSS bursaries came from there.

## SEAC MEMBER-ASSOCIATION ROSTERS (verbatim, per board)

### WRDSB — CURRENT roster, from `https://www.wrdsb.ca/learning/programs/special-education/seac/` (LOADED-OK via `r.jina.ai`, body read, 5,361 bytes)

Verbatim under the heading **"SEAC Associations"** — "SEAC community associations are always happy to
support you with any questions that you have about the exceptionalities that we represent. SEAC
includes the following associations:"

- Autism Ontario – Waterloo Region — `https://www.autismontario.com/`
- Easter Seals Ontario — `http://www.easterseals.org/`
- Epilepsy South Central Ontario (Kitchener-Waterloo) — `https://www.epilepsysco.org/`
- FASD ONE Fetal Alcohol Spectrum Disorder / Ontario Network of Expertise — `https://www.fasdontario.ca/`
- Learning Disabilities Association of Wellington County — `https://ldawc.ca/`
- Ontario Federation for Cerebral Palsy — `https://www.ofcp.ca/`
- Ontario Parents of Visually Impaired Children — `https://opvic.ca/`
- Waterloo Wellington Down Syndrome Society — `https://www.wwdss.ca/`

**"Non-Association Members"**
- Waterloo Region Family Network — `https://wrfn.info/`
- YMCA of Three Rivers — `https://www.thisisy.ca/ymcaofthreerivers/`

**"Trustees on SEAC"** — Joe Meissner & Samantha Estoestra

**"Previous Member Associations"** (verbatim — these are LAPSED, and that matters: do not present them
as current Waterloo doors)
- Deaf and Hard of Hearing
- Parents for Children's Mental Health
- Tourettes Association
- Society of Bright Children

**Membership rule, verbatim:** "SEAC can have representatives of up to 12 community associations. …
To join, you must be a Canadian citizen, 18+, live in Waterloo Region, and *not* be an employee of
the school board."

**Meeting cadence, verbatim:** "SEAC meets on the **2nd Wednesday** of each month from **7 to 9 p.m.
online**."

**Contact (verbatim from the same page):** Jennifer Crawford, Administrative Assistant,
jennifer_crawford@wrdsb.ca / seac@wrdsb.ca / 519-570-0003 ext. 4235 · Roberta Thompson, Meeting Chair,
seac@wrdsb.ca · Jodi Albrecht, Superintendent, Student Achievement & Well-Being (Special Education),
jodi_albrecht@wrdsb.ca · Stephen McCrae, System Administrator – Special Education,
stephen_mccrae@wrdsb.ca

### WRDSB — SECOND, STALE roster on the SAME SITE, from `https://www.wrdsb.ca/community/partner-seac/` (LOADED-OK via `r.jina.ai`, 5,466 bytes)

⚠ **The board publishes TWO different SEAC rosters that disagree.** This page carries orgs the
`/learning/…/seac/` page lists as *previous* members, and it uses the OLD name for the Down Syndrome
society. Treat `/learning/…/seac/` as current and this one as a historical index — but it is the more
useful page, because it carries descriptions and phone numbers the current page omits.

"**Association Members**" (verbatim, with the site's own descriptions abridged to the identifying line):
- **Association for Bright Children of Ontario** — abcontario.ca
- **Autism Ontario** • Waterloo Region
- **Easter Seals Ontario** — "Works to support children and youth with physical disabilities, by assisting families with the purchase of equipment, as well as providing summer camp opportunities."
- **FASD ONE (Ontario Network of Expertise)**
- **Ontario Federation for Cerebral Palsy** — "A support group, affiliated with the Ontario Federation for Cerebral Palsy, for parents…"
- **Parents for Children's Mental Health** • Waterloo Region • **519 749 8740 x212**
- **Tourette Syndrome Foundation of Canada**
- **VIEWS Blind/Low Vision** — "A group of parents affiliated with a provincial group called VIEWS whose children are CNIB clients."
- **VOICE for Hearing Impaired Children**
- **Waterloo Regional Down Syndrome Society** • **519 896 4488** — wrdss.ca

"**Non-Association Members**" (verbatim):
- **Family and Children's Services of Waterloo Region** • **519 576 0540** — "F&CS is the Children's Aid Society for the Regional Municipality of Waterloo."
- **Carizon Family and Community Services** — carizon.ca — "Carizon specializes in children's mental health, youth engagement and development, family violence services, individual and family counselling, parental support and education, credit counselling, workplace resilience, settlement support and community wellness."
- **Waterloo Region Family Network** — wrfn.info

### WCDSB — CURRENT roster, from `https://www.wcdsb.ca/programs-and-services/special-education/special-education-advisory-committee-seac/` (LOADED-OK to plain `curl --compressed`, HTTP 200, 1,286,232 bytes, body extracted and read)

Verbatim table, "SEAC Representative | Organization | Organization Contact Information":

| Representative | Organization | Contact |
|---|---|---|
| Bob Sikora, Trustee | Waterloo Catholic District School Board | 519-578-3660 |
| Conrad Stanley, Trustee | Waterloo Catholic District School Board | 519-578-3660 |
| Karen Applebee | Waterloo Region Family Network | 519-886-9150 |
| Kimberly Murphy | Waterloo Regional Down Syndrome Society | 519-896-4488 |
| Amanda Hennig | Waterloo Regional Police | 519-579-9668 |
| Laura Shoemaker | International Dyslexia Association Ontario | 416-716-9296 |
| Cindy Benedetti | Family and Children's Services of the Waterloo Region | 519-576-0540 |
| Daina Colbourne | Centre for ADHD Awareness | 416-637-8584 |
| Jeanne Gravelle | Member at Large | N/A |
| Monica Wenzlaff | Autism Ontario | N/A |

Co-Chairs: Laura Shoemaker (International Dyslexia Association Ontario) and Cindy Benedetti (Family
and Children's Services of Waterloo Region). Staff resources: **Gerald Foran, Superintendent of
Learning, Special Education**; **Erin Lemak, Principal of Student Services & Education and Community
Partnership Programs** (⚠ "Education and Community Partnership Programs" = ECPP, the successor name
for Section 23 care-and-treatment classes — pursued below).

Meeting cadence, verbatim: "SEAC meets normally on the first Wednesday of each month at 6:00 p.m.
Meetings take place in the Board Room at **35 Weber St. W., Unit A, Kitchener** and are open to the
public. Delegations wishing to address the Committee must register five calendar days prior to the
meeting by calling 578-3660…"

**Currency evidence for the WCDSB roster:** the same page indexes minutes through **May 20, 2026** and
an agenda for **SEAC Meeting June 15, 2026**.

⚠ **Cross-board naming conflict, both first-party, same phone number:** WRDSB's current page calls it
**"Waterloo Wellington Down Syndrome Society" (wwdss.ca)**; WCDSB and WRDSB's own `/community/partner-seac/`
page call it **"Waterloo Regional Down Syndrome Society" (wrdss.ca)**, both giving **519 896 4488**.
Same body, two names in circulation. We already carry it as *Waterloo Wellington Down Syndrome
Society* (found by an earlier pass); the alias is worth carrying.


---

## FINDS

### Counselling Collaborative of Waterloo Region (CCWR) — and its Autism Mental Health Services stream
- **What it is:** A single front door — one phone number and one request form — to affordable, sliding-scale counselling delivered by six non-profit community mental health agencies across Waterloo Region, with a trained autism/neurodiversity stream inside it that can be paid for with Ontario Autism Program core funding.
- **Who runs it:** A partnership of six charities (charity tier). Named by WRDSB's own Special Education Plan as the counselling route it points families to.
- **Which municipality/municipalities:** Kitchener, Waterloo, Cambridge, Wilmot (New Hamburg) and Woolwich (Elmira) have member-agency offices; the collaborative states it serves the whole region.
- **Catchment:** verbatim — "The Counselling Collaborative of Waterloo Region (CCWR) is a unique partnership between six non-profit, community mental health agencies within Waterloo Region. We work together to make it easier for you to find local and affordable counselling, **wherever you live in the region**."
- **Disability hook:** the collaborative's own "We Can Help With" list names, verbatim, "**Autism, ADHD, Neurodiveristy**" [sic] and "**Coping with health concerns and disabilities**". Its dedicated Autism Mental Health Services page states the agencies took an "**Autism Program Work Capacity Grant, to increase our capacity to provide professional mental health supports to autistic children and youth**", and reports "**56 Therapists across the CCWR were trained in evidence-based individual therapy for autistic children and youth**", "17 Therapists also received training in group therapy for autistic children and youth", "21 Support Staff such as Intake Workers and Reception Staff received training to increase their knowledge of autism", and one senior therapist certified as a clinical supervisor.
- **Ages:** verbatim — "**Adults of any age, children and youth are all welcome.**" The autism stream is scoped to "autistic children and youth".
- **Cost / value:** verbatim — "fees are calculated based on your income and ability to pay… **No one is turned away based on an inability to pay for service.**" Payment options listed verbatim: "Sliding scale based on your income. Insurance benefits. **Ontario Autism Core Funding (if you have been approved through OAP).**" ⭐ This is a *use* for OAP core funding that Layer 1 does not currently carry anywhere.
- **How to apply:** four published routes, verbatim — "Fill out our Request for Counselling Form"; "Call our Centralized Intake line at **519-884-0000**"; "Ask your Family Doctor to make a referral to the Counselling Collaborative of Waterloo Region"; "Call any of the member agencies and speak to an Intake Worker." Also runs **Quick Response** single-session drop-in counselling.
- **URLs:** `https://counsellingwr.ca/` — **LOADED-OK** (HTTP 200, 20,982 bytes, body read) · `https://counsellingwr.ca/autism-mental-health-services/` — **LOADED-OK** (HTTP 200, 18,429 bytes, body read).
- **Contact:** Centralized Intake **519-884-0000** (from the home page). Member agencies, verbatim from the same page:
  - **Camino Wellbeing + Mental Health** — 400 Queen Street South, Kitchener — **519-743-6333** — caminowellbeing.ca
  - **Interfaith Counselling Centre** — 23 B Church Street, New Hamburg — **519-662-3092** — interfaithcounselling.ca
  - **Muslim Social Services Waterloo Region** — 480 Charles St. E, Kitchener — **226-240-8996** — msswr.org
  - **Porchlight Counselling & Addiction Services** — 1315 Bishop St N, Unit 203, Cambridge — **519-621-5090** — porchlightcnd.org *(already in the pool)*
  - **Shalom Counselling Services** — 9 Avondale Avenue South, Waterloo — **519-886-9690** — shalomcounselling.org
  - **Woolwich Counselling Centre** — 65 Memorial Avenue, Elmira — **519-669-8651** — woolwichcounselling.org *(already in the pool)*
  - Quick Response child/youth drop-in: **480 Charles St, Kitchener**, Mon–Thu 12:00–18:00, Fri 12:00–15:00.
- **Currency evidence:** named as a live route in **WRDSB's Special Education Plan 2025-2026 (amended July 2025)**, and the site publishes current Quick Response drop-in hours and a live intake form.
- **Confidence:** **HIGH** — all six tests met.
- **Modality + provenance:** named in the body of the WRDSB Special Education Plan 2025-2026 PDF (the "Counselling Collabortaive Waterloo Region is a partnership between six non-profit community mental health agencies… counsellingwr.ca" passage), then loaded first-party.
- **Already carried?** `grep -i` for "Counselling Collaborative", "Interfaith Counselling", "Muslim Social", "Shalom Counselling", "Woolwich Counselling" against `data/local_resources.csv` and `data/programs.csv` → **0 hits each**. Woolwich Counselling Centre and Porchlight appear in sibling W1 findings; the *collaborative itself*, its centralized intake number, the autism stream, Muslim Social Services and Shalom Counselling are **new**.
- ⚠ **Internal inconsistency, recorded not averaged:** the home page says the collaborative is "a partnership between **six**" agencies and lists six; the autism page says "**All 5 agencies** received funds". The autism-grant cohort is evidently a subset. Do not tell a family the autism training covers all six.

### Muslim Social Services Waterloo Region
- **What it is:** A Kitchener-based non-profit counselling agency, one of the six Counselling Collaborative partners, providing culturally and religiously responsive mental health counselling.
- **Who runs it:** charity.
- **Which municipality/municipalities:** Kitchener (office); regional through the Collaborative.
- **Catchment:** through CCWR, "wherever you live in the region."
- **Disability hook:** ⚠ **PARTIAL — this is what keeps it off the FINDS bar on its own.** The disability relevance is inherited from the CCWR's stated scope ("Autism, ADHD, Neurodiveristy"; "Coping with health concerns and disabilities") and from WRDSB naming it as a school-partnered prevention provider. Its own site did not load (see below), so I have **not** read a disability-eligibility sentence in its own words.
- **Ages:** not established first-party.
- **Cost / value:** sliding scale via CCWR; "No one is turned away based on an inability to pay."
- **How to apply:** CCWR centralized intake 519-884-0000, or direct.
- **URLs:** `https://muslimsocialservices.ca/` — **DNS FAILURE (no resolution)**; `https://www.mssk-w.org/` — **DNS FAILURE**. The Collaborative publishes **msswr.org**, which I did not have budget to load; treat the org as verified through CCWR, not through its own site.
- **Contact:** 480 Charles St. E, Kitchener · 226-240-8996 (from counsellingwr.ca, LOADED-OK).
- **Currency evidence:** listed on the live CCWR page and named in the WRDSB Special Education Plan 2025-2026 as a school prevention partner.
- **Confidence:** **MEDIUM** — entity, catchment, contact and currency are all solid; test 4 (disability relevance *stated by the source*) is met only at the collaborative level, not by the agency itself.
- **Modality + provenance:** WRDSB Special Education Plan 2025-2026 → counsellingwr.ca partner list.
- **Already carried?** 0 hits in `data/`; 0 hits in sibling findings.

### Shalom Counselling Services (Waterloo)
- **What it is:** A Waterloo-based non-profit counselling centre, one of the six Counselling Collaborative partners.
- **Who runs it:** charity.
- **Which municipality/municipalities:** Waterloo (office at 9 Avondale Avenue South); regional through the Collaborative.
- **Catchment:** through CCWR — "wherever you live in the region."
- **Disability hook:** ⚠ same shape as Muslim Social Services — inherited from the CCWR scope, not yet read in Shalom's own eligibility prose. `https://shalomcounselling.org/` **LOADED-OK (HTTP 200, 75,412 bytes)** but I did not extract and read its service pages within budget, so I am **not** asserting a first-party disability statement.
- **Ages:** not established first-party.
- **Cost / value:** sliding scale via CCWR.
- **How to apply:** CCWR intake 519-884-0000 or direct 519-886-9690.
- **URLs:** `https://shalomcounselling.org/` — **LOADED-OK** (200, 75,412 bytes; status only — I confirmed it is a real site, not its eligibility text).
- **Contact:** 9 Avondale Avenue South, Waterloo · 519-886-9690 (from counsellingwr.ca).
- **Currency evidence:** live CCWR partner listing + WRDSB SEP 2025-2026.
- **Confidence:** **MEDIUM**, for the same reason.
- **Already carried?** 0 hits in `data/`; 0 hits in sibling findings.

### WRDSB Education and Community Partnership Programs (ECPP) / Care and Treatment Education Programs (CTEP) — the 2025-2026 partner roster
- **What it is:** Eight agency-run care-and-treatment settings across Waterloo Region where WRDSB supplies the teachers, for students who cannot attend a regular or special-education class. The list is the single best enumeration of the region's youth day-treatment and live-in treatment providers I found in this modality.
- **Who runs it:** each partner agency (charity), with the education component contracted to WRDSB and approved by the Ministry of Education.
- **Which municipality/municipalities:** Waterloo Region-wide; individual sites in Kitchener, Waterloo, Cambridge and Wilmot (St. Agatha).
- **Catchment:** verbatim — "ECPP and CTEP programs are carried out through **formal agreements between the Waterloo Region District School Board and local and provincial agencies**. Agreements are approved by the Ministry of Education and Training."
- **Disability hook:** verbatim — funded "for students who are **unable to attend regular or special education classes within a community school**"; one partner is specified as "Live-In Care and Treatment for the **Developmentally Challenged**", another as "Day Treatment for **Addictions and Mental Health** support", another as "**FASD** – Care and Treatment."
- **Ages:** school age; the individual partner programs publish their own bands (see WCDSB's YAP at 16–21 below).
- **Cost / value:** the education component is publicly funded; the care component is the agency's.
- **How to apply:** ⚠ **NOT a direct family route.** Access is via the treatment agency, not the board — WCDSB's parallel page states the rule plainly (quoted in the next block). This is **context plus a provider list**, not a single family-facing row.
- **The roster, verbatim from the plan (Appendix 9-D, "Care, Treatment, Custodial and Correctional (ECPP) Programs and Services 2025-2026"):**
  1. **Lutherwood** — Treatment (Day & Live-In) — 6 teachers *(org already in the pool; the ECPP school leg is new)*
  2. **Pine Grove – Pioneer Youth Services** — "Care and Treatment, Pioneer Youth Services, Group Homes" — 2 teachers *(NEW)*
  3. **Ray of Hope** — "Ray of Hope – Anchors" (connection to Probation Officer and YJ system, 1 teacher); "Ray of Hope – Secure Custody" (3 teachers); "Ray of Hope – Youth Support Services (Day Treatment)" — "Day Treatment for Addictions and Mental Health support" (2 teachers) *(org already in the pool; the three named ECPP streams are new)*
  4. **Camino for Pregnant and Parenting Youth** — "Young Parent Resource Centre - Day and Live-In Programs" — 2 teachers *(NEW)*
  5. **Adonai – Sunbeam Lodge** — "Live-In Care and Treatment for the Developmentally Challenged" — 1 teacher *(Sunbeam already in the pool; the "Adonai" program name and its school leg are new)*
  6. **7th Inning & Spark – Lang's Farm** — "Day Treatment Programs" — 2 teachers, 1 CYW *(Langs already in the pool; the two named day-treatment programs are new)*
  7. **Haddington (Hatts Off)** — "Care and Treatment, Hatts Off Group Homes" — 2 teachers *(NEW — but see LEADS, I am not proposing it as a row)*
  8. **Temenos – Camino** — "FASD – Care and Treatment" — 1 teacher *(NEW)*
- **URLs:** `https://www.wrdsb.ca/learning/programs/special-education/special-education-plan/` — **LOADED-OK** via `r.jina.ai` · the plan itself, `https://www.wrdsb.ca/wp-content/uploads/Draft-WRDSB-Special-Education-Plan-2025-2026.pdf` — **LOADED-OK, HTTP 200, 3,697,145 bytes, `application/pdf`**, 163 pages, extracted locally with `pypdf` to 359,110 characters and read.
- **Contact:** WRDSB switchboard 519-570-0003, 51 Ardelt Avenue, Kitchener, ON N2C 2R5 (published in the page footer). Special Education: Jodi Albrecht, Superintendent, jodi_albrecht@wrdsb.ca.
- **Currency evidence:** the appendix is titled "**2025-2026**" and the plan page labels the document "**WRDSB Special Education Plan 2025-2026 (amended July 2025)**".
- **Confidence:** **HIGH** for the roster as a provider enumeration; the individual agencies each need their own pass.
- **Modality + provenance:** board special-education plan, Appendix 9-D.
- **Already carried?** `grep -i` on `data/local_resources.csv` + `data/programs.csv` returned **0 hits** for Lutherwood, Pioneer Youth, Ray of Hope, Hatts Off, Langs, Temenos, Pine Grove and Adonai — none of these eight are in Layer 1 at all.

### WCDSB Section 23 Treatment Program Partnerships — a DIFFERENT roster, and the one that states the family route
- **What it is:** WCDSB "operates the educational component of four Section 23 treatment programs" — a separate, Catholic-board set from WRDSB's eight.
- **Who runs it:** WCDSB (education) + the named treatment agencies.
- **Which municipality/municipalities:** Kitchener and Wilmot (St. Agatha).
- **Catchment:** for the Carizon/Camino Encompass program, verbatim — "The program serves **40 primary and junior age students from Waterloo Region, Wellington County, Brant County, and Wentworth County**." *(→ a body based in Waterloo whose catchment reaches beyond it.)*
- **Disability hook:** verbatim — "Children experiencing **severe difficulties** receive therapeutic and educational treatment at our special on-site school"; CAIP provides "**emergency psychiatric assessment, stabilization and treatment** on a short-term basis for children and youth, under the age of nineteen"; YAP serves "youth aged **16 – 21**, who require an intensive, structured treatment program in a small classroom environment."
- **⭐ THE FAMILY-ACCESS RULE, verbatim — this is the answer to "can a family reach it?":** "Admission to the majority of residential facilities in Ontario is determined selectively on the basis of assessed need for special non-educational services. **Responsibility for seeking appropriate residential care facilities rests directly with the parents of each pupil.** School boards are, however, expected to assist parents in locating the appropriate care of treatment service… **Placement of a student in a treatment centre is at parental request or referral and is a decision made by the parent, student and the treatment centre.** Boards are then contracted to provide educational programs consistent with the treatment program…" — so the *treatment* side is parent-initiated and family-reachable; the *education* side is board-supplied and is not separately applied for.
- **The board's own signposts for where to seek treatment, verbatim:** "a child's mental health centre, (i.e., **Grand River Hospital Child and Adolescent Psychiatric and Mental Health Services**), children's psychiatric service, (i.e., **Child and Parent Resource Institute**), **Family and Children's Services** or other organizations offering appropriate service."
- **The four partnerships, verbatim:**
  1. **Carizon, Encompass Program** — St. Agatha (Township of Wilmot) — on-site therapeutic school, 40 primary/junior students, four-county catchment. ⚠ **Carizon no longer exists under that name — see the correction below.**
  2. **Grand River Hospital, CAIP** — Child and Adolescent Inpatient Program, Kitchener — "emergency psychiatric assessment, stabilization and treatment… for children and youth, **under the age of nineteen**." Admission "by the unit psychiatrist"; crisis route is "our Emergency Department/Crisis Clinic."
  3. **Grand River Hospital, YAP** — The Young Adult Program, Kitchener — "youth aged **16 – 21**"; "Grand River Hospital staff are responsible for student admission, determining the length of stay and managing the waitlists."
  4. **Hope Harbour Home** — Kitchener — `https://rayofhope.net/` — "a **16 bed open custody facility for Phase II Young Offenders** operated by Ray of Hope Inc. The residents are **males between the ages of 16 – 21** years of age. **The length of stay is determined by the courts.**" ⚠ **Court-determined — a family cannot access this. Context, not a row.**
- **URLs:** `https://www.wcdsb.ca/programs-and-services/special-education/section-23-treatment-program-partnerships/` — **LOADED-OK** to plain `curl --compressed` (HTTP 200, body read).
- **Contact:** WCDSB, 35 Weber St. W., Unit A, Kitchener ON N2G 4G2 · 519-578-3660 · info@wcdsb.ca. Erin Lemak is the named Principal of Student Services & **Education and Community Partnership Programs**.
- **Currency evidence:** the SEAC minutes index on the same site runs to **May 20, 2026** with a **June 15, 2026** agenda; ⚠ but *this* page is itself stale on one fact (Carizon).
- **Confidence:** **HIGH** for the partnership structure and the access rule; **MEDIUM** for the Encompass program's current operator name (see correction).
- **Already carried?** "Encompass", "St. Agatha", "Grand River Hospital", "Child and Parent Resource", "CPRI" → **0 hits** in `data/local_resources.csv` and `data/programs.csv`. Grand River Hospital appears in sibling findings only as an ADP/AAC authorizer, never as a child-and-adolescent psychiatric partner.

### Camino Wellbeing + Mental Health — the successor to Carizon, and five child/youth disability-relevant programs Layer 1 does not carry
- **What it is:** The merged children's-and-family mental health agency for Waterloo Region, formed from **Carizon Family and Community Services + KW Counselling Services + Monica Place**. It runs the region's FASD diagnostic clinic and FASD classroom, three tiers of children's mental health treatment, and the Section 23 Encompass school at St. Agatha.
- **Who runs it:** charity.
- **Which municipality/municipalities:** Kitchener (400 Queen Street South and 480 Charles St E), Wilmot (St. Agatha — Encompass).
- **Catchment:** "children and youth (up to age 17) in **Waterloo Region**" (FASD clinic); Encompass "serves 40 primary and junior age students from **Waterloo Region, Wellington County, Brant County, and Wentworth County**" (per WCDSB).
- **Disability hook (all verbatim from Camino's own pages):**
  - **Supports for FASD** — "Fetal Alcohol Spectrum Disorder (FASD) refers to the effects on the brain and body of individuals prenatally exposed to alcohol."
    - **FASD Diagnostic Clinic** — "**In collaboration with Plexus**, we offer complete assessments, recommendations, and assistance with referral to community programs for children and youth (**up to age 17**) in Waterloo Region."
    - **FASD Classroom** — "Our specialized FASD classroom provides the setting and support students need to learn and grow. Children and youth with FASD often struggle to succeed in the mainstream education system… **New high school students are accepted through referral, prior to the start of a new school year.**" *(This is the "Temenos – Camino FASD – Care and Treatment" line on WRDSB's ECPP roster — the two sources corroborate each other.)*
  - **Mental Health Treatment Services for Children, Youth, & Families (0-17)** — "We are here to partner with your family if your child (**ages 7-17**) is experiencing mental health, social, emotional, or behavioural concerns."
    - **Community Resource Program (CRP)** — "supports caregivers of children and youth **ages 4–17** by helping them build confidence and skills to respond to their child's mental health needs… Services are flexible and typically last **3–6 months**. Meetings can take place at home, at Camino, in the community, or virtually."
    - **Polaris** — "an **intensive** service for families with children **ages 5–12** who may be experiencing significant mental health challenges or complex needs… Support may include **referrals for specialized assessments, such as psychology, occupational therapy, or speech and language**… Families may work with the Polaris team for **12–18 months**."
    - **Zero2Six** — "support parents and caregivers of children **from birth to age 6** who may have concerns about their child's **social, emotional or behavioural development**."
- **Ages:** 0–6 (Zero2Six), 4–17 (CRP), 5–12 (Polaris), 7–17 (treatment services), up to 17 (FASD clinic), high school (FASD classroom), primary/junior (Encompass).
- **Cost / value:** counselling "offered on a **sliding scale**"; "We offer a variety of groups and workshops **at no cost** for children, youth, and caregivers."
- **How to apply:** verbatim, and it differs by age and program — "To get started, please contact **Front Door Mental Health**, the access point for child and youth mental health services in Waterloo Region." Polaris: "Referrals are made through **Front Door – Children's Mental Health Systems Advisor**." Zero2Six: "**Children ages 0–4:** Request a call with our **Wayfinding** team. **Children ages 5–6:** Contact Front Door Mental Health." FASD classroom: by referral before the school year.
- **URLs:** `https://www.caminowellbeing.ca/` — **LOADED-OK** (200; `caminowellbeing.ca` 301s to `www.`) · `/services/supports-for-fasd` — **LOADED-OK** (200, 11,907 bytes) · `/services/mental-health-treatment-services-for-children-youth-and-families-0-17` — **LOADED-OK** (200, 13,273 bytes).
- **Contact:** 400 Queen Street South, Kitchener · **519-743-6333** (from counsellingwr.ca) · info@caminowellbeing.ca · child/youth Quick Response drop-in at 480 Charles St, Kitchener.
- **Currency evidence:** the site's own live banner reads "**Registration is now open for Camino's Fall 2026 Groups!**", and it publishes `/news-blog/impact-report-2026` and `/news-blog/the-path-spring-2026-newsletter`.
- **Confidence:** **HIGH.**
- **Modality + provenance:** named on WRDSB's `/community/partner-seac/` SEAC roster as "Carizon Family and Community Services"; the dead domain led to the merger; then corroborated from both boards' ECPP/Section 23 rosters and Camino's own site.
- **Already carried?** "Carizon", "Camino", "Plexus", "Encompass", "Polaris", "Zero2Six" → **0 hits** in `data/local_resources.csv` and `data/programs.csv`. Camino is named in two sibling W1 findings but none of these five programs appears in any of them.

### Csc MonAvenir — Comité consultatif de l'éducation spécialisée (CCÉS, formerly CCED) roster
Read from `https://cscmonavenir.ca/comite-consultatif-de-leducation-en-specialisee/` — **LOADED-OK**, HTTP 200,
25,371 bytes, body read. (⚠ The brief's warning about `/nos-ecoles/` fired as described; I reached this page
via the board's **`wp-json/wp/v2/search`** endpoint, which works and costs no WebSearch budget.)

Mandate, verbatim: "Le Comité consultatif de l'éducation spécialisée (CCÉS), autrefois appelé Comité
consultatif pour l'enfance en difficulté (CCED), étudie et fait des recommandations au Conseil…
**Le CCÉS se réunit chaque 3e mercredi du mois.**"
Composition, verbatim: "En vertu du **Règlement 464/97**, le CCÉS est composé de **douze membres dont trois
conseillers ou conseillères scolaires et neuf représentantes et représentants d'associations ou de la
communauté**."

Named members:
- Dorothée Petit-Pas, présidente — conseillère scolaire
- **Arlette Kasongo-Chima, Vice-présidente — Santé à domicile Ontario** (Ontario Health atHome)
- Estelle Ah-Kiow — conseillère scolaire
- Melinda Chartrand — conseillère scolaire
- **Joanne Bovine — coordinatrice bilingue, Contact Niagara**
- **Manoushka Aimable, coordonnatrice — Programme La Passerelle 6-17, Centre francophone du Grand Toronto**

⚠ **VERIFIED ABSENCE, with grain:** MonAvenir's CCÉS names **no Waterloo-Region body at all** — its three
community seats are held by Niagara, Toronto and a province-wide home-care agency. GRAIN: the whole
committee roster as published on the board's own committee page. METHOD: full page body read, not a
status check. SOURCE: `cscmonavenir.ca/comite-consultatif-de-leducation-en-specialisee/`, loaded
2026-08-21. Franco-Catholic families in Waterloo Region therefore have **no local association
representing them at their own board** — that is a real gap worth stating, not a hole in my sweep.
The board's own vacancy notice confirms seats are open: "Des postes sont à combler au sein du CCÉS pour
le mandat se terminant en **novembre 2030**" (apply to Chantal Perron, agente aux relations corporatives
et aux affaires du Conseil; fax 416-397-6576).

**Currency evidence:** the same page lists CCÉS presentations through "**Retour sur l'année 2025-2026**",
including "Présentation – Les différentes transitions (**mars 2026**)" and "Présentation – Initiatives en
santé mentale (**mai 2026**)".

**⭐ Lead surfaced from the minutes index:** "Présentation – **le programme Project SEARCH** présentée à la
réunion du CCÉS du 21 février 2024" — Project SEARCH is a real school-to-work internship model for
students with developmental disabilities; whether a Waterloo host site exists is unresolved (see LEADS).

### Conseil scolaire Viamonde — Éducation spécialisée
Read from `https://csviamonde.ca/services/enfance-en-difficulte` — **LOADED-OK**, HTTP 200, 15,095 bytes,
body read. ✅ **The brief's trap confirmed and avoided:** the live board is `csviamonde.ca`; I never
touched `viamonde.ca`. Viamonde runs **TYPO3, not WordPress** — `wp-json` 404s and is not evidence of
anything; its sitemap index is at `/sitemap.xml` → `/sitemap/pages/sitemap.xml` (434 URLs, enumerated).

Verbatim scope: "Nos services en enfance en difficulté soutiennent les élèves qui présentent des
**besoins particuliers en apprentissage, en comportement ou en communication**, conformément à la Loi sur
l'éducation de l'Ontario." Its committee is named "**Comité consultatif pour les élèves ayant des besoins
particuliers en éducation spécialisée**".

⚠ **Viamonde publishes NO member-association roster on this page** — only a "Guide des parents" and a
"**Plan annuel 2026-2027 du Conseil pour les élèves ayant des besoins particuliers en éducation
spécialisée**" (a currency signal: the plan is forward-dated to 2026-2027). Its committee calendar lives
at `/gouvernance/calendrier-du-comite-enfance-en-difficulte`. **I did not recover a Viamonde
member-association list** — recorded as unfinished, not as an absence.

### Waterloo Wellington Down Syndrome Society — FOUR named bursaries, read first-party (the org is in the pool; these programs are not)
- **What it is:** A member-based Down syndrome family association that runs four distinct cash bursaries, one of which pays for the **psychological assessment a young adult needs to qualify for Passport funding at 18** — a documented cost barrier Layer 1 carries no answer to anywhere.
- **Who runs it:** charity (Charitable Registration Number **89198-1441-RR0001**).
- **Which municipality/municipalities:** Waterloo (office); serves Waterloo Region and Wellington.
- **Catchment:** the society's name and 211's record ("Waterloo and area"); the WRDSB SEAC seat requires the representative to "live in Waterloo Region."
- **Disability hook:** every bursary is gated on Down syndrome by name — e.g. "**All children/youth with Down syndrome aged 4-21 can apply**"; "if their **teen with Down syndrome** is turning 16 or 17 this year."
- **The four bursaries, verbatim:**
  1. **⭐ Passport Funding Preparation Bursary Program** — "This program has been developed to help offset the **high cost of a psychological assessment that is a requirement for our young adults in order to qualify and receive the Province of Ontario's Passport Funding at age 18**. Members can apply for this bursary if their teen with Down syndrome is turning **16 or 17** this year. It is at the age of 16 that families are able to discuss with the DSO (Development Services Ontario) the required documents for submitting a completed Passport Funding application."
     Eligibility, verbatim: "Must be a **member of WWDSS in good standing for a minimum of one calendar year**"; "Have a teen who is **16 or 17 years of age this calendar year that still requires a psychological assessment** to complete their Passport Funding application with the DSO"; "Must be willing to **volunteer a minimum of 10 hours**…"
     ⚠ Three real gates a family will hit: a one-year membership requirement, an age window, and a volunteer commitment. **Amount is not published.**
  2. **Camp Bursary** — ages **4-21**. Verbatim: "to assist families with costs involved **over and above regular camp fees**… The registration fee for camps specifically designed for individuals with special needs tends to cost more due to added staff support." ⚠ **The exclusion matters more than the inclusion:** "**Registration fees for regular camps are not covered by bursary funding**"; what *is* covered is "**100% of the costs for support workers (over 18 years old) that you hire**", the extra charged for a camp-supplied inclusion worker, and fees for special-needs-designed camps. "Full-time, part-time and **virtual** camps qualify." Reimbursement model — "**WWDSS will reimburse the family only**", against invoices/receipts and proof of attendance; a privately hired support person "needs to be **18 years old or older**." Also carries a **10 hours volunteer** condition, "separate from/in addition to volunteer hours requirements for other bursary programs."
  3. **Adult Programming Bursary Program** — "financial assistance with costs associated with programming. **Program Registration Fees (i.e., Day Programs, Weekly Camps, Fitness Memberships)** are all covered." "Bursary Amounts are based on the information provided in the application form and **on total applications received**" (i.e. pro-rated, not a fixed grant). Questions to **Wendy Eichler, eichlerfamily@rogers.com**.
  4. **Therapy Bursaries** — from the SEAC minutes of **September 10, 2025**, verbatim: "Available for **speech, music, physical and occupational therapy**. To help offset costs of **private** therapy."
- **Ages:** 4–21 (camp); 16–17 at application (Passport prep); adult (adult programming).
- **Cost / value:** amounts not published for any of the four; all are reimbursement-based.
- **How to apply:** online application form or a printed/scanned paper form, by email, mail or fax. **Deadline November 1** each year, and the site states "Applications will open in the **fall** for the following year with a deadline of November 1st."
- **URLs:** `https://www.wwdss.ca/` — **LOADED-OK** (200, 9,402 bytes) · `/programs/passport-funding-preparation-bursary-program` — **LOADED-OK** (200, 6,881 bytes) · `/programs/camp-bursary` — **LOADED-OK** (200, 7,556 bytes) · `/programs/adult-programming-bursary-program` — **LOADED-OK** (200, 5,916 bytes). ⚠ The site runs **Concrete CMS, not WordPress** — `wp-json` returns a **404 HTML page of 22,793 bytes**, which is not evidence of anything; I enumerated by parsing hrefs off the home page instead.
- **Contact:** **508 Claridge Pl, Waterloo, ON N2T 2N4** · **(519) 896-4488** — ⚠ published caveat, verbatim: "**This is a voicemail only phone number.** Please leave a message and someone will get back to you as soon as possible." (from the site footer on all three program pages).
- **Currency evidence:** its representative **Roberta Thompson** files a dated association report at WRDSB SEAC every month through **February 11, 2026**; the site sells a "**2026 Calendar**"; the bursary pages carry a live "Registration Closes November 1 2025" banner and the text "Applications for **2026**".
- **Confidence:** **HIGH** for all four programs.
- **Modality + provenance:** named on both boards' SEAC rosters; the four bursaries surfaced from the **WRDSB SEAC minutes of September 10, 2025**, then read first-party on wwdss.ca.
- **Already carried?** `grep -i "Down Syndrome" data/local_resources.csv` → hits are **Halton** and **Simcoe** associations, not this one. Sibling finding `02_211index.md` names the society and repeats 211's one-line "therapy and camp bursaries / passport funding program" phrase, but **none of the four bursaries' eligibility, deadlines, exclusions, reimbursement rules or the Passport-assessment purpose appears anywhere in the pool**.
- ⚠ **ADDRESS CONFLICT, both sides:** 211 (via sibling `02_211index.md`, updated 2025-09-16) carries "**PO Box 22008 RPO Ira Needles, Waterloo ON N2T 0A2**"; WWDSS's own site footer, loaded 2026-08-21, publishes "**508 Claridge Pl, Waterloo, ON N2T 2N4**". Prefer the first-party address; the PO box may still be the mailing address for paper bursary applications.

---

## EDITS TO CARRIED ROWS

### EDIT 1 — `loc_epilepsy_sco` (Epilepsy South Central Ontario): Waterloo is in its own published catchment and is missing from `serves_municipalities`; and its K-W phone number is unrecorded
- **Their side (first-party, loaded 2026-08-21):** `https://epilepsysco.org/about/areas-served/` — **LOADED-OK**, body read — "At Epilepsy South Central Ontario, we proudly serve around 40,000 individuals living with epilepsy across a wide and diverse region, including: Halton | Peel | Hamilton | Brantford | Haldimand-Norfolk | **Kitchener-Waterloo** | Guelph | **Cambridge** | and neighboring communities." The same sentence repeats in the site-wide footer.
- **Our side:** `data/local_resources.csv`, `loc_epilepsy_sco`, `serves_municipalities` = "**Hamilton**"; `service_system_region` = "South Central Ontario (regional catchment, no Hamilton site)". Our own `notes` field already carries the identical catchment quote and adds, verbatim: "serves_municipalities is Hamilton for this pass; **extend when Halton and Peel disposition their own cells**." This is that moment for Waterloo.
- **A SECOND, INDEPENDENT LEG:** **WRDSB's current SEAC roster lists "Epilepsy South Central Ontario (Kitchener-Waterloo)" as a member association**, and its representative **Shannon Taylor** filed a dated association report in the WRDSB SEAC minutes of **September 10, 2025** and moved the adjournment on **January 7, 2026** and **February 11, 2026**. A local SEAC seat is stronger evidence of local presence than a catchment list alone.
- **⭐ NEW CONTACT WE DO NOT CARRY — the actual Waterloo-reachable number.** Our row lists three regional lines (Halton 289-627-1855, Hamilton 289-639-8393, Brantford 226-227-2193) and says only that there is "a K-W/Guelph line as well" — it never records the number. It is, verbatim from `https://epilepsysco.org/about/contact-us/` (**LOADED-OK**, 200, 14,745 bytes, note the `/contact/` path **301s to `/about/contact-us/`**): "📞 Phone: 905‑450‑1900 (Main) | **519‑745‑2112 (K-W / Guelph)**". Route a Waterloo family to **519-745-2112**, never to Mississauga and never to the Hamilton line.
- **⚠ A SECOND CORRECTION — the contact page now REFUSES phone and email for the things a family actually wants.** Verbatim: "Emails or calls about the following **will NOT be responded to**: Client support services (e.g., counselling, seizure response plans, or **intake requests**); Epilepsy education session bookings; **Sunny Days Camp registration**…; Family & Youth Conference registration…" and "Phone calls asking for client intake or program info **will be redirected to the proper online form**." So the phone is *not* the intake route — the intake form on `https://epilepsysco.org/programs-services` is. Our row implies phone routing; that is now wrong for intake.
- **Suggested edit:** add **Kitchener, Waterloo, Cambridge** to `serves_municipalities` (the source names "Kitchener-Waterloo" and "Cambridge" explicitly; it does **not** name North Dumfries, Wellesley, Wilmot or Woolwich, so do **not** infer them — "and neighboring communities" is not a municipality list). Add the **519-745-2112** K-W/Guelph line. Add the intake-by-form-not-phone rule.
- **Currency:** the site's WordPress REST `/wp-json/wp/v2/pages` returns `modified` timestamps to **2026-05-26** (the EPI Buddy page) — first-party and dated. ⚠ The footer still reads "© 2022"; per our own carried note, **a copyright-year footer is not a currency signal in either direction**.

### EDIT 2 (a CORRECTION TO BOTH BOARDS, not to our data) — "Carizon" no longer exists; it is **Camino Wellbeing + Mental Health**
- **Their side (stale):** WRDSB `/community/partner-seac/` lists "**Carizon Family and Community Services** — carizon.ca"; WCDSB's Section 23 page lists "**Carizon, Encompass Program**" and "**Carizon, St. Agatha**".
- **The evidence it is stale:** `carizon.ca` and `www.carizon.ca` have **no DNS record at all** — `dig +short carizon.ca A` and `... NS` both return **empty**. That is a retired domain, not a bot block and not a 404.
- **Their own successor side:** WRDSB's *Special Education Plan 2025-2026* names "**Camino Well-Being**" in the Counselling Collaborative list and "**Camino for Pregnant and Parenting Youth**" and "**Temenos – Camino FASD**" on the ECPP roster; WRDSB's mental-health community-resources page links "**Camino Wellbeing + Mental Health**"; and `caminowellbeing.ca` is live. Carizon merged with **KW Counselling Services** and **Monica Place** to form Camino.
- **Why it matters to us:** any row built from either board's SEAC or Section 23 page would carry a dead org name and a dead domain. Build on **Camino**.

### EDIT 3 (a DEFECT on a board page, worth recording) — WRDSB links CMHA Waterloo Wellington to the John Howard Society's website
- **Their side, verbatim from `https://www.wrdsb.ca/our-schools/health-and-wellness/mental-health-well-being/community-resources/` (LOADED-OK via `r.jina.ai`):** "**[CMHA Waterloo Wellington](https://johnhoward.on.ca/waterloo/)** – In Waterloo Region CMHA offers their HERE 24/7 Crisis Line, IMPACT team and Services for Eating Disorders. **Phone**: 1-844-437-3247" — and two entries lower, "**[John Howard Society of Waterloo-Wellington](https://johnhoward.on.ca/waterloo/)**", the *same* URL.
- These are two different organisations. The **phone number (1-844-437-3247 = HERE 24/7) is right**; the **link is wrong**. Do not follow the board's link to build a CMHA WW row.

### EDIT 4 — `loc_autism_ontario`: Waterloo Region is **Central West**, `serves_municipalities` is empty, and our carried "/chapters/ is retired and 404s" warning is WRONG for this region
- **Modality that raised it:** Autism Ontario holds a seat on **both** Waterloo boards' SEACs — WRDSB lists "**Autism Ontario – Waterloo Region**" as a member association, and WCDSB seats **Monica Wenzlaff** for Autism Ontario. Its representative (Ami/Amy McIntosh) files dated association reports in the WRDSB SEAC minutes of **December 10, 2025** and **February 11, 2026**.
- **Their side, first-party, using the same region–city naming convention our Hamilton note relied on:** Autism Ontario's own site search publishes an event titled "**Central West - Kitchener - THEMUSEUM Visit in Kitchener for Families**", Event Start Date "**Monday, August 24, 2026 - 10:00 AM**" (from `https://www.autismontario.com/search?search_api_fulltext=Kitchener` — **LOADED-OK**, HTTP 200, 20,549 bytes, body read). That is Autism Ontario stating, in its own naming, that **Kitchener sits in the Central West Region** — and a future-dated Kitchener event is the currency leg.
- **Our side:** `loc_autism_ontario.serves_municipalities` is **empty**, and `service_system_region` discusses only the Hamilton region ambiguity. Nothing routes a Waterloo family anywhere.
- **⚠ A CORRECTION TO OUR OWN CARRIED WARNING, both sides.** Our row's notes say, verbatim: "**⚠ NEVER STORE /chapters/hamilton — the /chapters/ scheme is RETIRED and 404s; so do /regions/... paths.**" Measured today: `https://www.autismontario.com/chapters/central-west-region` returns **HTTP 200 with a 13,551-byte real body** (region banner, volunteer call-to-action and a live event feed carrying "Central West - Campbellville", Aug 22 2026) — while **`/region/central-west-region` and `/region/central-west` and `/regions` all return 404 with a 54,993-byte "Page not found" body**. So on this site the `/chapters/` scheme is the LIVE one and the `/region/` scheme is the dead one — the exact opposite of what we carry. (The 404s are genuine: 54,993 bytes of "The requested page could not be found.", verified by body, not status.) The Hamilton-specific claim may still hold for `/chapters/hamilton`; the **generalisation to the whole scheme does not**.
- **Suggested edit:** add **Kitchener, Waterloo, Cambridge, North Dumfries, Wellesley, Wilmot, Woolwich** only if a region-boundary statement is found — I have first-party evidence for **Kitchener** specifically and for the region label "Central West"; do not over-extend. Store `https://www.autismontario.com/chapters/central-west-region` as the Waterloo regional page, and correct the `/chapters/`-is-retired note.

---

## LEADS (short of the six-test bar)

### Pioneer Youth Services / Pine Grove Section School — a WRDSB ECPP partner, but PRIVATELY OWNED and not family-reachable
Named on WRDSB's ECPP roster (2025-2026) as "Pine Grove - Pioneer Youth Services Care and Treatment, Pioneer Youth Services, Group Homes — 2 teachers". Search (1 WebSearch, "Ontario" appended) describes it as "a **privately owned and operated** residential treatment centre" (est. 1980) whose homes are "in the neighbourhoods of Kitchener – Waterloo", operating **Pine Grove Section School** in partnership with WRDSB, with five classrooms of modified curriculum. **`https://pioneeryouthservices.ca/` failed DNS resolution to `curl` (no A record returned)**; search results show an `http://` variant, which I did not follow. **WHY IT IS A LEAD, NOT A FIND:** it is a private company (the brief excludes private businesses), placement is by referral from a placing agency rather than by a family, and I could not load its own site to read eligibility prose. Recorded so the orchestrator knows the ECPP roster entry has been dispositioned, not skipped.

### Haddington / Hatts Off — a WRDSB ECPP partner, an out-of-scope access route, and a live safeguarding flag
Named on WRDSB's ECPP roster as "Haddington (Hatts Off) Care and Treatment, Hatts Off Group Homes — 2 teachers". The domain in the roster's own naming (`hattsoff.ca`) **fails DNS**; the live site is `hattsoff.com`, which I did not load. Search surfaced a **Global News investigation (December 2022)** reporting that one Hatts Off group home in Kitchener filed 397 missing-youth reports — the most in Ontario on a per-bed basis. **I am deliberately NOT proposing this as a row:** access is via child-welfare placement, not by a family; and even as context, the safeguarding record means it should not be surfaced to a caregiver as a resource. Recorded because a later sweep will hit the same ECPP roster line and should not have to re-derive this.

### Learning Disabilities Association of Wellington County (LDAWC)
Holds a WRDSB SEAC seat (rep **Christine MacDonald**, dated reports in the minutes of **October 8, 2025** and **November 12, 2025**), and runs **Reading Rocks!**, an **11th Annual Family Conference** (Nov 15, 2025, Bishop MacDonell Catholic High School, Guelph — theme "Mental Health and Learning Disabilities") and financial-literacy workshops for ages 8-11 and 11-14. `https://ldawc.ca/` — **LOADED-OK** (HTTP 200, 48,777 bytes, body read). **Disability hook is explicit:** "We assist children, youth and adults with **Learning Disabilities and/or ADHD** as well as their families." **WHY IT IS A LEAD:** its own catchment statement is **Wellington County, not Waterloo** — verbatim, "Positioning ourselves as a leader and advocate for all individuals with Learning Disabilities and/or ADHD as well as their families **across Wellington County**." It holds a Waterloo SEAC seat (and WRDSB requires members to live in Waterloo Region), and its conference is in Guelph. A Waterloo family can plainly attend, but I found **no published statement that LDAWC serves Waterloo Region**, so test 3 fails. ⚠ Note for the orchestrator: **there is no Learning Disabilities Association for Waterloo Region on either board's roster** — LDAWC fills that seat. That may itself be a real coverage gap.

### Project SEARCH — presented to Csc MonAvenir's CCÉS, 21 February 2024
The MonAvenir CCÉS document index names "Présentation – **le programme Project SEARCH**". Project SEARCH is a school-to-work internship model for students with developmental disabilities, typically hosted by a hospital or large employer. **Unresolved:** whether a Waterloo Region host site exists. Not pursued — I was out of the budget I wanted to reserve for verification.

### "Access Waterloo Region" — a DEAD disability resource directory, recorded so nobody re-chases it
WCDSB's `/programs-and-services/special-education/community-resource-link/` page still promotes it, verbatim: "The **Access Waterloo Region** website is the first step in creating a unique resource specific to this area for those living, working or supporting someone with a **disability**… **Access Waterloo Region Resource Book 2013**." **VERIFIED DEAD:** `accesswaterlooregion.ca` and `www.accesswaterlooregion.com` both **fail DNS resolution** (no A record). The only artifact is a 2013 booklet. This is a stale link on a live board page, not a live resource.

### Family and Children's Services of Waterloo Region
Sits on **both** boards' SEACs (WCDSB co-chair **Cindy Benedetti**; WRDSB non-association member), 519-576-0540, facswaterloo.org. **OUT OF SCOPE as a disability row:** it is the region's Children's Aid Society — WRDSB's own description is "acting to protect children who are exposed to or at risk of the harms defined in Section 37(2) [of] the Act." No disability hook is stated. Recorded because it is the single most-cited body on the two rosters and a later sweep will keep hitting it.

### Organisations on the boards' community lists that I checked and ruled OUT (no disability hook stated)
From WRDSB's mental-health community-resources page: OK2BME (2SLGBTQIA+), Kind Minds Family Wellness (Afrocentric counselling), Rhythm & Blues Cambridge, Sexual Assault Support Centre, Adventure4Change, House of Friendship, oneROOF, Argus, Safe Haven (Starling), Cambridge Food Bank, Food Bank of Waterloo Region, SHORE Centre, Big Brothers Big Sisters of Waterloo Region, YWCA Cambridge, John Howard Society of Waterloo-Wellington, Community Healthcaring Kitchener-Waterloo, Wilmot Family Resource Centre. Each is a real, live local body; **none states a disability eligibility or a disability-specific service on the page the board links to.** Per the brief's rule (generic low-income / generic community services with no disability hook are routing knowledge, not rows), they are excluded — but the list is recorded so the orchestrator can see the sweep was complete rather than partial.

### Provincial associations on the rosters with no local Waterloo delivery arm found
Association for Bright Children of Ontario (gifted, not disability), Easter Seals Ontario, FASD ONE, Ontario Federation for Cerebral Palsy, Ontario Parents of Visually Impaired Children, VIEWS, VOICE for Hearing Impaired Children, Tourette Syndrome Foundation of Canada, International Dyslexia Association Ontario (416-716-9296, Toronto), Centre for ADHD Awareness (416-637-8584, Toronto). These are **provincial/national bodies filling a local SEAC seat**, which is exactly what the brief predicted; the individual seat-holders are Waterloo residents but the organisations publish no Waterloo office. ⚠ Two are worth a later look because their SEAC reports describe **money**: **Easter Seals Ontario** — its rep reported (Nov 12, 2025) "**Equipment funding is currently on hold and will start again in the new year**", then (Dec 10, 2025) "**Secured additional funding and have resumed approving equipment requests in the order they were received**", plus "Summer camp registration opening **Jan 21, 2026**", "**Family Camp… now open to individuals up to age 42**" (Jan 7, 2026), "technology and tutoring funding grant applications, Deadline: **Sept 12, 2025**", "Ontario post-secondary scholarship applications are open until **April 17, 2026**". That is a dated, first-party record of a provincial equipment fund going on hold and coming back — real operational knowledge, and it belongs to whichever pass models Easter Seals.

### Waterloo Region Family Network — the org is in the pool; its SEAC-minuted programme calendar is not
WRFN's rep **Carmen Sutherland** files the fullest association report at WRDSB SEAC. From the minutes, verbatim and dated: the "**School Navigation Workshop Series**" (Understanding your Child's IEP, Sept 23 2025, "partnered with both School Boards"; Making your IEP Work, Oct 15 2025; Transitions Workshop, Jan 15 2026 at KidsAbility, 500 Hallmark Dr. Waterloo; **Modified Days and Safety Plans**, Mar 11 2026 at The Family Centre, 65 Hanson Ave. Kitchener) — "**A free series of workshops**… register at **info@wrfn.info**"; "**The Transition from Youth with Disabilities to Adulthood: Planning from a Parent Perspective**", Feb 28 2026, KPL 85 Queen St. S. Kitchener; "**Choices and Connections: A Session for Adult Siblings of Loved Ones with Disabilities**", Feb 28 2026; "**Kaleidoscope Kids**… a free pre-registered program for children **under 8 years of age** and their parent or caring adult", monthly at the Oak Creek EarlyON Centre, register at KEyON.ca; "**Social & Recreation Information Fair for Teens and Adults**", Nov 24 2025, Forbes Hall at RIM Park; "**A New Chapter: Caregivers Connecting**", Oct 25 2025; a WRFN Camp Day with YMCA Three Rivers at Camp Ki-Wa-Y (Sept 28 2025, "over 80 people attended"). ⚠ Funding note, verbatim: "WRFN Annual Appeal… **Goal is to raise $50,000.00 so we can continue to offer Family Resource Coach support free of charge to families**" — i.e. the free Family Resource Coach service we carry is donation-dependent. **A LEAD, not a find,** because these are dated events rather than standing programmes; but the *School Navigation Workshop Series* and *Kaleidoscope Kids* recur and look like standing offerings worth a first-party pass on wrfn.info.

