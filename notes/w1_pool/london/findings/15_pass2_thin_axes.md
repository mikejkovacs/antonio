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

### TVCC Talk With Me francophone autism consultation — a named French-speaking autism consultant at Thames Valley Children's Centre, on TVCC's own live page, reaching the county as well as the city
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

### St. Joseph's Hospice of London Community & Supportive Care — the same charity's home-visiting, respite and bereavement arm, and it is gated to CITY OF LONDON residents 18+ while the residence is not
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

# AXIS — DTC / RDSP HELP

⚠⚠ **PASS 1'S VERIFIED ABSENCE ON THIS AXIS IS REFUTED, and I am quoting both sides as the brief
requires.**

- **What pass 1 wrote** (`08_axes.md`, axis 14): *"**⚠ THE ABSENCE — no body in this area publishes
  DTC-form or RDSP-opening help.** Grain: 'No London/Middlesex organisation **publishes** that it
  will help a family complete a Disability Tax Credit (T2201) application or open an RDSP.'"* Its
  own-site provider set was five organisations: Independent Living Centre London and Area,
  Neighbourhood Legal Services (London & Middlesex), Community Living London, Hutton House, and
  the Middlesex-London Health Unit.
- **What the source says** (`https://www.lifespin.org/house-supports`, LOADED-OK 200, read today):
  *"**LIFE*SPIN's Community Advocate, Nicole, is here to help. She can assist you in completing
  applications for: disability supports (ODSP, CPP-D, Assistive Devices); financial supports
  (home modification grants, **Disability Tax Credits**, low-cost internet, pensions, seniors
  support and benefits); subsidized and co-op housing…; health benefits…; and Discretionary
  benefits available through the City.**"*
- **The absence was correctly reasoned and wrongly scoped.** Its five-organisation provider set
  was a *disability-agency* set — the four disability bodies plus the health unit. **A DTC form
  is an income-and-tax instrument, and in this area the body that helps with it is an
  ANTI-POVERTY agency, not a disability agency.** That is the same shape the brief's 37%/76%
  measurement describes: the disability hook lives in the eligibility prose of a body whose name,
  mission statement and taxonomy are about poverty. **The correct enumeration for this axis is
  "who helps a low-income person complete a benefits form", not "which disability agencies are
  there".**
- ⚠ **The RDSP half of the absence also falls**, and to the same organisation — see the second
  block.

### LIFE*SPIN Community Advocate — the body that DOES help complete a Disability Tax Credit application in this area, refuting pass 1's absence
- **What it is:** a free, appointment-based advocacy service that sits with a low-income person
  and **completes disability and benefit applications with them** — ODSP, CPP-Disability,
  Assistive Devices Program, Disability Tax Credit, discretionary benefits, subsidised housing
  and health benefits — and runs the appeal when an application is refused.
- **Who runs it:** LIFE*SPIN, a registered charity, **Charity Number 89196 7069 RR0001**
  (published in its own site footer). Charity tier. *"a registered charity that has led
  programming in London for over 25 years."*
- **Which municipality:** ⚠ **CITY OF LONDON.** Its own words twice: *"led programming **in
  London** for over 25 years"* and *"the low-income community **of London**."* **No Middlesex
  municipality is named anywhere on the site.** This is a city-yes / county-not-stated finding —
  see the county note below, which I am NOT converting into an exclusion.
- **Catchment:** *"the low-income community of London"* (`/our-story`, `/community-advocate`
  footer). ⚠ **No exclusion clause published** — consistent with this area's malformed-question
  caveat. **Do not write that a Strathroy family is refused; write that London is what the source
  claims.**
- **Disability hook (quoted, twice, and the second is the operational one):**
  (1) *"She can assist you in completing applications for: disability supports (ODSP, CPP-D,
  Assistive Devices); financial supports (home modification grants, **Disability Tax Credits**,
  low-cost internet, pensions…)."*
  (2) From `/community-advocate`: *"**The Ontario Disability Support Program Act (ODSP)** — This is
  the provincial disability program… **The Social Benefits Tribunal reports that more than 80% of
  applications are denied, due to missing objective medical evidence to support the
  applications.** … The advocate's role is to **help gather and review supporting medical
  documents, contact doctors for updated reports, and frequently help clients complete the
  complicated application forms.**"* ⭐ **That 80%-denial framing plus "we contact your doctor for
  the medical report" is the single most useful sentence I found on this axis** — the same
  bottleneck blocks a T2201, which also needs a practitioner to complete Part B.
  (3) Also published: help *"applying for assistive devices supports to obtain **TENS machines,
  scooters, grab bars, hearing aids** and the like"*, and — *"If you are on OW, ODSP, **or have a
  child with a severe disability**, and you are in a medical group where heat is a risk factor,
  you may be able to request funding for an **air conditioner** through Discretionary Benefits."*
- **Ages:** no age gate on the Community Advocate service. (A separate Seniors Fair is 64+; a
  separate teen-girls programme, Just 4 Us, is youth.) In scope 0–65.
- **Cost:** **free.**
- **How to apply:** *"If you would like an appointment to speak with Nicole, please complete the
  **Intake Form** on our Community Advocate page."* Office **866A Dundas Street** (⚠ the site
  gives **866 Dundas** on `/contact` and **866A Dundas** on `/community-advocate` — a one-character
  discrepancy in its own two footers; carry both).
- **URLs:** `https://www.lifespin.org/community-advocate` — LOADED-OK (200), the full advocacy
  description · `/house-supports` — LOADED-OK (200), **the Disability Tax Credit sentence** ·
  `/contact` — LOADED-OK · `/our-story` — LOADED-OK · `https://www.lifespin.org/sitemap.xml` —
  LOADED-OK, **53 URLs; all 57 (sitemap + 4 nav-only paths) fetched and whole-site grepped.**
  ⚠ `sitemap_index.xml`, `wp-sitemap.xml` and `wp-json/wp/v2/pages` are all **404s carrying
  29,380 bytes of Squarespace chrome** — three identical big-bodied 404s on one host; a
  byte-floor check passes all three.
- **Contact:** **866 / 866A Dundas Street, London, ON N5W 2Z7 · Phone 519-438-8676 · Fax
  519-438-7983 · life@execulink.com · P.O. Box 2801, London, ON N6A 4H4.** Hours: **Mon–Wed
  9:00–16:00; Thursday and Friday by appointment only.**
- **Currency evidence:** ⭐ **strong and dated** — `https://www.lifespin.org/s/Newsletter-Jan-2026-V2.pdf`,
  LOADED-OK (200, 236,854 b, 7 pages, extracted with pypdf): *"**Our 2026 LIFE*SPIN Program
  Registration forms are now open on our website** — Income Tax Clinic… **Community Advocate**…
  Community Food Box… LIFE*SPIN Free Store… Just 4 Us"* and *"**Assistance with pension and
  discretionary benefits from our internal Community Advocate**."* **A January-2026 first-party
  dated artifact naming this exact programme as open.**
  ⚠ Counter-signal, stated: much of the *video* library is 2021–2022 and one page names a
  *"previous Community Advocate, Leia"*, so the named worker has changed at least once. **The
  service is current; a specific staff name has a short half-life.**
- **Confidence:** **high** on the service and the refutation; **medium** on whether a Middlesex
  resident is served.
- **Modality + provenance:** pass-2 DTC/RDSP drill. **Not found by searching for "Disability Tax
  Credit London Ontario"** — that search returns only canada.ca and national tax-refund firms, and
  is presumably what produced pass 1's absence. Found by **re-drawing the provider set around
  anti-poverty advocacy rather than disability agencies**, probing `lifespin.org`, enumerating its
  53-URL sitemap and grepping all 57 fetched pages for `disability tax credit|T2201|RDSP`.
- **Already carried?** `grep -i 'lifespin\|LIFE\*SPIN\|Life Spin' data/local_resources.csv
  data/programs.csv` → **0 rows in both.** NEW. (`git log --oneline -1 -- data/local_resources.csv`
  → `268670f`, i.e. the file is current as of this wave.)

### LIFE*SPIN Money Smarts RDSP and benefits guides — free plain-language RDSP, ADP and ACSD guidebooks published locally, including Arabic translations
- **What it is:** a set of free, downloadable plain-language guidebooks and recorded workshops
  written by a London charity, covering the **Registered Disability Savings Plan**, the
  **Assistive Devices Program**, and **Assistance for Children with Severe Disabilities (ACSD)** —
  i.e. the "how do I actually get this" layer for three programs the project already carries.
- **Who runs it:** LIFE*SPIN (same charity and registration as above).
- **Which municipality:** published from the **City of London**; ⚠ **the PDFs themselves are not
  geographically gated** — a downloadable guide reaches all nine municipalities and beyond.
  **This is a case where the delivery grain and the publication grain differ**, and the useful
  answer for a Middlesex family is the guide, not the appointment.
- **Catchment:** as above for the organisation; unrestricted for the downloads.
- **Disability hook (quoted):** *"**MONEY SMARTS** — LIFE*SPIN Publication on the **Registered
  Disability Savings Plan**. Who can get one, How to get one and What are the advantages. **It
  covers the definition of a disability by the CRA and process of getting a RDSP if under the age
  of 49.** Benefits may include **$1,000 + government matching of up to 3 times of the
  contribution** made **without affecting any type of assistance you may be on**."*
  ⭐ **"without affecting any type of assistance you may be on" is the exact fact an ODSP household
  needs and almost never hears**, and it pairs with the RDSP asset-test finding pass 1 recorded
  from the Ontario Renovates form.
  ⚠ **Note the age-49 gate is stated correctly on the page** — and the project's own memory records
  an earlier RDSP age-49 defect, so this is corroborating rather than new.
  Also published: *"**Assistance for Children with Severe Disabilities (ACSD) Guide (2023)**"* with
  an **Arabic translation**, an **RDSP Guide** (2018) with an Arabic translation, an **Assistive
  Devices Program** companion guide, and a video series covering *"Canada Pension
  Plan-Disability… the federal **Excise Gasoline Tax Refund**, **Disability Tax Credits**, and
  Benefits for Veterans."* ⚠ **The Excise Gasoline Tax Refund is a real federal disability-adjacent
  refund that almost nothing surfaces** — worth checking against Layer 1 separately.
- **Ages:** the RDSP guide covers the under-49 opening rule; ACSD is 0–17; ADP all ages.
- **Cost:** **free downloads.**
- **How to apply:** direct download from `/resources` and `/legal-financial-advice`; workshops are
  signed up for on the Updates & Events page.
- **URLs:** `https://www.lifespin.org/legal-financial-advice` — LOADED-OK (200), the Money Smarts
  RDSP text · `/resources` and `/sign-up-forms` — LOADED-OK (200), the guide list including the
  2023 ACSD guide and the Arabic translations · `/financial-advice` — LOADED-OK (200) ·
  `/video-resources` — LOADED-OK (200), the disability-benefits video list.
  ⚠ **Dates matter here:** the RDSP guide is stamped **2018** and the ACSD guide **2023**. A 2018
  RDSP guide predates several federal changes. **Ship the existence and the route; flag the
  vintage.**
- **Contact:** as above — 519-438-8676, life@execulink.com.
- **Currency evidence:** the January-2026 newsletter above; the guides themselves are dated 2018
  and 2023 and should be read as such.
- **Confidence:** **medium-high** — high that the guides are published and free, medium on
  whether the 2018 RDSP guide is still accurate.
- **Modality + provenance:** pass-2 DTC/RDSP drill, whole-site grep as above.
- **Already carried?** Same grep → **0 rows.** NEW.

# AXIS — FOOD SECURITY

Pass 1 answered one question well — **the London Food Bank has no delivery and no disability
provision, verified from its complete 35-URL sitemap** — and then stopped, naming the county food
banks as an unswept gap. The axis as my task states it asks for two things pass 1 did not find:
*"a food bank with delivery for people who cannot get there"* and *"a medically-tailored
programme."* **Both exist here.** And the city/county answer differs sharply between them.

### Meals on Wheels London — medically-tailored meal delivery with an explicit disability eligibility line, seven dietary profiles, an income subsidy, and no waitlist — and unlike the SAME charity's ride programme it serves Middlesex County
⚠⚠ **REGISTER NOTE — THIS BLOCK WILL BE SUPPRESSED AS A DUPLICATE AND SHOULD BE MERGED BY HAND.**
`already_present()` correctly matches this to pool row **L040 "Meals on Wheels London"**, which
`01_municipal_sub_transport.md` created for the **Wheels for Wellness ride programme** and which
records `catchment = "⚠ CITY OF LONDON ONLY. Both eligibility lines say 'and live in…'"`.
**That row is not wrong — it is about a different programme, and the two programmes have
genuinely different geographies.** Both sides, quoted first-party today:
- **Rides** (`https://mowl.ca/wheels-for-wellness-program/`, LOADED-OK 200): *"It provides
  affordable, door-to-door, round-trip rides for seniors 55+ and adults 18+ with disabilities
  **in London, Ontario**."* → **city only. L040 is correct.**
- **Meals** (`https://mowl.ca/meal-registration/`, LOADED-OK 200): *"**Seniors 55 and older living
  in London, Ontario or Middlesex County · Adults 18 and older with a disability, living in the
  same area**."* → **city AND county.**
⭐ **So one organisation, one phone number, two catchments** — and a caregiver in Glencoe can get
the meals and cannot get the ride. **A merged row carrying one catchment for "Meals on Wheels
London" would be wrong about half of what it does.** ⚠ The ride page also names the intake route:
*"Registration is handled through **London Middlesex Community Support Services** — the same
intake network used for meal delivery"* — the CSS Network front door Phase A found at
**519-673-6617**.
- **What it is:** hot and frozen meal delivery to the door, seven days a week, **plus a wellness
  check on every delivery**, with 70+ frozen options across seven dietary profiles. It also runs
  **Wheels for Wellness**, a subsidised ride service to appointments.
- **Who runs it:** Meals on Wheels London, a United Way–funded non-profit; *"has served the London
  community for over 40 years."* Financial assistance funded by *"the **United Way of London &
  Middlesex, Ontario Health** and individual donors."* Charity tier.
- **Which municipality:** **City of London AND Middlesex County — stated first-party, twice.**
- **Catchment (the source's own words):** *"Meals on Wheels London serves adults 18 and older with
  disabilities, and seniors 55 and older, living in **London, Ontario and the surrounding
  Middlesex County region**"* (`/meals-on-wheels/`), and on the registration page as an
  eligibility bullet: *"**Seniors 55 and older living in London, Ontario or Middlesex County** ·
  **Adults 18 and older with a disability, living in the same area**."*
  ⚠ **This is one of very few bodies in this area whose own eligibility bullets name the county
  explicitly.** Unlike St. Joseph's community programmes or LIFE*SPIN, there is no London-residency
  gate to work around.
- **Disability hook (quoted — it is an eligibility bullet, not an inference):** *"**Adults 18 and
  older with a disability**, living in the same area."* And the anti-gate that matters most:
  *"**You don't need to be housebound.** Many clients can get around but find cooking difficult —
  due to illness, recovery, or living alone. Short-term and long-term clients are both welcome."*
  ⭐ **The medically-tailored half of this axis, quoted:** *"A weekly selection from **70+ frozen
  meal options**… Covers **seven dietary profiles: low-sodium, pureed, diabetic-friendly,
  halal-certified**, and more."* **A pureed and low-sodium menu delivered to the door is a
  medically-tailored food programme in everything but name**, and it is exactly what a
  dysphagia/stroke/ALS household needs.
- **Ages:** **18+ with a disability**; 55+ as a senior. ⚠ **Note what this excludes: a child.**
  A family caring for a disabled child under 18 does not qualify on the disability route — the
  household would register the adult, or not at all. **That gap should ship with the row.**
- **Cost (as published, and the dated subsidy table is the valuable part):**
  Standard: **fresh $8.95 per meal; frozen $52 per package of 7.** *"Minimum first order is five
  fresh meals or one package of seven frozen meals."* **No registration fee, no contract.**
  ⭐ **Subsidy, verbatim from `/mowl-pricing-information/` — "new rates took effect January 1,
  2026":**
  · income **< $28,000** single (or **< $38,000** household) → fresh meal **$6.25** · breakfast bag
  **$2.25** · 7 frozen meals **$42** · 7 frozen soups/desserts **$18** · **round-trip ride $22**
  · income **< $23,000** single (or **< $34,000** household) → fresh meal **$4.85** · 7 frozen
  meals **$36** · 7 frozen soups/desserts **$16** · **round-trip ride $19**
  ⚠ **The subsidy route requires a document:** *"Send us a copy of the last calendar year **Income
  Tax Notice of Assessment** form for all members of the household to start the application
  process. **We will use Line 15000** to confirm qualification."* ⚠⚠ **A person who has not filed
  cannot get the subsidy** — which is precisely why the LIFE*SPIN tax clinic (above) and the
  County's CVITP volunteers sit upstream of this row. ⚠ Also: *"A charge of **$10.00** will be
  added to your account if a cheque or automatic withdrawal is returned **NSF**."*
- **How to apply:** ⭐ *"**No doctor's referral is needed. No financial disclosure is required to
  register** — though subsidies are available if you qualify."* Online form
  `mowl.ca/meal-registration-form/` (*"it takes about five minutes"*) or **519-660-1430**, Mon–Fri
  8:30–16:30. *"A doctor, social worker, or family member can also register on your behalf"* with
  the client's consent. ⭐⭐ **"Meals on Wheels London does not have waitlists"** and *"Most new
  clients receive their first delivery within the same week registration is completed. If your
  need is urgent, call 519-660-1430 and we'll do our best to start sooner."* **In an area whose
  community-housing wait is over ten years, a no-waitlist service is a genuinely different answer.**
- **URLs:** `https://mowl.ca/meals-on-wheels/` — LOADED-OK (200), the catchment + dietary profiles
  · `https://mowl.ca/meal-registration/` — LOADED-OK (200), the eligibility bullets, no-referral
  and no-waitlist statements · `https://mowl.ca/mowl-pricing-information/` — LOADED-OK (200), the
  full subsidy table · `https://mowl.ca/wp-json/wp/v2/pages?per_page=100` — LOADED-OK, **59 pages
  with first-party `modified` stamps** · `https://mowl.ca/sitemap.xml` — LOADED-OK (a 363-byte
  Yoast sitemap **index**, six children).
  ⚠ **THE DOMAIN MOVED AND THE OLD NAME STILL WORKS:** `mealsonwheelslondon.ca` and
  `www.mealsonwheelslondon.ca` both **301 to `https://mowl.ca/`**. `mowlondon.ca` does **not
  resolve**. **Store `mowl.ca`**; treat any carried `mealsonwheelslondon.ca` URL as a legacy
  redirect. ⚠ Pass 1's `05_news.md` reached this body only through a City grant Impact Report and
  under the old name.
- **Contact:** **356 Queens Ave., London, Ontario N6B 1X6 · 519-660-1430** (Mon–Fri 8:30–16:30).
- **Currency evidence:** ⭐ **the strongest in this file.** A site-wide banner dated for **Monday
  September 7th, 2026 (Labour Day)** with an order cut-off of *"11:00 on Friday, Sept 4th"*;
  `wp-json` `modified` stamps of **2026-07-17** (`/meals-on-wheels/`), **2026-07-16**
  (`/meal-registration/`, `/mowl-pricing-information/`, `/contact/`), **2026-06-18**
  (`/frozen-meals/`) and **2026-04-21** (`/halal-meals/`); *"new rates took effect **January 1,
  2026**"*; footer **© 2026**.
- **Confidence:** **high.**
- **Modality + provenance:** pass-2 food-security drill. Reached by domain probe (the old name
  301s), then `wp-json` enumeration of all 59 pages with modified dates, then reading the three
  operational pages. **Zero WebSearch.**
- **Already carried?** `grep -i 'Meals on Wheels London\|mowl.ca\|Wheels for Wellness'
  data/local_resources.csv data/programs.csv` → **0 rows for all three.** NEW.

### LIFE*SPIN Community Food Box — the delivered-food answer for someone who cannot get to the London Food Bank, with a mobility clause in its own eligibility prose
- **What it is:** a **free box of fresh fruit and vegetables delivered to the household's door**
  by a commercial organic-delivery company on its existing routes.
- **Who runs it:** LIFE*SPIN (Charity Number 89196 7069 RR0001), delivered by **On the Move
  Organics (OTMO)**. ⭐ **Funders named on the page include the London Food Bank itself** —
  *"With generous support from **On the Move Organics (OTMO)** and their regular customers, as
  well as donations from LIFE*SPIN donors, **the London Food Bank** and the **London Community
  Foundation**."* **So the food bank that has no delivery funds the delivery programme.** That is
  the honest, complete answer to "I can't get to the food bank in London", and neither half is
  findable from the other's site.
- **Which municipality:** ⚠ **City of London only** — *"low-income **Londoners**"*, and delivery
  is organised *"by postal code areas"* on OTMO's commercial routes. **A Middlesex family is
  outside this.**
- **Catchment:** *"The Community Food Box Program is for low-income **Londoners**…"*
- **Disability hook (quoted — the whole eligibility sentence, because the hook is the tail of it):**
  *"The Community Food Box Program is for low-income Londoners who are at high-risk of bad health
  outcomes, from the long-term effects of surviving in poverty, **and for those who struggle with
  shopping, due to age or mobility**."* ⭐ *"**One Community Food Box will be delivered per
  household.**"*
- **Ages:** none published.
- **Cost:** **free.** *"we are able to provide a **limited number of free boxes** of fresh fruits
  and vegetables."*
- **How to apply:** a registration form on the page — ⚠⚠ **and the operational gate is unusual and
  must ship with it:** *"**The registration form is only accessible when there are boxes available
  to order.**"* *"When you order, we will send **one box to each low-income household registered,
  over the course of two months**."* Delivery logistics, quoted: *"We will provide your delivery
  details to OTMO, who will **deliver by postal code areas**, and they will email you before they
  deliver. **As orders are added to their regular delivery routes, we cannot tell you when your
  order is coming.**"* ⚠ *"**If you can't be home for the delivery, please leave a note on your
  door for the driver**… providing a neighbour's contact information."* — **for a housebound or
  cognitively-impaired client, an unscheduled delivery you must be home for is a real barrier**,
  and the page says so plainly.
- **URLs:** `https://www.lifespin.org/community-food-box` — LOADED-OK (200), full body read ·
  `https://www.lifespin.org/food` — LOADED-OK (200), the London food-resource map.
  ⚠⚠ **`/community-food-box` IS NOT IN `lifespin.org/sitemap.xml`.** The 53-URL sitemap does not
  contain it; only the homepage navigation does. **A sitemap-only enumeration of this site — the
  standard method — misses the single most relevant page on this axis.** I found it by harvesting
  `href`s from the rendered homepage, which is the body-link harvest the brief prescribes for
  Drupal document layers, applied here to a Squarespace page layer.
- **Contact:** **519-438-8676 · life@execulink.com · 866A Dundas St, London ON N5W 2Z7.**
- **Currency evidence:** the page itself reads *"**Registration For September or October is
  Open**"* (i.e. the current cycle as of this sweep), and the **January 2026 newsletter**
  (`/s/Newsletter-Jan-2026-V2.pdf`, LOADED-OK, 7 pages) lists *"Community Food Box"* among the
  *"2026 LIFE*SPIN Program Registration forms [that] are now open"*.
- **Confidence:** **high** on the programme and the mobility clause; **medium** on how many boxes
  actually reach a given household ("a limited number", "one box per household over two months").
- **Modality + provenance:** pass-2 food-security drill; homepage `href` harvest → own-site read.
- **Already carried?** `grep -i 'Community Food Box\|On the Move Organics\|lifespin' data/…` →
  **0 rows.** NEW.

# AXIS — SERVICE DOGS

Pass 1 answered "who trains dogs" — three providers, all outside the area (Brantford, Cambridge,
Oakville), **all three with applications closed as of 2026-08-21** — and named its own remaining
gap precisely: *"the axis asks for local training, **funding**, or **handler support**… I did not
establish whether any London/Middlesex body helps a family with the ~$2,500/yr running cost, nor
whether any local handler-support group exists. **This is a named gap, not an absence.**"*
**There IS a London body, and it does the owner-training/handler side.**

### Golden Opportunity Assistance Dogs (GOADogs) — a London assistance-dog organisation running an OWNER-TRAINING programme, which is the local handler support pass 1 declared unfound
- **What it is:** a London, Ontario assistance-dog organisation founded and run by **Donna
  Frezell**, with two published streams: **Project F.I.T. (Find Independence Together)**, in which
  at-risk youth train dogs that are then placed with local people with physical disabilities; and
  an **owner training program**, i.e. helping a person train their own dog. It also runs
  fee-based **Pet CPR & First Aid** courses and private in-home pet training.
- **Who runs it:** Golden Opportunity Assistance Dogs, London ON. ⚠ **Charitable status not
  established** — I searched the CRA charity register for "Golden Opportunity" and got **no
  match**, and `canadahelps.org` returned a **403 with a zero-length body** to my client. **Do not
  describe it as a registered charity.** ⚠ It is **not** an Assistance Dogs International member:
  I enumerated ADI's full Canada member list and the only SW-Ontario entry is Autism Dog Services
  (Brantford). **That matters** — ADI accreditation is what several Ontario public-access and
  insurance processes look for.
- **Which municipality:** **City of London**, and its own words reach into the county — see
  catchment.
- **Catchment (the source's own words):** *"Based in **London, Ontario**, we aim to *Impact lives
  one dog at a time* **within our own community**… The dogs trained by the youth in our program
  will be primarily placed with individuals with disabilities in **London and the immediate
  surrounding area**."* ⚠ *"the immediate surrounding area"* is undefined — the same undefined
  hedge Autism Dog Services uses. ⭐ **But unlike ADS, this one publishes what to do about it:**
  *"For those who reside **outside our immediate area**, feel free to contact us and we will be
  happy to **direct you to other organizations closer to you** who may be able to meet your need
  for a skilled canine companion."* **Ship the referral offer, not a guess about Middlesex.**
- **Disability hook (quoted):** *"strives to harness this potential to build character in youth
  and **facilitate independence for people with physical disabilities** through partnership with
  assistance dogs"*; *"To positively influence and empower teens and **enhance quality of life for
  individuals with disabilities**."* ⚠ **PHYSICAL disabilities is the stated population** — this
  is not an autism programme, which makes it complementary to the three pass 1 found rather than
  a fourth of the same kind. ⚠ Read for exclusions: the founder's stated background is *"seizure
  response, hearing and service dogs"* and a guide dog, so the practical range is wider than the
  mission sentence, but nothing on the site states an intellectual/developmental stream.
- ⭐ **The sentence that closes pass 1's gap, verbatim from `/html/contact.html`:** *"For more
  information regarding our Pet First Aid classes, private in-home pet training or **on how you
  may be able to benefit from partnership with an assistance dog through our owner training
  program**, we encourage you to contact us."* **Owner training is the handler-support answer**,
  and it is the only route in this area that does not require a closed provincial waitlist.
- **Ages:** not published for recipients. Project F.I.T. involves teens as trainers.
- **Cost:** ⚠ **not published anywhere.** Pet First Aid courses are paid (*"Class sizes are limited
  to 12 participants"*). **No fee, and no funding offer, is published for the assistance-dog
  side — so the "who helps with the ~$2,500/yr running cost" half of the axis remains open.**
- **How to apply:** contact directly. There is no application form and no waitlist statement.
- **URLs:** `https://www.goadogs.ca/` — LOADED-OK (200, 2,834 b) · `/html/about_us.html` —
  LOADED-OK (200, 6,027 b), mission/vision/Project F.I.T./founder bio · `/html/contact.html` —
  LOADED-OK (200, 4,831 b), the owner-training sentence · `/html/events.html` — **LOADED-OK (200,
  4,511 b) and it is the currency anchor** · `/html/in_the_news.html` — LOADED-OK (200) ·
  `/html/pet_first_aid.html` — LOADED-OK (200). ⚠ `/html/programs.html` and `/html/services.html`
  are **honest 404s (475 bytes each)** — a rare case in this wave of a 404 that actually looks
  like one.
  ⚠⚠ **`https://goldenopportunity.ca/` IS A PARKED LANDER — 114 bytes,
  `window.onload=…location.href="/lander"`, byte-for-byte the same shape as `jessicashouse.ca`.**
  That is the **third parked-domain instance in this area** (with `swomfrc.ca`). **The working
  domain is `goadogs.ca`.** `goldenopportunityassistancedogs.ca` and `.com` do not resolve.
- **Contact:** **Golden Opportunity Assistance Dogs, London, Ontario · 519-670-1809 ·
  info@GOADogs.ca.** ⚠ **No street address is published anywhere on the site.**
- **Currency evidence:** ⚠⚠ **THIS IS THE INTERESTING PART AND IT INVERTS THE USUAL TRAP.**
  Every superficial signal says the organisation is dead: the site is generated by **NetObjects
  Fusion 8 for Windows** (mid-2000s software), every page footer reads **"Copyright 2007"**, and
  the "In the News" page's most recent item is **CTV News London, April 7, 2014**. A currency
  check that stopped at the footer would record this as defunct.
  ⭐ **`/html/events.html` says otherwise, in its own words: "Upcoming Events **2026** … Pet First
  Aid Courses — One Saturday class per month… Summer Dog Festivals — **Pawlooza - London -
  Saturday, August 15, 2026**."** That date is **six days before this sweep**. **The organisation
  is operating; the website's chrome is nineteen years old.** ⚠ The brief's warning is normally
  "a live-looking page for a dead programme"; **this is the mirror image, and it is just as
  costly** — a dead-looking page for a live programme, which an automated freshness pass would
  prune.
  ⚠ **Wayback could not be used to date anything: `web.archive.org/cdx/search/cdx` returned an
  "Internet Archive services are temporarily offline" HTML page** on 2026-08-21. Recorded so the
  next agent does not read that as a CDX failure.
- **Confidence:** **medium** — high that the organisation exists in London and publishes an
  owner-training route and a 2026 event; **medium-low that the assistance-dog placement programme
  is still actively placing dogs**, since the only 2026-dated content is the Pet First Aid course
  and a festival booth, and no cost, application or waitlist information is published at all.
  ⚠ **A five-minute phone call to 519-670-1809 would settle it**, and I did not place it.
- **Modality + provenance:** pass-2 service-dog drill. One WebSearch for a *local* provider (pass 1
  searched for service-dog organisations generally and found only the three provincial schools);
  the local result surfaced from a pet-industry directory, then the own-site leg on `goadogs.ca`,
  then the ADI Canada member list and the CRA charity register as liveness/accreditation checks.
- **Already carried?** `grep -i 'Golden Opportunity\|GOADogs\|goadogs\|Autism Dog Services\|
  National Service Dogs\|Dog Guides\|Lions Foundation' data/local_resources.csv data/programs.csv`
  → **0 rows for ALL SEVEN.** ⚠ **The project carries no service-dog provider for any area**, so
  this is a landscape-wide hole, not a London one.

# AXIS — MILITARY / MFRC

Pass 1 established the two things that matter and both stand: **SWOMFRC exists at Wolseley
Barracks and serves this area**, and **it is the only MFRC community in Canada with no
`support-to-families-with-special-needs` page** (verified by enumerating all 8,636 URLs of the
CFMWS platform against 14 sibling communities). My task asks whether a military-family service
*actually serves residents here*. **It does, and pass 1 named the wrong body as the whole answer.**
The strongest military-family disability service in this area is not the MFRC — it is a hospital
clinic, and it is the one thing on this axis with a first-party, dated, family-inclusive mandate.

### St. Joseph's Health Care London Operational Stress Injury (OSI) Clinic — the working-age military disability service in this area, and its published treatment list includes family counselling
- **What it is:** a specialised outpatient mental-health clinic for operational stress injuries —
  PTSD, anxiety, depression, moral injury and substance misuse arising from military or RCMP
  service — offering *"individual therapy, group therapy, medication, **couples and/or family
  counseling**, and education."*
- **Who runs it:** **St. Joseph's Health Care London**, at Parkwood Institute; *"one of 10
  outpatient clinics within the **Canadian Operational Stress Injury National Network**"*;
  *"**The clinic is fully funded by Veterans Affairs Canada.**"* Hospital tier. Established
  **2003**.
- **Which municipality:** **City of London** (Parkwood Institute, 550 Wellington Road); ⚠ its
  catchment is far wider than this service area — see below — so **all eight Middlesex
  municipalities are inside it.**
- **Catchment (the source's own words):** *"**We serve clients from southwestern Ontario**, the
  Greater Toronto area, Hamilton and Niagara and portions of Northern and Western Ontario."*
  Satellite clinics in **Toronto and Hamilton**, plus *"an access point for assessment… in
  partnership with the **University of Waterloo**."* ⚠ **Same answer for the city and the county —
  the gate here is service affiliation, not geography**, the same inverted shape pass 1 correctly
  noted for SWOMFRC.
- **Disability hook (quoted):** *"provides specialized mental health outpatient services to
  **veterans, currently serving Canadian Forces, and eligible Royal Canadian Mounted Police
  members** who are experiencing mental health conditions **as a result of their operational
  service**."* And the definition it works to: *"any **persistent psychological difficulty**
  resulting from operational duties… OSIs include diagnosed mental health conditions such as
  anxiety disorder, depression and post-traumatic stress disorder, **as well as other conditions
  that may be less severe, but interfere with daily functioning**."*
  ⚠⚠ **READ FOR EXCLUSIONS, and this is the one that decides whether a caregiver can use it:**
  **the eligible CLIENT is the member or veteran, not the family.** Family appears only inside the
  treatment list (*"couples and/or family counseling"*) — i.e. **a spouse is treated as part of
  the member's care, not as a client in their own right.** A military spouse seeking her own
  support is routed to SWOMFRC, which is where pass 1's special-needs absence bites.
  ⚠ **Eligibility is decided elsewhere:** *"**Veterans Affairs Canada decides who is eligible for
  our programs and services**"* — VAC, not the hospital, is the gate. VAC line **1-866-522-2122**
  (English) / **1-877-678-4711** (French).
- **Ages:** working-age serving members and veterans — squarely inside the 0–65 bound. ⚠ **Contrast
  the sibling programme on the same page:** the 141-bed **Veterans Care Program** long-term-care
  units at Parkwood are described as *"Most of our resident veterans served in **World War II
  and/or the Korean War**"* — **that half is out of population on age**, and conflating the two
  under "Parkwood serves veterans" would be a real error.
- **Cost:** **no cost to the client** — the clinic is *"fully funded by Veterans Affairs Canada."*
- **How to apply:** through **Veterans Affairs Canada**, which determines eligibility. ⚠ For the
  separate long-term-care/respite side: *"Applications for long-term care and short-term (respite)
  admissions should be submitted to **Home and Community Care Support Services**. Please call
  **519-473-2222**"* — ⭐ **note that is the same number St. Joseph's Hospice gives for hospice
  admission**, i.e. the Ontario Health atHome London line is the single door for both.
- **URLs:** `https://www.sjhc.london.on.ca/areas-of-care/veterans-care/veterans-care-operational-stress-injury-clinic`
  — LOADED-OK (200, 13,914 b, full body read) ·
  `https://www.sjhc.london.on.ca/areas-of-care/veterans-care` — LOADED-OK (200, 14,773 b), the
  VCP/OSI split and a long first-party FAQ.
- **Contact:** ⚠ **I could not extract a clinic-specific phone number from St. Joseph's own two
  pages** — the only numbers in those bodies are Patient Relations (519-646-6100 ext. 61234) and
  519-646-6100 ext. 64545. A widely-published clinic address and number —
  *Parkwood Institute, Arthur J. Hobbins Entrance, Zone D 3rd Floor, Room D3-106, 550 Wellington
  Road, London, ON N6C 0A7 · 519-685-4292 ext. 42399 · toll-free 1-888-237-6967 ·
  fax 519-685-4585* — appears in secondary sources including the healthline family record
  `southwesthealthline.ca/displayservice.aspx?id=15674`. **I am recording it as
  secondary-sourced and NOT first-party verified**, per the correction rule. Parkwood tours:
  **519-685-4053** (first-party, from the VCP page).
- **Currency evidence:** live first-party hospital pages with current Urgent Care notices; the
  VCP page carries a current-year Remembrance Day photo caption naming the sitting President and
  CEO (Roy Butler) and the Foundation CEO (Michelle Campbell); the clinic describes active 2026-era
  research collaborations (machine-learning PTSD prediction, a moral-injury scale).
- **Confidence:** **high** on the clinic, its mandate, funding and catchment. **Medium** on the
  contact details, which are secondary-sourced.
- **Modality + provenance:** pass-2 military drill. One WebSearch for a Parkwood/veterans mental
  health clinic, then the own-site leg on `sjhc.london.on.ca`. ⚠ **The top search result was
  `ementalhealth.ca`, which is on the owner's do-not-enumerate list — I did not open it**, and the
  find is entirely from St. Joseph's own two pages.
- **Already carried?** `grep -ic "St. Joseph's Health Care\|Parkwood\|Operational Stress\|sjhc\|
  Veterans Care Program" data/local_resources.csv data/programs.csv` → **0 rows for Parkwood,
  Operational Stress, sjhc and Veterans Care Program.** ⚠ **One hit for "St. Joseph's Health
  Care" in `data/programs.csv` — and it is NOT this clinic.** It is
  `prog_osp_west_hamilton, Ontario Structured Psychotherapy — West Region (Hamilton)`, which
  merely names St. Joseph's as a delivery partner. **NEW**, and recorded this way because a
  name-substring de-duplicator would have suppressed it.

# AXIS — SEXUALITY AND RELATIONSHIPS  ⚠ *stigmatised class — own-site read mandatory*

Pass 1 found the one thing an index cannot find: **Community Living London's Social Sexual
Awareness Classes**, published as a single line on a ten-item parent page, absent from CLL's own
125-URL sitemap. That block was written to the six-test bar and **the register lost it to the
`### ⭐⭐ CANDIDATE —` heading**, so as far as the pool is concerned this axis has one row. Pass 1
also named **eight organisations it did not sweep**: Middlesex Community Living, Crest Support
Services, Quad County Support Services, ANOVA, Women's Rural Resource Centre of Strathroy & Area,
Regional HIV/AIDS Connection, London Family Court Clinic, Atlohsa.

**I swept four of the eight, chosen to answer the city-vs-county question**, plus RHAC. The
result is a clean split and it is the finding on this axis:

- **CITY:** CLL's Social Sexual Awareness Classes (pass 1, stands) **plus** Regional HIV/AIDS
  Connection, whose John Gordon Home is written up under the hospice axis above — an HIV/HCV
  residence with transitional, **respite** and end-of-life care, 16+, **naming Middlesex in its
  catchment**. RHAC is the largest sexual-health-adjacent body in this area and pass 1 never
  opened it.
- **COUNTY: VERIFIED ABSENCE, by complete own-site enumeration of both county developmental-
  services agencies.** Details and the trap that nearly produced a false positive are in the
  hunt record. **There is no county equivalent of CLL's class.**

### Community Living London Social Sexual Awareness Classes — RE-EMITTED so the register can see it; pass 1's evidence stands, this heading is parseable
- **What it is:** educational workshops for people with disabilities about building healthy
  relationships.
- **Who runs it:** Community Living London (CLL), registered charity **# 10808 7222 RR0001**.
  Charity tier.
- **Which municipality:** **City of London.** ⚠ CLL publishes **no catchment sentence at all**
  (established in `06_snowball_sub_dd.md` §A3), so *"London only"* must NOT be written as an
  exclusion. Whether a Middlesex family may attend is unstated by the source.
- **Catchment:** null — see above. That is the finding, not a gap.
- **Disability hook (quoted, and it is the entire published description):** *"**Social Sexual
  Awareness Classes** — Educational workshops designed to inform **people with disabilities**
  about building **healthy relationships**."*
- **Ages:** unstated. CLL's adult services are 18+; its Child & Youth Services are separate.
- **Cost:** not published on this page; possibly purchasable through CLL's Fee For Service stream,
  which lists *"Skill Development and Lifelong Learning Classes"*. **Flagged, not asserted.**
- **How to apply:** **519-686-3000 / info@cll.on.ca**; Fee For Service Supervisor **ext. 396**.
- **URLs:** `https://www.cll.on.ca/community-services` — the programme is one line in a ten-item
  list. ⚠ `cll.on.ca/sitemap.xml` (125 URLs, complete) contains **no URL matching `sexual`,
  `relationship`, `dating` or `consent`** — no URL-level or sitemap-level sweep can find this.
- **Contact:** 519-686-3000, info@cll.on.ca; fee-for-service location **190 Adelaide Street South,
  London**.
- **Currency evidence:** ⚠ weak-to-medium and not upgraded: site footer *"© 2023"* (not a signal in
  either direction), Squarespace publishes no `lastmod`, but the events calendar carries 2026
  entries and the enquiry form is live. **Confirm by phone before shipping.**
- **Confidence:** **medium.**
- **Modality + provenance:** ⚠ **NOT a new find — this is a RE-EMISSION of pass 1's block from
  `08_axes.md` axis 11, with the organisation name moved in front of the em-dash so the extractor
  keeps it.** Evidence is pass 1's; I did not re-load `cll.on.ca`. **A verifier should treat the
  evidence date as 2026-08-21 (pass 1's), not mine.** I am re-emitting rather than dropping it
  because the alternative is that the single best find on a stigmatised-class axis stays invisible
  to the register for a second wave running.
- **Already carried?** pass 1's grep returned 0 rows; I did not re-run it.

### Regional HIV/AIDS Connection PEP in Your Pocket — an ODSP-linked drug-coverage route on a stigmatised-class axis, logged as a lead
- **What it is:** RHAC's post-exposure-prophylaxis access page, which sets out how the drug cost
  is covered.
- **Who runs it:** Regional HIV/AIDS Connection, London.
- **Which municipality:** City of London base; RHAC's published catchment (see the John Gordon
  Home block) enumerates **Middlesex** among the counties served.
- **Catchment:** *"We serve Southwestern Ontario, including the City of London and the counties of
  Essex, Lambton, Sarnia, **Middlesex**, Perth, Oxford, and Huron."*
- **Disability hook (quoted):** the coverage list names ODSP directly — *"This includes but is not
  limited to the following: OHIP+ (for people under age 24 or over age 65), The Ontario Drug
  Benefit, **Ontario Disability Support Program**, and Non-Insured Health Benefit."*
  ⚠ **This is a benefit-interaction fact, not a disability service** — it tells an ODSP recipient
  that their drug card covers this. Useful; thin as a row on its own.
- **Ages:** the quoted line implies an under-24 / over-65 OHIP+ split; no gate stated for PEP.
- **Cost:** covered through the listed drug plans.
- **How to apply:** through RHAC, **519-434-1601** (Counterpoint) / **1-866-920-1601**.
- **URLs:** `https://www.hivaidsconnection.ca/pepinyourpocket` — LOADED-OK (200). ⚠ The whole-site
  spam-injection caveat in the John Gordon Home block applies to this host.
- **Contact:** as for John Gordon Home.
- **Currency evidence:** none dated on this page. **Weak.**
- **Confidence:** **low** — logged as a lead, not shipped. `low` does not ship; it is here so the
  next pass does not re-derive it.
- **Modality + provenance:** pass-2 sexuality drill; whole-site grep of RHAC's 70 fetched pages
  for `disabilit|ODSP|accessib|deaf|blind|wheelchair|cognitive|intellectual`. **Three hits in 70
  pages** — the other two were an accessibility notice about a building entrance and a line about
  *"accessible sex props"* in a safer-sex retail page.
- **Already carried?** `grep -i 'hivaidsconnection\|Regional HIV\|Counterpoint' data/…` →
  **0 rows.**

# RECOVERED FROM PASS 1 — three more blocks the parser ate, re-verified live today

These are **not new finds.** They are pass-1 candidate blocks on my seven axes that
`clean_name()` reduced to the string `CANDIDATE` and the register therefore never saw. I re-loaded
every URL on 2026-08-21 before re-emitting, and say where the live page now differs.

### La ribambelle, centre préscolaire francophone de London — the only FLSA-designated licensed child-care operator in South-West Ontario, with a named in-house special-needs navigator
- **What it is:** the francophone licensed child-care and **ON y va (EarlyON)** operator for
  London — nine centres across London and Sarnia — and, in its own words, the only licensed
  child-care service in South-West Ontario designated under the French Language Services Act.
- **Who runs it:** La ribambelle, charity/non-profit tier; **FLSA-designated public service agency,
  O. Reg. 398/93 item 179** (consolidation period **January 1, 2026**). ⚠ The regulation names the
  now-abolished *Ministry of Children and Youth Services* — **record the designation, not the
  ministry.**
- **Which municipality:** **City of London** (head office and centres) and Sarnia. ⚠ **No Middlesex
  County site is published**, consistent with the O. Reg. 272/25 designated area being the City of
  London and nothing else.
- **Catchment:** *"Nos 9 centres, qui couvrent les régions de **London et Sarnia**, Ontario…"* and
  *"La ribambelle est aussi **le seul service de garde agréé du Sud-ouest de l'Ontario qui est
  désigné sous la Loi des services en français** de l'Ontario."*
- **Disability hook (quoted — a named in-house ROLE, not a boilerplate line):** *"Nous fournissons
  du support à l'enfant, aux parents et à l'éducateur par l'entremise de notre **intervenante en
  éducation** dont le rôle est de **connaître tous les services offerts en français et anglais
  pouvant supporter les besoins particuliers de certains enfants dans leurs développements**. Avec
  l'aide de l'intervenante, les éducateurs et les familles travaillent en collaboration afin de
  pratiquer les stratégies proposées pour l'enfant par **les partenaires communautaires
  spécialisées**."* ⭐ **A staff person whose job is to navigate special-needs services in both
  languages for a francophone family** — the francophone door into this area's special-needs
  resourcing.
- **Ages:** **Poupons 0–18 mois · Bambins 18–30 mois · Préscolaires 30 mois–5 ans**, plus ON y va
  (parent-and-child, 0–6).
- **Cost:** not published; licensed care, so CWELCC and fee subsidy apply. ⚠ **And the Phase A
  split bites here:** a **London** family goes to the **City** for fee subsidy, a **Middlesex**
  family to the **County** (519-434-7321 ext. 2289).
- **How to apply:** `/inscription`, or the London contact page.
- **URLs:** `https://www.laribambelle.ca/` — **RE-VERIFIED LOADED-OK 2026-08-21 (200, 49,975 b)** ·
  `https://www.laribambelle.ca/noncs-de-programme` — **RE-VERIFIED LOADED-OK (200, 48,102 b), and
  the `intervenante en éducation` prose above was read off the live page today, not copied.**
  ⚠ `/enonces-de-programme` — the natural French slug — is a **404 carrying 36,732 bytes**; the
  real slug is the typo'd `/noncs-de-programme`, and only the sitemap gives it.
  ⚠ `/centres-on-y-va/london-sarnia`, `/london`, `/centres/london` are 200s that render as
  JS-populated shells — **the nine centre addresses are not in the static HTML.** Named gap,
  unchanged from pass 1.
- **Contact:** **Siège social, 403 Springbank Drive, London, Ontario N6J 1G7 · 1-519-472-2334 ·
  sans frais 1-800-575-0674 · télécopieur 1-519-472-1374.** (Satellite: 1103 Michigan Ave,
  Sarnia N7S 2B5, 1-519-542-2129.)
- **Currency evidence:** ⚠ **medium, unchanged.** The legal designation is current (O. Reg. 398/93,
  consolidation period January 1, 2026) and the site plus registration funnel are live today; the
  strongest dated first-party artifact is still a **Plan pluriannuel 2022-2027**. No 2025/2026
  dated artifact found.
- **Confidence:** **high** that the body exists, is FLSA-designated and runs francophone child care
  and ON y va in London; **medium** on operational detail and currency.
- **Modality + provenance:** **pass-1 find (`08_axes.md` axis 2), recovered.** Originally found
  from the regulation via the e-Laws REST endpoint, then an own-site leg. **I re-loaded both URLs
  and re-read the hook prose on 2026-08-21.**
- **Already carried?** `grep -i 'ribambelle' data/local_resources.csv data/programs.csv` → **0 rows
  in both** (re-run by me today).

### Southwestern Ontario Military Family Resource Centre (SWOMFRC) — the MFRC for this area, at Wolseley Barracks; its own domain is a parked ad page while its email on that domain works
- **What it is:** the Military Family Resource Centre for this area — family services for Canadian
  Armed Forces members, Veterans and their families, based on the base in London.
- **Who runs it:** SWOMFRC, its own Board of Directors, within the CFMWS / Military Family Services
  system. Charity / federal-community tier.
- **Which municipality:** **City of London** — the site is **Wolseley Barracks**. ⚠ Catchment is
  regional ("Southwestern Ontario") and therefore includes **all eight Middlesex municipalities**;
  **the gate is military affiliation, not geography** — the opposite shape from almost every other
  body in this area.
- **Catchment:** "Southwestern Ontario", per the CFMWS community page.
- **Disability hook:** ⚠ **NONE on the local surface.** Pass 1 verified this by enumerating all
  **8,636 URLs of `cfmws.ca/sitemap.xml`** and comparing communities: a
  `support-to-families-with-special-needs` page exists for **Borden, Edmonton, Greenwood,
  Kingston, Meaford, Montreal Region, Moose Jaw, National Capital Region, Petawawa, Suffield,
  Valcartier, Wainwright and Yellowknife**, plus a nine-page suite for **Esquimalt** — **and there
  is none under `southwestern-ontario/`**. **That absence stands.** The hook is the national
  programme in the next block, which SWOMFRC is the local body to help claim.
- **Ages:** all military family members.
- **Cost:** not published.
- **How to apply:** direct contact.
- **URLs:** `https://cfmws.ca/southwestern-ontario/` — **RE-VERIFIED LOADED-OK 2026-08-21
  (200, 43,877 b)** · `https://www.cafconnection.ca/London.aspx` — **301s to the cfmws.ca page;
  any carried `cafconnection.ca/London` URL is a legacy redirect.** ·
  `…/southwestern-ontario/locations` — **404 carrying 24,627 bytes.**
  ⚠⚠ **`https://swomfrc.ca/` — RE-VERIFIED TODAY AS A 200 CARRYING 581 BYTES.** Its title is
  *"This site is under development"* and its body is an iframe pointed at a domain-parking ad host.
  **NEVER SHIP `swomfrc.ca` AS A URL** — and note the sharp edge: **the organisation's published
  email is `programs@swomfrc.ca`**, so the domain is live for mail while its web root is parked.
  **The email is good; the URL is not, and both halves must ship together.**
- **Contact:** **Main Office — Wolseley Barracks, 701 Oxford Street East, London, ON N5Y 4T7 ·
  519-660-5366 · programs@swomfrc.ca.**
- **Currency evidence:** its own events feed on the live CFMWS page (pass 1 read entries dated
  July–September 2026, including an AGM on 2026-09-21).
- **Confidence:** **high** on existence, siting, contact and currency; **low** that it runs any
  disability-specific local programme.
- **Modality + provenance:** **pass-1 find (`08_axes.md` axis 17), recovered.** I re-loaded the
  CFMWS community page and re-tested `swomfrc.ca` today; both results are unchanged.
- **Already carried?** pass 1's grep returned **0 rows**; I did not re-run it.

### National Child and Youth Disability Reimbursement Program (Support Our Troops / CFMWS) — real money for a CAF family's disabled child, with dated windows, a pay-first rule, and respite explicitly excluded
- **What it is:** a reimbursement fund for Canadian Armed Forces families for a disabled
  school-aged child's assessments, therapies and equipment.
- **Who runs it:** **Support Our Troops**, the CFMWS charitable arm — national charity tier. **The
  local help surface is SWOMFRC at Wolseley Barracks.**
- **Which municipality:** national — reaches **all nine** municipalities for a military family.
- **Catchment:** national; the gate is CAF service, not geography.
- **Disability hook (quoted):** *"Currently serving Regular and Reserve Force CAF members with
  **dependent school-aged children with disabilities who require accommodations to access their
  education**… Dependent school-aged children must be enrolled in an accredited elementary or
  secondary school **or following a homeschool program**."*
- **Ages:** school-aged dependants. In scope 0–65.
- **Cost / value (RE-VERIFIED verbatim today):** *"The program provides a **one-time reimbursement
  per category of support per child per fiscal year**: **Assessments/therapies, up to a maximum of
  $1,500**, not already covered by insurance; and/or **Equipment, up to a maximum of $1,000**, not
  already covered by insurance."* ⚠ **It stacks BEHIND insurance** — only what is *"not already
  covered"*.
- ⚠⚠ **READ FOR EXCLUSIONS, and they are severe for this population:** *"Exclusions: **Camps,
  respite care, tutoring services**, life sustaining medical services, medical travel expenses"*
  and *"Warranties, repair/replacement packages, cellular devices, delivery/shipping fees,
  accessories… life sustaining medical equipment/prescriptions."* **Respite and camps — the two
  things a caregiver most often asks for — are explicitly out.**
- **How to apply:** ⚠ **the family must pay first.** *"There is **no pre-approval process**; all
  required validating documents and **paid invoices** must be submitted together in the Request for
  Reimbursement Form."* Requires the member's Member Personnel Record Resume plus professional
  validation and receipts. *"Submitting the reimbursement request form does not guarantee
  funding."*
  ⭐ **THE DATED WINDOWS — RE-VERIFIED WORD-FOR-WORD ON 2026-08-21:** *"**Application Window 1:
  15 June 2026 at 06:00 – 3 July 2026 at 16:00; Application Window 2: 15 October 2026 at 06:00 –
  5 November 2026 at 16:00; Application Window 3: 15 February 2027 at 06:00 – 5 March 2027 at
  16:00.** All application window open and close times are listed in Eastern Time (ET). Each
  application window accepts receipts dated at any time during the fiscal year, **starting 1 April
  2026**."* ⚠ *"Reimbursement requests will be accepted within designated application windows **or
  until the maximum funding amount for the application window is reached, whichever comes
  first**"* — **first-come-first-served inside the window.**
  ⭐ **Useful detail pass 1 did not record, read today:** *"You may submit assessment/therapy
  receipts in **one** application window and equipment receipts in a **different** application
  window."*
  ⚠⚠ **AS OF 2026-08-21 THE FORM IS CLOSED — window 1 ended 3 July and window 2 opens 15 October
  2026.** A family told "apply now" today would find nothing; there is a notification list instead.
  **This fact has a short half-life and must ship with its observation date.**
- **URLs:** `https://cfmws.ca/support-services/education/education-supports/national-child-and-youth-disability-reimbursement-program`
  — **RE-VERIFIED LOADED-OK 2026-08-21 (200, 28,424 b), body read in full.** ⚠ The intuitive slug
  `/support-services/families/children-youth/families-with-children-youth-with-disabilities` is a
  **404 with 24,664 bytes of chrome**; the real one is `…/families-with-special-needs` and only
  the sitemap gives it.
- **Contact:** **education@cfmws.com**; **Support Our Troops, 4210 Labelle Street, Ottawa, ON
  K1A 0K2**, supportourtroops@cfmws.com. **Locally: SWOMFRC, 519-660-5366.**
- **Currency evidence:** the 2026-27 fiscal-year application windows above, re-read today.
  ⚠ The page footer reads *"© 2024 CFMWS"* — **a copyright footer is not a currency signal in
  either direction**; the dated windows settle it. (Compare the GOADogs block above, where the
  same rule saves a live organisation from a 2007 footer.)
- **Confidence:** **high.**
- **Modality + provenance:** **pass-1 find (`08_axes.md` axis 17), recovered and re-verified.**
- **Already carried?** pass 1's grep returned **0 rows**; I did not re-run it.
- ⚠ **Adjacent, still NOT worked (declared, unchanged from pass 1):** the same navigation exposes
  a **National Inclusion Support Process** under PSP Summer Camps, a **Support to Sports
  Participation Grant**, **Assistive Equipment Grants** under Ill and Injured Support, **Soldier
  On**, and a **National Medical Travel Assistance Program**. Each is plausibly in scope; **none
  has been read by anyone.**
