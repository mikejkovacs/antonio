# 08_axes — SUB-AGENT A (identity axes) — Niagara, Ontario

**Model: claude-opus-5** (named explicitly on spawn).
Started 2026-08-21. Axes: (1) Indigenous · (2) Francophone · (3) EarlyON specialized developmental
streams · (4) SEAC rosters incl. French boards + NCC School Authority · (5) Condition associations ·
(6) Institutions as provider surfaces.

STATUS: IN PROGRESS — this file is written early and re-saved as work proceeds.

## CANDIDATES
(to be appended)

## HUNT RECORD
(to be appended)

---
# AXIS 1 — INDIGENOUS-SPECIFIC SERVICES

## A1.1 Niagara Regional Native Centre (NRNC) — THE FULL PROGRAMME LIST, 30 programmes, enumerated

**Method:** `nrnc.ca/robots.txt` (200, `Disallow:` — nothing blocked) → `nrnc.ca/sitemap.xml`
(SmartCrawl sitemap index, 200) → **`nrnc.ca/programs-sitemap1.xml` (200, 4,608 b) — a custom
post type `programs` with THIRTY entries.** ⚠ **TRAP MEASURED HERE: every individual
`/programs/<slug>/` page returns HTTP 200 carrying `"WordPress › Error — There has been a
critical error on this website."` (2,704 b).** A fetch-only agent probing the sitemap's leaf URLs
would record 30 dead programmes. **The programme prose lives instead on `nrnc.ca/program-guide/`
(200, 136,590 b), which renders all 30 in full.** The CPT is also NOT exposed to the REST API
(`/wp-json/wp/v2/types` returns only posts/pages/media/`ajde_events`) — so wp-json is not the
route here either.

- **Who runs it:** Niagara Regional Native Centre — charity, **Charitable Reg. 107773681 RR 0001**
  (published in the site footer; independent-existence test satisfied).
- **Main Centre: 382 Airport Road, Niagara-on-the-Lake, ON L0S 1J0 · 905-688-6484 · fax 905-688-4033**
  (from `/program-guide/`). ⚠ **This CORRECTS a widely-repeated address:** the Centre is at 382
  Airport Rd **NOT** in St. Catharines; a **Literacy & Basic Skills** office IS in St. Catharines
  ("Located in our St. Catharines office"), and **Soaring Eagles schools are at 3024 & 3054 Orchard
  Hill, Fonthill (PELHAM)** — elementary 905-892-3758, secondary 905-892-9111. **Three
  municipalities, not one: NOTL + St. Catharines + Pelham.**
- **Catchment (own words):** *"we strive to serve all Indigenous Peoples of Turtle Island including
  First Nations, Inuit, and Metis."* Urban/off-reserve. Serving the Niagara region.
- **Already carried?** `grep -i 'Native Centre\|nrnc' data/local_resources.csv data/programs.csv` → see hunt record. Prior
  Niagara findings carry the BODY (`06_snowball_subB_health.md`: "Abbey House" + an event directory)
  — **no finder file carries the programme list. All of the below is NEW.**

### The disability-hooked programmes (quoted eligibility, not inferred)

**(a) Life Long Care Program (LLCP)** — ⭐ **the single most in-scope NRNC programme and it is in
no finder file.**
> *"Our focus is on providing support for all Indigenous participants **regardless of age, people
> with disabilities, chronically ill, elderly**, or those who require an acute, chronic continuum
> of care… The LLC program promotes an integrated response to community participation,
> **independent living**, and improved quality of life, as well as ensuring quality of care and
> **appropriate support systems for caregivers**."*
- **Ages:** explicitly "regardless of age" — 0–65 in scope.
- **Disability hook:** stated verbatim ("people with disabilities"), plus an explicit **caregiver**
  support clause — rare, and directly this project's user.
- **Cost:** not published. **How to apply:** 905-688-6484 (Main Centre).
- **URL:** `https://nrnc.ca/program-guide/` LOADED-OK (200, 136,590 b) ·
  `https://nrnc.ca/programs/life-long-care-llcp/` **200-but-WordPress-fatal-error** (record as
  broken, not as absent).
- **Confidence: HIGH** on existence + disability hook (first-party, quoted); **MEDIUM on currency**
  — the guide page carries no date and the footer says "© Copyright 2022". Currency corroborated
  separately by the live `programs-sitemap1.xml` and by the Region's 2026 EarlyON page listing
  NRNC's EarlyON.

**(b) Akwe:go — Ages 7–12 (Urban Aboriginal Children's Program)**
> *"The program supports individualized goals to enhance the child's area of need; supporting
> social skills, educational intervention, **individuals with disabilities**, violence prevention,
> children in care or at risk of being in the care of children's aid society, 2SLGBTQ+ supports…"*
- **Disability hook: quoted, explicit.** Includes a **Student Nutrition Program** component.
- **Ages 7–12.** Cost not published. Route: 905-688-6484. **Confidence: HIGH.**

**(c) Ganigohi:yo "The Good Mind" — Ages 7–17** (Cayuga, "a good mind")
> *"voluntary holistic healing, **therapeutic counselling, early intervention, crisis
> intervention**, and supportive services, family support, **plans of care**, referrals, advocacy,
> and **one-to-one mental health support**."*
- Child/youth mental health with a **plan of care** — a real clinical service, not awareness.
  **Ages 7–17. Confidence: HIGH.**

**(d) Indigenous Child & Youth Mental Health (ICYMH) — Ages 7–15**
> *"culture-based programs and services to children and youth struggling with **mental health and
> addictions** challenges… anger management, grief support, bullying, parenting and peer support,
> advocacy, Indigenous dispute resolution…"*
- ⚠ **This is a SECOND, separately-listed child mental-health programme alongside Ganigohi:yo** with
  a different age band. Do not merge them. **Confidence: HIGH.**

**(e) Mijua'ji'j Indigenous Healthy Babies, Healthy Children — Ages 0–6** ⭐
> *"combines traditional and mainstream programs and services such as: **home visits, crisis
> intervention, parenting strategies, and community referrals**, to best support the **healthy
> child development** of Indigenous families."*
- ⚠⚠ **THIS IS THE INDIGENOUS STREAM OF THE PROVINCIAL HEALTHY BABIES HEALTHY CHILDREN PROGRAM
  — and "Healthy Babies" has ZERO hits across all 20 prior Niagara finder files.** It is also an
  **Axis-3 find** (specialized developmental stream, 0–6, home visiting, developmental screening
  route). **Confidence: HIGH.**

**(f) Odrohyageweh "Clear Skies" EarlyON — Ages 0–6** — the Indigenous EarlyON.
`03_cmsm_sub2_children_ltc.md` records it as **"temporarily closed"** from the Region's table;
NRNC's own guide lists it as running with *"Drop-in welcome."* **Both sides quoted — unresolved
conflict, flag for the verifier; the Region's page is the more recently dated artifact.**

**(g) Indigenous Child & Family Advocacy — the UNITY TEAM** ⭐ **a four-agency partnership no
finder file names**
> *"The Unity Team is a unique partnership between **FACS Niagara, Niagara Chapter Native Women,
> Fort Erie Friendship Centre and Niagara Regional Native Centre** designed to embed Indigenous
> voices within the child welfare response… Redirect child welfare referrals to local
> Indigenous-based community service providers by implementing the joint FACS Niagara Indigenous
> wrap-around services at the first point of contact…"*
- ⭐ **This names NIAGARA CHAPTER NATIVE WOMEN as an operating Niagara agency** — the fourth
  Indigenous body, and it appears in **no** finder file. See A1.3.
- **Confidence: HIGH** for the partnership; the child-welfare route is a routing fact families need.

**(h) Abbey House Transitional Home (NOTL)** — already in `06_snowball_subB_health.md`.
**EDIT, not new:** the prior file says "transitional residence for Indigenous women in crisis."
NRNC's own guide adds the **duration and the gate**: *"women **with or without children** who are
homeless, at risk of homelessness, or facing other trauma & crisis situations can stay for **up to
one year, pending review**. Abbey House opened in **March 2007**."* Both sides quoted.

**(i) Health Outreach** — *"advocacy and support to ensure that the health needs of our community
are met… available on a one-on-one basis or in a group setting."* **(j) Indigenous Healing &
Wellness** — *"healing circles, land-based learning, and ceremony,"* focused on *"improving
Indigenous health and reduction of family violence."* **(k) Indigenous Healthy Living / Healthy
Living Kids (6–16)** — sport, fitness and recreation participation; **this is an ADAPTED-RECREATION
adjacency for Indigenous children.** All three: **Confidence HIGH on existence, MEDIUM on the
disability hook** (population-keyed, not disability-keyed).

**(l) Soaring Eagles Alternative Secondary AND Elementary School** — ⭐ a **sixth schooling option
in Niagara** that no finder file carries.
> *"In partnership with the **Niagara Catholic District School Board**, Niagara Regional Native
> Centre launched the Soaring Eagles Alternative Secondary and Elementary School located at the
> **St. John's Conservation site in Fonthill, Ontario. Transportation is provided.**"*
- Addresses **3024 & 3054 Orchard Hill, Fonthill, ON L0S 1E6** · elementary **905-892-3758** ·
  secondary **905-892-9111**. Grades 9–12 per the programme slug (ages 14–21).
- **Disability hook: alternative education for at-risk students + transportation provided.**
  MEDIUM as a disability row, **HIGH as a routing fact** and as a **PELHAM** entry (Pelham has very
  little). **Confidence: HIGH on existence.**

**(m) CASON is listed as an NRNC programme** — *"Community Addiction Services of Niagara (CASON)…
visit www.cason.ca"*. ⚠ Read carefully: this is NRNC **hosting/pointing at** CASON under its
justice heading, not NRNC operating CASON. **A referral notice, not a service claim** — the exact
distinction the axis brief warns about, caught in a non-French form.

**Out of scope, recorded so nobody re-walks them:** Apatisiwin employment & training · Literacy &
Basic Skills 18+ (St. Catharines office) · Corrections Literacy Initiative · Urban Indigenous
Homeward Bound (4-yr education-to-employment for Indigenous mothers) · Indigenous Language
Revitalization · Traditional Foods & Harvesting · Cultural Resource Coordinator · Kizhaay
Anishinaabe Niin · the five justice programmes (ICJP, Criminal Court Worker, Justice Outreach
Worker, Indigenous-Specific IPV Prevention — *"designated… in May 2021"*, Indigenous Victim Support
Advocate). ⚠ **The justice cluster is an AXIS ("justice involvement") in its own right and NRNC
runs five programmes in it** — flagged for whichever agent holds that axis.

## A1.2 Fort Erie Native Friendship Centre (FENFC) — THE FULL PROGRAMME LIST, 23 programmes, enumerated

**Method:** `fenfc.org/robots.txt` (200) named `https://www.fenfc.org/sitemap.xml` → a **WIX**
sitemap index with **TWO** children: `pages-sitemap.xml` (**`lastmod 2026-08-05`** — 45 pages) and
⭐ **`dynamic-program-content_p_458c91b5…_0_5000-sitemap.xml` (`lastmod 2025-08-28`)** — a Wix
*dynamic collection* sitemap holding **18 `/program-content/<slug>` pages that are not in the page
sitemap at all.** ⚠ **Generalises: on a Wix site the programme layer can live in a SECOND sitemap
whose filename is a GUID; `sitemap.xml` alone under-enumerates.** The `/programs` hub page
(200, 760,146 b) lists **23** programmes. **Note the bare-host `fenfc.org/sitemap.xml` 301s with a
zero-byte body — the `www.` host is required.**

- **Who runs it:** Fort Erie Native Friendship Centre — charity, an **OFIFC** member centre
  (its Mental Health & Wellness and Akwe:go programme texts both cite OFIFC policy).
- ⭐ **TWO ADDRESSES, and every prior finder file has only one.** From `/contact-us` (200, 837,799 b):
  - **796 Buffalo Road, Fort Erie** — main centre · **905-871-8931** · reception@fenfc.org
  - **748 Buffalo Road, Fort Erie** — ⭐ **a SECOND site** housing **three** children's services:
    **Aboriginal Head Start** (905-994-1761, AHSprogramcoord@fenfc.org, parentcoordahs@fenfc.org),
    **Tshikeksa' EarlyON** (**289-476-1315**, childandfamilyresource@fenfc.org), and **Wakanioten
    Under the Rainbow Childcare Services** (**905-871-2275**, undertherainbow@fenfc.org).
  `03_cmsm_sub2_children_ltc.md` carries only the EarlyON email. **The 748 address, the three
  distinct phone numbers and the childcare centre are all NEW.**
- **A published staff-extension directory** (from the same page) — a real caregiver affordance:
  Internal System Navigator ext. 231 · **Indigenous Mental Health Advocate (Mino Bimaadiziwin)
  ext. 277 (mno@fenfc.org)** · Indigenous Court Worker ext. 247 · Health Outreach ext. 276 ·
  **Healthy Living – Thrive Together ext. 223** · Healing and Wellness ext. 230 · Indigenous Mental
  Health & Wellness Coordinator ext. 225 · Akwe:go ext. 245 · Wasa-Nabin ext. 275 · **Youth
  Navigator ext. 300** · Life Long Care ext. 230 · Katkwenyes Literacy ext. 268/269 ·
  Apatisiwin ext. 222 / Youth Apatisiwin ext. 270 · Educational Liaison ext. 228.
- **Already carried?** `grep -i 'fenfc\|Friendship'` → `data/local_resources.csv` 2 hits and
  `data/programs.csv` 5, **all `loc_hric` (Hamilton Regional Indian Centre) and unrelated
  friendship-matching rows. FENFC itself: 0 / 0. NEW.**

### The disability-hooked programmes (quoted)

**(a) Life Long Care Program (LLCP)** — ⭐ the direct counterpart of NRNC's, and **a second,
independent LLCP in the region.**
> *"available to **all aged** community members who are interested in improving their quality of
> health and **promote independent living**. Our aim is to **prevent isolation** and encourage
> socialization. **We advocate in navigating the health system.**… Our services can be offered
> safely **in person or through a virtual visit**."*
- ⚠ **Read for the difference:** FENFC's LLCP text does **not** name disability, where NRNC's does.
  It is keyed to health + independent living + system navigation. **In scope, but the hook is
  weaker than NRNC's** — say so rather than borrowing NRNC's wording. Ext. 230 / llc4@fenfc.org.
  Also ext. 227 (llc1@) and ext. 231 (llc2@, "Internal System Navigator") — **three LLC staff**.
- **Confidence: HIGH** existence; **MEDIUM** on the disability hook.

**(b) Indigenous Mental Health and Wellness Program (IMHWP)**
> *"developed by the **OFIFC** as part of the **Open Minds, Healthy Minds Strategy**… wholistic and
> culture-based supports to be responsive to the needs of **mental health and addictions** for
> urban Indigenous individuals and families, with a focus on **trauma-informed** and
> strengths-based approaches. IMHWP workers deliver individual and group services including **peer
> counselling, sharing circles** and other traditional and **land-based** activities."*
- *"we have **MULTIPLE** Mental Health & Wellness Program Coordinators"* — corroborated by the
  extension list (ext. 225, ext. 277, ext. 230, ext. 300 = four distinct MH roles).
  **Confidence: HIGH.**

**(c) Aboriginal Healthy Babies and Healthy Children (AHBHC)** ⭐ **the second Indigenous HBHC
stream in Niagara, and again — "Healthy Babies" is 0 hits across every prior Niagara finder file.**
> *"the AHBHC support worker is to be an **Auntie** to support, guide and nurture spirits of
> Indigenous families and their children (**prenatal to age six**)… so that their children can
> reach their full potential and **meet healthy child developmental stages**. **Home visiting is
> one of the main components**… **Service coordination and referrals** are also available upon
> need of the family."*
- **Ages: prenatal–6. Route: call 905-871-8931. Cost: not published (membership encouraged, not
  required for the programme as written).**
- ⚠ **Axis-3 relevance:** this IS a specialized developmental / home-visiting stream, and it is a
  parallel door to the Region's HBHC. **Confidence: HIGH.**

**(d) Akwe:go Program — Ages 7–12.** FENFC's own text is an operational job description, and it
carries the developmental-service language:
> *"To promote the development of protocols and **referral agreements** as appropriate to meet the
> **developmental needs** of Aboriginal children… To conduct a **needs assessment** for children
> and to develop a **plan of action**… To **initiate and participate in case conferences**… To
> engage in 'one to one' counseling and support, as children require."*
- ⚠ **Note the difference from NRNC's Akwe:go:** NRNC's text names *"individuals with
  disabilities"* explicitly; **FENFC's does not** — it names needs assessment, plan of action and
  case conferences. **Same OFIFC programme, two different published hooks. Do not copy one
  agency's prose onto the other.** **Confidence: HIGH** existence, **MEDIUM** hook.

**(e) Mental Health & Wellness Youth Navigator — ages 15–29** ⭐ (an unusual, published age band
that straddles the 18 transition)
> *"assists the youth in **maximizing the potential of their community resources both within the
> centre and through external agencies**… Through the **medicine wheel intake process**, we are
> able to address the current needs… works with youth under federal guidelines of **ages 15-29 and
> free of any other stigmas or labels.**"*
- **This is a NAVIGATION role for 15–29-year-olds — exactly this project's job, staffed, local,
  free.** Ext. 300. **Confidence: HIGH.**

**(f) Aboriginal Family Support Program — ages 0–6**
> *"support to children through provision of **holistic, healing, preventative services**… available
> in a culture based methodology which targets the **preconception, infant, toddler and early
> development and learning years** of the child… support to **single parents**."*
**Confidence: HIGH** existence, MEDIUM hook.

**(g) Wakanioten Under the Rainbow Childcare Services, 748 Buffalo Rd, 905-871-2275** — a licensed
Indigenous childcare centre. **Not enumerated for special-needs resourcing this pass** (see hunt
record); flagged, because a licensed centre in Niagara is inside the Region's special-needs
resourcing system and that is a real disability hook if confirmed. **Confidence: MEDIUM (existence
HIGH, hook UNVERIFIED).**

**(h) Tshikeksa' EarlyON, 748 Buffalo Rd, 289-476-1315** — running and current:
> *"We are the **Indigenous-led EarlyON Centre** for the FENFC. We service families with children
> **0-6 years old**, although **older siblings are always welcome**… **developmental resources for
> families and children**… We also offer contact-less porch drop-offs or curbside pick-ups."*
- Named contact **Michaela Kills Enemy, RECE**; an **online intake form** at `/intake-form`.
- ⚠ *"Through the pandemic"* phrasing is stale prose on a page whose sitemap `lastmod` is
  **2026-08-05**. Carry the contacts, not the pandemic sentence.
- **Contrast with NRNC:** FENFC's EarlyON is clearly RUNNING; **NRNC's is recorded "temporarily
  closed" by the Region.** For a Niagara Indigenous family the working Indigenous EarlyON is in
  **Fort Erie**, ~40 km from NOTL. That is a real access fact.

**(i) Courage to Soar (CTS) Alternative Secondary Program** — ⭐ a **seventh schooling option**.
> *"to address the need of **disengaged urban Aboriginal students** and help them complete their
> **Ontario Secondary School Program Diploma**… prepare students for workplace readiness."*
- Staffed: **Educational Liaison Officer ext. 228** and a **CTS Educational Assistant**.
  **Confidence: HIGH on existence; MEDIUM as a disability row** (engagement, not disability, is the
  stated gate). **Note it alongside NRNC's Soaring Eagles — Niagara has TWO Indigenous alternative
  schools and no finder file carries either.**

**Recorded and not swept (out of scope or no disability hook found):** Aboriginal Head Start ·
Apatisiwin / Youth Apatisiwin · Canadian Prenatal Nutrition · Cultural Resource Coordinator ·
Health Outreach · Indigenous Criminal Courtwork · **Indigenous Homeward Bound Fort Erie** (two
coordinators — a Fort Erie-specific instance of the NRNC programme) · Katkwenyes Literacy ·
Kizhaay Anishnaabe Niin · Language · Wiisinadaa "Let's Eat" (food; **a food-security axis lead**) ·
Wasa-Nabin · Urban Aboriginal Healthy Living / "Thrive Together" (ext. 223) · Aboriginal Healing
and Wellness · Aboriginal Alcohol & Drug Worker Program.

## A1.3 ⭐ Niagara Chapter — Native Women Inc. (NCNW) — a THIRD Indigenous agency, in NO finder file

**Provenance:** surfaced first as a named partner inside NRNC's Unity Team text (see A1.1g), then
confirmed first-party. **`grep -i 'Niagara Chapter' data/local_resources.csv data/programs.csv` → 0 / 0.
`grep -ric` across all 20 prior Niagara finder files → 0. Completely NEW.**

- **What it is:** an urban Indigenous women's organisation — an **ONWA (Ontario Native Women's
  Association) chapter** — running five funded programmes.
- **Address (own `/contact-us/`, 200): 1088 Garrison Road, Fort Erie, ON L2A 1N9 ·
  (Office) 905-871-8770 · (Fax) 905-871-9262 · Charitable Reg. # 10777 3111 RR 0001.**
  ⚠ **A second Fort Erie Indigenous agency at a different address from FENFC** — do not merge them.
- **Currency evidence:** `ncnw.ca/sitemap.xml` (Yoast) → `page-sitemap.xml` with per-page
  `lastmod`: home **2026-08-10**, `/contact-us/employment-opportunities/` **2026-06-12**,
  `/profiles/staff-members/` **2026-06-09**, `/services/ncnw-scholarships/` **2025-08-20**.
  **A dated first-party artifact set — the six-test bar's weakest leg, satisfied.**
- **Catchment:** *"the specific needs of Indigenous children and families in the **Niagara
  Region**"* (Advocate page).

### ⭐⭐ Ska-Be Program — THE BEST INDIGENOUS DISABILITY FIND IN THIS SWEEP
- **Strapline, verbatim:** *"**Improving Wholistic Wellness for Urban Indigenous Seniors & Those
  with a Disability**"*
- **Disability hook + funder, verbatim:** *"Funded by the **Ministry of Health and Long-Term Care
  of Ontario First Nations Health Action Plan**, the Ska-Be Program offers assistance to **Seniors
  and those with disabilities or chronic illness** to maintain their health, wellbeing, and
  **independence in the safety of their home**… assists participants **and their families** to
  participate in the development and implementation of the participant's **care plan** based on
  the 7 Directions Medicine Wheel, and will help to **navigate through the healthcare system**."*
- **What it actually provides, verbatim list:** *"Homemaking · Cleaning · Shopping ·
  **Transportation** · Preparation of Meals · **Personal Hygiene Care**"*
- ⚠⚠ **SCOPE TEST APPLIED, and it PASSES:** the title says "Seniors **&** Those with a Disability"
  — it is **NOT** seniors-only. The eligibility prose is *"Seniors and those with disabilities or
  chronic illness"*, a disjunction. **A working-age Indigenous Niagara resident with a disability
  is eligible on the source's own words.** This is exactly the brief's "read for exclusions"
  discipline pointing the *other* way — a seniors-sounding title that is in scope.
- **This is personal support + homemaking + volunteer transport, culturally delivered, and it
  simultaneously satisfies the VOLUNTEER-TRANSPORT axis:** *"The Ska-Be Program is accepting
  Volunteers for the roles of **transportation support**, event Assistance, and '**Friendly
  Visitors**'… assist seniors and those with a disability or a chronic illness with **attending
  appointments**… a process involved in volunteering that require a **Driver's Abstract and/or a
  Criminal Reference Check**."*
- **Cost:** not published. **Route:** NCNW 905-871-8770.
- **URLs:** `https://ncnw.ca/programs/skabe-program/` **LOADED-OK (200)** · `https://ncnw.ca/programs/`
  **LOADED-OK (200, 32,930 b)** · `https://ncnw.ca/sitemap.xml` **LOADED-OK**.
- **Confidence: HIGH.** First-party, disability named in the strapline AND the eligibility prose,
  funder named, service list published, live site with 2026 `lastmod` dates.

### Indigenous Infant Child & Family Advocate Program
- **A named worker with a published direct line** — the operational detail a family needs:
  *"contact our Indigenous Infant Child & Family Advocate worker, **Bev**, at **(905) 246-0048**
  or… **bhill@NCNW.ca**"*
- **What it is, verbatim:** *"a unique, one of a kind, **joint initiative between the Niagara
  Chapter-Native Woman Inc., and Family and Children's Services Niagara**, funded by… **MCCSS**…
  began in late **2008-09** and has been successfully continued until present… The worker is an
  employee of the Chapter and has the opportunity to spend about **half time at the FACS Niagara
  offices**… Half of the time the worker is at the Chapter offices and working in the community."*
- **The gate that matters, verbatim:** *"**The advocate is not a child protection worker.** The
  role… is to assist the family in **navigating the Child Protection Process** and speak to the
  specific needs of Indigenous children and families in the **Niagara Region**."*
- **Confidence: HIGH.** MEDIUM as a *disability* row (it is a child-welfare navigation row) but a
  **HIGH-value routing fact**, and it is the NCNW half of the Unity Team NRNC describes.

### Youth in Transition Worker (YITW) — ⭐ ages 16–24, an 18-transition programme
- **Verbatim:** *"support Indigenous youth leaving care to transition from the child welfare sector
  into adulthood… eligible youth between the ages of **18 to 21** receive financial and/or
  non-financial supports through the **Continued Care and Support for Youth (CCSY)** program.
  However, **the YITW Program will extend non-financial supports to youth ages 16 to 24
  (inclusive)**… **transitioning to adult support systems, including health and mental health**,
  and social services systems."*
- **Published eligibility screen, verbatim:** *"Have you ever been involved with CAS or FACS? Are
  you a Crown Ward? Are you in Customary Care? **Do you self-identify as an Indigenous person?**"*
  plus *"Subject to a Crown-Wardship · Voluntary, Kinship, or Formal Customary Care Agreement
  **prior to the youth's 18th birthday** · Eligible to receive **Renewed Youth Supports**…
  · Eligible to receive **CCSY**, formerly **Extended Care Maintenance (ECM)**, **whether or not
  actually received**."*
- ⚠ **"whether or not actually received" is the kind of clause a family never guesses.**
- **Confidence: HIGH.** In scope on the 18-transition + adult-mental-health-system navigation hook.

### Circles of Care / Family Well-Being Program (Family Support Worker)
> *"First Nations, Métis, Inuit and urban Indigenous community-led and prevention-focused supports
> to reduce violence in families, reduce the need to bring Indigenous children and youth into the
> **child welfare and youth justice** systems… increase **coordinated access to systems of care**."*
Named worker on the page: **Angie Liberty (FSW)**. **Confidence: HIGH** existence, **LOW–MEDIUM**
disability hook. Also listed: **"Original Pathways" Aboriginal Approaches to Dispute Resolution**
(page `lastmod` 2019 — stale, flagged) and a service called **"Indigenous Health Network"** in the
site menu that is **not in the page sitemap** — an unresolved thread, see hunt record.

## A1.4 ⭐⭐ De dwa da dehs nye>s Aboriginal Health Centre — IT HAS A NIAGARA SITE, and our row is Hamilton-scoped

**This is a CORRECTION, and both sides are quoted.**
- **What we carry:** `grep -i 'De dwa' data/` → **1 hit in `local_resources.csv`, 2 in `programs.csv`**
  (`prog_ddn_healthy_living_fasd` — *"Culturally grounded support at **Hamilton's** Indigenous
  health centre **on Main Street East**…"*; `prog_ddn_wheels_for_seniors`). Both are written around
  the Hamilton site.
- **What the source says** (`aboriginalhealthcentre.com/contact-us/`, **LOADED-OK 200, 129,913 b**):
  the site's own masthead on **every page** reads
  > *"**Hamilton: 905-544-4320 · Brantford: 519-752-4340 · Niagara: 289-438-1540**"*
  and the strapline: *"Aboriginal Health Centre / Clinic for the **Hamilton, Brantford & Niagara**
  area in Ontario."*
  **Niagara Location, verbatim: "145 Queenston St. St. Catharines, ON L2R 2Z9 · Phone
  289-438-1540 · Fax 905-418-1143 · Accessible (Elevator)."** A second block on the same page gives
  the site as **"145 Queenston St. 4th Floor"** with **1-877-402-4121 / fax 1-844-594-2334.**
- ⚠ **145 Queenston St is the SAME ADDRESS as Quest Community Health Centre**, which
  `02_211index.md` and `04_provlocal.md` both carry independently. **DDN's Niagara site is a
  co-located 4th-floor tenancy** — a fact no finder file has, and one that changes what "go to 145
  Queenston St" means.
- **Currency evidence:** `sitemap.xml` → `page-sitemap.xml` **`lastmod 2026-08-07`**;
  `wpfd_file-sitemap.xml` **`lastmod 2026-08-19`**; the site's own events widget lists **Aug 24 and
  Aug 25 2026** classes (Diabetes Education Class, Fitness Class, Supplements for Blood Sugar
  Control, **Youth Rock Climbing**). Footer **"© 2026"**. **Dated, first-party, this month.**
- **Disability-relevant service list enumerated from `page-sitemap.xml` (all in the site nav):**
  ⭐ **FASD Assessment & Diagnostics** (`/fasd-assessment-and-diagnostics/`) ·
  **Indigenous Patient Navigation** (`/aboriginal-patient-navigation/`) ·
  **Mental Health — Child and Youth** (`/mental-health-child-and-youth/`) ·
  **Aboriginal Children's Hurt and Healing** (`/aboriginal-childrens-hurt-and-healing/`) ·
  **FASD and Child Nutrition Program** · Addictions Program (Adult) · Diabetes Education ·
  Traditional Healing · Healthy Living Department · **Wheels for Seniors (Medical Transportation)**.
- ⚠ **A MEASURED TRAP: `/fasd-assessment-and-diagnostics/` returns HTTP 200 with 137,260 bytes and
  the page BODY IS EMPTY** — everything extractable is nav, footer, cookie banner and the events
  widget. The content is not in the HTML. **Do not record the programme's detail from this page,
  and do not record it as absent either.** The site runs **WP File Download** with an
  `wpfd_file-sitemap.xml` (200, 11,196 b) — the document layer is the likely home of the FASD
  referral form. **Unresolved; flagged for the verifier.**
- **Confidence: HIGH** that DDN operates a Niagara site with a Niagara phone number and that FASD
  assessment is on its published service list. **MEDIUM** on which of those services are actually
  delivered *at* the St. Catharines site vs. Hamilton — the site does not break service by
  location. **Action: our `loc_ddn` catchment and its two programme rows need Niagara added, or a
  sibling Niagara row.** This is precisely the brief's "carried under a different area" case.

## A1.5 ⭐ N.I.C.E. — Niagara Indigenous Community Executives, and NCNW is its LEAD AGENCY
Found inside **Niagara Region Public Health's own "Niagara Priority Profiles: Indigenous,
Version 2" PDF** — `https://www.niagararegion.ca/health/equity/pdf/priority-profile-indigenous.pdf`
**LOADED-OK (HTTP 200, 629,292 b, `application/pdf`; 18 pages, extracted locally with `pypdf`).**
⚠ **Worth noting against the known `niagararegion.ca` fake-200 trap: the PDF layer on that host is
REAL and serves correctly — it is the HTML layer that lies.** Reference 6, verbatim:
> *"**Niagara Chapter Native Women (Lead Agency for Niagara Indigenous Community Executives,
> N.I.C.E.)** (2021). **Mno Bmaadziwin: Living the Good and Healthy Life**, Community safety and
> wellbeing. Indigenous Engagements Report. **Indigenous Off Reserve Community.** Niagara Region,
> Canada."*
- **N.I.C.E. is a Niagara-wide Indigenous inter-agency table with a named lead agency, and it
  appears in NO finder file and in NO index.** It is the kind of curated local list the SEAC axis
  exists to find. **Confidence: HIGH** that it exists and who leads it (a public-health citation);
  **its member roster is NOT established** — flagged.
- **Population context from the same document (Statistics Canada 2021 Census):
  13,960 people in Niagara identify as Indigenous (3.0% vs Ontario's 2.9%) — 7,785 First Nations
  (55.8%), 5,390 Métis (38.6%), 150 Inuk, 220 multiple.** ⚠ *"a higher proportion of individuals in
  Niagara identify as **Metis** than in Ontario"* — **so the Métis Nation of Ontario's Niagara
  presence is a real gap** (we carry `prog_mno_community_support_services_simcoe` for **Midland**
  only; `grep` for an MNO Niagara row → none). **Not swept — see hunt record.**
- Document currency: *"These Profiles were created in **2020 and updated in 2023**"*, "Version 2",
  "©…2023", contact **healthequity@niagararegion.ca**, Public Health at **1815 Sir Isaac Brock Way,
  Thorold · 905-688-8248 / 1-888-505-6074.**

## A1.6 ⚠ THE FIRST NATION / OWN-SOCIAL-ASSISTANCE QUESTION — ANSWERED

**The axis brief's specific trap is: "a First Nation may administer its own social assistance, so
'social assistance here is delivered by the region' is simply wrong for its residents."**

**Finding: for the Regional Municipality of Niagara that trap DOES NOT BITE, and here is the check.**
Four independent legs, all first-party:
1. **Niagara Region Public Health's own priority profile** describes the population it is writing
   about as the **"Indigenous OFF RESERVE Community. Niagara Region, Canada"** (citation 6, quoted
   above) — the Region's own public-health research frames Niagara's Indigenous community as
   entirely off-reserve.
2. **FENFC's own Aboriginal Family Support Program text** is scoped to *"**off-reserve** Aboriginal
   children 0-6 yrs."*
3. **NRNC** describes itself as serving *"all Indigenous Peoples of Turtle Island"* in an urban
   centre; every one of its 30 programmes is an **urban/off-reserve OFIFC** programme (Akwe:go,
   Wasa-Nabin, Apatisiwin, Kizhaay, ICJP — the OFIFC urban suite).
4. ⭐ **The nearest designated Indigenous child-and-family agency EXCLUDES Niagara by its own
   catchment.** **Ogwadeni:deo** — Six Nations' designated agency, *"designated in January 2018"* —
   states its catchment as **"the Six Nations Territory, the City of Brantford, and Brant County."**
   **Niagara is not in it.** Address **2469 4th Line Road, Ohsweken, ON N0A 1M0 · 519-445-1864.**
   ⚠ **Its domain is `ogwadenideotco.org`, NOT `ogwadenideo.ca/.com/.org`** — all three of those
   fail to resolve (curl exit 000). A finder probing the obvious domain would record it dead.
   ⚠ Its `sitemap.xml` is a **one-entry stub** (`<loc>//ogwadenideotco.org</loc>`, scheme-relative)
   — **the sitemap is useless for enumeration on that host**; use the nav.
   **A Niagara Indigenous family in the child-welfare system is served by FACS Niagara**, with
   NCNW's Indigenous Infant Child & Family Advocate and NRNC/FENFC's Unity Team as the Indigenous
   layer inside it (A1.1g, A1.3). **That is the routing answer, and it is not the Six Nations one.**

**Disposition: NOT APPLICABLE — no First Nation reserve or settlement lies within the Regional
Municipality of Niagara, so no First Nation administers social assistance for a Niagara-resident
address. GRAIN: the Regional Municipality of Niagara, all twelve lower-tier municipalities.
METHOD: first-party own-site reads of the four bodies above plus the Region's own public-health
PDF; one WebSearch for corroboration. Confidence: MEDIUM-HIGH.**
⚠ **What would make it HIGH and I did not do it:** an enumeration of Statistics Canada's census
subdivisions within CD 3526 checking for a CSD of type "IRI"/"S-É". I judged the four first-party
legs sufficient and the search budget better spent elsewhere. **Recorded as a known soft spot.**
**And the practical caveat that DOES matter: a Niagara resident who is a MEMBER of Six Nations of
the Grand River or Mississaugas of the Credit may still access their own Nation's member programmes
from Niagara — `sixnations.ca` (200) and `mncfn.ca` (200) are both live. That door is NOT closed by
the absence of a reserve in Niagara, and no finder file mentions it.**
