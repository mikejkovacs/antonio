# London (City of London + County of Middlesex) — PASS 2, the seven thin axes

Finder: pass-2 drilling agent, 2026-08-21. Read `00_finder_brief.md` + `00_pass2_brief.md`
+ `london/00_phase_a.md`.

**Blocks below are in the parsed format. Organisation name FIRST, em-dash, then the why.**

⚠⚠ **THE FIRST FINDING OF THIS PASS IS ABOUT THE PASS ITSELF, and it changes what "thin" means
here.** My task said these seven axes produced 0–1 rows. **That is true of the REGISTER and false
of the CORPUS.** Pass 1's `08_axes.md` swept six of the seven and wrote full evidence blocks for
La ribambelle, SWOMFRC, the National Child and Youth Disability Reimbursement Program, Autism Dog
Services, CLL Social Sexual Awareness Classes and CLL Fee For Service. **Every one of them was
lost by the extractor**, because each heading reads `### ⭐ CANDIDATE — <the actual name>` and
`clean_name()` strips the star, splits at the em-dash, and keeps `CANDIDATE`. Only 8 rows in the
whole register (L100–L107) come from `08_axes*`, and none of them is on my seven axes.
**So axes 2 (francophone), 11 (sexuality), 14 (DTC/RDSP), 16 (service dogs) and 17 (military) were
NOT blind spots in the sweep — they were blind spots in the PARSER.** I re-verify and re-emit them
below in parser-clean form, and then drill past where pass 1 stopped. The genuinely unswept axis
is **hospice**, which appears in no pass-1 heading at all.

---

# AXIS — FRANCOPHONE

Pass 1 settled the LAW (O. Reg. 272/25 item 14: the designated area is the City of London and
nothing else; the eight Middlesex municipalities are outside it) and found one designated agency
under O. Reg. 398/93 that is in scope (La ribambelle). **It did not find a single francophone
service with a live disability hook.** I found three, and the shape of the answer is the
opposite of the law's: **the FLSA right stops at London's boundary, but every francophone
SERVICE I verified serves Middlesex too.** Right ≠ availability, and here availability is wider
than the right.

### Accès Franco-Santé London (AFSL) — the francophone front door to health and social services, and its own catchment sentence covers Middlesex while the FLSA designation does not
- **What it is:** a staffed central access point where a francophone family gets information,
  coordination and navigation into the health and social-services systems, in French — including
  a French-language mental-health-and-addictions system navigator seconded from CMHA Thames
  Valley and a francophone health promoter seconded from London InterCommunity Health Centre.
- **Who runs it:** a partnership hosted at the Carrefour communautaire francophone de London
  (CCFL), **funded by Ontario Health** ("Le soutien pour Accès Franco-Santé London est fourni par
  Santé Ontario"). Charity / health-system-funded tier.
- **Which municipality:** based in the **City of London**, 920 Huron Street — ⚠ the same address
  as CCFL, and (see the TVCC block) the address TVCC sends francophone autism families to.
- **Catchment:** its own words, twice and in two places. Service page: *"un point d'accès central
  pour l'information, la coordination et la navigation dans les systèmes de santé et sociaux pour
  **la communauté francophone du sud-ouest de l'Ontario**."* Social-services index page, as a
  standalone line: *"**Nous desservons London et les comtés environnants.**"* ⚠⚠ **That sentence
  is the finding for the city/county split on this axis: AFSL says it serves London AND the
  surrounding counties, so a Strathroy-Caradoc or Lucan Biddulph family is inside its catchment
  even though O. Reg. 272/25 gives them no statutory right to French service.**
- **Disability hook:** the published service list is *"Services de santé mentale et de toxicomanie
  pour les jeunes adultes et les adultes; Services de santé mentale pour les enfants et les
  jeunes; **Services d'autogestion des maladies chroniques**; Services et programmes destinés aux
  personnes âgées **et à leurs soignants**; Services liés à la santé publique."* ⚠ **Read
  honestly: mental health, chronic disease and caregivers — NOT the word "handicap" or
  "déficience" anywhere on the site.** I enumerated the complete 47-page sitemap (events and blog
  excluded) and grepped every page for `handicap|déficien|incapacit|invalidit|autis|accessibilit`;
  the only true disability hits are (a) one line quoting a federal page, *"y compris les aînés et
  **les personnes handicapées**"*, and (b) the TVCC francophone autism consultant, written up
  separately below. **So the hook is mental health + chronic disease + caregiver support, which
  is in scope, and it is NOT a developmental-disability service. Do not oversell it.**
- **Ages:** children, youth, young adults, adults and seniors are each named separately in the
  service list; no age gate published.
- **Cost:** nothing published; it is an Ontario-Health-funded navigation point, i.e. free.
- **How to apply:** no referral described — *"Pour prendre un rendez-vous, veuillez appeler le
  (519) 670-1996."* Mental-health support line given separately as 1-519-601-8055 / 1-844-360-8055
  with the instruction *"Demandez des services en français."*
- **URLs:** `https://www.francosante.ca/` — LOADED-OK (200, body read) · `/services-sociaux` —
  LOADED-OK (200, the catchment sentence) · `/our-team` and `/staff` — LOADED-OK ·
  `https://www.francosante.ca/sitemap.xml` — LOADED-OK, 60 `<loc>` entries, complete ·
  `https://www.ccflondon.ca/en/acces-franco-sante-london-2` — LOADED-OK (200), the parent-body
  page that links out to francosante.ca.
  ⚠ **`https://www.francosante.ca/vulnerable` is a LIVE-LOOKING PAGE THAT IS FOUR YEARS STALE** —
  its body is COVID-era (a July 2020 Statistics Canada report, 2020 long-term-care news, a
  "Télémarche" starting *8 juin 2020*). It is reachable from the current navigation and carries no
  date. **A caregiver reading it today would take 2020 phone lines as current.** Nothing on that
  page should be shipped without independent re-verification.
- **Contact:** **Accès Franco-Santé London, 920 Huron St, London ON N5Y 4K4 · 519-670-1996.**
  Named staff from `/our-team`, LOADED-OK: **Danielle Tobin** (Chef d'Équipe / Team Lead);
  **Noha Elsheikh**, *"Conseillère — French language Services System Navigator, ACSM Thames Valley
  STSM"*, also published on a sister page as **519-673-3242 ext. 271, servicesenfrancais@adstv.ca**;
  **Sonia Muhimpundu**, *"Francophone Community Health Promoter, London InterCommunity Health
  Centre"*, **519-660-0875 ext. 288, smuhimpundu@lihc.on.ca**; **Cesar Ébosse**, *"Navigateur de
  santé noire / Francophone Black Health Navigator"*.
- **Currency evidence:** the home page carries a **NEW service announcement** — *"Nouveau Service
  à AFSL — Navigateur de Santé Noire Francophone… Ce service vise à améliorer l'accès aux soins
  de santé et l'équité en santé pour la communauté noire francophone de London **et ses comtés
  environnants**"* — with a named post-holder on the team page, i.e. a staffed role that did not
  exist in the stale material. Ontario Health funding line current on every page. ⚠ Balanced
  against the 2020 content on `/vulnerable`: **the organisation is live, parts of its site are
  not.**
- **Confidence:** **medium-high** — high that AFSL exists, is staffed, is Ontario-Health-funded
  and states a catchment including the county; medium on the disability hook, which is
  mental-health/chronic-disease rather than disability-named.
- **Modality + provenance:** pass-2 francophone drill. One WebSearch for the provider set →
  CCFL's own site → `/en/acces-franco-sante-london-2` → the single outbound link on that page
  (`francosante.ca`) → full sitemap enumeration + whole-site disability-term grep. The parent
  body CCFL was NOT in any pass-1 file.
- **Already carried?** `grep -i 'Franco-Sant\|francosante\|ccflondon\|Carrefour communautaire'
  data/local_resources.csv data/programs.csv` → **0 rows in both files.** NEW.

### Carrefour communautaire francophone de London (CCFL) — the francophone community centre that hosts AFSL; its own programme has a caregiver-respite line but is age-gated to seniors
- **What it is:** London's francophone community centre — culture, sport, settlement, a seniors'
  hub (CAAF), a library service, and the **Age Well at Home / Bien Vieillir Chez Soi** home-support
  programme. It is the landlord and parent body for Accès Franco-Santé London.
- **Who runs it:** Carrefour communautaire francophone de London, charity tier. Age Well at Home
  is *"Funded in part by the Government of Canada's **Age Well at Home** initiative."*
- **Which municipality:** **City of London** (920 Huron Street). Its own materials describe
  serving *"Francophone communities in the London area"* — ⚠ **no county municipality named**,
  which is weaker than AFSL's explicit "London et les comtés environnants".
- **Catchment:** *"committed to serving, bringing together and representing Francophone
  communities in the London area."*
- **Disability hook:** ⚠⚠ **I am recording this one as NOT IN SCOPE ON ITS OWN TERMS, and saying
  why, because the temptation is real.** Age Well at Home publishes exactly the four services a
  disability caregiver wants — *"**Respite for caregivers** — This service enables caregivers to
  take time for themselves for a set period of time, while a volunteer looks after the senior they
  are caring for"*, *"Exterior home maintenance… snow removal from driveways, sidewalks"*,
  *"**Transport (medical appointments, etc.)**"* and *"Social visits at home"* — **but every one
  of them is gated on the care receiver being a senior**: *"Our goal is to help **vulnerable
  seniors** age safely in their own homes."* Under the project's 0–65 population bound that is
  out of scope. **It is a francophone respite-and-medical-transport programme in an area that has
  almost none, and it is closed to a 40-year-old care receiver.** Ship it only if the age bound
  is ever relaxed; carry it now as routing knowledge.
- **Ages:** seniors (not numerically defined on the English page; the CAAF shuttle line is
  published elsewhere for 55+).
- **Cost:** not published.
- **How to apply:** CCFL main line, or for the seniors' hub and its shuttle, **(519) 854-4130 /
  CAAF@ccflondon.ca** — *"Le CCFL a une navette à la disposition des francophones… du lundi au
  vendredi, pour un rendez-vous médical ou pour faire les courses alimentaires."*
- **URLs:** `https://www.ccflondon.ca/` — LOADED-OK (200, 74,635 b) · `/en/age-well-at-home` —
  LOADED-OK (200), the four services + the seniors gate · `/en/what-we-do` — LOADED-OK ·
  `/en/contact` — LOADED-OK · `/sitemap.xml` — LOADED-OK, **488 `<loc>` entries** (⚠ ~430 of them
  are Squarespace event-draft duplicates under `/calendrier-communautaire-draft/…`; the real page
  set is about 55 URLs, so a raw sitemap count here badly overstates the site).
- **Contact:** **920 Huron Street, London, ON N5Y 4K4 · (519) 673-1977 · info@ccflondon.ca ·
  Monday to Friday 8:30 am – 5 pm** (from `/en/contact`, LOADED-OK).
- **Currency evidence:** live 2026 community calendar entries and an open recruitment notice
  (`/fr/communiques/nous-recrutons`); the Age Well at Home federal funding line is current.
- **Confidence:** **medium-low as a Layer 1 row** (the age gate takes its flagship programme out
  of population), **high as a fact about the area** — it is the francophone building, and both
  AFSL and TVCC's francophone consultation route through it.
- **Modality + provenance:** pass-2 francophone drill, own-site read. Not present in any pass-1 file.
- **Already carried?** `grep -i 'ccflondon\|Carrefour communautaire' data/…` → **0 rows.** NEW.

### Thames Valley Children's Centre — "Talk With Me" francophone autism consultation — a named French-speaking autism consultant, on TVCC's own live page, reaching the county as well as the city
- **What it is:** TVCC's free 45-minute Foundational Family Services consultation for parents and
  caregivers of a child or youth with autism — **with a dedicated French-language route to a named
  francophone Family & Community Consultant.**
- **Who runs it:** Thames Valley Children's Centre (the area's children's treatment centre),
  Autism & Behavioural Services / Foundational Family Services. Provincial-delivered-locally tier
  (Ontario Autism Program).
- **Which municipality:** delivered from **London** (779 Base Line Road East) and from TVCC's
  satellite locations; the consultation itself is **virtual or by phone by default**, which is why
  it reaches the eight county municipalities on the same terms as the city.
- **Catchment:** TVCC's own first-party statement, already established in Phase A: *"TVCC provides
  School Therapy Services in publicly funded schools in **London, Middlesex**, Elgin, Oxford,
  Huron, Perth, Grey and Bruce counties."* The Talk With Me page adds only an Ontario Autism
  Program gate, not a geographic one: *"Reach out to us today if you are **in Ontario** and are
  eligible for registration with the Ontario Autism Program."*
- **Disability hook (quoted):** *"These consultation sessions are for parents and caregivers of
  **children/youth with ASD who are registered (or are in the process of registering) with the
  Ontario Autism Program (OAP)**."* And: *"Parents and caregivers of children and youth with
  autism often have many questions. We offer **free 45-minute sessions** with a skilled Family &
  Community Consultant."*
  ⚠ **READ FOR EXCLUSIONS:** the OAP-registration gate is real. A francophone family whose child
  is not yet OAP-registered is, on this page's words, not eligible — though "in the process of
  registering" is deliberately wide.
- **Ages:** children and youth. The parent programme is labelled **ALL AGES** on TVCC's Autism &
  Behavioural Services page ("Foundational Family Services — ALL AGES — Education, information and
  consultation for families of children/youth with autism — At No Cost").
- **Cost:** **free.** *"Each 45-minute consultation is **free** and will take place online using
  TEAMS or by phone."*
- **How to apply:** English route — the live Outlook booking page
  `https://outlook.office365.com/book/FoundationalFamilyServicesTalkwithMe@tvcc.on.ca/`, or
  FFS@tvcc.on.ca to book in person at a TVCC location.
  ⭐ **FRENCH ROUTE — the find:** the page carries a separate link reading, verbatim,
  **"Contacter un consultant francophone"**, whose target is
  **`mailto:Lucie.Volquardsen@tvcc.on.ca`**. **A named francophone autism consultant, published on
  the centre's own site.**
- **URLs:** `https://www.tvcc.on.ca/program/talk-me` — **LOADED-OK via r.jina.ai (200, 7,142 b),
  full body read**, and the French link is in it. · `https://www.tvcc.on.ca/autism-behavioural-services`
  — LOADED-OK (200), the ABS parent page with the ALL AGES / At No Cost grid and a French flyer
  link. · `https://www.tvcc.on.ca/search/node?keys=francophone` — LOADED-OK, TVCC's own site
  search, which is how the string was found.
  ⚠⚠ **TWO TRAPS ON THIS HOST, both measured today.** (1) `https://www.tvcc.on.ca/service/foundational-family-services`
  — the path the search engines index — returns **HTTP 403 carrying a full page of site chrome
  and the words "You are not authorized to access this page."** It is a Drupal node-access
  restriction, not a block on us: r.jina.ai returns the identical 403 body. **The real, public
  path is `/program/talk-me`, and only the on-site banner gives it.** (2)
  `https://www.tvcc.on.ca/program/autism-behavioural-services` is a **404 carrying full chrome**
  while `/autism-behavioural-services` (no `/program/`) is the live page — the sibling path
  pattern does not hold on this site.
  ⚠ `https://www.tvcc.on.ca/sitemap.xml` is LOADED-OK but only **272 URLs and written with
  `http://` scheme**, and **`/program/talk-me` is not in it** — the sitemap would have produced a
  false absence for this whole find. TVCC's own `/search/node?keys=` is the instrument that works.
- **Contact:** **Lucie.Volquardsen@tvcc.on.ca** (francophone consultant, from the page's own
  mailto). General ABS: **Shellee Hamilton, Autism Family Liaison, abs@tvcc.on.ca,
  1-866-590-8822 ext. 53746.** Centre: **779 Base Line Road East, London, Ontario N6C 5Y6 ·
  519.685.8700 · fax 519.685.8689.**
- **Currency evidence:** the page footer reads **"TVCC Copyright 2026"**; the booking link is a
  live Microsoft Bookings page; the ABS page says the service has run *"for 25 years"*. ⚠ The
  corroborating secondary source (francosante.ca) names the same consultant but sits in 2020-era
  content — **the first-party TVCC page is what makes this current, and it is the reason the
  own-site leg was mandatory here.**
- **Confidence:** **high.**
- **Modality + provenance:** pass-2 francophone drill. Found on `francosante.ca` (a stale 2020
  page naming "Lucie Volquardsen, Consultante familiale et communautaire"), then **verified
  first-party** by driving TVCC's own `/search/node?keys=francophone`, which returned the string
  *"(Contacter un consultant francophone)"* against the Talk With Me page, then reading that page.
  ⚠ **A keyword sweep of TVCC would have missed it** — the French words appear only inside a link
  label on one page that is absent from the sitemap.
- **Already carried?** `grep -i 'Volquardsen\|Talk With Me\|TVCC\|Thames Valley Children'
  data/local_resources.csv data/programs.csv` → **0 rows for all four.** ⚠ **TVCC is not carried
  under any area** — worth flagging to the orchestrator, since it is the children's treatment
  centre for eight counties, not just this one.

# AXIS — HOSPICE (care receiver under 65)

⚠ **This is the ONE axis of my seven that pass 1 genuinely never swept.** No pass-1 heading in
any of the 28 London finding files mentions hospice or palliative care; the word appears three
times in the whole corpus, all incidental. It was a real blind spot, not a parser artifact.
It also matters: the register already carries residential hospices for York Region and Simcoe
(Margaret Bahen, Hill House, Cortellucci, Evergreen, Matthews House, Hospice Georgina, and the
children's hospice The Darling Home for Kids), so this is a row TYPE the project models and
London had none of.

**Applying the illness-vs-disability scope test the task sets:** St. Joseph's Hospice is
explicitly **not** a seniors' palliative programme — its own history page says it serves
*"adults **and children** with life-threatening illnesses"*, and neither the residence page nor
the referral page publishes any upper or lower age limit. **In scope.**

### St. Joseph's Hospice of London — the area's only residential hospice; a 10-suite all-ages residence serving London AND Middlesex, at no cost, entered only through Ontario Health atHome
- **What it is:** a 10-suite residential hospice providing 24-hour specialist palliative care for
  a person living with a life-limiting illness, plus support for their family and care partners.
- **Who runs it:** St. Joseph's Hospice of London, a registered charity, **Charitable
  Registration #838626109RR0001** (published in its own site footer). Charity tier, **50%
  government-funded**: *"we receive **50% of our funding** from the **Ministry of Health and
  Long-Term Care**, the other half relies entirely on donations."*
- **Which municipality:** the residence is in the **City of London**, 485 Windermere Road, 3rd
  Floor. **Its stated community is London AND Middlesex** — see catchment.
- **Catchment (the source's own words):** `/history`, first-party: *"St. Joseph's is coming full
  circle to address unmet healthcare services **in London and Middlesex**"* and *"a history of
  two organizations joining forces with a focus on the future of delivering quality end-of-life
  care **in the London and Middlesex community**."* ⭐ Corroborated independently from the
  referral side by Phase A's read of Ontario Health atHome South West, whose **hospice referral
  form routes "London Middlesex: 519-472-3257"** as a single sub-area. **Two sides, one answer:
  a Middlesex family is inside this residence's catchment.**
- **Disability hook (quoted):** *"St. Joseph's Hospice provides a peaceful, home-like environment
  with 24-hour specialized palliative care for **individuals living with a life-limiting
  illness**, along with compassionate support for their **families and care partners**."*
  ⭐ And the sentence that settles the age/scope test, from `/history`: *"care is provided in a
  home-like environment where **adults and children with life-threatening illnesses** receive
  compassionate end-of-life care services."*
- **Ages:** **no age gate published for the residence** — adults and children are both named.
  ⚠ Contrast the community programmes, which ARE gated at 18+ — separate block below.
- **Cost:** **free.** *"programs and services are offered at **no charge** and are available
  irrespective of gender, sexual orientation, religion, race, ethnicity or economic status"*
  (`/residence`), and *"all programs and services are offered at **no cost** for our community"*
  (`/patients-families`).
- **How to apply (and the operational trap):** ⚠⚠ **You cannot apply to the hospice.** *"The
  first step to accessing care at St. Joseph's Hospice is to call **Ontario Health at Home at
  (519) 473-2222**. Let them know you would like to be considered for hospice care in London,
  Ontario. A Care Coordinator will be assigned… **Anyone can make a referral on your behalf: a
  health-care provider, family member, or you can make a referral for yourself. A valid OHIP card
  is needed to do so.**"* ⭐ **Self-referral is permitted** — that is not obvious and is the fact
  a caregiver most needs.
  ⚠ **READ FOR EXCLUSIONS, and there are two:** *"Admission… is based on the determination of
  eligibility made by Home and Community Care **and the ability of St. Joseph's Hospice to
  accommodate and support the care needs of individual**"* — i.e. the hospice can decline on care
  complexity; and *"**Residents who live in a Long-Term Care setting will be cared for in their
  current surroundings at the end of life and are usually not transferred to hospice.**"*
- **URLs:** `https://www.sjhospicelondon.com/` — LOADED-OK (200, 44,977 b) ·
  `/accessing-hospice-care` — LOADED-OK, the referral route + exclusions · `/residence` —
  LOADED-OK, the 10 suites + no-charge line · `/patients-families` — LOADED-OK ·
  `/history` — LOADED-OK, the "adults and children" + "London and Middlesex" sentences ·
  `/about` — LOADED-OK, the funding split · `/sitemap.xml` — LOADED-OK, **83 URLs, complete
  Squarespace sitemap; all 83 fetched and read.** ⚠ `wp-sitemap.xml` is a **404 carrying 34,320
  bytes** — it is not WordPress.
- **Contact:** **485 Windermere Rd, 3rd Floor, London, Ontario N5X 2T1 · Tel (519) 438-2102 ·
  Fax (519) 438-9833** (site footer, every page). Tours and admission questions: **Trang Pham,
  519-931-3482, trang.pham@sjhospicelondon.com** (`/accessing-hospice-care`). Referral line:
  **Ontario Health atHome (519) 473-2222.**
- **Currency evidence:** footer **"©2026 St. Joseph's Hospice of London"**; an annual-report page
  listing a **2026** report; a live 50/50 lottery and a 2025-dated blog post (`10/21/25`).
- **Confidence:** **high.**
- **Modality + provenance:** pass-2 hospice drill — the axis no pass-1 file swept. One WebSearch
  for the provider set, then the complete 83-URL sitemap fetched and whole-site grepped for
  `middlesex|strathroy|glencoe|parkhill|lucan|dorchester|age of|children`. **The two decisive
  sentences (the "adults and children" scope line and the "London and Middlesex" catchment line)
  are both on `/history`** — a page no one reads for eligibility, and neither sentence appears on
  the residence, referral or about pages.
- **Already carried?** `grep -i "sjhospicelondon\|St. Joseph's Hospice\|Hospice of London"
  data/local_resources.csv data/programs.csv` → **0 rows in both.** NEW. ⚠ The register DOES carry
  eight hospice rows for York/Simcoe, so this is a coverage hole rather than an unmodelled type.

### St. Joseph's Hospice of London — Community & Supportive Care — the same charity's home-visiting, respite and bereavement arm, and it is gated to CITY OF LONDON residents 18+ while the residence is not
- **What it is:** the non-residential half — a **Volunteer Visiting Program** delivering
  companionship and **caregiver respite in the person's own home**, plus counselling and
  spiritual care, complementary therapies, and grief/bereavement groups.
- **Who runs it:** St. Joseph's Hospice of London (same charity, same registration).
- **Which municipality:** ⚠⚠ **CITY OF LONDON ONLY, on the programme page's own words** — and
  **this is the city-vs-county finding on this axis.**
- **Catchment (quoted, and quoted exactly because it is a gate):** *"**If you're 18 or older and
  live in London**, we welcome you to reach out to our Community & Supportive Care team."*
  ⚠⚠ **Put beside the residence's "London and Middlesex" catchment, this means a family in
  Strathroy-Caradoc, Glencoe or Parkhill can be admitted to the residence but is outside the
  published gate for the home-visiting, respite and bereavement programmes.** An answer that says
  "St. Joseph's Hospice serves London and Middlesex" is true of the building and false of
  everything the charity does outside it. ⚠ I did not phone to test whether the London-residency
  line is enforced or is boilerplate — **this is what the source publishes**, and both halves
  should ship.
- **Disability hook (quoted):** *"Living with a terminal illness can be an isolating experience
  and caring for someone can be challenging for a loved one. Our Volunteer Visiting Program
  provides companionship, comfort, and practical support for the person living with a terminal
  illness as well as **respite care for their caregivers and family**."* Volunteers do
  *"**Trips to appointments**"* and *"Outings in the community"* — ⚠ in an area where four of the
  eight Middlesex municipalities have no transit at all (Phase A §7), a volunteer who drives to
  appointments is a significant service, and it is exactly the one the county is gated out of.
  Bereavement eligibility, quoted: *"Whether you're living with a terminal illness or **grieving
  the loss of someone due to illness in the past two years**."*
- **Ages:** **18+ for the community programmes** — published, explicit, and the opposite of the
  residence. ⚠ **A grieving 14-year-old in London is outside this gate.** The charity does run
  child-facing grief work (a 2025 blog post describes *"The Little Love Bug: Hope on Wheels — a
  tiny wagon… designed to help **children** and their families navigate the difficult journey of
  grief"*, with memory-making kits), but **that is a donated resource, not an enrolled programme,
  and it does not contradict the 18+ line.**
- **Cost:** **free.** *"All programs are offered at no cost, thanks to the generosity of our
  donors."*
- **How to apply:** **519-931-3474 / admin.assistant@sjhospicelondon.com**, or the form on
  `/hospice-programs`. No referral required for the community programmes (contrast the residence,
  which requires Ontario Health atHome).
- **URLs:** `https://www.sjhospicelondon.com/hospice-programs` — LOADED-OK (200), the 18+/London
  gate and the five service streams · `/volunteer-visting` — **LOADED-OK (200)** ⚠ note the slug
  is misspelled by the site itself (`visting`, not `visiting`); the correctly-spelled path is not
  in the sitemap · `/wellness-programs`, `/resources` — LOADED-OK.
  ⚠ **A CURRENCY TRAP ON THIS PAGE:** `/hospice-programs` presents a live-looking events list
  whose entries are **all dated 2022** (H.E.A.L. Oct 31 2022, Practicing Self-Compassion Oct 18
  2022, Step by Step Oct 2022, Connected Through Cooking Sep–Dec 2022, Exploring Grief Sep 2022),
  under a heading that reads *"September Calendar"*. **The programme names are almost certainly
  current; the dates on the page are four years old.** Ship the names and the phone line, never
  the dates.
- **Contact:** **519-931-3474**, admin.assistant@sjhospicelondon.com; same address as above.
- **Currency evidence:** ©2026 footer and the 2025 blog post; ⚠ offset by the 2022 event dates
  above. **Medium currency, and the reason is stated rather than smoothed.**
- **Confidence:** **medium-high** — high that the programmes exist and that the 18+/London gate is
  what the source publishes; medium on which specific groups run in 2026.
- **Modality + provenance:** pass-2 hospice drill, own-site read of all 83 pages.
- **Already carried?** Same grep as above → **0 rows.** NEW.

### John Gordon Home — Regional HIV/AIDS Connection (RHAC) — the area's second hospice, 16+, HIV/HCV-specific, with a dedicated RESPITE room, and it names Middlesex in its own catchment
- **What it is:** an eight-apartment supportive residence with **one dedicated respite room**,
  running three distinct streams — **transitional care, respite care and end-of-life
  (palliative) care** — for people living with HIV/AIDS or Hepatitis C. Its own words:
  *"**JGH is the only HIV/AIDS Hospice serving the area.**"*
- **Who runs it:** Regional HIV/AIDS Connection (RHAC), charity tier. Funding acknowledged on the
  page: the **Ontario Ministry of Health — Long Term Care/Housing**, the **Ontario Ministry of
  Health/AIDS Bureau**, and the **City of London**. ⚠ It also credits *"the South West Local
  Health Integration Network"* — **LHINs were dissolved in 2021, so that line is at least five
  years stale**; see currency.
- **Which municipality:** the residence is in the **City of London**, 596 Pall Mall Street.
  ⭐ **Catchment covers the county too** — see below.
- **Catchment (the source's own words, and it is an explicit enumerated list, which is rare in
  this area):** *"**Areas Served** — We serve Southwestern Ontario, including the **City of London
  and the counties of Essex, Lambton, Sarnia, Middlesex, Perth, Oxford, and Huron.**"*
  Corroborated by the banner on every page: *"Serving Perth, Huron, Lambton, Elgin, Middlesex and
  Oxford Counties."* ⚠ Note the two lists disagree — the banner includes **Elgin** and omits
  Essex; the Areas Served block includes **Essex** and omits Elgin. **Middlesex is in both**,
  which is the part that matters here. **Same answer for the city and for all eight county
  municipalities.**
- **Disability hook (quoted, and it is an enumerated eligibility list — the strongest form):**
  *"An individual must meet **all** of the following criteria in order to be eligible for
  residency: **be 16 years of age or older**; **be living with HIV/AIDS or HCV**; be willing to
  work with staff to develop a program plan…; be willing to live in a cooperative environment…;
  **require the care and support services of the John Gordon Home**; accept the maximum length of
  occupancy criteria."*
  The three streams, quoted: *"**Transitional Care** — Short-term housing in a safe environment
  with nursing care and personal supports… **Transitional Care is available for a maximum of 12
  months.**"* · *"**Respite Care** — Short-term Respite stays can be arranged with people who are
  not ready to return home after an illness/hospitalization, **for caregiver relief**, or for
  those undergoing short-term medical treatments. Respite contracts vary in length from several
  days to several weeks, based on individual need."* · *"**End of Life Care** — Palliative care is
  provided for people who are at the end stage of their illness and have discontinued treatments
  opting for comfort measures."*
  ⭐ **Buried operational fact worth more than the headline:** the Residential Care Program
  includes *"all meals, on-site staff **24 hours per day**, 24 hour emergency assistance,
  **administration of prescription medications**, and **transportation for medical
  appointments**, as well as assistance with laundry and housekeeping."*
- **Ages:** **16 and over.** Fully inside the 0–65 bound; **not a seniors' programme.**
- **Cost:** ⚠ **NOT free, and this is the one number the site withholds.** *"Residents pay an
  **occupancy fee** which includes all meals and other amenities."* The amount is not published
  anywhere on the site. *"Your occupancy charge includes furnished accommodation, air
  conditioning/heat, hydro, water, cable television, telephone, laundry facilities, security,
  controlled entry and emergency access."* **Ship "there is an occupancy fee, ask what it is" —
  never a number.**
- **How to apply:** *"Applications for all programs and services can be obtained by contacting the
  **Resident Care Coordinator or Executive Director at 519.433.3951**. ⚠ **There may be a waiting
  list in place** for John Gordon Home's services."* No physician referral required.
- **URLs:** `https://www.hivaidsconnection.ca/about/john-gordon-home` — LOADED-OK (200) ·
  `/about/john-gordon-home/services` — LOADED-OK (200), the eligibility list + three streams +
  Areas Served + the Resident Bill of Rights · `/about/john-gordon-home/residence` — LOADED-OK
  (200), the eight units + respite room + Residential Care contents ·
  `https://hivaidsconnection.ca/sitemap.xml` — LOADED-OK, **139 non-event URLs.**
  ⚠ `sitemap_index.xml` and `wp-sitemap.xml` are both **404s carrying ~9,000 bytes of chrome.**
  ⚠ **`https://www.rhac.ca/` FAILS TLS** — *"SSL: no alternative certificate subject name matches
  target host name"*. The organisation's short domain does not serve; use `hivaidsconnection.ca`.
- **Contact:** **596 Pall Mall St, London, ON N5Y 2Z9 · 519-433-3951** (admissions) ·
  general/toll-free **1-866-920-1601**, Mon–Fri 9:00–17:00. Harm-reduction programme
  **Counterpoint, 519-434-1601.**
- **Currency evidence:** ⚠⚠ **MEDIUM-LOW, and I am marking it down rather than up, for a reason a
  verifier must see.** The existence and address are corroborated by the **healthline family**
  index (`southwesthealthline.ca` "Hospice Palliative Care Residences — London and Middlesex",
  footer **© 2026**, provided by Ontario Health atHome), and the site has current event items
  (World Hepatitis Day, International Overdose Awareness Day). **But the pages themselves carry
  two stale-or-worse signals:** the LHIN funding credit (dissolved 2021), and —
  ⚠⚠ **THE FINDING A VERIFIER MUST NOT MISS: `hivaidsconnection.ca` HAS INJECTED SEO SPAM INSIDE
  ITS OWN PAGE BODIES.** The John Gordon Home mission paragraph contains a sentence about an
  online-casino deposit offer "agreeing to provide funding", and the Transitional Care section of
  `/services` contains an entire fabricated paragraph about a University of Chicago student health
  project linking an essay-writing service. **This is content injection on a live charity site,
  not a rendering artifact.** Practical consequences: (1) **never quote these pages verbatim into
  Layer 1 without reading what you are quoting** — the spam sits inline between real service
  sentences; (2) the contamination is itself evidence the site is not actively maintained, which
  is why I am not treating a live page as currency evidence here; (3) **the service facts should
  be confirmed by phone before shipping.**
- **Confidence:** **medium-high** on the service, eligibility and catchment (an enumerated
  eligibility list, corroborated by an Ontario-Health-provided index). **Medium-low on currency**
  for the reason above.
- **Modality + provenance:** pass-2 hospice drill. `southwesthealthline.ca` taxonomy leaf
  "Hospice Palliative Care Residences — London and Middlesex" (a brief-approved replacement index,
  **not** 211) named three residences; then the own-site leg on RHAC's own 139-URL sitemap.
  ⭐ **This body is ALSO one of the eight organisations pass 1 named as an unswept gap on the
  sexuality axis** — so this block closes a hospice gap and a stigmatised-class gap at once.
- **Already carried?** `grep -i 'John Gordon\|hivaidsconnection\|Regional HIV\|HIV/AIDS
  Connection\|Counterpoint' data/local_resources.csv data/programs.csv` → **0 rows for all five.**
  NEW.

### Jessica's House — a hospice OUTSIDE the area whose own referral network reaches into it, and whose obvious domain is a parked lander
- **What it is:** a residential hospice in **Exeter, Huron County**, listed by Ontario Health
  atHome's own regional index under the heading *"These services are located **outside of London
  and Middlesex, but provide service to London and Middlesex**."*
- **Who runs it:** Jessica's House (charity tier), Exeter.
- **Which municipality:** located outside the service area; **relevant to the northern Middlesex
  municipalities** — Exeter sits immediately north of **Lucan Biddulph** and **North Middlesex**,
  which are 45+ minutes from London's Windermere Road.
- **Catchment:** the index's own sentence above. ⚠ **I did not obtain a first-party catchment
  statement**, which is why this is logged at low confidence rather than written up as a finished
  candidate.
- **Disability hook:** the taxonomy definition it sits under: *"Palliative care that is provided
  in a supportive, home-like environment for people with a **life-limiting illness**. These
  services, which are delivered in the last months of life… **Referrals from health care
  professionals are required to access these services.**"*
- **Ages:** not established.
- **Cost:** not established.
- **How to apply:** health-professional referral, per the taxonomy note; Ontario Health atHome
  is the route for the London-Middlesex side.
- **URLs:** ⚠⚠ **`https://jessicashouse.ca/` IS A PARKED DOMAIN — a 114-byte body whose entire
  content is `window.onload=function(){window.location.href="/lander"}`.** This is the SWOMFRC
  `swomfrc.ca` trap in a second instance in the same area: **the obvious domain is a lander, and a
  status-code or byte-floor check reads it as alive.** `https://www.jessicashousehospice.ca/` is a
  **200 carrying 57,475 bytes** and is the likely real site; `https://jessicashouse.org/` is a
  **200 carrying 31,437 bytes** and is a **different, probably US, organisation — the namesake
  trap.** ⚠ **I did not complete the own-site read on either**, so I am not asserting which is the
  Exeter hospice.
  Index page: `https://www.southwesthealthline.ca/listServicesDetailed.aspx?id=11236&region=London`
  — LOADED-OK (200), footer © 2026.
- **Contact:** **70776 London Rd, Exeter, ON N0M 1S1 · 519-235-0941** (as published by the index).
- **Currency evidence:** the index page's own © 2026 footer and its provision "as a health and
  community service by **Ontario Health atHome**" — i.e. the same body that controls hospice
  admission. Registry-grade: strong for existence and catchment, **weak for currency** per the
  brief.
- **Confidence:** **low** — logged deliberately rather than dropped. `low` does not ship, but a
  hospice serving the northern county from outside it is exactly the entity a London-centric
  sweep loses, and the next pass should finish it.
- **Modality + provenance:** pass-2 hospice drill, healthline taxonomy leaf.
- **Already carried?** `grep -i "Jessica's House" data/…` → **0 rows.**
