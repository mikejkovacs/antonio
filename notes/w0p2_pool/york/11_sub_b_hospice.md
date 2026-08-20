# FINDER 11 / SUB-AGENT B — A5: Hospice / palliative / bereavement with under-65 relevance, York Region
Status: IN PROGRESS (written early per brief; re-saved as work proceeds). Started 2026-08-19.

Assigned four: Hill House Hospice (Richmond Hill) · Evergreen Hospice (Markham) ·
Doane House Hospice (Newmarket) · Hospice Georgina. Plus a sweep for others.

Baseline check done first: `grep -ri` across `notes/w0p2_pool/york/` confirms all four appear
ONLY as grant-list names (`08_sub_a_grants.md` lines 170, 238) and as the critic's own gap note
(`09_critic.md` lines 250, 331-332). None is in `00_inventory_york.md`. **All are NEW.**

---

## §1 CANDIDATES

### Hospice Georgina
- **What it is:** A free community (visiting) hospice in Georgina that serves people of any age
  with a life-limiting illness *and* runs an age-open grief/bereavement service — including
  1-on-1 support for children and youth — plus a caregiver support group, open to residents of
  Georgina and Georgina Island whether or not they are hospice clients.
- **Who runs it:** Hospice Georgina (registered charity, community hospice) — **charity tier**.
- **Catchment (source's words):** "Hospice services, resources and programs are available to
  **residents of Georgina and Georgina Island**." (client-services). Grief page: "grief support
  and education for children, adults, and families **who live in Georgina**."
- **Disability hook (QUOTED eligibility prose):**
  - Client services: "**Hospice clients range in age from children to older adults and include
    their families and caregivers. There is no fee for services and you do not need an OHIP
    card. Hospice serves people with any life threatening/life limiting illness, and those
    experiencing grief and bereavement.**"
  - Grief 1-on-1: "Hospice Georgina offers compassionate one-on-one support for **individuals of
    all ages, including children and youth**, who are experiencing anticipatory grief, grieving a
    loss, or coping with a life-changing diagnosis. Our support is grounded in a holistic,
    strengths-based approach and is **inclusive, culturally sensitive, and welcoming to
    individuals living with disabilities**." ← explicit disability welcome, in eligibility prose.
  - Caregiver Support Group: "This group is designed for **caregivers supporting a loved one**."
  - Day Hospice: "tailored for **adults living with a life-limiting illness or chronic
    condition**" — note "chronic condition", wider than end-of-life.
  - Grief service is explicitly NOT client-gated: it is offered to "children, adults, and
    families who live in Georgina", with "Support in the home or **at school**".
- **Ages:** Age-open — "children to older adults"; "individuals of all ages, including children
  and youth". Children/youth group grief sessions being added ("Beginning in the new year,
  Hospice Georgina will also be offering group grief sessions specifically for children and
  youth"). **NOT seniors-only.**
- **Cost / value:** "There is no fee for services and you do not need an OHIP card." /
  "There is no cost to clients for our programs." / "All programs are generously funded by the
  United Way of Greater Toronto and are offered free of charge to Hospice Georgina clients and
  volunteers."
- **How to apply:** Self-referral — "Service Referral Form" button on both service pages, or
  phone. Prose: "If you feel you are in need of hospice services, please click the 'Service
  Referral Form' below, or contact us at (905) 722 - 9333." Also `/community-intake-form` and
  `/inquiry-form` in the sitemap. **No physician or Ontario Health atHome gatekeeper stated.**
- **URLs:**
  - `https://www.hospicegeorgina.com/` — **LOADED-OK** (200, Squarespace, server-rendered)
  - `https://www.hospicegeorgina.com/sitemap.xml` — **LOADED-OK** (23 URLs enumerated)
  - `https://www.hospicegeorgina.com/client-services` — **LOADED-OK** (full prose extracted)
  - `https://www.hospicegeorgina.com/grief-bereavement-services` — **LOADED-OK**
  - `https://www.hospicegeorgina.com/grief-education-program-registration` — in sitemap, not yet read
  - `https://www.hospicegeorgina.com/community-intake-form` — in sitemap, not yet read
- **Contact:** (905) 722-9333 — from `/grief-bereavement-services` ("contact us at (905) 722 -
  9333"). Address to be confirmed from `/contact-us`.
- **Currency evidence:** sitemap `<lastmod>2026-07-24</lastmod>` on `/grief-bereavement-services`
  and `2026-07-02` on the volunteering page; a Squarespace image asset dated `1763491344492`
  (Nov 2025); forward-looking copy "Beginning in the new year… children and youth" group grief.
  Named current funder: United Way of Greater Toronto.
- **Confidence:** **HIGH** — eligibility prose quoted verbatim from two live child pages, cost
  stated, catchment stated, contact on-page, dated sitemap. Only soft spot: address not yet
  pulled and no independent (non-self) source read yet → test 1 pending.
- **Modality + provenance:** Direct domain probe (`hospicegeorgina.com` → 200) → sitemap.xml
  enumeration → child-page fetch. No search engine used to find it.
- **New?** **YES.** Not in `00_inventory_york.md`; appears nowhere in the York pool.

### Cortellucci Hospice Vaughan (Hospice Vaughan)
- **What it is:** A Vaughan-based hospice running a 12-bed residence PLUS a free community-services
  arm with four named streams — palliative support, **caregiver support**, **child & youth
  support (18 and under)**, and **grief & bereavement** — all open to community members, with
  self-referral accepted for the community programs.
- **Who runs it:** Cortellucci Hospice Vaughan, non-profit charity Reg# 88880-0547-RR0001 —
  **charity tier**. Partner in the Western York Region Ontario Health Team.
- **Catchment (source's words):** "**For community, by community.**" / "Hospice Vaughan is part of
  the **interdisciplinary community Hospice Palliative Care Team in York Region**"
  (admissions-and-services). Site news page: "A better ending in sight for **Vaughan residents**".
  A tighter catchment sentence has not yet been located — flag as partially settled.
- **Disability hook (QUOTED eligibility prose):**
  - "We offer a full range of customized and group services to support **individuals affected by
    life-limiting illness, their caregivers and their families**. **All services are offered free
    of charge to the community**."
  - Child & Youth: "**Are you or is your loved one 18 years or younger living with a loved one
    with a life-limiting illness, or has experienced the loss of a loved one?** Cortellucci
    Hospice Vaughan is here to help." ← paediatric/youth stream, stated in eligibility prose.
  - Caregiver: "**Are you caring for someone with a life-limiting illness?**" → in-home volunteer
    visits, individual counselling and/or support groups, referrals to other caregiver services,
    complementary therapies, educational workshops.
  - Grief & bereavement: "**Are you grieving the loss of a loved one?**" → "individual counselling
    (**up to 8 sessions**) and/or support groups".
  - Non-client access is explicit: "Referrals to our support programs **can be made by the
    individual, a family member, or another health care provider**." and "A referral can be made
    **at the time of diagnosis or any time after**."
- **Ages:** Age-open; child & youth stream explicitly **18 years or younger**. Not seniors-only.
- **Cost / value:** "All services are offered free of charge to the community from our team of
  doctors, medical professionals, knowledgeable staff and specially-trained volunteers."
- **How to apply:** **Community services = self-referral** (individual / family member / provider),
  via the Inquiry Form or Community Intake and Resource Coordinators at (905) 850-6266 ext. 203 or
  ext. 221. Note the gate: "**A QUALIFYING ASSESSMENT IS REQUIRED FOR MOST SERVICES.**"
  **Residence = physician-facilitated** — "Referrals to our Residence program need to be
  facilitated by an attending physician", Palliative Care Common Referral Form faxed to
  1-289-256-2084.
- **URLs:**
  - `https://www.hospicevaughan.com/` — **LOADED-OK** (200)
  - `https://www.hospicevaughan.com/sitemap.xml` → `/sitemap-1.xml` — **LOADED-OK** (~100 URLs)
  - `https://www.hospicevaughan.com/community-services/` — **LOADED-OK**
  - `https://www.hospicevaughan.com/admissions-and-services/` — **LOADED-OK**
  - `https://www.hospicevaughan.com/our-offerings/` — **LOADED-OK** (the eligibility prose above)
  - `https://www.hospicevaughan.com/services-calendar/`, `/inquiry-information-form/`,
    `/residence/`, `/faq/` — in sitemap, not yet read
- **Contact:** Cortellucci Hospice Vaughan, **9383 Islington Avenue, Vaughan, Ontario L4H 3G7**
  (postal `L4H` = York ✔, not `M`); Phone 1-905-850-6266; Community Services Referral Fax
  1-905-850-7987; Residence Referral Fax 1-289-256-2084. From the site-wide footer on
  `/community-services/` and `/admissions-and-services/`. (Email is obfuscated to `[email
  protected]` in the rendered HTML — not captured.)
- **Currency evidence:** footer "© **2025** Copyright Cortellucci Hospice Vaughan"; quick-links to
  "**2025-2026 Annual Report**" and "**2024-2025 Financial Statements**"; nav items "**Hike
  2026**" and "**Gala 2026**"; news item "Hospice Vaughan **marks 1000th resident**".
- **Confidence:** **HIGH** on existence, services, ages, cost, contact and currency;
  **MEDIUM on catchment** — no sentence yet found that names the geography served by the
  community programs (Vaughan only? western York? all York?). Verifier should settle that.
- **Modality + provenance:** Domain probe of `hospicevaughan.com` (guessed while probing the four)
  → sitemap → three child pages. **Not one of the assigned four — a fifth body.**
- **New?** **YES.** Absent from `00_inventory_york.md` and from the whole York pool.

### Doane House Hospice (Newmarket)
- **What it is:** A free non-medical community hospice in Newmarket offering visiting volunteers,
  a day program, art therapy, a **caregiver support program** and a **bereavement program that
  includes a child bereavement stream** — bereavement support is offered to people coping with
  the illness **or loss** of a loved one, i.e. non-clients included.
- **Who runs it:** Doane House Hospice (non-profit; operating since 1989). Per an independent
  source, **merged January 2018 with Better Living Health and Community Services**, operator of
  the 10-bed Margaret Bahen Hospice for York Region — **to be confirmed on a primary page.**
  **Charity tier.**
- **Catchment (source's words):** ✅ **SETTLED via centralhealthline record 130502 — "Area Served:
  North Aurora, Newmarket, Bradford, East Gwillimbury, Mount Albert, Sharon, Zephyr, Queensville,
  Holland Landing, Holt".** Note this straddles the York boundary: **Bradford (Bradford West
  Gwillimbury) is Simcoe County, not York** — worth carrying, because it means a Bradford family
  is served by a Newmarket hospice. The org's own pages say only "In our community…".
- **Disability hook (QUOTED eligibility prose):**
  - "DHH is a dynamic non-profit organization dedicated to enhancing quality of life through the
    provision of non-medical support for **those affected by or caring for an individual with a
    life-threatening illness, as well as bereavement support**." ← caregivers named.
  - Bereavement Program: "This program provides individual and group support in a safe and
    nurturing environment for **family members or friends who are trying to cope with the illness
    or loss of a loved one**."
  - Caregiver Support: "**It is important that all Caregivers reach out for support.**" /
    "many individuals are providing care and support for a relative or friend yet the needs of the
    caregivers are often overlooked… **1:1 Caregiver Support offered.**" /
    "**Participation is by registration.**"
  - Oasis Program: "This program is **open to anyone coping with a life-threatening illness**."
  - Child bereavement: "Art Therapy programs at Doane House Hospice allow **bereaved children** to
    honour the most precious memories associated with their parent, grandparent, sibling, or
    friend. **Bereaved children need time to explore the concept of death and to find a safe,
    non-judgmental space to work through feelings of loss.**"
- **Ages:** Age-open, and **confirmed by an independent dated record**. centralhealthline 130502
  service description names, in Doane House's own service list: "**school programs in York Region
  District School Board (YRDSB)**" and "**art cafe; camp for children on PA days and one week in
  July**" — i.e. a **children's grief camp and a school-board programme**, neither of which appears
  anywhere on the org's own website. **Not seniors-only.**
- **Cost / value:** "**The services of Doane House Hospice are offered free of charge** and include
  all day programs at the Hospice and support in client's homes. **Registration is required for
  all programs and services.**"
- **How to apply:** **Self-referral, no gatekeeper** — centralhealthline 130502 states it flatly:
  "**Application: Call * no referral required**". Own site: "Please call Doane House Hospice
  905-967-0259 if you need our support or email info@myhospice.ca"; "Call to register.
  905 967 0259"; named intake contact "**Susanne Urzendowsky, MSW, RSW - 905 967 0259**".
  An e-referral profile also exists at `caredove.com/doanehousehospice` (not loaded).
  **Ontario Health atHome is NOT the gatekeeper for Doane House.**
- **URLs:**
  - `https://doanehospice.com/` — **403** (blocked; and **also 403 via `r.jina.ai`** — WAF, robots
    refused). This is a decoy/parked-or-protected `.com`; **the live site is `.org`.**
  - `https://www.doanehospice.org/` — **LOADED-OK** (200)
  - `https://www.doanehospice.org/sitemap.xml` — **LOADED-OK** (60+ URLs)
  - `https://www.doanehospice.org/Programs-and-Services` — **LOADED-OK**
  - `https://www.doanehospice.org/Caregiver-Support` — **LOADED-OK**
  - `https://www.doanehospice.org/child-breavement-program` — **LOADED-OK** (note the site's own
    typo "breavement" in the path)
  - `https://www.doanehospice.org/Contact-Us` — **LOADED-OK**
  - `doanehousehospice.ca` / `doanehousehospice.com` / `doanehouse.com` / `doanehouse.ca` —
    **DNS NXDOMAIN** (do not resolve)
- **Contact:** Doane House Hospice, **17100 Yonge Street, Newmarket, Ontario L3Y 8V3**
  (postal `L3Y` = York ✔); Tel (905) 967-0259; Fax (905) 967-0593; info@myhospice.ca —
  site-wide footer, read on `/Programs-and-Services` and `/Caregiver-Support`.
- **Currency evidence:** ✅ **SETTLED.** centralhealthline record 130502: "**This information was
  last completely updated on February 9, 2026**", with named current staff — "**Carol Edward -
  Vice President, Hospice Palliative Care**, 905-967-0259 ext 150, cedward@myhospice.ca" and
  "Chrissie Flynn - Administrative Assistant" — and published service hours **Mon–Fri 8:30 am –
  4:30 pm**. Also live on the org's own site: a current caregiver yoga timetable ("Yoga - Mondays
  from 10:00 – 11:00 am **Virtual by Zoom**… Yoga – Tuesday from 9:30 – 10:30 am. In Person") and a
  named counsellor (Susanne Urzendowsky, MSW, RSW). ⚠ The **website** is stale — the events module
  renders "No events have been scheduled. Check back soon.", the sitemap carries 2006–2009
  volunteer-appreciation pages, and the footer still offers "Find us on Google Plus" (dead since
  2019). **The organisation is current; its website is not.** The `cedward@myhospice.ca` staff
  address independently confirms the Better Living / `myhospice.ca` integration.
- **Confidence:** **HIGH** (upgraded from medium once centralhealthline 130502 supplied catchment,
  fee, referral rule and a Feb-2026 date). Residual: the org's own site is stale, so a row should
  be built off `myhospice.ca` + the healthline record, and `doanehospice.org` stored only as the
  legacy programme-description source.
- **Modality + provenance:** Domain probing failed on four `.ca`/`.com` guesses → one WebSearch
  ("Doane House Hospice Newmarket Ontario website services") returned the true `.org` domain and
  the Better Living merger claim → sitemap → child pages → **centralhealthline taxonomy drive**
  (cat 10020 → subcat 10166 Hospice Palliative Care - In-Home → record 130502) closed catchment,
  currency and the no-referral rule.
- **New?** **YES.**

### Hill House Hospice (Richmond Hill)
- **What it is:** York Region's first residential hospice — a free 24/7 hospice residence for
  **adults** in the final stage of a life-limiting illness. The org's own website shows residence
  services only, **but the independent centralhealthline record lists "grief and bereavement
  support to families and caregivers" among its services** — so it is not residence-only after all.
- **Who runs it:** Hill House Hospice, registered charity **869834648 RR0001** — **charity tier**,
  funded by donors, community partners and government.
- **Catchment (source's words):** "Established in 1998, **serving Ontarians** on their end-of-life
  journey." / "Hill House was the **first hospice residence in York Region**… serving as a model
  for exemplary residential care **in York Region and across Canada**." No postal-code or
  municipal catchment rule is published; referral runs through **Ontario Health atHome**.
- **Disability hook (QUOTED eligibility prose):** "**Prospective residents of Hill House must: Be
  diagnosed with a life-limiting illness. Have an understanding that resuscitation and other
  life-prolonging interventions will not be provided at Hill House.**" — plus "Living with a
  serious illness **or providing care for a loved one as they near end-of-life**, can be very
  difficult. At Hill House Hospice we are here for you."
  ⚠ **No age clause appears anywhere in the admission criteria.** Age-open **by silence**, not by
  stated prose. Do not upgrade this to "serves children" — the only child sentence found is about
  *visiting*: "Children are welcome at Hill house and must be accompanied by an adult" (FAQ).
- **Ages:** ⚠ **ADULTS ONLY — settled by the independent record, not by the org's own site.**
  centralhealthline 130790: "**Eligibility / Target Population: Adults in the final stage of a
  life-limiting illness with an approximate prognosis of 1 month or less to live * have an
  understanding that resuscitation and other life-prolonging interventions will not be
  provided.**" Note two facts the org's own admission page omits: **"Adults"**, and a **1-month**
  prognosis (Margaret Bahen publishes ~3 months). **Adults 18–65 are in scope; children are
  not.** Not seniors-only.
- **Additional services (independent record only, NOT on the org's own site):** "Companionship,
  **respite care**, and emotional support to people **and their family/caregivers** dealing with a
  life-threatening illness… music therapy, complementary therapy including light massage,
  aromatherapy, reiki and therapeutic touch… **grief and bereavement support to families and
  caregivers**." This is the sentence that keeps Hill House in scope on the caregiver limb.
  ⚠ It is **not corroborated on hillhousehospice.com** — a verifier should phone before shipping a
  bereavement-service claim.
- **Cost / value:** "**Hill House Hospice welcomes all residents free of charge. There is no cost
  to families for our hospice care.**" Named exceptions: "Medical transport to the hospice, which
  is paid directly to the transfer service upon pickup" and some specific personal-care items
  (the homepage truncates this list behind a "Show More" toggle — a browser-lane job to finish).
- **How to apply:** Broad referral source, then a formal Ontario Health atHome route —
  "Referrals are accepted from a variety of sources. If you are an attending physician, a
  hospital, any type of health care professional, any community hospice organization, a home for
  the aged, **a family member or even an individual with a life-limiting illness, you can initiate
  a referral**… The best way to start the referral process is to **call Hill House at
  905-737-9308 and speak with the intake nurse**… a health care professional will need to send a
  formal referral to **Ontario Health atHome (former Central LHIN or CCAC)** with a completed
  **Palliative Care Common Referral Form**, up-to-date palliative care consult notes, current
  medication list." Beds allocated by triage: "Admissions are based on the applicant's care needs
  and not the length of time since the referral was made."
- **URLs:**
  - `https://hillhousehospice.com/` — **LOADED-OK** (200; homepage has "Show More" accordions that
    truncate under plain fetch — partial JS-only content)
  - `https://hillhousehospice.com/sitemap.xml` → `sitemap.website.xml` — **LOADED-OK** (42 URLs)
  - `https://hillhousehospice.com/admission` — **LOADED-OK**
  - `https://hillhousehospice.com/faqs` — **LOADED-OK**
  - `https://hillhousehospice.com/contact` — **LOADED-OK**
  - `hillhousehospice.ca` — **DNS NXDOMAIN**
- **Contact:** Hill House Hospice, **36 Wright Street, Richmond Hill, ON L4C 4A1** (postal `L4C` =
  York ✔); Telephone **905-737-9308**; Fax 1-647-797-2316; **info@hillhousehospice.com** — from
  `/contact` and `/faqs`.
- **Currency evidence:** ✅ centralhealthline 130790 "**last completely updated on February 5,
  2026**", naming the current ED "**Michelle Hambly - Executive Director, 289-221-5466,
  executivedirector@hillhousehospice.com**" and hours "**Daily 24 Hours**". Independent third
  party (relayed by Finder 11): centralhealthline record 222502, York Simcoe Transfer Service,
  names Hill House as a current client. Own site: "Charitable Business No. 869834648 RR0001";
  sitemap carries `/board-opportunity-**2026**` and `/**2025**`; active `/campaign-for-rebuilding`
  and `/our-future` capital campaign.
- **Catchment (independent):** centralhealthline 130790 "**Area Served: Richmond Hill and York
  Region**" — narrower and more useful than the site's "serving Ontarians".
- **Confidence:** **MEDIUM-HIGH.** Existence, cost, referral route, contact and currency are all
  high. What is medium: the **bereavement/respite/caregiver services appear only in the
  centralhealthline record and nowhere on the org's own site**, and the "Adults" age bar likewise
  comes only from the record. Ship the residence facts with confidence; verify the community
  facts by phone.
- **Modality + provenance:** Direct domain probe → sitemap → four child pages; then
  centralhealthline taxonomy drive (cat 10020 → subcats 10166 and 11236) → record 130790, which
  supplied age, catchment, currency and the bereavement/respite services.
- **New?** **YES.**

### Evergreen Hospice (Markham / Stouffville / Thornhill) — `evgcares.org`
- **What it is:** A free community hospice, operating 35+ years, serving **people of all ages**
  living with a life-threatening illness, their **caregivers**, and the **bereaved** — with a
  large standing programme list (day program, counselling, in-home volunteer visiting, illness
  peer groups, a weekly drop-in caregiver group, "Powerful Tools for Caregivers", closed and
  drop-in bereavement groups, specialised loss-specific groups, connection clubs). **Explicitly
  open to non-clients** for the social/connection stream.
- **Who runs it:** Evergreen (formed April 2014 by the merger of *Evergreen Hospice of Markham
  Stouffville* and *Hospice Thornhill*), non-profit charity **12802 6143 RR0001** — **charity
  tier**. CEO Laura Lavallee.
- **Catchment (source's words):** "**Our Service Area — Markham | Stouffville | Thornhill**"
  (site-wide contact block on `/get-services` and `/contact-us`). Also: "Evergreen provides
  community based supportive services to individuals and their families **in Markham, Stouffville
  and Thornhill**, who are living with a life-threatening illness, caregiving, or coping with the
  death of a loved one."
- **Disability hook (QUOTED eligibility prose):**
  - "**We provide support to people of all ages living with a life-threatening illness.**"
  - "I am a caregiver — **We provide tools and supports to caregivers to help make the job a
    little bit easier.**"
  - Living Room Day Program: "welcomes **all Evergreen clients (those living with an illness,
    caregivers, and those who are grieving)**".
  - Women's Compassionate Care Group: "a peer support group dedicated to providing a safe space
    for **women navigating the challenges of chronic illness**" ← **chronic illness, not only
    terminal** — this is the widest in-population door of any of the five.
  - Drop-In Caregiver Group: "an **online weekly drop-in group** providing caregivers with
    opportunities for learning, sharing and support from other caregivers in the community."
  - Connection Clubs: "They are **open to clients, volunteers, staff, and community members –
    everyone!**" ← non-client access, in the org's own words.
  - Non-client / self-referral: "**Requests for our services are welcomed and may be made by the
    individual, the family, friends, clergy, physicians, other healthcare professionals, and
    community agencies.**"
  - Children served: the knitting circle works "on a pattern for our **care dolls, which are given
    to our younger clients**". ⚠ But **the bereavement groups are stated as adult**: "a 6-8 week
    bereavement support group **for adults** coping with the death of a loved one." No named
    children's grief group. See §2.
- **Ages:** "people of all ages" for illness support; **bereavement groups are adults-only as
  published**. Not seniors-only.
- **Cost / value:** "**All evergreen services are provided FREE OF CHARGE.**" (`/get-services`,
  emphasis in the original). Corroborated: "All our services are provided free of charge and
  supported by volunteers, generous donations and limited government funding."
- **How to apply:** Self-referral by phone/email — 416-499-2185 / info@evgcares.org; agency or
  physician referrals fax to 905-472-4128; printable and online referral forms on `/get-services`.
  **Waitlist warning, published:** "Due to the high demand and limited staff availability, there
  may be a waiting time until an opening becomes available."
- **URLs:**
  - `https://evergreenhospice.ca` — **connection timed out (no server on 443)** — dead, do not store
  - `https://evergreenhospice.com` — **200 but a PARKED-DOMAIN LANDER**, not the org — do not store
  - `https://www.evgcares.org/` — **LOADED-OK** ← the real site
  - `https://www.evgcares.org/pages-sitemap.xml` — **LOADED-OK** (23 URLs)
  - `https://www.evgcares.org/our-services` — **LOADED-OK**
  - `https://www.evgcares.org/get-services` — **LOADED-OK** (cost + catchment + referral route)
  - `https://www.evgcares.org/about-us` — **LOADED-OK**
  - `https://www.evgcares.org/contact-us` — **LOADED-OK**
  - `https://www.evgcares.org/services-and-programs` — **LOADED-OK** (all programme prose; note it
    is a Wix tabbed component — plain fetch DID return every tab's text)
  - `https://www.evgcares.org/residence` — **LOADED-OK**
  - `https://www.evgcares.org/services-9` — **LOADED-OK but it is an UNEDITED WIX TEMPLATE STUB**
    ("This is your Services Page… Double click on the text box to start editing") — an orphan; do
    not store this URL. Flagged because a naive crawler would treat it as a service page.
  - `https://www.markhamhospice.com/` — **LOADED-OK** (second site, "Evergreen Residential
    Hospice" capital campaign; `sitemap.xml` lists only `/home`)
- **Contact:** **5762 Highway 7 East, Suite 201, Markham, ON L3P 1A8** (postal `L3P` = York ✔);
  **416-499-2185**; info@evgcares.org; referral fax 905-472-4128. From `/contact-us` and
  `/get-services`.
- **Currency evidence:** blog sitemap `<lastmod>` **2025-06-25** and **2025-06-05**, plus a
  **2025-01-27** post "Evergreen Hospice: Marking a New Era in Palliative Care with Residential
  Hospice Beds"; audited financial statements listed through **2023-2024**; Ministry of Health
  allocation of **three hospice residence beds at ~$150,000/bed/year** with a build starting
  "In 2025"; a live RFP for the build. Independent: a *Markham Review* article, a CanadaHelps
  charity profile, a CHPCA listing and a Canadian Cancer Society Community Service Locator entry
  (found via search; **not yet opened**).
- **Confidence:** **HIGH.** Eligibility, cost, catchment, contact and currency all quoted from
  live primary pages; two independent registries name it.
- **Modality + provenance:** The assigned domain guesses both failed (one dead, one parked); one
  WebSearch ("Evergreen Hospice Markham Ontario community hospice services") surfaced the true
  domain `evgcares.org` plus the `markhamhospice.com` campaign site → sitemap → six child pages.
- **New?** **YES.**
- **Bonus fact worth carrying (from `markhamhospice.com` FAQ, dated 2025):** "**there are no
  hospice residences currently operating in Markham, Stouffville or Thornhill. Those seeking
  hospice residence care from our community are transferred to hospices in nearby communities,
  such as Richmond Hill, Newmarket, Vaughan, Scarborough and Port Perry.**" That sentence, from a
  hospice's own site, is an independent enumeration of the York residential-hospice set
  (Richmond Hill = Hill House · Newmarket = Margaret Bahen · Vaughan = Cortellucci) and is useful
  as a **verified-absence source for "residential hospice in Markham"**.

### Hope House Community Hospice (Aurora) — ⭐ HIGHEST-VALUE FIND ON THIS AXIS
- **What it is:** A free community hospice in Aurora whose **caregiver support program names
  DISABILITY in its own eligibility prose and is open to caregivers of all ages regardless of
  whether the person they care for is a hospice client**, plus a fully-staffed children's and
  youth grief service (HUUG — Help Us Understand Grief) run by a Certified Child Life Specialist,
  with a kids' camp, 1:1 counselling, school advocacy and **young-caregiver support**.
  Formerly (and still referenced by partners as) **Hospice King-Aurora-Richmond Hill**.
- **Who runs it:** Hope House Community Hospice — **charity tier**. Named by Margaret Bahen
  Hospice / Better Living as one of the community hospices in the York Region partnership.
- **Catchment (source's words):** "**Service Area — King Township, south Aurora & Richmond Hill.
  Individuals from other areas of York Region are welcome to attend if programs are not available
  at their local hospice.**" (`/how-we-help`). That second sentence is important: it is an
  explicit, published **overflow rule covering all of York Region.**
- **Disability hook (QUOTED eligibility prose) — the strongest on this axis:**
  - Caregiver program, "Who It's For": "**This program is for anyone providing unpaid care and
    support to a friend or family member who is living with illness or disability, is aging, or
    is approaching the end of life. Caregivers of all ages and backgrounds are welcome.**"
  - And in the intro: "Whether you are caring for a parent, partner, or friend living with
    **illness, disability**, or nearing end of life, you do not need to navigate this journey
    alone."
  - Non-client access is an FAQ heading in its own right: "**Can I join even if my loved one is
    not receiving hospice care?**"
  - HUUG: "Our HUUG Program (Help Us Understand Grief) supports **children, youth (under 18
    years), and families** who are: Experiencing a serious illness · Anticipating a death ·
    Grieving a death."
  - HUUG additional supports include "**School advocacy and support**", "Illness disclosure
    guidance" and "**Young caregiver support**" ← a young-carer service, in a hospice, in York.
  - Adult grief: "Our grief and bereavement programs are for **adults aged 18 and older** who are
    coping with the death of someone significant—**at any point in their grief journey**."
  - Access: "Accessing Hope House programs is simple, confidential, and **open to anyone in our
    community. A referral may be made by anyone, including the individual seeking support, a
    family member, or a healthcare professional.**"
- **Ages:** Fully age-open and age-segmented. Children's camp **7–12**; HUUG **under 18**; adult
  grief **18+**; caregiver programs "**caregivers of all ages**"; a parent-loss drop-in group for
  "**clients under the age of 50**"; a group for "**parents with children under 18 years who are
  experiencing the death of a spouse or partner**". **Emphatically not seniors-only.**
- **Cost / value:** "All of our hospice programs are **provided free of charge**" (`/how-we-help`).
  Caregiver FAQ: "**No. All Hope House caregiver programs, counselling services, and support
  groups are offered at no cost.** We rely on community donations to sustain these services."
  Bereavement FAQ: "**All Hope House grief and bereavement programs are offered at no cost.**"
- **How to apply:** **Self-referral.** "To become a Hope House client, to register to a specific
  program or for more information. Please fill out this form, Call us or Email us. CALL:
  905-727-6815 x223 · EMAIL: programs@hopehousehospice.com". Optional confidential Online Referral
  Form. HUUG route: "Following referral and intake, our HUUG Counsellor connects with the parent
  or caregiver(s)… An **in-person assessment** is then scheduled." **No Ontario Health atHome
  gatekeeper for community programs.**
- **URLs:**
  - `https://www.hopehousehospice.com/` — **LOADED-OK** (200; Wix, but plain fetch returned full
    body text including accordion/FAQ content)
  - `https://www.hopehousehospice.com/pages-sitemap.xml` — **LOADED-OK** (23 URLs)
  - `https://www.hopehousehospice.com/how-we-help` — **LOADED-OK** (catchment + cost + access)
  - `https://www.hopehousehospice.com/caregiver-support` — **LOADED-OK** (the disability quote)
  - `https://www.hopehousehospice.com/children-and-youth-grief-support` — **LOADED-OK** (HUUG)
  - `https://www.hopehousehospice.com/grief-and-bereavement-support` — **LOADED-OK**
  - `https://www.hopehousehospice.com/contact-us` — **LOADED-OK**
  - `https://www.hopehousehospice.com/hospice-support`, `/wellness-programs`, `/navigating-cancer`,
    `/calendar`, `/resouces` (sic), `/accreditation` — in sitemap, **not yet read**
  - `hopehousehospice.ca` — **DNS NXDOMAIN**; `hopehouse.ca` — 200 but an unrelated site (empty
    `<title>`), **not this org** — do not store
- **Contact:** **HOPE HOUSE COMMUNITY HOSPICE, 15105 Yonge Street, Unit 105, Aurora, ON L4G 1M3**
  (postal `L4G` = York ✔); Tel **905-727-6815** (programs x223); Fax 905-727-1134;
  info@hopehousehospice.com / programs@hopehousehospice.com; **Hours Mon–Fri 9:00 am – 4:00 pm**.
  From `/contact-us`. Onsite venue described as the "**Wellness, Grief & Caregiving Hub on Yonge
  Street in Aurora**".
- **Currency evidence:** dated live programming on the page — "**HARVESTING HOPE: AN AUTUMN RETREAT
  FOR WOMEN IN GRIEF… Saturday Oct 3, 2026 @ 10am-4pm**"; events "**Thu Oct 1, 2026**",
  "Sat June 27, 2026", "Sat May 3, 2026"; "HUUG Kids' Camp… **Returns Summer 2027**"; named
  current staff (Julia Zinn MSc BA CCLS CT — HUUG Counsellor; Lilly Singh MSW RSW — bereavement
  counsellor; Amanda, Maria, Nicki). An `/accreditation` page exists.
- **Confidence:** **HIGH.** All six tests met except test 1 in the strictest sense —
  independent corroboration is present (Margaret Bahen / Better Living names "Hope House" in its
  partner logo set and names "Hospice King-Aurora-Richmond Hill" in its own prose), and
  211central/centralhealthline records should be pulled by the verifier to close it formally.
- **Modality + provenance:** Found by extracting the **partner-logo image filenames** out of the
  raw HTML of `myhospice.ca/community-hospice/` — the visible link list was JS-only and returned
  nothing, but `img src=".../supporters/hope-house.png"` gave the name. Then domain probe →
  sitemap → five child pages. **This body was invisible to every earlier York modality.**
- **New?** **YES.** Not in the inventory, not in the York pool, and not one of the four assigned.

### Margaret Bahen Hospice for York Region (Newmarket)
- **What it is:** A 10-bed residential hospice in Newmarket, free to the resident, for **adults 18
  and older** with any life-limiting illness in the last ~3 months of life — with a **published,
  explicit York Region residency rule that also qualifies on the FAMILY member's residence**.
  Operator of the Central-LHIN-designated lead role for community visiting hospice in York.
- **Who runs it:** **Better Living Health and Community Services** (a division: "MBH is a division
  of the **Better Living Charitable Foundation**"), Charitable Registration **896696804 RR0001** —
  **charity tier**, provincially funded per bed. Built with money raised by the Southlake Regional
  Health Centre Foundation.
- **Catchment (source's words):** Admission criterion, verbatim: "**Resident of York Region and/or
  family member is a resident of York Region**". Also "The hospice is located in Newmarket and we
  will be welcoming residents that live **within the York region**."
- **Disability hook (QUOTED eligibility prose):** Full admission criteria as published:
  "**18 years of age or older with any life limiting illness who has elected a residential hospice
  as their desired care setting · In the final stages of a life threatening, progressive or
  terminal illness, with a prognosis of approximately 3 months or less · In a state of progressive
  functional decline · Unable to manage and remain at home (either lives alone without informal
  support or individual has informal support but care needs exceed the ability of the support
  team) · Valid Ontario Health Card or coverage under the Interim Federal Health Plan or Treaty
  status (First Nations people) · Resident of York Region and/or family member is a resident of
  York Region · Receiving services from CCAC · Has a Power of Attorney for Personal Care or
  designated Substitute Decision Maker · Referral from a health care professional.**"
  Plus the escape hatch: "**Exceptions to these criteria will be assessed on a case by case basis
  and in collaboration with other services according to need and bed availability.**"
  Caregiver/family hook: "In addition to palliative care services, we offer a range of
  housekeeping, recreational and support services to our residents **as well as their caregivers
  and family members**."
  Parent-org hook (Better Living, `/who-we-are/`): "We provide essential services that assist
  seniors and **disabled adults** wishing to live independently at home and allow **respite for
  people in a care giving role**."
- **Ages:** **18+ only.** Adults 18–65 are in scope; **children are excluded** by the first
  criterion. Not seniors-only.
- **Cost / value:** "Our hospice offers 10 private suites where residents, and their families, can
  stay in the final stage of their life, **at no cost to the resident**." Funding split published:
  the province covers nursing and personal care; MBH must raise "**approximately $850,000 in
  charitable donations on an annual basis**" for everything else.
- **How to apply:** **Gatekept** — "Referral from a health care professional" is an admission
  criterion, and "Receiving services from CCAC" (now **Ontario Health atHome**) is another.
  Contact 905-967-1500 / info@myhospice.ca.
- **URLs:**
  - `https://www.myhospice.ca/` — **LOADED-OK** ← the CURRENT shared site for Margaret Bahen
  - `https://www.myhospice.ca/sitemap.xml` + `/page-sitemap.xml` — **LOADED-OK**
  - `https://www.myhospice.ca/margaret-bahen-hospice/admissions/` — **LOADED-OK** (criteria above)
  - `https://www.myhospice.ca/who-we-are/` — **LOADED-OK**
  - `https://www.myhospice.ca/fast-facts/` — **LOADED-OK**
  - `https://www.myhospice.ca/community-hospice/` — **LOADED-OK** but the partner links are
    **JS-only** (a `gs-logo-slider` Swiper); the anchor list in raw HTML is empty — I recovered the
    partners from `img src` filenames instead
  - `https://www.myhospice.ca/margaret-bahen-hospice/services/`, `/philosophy/`, `/news/`,
    `/events/`, `/tools-to-help-you/`, `/application-form/` — in sitemap, **not yet read**
  - `margaretbahenhospice.ca` / `.com` — **DNS NXDOMAIN**
  - `betterlivinghealth.ca` — **200 but redirects to `/password`: the whole site is gated**
    (Shopify-style password wall). Do not store as a source; use `mybetterliving.ca` (200) instead.
- **Contact:** **653 Queen Street, Newmarket, ON L3Y 2J1** (postal `L3Y` = York ✔);
  **905-967-1500**; info@myhospice.ca. Address from `/fast-facts/`; phone from the 211/
  centralhealthline records surfaced by search (**to be confirmed on a primary page**).
- **Currency evidence:** `myhospice.ca/sitemap.xml` was "**dynamically generated on August 19,
  2026 at 4:56 pm**" — i.e. today; `page-sitemap.xml` lastmod **2026-08-04**; uploads dated
  **2026/03** (Hike for Hospice 2026), **2026/07** and **2026/08** (Tee Off For Hospice banner);
  an **HPCO accreditation seal uploaded 2025/01**. Independent, dated third-party corroboration
  relayed by Finder 11: centralhealthline record 222502 (York Simcoe Transfer Service) names
  "Margaret Bahen, Matthews House, Hill House and Vaughan Hospice" as current clients.
- **Confidence:** **HIGH** on everything except the phone number's primary-source page.
- **Modality + provenance:** Reached from the Doane House contact email domain (`info@myhospice.ca`
  on `doanehospice.org`) + one WebSearch. **`myhospice.ca` is the live current site; the
  Doane-House-branded `doanehospice.org` is a stale legacy site.**
- **New?** **YES.**
- ⚠ **RELATIONSHIP FINDING (answers Finder 11's question):** Doane House Hospice and Margaret
  Bahen Hospice are **NOT one organisation with two arms and NOT unrelated**. Better Living Health
  and Community Services was "**selected as the lead organization for community hospice and also
  as the operator of the new Margaret Bahen Hospice for York Region**" under a spring-2015 Central
  LHIN Expression of Interest. Doane House is one of the community hospices in that partnership,
  and it shares the `myhospice.ca` email domain (`info@myhospice.ca`) — consistent with the
  independently-reported **January 2018 merger of Doane House into Better Living**. Margaret Bahen
  names its partner community hospices as "**Hospice Vaughan, Hospice Georgina, Hospice
  King-Aurora-Richmond Hill and Doane House Hospice**" (`/who-we-are/`), and its partner-logo strip
  on `/community-hospice/` shows **Better Living · Doane House Hospice · Evergreen · Hope House ·
  Hospice Georgina · Hospice Vaughan · LHIN** — i.e. **five community hospice partners**, matching
  the page's own claim "We partner with 5 community hospice organizations to deliver palliative
  care and support group services throughout the York region."
  **Hill House Hospice is NOT in that partnership list** — it is an independent residential hospice.

### Bereaved Families of Ontario — York Region (BFOYR), Newmarket
- **What it is:** A free, York-Region-wide bereavement peer-support charity — 1:1 peer support,
  open and loss-specific groups (child loss, spousal/partner loss, parental loss), community-based
  groups across York, workplace/college "Hope & Healing" workshops, and a **youth / young-adult
  (17–24) grief workshop stream**. Not a hospice; entirely non-client, self-referred.
- **Who runs it:** Bereaved Families of Ontario – York Region, charity **#865703318 RR0001** —
  **charity tier**.
- **Catchment (source's words):** centralhealthline record 130168 field **"Area Served: York
  Region"**. On its own site: "Seniors (55+) Grief Healing Support Groups are offered at various
  locations **throughout York Region**".
- **Disability hook (QUOTED eligibility prose):** centralhealthline **"Eligibility / Target
  Population: Individuals/families who are experiencing the death of a loved one"** — no
  diagnosis, no client status, no age bar. Own site: "**We are here to help you navigate your
  personal journey of loss after the death of a loved one**" and "**WE ARE A FULLY INCLUSIVE
  COMMUNITY**". In-scope on the **family-caregiver / bereaved-family** limb, not the disability
  limb — the row's value is that a York family that has just lost a disabled family member (or a
  disabled adult who has lost a parent) has a free, named, local place to go.
- **Ages:** Segmented and published — **individual peer support and peer support groups 18+**;
  **"Our 2024 Support Programs For Youth/Young Adults (Aged 17-24)"**; community groups for
  **Seniors (55+)**. ⚠ **No under-17 / children's stream** — for a bereaved child in York the
  route is Hope House's HUUG or Hospice Georgina, not BFOYR.
- **Cost / value:** centralhealthline **"Fees: None"**; service description "providing
  compassionate, community-driven bereavement peer support **at no cost**".
- **How to apply:** Self-referral with a phone intake — centralhealthline "**Application: Call for
  information * intake required (completed by phone)**". Own site: "**Prior to joining any of our
  grief healing support groups, please call our office to complete a short intake. All
  participants are initially supported via individual peer support session(s)**." Online
  `/intakeform` and `/groupsignup` pages exist.
- **URLs:**
  - `https://www.centralhealthline.ca/displayService.aspx?id=130168` — **LOADED-OK** (the record)
  - `https://www.bfoyr.com/` — **LOADED-OK** (200; Wix)
  - `https://www.bfoyr.com/pages-sitemap.xml` — **LOADED-OK** (27 URLs)
  - `https://www.bfoyr.com/supportprograms` — **LOADED-OK**
  - `https://www.bfoyr.com/contact-5` — **LOADED-OK**
  - `/intakeform`, `/groupsignup`, `/communityoutreach`, `/1-1-sessions` — in sitemap, not read
- **Contact:** **17075 Leslie Street, Unit #9, Newmarket, ON L3Y 8E1** (postal `L3Y` = York ✔);
  Tel **905-898-6265**; programs@bfoyr.com (site) / info@bfoyr.com (centralhealthline);
  **Mon–Fri 9:30 am – 4:00 pm**, weekends closed. Wheelchair accessible (per centralhealthline).
  Crisis line it points people to: **1-855-310-COPE (2673)** — which is **YSSN's 310-COPE**, a body
  Antonio already carries (`loc_yssn_crisis`). Useful cross-link.
- **Currency evidence:** centralhealthline "**This information was last completely updated on
  June 1, 2026**" — that is an independent, dated third-party verification. (Its own site is
  staler: footer "© 2022", programme heading "Our **2024** Support Programs", a `/2025-agm-
  registration` page. Cite the 211/healthline date, not the site.)
- **Confidence:** **HIGH** for existence, catchment, cost, contact and currency (independent dated
  record); **MEDIUM** on the exact current programme list, because the org's own page is two years
  behind the healthline record.
- **Modality + provenance:** `centralhealthline.ca` **taxonomy drive** —
  `listCategories.aspx?id=10020&region=YorkRegion` (Palliative and End-of-Life Care) →
  `listServices.aspx?id=10162&region=YorkRegion` (Bereavement Support) → record 130168 → own site.
- **New?** **YES.**

---

## §2 OUT-OF-SCOPE / EXCLUDED
_(in progress)_

- **`evergreenhospice.com` / `evergreenhospice.ca`** — NOT the organisation. `.ca` times out
  (no server); `.com` returns 200 but the entire document is
  `<html><head><script>window.onload=function(){window.location.href="/lander"}</script></head></html>`
  with a one-URL sitemap (`/lander`) = a domain-parking page. **Excluding quote is the absence of
  any content.** Recorded so a later sweep does not store either URL for Evergreen.
- **`https://www.evgcares.org/services-9`** — an unedited Wix template stub, excluded by its own
  text: "This is your Services Page. It's a great opportunity to provide information about the
  services you provide. **Double click on the text box to start editing your content**."
- **`doanehospice.com`** — 403 to both curl and r.jina.ai; not the org's live site (that is
  `doanehospice.org`). Excluded as a source URL.

## §3 HUNT RECORD
_(in progress — see the running log at the end of this file)_

### Domain probes (curl, browser UA, follow-redirects)
| domain | result |
|---|---|
| hillhousehospice.com | 200 LOADED-OK |
| hillhousehospice.ca | DNS NXDOMAIN |
| evergreenhospice.ca | connection timed out (25s) |
| evergreenhospice.com | 200 but **parked lander** |
| doanehousehospice.ca | DNS NXDOMAIN |
| doanehousehospice.com | DNS NXDOMAIN |
| doanehouse.com | DNS NXDOMAIN |
| doanehouse.ca | DNS NXDOMAIN |
| doanehospice.com | **403** (also 403 through r.jina.ai) |
| doanehospice.org | 200 LOADED-OK ← the real Doane House site |
| hospicegeorgina.com | 200 LOADED-OK |
| hospicegeorgina.ca | DNS NXDOMAIN |
| hospicevaughan.com | 200 LOADED-OK ← **fifth body, unassigned** |
| margaretbahenhospice.ca / .com | DNS NXDOMAIN |
| betterlivinghealth.ca | 200 but redirects to `/password` (site gated) |

### WebSearch calls used so far: 1 of 30
1. "Doane House Hospice Newmarket Ontario website services" → gave the true `.org` domain, the
   17100 Yonge St address, the free-of-charge statement, and the Jan-2018 Better Living merger
   claim (+ pointers to 211ontario, CHPCA, Caredove, virtualhospice.ca).
