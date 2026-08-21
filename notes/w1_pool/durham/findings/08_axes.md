# Durham — modality `08_axes` — FINDINGS (in progress)

Agent: **Opus (claude-opus-5)**, parent. Modality = the assigned sweep of ALL EIGHTEEN standing
category axes (`notes/w1_pool/00_category_axes.md`). Started 2026-08-21.

Sub-agents declared (both **Opus / claude-opus-5**, model named explicitly on the spawn, one
level deep, neither permitted to spawn further):
- **`08_axes_sub_stigma`** — axes: sexuality & relationships · justice involvement · DTC/RDSP
  help · food security with a disability hook · service dogs · hospice-palliative under 65.
- **`08_axes_sub_franco`** — axes: francophone · EarlyON specialized developmental streams ·
  epilepsy & condition associations · home-delivered meals · volunteer transport · adapted sport
  and recreation.
- **Parent (this file)** — axes: Indigenous-specific services · the fee-for-service agency layer ·
  SEAC rosters (one level DEEPER into the member associations `06_snowball_sub_seac` named) ·
  emergency-services registries · military-family / MFRC · institutions as provider surfaces.

STATUS: written early per finder brief §"Working rules"; re-saved as the sweep proceeds.

---
# AXIS 1 — INDIGENOUS-SPECIFIC SERVICES  → **CANDIDATES (4) + one catchment EDIT + one grain-named absence**

## The structural fact the axis exists to catch, settled for Durham
**Scugog Island First Nation is in-area** (Mississaugas of Scugog Island First Nation, MSIFN,
**22521 Island Rd, Port Perry, ON L9L 1B6** — address off its own `about-us` page footer,
LOADED-OK). ⚠ **The trap did NOT resolve the way the axis text predicts, and I could not settle
it from open sources — see the absence in §1.5.** Phase A's "Durham Region delivers OW" is
therefore *unverified*, not *refuted*, for MSIFN members.

### ⚠ MSIFN's own web estate — a NEW failure mode worth recording
- `https://msifn.ca/` and `https://www.msifn.ca/` → **HTTP 000, zero bytes, connection never
  completes** (curl `--compressed`, 25s and 30s timeouts). `https://r.jina.ai/https://msifn.ca/`
  → **422 `TimeoutError: page.goto: Timeout 15000ms exceeded`**. Two independent fetchers fail at
  the origin → per the brief this is recorded as **host unreachable from datacentre egress, NOT
  as a dead band**.
- **The live First Nation site is a DIFFERENT DOMAIN: `https://scugogfirstnation.com/` — HTTP 200,
  57,243 bytes, real body.** Anyone probing only `msifn.ca` (the name the indexes use) records a
  dead First Nation. It is not dead; it moved domain.
- ⚠ **`https://scugogfirstnation.com/sitemap.xml` returns HTTP 200 with the HOMEPAGE body** — a
  catch-all route, i.e. a soft-404 that reads as a successful sitemap fetch. Enumerated instead
  from `href` extraction on `/`: 9 real pages — `/about-us/ /origin-and-history/
  /chief-and-council/ /employment/ /partnerships/ /membership/ /resources/ /contact/ /login-now/`
  plus `/minogi-energy-developments/ /consultation/ /maadaookii-committee/ /terms/`.
- **The public site publishes NO health, social-services or disability programme list.** Its
  service layer sits behind `/login-now/` (member portal). `/resources/` LOADED-OK (72,645 bytes)
  is culture/treaties/truth-and-reconciliation links only. `/membership/` LOADED-OK (67,398 bytes)
  is Indian-status registration only.

### A1. Métis Nation of Ontario — **Whitby office** (a physical MNO service office IN Durham)
- **What it is:** MNO's Durham-area service office — the local delivery point for MNO's
  provincially-funded health, early-years and wellness programmes.
- **Who runs it:** Métis Nation of Ontario (Indigenous government / charity tier), co-located with
  the MNO **Oshawa and Durham Region Métis Council** (chartered 2004).
- **Which municipality:** **Whitby** (office), serving the MNO Oshawa & Durham Region community.
- **Catchment (source's words):** MNO council page — *"MNO Oshawa and Durham Region Métis
  Council … We are a Métis Nation of Ontario (MNO) Charter Community Council created in 2004."*
- **Disability hook (quoted, from the centraleasthealthline organisation record):** programmes
  *"focus on: healthy parenting · early childhood development · **chronic disease management** ·
  healthy aging · **independent living** · prevention of addictions · problem gambling · mental
  wellness"*, and *"Whitby office offers **family wellness program and healthy babies/healthy
  children program**."* HBHC is Ontario's targeted early-child-development screening stream.
- **Ages:** not age-capped on the record; HBHC is prenatal–6.
- **Cost:** not published (MNO direct-benefit programmes are free to MNO citizens).
- **How to apply:** ONE MNO **1-800-263-4889 ext 7**; named local staff below.
- **URLs:** `https://www.centraleasthealthline.ca/displayservice.aspx?id=171991` — **LOADED-OK**
  (70,359 bytes, full record read) · `https://www.metisnation.org/community-councils/oshawa-and-durham-region-metis-council/`
  — **LOADED-OK** · `https://www.metisnation.org/` — LOADED-OK.
- **Contact:** **209 Dundas St E, Unit 106, Whitby, ON L1N 7H8** · *"Wheelchair Accessible …
  Access ramp from Green St"* · Mon–Fri 8:30–4:30 · **Caitlyn Morris**, Métis Healthy Babies
  Healthy Children Program Coordinator, **705-875-0452**, `caitlynm@metisnation.org` ·
  **Helen Giacchetta**, ODRMC President, **416-453-1052**, `oshawadurhammetiscouncil@gmail.com`
  (all off the healthline record + the MNO council page; the council page independently confirms
  the same Whitby street address).
- **Currency evidence:** MNO council page `modified` **2025-10-03** (WP REST); MNO site footer
  *"© 2026 Métis Nation of Ontario"*; the healthline record carries live staffed hours.
- **Confidence:** **HIGH** — two independent first-party sources agree on the address.
- **Modality/provenance:** axis sweep → `metisnation.org` `wp-json/wp/v2/pages?search=durham` →
  council page → healthline organisation record (211 not used).
- **Already carried?** `grep -i 'metis' data/*.csv` → only `prog_mno_community_support_services_simcoe`
  (Midland). **No MNO body or office in Durham is carried. NEW.**

### A2. ⭐ MNO **ELCC Developmental Resource Consultant Program** — the strongest find on this axis
- **What it is:** A free navigation-and-advocacy service that sits beside a Métis child's child
  care/early-years placement and brings parents, educators and clinicians together around the
  child's developmental needs.
- **Who runs it:** Métis Nation of Ontario, Education & Training branch. Ontario-wide, so a
  Durham family reaches it through the Whitby office / the DRC team.
- **Catchment (source's words):** *"The Program is offered Ontario wide."*
- **Disability hook — VERBATIM, and it is explicit, not inferred:** the programme is for children
  and families *"experiencing issues or challenges in the following areas: **Developmental needs**
  · Accessing Educational Resources · Social isolation · **Individual Education Planning** ·
  **Behavioural Planning** · **Specialized placement for children with exceptionalities** ·
  **Mental health or learning disabilities** · Communications within early years' settings."*
  Also: *"provide support to Métis children … through providing advocacy and navigation services
  for families to **recognize learning barriers** and seek support."*
- **⚠ AN INTERNAL CONTRADICTION ON THE PAGE, worth carrying as a caveat:** the opening sentence
  says *"support to Métis children **0-12** years"*; the eligibility block says *"Applicants must
  have a child aged **0-8** in need of support."* **Both on the same page.** Do not resolve it
  from one side — ask the DRC team.
- **Eligibility read for EXCLUSIONS as well as inclusion:** *"One parent/guardian **or child** must
  be an MNO Citizen"* — so a non-citizen parent with a citizen child qualifies. And the page
  explicitly disclaims a diagnosis gate: *"Support is available if there are clear educational
  challenges, **as well as if there are no specific needs**. All are welcome!"*
- **Cost:** free (MNO direct-benefit programme).
- **How to apply:** email **`DRCsupport@metisnation.org`**. A "One Application for MNO ELCC
  Programs and Services" exists as a sibling page.
- **URLs:** `https://www.metisnation.org/programs-and-services/education-training/early-learning-and-child-care/elcc-developmental-resource-consultant/`
  — **LOADED-OK** (102,150 bytes, full body read).
- **Currency evidence:** WP REST `modified` **2026-05-28**; page advertises the **2025/26 Early
  Learning Workshops** schedule.
- **Confidence:** **HIGH.**
- **Already carried?** **NEW.** Nothing in `data/` and no mention in any of the six prior Durham
  finder files (`grep -ril 'metis' notes/w1_pool/durham/findings/` → 3 hits, all in
  `02_211index*`, none about this programme). ⚠ **This is exactly the "we carry the body ≠ we
  carry what it does" case** — we carry ONE MNO programme (Simcoe CSS) and none of its siblings.

### A3. MNO **Developmental Services and Support Program** — a SECOND, distinct early-intervention programme
- **What it is:** MNO's early-intervention clinical-access programme, sitting beside the DRC.
- **Disability hook (quoted from the DRC page, which carries its blurb):** *"The Métis Nation of
  Ontario (MNO) recognizes that the early years are critical to a child's development. **Access to
  early intervention services** supports children in achieving appropriate developmental
  milestones and improved educational outcomes. The Developmental Services and Support Program is
  intended to support Métis children's needs and enhance access to **evidence-informed clinical
  services** and early [intervention]."*
- **URLs:** blurb read on the DRC page (**LOADED-OK**). Its own page is listed in the site's
  Education & Training nav but the guessed path
  `…/early-learning-and-child-care/developmental-services-and-support-program/` **ERRORED (no
  body returned)** — ⚠ **the child URL is UNRESOLVED and a verifier must find it before this
  ships.** Flagged as such rather than passed off as loaded.
- **Confidence:** **MEDIUM** — programme existence and hook are first-party and quoted; its own
  page was not reached.
- **Already carried?** NEW.

### A4. **EDIT candidate — `prog_mno_community_support_services_simcoe` is scoped too narrowly**
- **What we carry:** a Midland/Simcoe-scoped MNO Community Support Services row.
- **What the source says (quote the other side, per the corrections rule):** MNO's own CSS page —
  *"The Métis Nation of Ontario (MNO) is pleased to offer the Community Support Services Program
  (CSS). The Program is **funded by the province of Ontario**… The CSS Program is available to
  **all Indigenous people** who wish to access our services."* and *"The following support
  services are available to help Métis and other Indigenous people **across Ontario** continue to
  live full and independent lives in their home communities."*
- **The Durham leg specifically:** the CSS **Supervisor** named on that page is **Caitlyn Morris,
  437-449-3112, `caitlynm@metisnation.org`** — **the same named person the centraleasthealthline
  record lists as the Whitby office's programme coordinator.** That is a direct staffing link
  between the province-wide CSS programme and the Durham office.
- **Disability hooks inside CSS, quoted:** *"provides information, advocacy, and practical support
  that allows individuals to **remain in their homes** as long as possible … also helps to **ease
  the weight of care provided by informal caregivers**"* · **Medical Transportation** — *"transport
  clients to and from medical appointments … volunteer driver or a CSS coordinator … **mobility
  bus services**, regional bus services, Via Rail, Hope Air"* · **Caregiver Support Services** ·
  ⭐ *"CSS Coordinators can also provide support with **filling out forms, applying for Old Age
  Security, the Guaranteed Income Supplement, ODSP Forms**, and other such needs."*
- ⚠ **READ FOR EXCLUSION:** *"The Program's primary focus is to help people who are **elderly
  and/or chronically ill**."* Under-65 chronic illness is squarely in; a purely developmental
  disability is **not** the stated primary focus. Say so on the row.
- **This also lands on TWO other axes:** the ODSP-form help is a real hit on **DTC/RDSP help**,
  and the volunteer-driver + medical-transport service is a real hit on **volunteer transport**
  (both assigned to my sub-agents; recorded here so neither axis reads blank because the
  programme's owner is Indigenous rather than mainstream).
- **URLs:** `https://www.metisnation.org/programs-and-services/healing-wellness/community-support-services-program/`
  — **LOADED-OK** (129,413 bytes). **Currency:** WP REST `modified` **2026-07-23**.
- **Confidence:** HIGH that CSS is province-wide and disability-hooked; **MEDIUM** that a Durham
  CSS *site* exists — the healthline Whitby record names only HBHC + family wellness, and MNO
  publishes no site list. The staffing overlap is strong evidence, not proof. **Verifier: one
  phone call to 437-449-3112 settles it.**

## §1.5 — VERIFIED ABSENCE (one) and an UNSETTLED question (one), both grain-named

### ABSENCE — **no Indigenous Friendship Centre is located in Durham Region**
- **Grain:** the OFIFC membership, province-wide — the register that defines the class.
- **Method:** own-site fetch of the register, not a search. `https://ofifc.org/friendship-centres/`
  → **HTTP 200, 1,055,524 bytes after render, real body**; `https://ofifc.org/wp-json/wp/v2/pages?per_page=100`
  → **HTTP 200**, complete 53-page site enumeration.
- **What I actually established, stated honestly:** the WP page enumeration contains **no
  Durham/Oshawa/Whitby/Pickering/Ajax/Scugog/Uxbridge/Clarington/Brock/Port Perry/Bowmanville
  page**, and a keyword scan of the rendered `friendship-centres` body for all ten place names
  returned **zero hits**. ⚠ **BUT the centre roster itself renders from a JS map** — my
  name-regex over the rendered text recovered only generic phrases, no individual centre names.
  So this is an absence at the grain of *"OFIFC publishes no Durham page and names no Durham
  municipality anywhere in its site's page tree"*, **not** at the grain of *"I enumerated all
  ~29 centres and none is in Durham."* Downgrade accordingly.
- ⭐ **"No programme keyed to disability" vs "no help available" — the distinction that matters
  here:** an urban Indigenous family in Durham is **not** without a door. The **MNO Whitby
  office** (A1) is a staffed, wheelchair-accessible physical office in the region, and
  `06_snowball_sub_seac` already established that **Dnaagdawenmag Binnoojiiyag Child & Family
  Services names "Scugog Island" as one of its nine member communities** — which is the Jordan's
  Principle door. **The absence is of the friendship-centre INSTITUTION, not of Indigenous
  service.**

### ⚠ UNSETTLED — **does MSIFN administer its own social assistance?** (the axis's headline trap)
- **Why it is unsettled and not an absence:** MSIFN's public site publishes no social-services
  page at all (its service layer is behind `/login-now/`), its `msifn.ca` domain is unreachable
  from here, and **the one instrument that would settle it — a 211/index agency record enumerating
  the band's programmes — is the instrument the owner has withdrawn.** A WebSearch returned six
  hits and **five of the six were 211 hosts** (`211north.ca/record/69808775`,
  `211ontario.ca/service/69808775/…`), i.e. the answer is sitting in the banned index.
- **What I could establish first-party:** `https://www.centraleasthealthline.ca/displayservice.aspx?id=191777`
  exists as an *"MSIFN — Economic Development"* record, so the healthline carries MSIFN but
  **classified under economic development, not social assistance.**
- **The cheapest next step for a verifier:** MSIFN administration, **905-985-3337**,
  `info@scugogfirstnation.com` (both published on `scugogfirstnation.com/contact/`), or the
  **Ogemawahj Tribal Council** (`ogemawahj.on.ca`), of which MSIFN is a member — tribal councils
  publish their members' programme delivery. **Do NOT ship "Durham Region delivers OW to everyone
  in Durham" until this is answered.**

---
# AXIS 4 — THE FEE-FOR-SERVICE AGENCY LAYER → **CANDIDATES (3) + one STALE-SURFACE warning**

**What was already done, so I did not repeat it:** `04_provlocal` had already worked the
respite-brokerage leg to a high standard — the `respiteservices.com` **shutdown notice (effective
1 April 2025, Geneva Centre ending its host role)**, Durham's host agency **Durham Family
Resources / DAFRS** (Sandy Ciarlariello, `sciarlariello@dafrs.com`), the successor
**`bridges` / bridgesandconnections.com**, **Participation House Durham's published
Fee-for-Service model**, and **CLAPW's published Passport brokerage fees**. I re-read that file
first and went to the **SELLERS** instead — the ABA/behaviour/therapy vendors families actually
buy from, which is the half of the axis nobody had swept.

### B1. Sunshine Learning Centre Inc. — a full private clinical stack, two Durham sites
- **What it is:** a private ABA/IBI clinic that also sells speech, OT, psychotherapy,
  psychoeducational assessment, behaviour consultation and a life-skills programme.
- **Who runs it:** Sunshine Learning Centre Inc. (private clinic tier — the fee-for-service layer
  this axis exists to catch).
- **Which municipalities:** **Ajax** and **Whitby** — two published addresses.
- **Catchment (source's words):** *"Located in Ajax and Whitby."*
- **Disability hook (quoted):** *"ABA/IBI THERAPY … especially for individuals with autism"* ·
  *"Our group programs offer **children with autism (ages 7-17)** an opportunity to learn skills
  related to emotional regulation…"* · *"BEHAVIOUR CONSULTATION … to coach individuals working
  with **disabilities**"* · *"PSYCHOEDUCATIONAL ASSESSMENTS — in collaboration with **The PsychoEd
  Clinic** … help identify academic challenges, **learning disabilities, and/or ADHD**"* ·
  *"LIFE SKILLS … empower **neurodivergent** individuals … bus riding, shopping, cooking,
  managing schedules, self-advocacy, creating resumes"*.
- **Ages:** group programmes **7–17**; life skills *"teens and young adults"*; ABA not age-stated.
- **Cost:** ⚠ **NOT PUBLISHED — no fee schedule, no rate card, and no explicit statement that it
  bills OAP, Passport or SSAH.** Say so on the row rather than assuming.
- **How to apply:** a **published waitlist form** (`/waitlist`) — itself the operational fact a
  family needs.
- **URLs:** `https://www.sunshinelearningcentre.com/` — **LOADED-OK** (22,459 bytes, real body).
- **Contact:** **504 Kingston Road West, Ajax, ON L1T 3A3** · **24 Baldwin St, Whitby, ON L1M 1A2**
  (both printed in the site footer).
- **Currency evidence:** a live `/waitlist` route and an active `Join Our Team` hiring page.
  ⚠ **Weakest leg — no date on the page.**
- **Independently verifiable (test 1):** yes — named by `durham-autism.org`'s services list as
  *"Sunshine Learning Centre Inc – Durham Region … ABA therapy, respite care, tutoring, and life
  skills programs"*, i.e. a third party attests **respite** which the clinic's own site no longer
  advertises. ⚠ **A difference worth a verifier's phone call, not a row claim.**
- **Confidence:** **MEDIUM-HIGH** for existence and services; **LOW** for cost and funding routes.
- **Already carried?** `grep -i` on `data/` → no hit. Not in any prior Durham finder file. **NEW.**

### B2. ABA Kids (by KidsClinic) — OAP-approved, and its PARENT is the more valuable half
- **What it is:** an OAP-approved ABA provider operating out of an Ajax clinic, and an affiliate
  of **KidsClinic**, a long-standing Durham **developmental-paediatrics** practice.
- **Which municipalities (source's words):** *"Empowering Your Child's Journey with OAP-Approved
  ABA Therapy Across **Ajax, Pickering, Whitby, Oshawa, Clarington**, Oakville, Milton &
  Burlington"* — five of Durham's eight, plus a Halton leg. ⚠ **Brock, Scugog and Uxbridge are
  NOT named** — the rural three are outside its stated service area, which is the recurring
  Durham shape and worth recording.
- **Disability hook (quoted):** *"As an **OAP-approved provider**, our clinical approach is rooted
  in the latest research"* — OAP approval is itself the disability gate (autism diagnosis).
- ⭐ **The find inside the find — the parent practice:** *"For over 25 years, families across the
  Durham Region have trusted **KidsClinic** as their cornerstone of paediatric care. Founded by
  **Dr. Sohail Khattak**, KidsClinic established the medical foundation that ABA Kids now builds
  upon. Whether you're seeking **developmental paediatrics**, medical consultations, or our
  expanded ABA services…"* **A named local developmental-paediatrics practice is a genuinely
  scarce Durham asset** — developmental-paediatric assessment is the bottleneck in front of OAP,
  the DTC and school IEPs alike. **Follow-up for a verifier: enumerate `kidsclinic`'s own site
  (referral route, whether OHIP-billed, waitlist).**
- **Cost:** not published; *"Book a Consultation"* is the route.
- **URLs:** `https://abakids.ca/` — **LOADED-OK** (77,898 bytes).
- **Contact:** **300 Rossland Rd E, Suite 301, Ajax, ON L1Z 0M1** (site footer).
- **Currency evidence:** site footer **"© 2026 ABA Kids"** — a current-year first-party date.
- **Confidence:** **MEDIUM-HIGH.** **Already carried?** No hit in `data/` or any prior file. **NEW.**

### B3. Nexus ABA Therapy — the IN-HOME variant, and the only one naming the rural municipalities
- **What it is:** a home-based OAP service provider selling ABA, speech and OT **in the family's
  home** rather than in a clinic — the delivery model that matters where there is no clinic.
- **Which municipalities:** publishes per-municipality Durham pages (`/location-oshawa-ontario/`,
  `/location-whitby-ontario/`, `/aba-therapy-in-ajax-ontario/`) and its service list names
  *"Oshawa, Whitby, Pickering, Ajax, **Bowmanville** and **New Castle**"* — i.e. it reaches into
  **Clarington**, which most clinic-based providers do not.
- **Disability hook:** *"an Ontario Autism Program (OAP) Service Provider offering home-based ABA
  therapy, speech therapy, and occupational therapy for children with autism."*
- **URLs:** `https://nexusabatherapy.com/location-oshawa-ontario/` · `/location-whitby-ontario/` ·
  `/aba-therapy-in-ajax-ontario/` — ⚠ **NOT INDIVIDUALLY LOADED BY ME.** Surfaced from search
  result snippets only. **Confidence: LOW-MEDIUM, explicitly a LEAD not a find** — it fails the
  brief's test 2 (every URL loaded, parent and child) and I am not going to launder a snippet as a
  read. A verifier should load the three location pages and check for the per-municipality
  boilerplate-page pattern (a national ABA chain generating a page per town it will *travel* to is
  not the same as a presence).
- **Already carried?** No hit. **NEW as a lead.**

### ⚠ B4. A STALE SURFACE that will fool the next sweep — `durham-autism.org`
- `https://www.durham-autism.org/` and `/autism-services/` → **HTTP 200, 65,948 / 48,063 bytes,
  full real bodies.** It presents as *"Durham Region Autism Services — Advocate, Educate, Love and
  Accept"* with a curated **"Autism Services in Durham Region"** directory: 11 named local
  psychologists/therapists with addresses and phones, plus Kinark, Kerry's Place Oshawa, Sunshine
  Learning Centre, Precious Minds and Autism Ontario Durham.
- ⛔ **IT IS STALE, and the giveaways are in the content, not the status code.** Its support-group
  listings read *"next meeting: **November 28, 2014**"* and *"**November 11th, 2014**"*, it cites
  a **1-in-68** autism prevalence figure, and it links *"Autism Zeitgeist … Ontario government
  funded **Intensive Behavior Intervention (IBI)** program"* — **IBI as a standalone funded
  provincial programme ended with the OAP transition.** Its "Asperger's Syndrome" framing is
  pre-DSM-5.
- **Disposition:** **NOT a candidate, and flag it as a NEGATIVE ROW** — this is precisely the
  brief's *"program that had QUIETLY ENDED but still had a live-looking page."* Its clinician
  directory must **not** be harvested: eleven practitioner addresses last curated ~2014, three of
  which are in **Peterborough**, not Durham. **Method: content-date reading, not a status probe.**
- **The one durable fact it does yield:** **Autism Ontario – Durham Region, 850 King Street West,
  Unit 20, Oshawa** + `durham@autismontario.com` — which independently corroborates the Durham
  chapter address `06_snowball_sub_seac` reached from the DDSB SEAC roster. **Two independent
  sources, one address.**

---
# AXIS 13 — EMERGENCY-SERVICES REGISTRIES → **2 CANDIDATES (top-3 finds) + a grain-named absence + a routing DEFECT**

⭐ **This axis was a hole the earlier finders explicitly flagged and could not fill.** Three prior
files say the same thing in their own words: *"⚠ **NOT SWEPT: Durham Regional Police Service.**
DRPS is regional and outside my two-municipality scope; neither municipal site routes to a DRPS
registry. **Hand to the regional agent**"* and *"⚠ DRPS is regional and was outside my grain —
this absence must NOT be read as 'Durham has [no registry]'."* **I swept it. Durham has two.**

**The class is a standing pattern in `data/` and Durham was blank:** `grep` returns
`prog_hrps_vulnerable_person_registry` · `prog_yrp_vulnerable_person_registry` ·
`prog_yrp_project_lifesaver` · `prog_barrie_vulnerable_person_registry` ·
`prog_project_lifesaver_simcoe` · `prog_mississauga_vulnerable_person_registry` ·
`prog_brampton_vulnerable_persons_registry` · `prog_peel_police_vpr` ·
`prog_tps_vulnerable_person_registry` — **nine rows across five areas, zero for Durham.**

### C1. ⭐ **Autism Registry — Durham Regional Police Service** (I have not seen this as a SEPARATE registry in any carried area)
- **What it is:** a registry a guardian fills in so that responding officers already know how to
  communicate with, and what to expect at the home of, a specific autistic person.
- **Who runs it:** Durham Regional Police Service — **regional police tier**, serving all eight
  municipalities (DRPS is Durham's single police service; there is no municipal force).
- **Which municipalities:** **all eight** — Ajax, Brock, Clarington, Oshawa, Pickering, Scugog,
  Uxbridge, Whitby.
- **Disability hook — VERBATIM, and it is the whole programme:** *"This registry provides a
  platform for guardians to share information with police about **communicating with, attending a
  residence of, or dealing with an emergency involving an individual with Autism**."*
- **Ages:** not stated. **Cost:** **no fee is stated anywhere on the page** — ⚠ and per the task's
  warning that two PAID registries ($129.99/yr, $60/yr) turned up elsewhere in this wave, I looked
  for a fee and **found none**; DRPS's registries read as free, which is the norm for a police-run
  registry and is the opposite of the paid-vendor model. **State "no fee published", not "free".**
- **How to apply:** a "Click here to register a person with autism" button → see the ⚠ defect below.
- **URLs:** `https://www.drps.ca/online-services/online-reporting-and-registries/autism-registry/`
  — **LOADED-OK** (60,833 bytes, full body). Parent
  `https://www.drps.ca/online-services/online-reporting-and-registries/` — **LOADED-OK**.
- **Contact:** non-emergency **1-888-579-1520, press 0** (printed in the site header on every
  page); DRPS HQ **605 Rossland Rd E, Whitby, ON L1N 0B8**.
- **Currency evidence:** the page is in the **live `sitemap.xml` (886 URLs, fetched today)**, and
  sits in the current site's primary nav alongside the CAMSafe and Security Camera registries.
- **Confidence:** **HIGH** for existence and purpose; **MEDIUM** for the application route.
- **Modality/provenance:** axis sweep → `drps.ca/sitemap.xml` enumerated (886 `<loc>`) and filtered
  locally on `vulnerab|regist|autism|disab|lifesaver` — **no WebSearch spent.**
- **Already carried?** **NEW.** No DRPS row in `data/` at all.

### C2. ⭐ **Vulnerable Person Registry — Durham Regional Police Service**
- **What it is:** a photo-and-description record held in advance so police can start searching
  immediately if a person who is at risk of wandering goes missing.
- **Disability hook — VERBATIM:** *"This registry will ensure a photo and descriptive information
  is on file, allowing police too [sic] immediately coordinate search efforts and commence
  searching should the person go missing. This service will **compliment [sic] any registration
  done with the Alzheimer's Society or the Medic Alert Program**."*
  ⚠ **Quote it with the two typos intact** — they are in the source, and a verifier re-reading the
  page needs to match on the real text.
- ⭐ **The Medic Alert sentence is the load-bearing one for the PAID-REGISTRY question this axis
  was asked to test:** DRPS positions its own registry as a **free complement to** the paid
  MedicAlert product, not a substitute for it. **That is the exact cost distinction the task said
  is "the whole value of the row"** — a Durham family does not need to buy MedicAlert to be in the
  police registry, and the police page says so itself.
- **Same tier / municipalities / contact / currency as C1.**
- **URLs:** `…/vulnerable-person-registry/` — **LOADED-OK** (61,004 bytes).
- **Confidence:** **HIGH.** **Already carried?** **NEW.**

### ⚠⚠ C3. A ROUTING DEFECT — both registries point at the SAME generic form, and the destination is not a registry
This is the brief's *"check a routing page's DESTINATION, not that it 200s"* rule paying off.
- **Raw-HTML extraction** of the "Click here to register" anchors on **both** pages returns the
  **identical href**: `https://www.coplogic.ca/dors/startreport/118182700`. One report-type id,
  two different registries.
- **I loaded that destination.** It resolves to
  `https://www.coplogic.ca/dors/en/startreport;jsessionid=…?dynparam=…` — **HTTP 200, 1,964 bytes**,
  and the body is: *"LexisNexis Desk Officer Reporting System - Start Report … This is the starting
  page to file an **incident report**."* **The report-type parameter does not survive the redirect,
  so the family lands on a generic online crime-report start page with no visible registry form.**
- **Disposition:** record both registries as real (the police service publishes them in its own
  nav), but **the row must carry the phone route — 1-888-579-1520, press 0 — as the reliable way
  in**, and must not promise a working online form. ⚠ **Two possibilities I cannot separate from
  outside: (a) DORS presents a report-type picker after an interstitial, or (b) one of the two
  pages carries a copy-pasted link and that registry's form is unreachable.** A verifier settles
  it in a browser in one minute. **Do not resolve it from one side.**

### C4. VERIFIED ABSENCE — **no municipal FIRE service in Durham runs a vulnerable-person / special-needs registry**
- **Grain:** the **eight lower-tier municipalities' own websites**, fire-services and
  emergency-preparedness sections. NOT the Region, NOT DRPS (which is where the registries are).
- **Method: sitemap enumeration and local filtering — no search, no keyword guessing at the site
  search box.** Every one of the eight was enumerated and filtered on
  `vulnerab|registr|special-need|disab|accessib|lifesaver|medicalert|fire|emergency`:
  - Ajax — `sitemap.xml` is a **WordPress/Yoast sitemap INDEX**, so its 13 `<loc>` are sub-sitemaps,
    not pages. ⚠ **A naive read records "Ajax has 13 pages."** Followed through to
    `page-sitemap.xml` (**151 URLs**) and `az-services-sitemap.xml` (**64 URLs**). Fire hits:
    request-a-fire-truck, records search, **residential smoke/CO alarm inspection request**, public
    education. **No registry.**
  - Brock — 318 URLs. Fire hits: `farm-fire-safety` only. **No registry.**
  - Clarington — 752 URLs. Fire hits: emergency-preparedness, fire-safety, and
    **`/vulnerable-occupancies/`** — ⚠ **a FALSE FRIEND: "vulnerable occupancy" is the Ontario Fire
    Code term for care homes, retirement homes and group homes as BUILDINGS**, an operator
    compliance regime. It is **not** a registry a family joins. Anyone keyword-matching
    "vulnerable" records a Clarington registry that does not exist.
  - Oshawa — 757 URLs. **No registry** (but see C5 — Oshawa has the disability fire page).
  - Pickering — 685 URLs. **No registry.**
  - Scugog — 679 URLs. **No registry.**
  - Uxbridge — `sitemap.xml` is a **WebGuide sitemap INDEX with 2 entries**; followed through to
    `/sitemap-xml/pages` (**179 URLs**). Fire hits: emergency-planning, fire-and-life-safety
    education, station tours, fireworks, open-air burning. **No registry.**
  - Whitby — 847 URLs. **No registry.**
- **"No programme keyed to disability" vs "no help available" — the distinction, stated:** the
  municipal fire grain is **not** empty of disability help. **Oshawa Fire Services publishes a
  dedicated "People with Disabilities" fire-safety page** and delivers **Think Ahead** free home
  visits; **Ajax Fire** offers a free residential smoke/CO-alarm inspection to anyone who asks
  (a **universal service**, not an absence). What is absent is the *registry instrument* at the
  municipal-fire grain — **and it is absent because Durham puts it at the police grain instead.**

### C5. Two ADDITIONS to an already-recorded row (`01_municipal_clarosh_subagent`'s **Think Ahead**)
`06_snowball`/`01_municipal` already carry Think Ahead well. Two things they did not have:
1. ⭐ **A direct, published, pre-filled sign-up route:** the page's own anchor is
   `mailto:thinkahead@oshawa.ca?subject=I'd like to sign up for a **free THINK AHEAD home visit**`.
   **A dedicated programme mailbox — `thinkahead@oshawa.ca` — beats the Service Oshawa switchboard
   number the existing record carries**, and the word **"free"** is in Oshawa's own anchor text.
2. **It is a HOST-surface find, and it validates the task's own warning.** Think Ahead is
   *"Created by **Grandview Kids**"* (the page links `https://grandviewkids.ca/`) but it is
   published on a **municipal fire department's** page. Grandview's own site is not where a family
   finds it. **Sweep the hosts as well as the owners — measured again, here.**

### C6. **Text with 9-1-1 (T9-1-1)** — recorded as ROUTING KNOWLEDGE, not a Durham row
- Oshawa's *"Emergency Planning and Accessibility"* page (**LOADED-OK**) publishes it verbatim:
  *"For community members who are **deaf, deafened, hard of hearing or speech impaired**, during an
  emergency, Text with 9-1-1 provides 9-1-1 call centres with the ability to talk with you using
  text messaging. To use this service … **1. register for Text with 9-1-1 with your wireless
  service provider · 2. have a compatible cell phone.** Learn more and register at
  **textwith911.ca**."*
- **Disposition:** this is a **national** service registered through the carrier, so per the scope
  rule it is not a local candidate. ⚠ **But it is an in-population emergency service that requires
  ADVANCE registration and that families do not know exists**, and the local fact worth verifying
  is whether **Durham's 9-1-1 PSAP (run by DRPS Communications) is T9-1-1-enabled**. **Unsettled —
  I did not confirm the Durham PSAP's status.** Flagged rather than assumed.

---
---

# ⬛ ROUND 2 — the sweep RESUMED after a usage limit terminated round 1

Everything above this line is round 1 (parent: axes 1, 4, 13). A usage limit killed the parent
and **both** sub-agents mid-run; the files survived because the write-early rule held. This
section (a) closes the items round 1 flagged as unsettled, (b) folds in the two sub-agent files,
(c) sweeps the axes nobody reached, and (d) ends with **the eighteen-axis table**, which is the
critic's exit condition. Round-2 sub-agents are declared in `08_axes_hunt.md`.

---

# ⭐ CLOSING ROUND 1's OPEN ITEM — **is Durham's 9-1-1 PSAP T9-1-1-enabled?** (§C6)

Round 1 flagged this as *"Unsettled — I did not confirm the Durham PSAP's status"*, and it is the
sharpest item on the emergency-registries axis because **T9-1-1 requires ADVANCE registration with
your wireless carrier and families do not know it exists.**

## What I established, and it is a genuine two-sided conflict — so both sides are quoted

**Side 1 — the national operator says Ontario is covered.** `textwith911.ca` (run by the CWTA),
`/en/service-availability/`, read through `wp-json/wp/v2/pages/8` (**LOADED-OK**; the site's
complete page set is 30 pages, `x-wp-total: 30`, so this is an enumeration, not a sample):
> *"**Ontario** — Text with 9-1-1 is available **province-wide in Ontario, where Enhanced 9-1-1 is
> deployed and available**."*
⚠ **Currency is the weak leg on this side: the page's WP `modified` is 2023-04-11**, and the
qualifier *"where Enhanced 9-1-1 is deployed"* is doing real work — it is a conditional, not a
flat assertion. There is **no per-PSAP list for Ontario** on the site (only Alberta and BC have
municipality-level detail pages; I enumerated all 30 pages to establish that).

**Side 2 — DRPS's own dated release says texting is NOT available.** `drps.ca`
`/news/posts/durham-regional-police-service-launches-next-generation-9-1-1/` — **LOADED-OK**
(HTTP 200, 10,160 bytes, real body), dated **Jun 25, 2026 — two months before this sweep**:
> *"The Durham Regional Police Service (DRPS), **the primary public safety answering point
> (P-PSAP) for Durham Region**, is proud to announce the launch of Next Generation 9-1-1
> (NG9-1-1)… Residents are reminded that there is no change in how they contact 9-1-1 and that
> **voice calling is currently the only way to reach 9-1-1**. The new network is designed to
> support additional capabilities in the future, including **real-time text communication with
> emergency services**… **These features are not yet available and will be introduced in future
> phases.**"*
Also from the release, useful for the row's currency leg: *"The Ontario government has provided
**over $3.7 million since 2022** to support Durham Regional Police's transition to NG9-1-1"*, and
the CRTC deadline *"requiring all emergency services to adopt the network by the **end of March
2027**."*

## The disposition — **PARTIALLY SETTLED, and the residual is named**
The two statements are about **two different services** and are reconcilable, but I am not going
to launder my own reconciliation as evidence, so here is the split:
- **Legacy T9-1-1** (the deaf/deafened/hard-of-hearing/speech-impaired service) **begins with a
  voice call** — the caller dials 9-1-1, does not speak, and the call-taker's console shows a
  registration flag and switches to SMS. On that mechanism, DRPS's sentence *"voice calling is
  currently the only way to reach 9-1-1"* is **literally consistent with T9-1-1 being live**.
- **NG9-1-1 native real-time text** (no registration, text 9-1-1 directly) is **confirmed NOT
  live at Durham's PSAP** by DRPS's own dated release. That half is settled hard.

## ⚠⚠ THE FINDING THAT MATTERS MORE THAN THE ANSWER — **nobody in Durham publishes T9-1-1**
Method: enumeration, not keyword guessing.
- **`drps.ca/sitemap.xml` — LOADED-OK, 886 `<loc>`, filtered locally on
  `text|911|9-1-1|tty|deaf|hard-of-hearing|accessib|disab|special-need`.** Exactly four hits, and
  **not one is a T9-1-1 page**: a news item about nuisance 9-1-1 calls, the NG9-1-1 release, the
  `9-1-1 Communications` unit page, and `/accessibility/`. **DRPS publishes no T9-1-1 page.**
  (`drps.ca/search/?q=…` is a JS shell — 8,724 bytes for *every* query including a nonsense one —
  so the sitemap IS the enumeration here. Platform: Umbraco + GovStack, same stack as `lh.ca`.)
- **`durham.ca` — the Region's own `/living-here/emergency-services/when-to-call-911/`,
  `/living-here/accessibility/` and `/living-here/accessibility/accessibility-across-the-region/`
  were each fetched and regex-scanned for `text with 9|t9-1-1|textwith911|TTY|deaf|hard of
  hearing`. ⭐ ZERO HITS ON ALL THREE.** The Region's own "When to Call 911" page carries **no
  deaf/HoH route at all**.
- **The only accessibility route either body publishes is a TTY line**, on the DRPS 9-1-1
  Communications page (**LOADED-OK**, 13,435 bytes), verbatim: *"**TTY: 905-436-6642**"* — printed
  without explanation between the VoIP guidance and the misdial guidance.
- **Where a Durham family is actually told about T9-1-1 today: a municipal fire page.** Round 1
  found it on **Oshawa's** *"Emergency Planning and Accessibility"* page. **Neither the police
  service that runs the PSAP nor the Region mentions it.**

**Row guidance:** carry T9-1-1 as **routing knowledge with a Durham-specific caveat** — registration
is through the **wireless carrier**, not DRPS; the national operator asserts province-wide Ontario
availability (2023 page); **DRPS states native texting is not yet live and gives TTY 905-436-6642
as its published accessible route**. ⚠ **Do not tell a Durham family they can text 9-1-1.**
⚠ **Do not record this as an absence either** — a WebSearch surfaced a DRPS record on a 211 host
that appears to discuss T9-1-1 registration; **that host is banned as a discovery instrument and I
did not open it**, so the first-party question is closed only as far as DRPS's own estate goes.
**One phone call to 1-888-579-1520 press 0 settles it completely.**

---

# AXIS 3 — EarlyON SPECIALIZED DEVELOPMENTAL STREAMS → **1 CANDIDATE (new) + the rest already covered by two sibling files**

**What the pool already has, so I did not re-walk it:** `04_provlocal.md` worked the **Special
Needs Resourcing (SNR)** layer to a high standard — the four SNR agencies (**CDBS** run by the
Region itself, **RFECY**, **Grandview Preschool Outreach**, **Surrey Place Blind-Low Vision**),
the quoted line *"SNR agencies' staff also regularly visit **EarlyON** sites in Durham Region to
meet with parents to talk about their child's development or behaviour"*, and the
**Oak Valley Health vs Surrey Place** Blind-Low-Vision delivery discrepancy (both sides quoted,
correctly left unresolved). `02_211index_smartstart_subagent.md` worked the SmartStart Hub and
the 8 MCCSS formal partners. **Neither modelled the programme below**, which is named in both
files only as a partner's NAME.

### D1. ⭐ Infant & Child Development (ICD) Program — Region of Durham Health Department
- **What it is:** A free **home-visiting** developmental service — a consultant comes to the
  family's home, assesses, coaches the parent, and builds a written plan, from birth to school entry.
- **Who runs it:** **The Regional Municipality of Durham, Health Department** — municipal/regional
  tier, delivered directly by the Region, not contracted out. It is one of the **8 MCCSS-designated
  formal partners of Grandview Kids' SmartStart Hub** (named in `02_211index_smartstart_subagent.md`
  as *"Healthy Baby, Healthy Child and Infant and Child Development"*).
- **Which municipalities:** all eight — the Region delivers it region-wide.
- **Catchment (source's words, from the referral form):** *"We help families with children that:
  Have a developmental concern · **Live in Durham Region**."*
- **Disability hook — quoted, and it is the eligibility itself:** *"a free home visiting program
  available to families who **have concerns about their child's development**"*; the family service
  plan's *"Areas of focus may include helping your child: **Care for themselves** (e.g., dressing,
  eating) · **Communicate with others** · **Move their body** (fine and gross motor movements) ·
  **Play and socialize** · **Regulate emotions**."* Services include *"**Occupational therapy
  consultation**"* and *"Support your child's development through **informal and formal
  assessments**."*
- ⭐ **Read for exclusions as well as inclusion — and the finding is that there is NO diagnosis
  gate.** Nothing on the page or the referral form requires a diagnosis, a referral source, or a
  waitlist position; the only two criteria published are *"a developmental concern"* and Durham
  residency. **That is unusually open and is the operational fact a family needs.**
- **Ages:** *"children between the ages of **birth to school entry**"* (page); *"from birth to when
  they start school"* (referral form).
- **Cost:** *"There is **no cost** involved. This is a **free and voluntary** program. You can make
  a request to **end service at any time**."*
- **How to apply:** ⭐ **self-referral is explicitly allowed** — the referral form's "Referred by"
  block is optional and the page's own route is *"Submit a referral"*. Form goes by **fax
  905-666-6232** or **mail P.O. Box 730 – 605 Rossland Road East, Whitby, ON L1N 0B2**.
- **URLs:**
  - `https://www.durham.ca/health-and-wellness/babies-and-toddlers/infant-child-development-program/`
    — **LOADED-OK** (200, 128,500 bytes, 422 text lines, full body incl. every accordion — Umbraco
    ships collapsed accordions in the served HTML, per the task's own tip)
  - `https://www.durham.ca/media/lzebsskf/icd-flyer.pdf` — **LOADED-OK** (200, 218,416 bytes, 1 page)
  - `https://www.durham.ca/media/pd3aismc/icds-referral-form.pdf` — **LOADED-OK** (200, 199,488 bytes)
  - `https://www.ontario.ca/page/infant-child-development-program` — the provincial parent, linked
    from the page (the local delivery agent is the candidate; the provincial programme is carried)
- ⚠⚠ **CONTACT CONFLICT — THREE DIFFERENT NUMBERS FOR THE SAME EXTENSION, all first-party, both
  sides (all three) quoted, per the corrections rule:**
  | source | number published |
  |---|---|
  | the web page's "Contact us" block | *"Telephone (within regional limits): **311 extension 3203**"* |
  | `icd-flyer.pdf` | *"Phone: **1-800-841-2729 ext. 3203**"* |
  | `icds-referral-form.pdf` | *"For more information call: … at **905-668-7711 ext 3203**"* |
  Extension **3203** and fax **905-666-6232** are consistent across all three; the trunk number is
  not. ⚠ **And the postal code differs too:** the web page's contact block says *"605 Rossland
  Road East, Whitby, Ontario **L1N 6A3**"* while both PDFs say *"605 Rossland Rd. E., Whitby ON
  **L1N 0B2**"*. **Do not pick one — carry 905-668-7711 ext 3203 (the referral form's, the most
  operational artifact) and flag the rest.**
- **Other contacts:** `ICD@durham.ca` · client-feedback line **905-668-7711 ext. 2971** ·
  `icd@durham.ca` · Durham Health Connection Line **905-668-2020 / 1-800-841-2729** ·
  vanity URL **durham.ca/infantdevelopment**.
- **Currency evidence — dated, first-party, and strong:** the flyer's PDF metadata reads
  `/Title: Infant and Child Development Program`, `/Author: Durham Region Health Department`,
  **`/ModDate: 2025-10-23`** (created 2024-11-21; the visible artwork is stamped *"Nov. 2024"*);
  the referral form's metadata reads **`/ModDate: 2025-10-23`**, created 2025-01-29. **Two
  separate documents re-saved on the same day ten months ago** — a maintained document set, not
  an abandoned page. Site footer *"© 2026 The Regional Municipality of Durham"*.
- **Confidence:** **HIGH** — first-party municipal page plus two dated first-party PDFs.
- **Modality + provenance:** axis sweep → `durham.ca/sitemap.xml` (**LOADED-OK, 2,409 `<loc>`**),
  filtered locally on `911|accessib|deaf|transport|volunteer|meals|earlyon|infant`; then the page's
  `/media/<hash>/` document layer, which the sitemap does not list. **No WebSearch spent.**
- **Already carried?** `grep -i 'Infant and Child Development\|Infant Child Development\|ICDP'` over
  `data/local_resources.csv data/programs.csv` → **0 hits. NEW.** In the pool the *name* appears in
  four files, always as a partner-list entry; **the programme, its eligibility, its cost, its
  self-referral route and its contact layer appear nowhere.** This is the
  "we carry the body ≠ we carry what it does" case again, one level down.

---
# AXIS 17 — MILITARY-FAMILY / MFRC → **NOT "not applicable". 2 CANDIDATES, and Durham is NAMED in the catchment.**

The axis text says *"where there is a base or a Military Family Resource Centre in or near the
area."* The obvious answer for Durham is "no base, N/A" — **and it is wrong.**

## ⭐ The catchment sentence, verbatim and first-party, which settles the axis
`https://www.cfmws.ca/toronto/welcome-to-toronto/about-the-greater-toronto-area` — **LOADED-OK**
(HTTP 200, 230,293 bytes, 755 text lines, full body read):
> *"The area of responsibility for the **Toronto MFRC** spans the Greater Toronto Area and
> includes the City of Toronto and the **Regions of Halton, Peel, York, and Durham**."*

And its own CAF-community list on the same page names a unit that parades **in Durham**:
> *"Our CAF community includes: 4th Canadian Division Headquarters · 32 Canadian Brigade Group
> Headquarters · … · Queen's York Rangers · 48th Highlanders of Canada · … · **The Ontario
> Regiment (33 CBG)** · Her Majesty's Canadian Ship York · The Canadian Forces College …"*
⚠ **Quote-integrity note:** the page writes *"The Ontario Regiment (**33** CBG)"*. The Ontario
Regiment (RCAC) parades from the **Oshawa Armoury** and sits in **32** CBG. I am recording the
source's text as published and flagging the bracket as probably a typo — **not** correcting it
silently, and **not** building anything on it. The regiment's Oshawa connection is separately
corroborated by `ontr.ca` **301-ing to `tankmuseum.ca`** (the Ontario Regiment Museum, Oshawa —
**HTTP 200, 39,272 bytes**); `ontarioregiment.ca` **does not resolve (DNS failure)** and that is
a failed guess of mine, recorded so nobody reads it as an absence.

### ⚠ INSTRUMENT NOTE — the whole CAF family-services estate RELOCATED DOMAIN
`cafconnection.ca` (the domain every older reference uses) now **301s to `cfmws.ca`**, and
`torontomfrc.ca` **301s to `cfmws.ca/toronto`**. Per the brief's relaunch rule, **a 404 on any
`cafconnection.ca` deep link means "URL moved", never "programme ended."** Verified:
`cafconnection.ca/Toronto/Home.aspx` → **200, final `https://cfmws.ca/Toronto/`, 42,632 bytes**.
The Simcoe row we already carry (`loc_borden_mfrc`) uses `cfmws.ca` URLs, so it is unaffected.

### E1. ⭐ Toronto Military Family Resource Centre (Toronto MFRC) — **serving Durham**
- **What it is:** The Military and Veteran Family Services Program delivery body for the whole
  GTA — the door a CAF or Veteran family in Durham uses for family services, and the local access
  point for the national disability money below.
- **Who runs it:** *"a community-based, **non-profit charitable organization** charged, under a
  **Memorandum of Understanding with the Department of National Defence**, with the delivery of the
  Military and Veteran Family Services Program."* (Charity tier, federally mandated.)
- **Which municipalities:** **all eight** — Durham Region is named in the area of responsibility.
  The centre itself is in **Toronto** → this is a body **serving the area from outside it**, which
  the finder brief puts explicitly in scope.
- **Catchment:** the quoted sentence above.
- **Disability hook — quoted, from CFMWS's own dedicated page:** *"**Families with Children & Youth
  with Disabilities** — We recognize the challenges of the military lifestyle can be greatly
  **amplified for families with children with disabilities and/or illness**. To learn about programs
  and services designed to help mitigate related impacts, please see below."* Its named supports
  are the **SOT National Tutoring Reimbursement Program**, the **SOT Child & Youth Disability
  Reimbursement Program** (E2), the **SOT National Camps Reimbursement Program**, and *"The Guide
  to Working with Military-Connected Children and Youth."*
- **Who it covers, verbatim:** *"Our CAF community includes **Regular and Reserve Force members,
  Veterans, Defence Team civilian employees, and their families**."* ⭐ **Reserve and Veteran
  families are explicitly in** — which is the whole reason this reaches Durham, where the presence
  is a reserve unit rather than a base.
- **Ages:** family-wide; the disability stream is child-and-youth.
- **Cost:** not published for the centre's services (MFRC family services are free to the CAF
  community); the reimbursement programmes are money **to** the family.
- **How to apply:** contact the centre directly (below), or `education@cfmws.com` for the
  disability/education streams.
- **URLs:**
  - `https://www.cfmws.ca/toronto/welcome-to-toronto/about-the-greater-toronto-area` — **LOADED-OK**
  - `https://www.cfmws.ca/toronto/toronto-mfrc` — **LOADED-OK** (the MOU sentence, hours, contact)
  - `https://www.cfmws.ca/support-services/families/children-youth/families-with-special-needs` —
    **LOADED-OK** (232,308 bytes; the disability hook). ⚠ Its `<title>` still reads *"Families with
    children with **special needs**"* while the H1 reads *"Families with Children & Youth with
    **Disabilities**"* — a half-finished rename, worth knowing when matching the page later.
  - `https://www.cafconnection.ca/Toronto/Home.aspx` — **200 via redirect to `cfmws.ca/Toronto/`**
- **Contact:** *"We are located at **5 Yukon Lane, Toronto, Ontario, M3K 0A1**."* ·
  **`info@torontomfrc.ca`** · **416-633-6200 ext. 4311** · *"Hours of operations: **Monday to
  Friday 8:00 am – 4:00 pm**."* (All from `/toronto/toronto-mfrc`.)
- **Currency evidence:** site footer **"© 2026 CFMWS"**; the E2 programme on the same estate
  publishes **FY2026-27 application windows** (below) — a dated, forward-looking artifact.
- **Confidence:** **HIGH.**
- **Modality + provenance:** axis sweep → `cafconnection.ca` redirect chain → `cfmws.ca/toronto`
  → the GTA catchment page. **No WebSearch spent.**
- **Already carried?** `grep -ic 'MFRC\|Military Family\|Support Our Troops\|cafconnection\|cfmws'`
  → `local_resources.csv` **1**, `programs.csv` **0**. The single hit is **`loc_borden_mfrc`**, whose
  `service_area` is **`Essa|Barrie|Springwater|New Tecumseth|Innisfil|Clearview|Adjala-Tosorontio`**
  — **Simcoe only, no Durham municipality.** ⭐ **So the axis is genuinely open in Durham and the
  Toronto MFRC is NEW.** (Both sides quoted: our row's `service_area` field above vs the Toronto
  MFRC's own "Regions of Halton, Peel, York, and Durham".)

### E2. ⭐⭐ SOT **National Child and Youth Disability Reimbursement Program** — real money, dated windows, and it excludes exactly what a family would assume it covers
- **What it is:** A reimbursement grant for assessments/therapies and equipment that a CAF
  member's school-aged disabled child needs in order to access their education.
- **Who runs it:** **Support Our Troops** (the CAF's official charity, administered by CFMWS) —
  charity tier, national, reached in Durham through E1.
- ⚠ **URL REPOINT, found in passing and worth carrying:** the CFMWS path
  `/support-services/education/education-supports/national-child-and-youth-disability-reimbursement-program`
  **301s to `https://www.supportourtroops.ca/Get-Support/Special-Needs-Grant`** — a different host
  AND a different programme name ("Special Needs Grant"). Anyone matching on the old name will not
  find the destination page. **LOADED-OK** (200, 52,537 bytes, 184 text lines).
- **Disability hook — verbatim eligibility:** *"Currently serving **Regular and Reserve Force** CAF
  members with **dependent school-aged children with disabilities who require accommodations to
  access their education**. Dependent school-aged children must be enrolled in an accredited
  elementary or secondary school **or following a homeschool program**. Additional populations will
  be considered on a **case-by-case basis**."*
- **Cost / value — quoted:** *"financial reimbursement (**up to a total of $2,500 per applicant per
  fiscal year**) for assessments/therapies and/or equipment"*, split as *"Assessments/therapies, up
  to a maximum of **$1,500**, **not already covered by insurance**; and/or Equipment, up to a
  maximum of **$1,000**, not already covered by insurance."*
- ⚠⚠ **READ FOR EXCLUSIONS — and this is the half that decides whether a family wastes an
  application. Verbatim:** *"Exclusions: **Camps, respite care, tutoring services**, life
  sustaining medical services, medical travel expenses · Warranties, repair/replacement packages,
  **cellular devices**, delivery/shipping fees, **accessories (such as cases, screen protectors and
  equipment covers)**, life sustaining medical equipment/prescriptions."* **Camps, respite and
  tutoring — the three things a caregiver would most expect — are all out** (camps and tutoring
  have their own separate SOT programmes; respite has none).
- ⚠ **And the funding caveat is on the page, verbatim:** *"This program is **entirely funded by
  charitable donations, submissions are accepted only while funding is available**… until the
  maximum funding amount for the application window is reached, whichever comes first."* and
  *"Submitting the reimbursement request form **does not guarantee funding**."* **Never answer this
  as an entitlement.**
- **How to apply — ⭐ THE DEADLINES ARE THE ROW.** No pre-approval; receipts and the Request for
  Reimbursement Form go in together, inside a window. Verbatim, all times **ET**:
  | window | opens | closes |
  |---|---|---|
  | 1 | **15 June 2026, 06:00** | **3 July 2026, 16:00** |
  | 2 | **15 October 2026, 06:00** | **5 November 2026, 16:00** |
  | 3 | **15 February 2027, 06:00** | **5 March 2027, 16:00** |
  *"Each application window accepts receipts dated at any time during the fiscal year, starting
  **1 April 2026**. You may submit assessment/therapy receipts in one application window and
  equipment receipts in a different application window."* Submissions must include *"A current copy
  of the member's **Member Personnel Record Resume**"* plus professional validation and paid
  receipts. One request per category per child per fiscal year.
- **Contact:** **`education@cfmws.com`**.
- **Currency evidence:** **the FY2026-27 window table itself** — as of today (2026-08-21) window 1
  has closed and **window 2 opens 15 October 2026**. That is a dated, forward-looking first-party
  artifact, the strongest currency leg available.
- **Confidence:** **HIGH.**
- **Already carried?** **NEW** — `grep -i 'Support Our Troops'` → 0 hits in both CSVs.
- **Two siblings named on the same page, NOT worked (leads, honestly labelled):** *"SOT National
  **Tutoring** Reimbursement Program"* and *"SOT National **Camps** Reimbursement Program"*. Both
  are almost certainly in scope for a Durham CAF family with a disabled child (camps and tutoring
  being precisely what E2 excludes). **I did not load either page. LEADS, not finds.**

## What is NOT here, stated at its grain
There is **no Canadian Armed Forces base and no MFRC located in Durham Region.** Grain: the CFMWS
community selector plus the Toronto MFRC's own area-of-responsibility page, which assigns Durham
to Toronto rather than to any Durham-based centre. **Method:** first-party enumeration of the
`cfmws.ca` community estate. **This is "no MFRC in the area", NOT "no military-family help
available"** — Durham families are covered, by a Toronto-based centre that names them.

---
# AXIS 6 — HOME-DELIVERED MEALS → **1 CANDIDATE + an honest "no disability-keyed stream" reading**
# AXIS 8 — VOLUNTEER TRANSPORT → **1 CANDIDATE + ⭐ A REFUTATION OF THE POOL'S OWN "SUSPENDED" RECORD**

Both axes are owned by the same body, so they are written together. **Community Care Durham (CCD)
is Durham's community-support backbone**; `02_211index.md` surfaced it from the index and called
it *"the region's community-support backbone, entirely absent from `data/`"* — **but it never ran
the own-site leg**, and the brief is explicit that an index record is STRONG for existence and
**WEAK for currency**. I ran the own-site leg. It changes the answer.

### ⚠ INSTRUMENT — how to read CCD's site at all, because three separate traps sit on it
1. `https://communitycaredurham.on.ca/` and `www.` → **403 (Cloudflare), 2,114 bytes.** Not dead.
2. ⭐ **The brief's tip pays off exactly: "a WAF that blocks page routes often leaves
   `wp-content/uploads/` open."** It does — a 1,451,599-byte PDF at
   `/wp-content/uploads/2026/07/Volunteer-Board-of-Directors-v5.pdf` returns **200 to plain curl**
   while the page routes 403. **The whole document layer is reachable when the site is not.**
3. `https://r.jina.ai/https://www.communitycaredurham.on.ca/…` clears the WAF (**200**). Used for
   the page bodies.
4. ⚠⚠ **AND THE `wp-json` IS THE BRIEF'S NAMED "raw shortcodes" TRAP, live:**
   `wp-json/wp/v2/pages?slug=transportation` returns **HTTP 200 with a `content.rendered` that is
   pure WPBakery shortcode** — `[vc_row type="in_container" … ][nectar_btn size="large" …]` — i.e.
   **a 200 carrying no prose at all.** Anyone reading the REST body as content records an empty
   programme. **The REST layer is correct for `modified` dates and useless for content here; the
   rendered page is the source.** (The `_fields=id,slug,link,modified` call IS reliable and is what
   I used to enumerate.)
5. ⚠ **A different org shares the acronym:** `cdcd.org` → **200, but `<title>Home | Community
   Development Council Durham | CDCD Ajax`** — **Community *Development* Council Durham**, a
   different body. `cdcd.org` without `www` returns **HTTP 500**. Do not conflate the two.

### ⭐ THE PROGRAMME LIST, first-party — "we carry this body" is not "we carry what it does"
`wp-json/wp/v2/pages?per_page=100&_fields=id,slug,link,modified` (via `r.jina.ai`, **200**) returned
**100 pages with `modified` dates** — the enumeration, at zero WebSearch cost. The service set:
**Adult Day Program** (2026-08-12) · **Assisted Living / Supportive Housing** (2026-06-23) ·
**Transportation** (2026-07-31) · **Personal Support** · **In-Home Respite (Caregiver Relief)**
(2026-06-23) · **Health & Wellness** · **Exercise & Falls Prevention Classes** (2026-08-17) ·
**Foot Care Clinics** · **Friendly Visiting** · **Telephone Reassurance** · **Meals on Wheels**
(2026-06-23) + **Frozen Meals order-online** · **Community Food Box** · **Mobile Food Market**
(2026-06-12) · **Home At Last (HAL)** (2026-01-08) · **Luncheon Out** · **WeConnect** mental
health (2026-07-23) with **RISE**, **support groups**, **social wellness groups**, **workshops**,
**self-development series** · **Community Care Resource Nurse**.
**The healthline organisation record `displayService.aspx?id=50417` (LOADED-OK, 21,007 bytes)
independently corroborates the same list and adds the fact nobody in the pool had —
⭐ EIGHT OFFICE LOCATIONS, one per municipality:** *"office locations in **Ajax, Pickering, Brock,
Clarington, Oshawa, Whitby, Scugog and Uxbridge**."*

### F1. ⭐⭐ Community Care Durham — TRANSPORTATION (Volunteer Driver + Assisted Transportation)
- **What it is:** Two priced ride services — a **volunteer-driver** service in the volunteer's own
  car, and an **Assisted Transportation** service where a **PSW** drives an accessible CCD van and
  stays with the client through the appointment.
- **Who runs it:** Community Care Durham, a *"multi-service registered charitable organization"*.
- **Which municipalities:** all eight (offices in all eight, per the healthline record).
- **Catchment (source's words):** *"Rides can take place **within Durham Region, to neighbouring
  communities, or across the Greater Toronto Area**."* Fact sheet: *"Program Locations: Durham Region."*
- ⭐ **Disability hook — and it is the EXACT shape the 211 ban costs us, so quote it in full:**
  *"Must be a resident of Durham Region, 18 years old or older, and **unable to use public
  transportation due to needs related to aging, physical and/or mental health, with no other
  transportation assistance available**."* **That hook lives ONLY in eligibility prose** — the
  service's name, classification and tags say "transportation", nothing about disability. It is a
  textbook member of the 76%-of-records class named in `08_axes_hunt.md`.
  Volunteer-driver tier: *"for clients who can transfer in and out of a vehicle independently or
  with light assistance. **Volunteers will load a walker.**"* Assisted tier: *"for clients who
  **require the assistance of a Personal Support Worker** … and have **mobility or other related
  challenges**"*, eligible where the client needs *"Physical assistance from their residence to the
  vehicle … **Support for cognitive conditions that may affect safe travel or appointment
  navigation** … Personal care assistance during their appointment."*
- ⚠⚠ **READ FOR EXCLUSIONS — five of them, all quoted, and they decide who is actually served:**
  - *"This service is **only available for OHIP-funded medical appointments**"* (Assisted tier; the
    fact sheet widens it to *"OHIP-covered medical **and dental** appointments"* — ⚠ **a
    discrepancy between CCD's own web page and its own fact sheet; both sides quoted**).
  - *"The Transportation service does **not** include … Personal assistance with entering or exiting
    the vehicle beyond light support (**i.e., no lifting or transferring of clients**) · Medical care
    or supervision during transport · Help with personal care needs · Escorting clients or staying
    with them during appointments · Carrying parcels into client's homes · **Entering client private
    residences, apartment buildings, or facilities**."*
  - *"Clients must have a pathway from their door to the vehicle that is safe … and **free from ice
    and snow during winter months**. If the walkway, ramp, or entryway are unsafe … **the drive will
    be cancelled**."* ⭐ This directly connects to the pool's snow-clearing findings for the three
    rural townships — **a family with no windrow help can lose the ride too.**
  - *"**A Transportation Eligibility Assessment** by CCD's Intake department determines eligibility…
    If Transportation Services have not been used for **one year or more**, a **Re-Assessment** must
    be completed."* — i.e. **it is not open-access; there is a gate.**
  - Assisted tier: *"All rides must be booked … with **at least 14 business days' notice**."*
- **Ages:** ⚠⚠ **THREE DIFFERENT AGE FLOORS ACROSS CCD'S OWN ESTATE — all three quoted:**
  | source | age |
  |---|---|
  | CCD homepage + About, first-party | *"support services for individuals **over the age of 16** and their caregivers"* |
  | **Transportation** Fact Sheet (Aug 1 2026) header | *"Transportation — Seniors and Adults (**18 +**)"*, and eligibility *"**18 years old or older**"* |
  | **Meals on Wheels** Fact Sheet (Apr 6 2026) header | *"Meals on Wheels — Seniors and Adults (**16 +**)"* |
  **The floor is per-service, not per-organisation, and the corporate line is wrong for
  Transportation.** This matters: a 16- or 17-year-old in Durham can get a meal and cannot get a
  ride. **Do not ship "CCD serves 16+" as a blanket statement.**
- **Cost / value — published, current:** Volunteer Driver **"$16.00 minimum / $0.63 per km"**, fee
  *"doubled when the length of the appointment exceeds three (3) hours"*, extra stops *"$2.00 flat
  fee (2 stop maximum, no longer than 15 minutes total)"*, client pays parking. Assisted
  Transportation, *"**Effective April 1, 2026**"*: **up to 3 h = $42.00 + $0.63/km · 3–5 h = $84.00
  + $0.63/km · over 5 h = additional $42.00/hour**. ⭐ *"**One family member or friend is welcome to
  ride along with you at no additional cost**"*, and *"If a client is unable to travel alone, they
  must travel with a companion **at no extra cost**."*
- **How to apply:** telephone intake **1-888-255-6680**, or the online route
  **`https://search.caredove.com/service/23898/request`** ("Request Telephone Intake Appointment").
  ⭐ **CCD intakes through Caredove**, a fact worth carrying — it is a booking platform, not CCD's
  own site, and it is where the actual request goes.
- **URLs:**
  - `https://www.communitycaredurham.on.ca/services/transportation/` — **403 to curl; LOADED-OK via
    `r.jina.ai` (200, 24,205 bytes, full prose read)**; WP `modified` **2026-07-31**
  - `https://www.communitycaredurham.on.ca/wp-content/uploads/2026/07/Transportation-Fact-Sheet-Aug1-2026.pdf`
    — **LOADED-OK direct to curl (200, 398,111 bytes, 5 pages, extracted with pypdf)**
  - `…/wp-content/uploads/2026/03/Fact-Sheets-Assisted-Transportation-March-12-2026-1.pdf` —
    **LOADED-OK (200, 373,620 bytes, 4 pages)**
  - `https://www.centraleasthealthline.ca/displayService.aspx?id=50417` — **LOADED-OK** (org record)
  - `https://search.caredove.com/service/23898/request` — referenced, **not loaded by me**
- **Contact:** **1-888-255-6680** (contact centre) · **905-668-6223** · fax 905-668-7190 ·
  `whitby@communitycaredurham.on.ca` · **20 Sunray St, Whitby, ON L1N 8Y3**, *"Wheelchair
  Accessible"*, *"Mon-Fri 8:30am-4:30pm"*; **Jennifer Hammond, Interim CEO**; **Laura Andricciola,
  Director, Community Wellness Services, 905-668-8567** (all from the healthline org record, which
  is the only place the named-staff layer appears).
- **Currency evidence — the strongest in this file:** the fact sheet is **named**
  `Transportation-Fact-Sheet-Aug1-2026.pdf` and its **PDF `/ModDate` is `D:20260731204725`** —
  i.e. re-saved **21 days before this sweep**; the Assisted fact sheet's `/CreationDate` is
  `D:20260312153443Z` and it prints a fee change *"Effective April 1, 2026"*.
- **Confidence:** **HIGH.**

### ⭐⭐ F1b. THE REFUTATION — the pool's "Assisted Transportation is quietly suspended" is NOT true today
`02_211index.md` recorded this as one of its three most valuable finds, and it was a good catch at
the time. **Both sides, per the corrections rule:**
- **What the index says** (records `72611408 / 72490707 / 80361706 / 80361707 / 80361708`, stamp
  *"Last Updated On April 19, 2026"*), verbatim: *"The Assisted Transportation Service is
  **currently closed to new requests as it has reached full program capacity**. All existing
  appointments will be honoured as scheduled. At this time, agency anticipates beginning to
  schedule new requests in the **Spring of 2026**."* The finder correctly flagged that the stated
  reopening window had passed and asked for a first-party check.
- **What CCD's own live estate says** (`/services/transportation/`, WP `modified` **2026-07-31**;
  fact sheet re-saved **2026-07-31**): **there is no suspension notice anywhere on the page**, the
  service is described in the present tense, a **current fee schedule effective 1 April 2026** is
  published, and a **live Caredove intake link** is offered for it.
- **Disposition:** the index record is **STALE**, exactly as the brief predicts a registry will be
  ("STRONG for existence, **WEAK for currency**"). ⭐ **Ship the service as OPEN**, sourced to the
  first-party page and the Aug-1-2026 fact sheet, **not** to the index. ⚠ **Honest residual:** CCD
  publishes no "we have reopened" notice either, so this is an argument from the absence of a
  notice plus a fresh fact sheet — **strong, not conclusive.** One call to 1-888-255-6680 closes it.
- **Already carried?** `grep -i 'Community Care Durham'` → **0 hits in `data/`. NEW.**

### F2. Community Care Durham — MEALS ON WHEELS (hot + frozen), delivered by volunteers
- **What it is:** Home delivery of hot and frozen meals by a volunteer, *"Along with your meal(s),
  each delivery includes a **quick and caring check on your well-being**."*
- **Which municipalities:** all eight. ⭐ **A rural routing fact nobody had:** *"Please note:
  **Brock Township delivers hot meals on Wednesdays only**."* Everywhere else, *"Hot Meals are
  available **Monday to Friday** and are delivered between **11 a.m. and 1 p.m.**"*
- **Ages:** *"Meals on Wheels — Seniors and Adults (**16 +**)"* — **explicitly NOT seniors-only**,
  which is precisely the test this axis asks for.
- ⚠⚠ **DISABILITY HOOK — THE HONEST ANSWER IS THAT THERE ISN'T ONE, and that is the finding.**
  The web page says, verbatim: *"**You don't need to meet any requirements to get started.** Call
  us today to learn more!"* The fact sheet's Eligibility section lists only *"Individuals must
  provide **daytime emergency contact information** to receive hot meals"* and *"Individuals must
  register for one of our **payment options**."* ⚠ **Those two statements are in tension with each
  other and both are first-party — quoted here rather than reconciled.** There is **no disability
  eligibility clause and no homebound clause**; the only limitation is *"Clients must be at home to
  receive delivery."*
  **So the axis's own test — "where there is a disability (not seniors-only) stream" — returns:
  no disability-keyed stream, but ALSO not seniors-only, and no gate at all.** Per the brief's
  universal-service rule this is **"no programme keyed to disability", NOT "no help available"** —
  the help is real, purchasable and open to a 16-year-old.
- **Cost / value, published:** **Hot meals $12.00** *"include 4 oz of protein, entrée, soup, bun,
  and dessert"*. **Frozen: $9.00 per entrée, $3.50 per side**; packages **$63.00** (7 entrées) ·
  **$62.50** (5 entrées + 5 sides) · **$80.50** (7 entrées + 5 sides) · **$80.00** (5 entrées + 10
  sides). ⭐ **"Delivery (no charge) — Meals are delivered by one of our friendly volunteers at no
  charge."** Diets: *"regular, **Halal**, vegetarian, low sodium, **gluten free**, **minced
  pureed** and more"* — ⭐ **minced/pureed is a dysphagia texture and is the closest thing to a
  disability accommodation the programme publishes.**
- **How to apply:** *"To be able to order Meals on Wheels you must **first be a registered client
  with CCD**"* → **1-888-255-6680** or `https://search.caredove.com/service/23895/request`
  (⚠ **a different Caredove service id from Transportation's 23898**). Then the online order form.
  *"Place your orders by **noon on Wednesdays** to receive your meals the following week."*
  Cancellations need **two business days'** notice or a charge may apply.
- **URLs:** `…/services/meals-on-wheels/` — **403 to curl; LOADED-OK via `r.jina.ai` (200, 22,534
  bytes)**, WP `modified` **2026-06-23** · `…/wp-content/uploads/2026/04/COM_DOC_MOW-Fact-Sheet-2026-04-06.pdf`
  — **LOADED-OK direct (200, 174,250 bytes, 2 pages, pypdf)**, `/ModDate: D:20260406145720`.
- **Currency evidence:** the fact sheet's own filename and ModDate, **2026-04-06**.
- **Confidence:** **HIGH** on the service; **HIGH** on the "no disability hook" reading, because I
  read the eligibility section rather than inferring from the name.
- **Related, not worked by me:** the fact sheet's own "Related Services" line points at
  **`communitycaredurham.on.ca/services/community-food-box/`**, and the page set also carries a
  **Mobile Food Market** (`modified` 2026-06-12). **Both belong to the food-security axis and are
  handed to `08_axes_sub_stigma2` rather than double-authored here.**

### F3. VERIFIED ABSENCE (grain-named, and honestly downgraded) — no SECOND home-delivered-meals provider surfaced for Durham
- **Grain:** the **Central East Healthline's A–Z organisation listing** for both Durham region
  slugs, letter **M** — *"Meals on Wheels" is how such a provider names itself.*
- ⭐ **Method — an ENUMERATION instrument, not a keyword search, and worth recording for the next
  area:** `centraleasthealthline.ca/alphaListing.aspx?filter=<A-Z>&region=<slug>` returns a full
  alphabetical organisation list per region with **no keyword cap at all** — the brief's
  "identify the platform, then establish ITS cap" problem simply does not arise. **Durham West
  letter M = 86 records; Durham North East letter M = 66 records**, both read in full.
- **Result:** **not one organisation in either list is named "Meals on Wheels" or any variant.**
  The transport-adjacent bodies that did appear (**Medics Mobility · Mobility Medical
  Transportation · MedicVan Patient Transfer Services · Medigas – Durham Region**) are private
  patient-transfer/oxygen vendors, not meal or volunteer-driver programmes.
- ⚠⚠ **DOWNGRADE, stated not absorbed:** this is an absence at the grain of *"no organisation
  whose NAME begins with M is a Durham meals provider"*. It does **not** exclude a meals programme
  run **inside** another organisation under a different name — which is exactly what CCD's own
  Meals on Wheels is (it sits under **C**). **And this is the axis where the 211 ban bites
  hardest**: a church, legion or seniors' centre running a delivered-meal round with a
  "cannot leave the home" clause is reachable by NEED and by nothing else. **Treat F3 as a weak
  absence and say so on any row.**
- ⭐ **AND ONE MORE INSTRUMENT WARNING, measured on this very platform today:** the brief's
  "two alphabetical runs under one heading" trap is **live on the healthline's service-node pages**.
  `listServices.aspx?id=10719&region=DurhamWest` (Community Meals) renders
  `Good Shepherd… → OneChurch.to… → Salvation Army – Durham Region – Whitby → Toronto-Teesdale`,
  then **restarts alphabetically** at `Calvin Presbyterian Church`. **The restart is the
  located-in / serves-from-outside boundary.** Reading it as one list inflates the in-area count.

---
# AXIS 7 — SEAC ROSTERS → **ALREADY SWEPT TO THE BAR BY `06_snowball_sub_seac`; I went one level deeper and the member associations are worked**

My round-1 assignment said *"one level DEEPER into the member associations."* Re-reading that file
first (the brief's rule about not re-running a completed leg), **all four boards' committees are
done to the required standard and every member association has been dispositioned**:
- **DDSB SEAC** — 7 associations + the board's own Reg. 464/97 composition rule quoted, plus the
  by-law *"associations must be **no fee for services**. For profit or fee-based organizations are
  not eligible"* — ⭐ **which is itself a filter that makes the roster a curated free-services list.**
- **DCDSB SEAC** — 7 associations, and the file's own cross-board observation that **DDSB seats
  parent associations while DCDSB seats service providers**, so the two rosters are materially
  different lists and both are worth carrying.
- **Viamonde CCÉS and Csc MonAvenir CCÉS** — **verified absence of any Durham-serving body on
  either**, established independently on each board (Viamonde from a dated adopted-minutes PDF of
  2026-04-07; MonAvenir from a page `modified` 2026-08-12). That is the axis's export-grade finding.
- One level down, the associations themselves were then worked by the same file and by
  `06_snowball.md`: **DDSA**'s programme set and its Izzy Salangsang Sibling Scholarship,
  **Autism Ontario – Durham**'s named chapter address (independently corroborated twice — from the
  DDSB roster and from `durham-autism.org`), **LDADR**'s two-conflicting-phone defect, **OPVIC**
  and **VOICE** as new bodies, **Sawubona Africentric Circle of Support** as a top find, and the
  **Grandview Kids Family Advisory Council** as new.
**Disposition: axis COVERED, by a sibling file, to the bar. I add nothing and I re-walked nothing.**
The one residual I note: **DDSB SEAC's own page says it may seat up to 12 associations and "is
looking to expand"** — so **the roster is UNDER-FULL and its silence is not evidence a body does
not exist.** That caveat belongs on any absence derived from a SEAC roster.

---
# AXIS 18 — INSTITUTIONS AS PROVIDER SURFACES → **mostly swept by `06_snowball_sub_inst`; I add the one institution it did not treat as a provider — THE REGION ITSELF**

**What the sibling file already did, to the bar, so I did not repeat it:** `06_snowball_sub_inst.md`
read **Ontario Shores** (Dual Diagnosis Service, Dual Diagnosis Outreach, IPS Vocational
Rehabilitation with self-referral, Grove School), **Lakeridge Health** (FASD Diagnostic Clinic,
FUNN Feeding and Swallowing Clinic, General Genetics, Durham Amaze EPI, DASIY, Stroke-Botox,
Amputee Clinic), **Durham College** (DC Kids Speech and Language Clinic, public Dental Clinic,
and a currency trap on the OTA/PTA fine-motor clinic), and recorded **grain-named verified
absences of a community-facing clinic surface at Ontario Tech and at Trent Durham GTA**.
`07_browser_sub_lakeridge.md` then took the hospital layer much further after the `lh.ca`
relaunch. `06_snowball_sub_seac.md` read the **four school boards** as provider surfaces. The
**library** systems are covered across `01_municipal*` (Uxbridge's home-library service for people
"unable to visit the library … due to disability, illness, or surgery"; Books+ Express; the
Clarington library domain move to `cplma.ca`). **Axis substantially COVERED.**

**The gap: nobody read THE REGIONAL MUNICIPALITY ITSELF as a direct clinical/casework provider.**
Every finder read `durham.ca` as a *policy and subsidy* surface. It is also an *operator*, and the
page below is the proof.

### G1. ⭐⭐ Adult Protective Services (APS) — **Family Services Durham**, a division of the Region
- **What it is:** A free, MCCSS-funded case-management and advocacy service in which an **Adult
  Protection Service Worker (APSW)** is matched one-to-one with an adult who has a developmental
  disability, and works with them **in their own home**.
- **Who runs it:** ⭐ **Family Services Durham — the Region of Durham's own social-services
  division.** Regional/municipal tier, delivering a provincially funded developmental-services
  programme directly rather than contracting it out.
- **Which municipalities:** all eight (a regional service).
- **Catchment:** Durham Region (the Region's own service page).
- **Disability hook — verbatim, and it is a hard diagnostic gate:** *"These services are for adults
  who are **age 18 or older with diagnosed developmental disabilities**. This program provides
  supports to help people reach their full potential, **live as independently as possible** and
  participate in the community."*
- **Programme list, verbatim (the "we carry the body ≠ what it does" leg):** *"We provide the
  following services: **Advocacy · Help with finding resources to meet basic needs · Case
  management · Service co-ordination · Support developing strategies for healthy living ·
  Individual assessment and goal-setting · Individual and family education · Life-skills
  development · Supportive counselling · Information and referrals to other resources**."* And the
  delivery model: *"We match each person in the program with an Adult Protection Service Worker
  (APSW). The client and APSW will: Work together to identify goals and develop a plan to reach
  them. Meet regularly to work towards these goals. Services may be short-term or long-term…
  **Appointments take place at the client's home or at other locations in the community.**"*
- **Ages:** **18+** (stated). Within the 0–65 population from 18 up; no upper age published.
- **Cost:** *"The Ministry of Community and Social Services funds this program. **There is no fee
  for service.**"* ⚠ Note the ministry name on the page is the **pre-2018 "Community and Social
  Services"**, not MCCSS — a small staleness signal on an otherwise current page.
- **How to apply — ⭐ and this is the operational fact:** *"You must apply with **Developmental
  Services Ontario** to be in the APS Program. The following people can start the application:
  **The person in need of services · Their family members · Physicians · Other community
  agencies**. Developmental Services Ontario will confirm eligibility and identify the needs. They
  will send the application to APS staff. APS will contact the person. **Call 1-855-277-2121 to
  apply.**"* **You cannot self-refer to Family Services Durham; the door is DSO.**
- **URLs:** `https://www.durham.ca/living-here/counselling/adults-with-developmental-disabilities-services/`
  — **LOADED-OK** (200, 134,667 bytes, 467 text lines, full body incl. accordions) · parent
  `https://www.durham.ca/living-here/counselling/` — in the enumerated sitemap.
- **Contact:** **1-855-277-2121** (DSO, the application route) · the Region, **605 Rossland Road
  East, Whitby, Ontario L1N 6A3**, **311** within region / **905-668-7711** / **1-800-372-1102**.
- **Currency evidence:** the page sits in the live `durham.ca/sitemap.xml` (2,409 `<loc>`, fetched
  today); site footer *"© 2026 The Regional Municipality of Durham"*. ⚠ **Weakest leg — no dated
  artifact on the page itself**, and the stale ministry name argues the prose has not been revised
  recently. **The programme's existence is solid; the page's last revision is not evidenced.**
- **Confidence:** **HIGH** for existence, eligibility, cost and route; **MEDIUM** for currency.
- **Modality + provenance:** axis sweep → `durham.ca/sitemap.xml` enumeration → the Counselling
  branch, which no prior finder opened. **No WebSearch spent.**
- ⭐⭐ **THIS CLOSES AN OPEN QUESTION A SIBLING FINDER LEFT.** `08_axes_sub_stigma_hunt.md`
  established, first-party, that **Canopy Support Services' Adult Protective Services programme is
  NOT available in Durham** — Canopy's own eligibility reads *"Currently living in Peterborough,
  City of Kawartha Lakes, Northumberland, or Haliburton"* — while Canopy IS Durham's Passport
  agency. That left "then who runs APS in Durham?" hanging. **Answer: the Region does, through
  Family Services Durham.** Both sides quoted; nothing is being corrected, a hole is being filled.
- **Already carried?** `grep -ic 'Family Services Durham\|Adult Protective'` → `local_resources.csv`
  **3**, `programs.csv` **6**. Read individually, **not one is Durham**: the generic `prog_apsw`,
  `prog_catulpa_apsw` + `prog_catulpa_apsw_resource_days` (**Simcoe**),
  `loc_family_services_peel` (**Peel**), `loc_catulpa_passport` (Simcoe), `loc_banyan` (Hamilton),
  `prog_dso`, `prog_passport_baseline`, `prog_passport_full`. ⭐ **We carry the APSW concept and two
  other regions' delivery agents, and NOT Durham's. NEW, and it is the exact shape of row we
  already ship elsewhere.**

### ⚠ One routing observation for the hunt record, not a candidate
`durham.ca`'s own "Living Here" navigation leads with **"211 – Connect with local community
services"** as its first item, above "311". **The Region's own front door for community services
is the index the owner has withdrawn as OUR discovery instrument.** That does not change the
ruling — it is a reason to state the recall loss plainly, which `08_axes_hunt.md` does.

---
# AXIS 5 — EPILEPSY AND OTHER CONDITION ASSOCIATIONS → **4 NEW CANDIDATES + 3 already covered by siblings**

**Epilepsy specifically is DONE, by `06_snowball.md`, and done well:** Epilepsy Durham Region's
whole programme set enumerated from `wp-json` (82 pages with `modified` dates), with **Client
Services** (*"whether you are trying to **apply for government financial assistance**…"* — a
disease charity doing benefits navigation), **Project UPLIFT** (⭐ *"groups of **guardians of
individuals with epilepsy**"* — caregiver-eligible CBT, but *"The next UPLIFT program date is **to
be determined**"*, so **answer it as a waitlist, not as running**), **HOBSCOTCH**, and the
"© 2021 footer vs live `modified` dates" lesson. `06_snowball` also settled **Durham Community
Health Centre** as publishing no disability stream. **Two more are covered by siblings and I did
not re-walk them:** **Alzheimer Society of Durham Region — Young Onset Dementia Adult Day Program
+ Reitman CARERS** (`02_211index_ceh_subagent.md`; ⭐ the file makes the right call that the
organisation *"would be screened OUT as a 65+ body on the name alone"* and the young-onset stream
is squarely in the 0–65 bound) and **Brain Injury Association of Durham Region** (three siblings:
its Homelessness Prevention Program with the Region's own *"people who have experienced a
**cognitive disability**"* wording, its Oshawa address, and its **$2,196,282** Public Accounts
line — and `01_municipal.md`'s catch that the repo's only "Brain Injury Association" row is
**`loc_hbia`, Hamilton — the wrong one**).

## ⭐⭐ THE INSTRUMENT — a full, uncapped, zero-search-cost enumeration of the Durham provider set
The axis needs a **provider set**, and keyword search cannot give one. The Central East Healthline
exposes `alphaListing.aspx?filter=<A-Z>&region=<slug>` — **a complete alphabetical listing per
region with no keyword cap at all.** I ran **all 26 letters × both Durham slugs = 52 fetches, all
HTTP 200 except `filter=X` which is legitimately empty in both** → **1,914 distinct
organisation/service names**. **Zero WebSearch spent.** This is the enumeration instrument the
brief keeps asking for ("enumerate a register; never grep it for the area name") and it should be
inherited by every future area on a healthline.
⚠ **Its trap, measured today:** on the *service-node* pages (`listServices.aspx?id=…`) the platform
renders **two alphabetical runs under one heading** and **the restart is the located-in /
serves-from-outside boundary** — confirmed on node 10719, which runs
`Good Shepherd → OneChurch.to → Salvation Army – Durham Region – Whitby → Toronto-Teesdale` and
then **restarts at `Calvin Presbyterian Church`**. Read as one list it inflates the in-area count.

### H1. ⭐ Parkinson Canada — Durham Region  (**the cleanest new find on this axis: 0 in `data/`, 0 in the entire Durham pool**)
- **What it is:** Locally-held peer support groups for people living with Parkinson's and their
  care partners, run by Parkinson Canada with local volunteer facilitators.
- **Who runs it:** Parkinson Canada (national charity), Durham Region grouping.
- **Which municipalities:** Durham Region (the specific meeting towns are **not published** —
  see the honest limitation below).
- **Catchment (source's words):** *"Area Served: **Durham Region**"*, and the record lists the
  sibling groupings — *"Local support groups are held in: **Durham Region** · Brighton ·
  Haliburton · Northumberland · Peterborough · Kawartha Lakes."*
- **Disability hook — verbatim:** *"For people living with **Parkinson's disease** and their
  **carepartners**"*, and ⭐ **the age-relevant sentence**: *"Some groups are **subject specific
  (young onset, newly diagnosed and care partners)** while others are more general."*
  **"Young onset" is explicitly named** — which is what puts a national body usually read as
  seniors-facing squarely inside the 0–65 bound. Same reasoning the sibling file applied to the
  Alzheimer Society, applied independently here.
- **Ages:** not stated; the young-onset stream is the under-65 entry point.
- **Cost:** *"Fees: **No fees**."*
- **How to apply:** *"**Call for information or to connect with the current local volunteer contact
  for the support group**"*; *"Contact Parkinson Canada for both in-person and online support group
  listings."* ⭐ **That sentence IS the operational fact** — the local contact is a rotating
  volunteer and is deliberately not published, so a family cannot self-serve; they must call.
- **URLs:** `https://www.centraleasthealthline.ca/displayService.aspx?id=161028` — **LOADED-OK**
  (200, 64,758 bytes, full record read) · `https://www.parkinson.ca/support-groups/` —
  **LOADED-OK, 200, 35,014 bytes, but ⚠ it REDIRECTS to
  `https://www.parkinson.ca/resources/support-groups/`** — a path move; store the destination.
- **Contact:** **1-888-664-1974** · `support@parkinson.ca` · admin address *"c/o Parkinson Canada,
  4211 Yonge St, Suite 316, Toronto, ON M2P 2A9"*, *"Wheelchair Accessible"*, *"Mon-Fri 9am-4pm"* ·
  **Karen Lee, President and CEO, `ceo@parkinson.ca`** · languages *"English * French * Chinese
  (Mandarin)"* with *"French reception, programs, and publications"*.
- **Currency evidence:** ⚠ **the weak leg — the registry record is the only source, and a registry
  is STRONG for existence and WEAK for currency.** The national site is live and the toll-free line
  is published, but **I have no dated first-party artifact for the Durham grouping specifically.**
  **Verifier must confirm the group still meets before this ships.**
- **Confidence:** **MEDIUM-HIGH** for existence, catchment, cost and route; **LOW-MEDIUM** for
  currency and for the meeting locations, which are not published anywhere I reached.
- **Modality + provenance:** the 52-fetch A–Z enumeration above.
- **Already carried?** `grep -ic 'Parkinson Canada'` → **0 / 0**, and **0 of the 42 Durham pool
  files mention it.** ⭐ **Completely unswept by six prior modalities. NEW.**

### H2. Oshawa and District Ostomy Association — an in-area, in-person peer group with a named venue
- **What it is:** A volunteer mutual-aid chapter for people with a colostomy, ileostomy or
  urostomy, and their families — monthly meetings, plus **trained visitors who come to you**.
- **Who runs it:** Ostomy Canada Society, Oshawa and District Chapter (charity tier).
- **Which municipalities:** **Oshawa** (meetings) and **Pickering** (clinic); serves the region.
- **Catchment:** *"Area Served: **Durham Region**."*
- **Disability hook — verbatim eligibility, and note how open it is:** *"**Any ostomy patient or
  family member needing service * not necessary to be a member to attend meetings**."* Service:
  *"Mutual aid group for ostomy patients and their families * **trained members visit ostomy
  patients in hospitals and at their homes upon request, with the consent of the physician** *
  group offers help and support for all 3 types of ostomies colostomy, ileostomy, urostomy."*
- **Ages:** not stated / not restricted.
- **Cost:** *"**No fee to attend meetings**."*
- **How to apply:** just attend — *"Meet the **third Wed of month at 7:30pm** * **no meetings July,
  Aug and Dec**"* at *"**St. Paul's Presbyterian Church (lower level) in Oshawa**"*. ⚠ **The
  healthline's own record carries TWO different venues** — the mailing address block says
  *"Hearth Place Cancer Centre, 86 Colborne St W, Oshawa"* (*"Elevator, accessible parking,
  washroom and entrance"*) while the meetings line says St. Paul's Presbyterian. **Both quoted;
  neither picked. A verifier must ask which is current.**
- ⭐ **A second, separately-located service inside the same record, which is the "we carry the body
  ≠ what it does" leg:** *"**Ostomy Clinic 3rd Thu of the month at The Medical Supplies Store, 635
  Kingston Rd, Pickering * 10am-2pm call for appointment 905 839 6200**."*
- **URLs:** `https://www.centraleasthealthline.ca/displayService.aspx?id=51119` — **LOADED-OK**
  (200, 66,714 bytes) · `https://www.ostomycanada.ca/chapters/` — ⚠ **HTTP 404 (77,066 bytes — a
  full-chrome 404 that would clear a byte-floor check; verified by its title, not its size).
  That path is MY GUESS and its failure is not evidence of anything.** The chapter's own page was
  **not reached** — recorded as an open leg, not laundered.
- **Contact:** head office **1-888-969-9698** · **Wayne O'Boyle, Treasurer, `wboboyle@gmail.com`** ·
  **Donna Bent, Newsletter Editor, 905-243-7552, `donnabingo10@gmail.com`** · mailing
  *"c/o Oshawa and District Ostomy Chapter, 1000 Simcoe St N, PO Box 96520, Oshawa, ON L1G 4W0"*.
- **Currency evidence:** ⚠ **registry-only. WEAK.** A live newsletter editor with a named phone is
  suggestive, not dated. **Verifier: one call.**
- **Confidence:** **MEDIUM** — existence and structure high, venue contradictory, currency weak,
  own-site leg not obtained.
- **Already carried?** `grep -ic 'ostomy'` → `local_resources.csv` **0**; `programs.csv` **5**, and
  **all five are device/waste rows** (`prog_adp`, `prog_toronto_tess_medical_items`,
  `prog_halton_healthcare_bag_tags`, `prog_vaughan_medical_waste_exemption`,
  `prog_enhanced_respite`) — **we carry ostomy SUPPLIES and no ostomy PEER SUPPORT anywhere in the
  province. NEW.**

### H3. ⭐ March of Dimes Canada — the THREE Durham condition-specific units (we carry the body, and none of these)
`grep -i 'march of dimes' data/local_resources.csv` returns **Hamilton employment
(`loc_modc_employment`) and York Region (`loc_mod_york`)** — plus MODC appearing inside
`loc_york_simcoe_brain_injury`. ⭐ **No Durham unit is carried.** The A–Z enumeration found
**seven** MODC bodies in the two Durham slugs; three are condition-specific groups and belong here
(the two supportive-housing ones and Durham Outreach belong to other axes and are flagged, not
double-authored):
| unit | verbatim eligibility | where / when | cost | contact | healthline id |
|---|---|---|---|---|---|
| **Durham/Ajax Post-Polio Chapter** | *"anyone affected by or has interest in polio"*; service *"For those impacted by polio as a **survivor, relative, caregiver**, health care provider, volunteer or friend"* | **Parkland Ajax, 3 Rossland Rd W, Ajax L1Z 0V1**, Wheelchair Accessible, *"**Fourth Tue of month at 1pm**"* | *"**Free**"* | `polio@marchofdimes.ca` · 1-800-540-6666 | **166682** |
| **Durham/Oshawa After Stroke Peer Support Group** | *"**Stroke survivors, caregivers** and people interested in stroke"* | **Cedar Croft Place, Oshawa**, Wheelchair Accessible, *"Call for hours"* | *"**Free**"* | `afterstroke@marchofdimes.ca` · 1-800-540-6666 | **178925** |
| **Whitby — Aphasia and Communication Disabilities Program (ACDP)** | communication disability after stroke/ABI | **Westminster United Church, 1850 Rossland Rd E, Whitby L1N 3P2**, Wheelchair Accessible | not stated | **289-241-0433** · `acdp@marchofdimes.ca` · `marchofdimes.ca/acdp` | **166534** |
- ⚠⚠ **Read for exclusions, and this one is easy to miss: BOTH peer groups say registration is
  mandatory.** Post-Polio: *"**registration required, no drop-ins**."* After Stroke: *"registration
  requires [sic], **not a drop in program**."* **A family cannot just turn up.** (The `[sic]` is in
  the source.)
- **Own-site leg — partially obtained, and here is exactly how far it got:**
  `https://www.marchofdimes.ca/en-ca/programs/afterstroke` — **LOADED-OK via `r.jina.ai`**, and it
  confirms the programme first-party: *"Our **After Stroke coordinators work one-on-one with stroke
  survivors and their families** to connect them with: a personalized recovery plan, resources in
  their community, and a network of support"*, pointing to **`afterstroke.ca`** as the real
  programme site. `…/programs/aphasia` returned a genuine **"Page not found"** — **my guessed path,
  not a dead programme**; the healthline gives the real one as `marchofdimes.ca/acdp`.
- ⚠⚠ **NEW BLOCKED-200 VARIANT, and it is not in the brief's list of four — record it.**
  `www.marchofdimes.ca` serves **HTTP 200 with a 212-byte body** to `curl --compressed`:
  `<html><head><META NAME="robots" CONTENT="noindex,nofollow"><script src="/_Incapsula_Resource?SWJIYLWA=…"></script><body></body></html>`
  — an **Imperva/Incapsula JS challenge with an EMPTY `<body>`**. It clears a status check, clears
  a block-string check (no "Access Denied", no "Just a moment", no Cloudflare markers), and is not
  zero bytes. **The site root returns 953 bytes and `sitemap.xml` returns the same 212-byte
  challenge**, so sitemap enumeration is unavailable here. `r.jina.ai` clears it.
  **This is the brief's "verify by the presence of the content you came for" rule in its purest
  form: three different URLs, three identical 200s, zero content.**
- **Confidence:** **MEDIUM-HIGH** on all three (registry + a confirming national programme page for
  After Stroke); **currency is registry-grade for the Durham groups specifically.**
- **Already carried?** **All three NEW.**
- **Flagged to other axes, not authored here:** *March of Dimes Canada – Whitby Supportive Housing*
  and *– Oshawa Supportive Housing* (housing) and *– Durham Outreach* (id 151783, general).
  ⚠ **Both supportive-housing units need the brief's exclusion read** — this wave already measured
  a supportive-housing programme excluding *"a significant cognitive/intellectual impairment as a
  primary diagnosis."* **Do not assume they accept developmental disability.**

### H4. Vision Loss Rehabilitation Canada — **Whitby** (a Durham office of a body we carry elsewhere)
- **What it is:** The clinical arm of vision-loss services — orientation and mobility, independent
  living skills, low-vision therapy — with a Whitby location.
- **Which municipality:** **Whitby**; healthline id **224832**, surfaced by the A–Z enumeration.
- **Already carried? — and this is a CATCHMENT finding, both sides quoted:** `grep -i 'Vision Loss
  Rehabilitation' data/local_resources.csv` → **2 hits, and neither is Durham**:
  **`loc_vlro_halton_peel` — "Vision Loss Rehabilitation Ontario — *Halton/Peel office*"**, and
  `loc_capability_support_services` (Hamilton). **We carry the organisation's Halton/Peel office
  and not its Whitby one. NEW as a Durham location.**
- ⚠ **HONEST LIMITATION — I did not open record 224832 or a first-party VLRC Whitby page**, and my
  guess `vlrehab.ca` **failed DNS** (recorded so nobody reads a failed guess as an absence; the
  real domain is `visionlossrehab.ca`). **This is a LEAD at the required standard for a lead, not
  a find.** A verifier needs the address, phone, referral route and whether it is OHIP/CNIB-gated.
- **Confidence:** **LOW-MEDIUM.** Existence and municipality: good. Everything else: unread.

### Also surfaced by the A–Z enumeration, dispositioned so nobody re-walks them
- **Bereaved Families of Ontario – Durham Region** — `grep 'Bereaved Families'` → **3 rows already
  in `data/`**; Durham catchment unchecked. **Handed on, not authored.**
- **Advanced HEARING Ontario — Ajax · Oshawa · Pickering · Uxbridge · Whitby** (five locations) —
  **private hearing clinics**, i.e. the **fee-for-service agency layer** (axis 4), not a condition
  association. `grep` → **0 hits**. Recorded as a lead for that axis.
- **Durham Elder Abuse Network (DEAN)** — **OUT on the 65+ population bound**, recorded so it is
  not rediscovered as a gap.
- **Canadian Mental Health Association – Durham** — already throughout the pool.

---
---

# ⬛⬛ THE EIGHTEEN-AXIS TABLE — Durham, complete

**This is the modality's exit condition.** Every axis in `notes/w1_pool/00_category_axes.md` gets
exactly one of: **candidates** · a **verified absence** meeting the full bar (grain · own-site leg
over an enumerated provider set · method · "no programme keyed to disability" distinguished from
"no help available") · or **"not applicable, and here is the check."**
**A blank against an axis would be a finding about the sweep, not about the area — there are none.**

Column key: **VERDICT** = what the axis produced · **BASIS** = the grain/method that supports it ·
**211 COST** = whether the withdrawn index would plausibly have added recall here, stated rather
than absorbed · **FILE** = where the evidence lives.

| # | axis | VERDICT | BASIS — grain · method · the load-bearing quote | 211 COST | FILE |
|---|---|---|---|---|---|
| 1 | **Indigenous-specific services** | **4 CANDIDATES + 1 catchment EDIT + 1 grain-named absence + 1 NAMED UNSETTLED** | MNO Whitby office · MNO **ELCC Developmental Resource Consultant** (*"Specialized placement for children with exceptionalities · Mental health or learning disabilities"*) · MNO Developmental Services & Support · EDIT: `prog_mno_community_support_services_simcoe` is province-wide, not Midland-only. **Absence:** no OFIFC Friendship Centre in Durham — grain = the OFIFC membership register, method = own-site fetch + 53-page WP enumeration, **honestly downgraded** because the centre roster renders from a JS map. **NOT "no help available":** the MNO Whitby office is staffed and wheelchair-accessible, and Dnaagdawenmag Binnoojiiyag names Scugog Island. ⚠ **UNSETTLED and named: does MSIFN administer its own social assistance?** — 5 of 6 search hits were on banned hosts. **Do not ship "Durham Region delivers OW to everyone in Durham."** | **HIGH** — the one instrument that would settle the MSIFN question is the banned index | `08_axes.md` §1 |
| 2 | **The francophone axis** | **1 CANDIDATE + 3 annotations + 1 verified absence + 1 dissolution traced** | **Absence:** no part of Durham is a designated AREA — grain = the complete **25-item Table to s.1 of O. Reg. 272/25** (in force 1 Jan 2026) **enumerated in full**, plus the 2029 substitutions; method = e-Laws via `r.jina.ai` (JS shell to curl). **Candidate:** **Catholic Family Services of Durham** is Durham's ONLY designated AGENCY — O. Reg. 398/93 **item 25.1**, found by enumerating **296 items / 251 live** and filtering for missing geographic limiters. ⚠⚠ **And its entire French website is Lorem Ipsum on all 8 French URLs** — route francophone families to **1-877-282-8932**, never to the French pages. Annotations: **`158. Ontario Health atHome` is designated with NO scoping clause** (Whitby branch = a statutory French right, uncarried) · **Autism Society Ontario** designated for OAP navigation · **Centres d'Accueil Héritage** (Oshawa site, 55+ ⇒ the 55–65 band is IN). **Entité 4 is dissolved** into CPSSF (2025); any pre-2025 reference is stale. | LOW — designation is a legal register, not an index question | `08_axes_sub_franco.md` |
| 3 | **EarlyON specialized developmental streams** | **1 NEW CANDIDATE + the stream layer already covered** | **NEW: Infant & Child Development Program** (Region's Health Dept) — free, home-visiting, birth-to-school-entry, **no diagnosis gate**, self-referral; two dated first-party PDFs (`/ModDate 2025-10-23`); ⚠ **three different trunk phone numbers and two different postal codes across the Region's own three artifacts, all quoted.** Already covered by siblings: the four **Special Needs Resourcing** agencies (CDBS · RFECY · Grandview Preschool Outreach · Surrey Place Blind-Low Vision) and the SmartStart Hub's 8 MCCSS formal partners. | LOW — this layer is published by the Region and by MCCSS | `08_axes.md` §3 · `04_provlocal.md` · `02_211index_smartstart_subagent.md` |
| 4 | **The fee-for-service agency layer** | **3 CANDIDATES + 1 STALE-SURFACE warning + 5 new leads** | Sellers swept (the half nobody had): **Sunshine Learning Centre** (Ajax + Whitby; ⚠ **no fee schedule published — say so, don't assume**) · **ABA Kids / KidsClinic** (OAP-approved; ⚠ names **5 of 8** municipalities — **Brock, Scugog, Uxbridge excluded**) · **Nexus ABA** (in-home, reaches Clarington) — **explicitly a LEAD, not a find: its three location URLs were NOT loaded.** Brokerage leg was already done by `04_provlocal`. ⛔ **`durham-autism.org` is a NEGATIVE ROW** — HTTP 200, full body, and **stale since ~2014** (meeting dates "November 28, 2014", 1-in-68 prevalence, IBI as a live provincial programme). **Do not harvest its clinician directory — three of the eleven are in Peterborough.** New leads: **Advanced HEARING Ontario ×5 locations** (Ajax/Oshawa/Pickering/Uxbridge/Whitby). | **HIGH** — private vendors appear in no government index; this is the layer the index reached best | `08_axes.md` §4 |
| 5 | **Epilepsy and other condition associations** | **4 NEW CANDIDATES + 3 covered by siblings** | ⭐ Provider set built by a **52-fetch A–Z healthline enumeration (26 letters × 2 Durham slugs, 1,914 distinct names, uncapped, ZERO WebSearch)**. NEW: **Parkinson Canada – Durham Region** (*"subject specific (**young onset**, newly diagnosed and care partners)"*, no fees) — **0 in `data/` and 0 in all 42 prior pool files** · **Oshawa & District Ostomy Association** (we carry ostomy *supplies* in 5 rows and no ostomy *peer support* province-wide) · **3 March of Dimes Durham units** (Post-Polio Ajax · After Stroke Oshawa · Aphasia Whitby — ⚠ **both peer groups require registration, "no drop-ins"**) · **VLRC Whitby** (LEAD; we carry the Halton/Peel office, not this one). Covered by siblings: **Epilepsy Durham Region**'s full programme set, **Alzheimer Society Young-Onset**, **Brain Injury Association of Durham**. | MEDIUM — small volunteer chapters are exactly what an index carries best | `08_axes.md` §5 · `06_snowball.md` · `02_211index_ceh_subagent.md` |
| 6 | **Home-delivered meals** | **1 CANDIDATE + an honest "no disability-keyed stream" + 1 weak absence** | **CCD Meals on Wheels** — first-party, fact sheet `/ModDate 2026-04-06`, **"Seniors and Adults (16 +)" ⇒ NOT seniors-only**, hot $12 / frozen packages $63–$80.50, **delivery free**, textures incl. **minced/pureed**; ⭐ **"Brock Township delivers hot meals on Wednesdays only."** ⚠ **The honest reading: there is NO disability eligibility clause** — the page says *"You don't need to meet any requirements to get started"* while the fact sheet lists two administrative requirements (both quoted, not reconciled). Per the universal-service rule that is **"no programme keyed to disability", NOT "no help available."** **Absence (weak, and labelled weak):** no second meals provider — grain = the healthline A–Z letter **M**, 86 + 66 records read; **downgraded** because a meal round inside another organisation sits under a different letter. | **HIGHEST** — "unable to leave the home" is *structurally* an eligibility clause and never a name or tag | `08_axes.md` §6 |
| 7 | **SEAC rosters** | **COVERED to the bar by a sibling; 2 verified absences among them** | All four boards. **DDSB** 7 associations + the by-law *"associations must be **no fee for services**"* (which makes the roster a curated free-services list) · **DCDSB** 7, and **it seats service providers where DDSB seats parent associations — two materially different lists**. ⭐ **Verified absence ×2, established independently: NO Durham-serving body sits on either French board's CCÉS** (Viamonde from its adopted minutes PDF of 2026-04-07; MonAvenir from a page `modified` 2026-08-12). One level deeper, every member association is dispositioned. ⚠ **Standing caveat: DDSB SEAC may seat 12 and seats 7 — the roster is UNDER-FULL, so its silence is not evidence.** | LOW — a board roster is not an index product | `06_snowball_sub_seac.md` |
| 8 | **Volunteer transport** | **1 CANDIDATE + ⭐ A REFUTATION of the pool's own "suspended" record** | **CCD Volunteer Driver + Assisted Transportation**, first-party. **Both sides quoted:** the index record (*"currently closed to new requests… anticipates… Spring of 2026"*, stamped 2026-04-19) **vs** CCD's live page (`modified` **2026-07-31**) and a fact sheet named **`Transportation-Fact-Sheet-Aug1-2026.pdf`** (`/ModDate` 2026-07-31) carrying a current fee schedule and a live Caredove intake. ⭐ **Ship it as OPEN, sourced first-party** — with the honest residual that CCD publishes no "reopened" notice either. Prices, five quoted exclusions, and ⚠ **three conflicting age floors inside CCD's own estate (16 corporate / 18 transport / 16 meals)** — *the floor is per-service.* | **HIGHEST** — *"unable to use public transportation due to needs related to aging, physical and/or mental health"* is a pure eligibility-prose hook | `08_axes.md` §8 |
| 9 | **Adapted sport and recreation** | **8+ CANDIDATES + 1 verified absence + 1 quiet ending caught** | ⭐ **Pickering FC All Abilities** — the largest adapted-soccer programme in the sweep, 5 streams incl. **B1/B2/B3-classified blind football**, 12 dated 2026 sessions · **Abilities Centre**: ~25 programmes, **TR in Summer** (4 blocks, **Jun 29 → Aug 21 2026, M–F 9–3, FREE for DDSB/DCDSB students**), **Thrive** (DSO-gated), Community Connections · **Durham Region Challenger Baseball** · **Born This Way Dance** (4 levels, $80) · ⭐ **Parasport Games Legacy Fund — a Durham-only, disability-gated recreation subsidy, up to $500/yr per child.** ⛔ **Oshawa Kicks "All Abilities" QUIETLY ENDED** — ran 2025, absent from the 2026 offering, **and `/allabilities` still returns HTTP 200 (a SportsEngine sign-in page)**. **Verified absence:** Durham Rowing has no para-rowing (complete 11-page sitemap; `/para-rowing` 404). Municipal layer (Ajax sledge hockey, adapted equipment loan, multisensory drop-in) already in `01_municipal.md`. | MEDIUM — clubs without websites (Steelhawks, Durham Attack) are exactly what the index carried | `07_browser_sub_rec.md` · `01_municipal.md` |
| 10 | **Hospice-palliative under 65** | **3 CANDIDATES + 2 "live-looking but NOT OPEN" caught + the paediatric answer** | Scope test applied: **none of the three imposes an age floor**. **VON Durham Hospice** (⚠ **PCCT is NOT region-wide** — Clarington/Brock/Scugog/Uxbridge only, *"early stages of expanding into Oshawa and Whitby"*; **a Pickering or Ajax family is outside it**) · **Oak Ridges Hospice** (Port Perry, the only residential hospice actually open, free) · **Lakeridge Health palliative** ×2 sites. ⛔ **Hospice Whitby and Marigold are CAPITAL CAMPAIGNS, not services** — *"will be built"*, *"Once constructed"*; and **Marigold absorbed the ~20-year-old "Durham Hospice"**, so anything routing a family there routes to a construction site. **Paediatric:** Durham has no paediatric residential hospice; Philip Aziz / Emily's House (Toronto) claims Durham catchment. | MEDIUM | `08_axes_sub_stigma.md` |
| 11 | **Sexuality and relationships** ⚠*stigmatised* | **CANDIDATES — a whole service line** | ⭐⭐ **Lake Ridge Community Support Services — S.A.F.E. Hub (Sexuality Awareness for Everyone)**, Whitby: **five groups** for adults with intellectual disability / ASD — Healthy Sexuality · Dating 101 · Healthy Relationships · Puberty · Lasting Friendships, plus 1:1 from **$7,079.29**; ⭐ **free with a DSO referral, $854–$976 without**; **future-dated cohorts Sep 2026 – Mar 2027** (the strongest currency leg available). **The stigmatised-class rule was applied as required**: the own-site read of an enumerated provider set was run as a REQUIRED leg, not a fallback — and it is why a whole service line was found that **sits in NO index node at all**. ⚠ The healthline has **no leaf** for relationship/sexuality education, and node 10455 (LGBTQ+) returned **zero** Durham bodies while **Pflag Durham Region** and **Durham Alliance Outreach** demonstrably operate in Oshawa — so the index leg here was not merely weak, it was absent. | **HIGH by design** — the axis exists because indexes structurally under-recall here (11 live programmes in one area appeared in none of four indexes) | `08_axes_sub_stigma2.md` §1 |
| 12 | **Justice involvement** ⚠*stigmatised* | **CANDIDATES + 1 verified absence** | ⭐ **DMHS Court Support Services** at the **Oshawa courthouse** — mental-health court support, a youth stream and **court diversion**, free, record updated **2026-07-20**, now inside Lakeridge Health. Plus **John Howard Society Durham's 42 enumerated programmes** (Direct Accountability · Extrajudicial Measures ×3 · ⭐ **Sex Trade Housing Support**, which carries an explicit disability-inclusion clause). **Verified absence: Victim Services of Durham Region has NO disability stream** — grain = the organisation region-wide (Durham's single police-based victim-services agency); method = own-site read of its **complete published programme list** (Crisis Response · System Navigation · VQRP+ · Human Trafficking · CYAC · Missing Persons · Prevention · The Nest · STEP) **plus** the healthline eligibility field, both read in full. **None is keyed to disability**, and ⭐ **its own inclusion promise omits disability** — a finding about the programme's design, not about whether help exists. | **HIGH by design** | `08_axes_sub_stigma2.md` §2 |
| 13 | **Emergency-services registries** | **2 CANDIDATES + 1 routing DEFECT + 1 verified absence + the T9-1-1 question CLOSED** | ⭐ **DRPS Autism Registry** and **DRPS Vulnerable Person Registry** — a hole three prior finders flagged and could not fill; found by enumerating `drps.ca/sitemap.xml` (**886 `<loc>`**) with **no WebSearch**. `data/` held **nine such rows across five areas and zero for Durham.** ⭐ The VPR page positions itself as a **free complement to the paid MedicAlert product** — the cost distinction that is the row's whole value. ⚠⚠ **ROUTING DEFECT: both registries' "register" buttons carry the IDENTICAL href to one Coplogic report-type, and the destination resolves to a generic incident-report start page** — **the row must carry the phone route (1-888-579-1520, press 0) and must not promise a working online form.** **Verified absence:** no municipal FIRE service runs a registry — grain = all eight municipalities' own sites, method = **sitemap enumeration of all eight** (Ajax 151+64 via a Yoast *index*, Brock 318, Clarington 752, Oshawa 757, Pickering 685, Scugog 679, Uxbridge 179 via a WebGuide *index*, Whitby 847) — ⚠ **Clarington's `/vulnerable-occupancies/` is a FALSE FRIEND** (an Ontario Fire Code *building* regime). **NOT "no help":** Oshawa Fire publishes a People-with-Disabilities page and free **Think Ahead** home visits (⭐ direct mailbox **`thinkahead@oshawa.ca`**), Ajax Fire offers free alarm inspection to anyone. **T9-1-1 (round 1's open item) CLOSED:** both sides quoted — the national operator says Ontario is province-wide (page `modified` **2023-04-11**) vs **DRPS's own dated release of 2026-06-25**: *"voice calling is currently the only way to reach 9-1-1"*, real-time text *"not yet available"*. ⭐ **And the finding that matters more: neither DRPS (886-URL sitemap) nor `durham.ca` (3 pages regex-scanned) mentions T9-1-1 at all — the only place a Durham family is told is a municipal fire page.** **Do not tell a Durham family they can text 9-1-1.** | MEDIUM — a DRPS record on a banned host appears to discuss T9-1-1; not opened | `08_axes.md` §13 + §T9-1-1 |
| 14 | **DTC / RDSP help** | **1 CANDIDATE + a VERIFIED ABSENCE on the narrow question** | **Absence:** no Durham agency sits with a family and completes a **T2201** or opens an **RDSP** — grain = all eight municipalities on the axis's narrow question; method = the Region's **own** DTC page + own-site reads of the plausible provider set + the healthline taxonomy, **which has no leaf for this at all**. ⭐ **The decisive evidence is the Region answering the question by pointing OUTSIDE Durham** — it names seven federally-funded navigators, none local. **Candidate:** the Region's **Mobile ID and Benefits Access Hubs** — a travelling one-stop where a resident can get ID, file taxes, open an RESP/CLB and **apply for disability benefits** in one visit, with **Service Canada on site taking Canada Disability Benefit and CDCP-for-DTC-holders applications, Oct–Nov 2026** (dated), plus a municipality-by-municipality CVITP / ID-clinic map. Also on this axis from axis 1: **MNO CSS coordinators help with "filling out forms, applying for … ODSP Forms."** | **HIGH** — a "we help with the DTC" clause almost always lives in eligibility prose | `08_axes_sub_stigma2.md` §3 |
| 15 | **Food security with a disability hook** | **5 CANDIDATES with a real hook** | ⭐ **Columbus Community United Church** — delivery **for people who cannot reach a food bank** · **Community Living Oshawa/Clarington** — food delivered **by the disability support team** · **CCD Community Food Box** (free weekly delivery, region-wide) + CCD **Mobile Food Market**. ⭐ **INSTRUMENT: a GraphQL endpoint behind Feed the Need in Durham's Vue single-page app enumerated all 63 member agencies at zero search cost** — the brief's "a JS-only search box is a REST endpoint you have not found yet", paying off again. Also: **St. Andrew's Whitby** and **St. Vincent de Paul (St. Gertrude's)** deliver; and a **closed-door agency food-bank layer** (CMHA Durham · DMHS · ACDR · Durham CHC · ⭐ **Durham Alliance Outreach, a 2SLGBTQI food bank**) that no public list carries. ⚠⚠ **The Region's own food page routes the disability-keyed question to the banned instrument, verbatim: *"food programs for seniors, people with disabilities, and those with special dietary needs"* are at **211 Durham**.** ⚠ Unsettled: CCD's food-box eligibility — **the operator says universal, the index says needs-based; both quoted.** | **HIGHEST** — a delivery-for-the-homebound clause is eligibility prose by construction | `08_axes_sub_stigma2.md` §4 |
| 16 | **Service-dog organisations** | **VERIFIED ABSENCE + 2 serving-from-outside candidates + 1 correction** | **Absence: no service-dog organisation is BASED in Durham** — grain = an organisation located in any of the eight municipalities; method = **three legs**: healthline node **10977 "Service Animals"** both slugs (**the located-in run is EMPTY in both**; all four records are filed *"located outside… but provide service to"*), a **provider registry** (*Service Dog Providers in Ontario*, read as text through `r.jina.ai`, listing the five CAGADS-supported Ontario programmes — **none in Durham**), and one targeted WebSearch returning only commercial obedience kennels (out of scope). ⭐ **"No organisation here" ≠ "no dog available":** **Lions Foundation Dog Guides** (Oakville, *"All of Canada"*, **free**, seven programmes — **autism 3–12, seizure 10+**) places dogs with Durham families, and **COPE's three-hour Barrie radius** reaches Durham. ⚠ **Canadian Guide Dogs for the Blind's claimed Durham catchment is CONTRADICTED by the registry's 200 km-of-Ottawa cap — flagged, not asserted, because a difference cannot be evidenced from one side.** ⚠ **Registry caveat applied and stated: the provider PDF is October 2019 — STRONG for existence, WEAK for currency.** | MEDIUM — a handler-support group hosted inside another agency would carry its hook in eligibility prose only | `08_axes_sub_stigma2.md` §5 |
| 17 | **Military-family / MFRC** | **NOT "not applicable" — 2 CANDIDATES, Durham NAMED in the catchment** | ⭐ *"The area of responsibility for the **Toronto MFRC** … includes the City of Toronto and the **Regions of Halton, Peel, York, and Durham**."* — first-party, and it makes an axis everyone would have dismissed live. **Serving-from-outside, explicitly in scope.** Covers *"Regular and **Reserve** Force members, **Veterans**, Defence Team civilian employees, and their families"*, and its own CAF-community list names **The Ontario Regiment** (Oshawa). ⭐⭐ **SOT National Child & Youth Disability Reimbursement Program** — **up to $2,500/child/fiscal year**, with **three dated FY2026-27 application windows** (window 2 opens **15 Oct 2026**) — and ⚠ **it EXCLUDES camps, respite and tutoring**, the three things a caregiver would most expect, and *"does not guarantee funding"* because it is donation-funded. ⚠ **Instrument: `cafconnection.ca` → `cfmws.ca` and `torontomfrc.ca` → `cfmws.ca/toronto`; a 404 on any old deep link means "URL moved."** ⚠ URL repoint: the CFMWS grant path 301s to `supportourtroops.ca/Get-Support/**Special-Needs-Grant**` — different host AND different name. **What IS absent:** no base and no MFRC located in Durham — grain = the CFMWS community estate, method = first-party enumeration. `data/` holds one MFRC row, **`loc_borden_mfrc`, service_area Simcoe-only.** | LOW — the CAF estate is not indexed by 211 | `08_axes.md` §17 |
| 18 | **Institutions as provider surfaces** | **1 NEW CANDIDATE + the rest covered, incl. 2 verified absences** | ⭐⭐ **The gap nobody saw: the REGION ITSELF as a direct clinical/casework provider.** **Adult Protective Services — Family Services Durham**: free, MCCSS-funded, **18+ with diagnosed developmental disabilities**, an APSW matched one-to-one, *"Appointments take place at the client's home"*; **the door is DSO, 1-855-277-2121, not self-referral.** ⭐ **This CLOSES a sibling's open question** — `08_axes_sub_stigma_hunt.md` had proved Canopy's APS **excludes Durham** while Canopy IS Durham's Passport agency, leaving "then who?" hanging. **We carry `prog_apsw` and Simcoe's and Peel's delivery agents, and not Durham's.** Already covered: **Ontario Shores** (Dual Diagnosis Service + Outreach, IPS self-referral, Grove School) · **Lakeridge Health** (FASD, FUNN, Genetics, Durham Amaze, DASIY, Botox, Amputee) · **Durham College** (DC Kids Speech & Language, public Dental) · **four school boards** · **libraries** (Uxbridge's home service for those *"unable to visit the library … due to disability, illness, or surgery"*). **Verified absences ×2: Ontario Tech and Trent Durham GTA have no community-facing clinic surface.** | MEDIUM | `08_axes.md` §18 · `06_snowball_sub_inst.md` · `07_browser_sub_lakeridge.md` |

## Reading the table
- **18 / 18 axes carry a verdict. Zero blanks.**
- **Verified absences: 11**, each with grain + method + the universal-service distinction:
  Friendship Centre (⚠ self-downgraded) · francophone AREA designation · two French-board CCÉS
  rosters · municipal fire registries · second meals provider (⚠ labelled weak) · para-rowing ·
  Victim Services disability stream · DTC/RDSP form help · Durham-based service-dog body · no
  base/MFRC in Durham · no community clinic at Ontario Tech and at Trent.
- **"Not applicable" was claimed ZERO times.** The two axes that looked N/A on their face —
  **military-family** and **Indigenous-specific** — both turned out to be live, which is exactly
  the failure mode the checklist exists to catch.
- ⚠ **Three axes carry a NAMED UNSETTLED item rather than a false closure:** MSIFN's social
  assistance (axis 1), the DRPS Coplogic routing defect (axis 13), and whether CCD's Assisted
  Transportation formally reopened (axis 8). **Each names the one phone call that settles it.**
- **The 211 ban costs this modality most on axes 6, 8, 14 and 15** — in all four the disability
  hook is *structurally* an eligibility clause ("unable to leave the home", "unable to use
  conventional transit", "we help you apply"), never a name, a classification or a tag. Every
  absence on those axes is downgraded in its own row and in `08_axes_hunt.md`.

## ⭐⭐ ONE CROSS-AXIS FINDING THAT IS NOT AN AXIS VERDICT — a PUBLICATION gap, not an entitlement gap
Surfaced by `08_axes_sub_stigma2` on the service-dog axis and worth pulling up here because it is
an **answer we could give a Durham family tomorrow**: **Durham Region's Ontario Works benefits page
omits the MANDATORY guide-dog benefit** under **O. Reg. 134/98 s.55** — which our carried **Toronto**
row prices at **$84/month**. Both sides are quoted in that file. ⚠ **This is a publication gap at
the Region, not an entitlement gap in law** — the benefit is mandatory province-wide, so a Durham
recipient with a guide dog is entitled whether or not `durham.ca` says so. **Unsettled and named:
whether Durham OW actually pays it.** One call to the Region's OW line settles it. **Do not write
this up as "Durham does not offer the guide-dog benefit."**

## New axes this area EXPORTS to the standing checklist
Per the checklist's own rule that every area appends what it finds, Durham proposes **three**:
1. **Accessible-emergency-communication status (T9-1-1 / NG9-1-1) at the PSAP grain.** It is
   in-population, requires **advance registration with a third party (the wireless carrier)**, and
   in Durham **the police service that runs the PSAP does not publish it while a municipal fire
   department does.** A per-area check of who publishes it — and whether native texting is live —
   is a real, findable, municipal-grain fact families do not know exists.
2. **The upper-tier municipality as a DIRECT clinical/casework provider, not only as a
   policy-and-subsidy surface.** Durham runs **APS**, **Infant & Child Development** and **CDBS**
   itself. Every finder in this area read `durham.ca` for subsidies; the Counselling and Health
   branches were opened by nobody until this file.
3. **Condition-specific NATIONAL charities' local chapters, enumerated alphabetically rather than
   searched.** Parkinson Canada, Ostomy Canada and three March of Dimes units were invisible to six
   modalities and fell out of one A–Z pass. The **healthline `alphaListing.aspx` is uncapped** and
   should be a standing instrument.
