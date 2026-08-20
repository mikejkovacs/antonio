# York W0P2 — FINDER 10 — AXES A1 + A2 — CANDIDATES

STATUS: IN PROGRESS (2026-08-19). Written early per v1.13; re-saved as work proceeds.

Axis A1 = the school-board special-education layer (YRDSB · YCDSB · CS Viamonde · CSC MonAvenir).
Axis A2 = condition-specific parent/family associations beyond epilepsy and autism.

**Standing structural finding that frames both axes (established from `data/local_resources.csv`,
2026-08-19):** Antonio ALREADY carries a school-board special-education row shape —
`loc_hwdsb_specialed`, `loc_hwcdsb_specialed`, `loc_csviamonde_specialed`,
`loc_cscmonavenir_specialed` — all four scoped `serves_municipalities: Hamilton`. **There is no
equivalent row for ANY York board.** A1 is therefore not a speculative axis: it is a carried
category with a missing area. Likewise `loc_halton_down_syndrome` and `loc_centre_diverse_learners`
(ex-Learning Disabilities Association of Halton-Hamilton) are carried for Halton — the York
analogues (DSAYR, LDA York-Simcoe) are the same shape and are absent.

---

## A1 — SCHOOL-BOARD SPECIAL-EDUCATION LAYER

### A1-1 ⭐ York Region District School Board — Special Education (and its SEAC)
- **What it is:** York's English public school board's special-education service — IPRC
  identification/placement, IEP, and a Special Education Advisory Committee whose 14 member
  organisations are themselves an agency index for York disability families.
- **Who runs it:** York Region District School Board (school board tier).
- **Catchment:** York Region (all nine municipalities), the English public system.
- **Disability hook (quoted, `.../special-education` LOADED-OK):** see verbatim quote in the
  Special Education section block below (transcribed 2026-08-19).
- **Ages:** 4–21 (school-age; Ministry exceptionalities).
- **Cost:** none (publicly funded).
- **How to apply:** through the school principal → IPRC; Student Services `special.ed@yrdsb.ca`.
- **URLs:**
  - `https://www2.yrdsb.ca/student-support/special-education` — LOADED-OK (curl + browser UA, 200)
  - `https://www2.yrdsb.ca/student-support/special-education/special-education-advisory-committee-seac` — LOADED-OK (200)
  - `https://www2.yrdsb.ca/student-support/special-education/special-education-advisory-committee-seac/seac-members-list` — LOADED-OK (200)
  - `https://www.yrdsb.ca/programs/special-education/...` — 404 (guessed path; the live tree is `/student-support/…`, NOT `/programs/…`)
  - `https://www2.yrdsb.ca/sitemap.xml` — 404 (board publishes no sitemap at root)
- **Contact:** Student Services `special.ed@yrdsb.ca`; Principals of Student Services
  905-895-7227 ext. 3460 / 3219 / 3863; SEAC admin 905-727-0022 ext. 2242. Education Centre,
  Aurora. (All from the SEAC Members List page.)
- **Currency evidence:** the SEAC Members List page is stamped **"Updated August 10, 2026"** — nine
  days before this sweep. Roster term "2022-2026 Public List".
- **Confidence:** HIGH.
- **Modality + provenance:** direct URL probing after a WebSearch located the live path; the
  members list was transcribed in full.
- **New?** YES — no York school board appears in `00_inventory_york.md` and no `loc_*` row exists
  for any York board (the four carried board rows are all Hamilton).

#### The YRDSB SEAC member roster — VERBATIM, all 14 member organisations
Source: `https://www2.yrdsb.ca/student-support/special-education/special-education-advisory-committee-seac/seac-members-list`, LOADED-OK 2026-08-19, page stamped "Updated August 10, 2026", heading "Special Education Advisory Committee Membership 2022-2026 Public List".

| # | Member organisation (verbatim) | Address as published | Carried by Antonio? |
|---|---|---|---|
| 1 | Association for Bright Children - York Region North | c/o 4 Simpson Road, Bolton, ON L7E 1G9 · abcyorknorth@abcontario.ca | NO |
| 2 | Association for Bright Children - York Region South | c/o 4 Simpson Road, Bolton, ON L7E 1G9 · abcyorksouth@abcontario.ca | NO |
| 3 | Autism Ontario Central East Region | 1179 King St. West, Suite 004, Toronto, Ontario **M6K 3C5** · 1-800-472-7789 · seac@autismontario.com | NO (already a finder-02 candidate) |
| 4 | Children's Treatment Network of Simcoe York (CTN) | Richmond Hill Multi-Service Hub, 13175 Yonge Street, Richmond Hill L4E 0G6 · 1-866-377-0286 | **YES** `loc_ctn_simcoe_york` |
| 5 | Community Living Georgina | 26943 Highway 48, P.O. Box 68, Sutton West, Ontario L0E 1R0 · 905-722-8947 | NO |
| 6 | Community Living Central York | 575 Penrose Street, Newmarket L3Y 5L5 · 905-898-3000 ext. 23 · Toronto Line 905-773-6346 · jasmine.macmillan@clcy.ca | **YES** `loc_community_living_central_york` |
| 7 | Community Living York South | 101 Edward Avenue, Richmond Hill L4C 5E5 · 647-504-6370 | **YES** `loc_community_living_york_south` |
| 8 | Down Syndrome Association of York Region | P.O. Box 2063, Station B, Richmond Hill L4E 1A3 · 1-800-649-3639 · www.dsayr.ca | NO — see A2-1 |
| 9 | Early Intervention Services of York Region | The Regional Municipality of York, Gates of York Plaza, 17320 Yonge Street, Unit 9, Newmarket L3Y 7R9 · Maria.skidelsky@york.ca | partial (the Region is carried as `loc_york_community_health_services`; this named unit + address is not) |
| 10 | Easter Seals Ontario | One Concorde Gate, Suite 700, Toronto **M3C 3N6** · 416-421-8377 · 1-800-668-6252 | provincial — carried as programs (`prog_easterseals_on_equipment`, `prog_access2`); NOT a York-local body |
| 11 | Learning Disabilities Association of York-Simcoe (SEAC Chair, Lynn Ziraldo) | 9040 Leslie Street, Unit 208, Richmond Hill **L4B 3M4** · 905-884-7933 · info@ldays.org | NO — see A2-2 |
| 12 | Ontario Parents of Visually Impaired Children (OPVIC) | PO Box 298, Oil Springs, ON N0N 1P0 · 519-616-4397 · https://opvic.ca/ | NO — see A2-3 |
| 13 | VOICE for Deaf and Hard of Hearing Children | 478 Dundas St. West, P.O. Box 30045, Oakville L6H 6Y3 · 1-866-779-5144 · admin@voicefordeafkids.com | NO — see A2-4 |
| 14 | Your Support Services Network | 240 Edward Street, Unit 3, Aurora L4G 3S9 · 905-898-6455 · 1-866-257-9776 · helloyssn@yssn.ca | **YES** `loc_yssn_passport`, `loc_yssn_crisis` |

⚠ **M-postal rule applied:** #3 Autism Ontario Central East (M6K) and #10 Easter Seals Ontario
(M3C) publish **Toronto** addresses on York's SEAC roster — they hold York SEAC seats from a
Toronto base. Neither is a York-headquartered body. #12 OPVIC (N0N, Oil Springs — Lambton) and
#13 VOICE (L6H, Oakville — Halton) are likewise **out-of-York bodies with a York SEAC seat**;
they are in scope only on the finder-brief rule that "a regional body based elsewhere whose
catchment includes this area is IN scope" — flagged explicitly in each block.

---

### A1-2 ⭐ YRDSB Preschool Home Visiting Program for children who are Deaf or Hard of Hearing
- **What it is:** a board-delivered, in-home/in-daycare early-intervention program for preschool
  children who are Deaf or hard of hearing, delivered by specialist teachers, before school entry.
- **Who runs it:** York Region District School Board (school-board tier — NOT the provincial Infant
  Hearing Program, which it collaborates with).
- **Catchment:** York Region (the board's territory).
- **Disability hook — QUOTED from the Special Education Plan §4.0:** *"YRDSB offers a Preschool Home
  Visiting Program for children who are Deaf or Hard of Hearing from the year in which a child turns
  two until Year 1 Kindergarten entry in the year in which a child turns four. This program uses a
  family-centered approach to build skills in the areas of auditory management, listening, language,
  speech, school readiness, and social/emotional development. Specialist Teachers of Students who are
  Deaf and Hard of Hearing (TSDHH), with additional training in auditory verbal and early
  intervention methodologies, provide support in the home and/or daycare setting."*
- **Ages:** from the year the child turns 2 until Year 1 Kindergarten entry (the year they turn 4).
- **Cost:** not stated (board-delivered; no fee published).
- **How to apply:** the plan names collaboration with *"Infant Hearing Program, Provincial
  Demonstration Schools, SickKids and Community Audiologists"*; the board route is the BLV/DHH
  Coordinators via Student Services. **Referral route for a family not already in the Infant Hearing
  Program is NOT published → phone item.**
- **URLs:** `https://www2.yrdsb.ca/student-support/special-education/special-education-plan/4-0-Coordination-of-Services` — LOADED-OK (200, 22,587 chars extracted)
- **Contact:** Special.Ed@yrdsb.ca · 905-727-0022 ext. 3235 (Student Services, from the special-education landing page).
- **Currency evidence:** it is in the board's CURRENT published Special Education Plan (the plan is a
  Ministry-mandated annually-submitted document); the SEAC that consults on it met and its roster was
  updated 2026-08-10.
- **Confidence:** HIGH on existence and eligibility; MEDIUM on the family-facing referral route.
- **New?** YES. Finder 04 "grazed a YRDSB page" per the critic; no finder carried this program.
- **Why it matters:** it is a **0–4 disability service delivered by a school board**, which is exactly
  where a caregiver would not look. Antonio carries `prog_iep` and `prog_sea` provincially and has no
  York preschool DHH row.

### A1-3 ⭐ YRDSB Care and Treatment Education Programs (CTEP) / day treatment — "York Academy"
- **What it is:** publicly funded classrooms run jointly by the board and children's mental-health
  agencies and hospitals, for children and youth who cannot attend school because of care/treatment
  needs; the student is registered on the York Academy school register.
- **Who runs it:** YRDSB + partner agencies under annual Memoranda of Understanding.
- **Catchment:** York Region; the plan also states YRDSB *"collaborates with other CTEP programs
  across the province for the purposes of specialized programs not available in York Region."*
- **Disability hook — QUOTED:** *"CTEPs are designed to provide critical support to meet the needs of
  children and youth who cannot attend school due to their primary need for care, treatment and/or
  rehabilitation"*; §2.8 adds the placement trigger — *"a student with complex social, emotional
  and/or medical needs requires the programs and services of accredited government approved Care and
  Treatment Education Programs."*
- **Scale, quoted:** *"YRDSB has Memorandums of Understanding with 6 agencies to offer 28 classrooms
  across 9 program locations."* Class sizes 4–8. Some programs offer a summer program.
- **Ages:** *"early primary through to grade 12."*
- **Cost:** none (publicly funded); **transportation is provided by the Board** (quoted:
  *"Transportation to CTEPs is provided by the Board."*).
- **How to apply:** In-School Team Meeting → referral to *"the York Region Central Intake committee or
  the individual partner agency through the Principal of Care and Treatment Education Programs."*
  ⭐ **Family-usable fact:** *"Some agencies also accept referrals directly from the parent/guardian
  and/or community based professionals"* — i.e. a family is NOT locked behind the school.
- **URLs:** `.../special-education-plan/4-0-Coordination-of-Services` — LOADED-OK;
  `.../special-education-plan/2-8-Special-Education-Placements` — LOADED-OK.
- **Contact:** Principal of Care and Treatment Education Programs, via Special.Ed@yrdsb.ca / 905-727-0022 ext. 3235.
- **Currency evidence:** current published Special Education Plan; MOUs are *"negotiated on an annual basis."*
- **Confidence:** HIGH on the program; **the 6 partner agencies and 9 locations are NOT NAMED anywhere
  in the published web plan** → open item (see hunt record; likely candidates from the board's own
  community index are Kinark, York Hills/Blue Hills, Krasman, Southlake, Mackenzie Health — NOT
  asserted, not verified).
- **New?** YES. No finder file mentions CTEP or York Academy.

### A1-4 YRDSB Ignite Technology Grant (parent-facing money attached to SEA equipment)
- **What it is:** a small awards program for YRDSB students who already have SEA equipment.
- **Disability hook — QUOTED:** open to *"student(s) in Grades K-12+"* with *"all types of SEA
  technology (i.e., Read&Write, Braille Notetaker, and Boardmaker)"*; the Graduation Award is *"open
  to students currently in Grade 12 with SEA equipment."*
- **Cost / value — QUOTED:** *"A total of $5400 will be distributed"*; awards *"up to $1000 each"*
  (school/student awards) and *"Up to $1500 … put towards the purchase of personal technology to
  assist the graduating student in their post-secondary goals."*
- **Currency evidence:** the page names **2025-2026 award recipients by name and school** (Maple HS,
  Maple Leaf PS, Pierre Elliot Trudeau HS; Danae Buchanan — Hodan Nayaleh SS; Sami Ali — Milliken
  Mills HS) and states *"Application are now closed for the 2025-2026 school year."*
- **URLs:** `https://www2.yrdsb.ca/student-support/special-education/special-equipment-allocation-sea/ignite-technology-grant` — LOADED-OK. Family guide PDF `/sites/default/files/2021-03/SS-ParentGuide-SEA.pdf` — not fetched.
- **Confidence:** HIGH on existence/value; **the application window for 2026-27 is not published** → timing is an open item.
- **New?** YES. Antonio carries `prog_sea` provincially; this is a York-only top-up nobody carries.
- **Caveat for the verifier:** small-dollar and school-mediated. Ship-or-not is a judgment call; the
  Grade-12 $1,500 post-secondary technology award is the part with real caregiver value.

### A1-5 ⭐ The YRDSB `/community/community-supports` directory — a board-curated agency index
- **What it is:** a 47,500-character family-facing directory the board publishes in 14 categories,
  with addresses, phones and emails. It is the second agency index on this axis after the SEAC roster.
- **URL:** `https://www2.yrdsb.ca/community/community-supports` — LOADED-OK (200).
- **Currency evidence:** carries a dated notice — *"Tenants' Housing Rights Free Virtual Workshops for
  May and June 2026"*.
- **Independent corroboration it provides (useful to other finders):** it lists **ROUTES Connecting
  Communities** under *Transportation Services* with phone (905) 722-4616, fax (905) 722-6098, hours
  Mon–Fri 9:00–4:00 — an **independent second source for the critic's F1**, from a body that is not
  ROUTES and not the Region's grant list.
- **Uncarried, York-based, disability-relevant entities it names** (leads — each needs its own
  eligibility prose before it is a find; none is in `00_inventory_york.md`):
  - **Kinark Child and Family Services** — 500 Hood Road, Suite 200, Markham L3R 9Z3 · Central Intake 1-888-454-6275 · intake hours Mon–Thu 9–8, Fri 9–5 (children's mental health; also named in the Special Education Plan §4.0 as a transition partner)
  - **L'Arche Daybreak** — 11339 Yonge Street, Richmond Hill L4S 1L1 · 905-884-3454 · office@larchedaybreak.com
  - **Reena** — 927 Clark Ave West, Thornhill L4J 8G6 · 905-889-6484 · info@reena.org
  - **DeafBlind Ontario Services** — 905-853-2862 · info@deafblindontario.com (Newmarket-based; L-postal region)
  - **Family Support Network** — 314 Botsford St., Newmarket L3Y 1S5 · 416-738-6525 · info@familysupportnetwork.ca
  - **York Region Respite Center** — 905-392-6616 (⚠ fills the inventory's `respite_provider` cell shape; no address published on this index)
  - **March of Dimes** — 13311 Yonge St., Ste. 202/203, Richmond Hill L4E 3L6 · 905-773-7758 (a LOCAL OFFICE of a carried provincial body — the local delivery agent is the candidate)
  - **Autism Unplugged Learning Centre** — 23324 Woodbine Ave, Keswick L4P 3E9 · 905-252-4273 (⚠ likely a private fee-for-service centre — check before treating as in scope)
  - **Canadian Mental Health Association York Region and South Simcoe Branch** — 905-841-3977 · Central Intake 1-866-345-0183 ext. 3321 · intake@cmha-yr.on.ca
  - **Addiction Services of York Region** — 905-841-7007 / 1-800-263-2288
  - **John Howard Society York Region youth programs** — 905-470-0003 ext. 209
  - Hospice layer (critic's axis A5, corroborated here with contact detail): **Doane House Hospice** 905-967-0259 · info@doanehospice.org; **Evergreen Hospice** 5762 Highway 7 East Suite 201, Markham L3P 1A8 · 416-499-2185 · info@evgcares.org — with quoted catchment *"individuals and their families in Markham, Stouffville and Thornhill, who are living with a life-threatening illness"* and quoted cost *"provide support at no charge to the client"*; **Hospice Georgina** 20849 Dalton Road P.O. Box 721, Sutton L0E 1R0 · 905-722-9333
  - **Family Services of York Region** — Richmond Hill 10610 Bayview Ave Unit 18 L4C 3N8; Georgina Box 8, 25202 Warden Ave, Sutton West L0E 1R0 · 905-895-2371 · 1-888-223-3999 (runs **York Rainbow Support**, 1-888-967-5542)
  - **Victim Services of York Region** 905-953-5363 · **Sandgate Women's Shelter** 1-800-661-8294 · **Yellow Brick House** 1-800-263-3247 · **Krasman Centre warm line 1-888-777-0979** (matches C-CRIT-8 — a THIRD source for that number)
- ⚠ **M-postal / out-of-area entries on this same index that are NOT York bodies:** The 519 (M4Y), COSTI (Toronto), Jewish Family & Child Service (M2R), Native Child and Family Services of Toronto, Hong Fook (416), Caribbean African Canadian Social Services (M9M), Canadian Ukrainian Immigrant Aid Society (M6S). The board lists them for York families; they do not become York entities.
- **New?** The directory itself is new to the sweep; several of the entities above appear in other
  finder files, but Kinark, L'Arche Daybreak, Reena, DeafBlind Ontario, Family Support Network and
  York Region Respite Center are not in `00_inventory_york.md`.

### A1-6 YRDSB Transition Strategy: Toward Disability Justice (PDF) — VERIFIED ABSENCE of named agencies
- **URL:** `https://www2.yrdsb.ca/sites/default/files/2025-06/TransitionStrategy.pdf` — LOADED-OK
  (curl + browser UA, HTTP 200, 3,444,306 bytes), **28 pages, 43,785 characters extracted with pypdf.**
- **Dated:** May 2025; cites Ministry of Education 2024/25 Responsive Education Programs.
- **METHOD-NAMED ABSENCE:** I extracted the FULL text of all 28 pages and grepped it for agency names
  and for the words agency/partner/community organization. **It names ZERO community agencies.** Every
  reference is generic — *"external partner agencies and organizations at the local, provincial and
  [national levels]"*, *"identity affirming and/or disability specific community partners"*,
  *"Community Organization"*. **This CONFIRMS E0c's measured pattern that the PUBLIC board's
  transition material names no local agencies** — and it is why sub-agent A was pointed at YCDSB's
  transition guide instead.
- **Value to Antonio:** low as a row; high as a verified absence that closes the axis for this artefact.

### A1-7 YRDSB Transitions Hub — Adulthood / day-program pathway (context, not a new entity)
- **URL:** `.../transitions-hub/adulthood` — LOADED-OK. Contact `transition.strategy@yrdsb.ca`.
- Names the day-program referral network — **Community Living York South · Community Living Central
  York · Kerry's Place · Children's Treatment Network · Your Support Services Network (YSSN)** — all
  already carried. **No new entity**, but a useful quoted fact for a row:
  *"Families are encouraged to connect with the DSO around age 16 so that needed supports are ready as
  students move toward adult services or a day program"*, and the school-side role is the
  **Work Experience Transition Coordinator (WETC)**, reached through the SERT.
- Also names two board work programs: **Work Experience Program (WEP)** and **Pathways to Employment
  and Applied Knowledge (PEAK)**.

---

## A2 — CONDITION-SPECIFIC PARENT/FAMILY ASSOCIATIONS (my lane)

Sub-agent B covers the extension list (CP · spina bifida · muscular dystrophy · MS · ALS · Tourette ·
FASD · rare disease) and writes to `10_sub_b_conditions.md`; read that file alongside this one.

### A2-1 ⭐⭐ Down Syndrome Association of York Region (DSAYR) — **the critic's F2, CURRENCY NOW SETTLED**
- **What it is:** the York Region parent/self-advocate/educator association for Down syndrome.
- **Who runs it:** DSAYR — registered charity, **Charitable Registration Number 891560971 RR 0001**
  (published in its own site footer — an independently checkable identifier the critic did not have).
- **Catchment:** York Region (name; Richmond Hill PO box; holds the YRDSB SEAC York seat).
- **Disability hook — QUOTED from dsayr.ca:** *"We are a group of parents, individuals with Down
  syndrome, educators and community support professionals who firmly believe in the inherent equality
  of people with Down syndrome."* Membership prose: *"When faced with a new situation, such as having
  a child with Down syndrome, it is important to get first-hand, real-life information and experiences
  from families who have lived it."* Condition-gated, all ages, family-and-individual.
- **Ages:** not age-gated on its own prose.
- **Cost:** membership-based; fee not published → phone/email.
- **How to apply:** `https://dsayr.ca/join-our-community/` (membership registration).
- **URLs:** `https://dsayr.ca/` — LOADED-OK (200, 226 KB) · `https://dsayr.ca/programs/` — LOADED-OK
  (200) · `https://dsayr.ca/wp-json/wp/v2/posts` — **LOADED-OK (200, 7 dated posts)** ·
  `https://dsayr.ca/wp-json/tribe/events/v1/events` — LOADED-OK, **total 0** (the events plugin is
  empty; this, not dormancy, is what blanks the front-page tile).
- **Contact:** 416-410-DOWN / 416-410-3696 · 1-800-649-DOWN (1-800-649-3639) · info@dsayr.ca ·
  P.O. Box 2063, Station B, Richmond Hill, ON L4E 1A3 (own site + YRDSB SEAC roster, which
  independently republishes the PO box and toll-free number).
- **CURRENCY EVIDENCE — the critic's one open test, now closed:** the WordPress posts API returns
  dated posts through **2026-06-06 "21st Annual DSARY Summer Picnic"**, plus **2026-02-21 "Winterfest
  Bowling"**, **2025-10-26 "21st Annual Buddy Walk"**, **2025-10-02 "AGM and Speaker Night"**,
  2025-06-07 summer picnic, 2025-03-21 "World Down Syndrome Day in York Region". An AGM plus a 21st
  annual walk plus a 2026 picnic is a running organisation. Second, independent: it sits on the
  **YRDSB SEAC roster updated 2026-08-10**.
- **Confidence:** HIGH. **All six tests now pass.** The only remaining unknown is the membership fee.
- **New?** YES. **Precedent: Antonio already carries `loc_halton_down_syndrome` (Halton Down Syndrome
  Association) — DSAYR is the identical row shape for York.**

### A2-2 ⭐⭐ Learning Disabilities Association of York-Simcoe (LDAYS) — NOT IN ANY FINDER FILE, NOT IN THE CRITIC'S LEADS
- **What it is:** a 50-year-old charitable association delivering tutoring, skill-building camps,
  transition groups, counselling, advocacy, educational presentations and — new — psychoeducational
  and adult ADHD assessments, for people with learning disabilities and/or ADHD and their families.
- **Who runs it:** Learning Disabilities Association of York-Simcoe (formerly **Learning Disabilities
  Association of York Region / LDAYR**) — *"a charitable non-profit organization which was established
  in 1976"* (own About page). Its Executive Director chairs, and its rep **Lynn Ziraldo is the CHAIR of
  YRDSB's SEAC**.
- **Catchment — QUOTED:** *"Positioning ourselves as a leader and advocate for all individuals with
  Learning Disabilities and/or ADHD as well as their families **across York-Simcoe**."* (Camps run in
  **Newmarket** and **Innisfil**; assessment ASD add-on is Barrie-only.)
- **Disability hook — QUOTED:** *"We assist children, youth and adults with Learning Disabilities
  and/or ADHD as well as their families."* And the definitional prose: *"Learning Disabilities are
  specific impairments and thus are distinct from intellectual disabilities."*
- **Ages:** children, youth AND adults (three published program streams).
- **Cost:** fee-for-service programs; **assessments explicitly NOT subsidised — quoted:** *"Please note
  that there are no current subsidies available, but many private insurance plans cover a portion.
  Please ask your provider."* Camp/tutoring prices not published on the pages I loaded → phone.
- **Programs (published):** Homework & Beyond · Skills Builders Adventure Camp (summer + spring break)
  · Summer Tutoring in Person · SoAR Mindful Transitions (Elementary and Secondary) · Skills Builders
  Adventure Club Groups · Tutoring Services · Strategies for Life Counselling Program · parenting
  seminars · Community Outreach · Educational Support · **Psychoeducational and Adult ADHD Assessments**
  (in partnership with Psychology Matters; ASD testing available only as a supplemental service at the
  Barrie office, extra fee).
- **How to apply:** `https://ldays.org/programs/`; assessments — *"contact Madison at (905)884-7933 x 8
  or by email at madison.alexandra@ldays.org"*; Speakers Bureau at (905) 884-7933 x 7.
- **URLs:** `https://ldays.org/` — LOADED-OK (200, 100 KB) · `https://ldays.org/programs/` — LOADED-OK ·
  `https://ldays.org/about-us/` — LOADED-OK · `https://ldays.org/psycoed-assesments-and-adhd-adult-assesments-now-available/` — LOADED-OK ·
  `https://ldays.org/children/` and `https://ldays.org/our-vision/` — **404 (guessed paths; the site's
  real structure is flat)** · **`https://ldayr.org/` — 200 BUT DOMAIN-SQUATTED: it serves a Turkish
  online-casino page. See the correction.**
- **Contact (from ldays.org's own footer, the authority):** **9030 Leslie Street, Unit 216, Richmond
  Hill, ON L4B 1G2** · (905) 884-7933 · toll free 1-866-705-3297 · fax (905) 770-9377 · info@ldays.org.
  ⚠ **ADDRESS CONFLICT:** BOTH YRDSB pages publish *"9040 Leslie Street, Unit/Suite 208, Richmond Hill
  L4B 3M4"*. The org's own site wins; flag for the verifier.
- **Currency evidence:** dated events on its own calendar — **Summer Camp (Innisfil) Aug 20 2026;
  Summer Camp (Newmarket) Aug 24 and Aug 25 2026**; *"LDAYS is turning 50 years! Join us on August
  26th, 2026"* at Loyal True Blue & Orange Home, 11181 Yonge Street, Richmond Hill L4S 1L2, 4–7 PM;
  blog archive runs continuously through **August 2026**; Plugged In Podcast episode 7. (Note the
  footer still says "© 2022" — a stale footer, contradicted by the live 2026 content; do NOT read the
  footer as a currency signal.)
- **Confidence:** HIGH. All six tests pass.
- **Modality + provenance:** the YRDSB SEAC roster (as "Learning Disabilities Association of
  York-Simcoe") AND the YRDSB community-supports directory (as "The Learning Disabilities Association
  of York Region"), then the org's own site.
- **New?** YES — and **new to the whole sweep**: `LDAYS` appears only in `08_sub_a_grants.md` as a
  grant-list name, and the critic's leads do not include it.
- **Why it matters twice:** (1) **Precedent — Antonio carries `loc_centre_diverse_learners`, the
  ex-Learning Disabilities Association of Halton-Hamilton, for Halton.** LDAYS is the identical shape
  for York. (2) It is a **local psychoeducational-assessment route**, which is the project's named
  highest-leverage clinical-paperwork wedge.

### A2-3 Ontario Parents of Visually Impaired Children (OPVIC) — provincial family association holding York's SEAC seat
- **What it is:** an all-volunteer, free-membership parent/family association for children and youth
  with any degree of vision loss.
- **Who runs it:** OPVIC — registered charity, **Charitable # 0011928-5872RR0001**; **formerly known
  as "Views for the Visually Impaired" / "Views"** (quoted from its own home page — carry the alias).
- **Catchment — QUOTED:** *"…the parent, guardian or family member of a child or youth who is blind,
  has low vision, is deafblind, or who has vision loss and other disabilities **anywhere in Ontario**"* —
  **province-wide, NOT York-specific.** Its York tie is the YRDSB SEAC seat.
- **Disability hook — QUOTED (this is the eligibility prose):** *"Are you the parent, guardian or
  family member of a child or youth who is blind, has low vision, is deafblind, or who has vision loss
  and other disabilities anywhere in Ontario? … We are a friendly, supportive, informal, grass roots
  organization of parents, family members and guardians of children with any amount of vision loss."*
- **Ages:** children and youth (no numeric bound published).
- **Cost — QUOTED:** *"We are volunteer and non-profit. **Membership is free.**"*
- **What it does — QUOTED:** connects parents; *"free educational programs"* delivered *"over the
  internet or by phone"* — *"We have partnered with CNIB (Canadian National Institute for the Blind)
  to provide these educational programs"*; advocacy *"to the Ontario Government and local school
  boards"*; also runs *"Short Term Programs @ W. Ross MacDonald"*.
- **URLs:** `https://opvic.ca/` — LOADED-OK (200, 58 KB) · `https://opvic.ca/seac/` — LOADED-OK (200, 70 KB).
- **Contact:** PO Box 298, Oil Springs, ON **N0N 1P0** · 519-616-4397 (from the YRDSB SEAC roster,
  which is an independent source for it).
- **Currency evidence:** *"© 2026 OPVIC"*; the SEAC seat on the roster updated 2026-08-10.
- **Confidence:** HIGH on the entity and its eligibility; **the York SEAC representative is listed as
  "TBD"** — the SEAT is current, a named York rep is not.
- **⚠ DISTINCTION THE TASK ASKED FOR:** OPVIC is a **FAMILY/PARENT association** — peer connection,
  free education, advocacy. It is NOT a service program. It is **distinct from the Tri-Regional
  Blind/Low Vision service programs finder 04 found**, which deliver itinerant/direct professional
  service to the student. A family can use both, and one does not substitute for the other.
- **Disposition note:** **Oil Springs is Lambton County (N0N postal), not York.** OPVIC is a
  PROVINCIAL body with an Ontario-wide catchment — it is in scope under the finder-brief rule for
  bodies serving the area from outside it, but it is a **provincial row, not a York-local row.**
- **New?** YES to Antonio; the critic surfaced it as a lead and I worked it to the bar.

### A2-4 VOICE for Deaf and Hard of Hearing Children — provincial; **York SEAC seat exists, no York chapter**
- **What it is:** a provincial parent/family membership organisation for children who are deaf or hard
  of hearing, focused on advocacy, family support and public education (listening-and-spoken-language /
  AVT orientation).
- **Who runs it:** VOICE for Children who are Deaf and Hard of Hearing — **Charity # 123609364 RR 0001**.
- **Catchment:** Ontario-wide plus a Saskatchewan chapter. **⚠ VERIFIED ABSENCE, METHOD NAMED:** I
  loaded the org's own **Chapters** page and transcribed the complete list — *Hamilton, Halton, Niagara,
  Peel (HHNP) · London · Saskatchewan · Near North (Vacant) · Ottawa · Toronto · Thunder Bay (Vacant) ·
  Waterloo/Wellington (Vacant)*. **There is NO York chapter.** The page even invites one:
  *"Don't live in one of the above regions? Consider starting your own chapter!"*
- **Disability hook — QUOTED:** *"VOICE is an organization that develops and implements programs and
  services encompassing advocacy, family support, and public education. VOICE has connected hundreds of
  parents and families of children with hearing loss…"*; member benefits are for *"children who are
  deaf or hard of hearing."*
- **Ages:** children, teens, early years, plus parents/educators streams.
- **Cost:** membership-based (paid; "attend these events at a reduced cost" as a member).
- **URLs:** `https://voicefordeafkids.com/` — LOADED-OK (200) · `https://voicefordeafkids.com/chapters` — LOADED-OK (200).
- **Contact:** 478 Dundas St. West, P.O. Box 30045, Oakville, ON **L6H 6Y3** · admin@voicefordeafkids.com
  · 1-866-779-5144 (the phone comes from the YRDSB SEAC roster; the org's own contact block says
  *"Please email us and we will respond with email or a call back if requested"*).
- **Currency evidence:** *"2026 VOICE Camp Early Bird Registration extended to August 14th"*; a
  **July 29, 2026** virtual parent meet-up; "Dress Loud Day 2026"; VOICE 2025 conference on demand.
  Strong.
- **Confidence:** HIGH on the entity and its currency; **LOW that it is a YORK-LOCAL body.**
- **⚠ DISTINCTION THE TASK ASKED FOR:** VOICE is a **FAMILY association** (parent connection, camp,
  conference, advocacy, SEAC representation). It is **distinct from the Tri-Regional Deaf/Hard-of-
  Hearing service programs finder 04 found** and from **A1-2, YRDSB's own Preschool Home Visiting
  Program**, which is the board-delivered professional service for the same children.
- **Disposition:** Oakville is **Halton (L6H)**, not York; there is no York chapter and the York SEAC
  representative is **"TBD"**. This is a PROVINCIAL body — a provincial-census candidate, **not** a
  York-local row. **This partially refutes the critic's framing** that VOICE "holds a current YRDSB
  SEAC seat" — the seat is allocated, the representative is vacant.

### A2-5 Association for Bright Children of Ontario — York Region North / York Region South — **OUT OF SCOPE**
- **What it is:** an all-volunteer provincial charity for parents of gifted children, with two York
  chapter seats on YRDSB's SEAC.
- **Scope prose — QUOTED from abcontario.ca:** *"The Association for Bright Children of Ontario … is
  an all-volunteer, provincially incorporated registered charity … **dedicated to providing
  information, advocacy and support to parents of bright and gifted children and adolescents** through
  networking, an annual conference and local workshops."*
- **York chapter page in full — QUOTED:** *"The York chapter of ABC Ontario is currently seeking more
  local volunteers! If you are interested in volunteering, taking on a leadership role or getting in
  touch with other families and educators in the York region, please contact us at [JS-obfuscated
  email]."* **That is the entire page. No programs, no intake, no contact that renders without
  JavaScript.**
- **URLs:** `https://abcontario.ca/` — LOADED-OK (200) · `https://abcontario.ca/chapters/york/` —
  LOADED-OK (200) but content-thin; **the chapter's email is JS-obfuscated ("This email address is
  being protected from spambots") — JS-only contact.** The SEAC roster does publish working addresses:
  `abcyorknorth@abcontario.ca` and `abcyorksouth@abcontario.ca`, c/o 4 Simpson Road, Bolton, ON L7E 1G9.
- **⚠ M-postal-style geography check:** **Bolton, L7E, is in Caledon (Peel Region), not York.** The
  two "York Region" chapters publish a Peel care-of address.
- **DISPOSITION — OUT-OF-SCOPE.** Read against the task's own warning and Antonio's
  disability-relevance inclusion rule: **the eligibility prose gates on giftedness, not on disability.**
  Nothing on the provincial site or the York chapter page mentions learning disability, twice-
  exceptionality, ADHD or any disability. **Honest caveat for the record:** giftedness IS a Ministry of
  Education *exceptionality* (Intellectual — Giftedness) under Reg. 181/98, which is why ABC holds SEAC
  seats — so a verifier could argue an IPRC hook. I am not making that argument: the org's own
  eligibility prose has no disability gate, and a family whose child has an LD is served by **LDAYS
  (A2-2)**, not ABC.
- **Currency evidence:** provincial news items dated March/April 2026; **the York chapter's only
  published state is "seeking more local volunteers"** — no evidence of local activity.
- **New?** N/A — this closes two of the critic's four leads as non-candidates, with the reason on record.
