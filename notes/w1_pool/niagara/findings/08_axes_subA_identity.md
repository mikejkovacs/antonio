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
