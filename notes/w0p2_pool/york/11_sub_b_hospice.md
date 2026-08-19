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
- **Catchment (source's words):** ⚠ **NOT YET ESTABLISHED from the org's own words.** The pages
  read say "In our community…" without naming the geography. Test 3 OPEN.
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
- **Ages:** Age-open by service description — a named **child** bereavement stream; no upper or
  lower age bar published on the pages read. **Not seniors-only.**
- **Cost / value:** "**The services of Doane House Hospice are offered free of charge** and include
  all day programs at the Hospice and support in client's homes. **Registration is required for
  all programs and services.**"
- **How to apply:** Self-referral by phone/email — "Please call Doane House Hospice 905-967-0259
  if you need our support or email info@myhospice.ca"; "Call to register. 905 967 0259";
  named intake contact "**Susanne Urzendowsky, MSW, RSW - 905 967 0259**". An e-referral profile
  also exists at `caredove.com/doanehousehospice` (not yet loaded).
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
- **Currency evidence:** ⚠ **WEAKEST of the four.** Positive: a *currently scheduled* caregiver
  yoga timetable with a live registration line ("Yoga - Mondays from 10:00 – 11:00 am **Virtual by
  Zoom**… Yoga – Tuesday from 9:30 – 10:30 am. In Person") and a named current staff member
  (Susanne Urzendowsky, MSW, RSW). Negative: the events module renders "**No events have been
  scheduled. Check back soon.**", the sitemap still carries 2006–2009 volunteer-appreciation
  pages, and the footer still offers "Find us on Google Plus" (a service dead since 2019).
  An independent 211 Ontario record exists (`211ontario.ca/service/95177901/`) — **not yet read.**
- **Confidence:** **MEDIUM** — eligibility prose is quoted and strong, cost and contact are clean,
  but (a) catchment is not in the source's words and (b) the site is visibly stale, so "is this
  program running today" needs one more independent, dated source (211 record or Caredove).
- **Modality + provenance:** Domain probing failed on four `.ca`/`.com` guesses → one WebSearch
  ("Doane House Hospice Newmarket Ontario website services") returned the true `.org` domain and
  the Better Living merger claim → sitemap → child pages.
- **New?** **YES.**

### Hill House Hospice (Richmond Hill)
- **What it is:** York Region's first residential hospice — a free 24/7 hospice residence for
  people with a life-limiting illness. **Residence only:** on everything read so far it runs
  **no** visiting-hospice, caregiver-support or bereavement program for the community.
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
- **Ages:** **UNSTATED.** Not seniors-only (nothing restricts to 65+), but no positive under-65 or
  paediatric statement was found. Flag `NO-AGE-PROSE`.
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
- **Currency evidence:** "Charitable Business No. 869834648 RR0001"; sitemap carries
  `/board-opportunity-**2026**` and `/**2025**`; an active `/campaign-for-rebuilding` and
  `/our-future` capital campaign; an intake phone line named on the admission page.
- **Confidence:** **HIGH** that it exists, is free, and takes referrals; **LOW that it is a
  shippable row for our population** — no age prose, no community/bereavement/caregiver program
  found, and a residence-only end-of-life service barely touches a disabled-under-65 caregiver
  journey. See §2 for the disposition argument.
- **Modality + provenance:** Direct domain probe → sitemap → four child pages.
- **New?** YES (not in inventory) — but see §2.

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
