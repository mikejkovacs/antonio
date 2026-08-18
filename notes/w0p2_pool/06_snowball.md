# Toronto retro sweep — finder 06, modality: AGENCY SNOWBALL

Status: COMPLETE. (Run was interrupted mid-way by a host sleep; file was saved early and then
finished. My school-boards sub-agent survived and its 17 candidates are in
`findings/06_sub_schoolboards.md` — read back in full and summarised in Section H. My hospitals
sub-agent was killed before writing anything; I did its highest-value target myself, Section G.)

**Totals: 13 candidates of my own (2 ended/stale, 9 high, 6 medium — see counts in the hunt
file), plus 17 from the surviving sub-agent, plus ~25 leads. ~75 candidates filtered out as
out-of-scope by me and 15 by the sub-agent = ~90 rejected.**

Method: started from the organisations Antonio already carries (Extend-A-Family, Community
Living Toronto / ConnectABILITY, Surrey Place, Family Service Toronto) and walked their
resource pages, referral lists, community-links pages and fee-for-service directories, then
walked the next ring out.

The single densest source found was **Surrey Place's "While You Wait" referral list**
(https://www.surreyplace.ca/resources/while-you-wait, LOADED-OK) — 101 enumerated entries,
curated by the DSO Toronto Region host agency. Second densest: **ConnectABILITY family
support groups** (Community Living Toronto, LOADED-OK) — 31 entries. Third:
**Extend-A-Family "Community Links"** (LOADED-OK) — ~40 entries.

Scope filtering was aggressive and is reported at the bottom (this modality's measured
precision is 32%; roughly three quarters of what these lists name is out of scope).

---

## A. ENDED / STALE — highest-value class

### respiteservices.com Toronto + CHAP (Community Helpers for Active Participation) — **CEASED 1 April 2025**
- **What it is:** Was Toronto's independent respite-provider registry and matching database —
  screened independent respite workers families could hire with SSAH/Passport funds, plus a
  network-agency respite options directory. Described on the site as Canada's largest
  independent respite provider database (>7,000 registered families, >1,500 screened providers).
- **Who ran it:** Hosted and owned for Toronto by **Geneva Centre for Autism** — an
  organisation Antonio ALREADY CARRIES.
- **Status quote:** "effective April 1, 2025, this site no longer operational. The Geneva
  Centre in Toronto, which has hosted the site since its launch, has made the difficult
  decision to end their role as owner and host." The page directs users to "contact your local
  host agency for further information regarding supports in your community."
- **Why this matters:** Surrey Place's CURRENT "While You Wait" referral list (the DSO Toronto
  Region host agency's own list) still sends families to
  `https://www.respiteservices.com/Toronto/respiteservices/chap` with phone 416-322-6317 ext 1.
  A Toronto caregiver following the official DSO referral list today lands on a dead service.
  This is the "live-looking page for a program that quietly ended" class.
- **URLs:** https://www.respiteservices.com/Toronto/respiteservices/chap — LOADED-OK (serves
  the closure notice). https://www.supportyourway.ca/Toronto/respiteservices — SSL handshake
  failure (TLSV1_ALERT_INTERNAL_ERROR), NOT resolved — see hunt file.
- **Currency evidence:** the dated closure notice itself (1 April 2025).
- **Confidence:** HIGH that it ceased. **UNRESOLVED:** whether a successor Toronto host exists.
  The platform appears to have rebranded to `supportyourway.ca` and other regions (Halton,
  Peel, York, Durham) still have host agencies listed — but I could not load the Toronto page
  to confirm whether Toronto was re-hosted or left uncovered.
- **Modality + provenance:** snowball — Surrey Place "While You Wait" → respiteservices.com.
- **New?** Not in inventory. **Directly bears on the `respite_provider` checklist cell.**

### Families for a Secure Future — domain dead
- **What it was:** Listed on Extend-A-Family Toronto's Community Links page as serving "adults
  with developmental disabilities and supports them to become more engaged in directing their
  lives."
- **URL:** https://www.familiesforasecurefuture.ca/ — **DNS failure (ENOTFOUND)**, i.e. the
  domain no longer resolves at all.
- **Status:** A carried organisation (Extend-A-Family) is publishing a dead referral link.
- **Confidence:** HIGH that the domain is dead; LOW on whether the organisation itself ended or
  merely moved. Not chased further — low value as a row, flagged as a stale referral.
- **New?** Not in inventory.

---

## B. HIGH-CONFIDENCE CANDIDATES

### Cota (Cota Health)
- **What it is:** A Toronto agency delivering case management, supportive housing and Adult
  Protective Service Worker (APSW) support to adults with developmental disabilities, mostly
  those with a co-occurring mental illness.
- **Who runs it:** Cota — charity / MCCSS- and health-funded community agency.
- **Catchment:** "live in the City of Toronto"; must reside "within the City of Toronto
  borders". Service teams aligned to Ontario Health Team areas: North York IST, Scarborough
  IST, Toronto West IST, Toronto East IST.
- **Disability hook (quoted):** Dual Diagnosis Case Management serves "adults (16+ years)
  living with a co-occurring developmental disability and a diagnosis of serious mental illness
  and live in the City of Toronto". APSW serves "adults with developmental disabilities who
  have lower support needs" who are "living with a caregiver(s) 50+ years of age". Supportive
  Housing serves individuals "with a dual diagnosis (a developmental disability and co-occurring
  mental illness)".
- **Ages:** 16+ (dual diagnosis stream).
- **Cost:** Not stated on the page; MCCSS/health-funded stream implies no fee.
- **How to apply:** Dual Diagnosis Case Management — download and complete the application
  form direct to Cota. APSW + Supportive Housing — **via DSO Toronto Region**, not direct.
- **URLs:** https://cotainspires.ca/developmental-services/ — direct fetch returned truncated
  content; **LOADED-OK via https://r.jina.ai/https://cotainspires.ca/developmental-services/**
- **Contact:** 416-785-9230 (main, from cotainspires.ca); DSO route 1-855-372-3858.
- **Currency evidence:** application form link versioned "2026/07".
- **Confidence:** HIGH — named independently by both the Surrey Place referral list and web
  search; explicit quoted eligibility; distinct dual-diagnosis niche.
- **Modality + provenance:** snowball — Surrey Place "While You Wait" + search for Toronto
  adult DS agencies.
- **New?** NOT in inventory. **Note the APSW + dual-diagnosis niche is not covered by any
  carried Toronto org** — this is a genuine gap, not a duplicate of Community Living Toronto.

### WoodGreen Community Services — Services for Adults with Developmental Disabilities
- **What it is:** Two DSO-referred programs: an Adult Protective Service Worker (case
  management into housing, medical, mental health, legal, employment and social services) and a
  Supported Independent Living program giving up to one hour weekly of in-person support.
- **Who runs it:** WoodGreen Community Services — large Toronto multi-service charity.
- **Catchment:** Toronto (WoodGreen is a Toronto agency; program partnered with DSO Toronto).
- **Disability hook (quoted):** "Adults 18+ with a developmental disability. Clients must be
  referred by Developmental Services Ontario."
- **Ages:** 18+.
- **Cost:** **Free.**
- **How to apply:** Referral required through DSO Toronto Region.
- **URLs:** https://www.woodgreen.org/programs/services-for-adults-with-developmental-disabilities
  — LOADED-OK. Sibling programs linked from it: "Services for Children with Developmental
  Disabilities" and "Services pour les Enfants ayant une Déficience Intellectuelle" (a
  FRENCH-LANGUAGE children's DD service — worth a row of its own).
- **Contact:** Robyn Nirmallarajan, Program Manager, (416) 578-1952; Mon–Fri 09:00–17:00.
- **Currency evidence:** program listed as "Year-round" with no end date, on a live program page.
- **Confidence:** HIGH — explicit quoted eligibility, named program manager and direct phone.
- **Modality + provenance:** snowball — ConnectABILITY family support groups named WoodGreen's
  Parent Outreach Program (Bonnie Heath, 416-645-6000 x1311), which led to WoodGreen's own
  disability program set.
- **New?** NOT in inventory.
- **Also at WoodGreen (separate, in scope):** *Parent Outreach Program* (parents of children
  with developmental disabilities; Danforth Parent Support Group at 815 Danforth; Bonnie Heath,
  bheath@woodgreen.org, 416-645-6000 ext 1311) — co-runs "Parent Share" with Community Living
  Toronto. And *Crisis Outreach Service for Seniors (COSS)* — **FILTERED, seniors-only.**

### Centre for Independent Living in Toronto (CILT) — Direct Funding + Attendant Service Application Centre (ASAC)
- **What it is:** CILT runs the **Direct Funding Program** (self-managed attendant services —
  the participant becomes the employer of their own attendants and receives a budget to
  recruit, hire and train them) and hosts **ASAC**, the Attendant Service Application Centre.
- **Who runs it:** Centre for Independent Living in Toronto — charity; Direct Funding is
  province-wide but **CILT is the delivering body and it is based in Toronto**.
- **Catchment:** area served recorded as **Toronto (Old Toronto)**; the funding itself is
  "portable within Ontario". In scope as a Toronto-based delivery agent (brief §"bodies serving
  it from outside it").
- **Disability hook (quoted):** "adults with **permanent physical disabilities** to become
  employers of their own personal care attendants"; directory eligibility line "Persons with
  disabilities living or planning to live independently in the community". Must be an Ontario
  resident with a valid Ontario Health Card, **16 years of age or older**.
  **⚠ TRAP FLAG — this is exactly the measured trap in the brief:** despite the "Independent
  Living" name, the eligibility is a **permanent PHYSICAL disability**. It does NOT serve
  developmental-disability-only clients. Any row must carry that restriction.
- **Ages:** 16+.
- **Cost:** Free. Service cap: max average 7 hours/day of attendant service (≈210 hrs in a
  30-day month; 212.2 hrs/month averaged annually).
- **How to apply:** www.dfontario.ca/application ; ASAC at 416-599-2458, asac.info@cilt.ca
- **URLs:** https://cilt.ca/programs-and-services/ — **403 Forbidden**; retry via
  r.jina.ai returned a **bot-verification/CAPTCHA interstitial**, not content → **NEEDS BROWSER**.
  https://www.torontocentralhealthline.ca/displayservice.aspx?id=186326 — LOADED-OK (full record).
  https://cilt.ca/wp-content/uploads/2026/04/ASAC-Application-April-2026.pdf — found via search
  index, not loaded.
- **Contact:** 365 Bloor St E, Suite 902, Toronto ON M4W 3L4 · 416-599-2458 ext 227 ·
  toll-free 1-800-354-9950 · TTY via Bell Relay 711 · fax 416-599-3555 · dfinfo@cilt.ca ·
  www.dfontario.ca  (source: torontocentralhealthline record)
- **Currency evidence:** healthline record **last updated 27 July 2026**; ASAC application form
  filename dated **April 2026**.
- **Confidence:** HIGH — independently verified on a third-party directory record with a recent
  last-updated date, plus a dated application form.
- **Modality + provenance:** snowball — Extend-A-Family "Community Links" (HOUSING section)
  named "Centre for Independent Living"; confirmed via healthline.
- **New?** NOT in inventory. This is a significant miss: attendant services / self-directed
  personal care is a whole route Toronto families use, and CILT also runs the
  **Parenting With a Disability Network** (https://cilt.ca/programs-and-services/parenting-with-a-disability-network/
  — not loaded, NEEDS BROWSER).

### JVS Toronto — Disability Employment Services
- **What it is:** A cluster of disability-specific employment programs, several of them
  DSO-referral-gated, run by a Toronto charity.
- **Who runs it:** JVS Toronto — charity; several programs funded by Employment Ontario / MCCSS.
- **Catchment:** "resident of Ontario" for the ODSP/Employment-Ontario streams; multiple Toronto
  service locations plus York Region offices.
- **Disability hook (quoted), per program:**
  - *Get Ready To Work* — "Identify as having a disability. Not in school and not working
    full-time. Ontario resident, eligible to work in Canada. Actively looking for work"
  - *Specialized Employment Services (ODSP)* — "Open to individuals of legal working age;
    receiving ODSP supports, must be resident of Ontario and eligible to work in Canada"
  - *ASD Job Readiness Project* — "For individuals, age 18 to 30, who have been diagnosed on
    the Autism Spectrum, including Asperger's, and are struggling to find or maintain employment"
  - *RiseAbility Pre-Employment & Skills Development* — "adults with developmental disabilities"
  - *Al Green Resource Centre* — "individuals with learning or developmental disabilities";
    "These programs require a referral from Developmental Services Ontario"
  - *Developing Work Connections* — "individuals 18 and older, with developmental disabilities"
  - *Youth: Community Choices for Success* — "individuals aged 18 to 29 with Dual Diagnosis.
    This means a mental health diagnosis coupled with a developmental disability"
  - *Person Directed Planning Initiative* — DSO referral required
- **Ages:** varies by program — 18–30 (ASD), 18–29 (dual diagnosis), 18+ (Developing Work
  Connections), legal working age (ODSP stream).
- **Cost:** Free for Get Ready To Work, Specialized Employment Services and ASD Job Readiness
  (ASD stream includes a **paid work placement up to 14 weeks**). RiseAbility is sold in
  2/3/5-days-per-week packages — **fee-for-service, price not published**.
- **How to apply:** 416-787-1151; online "Jump-start Your Job Search" form; DSO referral for
  the developmental-services streams.
- **URLs:** https://www.jvstoronto.org/find-a-job/disability-employment-services/ — LOADED-OK.
  riseability.jvstoronto.org — referenced, not loaded.
- **Contact:** 416-787-1151, from the disability-employment-services page.
- **Currency evidence:** events listed through **August 2026** on the live site.
- **Confidence:** HIGH — eight programs with quoted per-program eligibility on the org's own page.
- **Modality + provenance:** snowball — Surrey Place "While You Wait" EMPLOYMENT SUPPORTS.
- **New?** NOT in inventory. Note: Person Directed Planning and the DSO-referral programs
  overlap conceptually with carried agencies but JVS itself is uncarried.

### Bob Rumball Canadian Centre of Excellence for the Deaf / Bob Rumball Foundation for the Deaf
- **What it is:** Toronto's Deaf-services organisation — the only Deaf/Hard-of-Hearing EarlyON
  Child and Family Centre in the GTA, Deaf mental-health services, and adult developmental
  services specifically for Deaf adults with developmental disabilities or dual diagnosis.
- **Who runs it:** Bob Rumball Foundation for the Deaf — charity, serving since 1960.
- **Catchment:** GTA (the EarlyON centre is described as the only one in the GTA); main campus
  in North York, Toronto.
- **Disability hook (quoted):** mission — "We provide care and opportunities in a
  communication-rich environment that enhances the quality of life of the Deaf community."
  Adult Developmental Services "targets Deaf/deafened individuals with developmental
  disabilities or dual diagnoses" (residential, day programs, community participation supports).
- **Ages:** infancy through adulthood (site claims services spanning to age 109). **The
  Seniors' Services stream (59+) and the Barrie Deaf Long Term Care home are OUT of scope.**
- **Cost:** Not published on the pages loaded.
- **How to apply:** 416-449-9651 / TTY 416-449-2728.
- **URLs:** https://bobrumball.org/ — LOADED-OK.
- **Contact:** 2395 Bayview Ave., North York ON M2L 1A2 · 416-449-9651 · TTY 416-449-2728 ·
  Mon–Fri 08:30–17:30. (source: bobrumball.org)
- **Currency evidence:** news announcements dated **2026**.
- **Confidence:** HIGH for existence and Toronto service; MEDIUM on the operational detail
  (eligibility prose per program, cost, intake route not published on the pages loaded).
- **Modality + provenance:** ring-2 snowball on sensory-disability agencies with a real Toronto
  service, after the DD-agency ring.
- **New?** NOT in inventory. **No Deaf-serving organisation appears in the Toronto inventory at
  all** — this looks like a whole uncovered disability population, not a single missing row.

### Toronto Police Service — Vulnerable Persons Registry (VPR)
- **What it is:** A free, voluntary registry letting a person with a disability (or their
  guardian) pre-file information with police so first responders know what the person is coping
  with before they arrive.
- **Who runs it:** Toronto Police Service — municipal.
- **Catchment:** Toronto; administered through local police divisions.
- **Disability hook (quoted):** "a voluntary database that provides important information to
  first responders about the issues that vulnerable members of the community might be coping
  with." Entry accepted "only if it is entered by the vulnerable person named in the record,
  their parent or guardian or a person with power of attorney or similar authority over the
  individual."
- **Ages:** No age restriction stated.
- **Cost:** Free.
- **How to apply:** online or paper application → attend your local police division with
  government photo ID and guardianship documentation → verification, confirmation email.
  **Entries expire after two years**; renewal via supplemental report.
- **URLs:** https://www.tps.ca/services/vulnerable-persons-registry/ — direct fetch **403**;
  **LOADED-OK via https://r.jina.ai/https://www.tps.ca/services/vulnerable-persons-registry/**
- **Contact:** VPR@tps.ca
- **Currency evidence:** live online submission links and active verification procedure on the
  current page.
- **Confidence:** HIGH.
- **Modality + provenance:** snowball — Surrey Place "While You Wait" CRISIS SUPPORT section.
- **New?** NOT in inventory. The **two-year expiry** is the kind of operational detail that
  makes this worth a row rather than a mention.

### Variety Village (Variety – The Children's Charity of Ontario)
- **What it is:** A large adapted fitness / recreation / adaptive-sport facility in Scarborough,
  with a **published membership subsidy** for people who need financial assistance.
- **Who runs it:** Variety – The Children's Charity of Ontario.
- **Catchment:** Toronto and surrounding regions; also delivers "programming through partner
  facilities across Ontario" with MLSE, regional municipalities and the YMCA.
- **Disability hook (quoted):** describes itself as "Toronto's leading inclusive community hub
  for fitness, recreation, and adaptive sports" with programming for "persons with a disability".
  **⚠ Caveat:** the facility is explicitly open to "people of all ages and abilities" — it is
  inclusive rather than disability-gated, so the disability hook is the adaptive-sport
  programming and the subsidy, not an eligibility restriction.
- **Ages:** all — infant/toddler 0–23 months, child 2–13, youth 14–20, adult 21–64, senior 65+,
  family. (In-scope bands are 0–64.)
- **Cost / value (published, incl. HST, effective 1 October 2025):** monthly — adult $67.48,
  child $36.28, youth $42.90, family $136.28, infant/toddler $19.99. Four-month one-time —
  adult $375.10, child $194.75, youth $231.54, family $750.20.
- **Subsidy (quoted):** "Membership subsidies are available for individuals and families who may
  need financial assistance, through Variety – the Children's Charity of Ontario (Foundation)."
  Eligibility determined on household income; applicant must complete a financial assistance
  application, provide income documentation, speak with a Membership Services Representative,
  and supply **medical and financial information**.
- **How to apply:** membership@varietyontario.ca / (416) 699-7167.
- **URLs:** https://www.varietyvillage.ca/ — LOADED-OK.
  https://www.varietyvillage.ca/membership/ — LOADED-OK (fee table + subsidy wording).
- **Contact:** 3701 Danforth Avenue, Scarborough ON M1N 2G2 · (416) 699-7167 ·
  info@varietyontario.ca
- **Currency evidence:** **fee schedule dated "effective October 1, 2025"**; fall 2026
  programming with registration open; hours Mon–Fri 06:00–22:00.
- **Confidence:** HIGH — dated fee schedule and quoted subsidy wording.
- **Modality + provenance:** snowball — Surrey Place "While You Wait" RECREATION, entry #1.
- **New?** NOT in inventory. Bears on `adapted_inclusive_recreation` and `recreation_fee_subsidy`
  as a **non-municipal** alternative to the City's Welcome Policy / AIS.
- **Borderline-keep reason:** kept despite being "all abilities" because the adaptive-sport
  programming and the income-tested subsidy are both published and disability-relevant.

### ARCH Disability Law Centre
- **What it is:** Ontario's specialty legal clinic practising **exclusively** in disability
  rights law.
- **Who runs it:** ARCH — a specialty legal clinic, "primarily funded by Legal Aid Ontario";
  established 1979. Based in Toronto.
- **Catchment:** Ontario (Toronto-based; in scope as a Toronto-situated body serving Toronto).
- **Disability hook (quoted):** "a specialty legal clinic that practices exclusively in
  disability rights law"; "dedicated to defending and advancing the equality rights,
  entitlements, fundamental freedoms, and inclusion of **persons with disabilities with low
  income** in Ontario."
- **Ages:** not restricted.
- **Cost:** Legal Aid Ontario funded; fee not stated on the homepage.
- **Areas of law:** accessibility laws, attendant services, education, transportation, human
  rights, workplace accommodation, decision-making rights, Medical Assistance in Dying.
- **How to apply:** via https://archdisabilitylaw.ca/contact (not loaded).
- **URLs:** https://archdisabilitylaw.ca/ — LOADED-OK.
  https://archdisabilitylaw.ca/contact — NOT loaded, contact details still needed.
- **Contact:** address published elsewhere as 425 Bloor Street East, Suite 110, Toronto ON
  M4W 3R4 (seen in an ARCH fact-sheet URL/title, **not** confirmed on a loaded page —
  treat as unverified until the contact page is loaded).
- **Currency evidence:** live ARCH Updates signup and a current Anti-Ableism Policy; weak — a
  dated item is still wanted.
- **Confidence:** MEDIUM-HIGH — identity and mandate are certain and independently corroborated
  (named on BOTH the Surrey Place list and the Extend-A-Family list); contact details and a
  dated currency marker are not yet verified on a loaded page.
- **Modality + provenance:** snowball — named in the LEGAL section of both Extend-A-Family
  "Community Links" and Surrey Place "While You Wait".
- **New?** NOT in inventory. The inventory carries **six general community legal clinics** but
  no **specialty disability** clinic — ARCH is the body those six refer disability-rights
  matters to. Clear gap in `community_legal_clinic`.

---

## C. MEDIUM-CONFIDENCE CANDIDATES

### Montage Support Services (of Metropolitan Toronto)
- **What it is:** A Toronto developmental-services agency running community homes (residential),
  supported independent living, respite services, person-inspired planning, employment support
  and a relationship group.
- **Who runs it:** Montage Support Services — charity; legal name "Montage Support Services of
  Metropolitan Toronto".
- **Catchment:** Metropolitan Toronto (from the legal name); one event location noted in
  Bradford ON.
- **Disability hook (quoted):** supports "people with developmental disabilities" and
  individuals "with diverse needs"; "delivers person-inspired services to people who require
  diverse supports". **Formal eligibility criteria are NOT published on the homepage** — this
  is why confidence is medium, per the brief's "eligibility prose, not the title" rule.
- **Ages:** not specified.
- **Cost:** not specified; residential/SIL implies MCCSS funding + DSO referral.
- **How to apply:** referral process not described on the homepage.
- **URLs:** https://www.montagesupport.ca/ — LOADED-OK. Contact page not loaded.
- **Contact:** not published on the homepage — **outstanding**.
- **Currency evidence:** a "Gone Country" event dated **27 September 2026**; an **August 2026**
  blog post by CEO Tullio Orlando; organisation states 31 years of operation.
- **Confidence:** MEDIUM — organisation and currency are certain; eligibility, catchment
  boundary, ages, cost and intake route are all unpublished on the pages loaded.
- **Modality + provenance:** snowball — ConnectABILITY family support groups (Montage runs
  "Life with Loss" and co-runs the Ontario-wide virtual moms' group with Community Living
  Toronto).
- **New?** NOT in inventory. Also runs **respite** — bears on `respite_provider`.

### The Access Point (Toronto Mental Health and Addictions Access Point)
- **What it is:** Toronto's single coordinated-access application for mental health and
  addictions support services **and supportive housing** across a large provider network.
- **Who runs it:** The Access Point — Toronto coordinated-access body.
- **Catchment:** Toronto (name and address are Toronto; catchment not stated in prose on the
  page loaded).
- **Disability hook:** "coordinated access to a number of services within a large network"
  covering mental health/addiction support and supportive housing (shared and independent
  options with varying support levels). **Eligibility prose is NOT on the page loaded** —
  I could not confirm a developmental-disability or dual-diagnosis stream. Medium, not high.
- **Ages:** not specified.
- **Cost:** not specified.
- **How to apply:** online https://hub.theaccesspoint.ca/referralForm_0.php or a downloadable
  paper form (English and French).
- **URLs:** https://theaccesspoint.ca/ — LOADED-OK. https://theaccesspoint.ca/resources/ —
  not loaded (a further curated resource list; snowball target left on the table).
- **Contact:** 145 Front St East, Unit 301, Toronto ON M5A 1E3 · (416) 640-1934 ·
  toll-free 1-888-640-1934 · fax (416) 499-9716. (source: theaccesspoint.ca)
- **Currency evidence:** site footer "Copyright © 2026"; program brochure dated **April 2025**.
- **Confidence:** MEDIUM — clearly operating and clearly the supportive-housing front door, but
  the disability hook is mental-health-general and the eligibility prose is unverified.
- **Modality + provenance:** snowball — Surrey Place "While You Wait" MENTAL HEALTH section.
- **New?** NOT in inventory. Relevant to supportive housing routing alongside `rgi_housing_registry`.

### Epilepsy Toronto
- **What it is:** Toronto's epilepsy agency — counselling, system navigation, peer support,
  employment services, children/youth services, recreation and life-skills programming.
- **Who runs it:** Epilepsy Toronto — registered charity (charitable no. 107306912RR0001).
- **Catchment:** Toronto-based; SeizeABILITY! described as "province-wide". **Catchment prose is
  not published** — medium, not high.
- **Disability hook (quoted):** services for "people living with epilepsy and other seizure
  disorders"; SeizeABILITY! targets "youth aged 16 to 30 with epilepsy"; a distinct **Functional
  Seizures Services** stream.
- **Ages:** children & youth stream; adult stream; SeizeABILITY! 16–30.
- **Cost:** not specified; appears free.
- **How to apply:** single intake form for all services — https://forms.gle/tiL8ZnxhexYrdroK8 —
  "Note that wait times vary (a few days to 4 weeks) depending on your needs and the
  availability of the appropriate staff."
- **Programs (each with a live URL under /about-us/programs-and-services/):** Adult Services ·
  Children & Youth Services · Epilepsy Employment Services · SeizeABILITY! · Functional Seizures
  Services · Public Education · Recreation Services · Securing Futures Life Skills · Support
  Groups (9 types) · Teaching Awareness Through Puppetry (TAP). Adult stream also lists UPLIFT
  (CBT group), ACT for Caregivers, SMART, and STREAM (memory challenges).
- **URLs:** https://epilepsytoronto.org/ — LOADED-OK.
  .../programs-and-services/adult-services/ — LOADED-OK.
  .../programs-and-services/epilepsy-employment-services/ — LOADED-OK.
  https://epilepsytoronto.org/programs-services/ — 404 (wrong path; correct path is
  /about-us/programs-and-services/).
- **Contact:** (416) 964-9095 · info@epilepsytoronto.org · **street address not published on
  the pages loaded — outstanding.**
- **Currency evidence:** events listed through **August 2026**; **October 2025** news items.
- **Confidence:** MEDIUM — rich, current and clearly disability-specific; downgraded only
  because catchment, cost and address are unpublished.
- **Modality + provenance:** ring-2 snowball on condition-specific Toronto associations.
- **New?** NOT in inventory. Employment services are **Employment Ontario funded**, so this is
  a funded local delivery agent, not just a support group. Also has a **caregiver** stream
  (ACT for Caregivers) — directly relevant to Antonio's user.

### Brain Injury Society of Toronto (BIST)
- **What it is:** Toronto's acquired-brain-injury peer-support and community organisation —
  support groups, a peer mentor program, social and arts programs, workshops, online programs.
- **Who runs it:** BIST — charity, established 2004.
- **Catchment:** Toronto (organisation name and address); **catchment prose not published**.
- **Disability hook (quoted):** serves "Acquired Brain Injury (ABI) survivors and their
  families". No formal diagnostic or age eligibility is published — medium, not high.
- **Ages:** not published.
- **Cost:** membership exists (bist.ca/join) but **fee is not disclosed** on the pages loaded.
- **How to apply:** https://www.bist.ca/join
- **URLs:** https://bist.ca/programs/ — LOADED-OK. https://bist.ca/ — LOADED-OK.
  https://bist.ca/about-bist/ — **404**. Programs: /support-groups, /social, /learn, /event,
  /brainy-boutique (not individually loaded).
- **Contact:** 40 St. Clair Avenue East, Suite 205, Toronto ON M4T 1M9 · 416-830-1485 ·
  info@bist.ca (source: bist.ca/programs)
- **Currency evidence:** dated **August 2026** events on the live calendar — Women and Brain
  Injury Support Group (online), Brain Injury Support Group (online), Freaky Friday (in person),
  Summer Switch Up, and a community education session on Functional Neurological Disorder.
- **Confidence:** MEDIUM — existence, address and currency are solid; eligibility prose, ages
  and cost are unpublished.
- **Modality + provenance:** ring-2 snowball on condition-specific Toronto associations.
- **New?** NOT in inventory. **No ABI-serving organisation appears in the Toronto inventory** —
  another possibly-uncovered population.

### Down Syndrome Association of Toronto (DSAT)
- **What it is:** GTA Down syndrome family association — yoga, cooking classes, family events,
  new-parent support, school/teacher resources, job resources, camp and recreation information.
- **Who runs it:** DSAT — registered non-profit charity.
- **Catchment (quoted):** "support and empower individuals with Down Syndrome and their families
  **throughout the GTA**."
- **Disability hook:** Down syndrome-specific by constitution; serves individuals with Down
  syndrome and their families, caregivers, siblings and support workers.
- **Ages:** new/expectant parents through adults (all life stages).
- **Cost:** programs vary, **$5–$20 suggested**; some free resources.
- **How to apply:** register online per event, or contact directly.
- **URLs:** https://www.dsat.ca/ — LOADED-OK.
- **Contact:** PO Box 40039, Liberty Village PO, Toronto ON M5V 0K7 · 416-966-0990 · info@dsat.ca
- **Currency evidence:** recurring events listed through **August 2026** (Tuesday Yoga Night,
  Thursday Yoga, Monday Cooking Class, Family Fun Day).
- **Confidence:** MEDIUM — clearly operating with a published fee band and a mailing address,
  but it is a PO box (no service address) and eligibility is by-condition rather than by
  written criteria.
- **Modality + provenance:** ring-2 snowball on condition-specific Toronto associations.
- **New?** NOT in inventory.

### Toronto Accessible Sports Council (TASC)
- **What it is:** A Toronto council connecting people with disabilities to adapted sport and
  recreation, with a member-organisation program directory.
- **Who runs it:** TASC — Toronto council/network.
- **Catchment (quoted):** "Toronto and Greater Toronto Area (GTA)"; mission is to "promote and
  facilitate accessible sport and recreation opportunities in Toronto".
- **Disability hook:** serves children, youth, adults and seniors with disabilities; the site
  cites that one in four Torontonians aged 15+ identify as having a disability.
- **Ages:** all ages; the Adaptive S.T.A.R. Award is for youth up to 25.
- **Cost:** not specified.
- **How to apply:** connect through TASC's program directory or contact TASC.
- **URLs:** https://torontoaccessiblesports.ca/ — LOADED-OK.
- **Contact:** (416) 910-0956 · 60 Langley Ave, Toronto ON M4K 1B5 · web contact form.
- **Currency evidence:** 2026 Adaptive S.T.A.R. Award nominations open **March–May 2026**;
  Paralacrosse event **5 June 2026**; Instagram activity Feb–Mar 2026.
- **Confidence:** MEDIUM — current and clearly in-population, but it is a **council/directory**
  rather than a service, so its row value is as a routing node for `adapted_inclusive_recreation`.
- **Modality + provenance:** snowball — Surrey Place "While You Wait" RECREATION section.
- **New?** NOT in inventory.
- **Onward snowball (member orgs named, NOT yet verified):** Withrow Park Ball Hockey,
  Lacrosse Canada, Lacrossing Barriers, Variety Ontario, **Cruisers Sports**, **Blind Sports**,
  **Parasport Ontario**, **Special Olympics Toronto**. Special Olympics Toronto and Cruisers
  Sports (a Toronto adapted sports club) are the two most likely additional Toronto rows.

### Toronto Family Network
- **What it is:** A volunteer parent network giving families support and information for
  navigating the **education system** and other sectors on behalf of a family member with a
  disability; speaks at conferences, delivers workshops, shares resources, participates in
  public consultations.
- **Who runs it:** An affiliated network of **Family Alliance Ontario**; leads Janis
  Jaffe-White and Reva Schafer.
- **Catchment:** Toronto.
- **Disability hook (quoted):** "provides support and information to families navigating the
  education system and other sectors involving their family members with a disability."
- **Ages:** not specified (education focus implies school-age plus transition).
- **Cost:** not specified.
- **How to apply:** 416-484-1536 · torontofamilynetwork@gmail.com
- **URLs:** https://family-alliance.com/affiliated-networks/toronto-family-network/ — LOADED-OK.
- **Contact:** as above; corroborated independently on ConnectABILITY's family-support-groups list.
- **Currency evidence:** **NONE FOUND — no date on either page.** This is the specific gap.
- **Confidence:** LOW-MEDIUM — two independent sources name it with the same phone number, but
  I found no dated evidence it currently runs, and it is a volunteer network with a gmail
  address. Flagging rather than asserting.
- **Modality + provenance:** snowball — ConnectABILITY family support groups → Family Alliance
  Ontario affiliate page.
- **New?** NOT in inventory.

---

## D. LEADS — named on carried orgs' pages, NOT yet verified (low confidence, listed so the
## verifier can decide whether to spend on them; I did not load their pages)

All of these are Toronto-located and disability-specific on their face, and all were named on a
resource page belonging to an organisation Antonio already carries. None has been checked
against the six evidence tests — treat as leads, not finds.

- **Gifted People Services** (giftedpeople.ca) — runs the Downtown Family Support Group (with
  Community Matters Toronto) and a North York Parent Group for Chinese-speaking families;
  info@giftedpeople.ca, 647-886-9062 / program@giftedpeople.ca, 647-978-8416. A
  **language-specific** disability family service — likely genuinely uncovered.
- **Asperger Society of Ontario** (aspergers.ca) — parent and caregiver support group meeting at
  Toronto City Hall, Committee Room 4, 100 Queen Street West; info@aspergers.ca.
- **Scarborough Residential Alternatives** — Bonnie Heath, 416-550-0177. Residential
  alternatives for people with developmental disabilities in Scarborough.
- **Hand Over Hand** (handoverhand.ca) — parents@handoverhand.ca; Toronto parent support.
- **LIGHTS — Community Living Toronto** (lights.to) — independent-living exploration program;
  647-725-1326, LIGHTS@cltoronto.ca. A **program of a carried org**, may warrant its own row.
- **Trying It On For Size (TIFS) — L'Arche Toronto** (larchetoronto.org/tifs) — year-long life
  skills training; 416-406-2869 ext 35, john@larchetoronto.org. Program of a carried org.
- **Safe & Secure Futures Networks — Extend-A-Family** — Toronto East (Kristen Carhart,
  ssfne@extendafamily.ca, 647-292-5175) and Toronto West (Nusrat Motala, ssfnw@extendafamily.ca,
  437-335-2180). Program of a carried org.
- **Community Living Toronto Home Management** — in-home consultation and support-worker
  training; 647-725-1268, gstergiotis@cltoronto.ca. Program of a carried org.
- **George Brown College — College Vocational Program** (georgebrown.ca/programs/college-vocational-program-a101)
  and **Humber College — CICE (Community Integration through Co-operative Education)** —
  post-secondary programs specifically for adults with developmental disabilities, both in
  Toronto. Named on the Surrey Place list under EDUCATIONAL OPPORTUNITIES.
- **SocialliiASD** (socialliiasd.ca) — social opportunities and job seeking for **autistic
  adults 18+**.
- **Mount Sinai Hospital — Special Care Dentistry** — hospital-based dental for people with
  complex needs/disabilities. Borderline: a hospital's own clinic, but it is the referral
  destination for patients the City's public-health dental programs cannot treat, so it bears
  on `public_health_dental`.
- **Family Navigation Project — Sunnybrook** — mental health navigation for youth 11–29 and
  their families.
- **Gerstein Crisis Centre** (gersteincentre.org) — 24/7 telephone crisis support, 416-929-5200.
- **CMHA Toronto Short-Stay Crisis Beds** — cmhato.org, 416-789-7957.
- **Reconnect Community Health Services** (reconnect.on.ca).
- **Toronto Community Crisis Service (TCCS)** — City of Toronto non-police mobile crisis, via 211.
- **Sawubona Africentric Circle of Support / "It Takes a Village" Black Parent Support Group** —
  Community Living Toronto; bpsgroup2020@gmail.com. Culturally-specific disability family support.
- **Everyday Families — Miles Nadal JCC** — everydayfamilies@mnjcc.org.
- **Parent Link — YouthLink**, 747 Warden Avenue, Toronto; 416-967-1773.
- **FASD Family Support Group — FASworld Canada**, meeting at the Hospital for Sick Children;
  Bryan Philcox 416-264-8000 / Michelle Todorow 416-995-3689. **The only FASD-specific Toronto
  entity found** — FASD is otherwise absent from the inventory.
- **DANI (Developing and Nurturing Independence)** — 501 Clark Ave West, Thornhill ON L4J 4E5;
  905-889-3264 ext 226. **Outside Toronto (York Region)** but explicitly serves the Toronto
  Jewish community — flagged per the brief's "serving it from outside it" rule; needs a
  catchment check before it can be claimed as a Toronto row.
- **Toronto Fee-For-Service DS Service Agencies map** — a Google MyMaps layer linked from the
  Surrey Place list, plotting Toronto fee-for-service developmental-services agencies by
  location. **JS-only, NEEDS BROWSER** — see hunt file. Potentially a whole additional
  enumeration of Toronto DS agencies.

---

## E. VERIFIED ABSENCE — the checklist cell I could dispose of

### `home_accessibility_repair` — no City of Toronto home repair / accessibility modification grant
- **Method:** loaded the City's own index page for housing supports
  (https://www.toronto.ca/community-people/employment-social-support/housing-support/ —
  LOADED-OK), which offers exactly three categories: Financial Support for Renters, Financial
  Support for Homeowners ("Support for low-income seniors and people with disabilities"), and
  Access Community Housing. I then loaded the homeowner page itself
  (https://www.toronto.ca/community-people/employment-social-support/housing-support/financial-support-for-homeowners/
  — LOADED-OK), which **enumerates its programs**: (1) Emergency Energy Fund, (2) Property Tax
  and Water Relief ("low income senior or a low-income person with a disability"), (3) Ontario
  Works Home Energy Conservation Costs (up to $50 one-time reimbursement for caulking, sealing,
  insulation, flow restrictors), (4) Ontario Works Home Safety (up to $25 smoke alarm / up to
  $50 CO detector).
- **Finding:** **none of the four is a home repair or accessibility-modification grant or loan.**
  There is no Toronto Renovates / Ontario Renovates offering on the City's homeowner-support
  page. The two programs that touch the physical home are $25–$50 reimbursements for detectors
  and weatherstripping. Property tax/water relief is already carried.
- **Confidence in the absence:** MEDIUM, not high. This is a source-side enumeration on the
  City's own dedicated page (better than a fetch-only 404), but I did NOT drive a browser and
  I did not check the Housing Secretariat / Affordable Housing Office pages, where a Toronto
  Renovates program has historically lived, nor whether it exists but is closed to intake.
  **Recommend one browser pass on toronto.ca Housing Secretariat before recording the absence.**
- **Note for the verifier:** the provincial vehicle families actually use for this in Toronto is
  the **March of Dimes Home & Vehicle Modification Program**, which is province-level and
  presumably already carried — so the practical answer to a caregiver may be "the City has none;
  use H&VMP," which is a routing answer rather than a Toronto row.

---

## F. SCOPE FILTER — candidates surfaced and REJECTED (this is a deliverable)

Roughly **75 out-of-scope entities** were surfaced by the snowball and rejected, plus ~25 that
are already carried or are provincial/federal programs. Breakdown:

**Private fee-for-service businesses (26)** — explicitly out per brief: wm+a (Williams Marijan &
Associates), Bartimaeus, Dorvict Home & Health Care, Danna Home Care, Nesta Home Care, Care.com,
Respite Now, VHA Home HealthCare private services, Beaver Transportation, The BTS Network,
Dignity Transportation, Pooran Law, Ability Private Client Group, LifeLabs autism program,
Exceptional Minds Adaptive Learning Services Inc., Purple Carrots Drama Studio, ABA Academy Inc.,
Jackson Therapeutic Recreation Inc., Dream Weavers OT Collective, Life in Full Recreation
Therapy, NextStep Support, Cuttingedge Translation Services Inc., Outstanding Ventures Therapy,
Spark Lifecare, Abode Respite Services Inc., Active8.
*(Most of these came from ConnectABILITY's "fee for service" directory — a directory that is
almost entirely private vendors. Worth knowing: that directory is NOT a source of rows.)*

**National / international bodies with no distinct Toronto service (20)** — Inclusion Canada,
Inclusion International, TASH, People First of Canada, LifeCourse Tools, Inclusion Press,
IMAGINE (dimagine.com), Abilities Canada, PLAN Institute, Siblings Canada, Ready Willing & Able,
MyJobMatch, Access 2 Entertainment card, UN CRPD, Empowering Ability Podcast, Reaction4Inclusion,
Social Role Valorization / Southern Ontario Training Group, Individualized Funding Coalition of
Ontario, My Direct Plan, Individualized Funding Library.

**Seniors-only, 65+ or effectively so (6)** — WoodGreen COSS (Crisis Outreach Service for
Seniors), Toronto Deaf Seniors' Centre (Bob Rumball, 59+), Better Living Health and Community
Services, Toronto Ride, iRide / Circle of Care, Bob Rumball Deaf Long Term Care (Barrie).

**Generic, no disability hook (17)** — Co-operative Housing Federation of Toronto, Canadian
Centre for Housing Rights, CLEO, Legal Aid Ontario (general), Distress Centres of Greater
Toronto, Crisis Text Line, BounceBack, Eventbrite, Toronto Public Library adult programs, TDSB
Adult Learning, TCDSB Adult Education, City of Toronto Central Intake, Housing Help Centre,
Canadian Red Cross community support, What's Up Walk-In Clinics, Talk It Out, Youth Employment
Services IES.

**Funders / foundations — explicitly excluded by the brief (3)** — Jennifer Ashleigh Foundation,
Canadian Tire Jumpstart, Variety – The Children's Charity of Ontario **in its funder capacity**
(Variety Village the facility is kept; the Foundation as a grant-maker is not).

**Outside Toronto (3)** — DANI (Thornhill / York Region — retained as a LEAD only because it
serves Toronto families), Spirit of Life (Markham, 905-474-9500), Durham Association for Family
Resources and Support.

**Already carried or provincial/federal (~25)** — 211 Central / 211 Toronto, DSO Toronto Region,
Surrey Place and its clinics, Community Living Toronto, Family Service Toronto, L'Arche Toronto,
Mary Centre, Corbrook, Kerry's Place, Griffin Community Support Network (Lumenus), AAIMS / East
Metro Youth Services (now Lumenus), ODSP + ODSP Employment Supports, Passport, SSAH, ACSD, DTC,
CPP-D, RDSP, ADP, Trillium Drug Program, Ontario Health atHome, Wheel-Trans, TTC Support Person
Assistance Card, Welcome Policy, City adapted recreation, Access to Housing, Housing
Stabilization Fund, CAMH Adult Neurodevelopmental Services.

**Notable single filter decisions worth recording:**
- *Access 2 Entertainment card* — strong disability hook (free admission for a support person)
  but it is a **national** card, not a Toronto entity. Rejected as local; may be worth a
  province/national-level row elsewhere.
- *Distress Centres of Greater Toronto / Crisis Text Line* — Toronto and current, but generic
  crisis lines with no disability-specific provision. Rejected.
- *Mount Sinai Special Care Dentistry* — kept as a LEAD, not rejected, because "special care
  dentistry" is an explicit disability provision even though it sits inside a hospital.
- *Variety Village* — kept despite being "all abilities" because the adaptive-sport programming
  and the income-tested membership subsidy are both published.

---

## G. HOSPITAL FAMILY-RESOURCE GUIDE — done by me directly after the sub-agent was lost

My hospitals sub-agent was killed by the host sleep and wrote nothing. I picked up the single
highest-value artefact it was sent for, which my school-boards sub-agent had independently
surfaced as a lead: **Holland Bloorview's "Autism Spectrum Disorder (ASD) Resources — Toronto,
Full List"**.

- **URL:** `https://hollandbloorview.ca/sites/default/files/2025-01/Toronto-ASD-Resource-Guide-Toronto-Full-List-Rev-2025.pdf`
  — **LOADED-OK** (curl 200, 206,070 bytes, 5 pages, text extracted with PyMuPDF).
- **Provenance of the artefact:** "This list was compiled by Holland Bloorview Social Workers in
  the Communication, Learning and Behaviour Program."
- **⚠ Date discrepancy worth recording:** the file path says `2025-01` and `Rev-2025`, but the
  document's own footer says **"Revised 2024."** Treat the content as 2024-vintage.

It produced **two genuine benefit rows** (below), plus corroboration of the Toronto Autism
Services Network that the school-board sweep found in the TDSB Special Education Plan.

### Easter Seals Ontario — Incontinence Supplies Grant  ★ best new benefit row of my sweep
- **What it is:** An annual grant toward the cost of incontinence supplies (e.g. diapers) for
  children with a chronic disability causing irreversible incontinence.
- **Who runs it:** "The Incontinence Supplies Grant Program is administered by **Easter Seals
  Ontario on behalf of the Ministry of Health**." → provincial program, charity-delivered.
- **Catchment:** Ontario residents; must "have a valid Ontario health card". Serves Toronto.
- **Disability hook (quoted):** eligibility requires a "**chronic disability (physical or
  developmental) that results in irreversible incontinence or retention problems, that is lasting
  longer than six months**". This is proper eligibility prose, not a title inference.
- **Ages (quoted):** "between the ages of 3 to 18 years", with exceptions for children under 3
  with specific medical conditions.
- **Cost / value:** **Level A $400/year (ages 3–5); Level B $900/year (ages 6–18); Level C
  $500/year for specific bowel-management procedures.** No income test mentioned.
- **How to apply:** application form with a section completed by a doctor or nurse practitioner;
  submit by email (recommended), mail or fax to Easter Seals Ontario.
- **URLs:** https://igprogram.easterseals.org/ig/ — LOADED-OK.
- **Contact:** igprogram@easterseals.org · 416-421-8778 ext. 314 (both from the program page;
  the same extension is printed in the Holland Bloorview guide, so two independent sources agree).
- **Currency evidence:** **application form dated 2026.**
- **Confidence:** HIGH — quoted eligibility, published dollar amounts at three levels, a dated
  form, and two independent sources naming the same phone extension.
- **Modality + provenance:** snowball — Holland Bloorview ASD resource guide, "Funding & Other
  Benefits" section → Easter Seals program site.
- **New?** NOT in inventory. Note my school-boards sub-agent independently found **Easter Seals
  Ontario** seated on BOTH boards' SEACs (TDSB Nov 2025, TCDSB Dec 2025) but could only classify
  it as an association — **this is the concrete benefit behind that name**, and it is a
  ministry-funded grant with fixed amounts, i.e. exactly the kind of row Antonio exists to carry.

### Holland Bloorview Family Support Fund
- **What it is:** A hospital-run fund giving Holland Bloorview client families direct money for
  equipment, respite, recreation and medication.
- **Who runs it:** Holland Bloorview Kids Rehabilitation Hospital — an organisation Antonio
  ALREADY CARRIES, but **this fund is not in the inventory**.
- **Catchment:** clients of Holland Bloorview (Toronto).
- **Disability hook (quoted):** eligibility is "**A child under the age of 19 who is receiving
  clinical care and/or therapy through an OHIP-covered service at Holland Bloorview.**"
  **⚠ Exclusion worth carrying:** children using only fee-for-service programs (aquatics, dental,
  camps) are **ineligible** — a trap for families who think being "at Holland Bloorview" qualifies.
- **Ages:** under 19.
- **Cost / value:** up to **$1,000 per fiscal year** across all categories, broken down as
  equipment up to $1,000/yr (or **$1,500 for a single item**), respite up to $750/yr, recreation
  up to $500/yr, medication up to $500/yr.
- **How to apply:** online REDCap form
  `https://redcap.hollandbloorview.ca/surveys/?s=37EECD38YXXFHLWR`; requires a letter of support
  from the clinical care team plus cost estimates/invoices.
- **Deadlines:** application window **1 April 2026 – 31 March 2027, or until funds are exhausted**;
  must be used within three months of approval; submit no more than six months before need.
- **URLs:** https://www.hollandbloorview.ca/our-services/family-workshops-resources/holland-bloorview-family-support-fund
  — LOADED-OK.
- **Contact:** 416-425-6220 ext. 6303 · fsfdoc@hollandbloorview.ca
- **Currency evidence:** the **2026-27 application cycle** is the live one.
- **Confidence:** HIGH — quoted eligibility, per-category caps, a dated funding cycle and an
  explicit exclusion rule.
- **Modality + provenance:** snowball — Holland Bloorview ASD resource guide "Funding & Other
  Benefits".
- **New?** The ORGANISATION is carried; **this fund is not.** This is the "program of a carried
  org" gap class. It is also the exception to the brief's hospital-foundation exclusion: the brief
  excludes foundations "with no family-facing disability fund" — this IS a family-facing
  disability fund with published caps.
- **Note:** the exhaustion clause ("or until funds exhaust") means this fund can be live-looking
  but closed. Worth a freshness trigger.

### Toronto Autism Services Network (torontoautismservices.ca)
- **What it is:** The named Toronto consortium that delivers the Ontario Autism Program's
  **Caregiver-Mediated Early Years** and **Entry to School** streams across Toronto.
- **Members (from the TDSB Special Education Plan Section Q, via my school-boards sub-agent):**
  "Surrey Place, Strides, Lumenus, Geneva Centre for Autism, SAAAC, and Kerry's Place, with
  Skill Building Classrooms across Toronto."
- **Why it matters:** five of the six members are already carried, but **the network itself is the
  routing entity** a Toronto family is actually told to approach for ETS/Early Years, and SAAAC
  (the sixth) is not carried at all.
- **URLs:** www.torontoautismservices.ca/entry-to-school-program and
  /early-years-services — named in the Holland Bloorview guide, **NOT loaded by me.**
- **Confidence:** MEDIUM-HIGH on existence (named in a statutory school-board plan AND a hospital
  social-work guide — two independent institutional sources); LOW on operational detail.
- **New?** NOT in inventory.

### Other entries in the guide — dispositions
- **Corroborated, already carried:** AccessOAP, OAP Core Clinical Services, SSAH, ACSD, DTC/RDSP,
  ODSP, DSO Toronto Region, TTC Support Person Assistance Card, Surrey Place Preschool Speech and
  Language Program, Geneva Centre, Kerry's Place, Lumenus, Strides, Toronto Children's Services
  child care fee subsidy.
- **Holland Bloorview's own fee-for-service programs — NOT in inventory, listed as leads:**
  Music and Arts (ext. 3317), Robotics LEGO program ages 6–14 (ext. 3704), **Snoezelen Room and
  Snoezelen Pool** (sensory room/pool), Swim Programs (ext. 3539), Transitions/Recreation/Life
  Skills for children over 7 (ext. 6208), Infant Development Program (416-782-1105), and
  **Transition to Adulthood "Transition Pop-Ups"** (transitionpop-up@hollandbloorview.ca).
  These are programs of a carried org and several are fee-for-service.
- **OAP early-years providers named:** AlphaBee/SAAAC (ties to SAAAC, a live candidate),
  **Monarch House** and **New Haven** — private clinics, FILTERED; **Autism in Mind** — not
  checked, borderline.
- **Access2 Card** — FILTERED as national (consistent with my earlier decision).
- **Special Needs Planning Group** (specialneedsplanning.ca) — private financial planners, FILTERED.
- **EarlyON Child and Family Centres** — the guide notes "Some centres offer specialized programs
  for children with developmental support needs." Generic EarlyON is out of scope, but the
  **specialized-stream** centres would be in scope. Not enumerated — left as an open thread; note
  Bob Rumball runs the only Deaf/HoH EarlyON in the GTA (Section B above).

---

## H. SUB-AGENT RESULTS (declared)

**Sub-agent 1 — school boards (TDSB + TCDSB transition guides + SEAC rosters). COMPLETED.**
- Asked for: named local disability agencies from both boards' transition-to-adulthood guides,
  special-education parent guides, SEAC member lists and community-resource pages.
- Returned: **17 candidates** — 7 high, 6 medium, 2 low, plus Help Ahead classified as
  high-as-routing/medium-as-row. **15 distinct entities filtered out** as out-of-scope.
  Reported **~44 tool calls**.
- Full output: `findings/06_sub_schoolboards.md` — **I read it back in full.**
- The brief's measured pattern **held and sharpened**: TCDSB's Parent Guide (Dec 2025) carries an
  explicit "Organizations to Assist Parents" list with phone numbers; TDSB's plan carries none —
  but TDSB publishes the richest artefact of the whole sweep as a **separate .docx**:
  `https://www.tdsb.on.ca/Portals/0/docs/SEAC_Contactlistnovember2025.docx` (Nov 2025), a roster
  of **13 Toronto disability associations** with websites, phones and named reps. Being a .docx is
  why keyword searches were missing it.
- Its top finds: **SAAAC Autism Centre** (two Scarborough addresses, named in the TDSB Special
  Education Plan as one of six OAP Entry to School delivery agents — the strongest new
  service-delivering find), **Ontario Federation for Cerebral Palsy** (26 Meteor Drive, Etobicoke;
  funds assistive devices and equipment — a benefit row, content dated to August 2026), and
  **Learning Disabilities Association Toronto District** (the only org seated on BOTH boards'
  SEACs; three separate offices = three intake paths).
- Also surfaced: **Strides Toronto**, **Help Ahead** (Toronto's centralised 0–18 child/youth
  mental-health access line, 1-866-585-6486, free), **FASworld Toronto** (the only FASD entity
  found anywhere in this sweep — and I independently hit the same org from ConnectABILITY),
  **Sawubona Africentric Circle of Support**, **Autism Ontario Toronto Chapter**, **CADDAC**,
  **VOICE for Deaf and Hard of Hearing Children**, **OPVIC**, **Ontario Disability Coalition**,
  **Inclusion Action in Ontario Education and Community**, **Toronto Preschool Speech and Language
  Services**, plus **DSAT** and **Epilepsy Toronto** — the last two of which **I found
  independently by a different route**, which is useful cross-validation of both modalities.
- Three data corrections it produced: **`tpsls.on.ca` is a dead domain**; one phone number
  (416-802-3118) is published under **two different organisation names** by the two boards; and
  Autism Ontario is listed as ...9968 by TDSB vs ...9969 by TCDSB.
- Reusable technique it established: **`assets.tcdsb.org` 403s to curl, WebFetch AND r.jina.ai
  alike — the Wayback Machine is the working route** (`archive.org/wayback/available?url=...`
  then fetch the `.../TIMESTAMPif_/URL` form). Worth adding to the onboarding runbook.

**Sub-agent 2 — hospital family-resource guides (Holland Bloorview, SickKids, Surrey Place, CAMH).
LOST to the host sleep; wrote no file and returned nothing.**
- I picked up its highest-value target myself (Section G above), which yielded the two best
  benefit rows of my sweep. **SickKids and CAMH family-resource guides remain unswept** — see the
  hunt file's open-threads list.
