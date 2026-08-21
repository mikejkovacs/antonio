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
