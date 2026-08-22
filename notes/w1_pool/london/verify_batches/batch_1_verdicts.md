# London — batch 1 verdicts (44 rows)

Verifier pass, 2026-08-22. Method: all 74 typed URLs in the batch fetched in one bulk pass with a
complete Chrome header set, bodies stripped to text (and PDFs extracted) and grepped locally;
targeted browser/registry work only where the bulk pass left a question. Every catchment is
answered **twice** — once for a City of London family, once for a Middlesex township family —
per `w1_structural_addenda.md` § LONDON.

Fetch-pass artefacts worth recording up front:
- `www.tvcc.on.ca`, `nlslm.com`, `oneida.on.ca`, `munsee.ca`, `braininjurylondon.on.ca`,
  `londonblizzard.com` and the Strathroy-Caradoc media CDN **return a 200 with a ZERO-byte body**
  to a curl that advertises `br`. They are all live. An `--compressed` probe would have recorded
  six live agencies as dead.
- `nlslm.com/sitemap_index.xml` is a **120,565-byte 404**; `tvcc.on.ca/tyketalk/service-provider-agencies`
  is a **28,031-byte 404**; `tvcc.on.ca/resource/abs-locations` is a **25,288-byte 403**. Body size
  is not status, in both directions.

---

### L001 Play Your Way Fund
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of London, a municipal corporation; programme published on `london.ca` and
     governed by a numbered council policy on the same domain. Governmental first-party. PASS.
  2. *URLs, parent and child* — parent `london.ca/living-london/recreation/play-your-way-fund`
     200/38,848 b (Chrome UA; `london.ca` 403s a default agent — UA gating, confirmed). Child
     `london.ca/council-policies/financial-assistance-program-activity-fees` 200/37,560 b, title
     "Financial Assistance for Program Activity Fees". Both live, checked separately. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — policy **s.4.11** verbatim: "Applicants currently receiving Ontario Works
     (OW) or Ontario Disability Support Program (ODSP) benefits are automatically eligible for
     financial assistance." Applicability clause verbatim: "…registration fees, identified program
     materials, supplies and equipment costs, **assistive devices and related supports**." Public
     page's proof-of-income list (item d) names "OW, **ODSP/ACSB**…". All three confirmed. PASS.
  5. *Contact* — "Recreation Customer Service · Monday to Friday, 8:30 a.m. to 6 p.m. Closed on
     holidays (which includes stat and non-stat holidays) · recreation@london.ca · 519-661-5575",
     read off the page's own Contact information block, label included. PASS.
  6. *Currency* — programme page "Last modified: Tuesday, June 02, 2026"; policy "Last modified:
     Tuesday, April 09, 2024" **plus a "Last Review Date: July 25, 2023"** the finder did not
     record. PASS.
- **What moved:** the row is accurate as far as it goes, and it does not go far enough. Four
  completions, all first-party and all operational:
  - **It does not auto-renew, and the timing matters.** Page: "you must re-apply to renew your
    Play Your Way Fund subsidy annually, as it does not automatically renew. We encourage you to
    re-apply one week prior to recreation registration to ensure your funds will be available to
    use during the registration period." A family that assumes renewal loses the registration
    window, which is the whole point of the fund.
  - **Reassessment cadence is not annual for everyone.** Page: eligibility "will be assessed
    annually for those with regular income that does not vary or those receiving government
    benefits such as OW, ODSP, CPP, GAINS, OAS, OSAP"; "Customers with irregular income will be
    assessed at a **minimum of 6-month intervals, or more often as required**."
  - **What the $300 buys is enumerated and the row omits it**: "recreation, aquatics, golf, day
    camp, Storybook Gardens and seniors recreation programs."
  - **The cap is a policy clause, not a web-page line** — policy s.4.2: "Financial assistance is
    limited to a maximum value of $300 per individual per 12 month period (from date of
    approval)", and s.4.1 makes the income question a **self-declaration**. The row's "$300 per
    person per 12 months from the date of approval" is right; its source is s.4.2.
  - Minor: the six recreation customer service desks and their differing hours are on the page
    (East Lions is 10 a.m.–6 p.m., the other five are 8:30 a.m.–4:30 p.m.) — worth carrying if
    the row lists an in-person route.
- **Catchment, per municipality:** **City of London ONLY — true for a City family, FALSE for all
  eight Middlesex municipalities.** Confirmed twice on the page: "you must be 18 years of age or
  older, a City of London residents…" and a mandatory documentary step "3. Proof of residency in
  **London**" (rent receipt, lease/mortgage, property tax bill, current utility bill, current
  Child Tax Benefit statement, or valid Ontario driver's licence). A Middlesex Centre, Thames
  Centre, Strathroy-Caradoc, Adelaide Metcalfe, Lucan Biddulph, North Middlesex, Southwest
  Middlesex or Newbury family cannot use this and must not be pointed at it. The programme also
  only covers **City of London** recreation programmes, so the exclusion is on both ends.
- **Dated facts:** page last modified 2026-06-02; policy last modified 2024-04-09 with last review
  2023-07-25. Income bands are Statistics Canada's **2024** After-Tax LICOs and are stated as
  current on a page modified June 2026 — phrase as "the bands currently in force are built on the
  2024 After-Tax LICOs", not "the 2024 bands", so the sentence survives the next table swap. No
  future-dated fact on this row.

### L013 Autism Spectrum Disorder (ASD) Registry
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — London Police Service, a municipal police service; page on `www.londonpolice.ca`;
     named partner "the London Region Chapter of Autism Ontario" appears in the page's own prose.
     PASS.
  2. *URLs* — `www.londonpolice.ca/services/autism-spectrum-disorder-registry/` 200/76,337 b.
     Sitemap 200/88,149 b — **404 `<loc>` entries, not the 403 the finder reported**, and the ASD
     page is one of them. The off-site registration form
     `www.coplogic.ca/dors/startreport/115589600/116825601` **resolves 200 but a headless fetch
     lands on the generic LexisNexis "Desk Officer Reporting System — Start Report" page
     (942 b, session-initialising redirect with a `jsessionid`)**, not on a visibly ASD-specific
     form. The deep link is the one LPS itself publishes (it appears twice in the page source).
     PASS with the caveat recorded below.
  3. *Catchment* — see below. PASS.
  4. *In-population* — disability-defined by construction: the registrant is a person with autism
     spectrum disorder. No income test, no other gate. The page's stated uses are to "Interact
     with the person who has ASD · Locate a person with ASD who has gone missing · Identify a
     person we have found wandering who might have ASD". PASS.
  5. *Contact* — "The ASD Registry is run by the London Police Crisis Intervention/Victim Support
     Unit. Refer to the contact box on the top right of this page"; that box reads **T.
     519-661-5636**. Non-emergency **519-661-5670**, emergency 911, **601 Dundas Street, London,
     Ontario, N6B 1X1**. Labels read; the 519-661-5636 line is the unit's, not a general line.
     PASS.
  6. *Currency* — the page carries **no date**. Currency rests on the live sitemap listing it, the
     live third-party form endpoint and the unit's current number. The finder labelled this MEDIUM
     and was right to. PASS, thin.
- **What moved:**
  - **A privacy clause the row omits and a caregiver would want before registering.** Page
    verbatim: "While the registry is intended to assist a person with ASD in crisis, our officers
    may access this information for any reason related to their duties." That is a materially
    different bargain from "a registry used when they meet the person or when the person is
    missing", which is how the row reads.
  - The row's route quote "The person with ASD or their parent/guardian/support worker can
    complete the online registration form" is verbatim and correct; the page ALSO says, a few
    lines earlier, "parent **or guardian**" — the support-worker variant is the broader of the two
    and is the one to carry.
  - **The registration form's behaviour is the one soft spot.** A verifier fetch reaches a generic
    DORS start page; the ASD-specific form is presumably rendered client-side. Carry the route as
    "start from the LPS page's *I want to join the ASD Registry* link" rather than typing the
    coplogic URL at a family, because a bare coplogic link that lands on "file an incident report"
    will read as the wrong door.
  - Address 601 Dundas Street N6B 1X1 added; the row had no address.
  - Confirmed unchanged and quotable: PIN issued for later updates · "usually takes about 2 weeks"
    · stays on the registry until LPS is asked to remove it · removal at any time · consent rule
    for a person "over the age of 16", "if possible".
- **Catchment, per municipality:** **City of London ONLY.** The page says the registry holds
  information about people "in **our community**", and LPS's jurisdiction is the City. **False for
  all eight Middlesex municipalities**, which are policed by the OPP — with the exception of
  **Strathroy-Caradoc**, which has its own municipal service (Strathroy-Caradoc Police), and which
  therefore is not covered by this registry either. A Middlesex family must not be told they are
  "part of London" for this; the correct answer for the eight is that this specific registry does
  not reach them, and the OPP/Strathroy-Caradoc equivalent is a separate question this batch does
  not settle.
- **Dated facts:** none dated on the row; no future-dated fact. The currency claim itself is the
  dated weakness and is recorded as such.

### L066 Infant Hearing Program (TVCC, Southwest region lead agency)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Thames Valley Children's Centre, an MCCSS-funded children's treatment centre;
     programme page on `tvcc.on.ca` plus the province's own corroboration of the Infant Hearing
     Program as a provincial programme. Two independent authoritative places, one governmental.
     PASS.
  2. *URLs* — `www.tvcc.on.ca/program/infant-hearing-program` 200/35,061 b;
     `www.tvcc.on.ca/tyketalk/infant-hearing-program` 200/30,372 b (a **different** page — parent
     -facing explainer under the tykeTALK brand, not a duplicate);
     `www.tvcc.on.ca/visionhearing` 200/27,081 b (the landing page covering both Blind-Low Vision
     EIP and Infant Hearing). All three live and checked separately. ⚠ **All of tvcc.on.ca returns
     a zero-byte 200 to a `br`-advertising curl** — the finder's "8,255 bytes" was a truncated
     read of the same page.
  3. *Catchment* — see below. PASS.
  4. *In-population* — verbatim: "Infant Hearing services focus on identifying all infants with
     permanent hearing loss…". Named services: universal newborn screening · "Audiological
     assessment for infants identified with a 'refer' result" · "Re-assessment of high-risk
     infants ('surveillance')" · "Amplification (i.e., hearing instrument) prescription and
     verification" · "Information and support for families (Social Worker / Family Support
     Worker)". Permanent childhood hearing loss is in population. PASS.
  5. *Contact* — **1-877-818-8255** and **519-663-0273** on the programme page; the tykeTALK page
     publishes the same pair as "519.663.0273 • 1.877.818.TALK" (TALK = 8255, so it is one number,
     not a third). Organisation address **779 Base Line Road East, London, Ontario N6C 5Y6**,
     main line 519.685.8700. PASS.
  6. *Currency* — ⚠ **the finder's currency evidence is wrong and I am correcting it.** The row
     claims "current-season participation list on the page"; **there is no participation list on
     this page and no page-level date anywhere on it.** Real currency: the province's own
     `ontario.ca` Infant Child Development / Infant Hearing material is live, the site is live and
     the numbers are published in two places on two different TVCC page templates. PASS, but as
     medium, not high.
- **What moved:**
  - **Currency evidence replaced** — see test 6. The stated evidence did not exist on the page.
  - **The lead-agency sentence is quotable and should be carried verbatim** because it is what
    makes this a London-area row at all: "TVCC is the lead agency and coordinator of the Infant
    Hearing Program for the Southwest region. The Infant Hearing Program is funded by the Ministry
    of Children, Community and Social Services (MCCSS)."
  - **The parent-initiated fallback is the single most useful line and the row has it right**:
    "If your baby is over 2 weeks old and you have not been contacted to book a hearing screening:
    Please call 1-877-818-8255 or 519-663-0273", and "If a community screener leaves a message,
    please call back within **5 days** of the birth of your baby." Both verbatim-confirmed.
  - `visionhearing` is the correct parent and says so: "TVCC provides oversight and administration
    of the **Blind Low Vision Early Intervention and Infant Hearing Programs**… living in the
    southwest region." If the row types an `overview_url`, this is it.
  - Cost: the page states no fee and the programme is MCCSS-funded; carry as "no fee stated on the
    programme page", not as a verified free.
- **Catchment, per municipality:** **TRUE for a City of London family AND TRUE for all eight
  Middlesex municipalities** — one of the minority of area-uniform rows in this batch. Verbatim:
  "Children from **birth to 6 years of age** in Southwestern Ontario including **Elgin,
  London/Middlesex, Oxford, Huron, Perth, Grey, Bruce and Lambton** counties." The catchment is
  eight counties wide, so it is uniform across the City and the County and reaches well beyond
  both. ⚠ Do not narrow it to "London" in a row title.
- **Dated facts:** age range **birth to 6 years** — note this differs from the sibling Blind-Low
  Vision programme's "birth to school entry"; do not harmonise them. No future-dated fact.

### L108 Play Your Way Fund — recreation fee assistance (City of London)
- **VERDICT:** REJECT — **exact duplicate of L001**
- **Six tests:** not run separately; there is nothing separate to run.
- **What moved:** a field-by-field diff of L108 against L001 differs in **exactly two fields:
  `cand_id` and `name`.** Every other field — modality, catchment, disability hook, ages, cost,
  route, urls, contact, currency evidence, confidence, already-carried, rationale and provenance —
  is byte-identical, including the same `01_municipal.md :: Play Your Way Fund — recreation fee
  assistance (City of London)` provenance string. This is the extractor's known duplicate-emission
  defect, not two findings. **Ship L001 (with the corrections above); drop L108.**
  This REJECT costs a family nothing — the service ships under L001.
- **Catchment, per municipality:** as L001 (City of London only; false for all eight Middlesex
  municipalities).
- **Dated facts:** as L001.

### L076 "CANDIDATE 1" → **VON Middlesex-Elgin — Family Supports: Special Services at Home (SSAH)**
- **VERDICT:** SHIP-WITH-CORRECTION (and **rename the row — `CANDIDATE 1` is an extractor artefact, not a name**)
- **Six tests:**
  1. *Entity* — VON Canada (Victorian Order of Nurses), Middlesex-Elgin branch. National charity,
     **Charitable Registration # 13750 8057 RR0001** (read off VON Middlesex-Elgin's own
     letterhead, see L116). Org domain + charity registration + an MCCSS-funded programme named on
     its own page. PASS.
  2. *URLs* — `von.ca/en/von-care/family-supports-special-services-home` 200/12,878 b;
     `von.ca/en/locations/middlesex-elgin` 200/11,585 b;
     `von.ca/en/service-categories/respite-and-caregiver-support` 200/12,467 b. All three live,
     each checked on its own. PASS.
  3. *Catchment* — see below; this is where the row moves most. PASS.
  4. *In-population* — verbatim: "Our Special Services at Home Program (SSAH) provides
     personalized support for **children with developmental and/or physical disabilities, up until
     the age of 18**. This program is funded by Ontario's **Ministry of Children, Community and
     Social Services**…". Dead centre of population. PASS.
  5. *Contact* — read off the branch page with labels: **London Office, 100-1151 Florence St,
     London ON N5W 2M7 · Phone 519-659-2273, option 0 · Toll free 1 (866) 559-5532, option 0 ·
     Home care: 1-866-865-6711 · Fax 519-659-6191 · Hours of Operation: Monday to Friday 8:30am to
     4:30pm.** PASS.
  6. *Currency* — the programme page's own "Service Locations" block names **Middlesex-Elgin** and
     Oxford, today. PASS.
- **What moved:**
  - ⚠ **`already_carried` is WRONG, and it is wrong for every VON row in this batch.** The row says
    `grep -i "VON \|Victorian Order"` returned zero. It does not. `data/local_resources.csv`
    carries **`loc_von_hamilton` (VON Hamilton)** and `data/programs.csv` carries **five
    `prog_von_hamilton_*` rows** — in-home adult respite, overnight/weekend respite, caregiver
    supports, transportation and Meals on Wheels. **There is an established VON row pattern and
    these London rows must follow it** (`loc_von_middlesex_elgin` + `prog_von_me_*`), not invent a
    new one.
  - ⚠ **"the local delivery agent for the province's SSAH program" overstates VON's role and would
    send a family to the wrong door.** SSAH is approved and funded by MCCSS —
    `data/programs.csv` already carries `prog_ssah` with `administering_body: MCCSS` and
    `apply_url: ontario.ca/page/special-services-home`. VON's own words are "**We can help you
    apply for this funding and support you through every step of the process**" and "coordinate
    and support the delivery of eligible services". So: **MCCSS decides, VON helps you apply and
    then delivers.** The correct pattern in the repo is `prog_erinoak_ssah_fund_management` /
    `prog_clh_passport_ssah_fund_mgmt`, i.e. a local *fund-management / coordination* row that
    points back at `prog_ssah`.
  - **Three contact facts added**: the toll-free (the row had it but unsourced — it is on the
    branch page as "1 (866) 559-5532, option 0"), the separate **home-care line 1-866-865-6711**,
    and **branch hours Mon–Fri 8:30–16:30**. A family calling outside those hours gets nothing.
  - **The archived number 519-657-4570 should NOT ship.** It comes from a 2023 Wayback capture of
    a page that no longer exists; the live branch page publishes 519-659-2273 option 0. Same for
    the archived named staff (Eric Nigh ext. 22334; Claudia Gonzalez) — the finder said not to
    ship them and I agree, and I did not re-confirm them.
  - What the money is for, verbatim and worth carrying: "SSAH funding can be used to help your
    child learn new skills and develop new abilities… It can also be used to provide respite
    support, providing you a break…".
- **Catchment, per municipality:** **NOT area-uniform, and the row's own framing is too generous.**
  The branch page's exact words: "**VON services are available in these Middlesex Elgin
  communities: Elgin · London · Strathroy · Thames Centre**." Answering it twice:
  - *City of London family* — **YES.**
  - *Middlesex township family* — **YES only for Strathroy-Caradoc and Thames Centre.** The other
    six — **Middlesex Centre, Adelaide Metcalfe, Lucan Biddulph, North Middlesex, Southwest
    Middlesex and Newbury — are NOT in VON's published community list.**
  The row is right that **SSAH itself is province-wide**, so a family in those six is eligible for
  the *programme*; what is not established is that VON takes their file. Write it as two
  sentences, not one: the provincial programme reaches them; this local coordinating agency's
  published service communities do not name their township, so they should ask VON directly and
  fall back to the MCCSS regional office. Also note the branch page footnote that appears on every
  VON programme page: "***Not all services and programs are available at all locations.***"
- **Dated facts:** age gate "up until the age of 18" (so 0–17, matching `prog_ssah`'s
  `age_min 0 / age_max 17`). No future-dated fact.

### L128 Brain Injury Association of London and Region (BIAL&R)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — registered charity, **Charitable Registration No. 139093736 RR 0001**, printed in
     its own site footer (confirmed in the fetched body). Org domain + CRA registration number.
     PASS.
  2. *URLs* — `braininjurylondon.on.ca` root 200/979,638 b (Wix; **the apex returns a zero-byte
     200 to a `br` request** — refetched clean). Children each checked separately today: `/about-us`
     200/920,339 · `/contact-us` 200/922,528 · `/support-groups` 200/949,269 · `/community-services`
     200/873,122 · `/services-directory` 200/1,392,480. All live. PASS.
  3. *Catchment* — see below; **this is the row's most consequential correction.** PASS.
  4. *In-population* — acquired brain injury peer support: "If you or someone you love has
     experienced a brain injury, you may benefit from participating in one of our many Support
     Groups…". In population where the care receiver has an ABI; not a developmental-disability
     service, and the row should not imply otherwise. PASS.
  5. *Contact* — **201 King Street, London ON N6A 1C9 · (519) 642-4539 · info@braininjurylondon.on.ca**,
     all three confirmed on `/contact-us`. **Read the label:** the same page publishes its own
     answer expectation — "our phones are answered when staff are available. The best way to reach
     us is by sending an email or leaving a voicemail. **We aim to respond to all messages within
     5 business days**" — and its own escalation: "**If your matter is urgent** or requires
     immediate support, please contact the **Ontario Brain Injury Association through their 24/7
     Helpline at 1-800-263-5404**." Both confirmed verbatim. PASS.
  6. *Currency* — "**© 2026**" and "**2026 Annual Sponsors**" on the live homepage. PASS.
- **What moved:**
  - ⚠⚠ **THE LONDON/MIDDLESEX GROUP IS NOT MEETING RIGHT NOW, AND THE ROW DOES NOT SAY SO.** The
    `/support-groups` page publishes, under "London / Middlesex County Support Group": "**NO
    MEETINGS: DECEMBER, JULY AND AUGUST**." **Today is 22 August 2026** — a family sent there this
    week finds a closed door. Phrase that survives its date: *"the London/Middlesex group meets
    the first Tuesday of each month, 6:30–8:30 p.m., except December, July and August — so the
    next sitting after the summer break is the first Tuesday of September."*
  - ⚠ **"a Strathroy family is inside the catchment" is true for eligibility and misleading for
    access.** There is exactly **one** group for the whole of London *and* Middlesex and **it sits
    in downtown London** — Lerners LLP, **85 Dufferin Ave, London N6A 1K4**. There is no meeting
    location anywhere in the eight townships. The finder's read of the "London & Middlesex as one
    unit" grain is correct as far as it goes; the operational fact is that a Newbury or North
    Middlesex family drives 45–60 minutes each way or uses the virtual group.
  - **The virtual group is the county answer and it is capacity-limited.** Verbatim: "Second
    Tuesday of each month, 2:00pm to 4:00pm, ZOOM MEETINGS. Online support for members that are
    unable to attend meetings in-person due to such challenges as **transportation**, health,
    childcare, etc. **Limited spots – waitlist may be in effect.**" That last clause is the one
    the row omits and the one a county family hits.
  - Other groups on the same page, for the record (they are outside London/Middlesex but the row's
    catchment sentence names their counties): Huron County — third Monday, 2–4 p.m., OMAFRA
    Building, 100 Don Street, Clinton, **no meetings July and August**; Oxford County — first
    Tuesday, 6:30–8 p.m., Unifor Hall Local 636, 126 Beale Street, Woodstock, **no meetings July
    and August**; plus a Stratford/Perth social leisure group and a St. Thomas location.
  - Route confirmed verbatim: "We require all prospective members to **pre-register** before
    attending a meeting… please click on the button below which will take you to our online
    **Support Group Participant Form**. We will review your information and forward to the
    appropriate Group Leader who will contact you." So the family does **not** get an instant
    booking — a leader calls them back.
- **Catchment, per municipality:** verbatim: "Support Groups are offered **virtually** and in the
  counties of **Huron, Perth, London & Middlesex, Oxford and Elgin**." Answering it twice:
  - *City of London family* — **YES**, in person, at 85 Dufferin Ave.
  - *Middlesex township family* — **YES on paper for all eight** (the association names "London &
    Middlesex" as a single unit), **but with no in-county venue**: the only in-person option is in
    the City, and the practical county answer is the capacity-limited virtual group. Do not write
    this as "serves Middlesex" without the venue fact.
- **Dated facts:** © 2026 and 2026 sponsors (currency). **The seasonal closure (December, July,
  August) is the dated fact that must read true in both windows** — see above. The 24/7 OBIA
  helpline 1-800-263-5404 carries no date.

### L153 LIFE*SPIN Community Food Box
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — LIFE*SPIN, **Charity Number 89196 7069 RR0001**, printed in the page footer
     (confirmed). Delivery partner **On the Move Organics (OTMO)** named in the page's own prose,
     alongside the London Food Bank and the London Community Foundation as funders. PASS.
  2. *URLs* — `www.lifespin.org/community-food-box` 200/39,938 b (full body read);
     `www.lifespin.org/food` 200/48,936 b. Both live, checked separately. ⚠ **The finder's
     sitemap warning is real and worth keeping in the row's notes**: `/community-food-box` is not
     in `lifespin.org/sitemap.xml`; it is reachable only from the homepage navigation, so a
     sitemap-only enumeration of this site misses it. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — the mobility clause is verbatim and is the whole reason this row exists:
     "The Community Food Box Program is for low-income Londoners who are at high-risk of bad
     health outcomes, from the long-term effects of surviving in poverty, **and for those who
     struggle with shopping, due to age or mobility**." Income-based with a genuine disability
     hook. PASS.
  5. *Contact* — **Phone 519-438-8676 · Fax 519-438-7983 · life@execulink.com · Office Address
     866A Dundas St, London ON N5W 2Z7 · Mailing Address P.O. Box 2801, London ON N6A 4H4.** The
     row had the phone, email and office address; the fax and the **separate mailing address** are
     new. PASS.
  6. *Currency* — the page reads "**Community Food Box Registration For September or October is
     Open**" as observed **2026-08-22**, and the January 2026 newsletter lists Community Food Box
     among the open 2026 registrations. PASS.
- **What moved:**
  - ⚠ **The finder's headline barrier is half the story, and the half it omits points the other
    way.** The row says, and flags as a barrier for a housebound client, "As orders are added to
    their regular delivery routes, we cannot tell you when your order is coming." True — but the
    **next two sentences on the same page**, which the row does not carry, are: "**On the Move
    Organics will email you on the Monday of the week that your food box will be delivered. You
    will then receive another email the morning of the delivery day indicating an approximate
    delivery time.**" So there *is* notice — a week-of email and a morning-of window — it is just
    delivered by email. That reframes the barrier from "unscheduled delivery" to "**you need a
    working email address you check**", which is a different and more accurate warning. This is a
    correction that makes the service look better, not worse; carrying only the pessimistic quote
    would have been wrong.
  - The consequence of the above: the page's insistence on checking your details is not
    boilerplate — "Please check the **address/buzzer** you entered… that your **email address** is
    correct… that your **phone number** is correct before clicking submit. If any of your delivery
    information is incorrect or incomplete, it will decrease the probability of a successful
    delivery."
  - Confirmed verbatim and correctly carried by the finder: "**One Community Food Box will be
    delivered per household**" · "**The registration form is only accessible when there are boxes
    available to order**" · "we will send **one box to each low-income household registered, over
    the course of two months**" · "a **limited number of free boxes**" · the leave-a-note-for-a-
    neighbour fallback · delivery "by postal code areas".
  - **Frequency, stated honestly:** the page never promises a recurring box. "One box per
    household over the course of two months" plus "a limited number of free boxes" means this is
    an occasional top-up, not a standing grocery supply, and the row should say so rather than
    leave a family expecting monthly food.
- **Catchment, per municipality:** **City of London ONLY.** The eligibility sentence says "low-
  income **Londoners**", and delivery runs on OTMO's commercial routes organised "by postal code
  areas". Answering it twice: *City of London family* — **YES**. *Middlesex township family* —
  **NO**, for all eight. Do not soften this into "London area".
- **Dated facts:** "Registration For September or October is Open" — **observed 2026-08-22**, and
  this has a short half-life. Phrase as "registration opens in cycles and the form only exists
  while boxes are available; as at 22 August 2026 the September/October cycle was open", never as
  "you can register".

### L160 National Child and Youth Disability Reimbursement Program (Support Our Troops / CFMWS)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Canadian Forces Morale and Welfare Services (CFMWS) / Support Our Troops, the
     CFMWS charitable arm; page on `cfmws.ca`, a Crown-associated national body. PASS.
  2. *URLs* — `cfmws.ca/support-services/education/education-supports/national-child-and-youth-
     disability-reimbursement-program` 200/28,450 b, body read in full today. ⚠ The finder's note
     that the intuitive slug `/support-services/families/children-youth/families-with-children-
     youth-with-disabilities` is a **404 carrying ~24 KB of chrome** is exactly the "a body is not
     a status" trap and should stay in the row's notes. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — verbatim: "Currently serving Regular and Reserve Force CAF members with
     **dependent school-aged children with disabilities who require accommodations to access their
     education**… must be enrolled in an accredited elementary or secondary school **or following
     a homeschool program**." PASS.
  5. *Contact* — **education@cfmws.com** (the page's own named contact for this programme);
     Support Our Troops, **4210 Labelle Street, Ottawa ON K1A 0K2**. Locally **SWOMFRC,
     519-660-5366** — ⚠ but see the parked-domain warning: `swomfrc.ca` is one of the three London
     domains returning a sub-1 KB 200, so **do not type swomfrc.ca as a URL on this row**; the
     phone number is the usable local fact and belongs in the phone ledger. PASS.
  6. *Currency* — the **2026-27 fiscal-year application windows are published on the page and were
     re-read today**. The footer's "© 2024 CFMWS" is not a currency signal in either direction.
     PASS.
- **What moved:** the finder's quoted terms are accurate word-for-word — I re-read every one. Five
  completions, four of which make the programme **more** available than the row implies:
  - **The combined cap is published and the row omits it**: "up to a total of **$2,500 per
    applicant per fiscal year**" (= $1,500 assessments/therapies + $1,000 equipment).
  - ⭐ **"Additional populations will be considered on a case-by-case basis."** The row presents
    serving Regular/Reserve Force membership as a hard gate. The page does not. A veteran or
    otherwise-connected family should be told to ask rather than be turned away.
  - ⭐ **The equipment exclusion is softer than the row's "severe" framing**: "Replacement of
    previously reimbursed devices that have become **broken or unusable** may be considered on a
    case-by-case basis, subject to program eligibility criteria, the availability of funding…".
    The blanket "warranties, repair/replacement packages" exclusion sits next to this carve-out
    and the row carries only the first half.
  - **The validation gate is narrower than "professional validation"**: "Support Our Troops will
    only provide reimbursement for disability-related expenses **validated by qualified
    professional**", and submissions must include the member's **Member Personnel Record Resume**,
    the validating documentation, **and** paid receipts, together.
  - **What happens after you apply**: "Eligible submissions will receive a **separate form by
    email to provide banking information** required for reimbursement. Non-eligible submissions
    will be notified of denial. Please check your email for your application status."
  - The exclusions the row flags are confirmed verbatim and they matter: "**Camps, respite care,
    tutoring services**, life sustaining medical services, medical travel expenses" and
    "Warranties, repair/replacement packages, cellular devices, delivery/shipping fees,
    accessories… life sustaining medical equipment/prescriptions."
- **Catchment, per municipality:** **national — uniformly TRUE for a City of London family and for
  a family in all eight Middlesex municipalities.** The gate is CAF service, not geography. One of
  the few genuinely area-uniform rows in this batch.
- **Dated facts — this row has the most, and the phrasing below is the one that survives:**
  - "**Application Window 1: 15 June 2026 at 06:00 – 3 July 2026 at 16:00 · Window 2: 15 October
    2026 at 06:00 – 5 November 2026 at 16:00 · Window 3: 15 February 2027 at 06:00 – 5 March 2027
    at 16:00**, all times Eastern."
  - Survivable phrasing: *"Applications are only accepted inside three windows each fiscal year.
    The first window (15 June – 3 July 2026) has closed. **The next window opens 15 October 2026 at
    06:00 ET and closes 5 November 2026 at 16:00 ET**, and a third runs 15 February – 5 March 2027.
    Receipts dated any time in the fiscal year that began **1 April 2026** are accepted in any
    window, and assessment/therapy receipts may go in one window with equipment receipts in
    another."* — never "the window ended on 3 July".
  - ⚠ **As at 2026-08-22 the form does not exist.** The page says so itself: "The request for
    reimbursement form will be available here in the next application window", with a notification
    list to join in the meantime. A family told "apply now" today finds nothing. Ship that with
    its observation date.
  - ⚠ **Money can run out before the window closes**: "…accepted within designated application
    windows **or until the maximum funding amount for the application window is reached, whichever
    comes first**." First-come, first-served inside the window — so "apply on 15 October", not
    "apply before 5 November".

### L005 Accessible Parking benefits beyond the provincial permit (City of London)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of London, Parking Services. Governmental first-party. PASS.
  2. *URLs* — `london.ca/living-london/parking/accessible-veterans-parking` 200/36,873 b (Chrome UA).
     ⚠ **The page's real title is "Accessible AND VETERANS' Parking"** — it carries two distinct
     benefits and the row name hides one of them. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — verbatim: "Accessible parking spots are only available for vehicles:
     operated by, or **carrying a person with physical disabilities**. An Accessible Parking Permit
     (APP) issued by **ServiceOntario** must be displayed and must be original and current."
     ⚠ Note the gate is a **physical**-disability permit — the same trap the brief flags for
     "Independent Living". A family whose care receiver has a developmental disability without a
     mobility impairment may not hold an APP; this row is only useful once the APP exists. PASS.
  5. *Contact* — Parking Services, **824 Dundas Street · ParkingEnforcement@london.ca ·
     519-661-4537 · Fax 519-661-2413**. Separate and correctly labelled: signage requests go to
     **accessibility@london.ca** ("Contact us at accessibility@london.ca to request your
     complimentary signage") — that is a *business/property-owner* line, not a family line, and
     must not be published as the family's contact. PASS.
  6. *Currency* — "**Last modified: Thursday, July 04, 2024**". PASS.
- **What moved:**
  - ⚠⚠ **The row says "free" and omits the sentence that makes it not free.** Verbatim: "Any
    on-street meter, without depositing coinage, for up to the time limit of the meter as posted.
    **If the time limit is surpassed, a parking ticket will be issued for parking at an expired
    meter.**" A caregiver at a three-hour hospital or assessment appointment on a two-hour meter
    gets ticketed. This is the single most consequential omission on the row.
  - **The two-hour off-street allowance is narrower than it reads.** Verbatim: "In Municipal
    Off-Street Parking Lots that use a Pay n Display Master Meter, an APP must be displayed when
    parking in designated accessible spots. A daily maximum of two hours free parking is available
    **in these designated spaces**. **In all other parking spaces within the lot, time must be
    purchased from the Master Meter** and the receipt displayed on the dash." So: free only in a
    marked accessible bay, only two hours a day, only in Pay-n-Display lots.
  - **A second, separate benefit lives on the same page and is not in the row**: veterans' parking
    — "limited free parking to any veteran displaying a veteran's licence plate… on-street meters
    no longer than the maximum period allowable… City of London off-street parking lots for a
    daily maximum of 2 hours. Look for a green sign with a white 'P' symbol… plates with a red
    poppy and the word 'Veteran' underneath." Whether it ships as its own row is an authoring
    call; it should not be silently dropped.
  - **Route confirmed and correctly framed**: nothing to apply for at the City. "Please visit or
    phone ServiceOntario to renew or apply for a permit." The City benefit is automatic once the
    provincial APP exists.
  - The finder's authoring guidance is sound and I endorse it: follow the shape of commit
    `4e8bb65` (the York accessible-parking roll-up) rather than the one-off
    `prog_orillia_accessible_parking` shape.
- **Catchment, per municipality:** **City of London ONLY, and the row's own caveat is right but
  too soft.** Answering it twice: *City of London family* — **YES**, at City on-street meters and
  City off-street lots. *Middlesex township family* — **the City benefit does not follow them
  home.** It is a benefit of the **place you park**, not of where you live: a Strathroy resident
  parking at a London hospital gets it; that same resident parking in Strathroy does not, and
  nothing on this page says anything about the eight townships' own lots. **Write it as a
  place-of-parking rule, not a residency rule** — that is the phrasing that is true for both
  families. The eight municipalities' own parking by-laws are not settled by this row.
- **Dated facts:** page last modified **2024-07-04** — over two years old and the only dated
  artifact; carry it as the verified-on date and flag for the next freshness pass. No future-dated
  fact.

### L072 Neighbourhood Legal Services (London & Middlesex) Inc.
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — an independent non-profit corporation funded by Legal Aid Ontario. **Two
     independent authoritative places, one of them a Crown agency**: LAO's own clinic register
     record (`legalaid.on.ca/legal-clinics/neighbourhood-legal-services-london-and-middlesex-inc/`,
     200/12,891 b) plus the clinic's own `nlslm.com`. PASS.
  2. *URLs, parent and child, each on its own* — `nlslm.com/` 200/133,815 · `/overview/`
     200/125,975 · `/odsp/` 200/139,946 · `/contact/` 200/124,681 · `/outreach/` 200/123,185 ·
     `/sitemap.xml` 200/437 (a WP sitemap index) · **`/sitemap_index.xml` 404 — and the 404 body is
     120,565 bytes**, a textbook "a body is not a status". `/wp-json/wp/v2/pages?per_page=100`
     200/338,085 with `modified` dates. ⚠ **The whole of nlslm.com returns a zero-byte 200 to a
     `br`-advertising curl** — refetched cleanly with a plain header set. PASS.
  3. *Catchment* — see below. PASS with the honesty flag intact.
  4. *In-population* — LAO's record lists the clinic's practice areas as "**Income, disability and
     social assistance** · Housing · Discrimination · Employment law · Help with legal documents",
     and `/odsp/` is a full ODSP denial-and-appeal practice page. Squarely in population — this is
     the door for an ODSP refusal. PASS.
  5. *Contact* — **717 Richmond Street, Unit 200, London ON N6A 1S2 · (519) 438-2890 · Fax (519)
     438-3145 · TTY 711.** The clinic's own `/contact/` and LAO's record agree line for line
     (clinic writes the address as "200-717 Richmond Street"). LAO's accessibility fields:
     motor/mobility **Yes** · visual **Yes** · auditory **Yes** · **a support person: Yes**.
     Languages: **English only**. PASS.
  6. *Currency* — mixed and honestly labelled by the finder; confirmed. `/staff/` and
     `/board-of-directors/` modified 2026-01-26, `/contact/` 2025-08-12 — the site is maintained.
     `/odsp/` modified 2024-08-07 and is visibly stale. PASS for the organisation, MEDIUM for the
     ODSP page's contents.
- **What moved:**
  - ⭐⭐ **The clinic charges a condition the row does not carry, and it is money.** `/odsp/`
    verbatim: "**We can only represent you if you qualify financially for our services** and in
    this case the work we do for you is free. **We only ask that you reimburse us for the medical
    reports we pay for on your behalf if you win your appeal** and start receiving this benefit."
    So: free *if* you pass a financial test, and you repay the medical-report costs *if you win*.
    A family told "free legal help" and then invoiced for medical reports has been misled.
  - ⭐ **Two 30-day deadlines, published on the page, and they are the operational core of an ODSP
    refusal.** Verbatim: "The first step in challenging any decision is to request an **Internal
    Review**. The deadline for requesting an Internal Review is **30 days from the date ODSP has
    issued their decision**. If you miss the 30 day deadline… you can request an extension of
    time…"; and "If your request for an Internal Review is denied, the next step is to file an
    appeal to the **Social Benefits Tribunal ('SBT')**… The deadline for filing an appeal to the
    SBT is **also 30 days**." Also: "It is important that you contact us **as soon as possible**
    with the written decision you need help with."
  - **The stale content on `/odsp/` is worse than "stale" — name what is wrong.** It still says
    the new federal disability benefit "will be effective **July 2025**" with "The application for
    this benefit can be found at (**coming soon**)" — written before the Canada Disability Benefit
    opened; and it still calls the ministry the "Ministry of Community and Social Services", a
    name retired in 2018. **Do not ingest this page's forward-looking prose.** Its ODSP asset
    limits ($40,000 single / $50,000 couple, and the $10,000 annual gift exemption, all dated
    1 September 2017) are correct and still current, and can be carried.
  - ⚠ **The SEO-spam injection is real and I confirmed it.** `/odsp/` carries a paragraph of
    replica-goods/vape/jersey link spam sitting between the "Increase in asset limits" and
    "Increased limit on gifts" sections — i.e. **inside** the legal content, not in a sidebar.
    Same failure class as `hivaidsconnection.ca`. **Never quote this page verbatim into an answer**
    without stripping; the compromise is also a reason to prefer LAO's record for facts about the
    clinic itself.
  - **The clinic's own email is not published in readable form** — `/contact/` renders it as the
    literal string `[email protected]`, and LAO's record carries no email at all. So **phone is
    the only usable channel** and the row should say so rather than leave an email field blank
    without explanation.
  - **Hours confirmed twice, and the Wednesday half-day is the easy-to-miss fact**: "Monday-Friday
    9AM-5PM **except for Wednesday 9AM-12PM**" (clinic) matching LAO's record exactly
    (Wed 9:00 am–12:00 pm; Sat/Sun closed). Clinic note: "**Please note TDC is over the phone
    please call to inquire.**"
  - **The near-name-collision warning is correct and important.** `data/local_resources.csv`
    carries `loc_neighbourhood_legal_toronto` — "Neighbourhood Legal Services (Toronto)… downtown-
    east Toronto". **Different corporation, different city, near-identical name.** LAO's register
    lists both separately. Do not merge.
- **Catchment, per municipality:** **all nine — the City of London and all eight Middlesex lower-
  tiers — but the evidence is indirect and the row is right to flag it.** Answering it twice:
  *City of London family* — **YES**. *Middlesex township family (Adelaide-Metcalfe, Lucan Biddulph,
  Middlesex Centre, Newbury, North Middlesex, Southwest Middlesex, Strathroy-Caradoc, Thames
  Centre)* — **YES**; the answer for a Glencoe, Parkhill or Newbury family is this clinic, in
  London. Evidence: (a) the **registered corporate name** as LAO publishes it — "Neighbourhood
  Legal Services **(London and Middlesex) Inc.**"; (b) the clinic's own `/odsp/` prose describing
  the 2024 social-assistance restructuring as impacting "**London/Middlesex County**". ⚠ **There is
  no "we serve…" catchment sentence anywhere on nlslm.com** — I looked, including the wp-json page
  enumeration. Carry the catchment as name-derived, not as published. Practical caveat identical
  to L128: the office is at 717 Richmond Street in the City, so a county family travels or phones.
- **Dated facts:** ODSP asset limits and gift exemption effective **1 September 2017** (still in
  force — phrase as "since 1 September 2017 the limits have been…"). Internal Review and SBT
  deadlines are **30 days from the decision date**, i.e. relative, not absolute — safe in both
  windows. `/odsp/` last modified **2024-08-07** and its forward-looking July-2025 sentence is
  now false; do not carry it.

### L102 Munsee-Delaware Nation — Ontario Works (and the Transitional Support Fund)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Munsee-Delaware Nation, a First Nation with its own administration, police service
     and OW office; `munsee.ca` is a live WordPress with a current job board and news feed. First
     Nation government tier. PASS.
  2. *URLs* — `munsee.ca/ontario-works/` 200/24,272 b, body read; `munsee.ca/` 200/170,732 b.
     ⚠ **The apex returns a zero-byte 200 to a `br` request**; refetched cleanly. Both live. PASS.
  3. *Catchment* — see below; this is the row's whole point. PASS.
  4. *In-population* — verbatim, and this is the sentence the finder correctly flagged as the one
     that matters: "**Ontario Works and ODSP clients** may also be eligible to receive employment
     assistance or **discretionary benefits**." An ODSP recipient — not only an OW recipient — gets
     discretionary benefits through the Nation's OW office. PASS.
  5. *Contact* — ⚠ **thinner than the row implies, and I am correcting it.** The only number
     published anywhere on the site is the **general Nation number (519) 289-5396**, in the site
     footer. **There is no direct Ontario Works line and no street address on munsee.ca** — the OW
     page offers a generic "Get In Touch" web form and the same footer number. The row implies the
     footer number is the OW contact; it is the switchboard. Carry it as such, and route the
     address question to the phone. PASS, thin.
  6. *Currency* — live WordPress, current job board and news feed, working contact form. PASS.
- **What moved:**
  - ⚠ **Contact downgraded** — see test 5. No dedicated OW number, no address published.
  - **A SECOND programme is on the same page and the row's name hides it.** Verbatim: "The Ontario
    Works office also manages the **Transitional Support Fund (TSF)**, which assists low-income
    community members with **utility and rent arrears and other housing-related services**. To find
    out if you are eligible or to begin the application process, contact the Ontario Works office
    directly." For a family facing a disconnection notice that is the actionable line, and it is
    at a different door from the County's Homelessness Prevention Program (see L210).
  - **The document list is a real barrier and should ship in full**, verbatim: birth certificate ·
    Social Insurance Number · **Status Card** · Health Card · bank account information · income tax
    assessments · Driver's Education · proof of assets · proof of shelter costs · proof of income
    from any sources · address and employment information for the past 12 months.
  - **The intake-attendance rule is unusual and stays**: "You must attend the intake appointment
    with your spouse or common-law partner, **and any dependants 18 years of age and older**" — a
    young adult in the household must physically attend.
  - ⚠ **Munsee-Delaware Nation is not in `data/geography_crosswalk.csv`** (`grep -i munsee` → 0
    rows), and neither is Oneida (L103). The crosswalk carries exactly nine London-area rows —
    London plus the eight Middlesex lower-tiers — and no First Nation. That is a structural gap
    this row exposes and cannot fix by itself.
- **Catchment, per municipality:** **a residence test on the reserve, not a municipal one.**
  Verbatim: "The Ontario Works program delivers social assistance to families and individuals in
  need **who reside on Munsee-Delaware Nation**." Answering it twice:
  - *City of London family* — **NO.**
  - *Middlesex township family* — **NO**, for all eight, **including a family living in Southwest
    Middlesex geographically next to the reserve.** The line is jurisdictional, not geographic.
  - *A member living on Munsee-Delaware Nation* — **this office, not the County of Middlesex and
    not the City of London.** That is the load-bearing routing fact: a Munsee-Delaware member on
    ODSP who walks into the County's or the City's discretionary-benefits counter is at the wrong
    counter. And the mirror is equally true — **a member living OFF-reserve is not served here**;
    the page's own test is residence on the Nation.
  - **Never phrase this as "part of Middlesex" or "part of London."**
- **Dated facts:** none dated on the page. No future-dated fact.

### L008 Community Navigator (County of Middlesex)
- **VERDICT:** SHIP-WITH-CORRECTION — and I endorse the finder's own recommendation: **carry it as
  a routing resource, NOT as a disability programme.**
- **Six tests:**
  1. *Entity* — County of Middlesex, Human Services. Upper-tier municipal government. PASS.
  2. *URLs* — `www.middlesex.ca/community-navigator` 200/89,067 b. ⚠ **The finder guessed
     `…/community-navigator-0` was "likely a duplicate node". It is not.** I loaded it: 200/114,830 b,
     and it is a **different page for a different navigator** — "Community **Navigators** are
     experts…", sitting under the County's *Housing and Homelessness / Social Services Nav*
     section, with its own service list. Both pages are live and both should be read before a row
     is authored. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — ⚠ **NONE, and the finder is right to say so plainly.** The eligibility prose
     contains no disability term: "housing, securing employment, education, accessing mental health
     and addiction services, food and clothing support, social assistance, and everything in
     between." Under the disability-relevance inclusion rule this is **routing knowledge, not a
     disability row.** It is nonetheless the warmest front door in the county and the value is
     real: "The Community Navigator can assist every step of the way: from discovering which
     program may be best suited to your needs, to referrals and connections with that program, as
     well as **compiling and completing required documentation**." PASS as routing.
  5. *Contact* — **519-930-1012 · communitynavigator@middlesex.ca · Facebook.** ⚠ **The finder's
     tooling note is correct and I re-confirmed it byte for byte**: `middlesex.ca` renders every
     email as the literal string `@email`, with the real value ROT13-encoded in a `data-mail-to`
     attribute using `/at/` and `/dot/` as separators. The live attribute on this page is
     `data-mail-to="pbzzhavglanivtngbe/ng/zvqqyrfrk/qbg/pn"` → `communitynavigator@middlesex.ca`.
     **A scraper reading rendered text records "@email" and silently loses every County email
     address** — that applies to L112, L210 and L212 in this batch too. Also confirmed: County
     Administration Offices, **399 Ridout Street North, London ON N6A 2P1 · Tel 519-434-7321 ·
     Fax 519-434-0638**. PASS.
  6. *Currency* — live in the current sitemap; **no date on either page**. WEAK, as the finder
     labelled it. PASS, thin.
- **What moved:**
  - **`/community-navigator-0` is a second live page, not a duplicate** — see test 2.
  - **The second page publishes a service list the row does not have**, verbatim: "Applying for
    housing and income related applications or documents · Applying for supports for **utility
    and/or rental arrears** · Supports with **heating – propane, gas, wood, oil** · Referrals to
    mental health, addiction, food, clothing, employment agencies · Temporary housing solutions ·
    **Outreach services (Navigator + CMHA worker may meet clients unsheltered)**." The heating-fuel
    line and the CMHA-paired outreach are both new and both matter in a rural county.
  - **The eligibility quote is verbatim on BOTH pages** and I confirmed it in the raw HTML: "If you
    are a resident of Middlesex County you qualify for assistance: there is no referral required,
    no eligibility requirements, and no cost." (My text-stripper initially lost it behind an
    inline base64 image — worth knowing, since the same trap will hit any County page.)
  - **The 519-434-7321 ext. 4030 / 34B Frank St, Strathroy detail from Phase A is NOT on either
    live page.** I could not corroborate it today; do not ship it without a second source.
- **Catchment, per municipality:** **County of Middlesex residents — i.e. the eight lower-tiers —
  and NOT the City of London.** Answering it twice: *City of London family* — **NO.** London is a
  separated single-tier city and is not "a resident of Middlesex County"; the page's own test
  excludes them, notwithstanding that the County's head office is physically inside London at 399
  Ridout Street North. *Middlesex township family* — **YES, all eight**, with no referral, no
  eligibility test and no cost. ⚠ **This is the inverse of the batch's usual failure mode** — most
  rows here are true in the City and false in the county; this one is true in the county and false
  in the City. Do not let a "London" area label swallow it.
- **Dated facts:** none. The absence of any date on either page is the currency weakness.

### L036 Middlesex County Library — Bus Pass Loan Program (Middlesex County Connect)
- **VERDICT:** SHIP-WITH-CORRECTION — and **the finder's "no disability hook" finding is WRONG**;
  see below.
- **Six tests:**
  1. *Entity* — County of Middlesex: Middlesex County Library and Middlesex County Connect. Upper-
     tier municipal. Service "funded through the provincial **Ontario Transit Investment Fund
     (OTIF)** program and by Middlesex County along with its municipal partners, including the City
     of London, the City of St. Thomas, and the City of Sarnia." PASS.
  2. *URLs* — `www.middlesex.ca/fares-passes` 200/28,613 b (the current terms);
     `www.middlesex.ca/schedules` 200/28,623 b; the 2023 launch release
     `…/news/middlesex-county-connect-and-middlesex-library-launch-new-library-bus-pass-loan-program`
     200/25,317 b, **Posted Date October 13, 2023**. All three live and read. PASS.
  3. *Catchment* — see below; **it moves a long way.** PASS.
  4. *In-population* — ⚠⚠ **CORRECTION. The row says "disability_hook: NONE stated… a universal
     service."** The fares page says otherwise, verbatim: "Children aged five and under,
     **veterans, and support persons ride free of charge**", with "**Veterans and Support Persons
     must be able to provide proper identification if asked**", and it says it for **both** the
     Routes 1–3 fixed fare and the Route 4 distance fare. **A free support-person fare is a
     disability-keyed provision** — it is the same class of fact as London Transit's support-person
     pass (L032). The library *pass* itself is universal; the *fare structure it sits inside* is
     not. PASS, with the hook restated.
  5. *Contact* — **1-888-465-0783, Monday to Sunday 9:00 a.m.–5:00 p.m.** ("If outside service
     hours, please leave a message and staff will return your call"), plus named County staff
     **Demetri Makrakos, Community Transportation Project Manager, 519-434-7321 ext. 2231** and
     Cara A. Finn, Director of Economic Development. Emails are `@email`-obfuscated (see L008).
     PASS.
  6. *Currency* — the terms are on the **live** `/fares-passes` service page alongside the current
     fare structure, not only in the 2023 release. PASS.
- **What moved:** a lot. The finder's quoted terms are all verbatim-correct; six things are missing
  or wrong.
  - ⭐ **The support-person free fare** — see test 4. The most consequential change on this row.
  - ⭐⭐ **A hard borrowing cap the row does not have**: "**Each pass can be borrowed a maximum of
    three times by an individual or family during the program's duration.**" Three loans, ever.
  - **Two circulation rules that will strand someone**: "**Holdable for same-branch pickup only;
    passes are held for 3 days for pickup**" and "**The pass must be returned to the branch it's
    borrowed from.**" For a rural family without a car, a same-branch return is a second trip.
  - ⚠⚠ **The pass does not cover Route 4, and Route 4 is the Strathroy corridor.** The pass gives
    "unlimited rides on… **Route 1, Route 2 and/or Route 3**". Route 4 is "**London, Komoka, Mount
    Brydges, Strathroy, Sarnia** (Monday–Sunday)", distance-fared **$5 for short trips to $20 for
    longer trips**. So the whole Strathroy-Caradoc / western corridor is outside the free pass.
  - **A cheaper standing option the row does not mention**: a **30-day pass, $120**, unlimited on
    Routes 1–3, "**exclusively available for purchase through the Blaise Transit app**",
    non-refundable, non-cancellable, and a new one can only be bought after the current one
    expires. App-only purchase is itself an access barrier worth stating.
  - **Fare basics for anyone not using the library pass**: Routes 1–3 are **$5.00 one-way flat**;
    payment is cash (**exact change — drivers do not carry change**) or card/Apple Pay/Android Pay
    via Square on board, or pre-paid in the Blaise Transit app. "**Children aged 12 and under must
    be accompanied by an adult to ride the bus.**"
  - ⚠ **The 2023 launch release is stale in at least three ways and should not be cited for
    current facts**: it names **Anum Maqsood** as project manager (the live page names Demetri
    Makrakos), it says provincial funding runs "**until March 31, 2025**" (the live page names OTIF
    and municipal partners), and it names **Voyago** as the service provider against a live
    Blaise-Transit-app booking flow. The finder was right that the release's "valid on all routes"
    is the stale version. Cite `/fares-passes`, not the release.
  - Minor internal inconsistency worth a note: `/schedules` describes Route 3 as "Dorchester,
    London, and St. Thomas" while `/fares-passes` adds "and Southwold".
- **Catchment, per municipality:** **NOT area-uniform, and narrower than "Middlesex County".**
  Answering it twice:
  - *City of London family* — **NO for borrowing the pass** (the three lending branches are all in
    the county), **YES for riding**, since Routes 1–4 all serve London.
  - *Middlesex township family* — **only three of the eight can borrow it**: **Thames Centre
    (Dorchester), Lucan Biddulph (Lucan) and Middlesex Centre (Ilderton)**. Verbatim: "available at
    the **Dorchester, Lucan, and Ilderton** libraries." **Adelaide-Metcalfe, Newbury, North
    Middlesex, Southwest Middlesex and Strathroy-Caradoc have no lending branch**, and
    Strathroy-Caradoc is additionally on Route 4, which the pass does not cover at all. Do not
    write "Middlesex County Library" as though every branch lends one.
- **Dated facts:** launch release **Posted Date October 13, 2023**, service live from **Monday 16
  October 2023** — historical, safe. The release's "Provincial funding… available until **March 31,
  2025**" is a **past** end date that has already passed and has been superseded by OTIF funding on
  the live page: **do not carry it**, and if it is mentioned at all it must read "the 2023
  Community Transportation Grant funding ran to 31 March 2025 and the service is now funded through
  OTIF and municipal partners", never "funding ends March 2025".

### L032 LTC Support Person Pass (separate application)
- **VERDICT:** SHIP-WITH-CORRECTION — **the typed URL must be repointed; a NEWER form exists.**
- **Six tests:**
  1. *Entity* — London Transit Commission, a municipal transit commission. Governmental. PASS.
  2. *URLs* — ⚠⚠ **the row's form is superseded.** The row types
     `…/uploads/2023/05/Support-Person-Application-Form-Updated-Fillable-Form.pdf` (200/177,370 b,
     4 pp) — live, but **LTC also publishes `…/uploads/2026/07/Support-Person-Application-Fillable-
     Form-2026.pdf` (200/190,296 b, 4 pp)**, which I fetched and diffed line by line. **LTC's own
     site is internally inconsistent**: `/our-services/specialized-transit/` still links only the
     2023 file, while `/accessibility/` links **both**. **Repoint the row at the 2026 form.** PASS
     after repointing.
  3. *Catchment* — see below. PASS.
  4. *In-population* — verbatim (identical in both revisions): "This form is for use by persons who
     wish to apply for a pass which will allow a support person to accompany the applicant on
     City's public transit service **free of charge** consistent with the requirements set out in
     the **Integrated Accessibility Standards Regulation (191-11)**. Eligibility for this pass will
     be based on the applicant's need for support person assistance during the transit trip. **The
     transit trip is defined to include travel to and from the transit stop.**" PASS.
  5. *Contact* — **London Transit Commission, 450 Highbury Avenue North, London ON N5W 5L2.**
     Two numbers, and the labels matter: **519-451-1340 ext. 381** is the *applicant's* chase-up
     line; **519-451-1347** is the line for the *health-care professional's* questions (and is also
     LTC customer service on the fares page, with ltc@londontransit.ca). PASS.
  6. *Currency* — upgraded. The 2026-07 revision is a **2026** artifact, which settles the
     currency question the finder had to leave at "medium". PASS, high.
- **What moved:**
  - ⭐⭐ **A 2026 revision of the form exists and the row points at the 2023 one.** The substantive
    rules are unchanged, but the 2026 file fixes the "Part **D**" cross-reference to "Part C"
    (the 2023 declaration referred to a Part D that does not exist on the form) and the "SUPORT"
    typo, and adds a "CARE & SUPPORT NEEDS" section. ⚠ **The `<transit system>` placeholder
    survives into the 2026 revision** — step 4 still reads "Return the completed application to
    `<transit system>`", so the finder's defect flag stands and the correct address is only given
    further down the page. Both are worth carrying as "what to expect when you open the form".
  - ⭐ **A 14-day service standard and the number to call, neither in the row**, verbatim: "**You
    will be advised of your eligibility by phone. If you have not been notified within 14 days of
    submitting your application, please call 519-451-1340 ext. 381.**"
  - ⭐⭐ **You do not need a doctor.** WHO CAN CERTIFY, verbatim: "**Licensed physician · Registered
    occupational therapist · Licensed physical therapist · Certified psychologist/psychiatrist ·
    Licensed optometrist/ophthalmologist/eye physician · Registered nurse**." For a family without
    a family doctor, "your OT or an RN can sign this" is the difference between applying and not.
  - **LTC may ask for more, or interview you**: "Additional information may be requested from you,
    or you may be asked to participate in an interview." And "Failure to completely fill out Parts
    B and C of the application will **delay** the application process."
  - **You may attach your own supporting material**: "Please attach any additional information that
    would be helpful when considering your application, such as information from your family,
    **caregiver, support workers, or service providers**."
  - **A privacy fact the row omits**: signing authorises release of medical information to LTC
    **and to "the Commission's healthcare authority"**, and consents to that authority discussing
    the application with the certifying professional.
  - **The certifier answers a three-way question**, not yes/no: prevents use without a support
    person · does not prevent · **"Specific training (i.e. travel training) would allow them to use
    public transit without the assistance of a support person"** · other. The middle option is a
    real refusal route and a family should know travel training is the alternative LTC may offer.
- **Catchment, per municipality:** **City of London ONLY.** It is a pass on "City's public transit
  service", administered by LTC, returned to 450 Highbury Avenue North. *City of London family* —
  **YES**. *Middlesex township family* — **NO** for all eight; LTC does not run their local
  service, and **Middlesex County Connect has its own, different support-person rule** (see L036:
  support persons ride free on County Connect with ID, no application). ⚠ Do not merge the two —
  one needs a medical certification and a 14-day approval, the other needs ID at the door.
- **Dated facts:** the 2023 form remains live and linked; the 2026-07 form is the current one.
  Phrase as "LTC's support-person application, revised July 2026", not "the 2023 form". No
  future-dated fact.

### L033 LTC Community Bus (Routes 51–56)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — London Transit Commission. Governmental. PASS.
  2. *URLs* — `…/uploads/2025/11/Route-51-55-November-25-2025.pdf` 200/1,317,108 b, 8 pp;
     `…/uploads/2024/08/Route-56-Community-Bus.pdf` 200/358,105 b, 2 pp; `/community-bus/`
     200/59,153 b; `/plan-a-trip/schedules/` 200/78,501 b. All live and each read. ⚠ **The finder
     is right that `/community-bus/` is a detour tag-archive, not a service page** — I confirmed
     it: the whole page body is a detour notice and a "Stop Closures Only / No stop closures at
     this time" block. **The service description exists only inside the schedule PDFs.** PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — ⚠ **the row has no disability_hook field at all, and the PDFs supply one
     verbatim**: "**Routings are specially designed to serve the needs of seniors and persons with
     mobility challenges. The vehicle is fully accessible with a low floor and no steps.**" That
     sentence is the row's in-population evidence and it must ship. PASS.
  5. *Contact* — not published on the community-bus surfaces; LTC customer service
     **519-451-1347 / ltc@londontransit.ca** (from the live fares page) is the usable line. PASS,
     thin.
  6. *Currency* — `/plan-a-trip/schedules/` **lists all six routes as current today**, linking the
     two PDFs above. PASS.
- **What moved:**
  - ⚠ **Correct the finder's currency sentence.** The row says the live detour notice shows "the
    route was running two days ago". It does not. The notice is **"Posted: August 19, 2026 …
    Route 55 WB … Effective: First bus **August 24** until approx. end of service **August 28**"** —
    i.e. **posted** three days ago about a detour that **has not started yet**. Today is
    2026-08-22. Survivable phrasing: *"a Route 55 detour around Western between Windermere and
    Ambleside runs from the first bus on 24 August 2026 to approximately end of service on 28
    August 2026"* — never "the route is detoured".
  - ⭐⭐ **"There are no courtesy stops", and the row does not say so.** Verbatim on both PDFs:
    "**Please note that only locations listed on schedule will be serviced. There are no
    'courtesy' stops.**" A rider with mobility challenges cannot flag this bus down between
    listed stops. This is the single most consequential omission on the row.
  - **Route 56 exists, is current, and its map is seven years old.** `/plan-a-trip/schedules/`
    lists "Route 56 – Community Bus (Wednesday)" today, linking a PDF uploaded 2024/08 whose
    internal map still reads "**Effective: May 1st, 2019**". The service is live; the artifact is
    stale. Do not read the 2019 date as a closure — and note **there are two Wednesday community
    buses, 53 and 56**, which is easy to miss.
  - **Three published operational quirks, all of which will strand someone**, verbatim: "**Call-in
    pickups are ONLY available at this location for Route 55 (Friday) before 1:30pm**" (Walnut /
    Riverside; scheduled pickup 9:08am at 85 Walnut and 9:10am at 201 Riverside, drop-offs 12:25pm
    and 2:40pm) · "**The bus cannot turn around in the parking lot at 445 Sugarcreek Trail.
    Passengers will be required to walk to 425 Sugarcreek Trail to board the bus**" · "**Operators
    will not be permitted to pick up / drop off customers at any other stores besides Walmart**
    within the Hyde Park Power Centre, or along the route, for safety reasons."
  - **Some stops are "On Request"** (the stop-location tables carry a STOP TYPE column) and
    passengers can request a drop at Cherryhill Village Mall's rear entrance after the Cherryhill
    Loop pickups — useful, and not in the row.
  - **Six loops, one per weekday plus a second Wednesday**: 51 Monday · 52 Tuesday · 53 Wednesday ·
    54 Thursday · 55 Friday · 56 Wednesday. Confirmed against the live schedules page.
- **Catchment, per municipality:** **City of London ONLY** — LTC routes, City stops (Cherryhill,
  Proudfoot, Oakridge, Hyde Park, White Oaks, Southdale/Berkshire). *City of London family* —
  **YES**, and only if they live near one of the listed stops on the right weekday. *Middlesex
  township family* — **NO**, for all eight. Their inter-community option is Middlesex County
  Connect (L036), which is a different service with different fares.
- **Dated facts:** 51–55 schedule "**Effective: November 26th, 2025**" — current. Route 56 map
  "**Effective: May 1st, 2019**" — stale artifact, live service; say so explicitly rather than
  carrying the date. The Route 55 detour **24–28 August 2026** is a future-dated fact as at
  2026-08-22 and must be phrased with both ends (above).

### L034 LTC conventional fares and accessibility
- **VERDICT:** SHIP-WITH-CORRECTION — **and this row is a pipeline-loss casualty: open the finder
  file, do not re-verify from the register row.**
- **Six tests:**
  1. *Entity* — London Transit Commission. Governmental. PASS.
  2. *URLs* — `www.londontransit.ca/fares-and-passes/fares/` 200/70,457 b. ⚠ **The PARENT
     `/fares-and-passes/` returns a 500 with a 2,634-byte body** while the child is fine — the
     inverse of the usual trap, and a reason to type the child URL. PASS on the child.
  3. *Catchment* — see below. PASS.
  4. *In-population* — ⭐⭐ **the register row carries NO disability hook and the live page has a
     disability-specific fare product**: "**CNIB pass* – unlimited ridership for one year**,
     available at LTC offices, **$10.00**", footnoted "Actual Monthly pass price of **$47.70**
     received in the form of an **equalization grant from the City**. The issuance of the pass is
     subject to a **$10.00 annual CNIB registration fee, payable at LTC**." A person registered
     with CNIB rides London transit unlimited for a year for $10. PASS.
  5. *Contact* — LTC customer service **519-451-1347**, **ltc@londontransit.ca**. PASS.
  6. *Currency* — live fares table. PASS.
- **What moved:** ⚠ **Almost everything. The register row is 642 characters and is essentially
  empty** — no cost, no route, no disability hook, no ages. `notes/w1_pool/london/findings/
  01_municipal_sub_transport.md` § "LTC conventional fares and accessibility" carries the whole
  finding, and I re-verified it line by line against the live page. **This is the wave brief's
  lossy-ingest defect, not a thin finder.** Restore:
  - **Cash, exact, includes a 90-minute transfer: Adult, Student, Senior $3.50.**
  - ⭐ **Child (age 5 to 12) FREE with FOB**, verbatim: "Free rides for children 12 and under is
    provided in the form of a grant from the City. In order to count this ridership and report to
    the City, children are required to **tap an LTC FOB** on the smart card reader each time they
    board. **FOBs are available free of charge at both LTC locations and will be given to
    caregivers only. Children 4 and under can ride for free without a fob.**"
  - **Tickets / stored value**: Adult 5 for $13.25 ($2.65/trip) · Youth 13–17 5 for $10.60
    ($2.12) · Senior 65+ 5 for $10.00 ($2.00). Same per-trip rates on a stored-value Smart Card
    (90-minute transfer loaded automatically).
  - **Monthly**: Citipass (unlimited) **$112.00** · Weekday (unlimited Mon–Fri) **$95.00** ·
    **Income-Related $72.00** · Youth $72.00. Both of the last two are "**Available from City
    locations**", and "**Income-Related passes cannot be reloaded online.**"
  - ⭐ **A purchase WINDOW that will catch people out**: "**Monthly passes are available from the
    15th of the previous month until the 10th of the calendar month in which they apply.**" Miss
    the 10th and there is no monthly pass that month.
  - **The CNIB pass** — see test 4.
  - **Register your Smart Card**: registration is what allows a lost or stolen card to be blocked
    and replaced, and online reloading.
  - Tuition passes (Fanshawe, Western) are included in tuition fees.
  - ⚠ **Do NOT carry the page's Seniors' Public Transit Tax Credit block.** The page describes a
    provincial credit "introduced in July 2017" and gives receipt-retrieval instructions. **I did
    not confirm the credit is still claimable**, it is 65+ only and therefore outside the V1
    population, and publishing a tax credit that may have been repealed is a live harm. Leave it
    out and log it as an open question.
  - **A separate candidate sits in the same finder file and is not this row**: "City of London —
    Income Related Transit Pass Program" — the $72 pass is **administered by the CITY's Social
    Services / Discretionary Benefits, not LTC** ("LTC sells the pass but does not administer
    eligibility"), and its criterion #1 is "**Be a resident of London**" with "Proof of Address in
    London" required. If it is not already in another batch, it should not be lost.
- **Catchment, per municipality:** **City of London ONLY.** *City of London family* — **YES**.
  *Middlesex township family* — **NO** for all eight, and the exclusion is explicit on the
  Income-Related pass ("Be a resident of London"). A county family's fare answer is Middlesex
  County Connect (L036) at $5.00 one-way on Routes 1–3, or Route 4 at $5–$20 by distance.
- **Dated facts:** no effective date printed on the fare table; the Seniors' credit reference is
  dated July 2017 and is the row's one unresolved date (above).

### L103 Oneida Nation of the Thames — Community & Social Services
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Oneida Nation of the Thames, a First Nation with its own administration, OW
     office, health division, healing lodge, police and long-term care facility. First Nation
     government tier. PASS.
  2. *URLs* — `oneida.on.ca/social-services/` 200/262,487 b; `oneida.on.ca/health-wellness/home-
     community-care/` 200/258,964 b; `oneida.on.ca/` 200/268,406 b. ⚠ **All three return a
     zero-byte 200 to a `br`-advertising curl** — refetched cleanly. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — verbatim: "Home and Community Care provides home and community based health
     services to assist **individuals of all ages with chronic and acute illness, disabilities**,
     and the elderly to receive care in their homes **within the Oneida Community**." Named
     services include "**Loan cupboard for short term needs (medical equipment)**", client
     assessment, case management, referrals, and personal care support. PASS.
  5. *Contact* — see the correction below; the row's contact block was materially incomplete.
     PASS after correction.
  6. *Currency* — live site, current programme pages, working contact blocks. PASS.
- **What moved:**
  - ⚠⚠ **THE ROW HAS NO ONTARIO WORKS PHONE NUMBER AND ONE IS PUBLISHED.** The `/social-services/`
    page's own contact block: "**Oneida Nation Ontario Works Office, 2213 Elm Ave, Southwold,
    Ontario N0L 2G0 · Tel: 519-652-1055 · Fax: 519-652-9880**." The row gave only the Recreation
    extension and the Healing Lodge crisis line — i.e. every number **except** the one for the
    programme the row is named after. Most consequential fix on this row.
  - ⚠ **A verified absence that was not an absence.** The row records "**No `sitemap.xml` (empty
    body)**". There is one: `oneida.on.ca/sitemap.xml` returns **200 / 1,152 bytes with 7 `<loc>`
    entries** (a sitemap index). The "empty body" was the brotli zero-byte artefact, not an
    absence — exactly the "a fetch-only not-found is not a verified absence" rule. Same for
    `munsee.ca/sitemap.xml` (200/750 b, 4 entries).
  - ⭐ **The Healing Lodge is a real, bounded emergency-shelter service and the row underplays it**,
    verbatim: "The program offers **emergency shelter for up to six (6) weeks**. During residency,
    staff will provide safety, crisis intervention, support and referrals for abused individuals
    and families **on a 24/7/365 basis**. Additionally, we offer **advocacy in the areas of
    housing, legal issues, financial needs and medical assistance**." Address **1683 Elijah Rd,
    Southwold ON N0L 2G0 · Tel 519-652-6705 · Fax 519-652-2622**; 24/7 crisis line **519-652-0657**.
  - ⭐ **A whole programme the row omits: the Band Rep Program.** Verbatim: "Oneida Nation of the
    Thames provides a strong advocacy role for child welfare clients involved with Ontario
    Children's Aid Society to ensure that they understand their rights and are respected. The Band
    Representation Service provides representation on behalf of Oneida Nation of the Thames as a
    party to all Family Court Proceedings." Same address and number as the Healing Lodge. For a
    family with a disabled child and a CAS file, that is a named advocate.
  - **Home & Community Care has its own address and number**: **2213 Elm Avenue, Southwold ON ·
    Tel 519-652-0500**, distinct from the **Oneida Long Term Care Facility, 2229 Elm Ave,
    Southwold ON N0L 2G0 · Tel 519-652-1345** that the row already had. Two Elm Avenue addresses,
    two numbers — read the label.
  - **The address grain is Southwold for EVERY Oneida service, not just the LTC facility.** The
    finder flagged this for one address; it applies to all of them. A family searching "Middlesex"
    will not find these.
- **Catchment, per municipality:** **membership/community-based, not municipal.** Verbatim: the OW
  office "helps **Oneida Nation community members**"; Home and Community Care serves people "in
  their homes **within the Oneida Community**". Answering it twice:
  - *City of London family* — **NO.**
  - *Middlesex township family* — **NO**, all eight, including the townships the reserve adjoins.
  - *An Oneida member living in the community* — **this is their system**, and it is a **parallel
    home-care system running alongside Ontario Health atHome South West**, which the crosswalk's
    `oh_athome_region` column does not describe. ⚠ **Oneida Nation of the Thames is not in
    `data/geography_crosswalk.csv`** (0 rows), same gap as Munsee-Delaware (L102).
  - **Never write "part of Middlesex" or "part of London."** And note the mirror: an Oneida member
    living off-community is not served by the community-bounded programmes.
- **Dated facts:** Healing Lodge shelter "**up to six (6) weeks**" — a duration, not a date, safe
  in both windows. No dated or future-dated fact on the row.

### L162 VON Middlesex-Elgin Familyhome Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — VON Canada, Middlesex-Elgin branch. Charity. ⚠ **Two different charitable
     registration numbers are in play and both are real**: `von.ca`'s site footer reads
     "© 2022 Victorian Order of Nurses for Canada | **Charitable Number: 129 482 493 RR0001**",
     while the VON Middlesex-Elgin letterhead (L116's PDF) reads "**VON Canada Charitable
     Registration # 13750 8057 RR0001**". Different registered entities (national vs Ontario
     branch); do not treat either as a typo, and pick the branch number for a branch row. PASS.
  2. *URLs* — `von.ca/en/von-care/family-supports%3A-familyhome-program` 200/12,993 b, read in
     full. Single typed URL; no child. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — verbatim: "The Familyhome program matches **adults with a developmental
     disability** with a family looking to open their home and share their family life. The
     Familyhome Program provides a safe, healthy and respectful home to **individuals with
     developmental disabilities**." Dead centre. PASS.
  5. *Contact* — none on the programme page; the branch is **100-1151 Florence St, London ON N5W
     2M7 · 519-659-2273 option 0 · toll free 1 (866) 559-5532 option 0 · fax 519-659-6191 ·
     Mon–Fri 8:30am–4:30pm**. PASS via the branch page.
  6. *Currency* — the programme page's live "Service Locations" block names **Middlesex-Elgin**
     and Oxford today. PASS.
- **What moved:**
  - **`already_carried: No` is wrong in the same way as L076** — the repo carries `loc_von_hamilton`
    and five `prog_von_hamilton_*` rows. Follow that pattern.
  - **The screening description is about the HOST family and the finder is right to say so** — I
    confirm it verbatim: "VON complete a screening process that includes a **criminal reference
    check and a personal interview**", in a paragraph whose subject is "a family's desire to
    welcome someone to live in their home". A row that reads as though the *client* is
    criminal-record-checked would be wrong.
  - **The match is the programme, and the transition is gradual** — verbatim: "Each client of our
    Familyhome program is **matched with a compatible family. This match is the cornerstone**…
    When a compatible match is found, **a gradual transition occurs until the person moves in**."
    Useful for a family weighing it: this is not a placement you get next month.
  - **VON's definition of "family" is deliberately broad**: "it could be a couple with children, a
    single person, or empty nesters."
  - ⚠ **The universal VON footnote applies and belongs in the row**: "***Not all services and
    programs are available at all locations.***" With no branch-level confirmation, "offered in
    Middlesex-Elgin" is the strongest claim available.
  - **Route stays MEDIUM, honestly.** There is no intake page, no form and no named coordinator —
    the only route is the branch switchboard. Ship thin on route.
- **Catchment, per municipality:** **NOT area-uniform.** The programme page says "Middlesex-Elgin",
  and the branch page says which communities that means: "VON services are available in these
  Middlesex Elgin communities: **Elgin · London · Strathroy · Thames Centre**." Answering it twice:
  *City of London family* — **YES**. *Middlesex township family* — **YES for Strathroy-Caradoc and
  Thames Centre; NOT NAMED for Adelaide-Metcalfe, Lucan Biddulph, Middlesex Centre, Newbury, North
  Middlesex and Southwest Middlesex.** Do not write "Middlesex" as though it were all eight.
- **Dated facts:** none. Ages: "adults", 18+ implied, no upper bound published — carry as published,
  do not invent 18.

### L163 VON Middlesex-Elgin — Passport Program supports (NOT the Passport agency)
- **VERDICT:** SHIP-WITH-CORRECTION — **and the finder's parenthetical warning is the most
  important thing on the row; keep it.**
- **Six tests:**
  1. *Entity* — VON Canada, Middlesex-Elgin branch. Charity. PASS.
  2. *URLs* — `von.ca/en/von-care/family-supports-passport-program` 200/12,910 b, read in full.
     PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — verbatim: "The Passport program supports community involvement and
     independent living for **adults with developmental disabilities**… **Adults with developmental
     disabilities 18 years and older are eligible to apply.**" PASS.
  5. *Contact* — branch only (as L162). PASS, thin.
  6. *Currency* — live "Service Locations: Middlesex-Elgin, Oxford". PASS.
- **What moved:**
  - **The two-door structure is confirmed verbatim and must ship as two sentences.** VON's own
    page: "Passport funding is available from the **Ministry of Community and Social Services,
    through Developmental Services Ontario**. Adults with developmental disabilities 18 years and
    older are eligible to apply… For more information on **applying** for Passport funding from the
    Government of Ontario… visit the website of **Developmental Services Ontario**." So: **DSO is
    the door for the money; VON is who you spend it with.** A family sent to VON to *apply* is at
    the wrong counter. (London's DSO is **DSO South West Region, operated by CSCN**, per
    `data/geography_crosswalk.csv` for all nine municipalities.)
  - ⚠ **The page names the ministry as "Ministry of Community and Social Services" — a name retired
    in 2018 (now MCCSS).** Minor, but do not copy the stale ministry name into a row.
  - **What VON actually does with the funding, verbatim and worth carrying** because it is the
    concrete answer to "what can I use Passport for": "We work with adults who receive Passport
    funding from the Ontario government and their families. We help arrange services eligible for
    the funding, including **personalized support plans, finding support workers, arranging
    caregiver respite** and more… We can assist you with **finding the right support worker** and
    provide referrals to other sources of community support." And: "Funding is to be used for
    **activities of daily living and caregiver respite**."
  - **`already_carried: No` is wrong** in the same way as L076/L162; and note the repo already
    carries a Passport fund-management pattern (`prog_clh_passport_ssah_fund_mgmt`) to follow.
  - **The VON footnote applies**: "*Not all services and programs are available at all locations.*"
- **Catchment, per municipality:** identical to L162 — programme page says "Middlesex-Elgin";
  branch page says that means **Elgin · London · Strathroy · Thames Centre**. *City of London
  family* — **YES**. *Middlesex township family* — **YES for Strathroy-Caradoc and Thames Centre
  only; the other six are not named.** ⚠ But note the split: **Passport itself (the funding) is
  province-wide through DSO South West and reaches all nine municipalities.** Only VON's
  *brokerage* is limited. Write both halves.
- **Dated facts:** age gate 18+, no upper bound. No dated or future-dated fact.

### L164 VON Overnight / Weekend Respite centre (Middlesex-Elgin)
- **VERDICT:** SHIP-WITH-CORRECTION — **and it must be authored as a sibling of an EXISTING row,
  not as a new programme.**
- **Six tests:**
  1. *Entity* — VON Canada, Middlesex-Elgin branch. Charity. PASS.
  2. *URLs* — `von.ca/en/von-care/overnight-weekend-respite` 200/12,953 b, read in full. ⚠⚠ **This
     is the SAME URL already carried in the repo** as `prog_von_hamilton_overnight_respite`'s
     `overview_url`. It is a national programme page with a per-location Service Locations block,
     not a London page. PASS, with the duplication warning below.
  3. *Catchment* — see below. PASS.
  4. *In-population* — ⚠ **the finder's caution is right and I could not fully close it.** Verbatim:
     "We operate several centres where **seniors, people with intellectual or cognitive challenges
     or people with chronic conditions** can receive overnight respite care in a home-like
     setting." Intellectual/cognitive challenges are named, so the population is in scope in
     principle; **the page states no age floor or ceiling and there is no Middlesex-Elgin-specific
     page to check.** The repo's carried sibling `prog_von_hamilton_overnight_respite` is typed
     `age_min 18`, which is the defensible read. PASS at 18+, MEDIUM.
  5. *Contact* — branch only: 519-659-2273 opt 0 / 1-866-559-5532 opt 0, Mon–Fri 8:30–16:30. ⚠ **No
     centre address is published for Middlesex-Elgin** — the Hamilton sibling row carries a
     specific extension (ext. 6266) and address; **the London equivalent is unknown and this is a
     phone-ledger item**, not something to invent. PASS, thin.
  6. *Currency* — live Service Locations block naming Middlesex-Elgin today. PASS.
- **What moved:**
  - ⚠⚠ **DO NOT AUTHOR A DUPLICATE.** `data/programs.csv` already carries
    **`prog_von_hamilton_overnight_respite`** on this exact `overview_url`, verified 2026-08-20,
    with the operationally decisive fact the London row lacks: Red Book verbatim, "**Overnight stay
    is available for 24 hours starting at 4pm, seven days per week**" — the "night" is a 24-hour
    block from 4 p.m. **That fact is Hamilton's, sourced from Hamilton's Red Book, and must NOT be
    copied onto a Middlesex-Elgin row without a Middlesex-Elgin source.** Author the London row as
    a sibling with its own (thin) contact and catchment, and flag the shared page.
  - **The finder's catchment quote is verbatim-correct and complete**: "Offered in the following
    locations: **Hamilton · Hastings Northumberland Prince Edward · Middlesex-Elgin · Napanee
    (Greater Napanee) · Oxford · Perth-Huron · Simcoe County · Sudbury**." Note **Hamilton and
    Simcoe County are both already-carried areas** — the finder flagged Hamilton; Simcoe is the
    second.
  - **What a client gets, verbatim** (and this is the same national prose the Hamilton row already
    quotes): "Clients receive nutritious meals and help with activities of daily living and enjoy
    recreational and therapeutic activities. Clients are assisted by a **multi-disciplinary team**
    that monitors their progress."
  - **The VON footnote is load-bearing here more than anywhere**: "*Not all services and programs
    are available at all locations.*" A national page listing Middlesex-Elgin is weaker evidence
    than a branch page would be, and there is no branch page for this service.
  - **`already_carried: No` is wrong**, and here it is wrong in the most expensive way — the
    identical page IS carried.
- **Catchment, per municipality:** the programme page says "Middlesex-Elgin"; the branch page says
  that means **Elgin · London · Strathroy · Thames Centre**. *City of London family* — **YES**,
  probably, subject to where the centre physically is (unpublished). *Middlesex township family* —
  **plausibly Strathroy-Caradoc and Thames Centre; the other six are not named.** ⚠ **For an
  overnight residential service, "in the catchment" and "can get there" are different questions and
  neither is settled by this page.** Ship the catchment as branch-level and the location as unknown.
- **Dated facts:** none. Do not import Hamilton's "24 hours starting at 4pm" as a London fact.

### L116 VON Accessible Transportation Program (Middlesex-Elgin)
- **VERDICT:** SHIP-WITH-CORRECTION — **the finder called it the sleeper find of the sweep and I
  agree; it is also the row with the most missing operational detail in this batch.**
- **Six tests:**
  1. *Entity* — Victorian Order of Nurses for Canada, Middlesex-Elgin. The client letter's own
     letterhead: "Victorian Order of Nurses for Canada • Middlesex-Elgin, **274 Head Street N.,
     Strathroy, Ontario N7G 4L7** | T.519-245-3170 | Toll Free 1-800-265-7058 | Fax 519-245-3164 |
     www.von.ca · VON is proud to be **accredited by Accreditation Canada** · **VON Canada
     Charitable Registration # 13750 8057 RR0001**." Charity registration + an org domain +
     publication by an upper-tier municipality. The finder's "**Not the County — the County merely
     publicises it**" is exactly right. PASS.
  2. *URLs* — `middlesex.ca/sites/default/files/2024-05/Accessible TRANS Middlesex Letter.pdf`
     200/239,922 b, 2 pp, extracted and read in full; `middlesex.ca/node/1435` resolves to the
     **same 239,922-byte PDF** (so node/1435 is the PDF, not an HTML page that links it). Both in
     the County's live sitemap. VON's own `von.ca/en/von-care/transportation` also lists
     **Middlesex-Elgin** among its Service Locations. PASS.
  3. *Catchment* — see below. PASS, medium.
  4. *In-population* — VON's own transportation page: "Our transportation services help **seniors
     and adults with disabilities** who have no access to transportation, so they can stay
     independent at home. Our friendly volunteer or paid drivers provide mobility to those who are
     **unable to use other forms of transportation, such as public transit**." PASS.
  5. *Contact* — **519-245-3170 / 1-800-265-7058**, "ask for **Accessible Transportation**"; fax
     519-245-3164; **Liz Dupuis, Program Coordinator, 519-245-3170 / 1-800-265-7058 ext 248**;
     274 Head St N, Strathroy ON N7G 4L7. Labels read: the ext-248 line is the coordinator's, the
     main line is the booking line, and the letter is explicit that **"Requests for rides must be
     made with the VON office and not with the drivers."** PASS.
  6. *Currency* — ⚠ **weaker than the row claims, and I am correcting it.** The row says the PDF is
     "still linked from a page updated August 2026". I could not find a live County page that
     links it: `middlesex.ca/community-transportation` has been replaced by a one-line notice
     ("Middlesex County Connect got a makeover! Check out our website at middlesex.ca/ct") and
     `middlesex.ca/transportation-services` is a **404 carrying 90,095 bytes of chrome**. What is
     true: the PDF is in the County's **current sitemap** as node/1435 and resolves. **The fees and
     the programme's continued operation should be confirmed by phone → `notes/phone_ledger.md`.**
     PASS, MEDIUM.
- **What moved:** the finder's quoted fee schedule is verbatim-correct. **Seven operational facts
  are missing, and three of them will strand a disabled passenger.**
  - ⭐⭐⭐ **AN ANAESTHETIC APPOINTMENT REQUIRES AN ESCORT OR THE RIDE IS REFUSED.** Verbatim: "If a
    client is attending an appointment where an **anaesthetic is being used** the client **MUST**
    have a caregiver present during the ride. **A ride request will not be accepted unless this is
    confirmed. If VON is not notified of this and the ride does take place the driver will notify
    the office immediately and the client will be responsible to arrange their own transportation
    home.**" A person sent alone to a day-surgery or sedated dental appointment is left at the
    hospital. This is the single most consequential omission in the batch.
  - ⭐⭐ **48 hours' notice, or refused.** "All clients must be **registered** and provide **48 hours
    minimum (or two business days)** to request a drive… **Anything less than this will result in
    the refusal of the request.**"
  - ⭐⭐ **An appointment over five hours is billed as TWO round trips.** "…if the duration of the
    appointment is greater than **five (5) hours** from the time of pick up to drop off, the client
    is billed for a **four-way ride**." For a dialysis or long-assessment day this doubles the cost
    and the row's fee schedule alone would understate it.
  - ⭐ **"Staff are instructed never to lift or move a client. This is for your safety and theirs
    too."** For a family assuming a transfer will be done for them, that is the deciding fact.
  - **Cancellation: 24 hours minimum**, by phone or a detailed voicemail out of hours; "If a ride is
    not cancelled and a VON driver arrives… the client **will be billed for the mileage incurred**."
  - **Maximum three stops per ride**, and you must be ready with "your ride date, where you are
    going, appointment and return time and how many stops".
  - **You need a backup plan and VON says so**: "…ensure that you have a **back up plan** for your
    transportation needs if road conditions are poor, our volunteers are unable to drive or the VON
    van is unavailable."
  - **Emergency protocol, published**: "If medical attention is needed, staff will call 911. Staff
    will then call the VON office and report the emergency."
  - **Priority is medical but not exclusive** — confirmed verbatim: "Do you place priority on
    medical appointments? **Yes. However, we also accommodate ride requests for shopping, errands
    and social outings.**" The row had this right.
  - The billing quote the row leads with is correct and worth keeping: "Invoices are sent by mail
    each month. There is no need to bring along money for payment on the day of the ride except for
    the cost of parking."
- **Catchment, per municipality:** ⚠ **the letter states no catchment at all** — it is a client
  welcome letter, not an eligibility page. The best available evidence is the branch's own
  community list: **Elgin · London · Strathroy · Thames Centre**. Answering it twice:
  - *City of London family* — **YES on the branch list**, but read the pricing: "**Mileage starts
    at 274 Head St. N, Strathroy**", so the meter runs from Strathroy and a London-based trip is
    priced from ~35 km away. That is a real affordability fact and it is published.
  - *Middlesex township family* — **YES for Strathroy-Caradoc (where it is based) and Thames
    Centre; NOT NAMED for Adelaide-Metcalfe, Lucan Biddulph, Middlesex Centre, Newbury, North
    Middlesex and Southwest Middlesex.** Given the Strathroy base, western Middlesex is the most
    likely real footprint and the least evidenced — **ask on the phone, do not assert.**
  - The County publishes the letter for the whole county, which is a hint and not a catchment.
- **Dated facts:** file path `2024-05` — a **2024** artifact and the only date on it. Fees ($6.30
  flat under 10 km round trip; $0.60/km above; $15.00/hour or $7.50/half-hour waiting after the
  first free hour) must be carried as "as published in VON's 2024 client letter" and re-confirmed
  by phone, not as current prices. No future-dated fact.

### L091 HOPE (Helping Other Parents Excel) — Vanier
- **VERDICT:** SHIP-WITH-CORRECTION — **the contact is upgraded from second-hand to first-party.**
- **Six tests:**
  1. *Entity* — **Vanier Children's Mental Health** (the site's own name; the row says "Vanier
     Children's Mental Wellness", which is the name used in its own body copy — both appear, use
     the site's title). MCCSS-designated **Lead Agency for the London-Middlesex service area**,
     stated first-party on `/lead-agency`. PASS.
  2. *URLs* — `www.vanier.com/service/hope` 200/6,355 b; `www.vanier.com/sitemap.xml` 200/2,379 b.
     ⚠ The finder's warning holds: every URL in Vanier's sitemap is declared `http://` — they
     redirect, store the `https` form. **The flyer publishes a different URL,
     `vanier.com/programs-services/community-services/hope/`, which 301s to `/service/hope`** — so
     `/service/hope` is the canonical one. `/lead-agency` 200/21,007 b. PASS.
  3. *Catchment* — see below; **the row had none and now it does.** PASS.
  4. *In-population* — ⚠ **honest limit: this is child and youth MENTAL HEALTH, not a
     developmental-disability service.** The flyer's framing is "Supporting a child with their
     mental health can feel overwhelming." Under the disability-relevance rule it is in scope where
     the care receiver has a dual diagnosis or a co-occurring mental health need, and it is
     **routing/adjacent** otherwise. Do not dress it up. PASS as adjacent.
  5. *Contact* — ⭐⭐ **UPGRADED. The finder rated the phone MEDIUM because it came from a Community
     Living London newsletter. It is first-party.** The live **HOPE Flyer.pdf** (200/1,751,901 b,
     uploaded `2025-07`, fetched and extracted today) says verbatim: "Reach out to the **HOPE
     Client and Family Engagement Coordinator — Hope@vanier.com or call 226.235.4426**." Both the
     email and the number are Vanier's own. Confidence on contact goes MEDIUM → HIGH.
  6. *Currency* — flyer and consent forms uploaded **2025-07** and live; page live in the sitemap.
     PASS.
- **What moved:**
  - ⭐⭐ **A 24/7 CRISIS LINE IS ON EVERY PAGE OF THIS SITE AND THE ROW DOES NOT HAVE IT.** Sitewide
     banner, verbatim: "**If you are in crisis, contact Tandem 24/7 at 519.433.0334.**" For a
     caregiver in the moment that is the most valuable number on the row, and it belongs in the
     phone ledger. (Tandem is Vanier's own crisis service — the site carries a `Tandem` nav item.)
  - ⭐ **The service list is published and the row does not carry it.** Page: "telephone support ·
     one-to-one support meetings · support and advocacy · monthly information sharing and support
     groups" plus e-blasts. **The flyer is more specific and more useful**: "telephone support ·
     one-to-one meetings · **support at school meetings and with other community programs** ·
     monthly support groups and information sharing · e-blasts…". *Support at school meetings* is
     the concrete offer and appears only in the PDF.
  - **"Run by parents, for parents" on the page; "run by caregivers, for caregivers" in the
    flyer.** Use the flyer's wording — it is the broader and the newer of the two, and a
    grandparent or a kinship carer reading "parents" may exclude themselves.
  - **The peer premise, verbatim from the flyer**: "We have faced similar challenges and understand
    what it is really like."
  - **The document trail the finder noted is real and current**: HOPE Flyer.pdf (1.67 MB) · HOPE
    Service Consent.pdf (1.08 MB) · Connect & Chat Group Flyer.pdf (985.23 KB) · HOPE Fillable
    Group.pdf (263.21 KB) — all under `/sites/default/files/2025-07/`. A signed **service consent**
    is part of joining.
  - Cost: still not published; Vanier's services are MCCSS-funded. Carry as "no fee published",
    not as "free".
- **Catchment, per municipality:** **the row carried NO catchment; Vanier publishes one and it is
  area-uniform.** `/lead-agency`, verbatim: "Vanier Children's Mental Wellness is the **Lead Agency
  for the London-Middlesex service area**" and "the multi-service lead agency in **London and
  Middlesex County**". Answering it twice: *City of London family* — **YES**. *Middlesex township
  family* — **YES, all eight.** ⚠ Note the grain: **the lead-agency designation is a system-level
  fact about London-Middlesex as one service area**, and it is separate from whether HOPE's monthly
  groups physically sit in the county (they are not published as doing so). Vanier's address is in
  London (N5Z 1E6). Lead agency ≠ every service delivered in every township — the same distinction
  the addenda draws about London's own CMSM designation.
- **Dated facts:** documents dated **2025-07**; no future-dated fact.

### L194 Enhanced Specialized Services (ESS) — Regional Support Associates
- **VERDICT:** SHIP-WITH-CORRECTION — **and the most important correction is that RSA's own live
  page does not display the content this row is built on.**
- **Six tests:**
  1. *Entity* — **Regional Support Associates (RSA)**, the region's specialised clinical service
     for adults with an intellectual/developmental disability, **administratively hosted by
     Woodstock Hospital** (its own admin address is `rsaadmin@woodstockhospital.ca`). It also
     operates the **Southern Network of Specialized Care (SNSC)**. PASS.
  2. *URLs* — ⚠ **the register row types NO URL at all.** The page is
     `https://www.regionalsupport.on.ca/enhanced-specialized-services` 200/106,542 b (apex
     `regionalsupport.on.ca` 301s to `www.`); site root 200/131,213 b;
     `regionalsupport.on.ca/sitemap.xml` is a **404 with a 907-byte body**. Type the `www.` form.
     PASS after supplying the URL.
  3. *Catchment* — ⭐ **the register row had none; RSA publishes one.** See below. PASS.
  4. *In-population* — the eligibility prose is real and the finder quoted it accurately. See the
     correction below about where it lives. PASS.
  5. *Contact* — ⚠ **the register row has NO contact and RSA publishes three.** **519-421-4248** ·
     toll-free **1-800-640-4108** · **rsaadmin@woodstockhospital.ca**. PASS after supplying them.
  6. *Currency* — mixed, and better than the finder feared. The ESS page's WordPress `modified` is
     indeed **2023-09-06** (oldest of the RSA pages), but the site footer reads "**© 2026 RSA**",
     `/about` is modified **2026-05-22** and `/case-management-services` **2026-05-11**, and both
     still describe the same service structure. The organisation is plainly current; the ESS page
     is the stale one. PASS.
- **What moved:**
  - ⚠⚠⚠ **THE THREE STREAMS AND THE ELIGIBILITY LIST ARE NOT VISIBLE ON THE LIVE PAGE.** I fetched
    the rendered HTML and it contains **none** of it — no "ESS In-Home", no "Safe Space", no
    "Treatment", no "18 years of age", no "residence to return to". A family visiting the page
    today reads "**The specific type of ESS provided is determined based on a clinical assessment
    of need. There are 3 streams of ESS:**" and then **nothing**, followed by the disclaimer. The
    cause, from the WordPress REST content: the whole section is wrapped in
    **`[vc_row disable_element="yes"]`** — it is switched off in the page builder. A Wayback
    snapshot from **2026-04-18** is the same. So the finder's quotes are **authentic RSA copy read
    out of the CMS, not published copy** — which is why a plain page read cannot reproduce them.
    **Ship the content, but flag it as not currently displayed and confirm the streams by phone
    before telling a family they exist.** This is exactly the "a carried agency's own live page can
    itself be the stale source" trap, in a form no link check would catch.
  - **Two eligibility criteria the finder's list omits**, from the same source: "be exhibiting
    either of the following difficulties: **The individual's current needs have exhausted the
    resources and services of the provider/family/agency/staff** · **There is a need for a
    specialized assessment or treatment not available through other community services**"; and
    "there must be evidence that the individual's existing supports can benefit from ESS and
    **maintain the positive outcomes** developed during the utilization of ESS."
  - ⭐ **The return-home commitment is stronger than "have a residence to return to"**: "In the case
    of Safe Space or Treatment, **there must be a commitment for the person to return to their own
    home or active planning for a more appropriate residence to meet their needs.**" A family
    hoping ESS ends in a permanent placement should hear this.
  - ⭐ **The route is DSO and only DSO, with one named exception.** RSA's FAQ, verbatim:
    "**Developmental Services Ontario (DSO)… provides access to ALL RSA services.** RSA services
    have specific eligibility criterion and the DSO will make referrals where necessary and
    eligible… **The sole exception** to contacting the DSO for access to RSA services is **Dual
    Diagnosis Justice Case Management (DDJCM)**. This program can be accessed by contacting RSA
    directly at rsaadmin@woodstockhospital.ca." London's DSO is **DSO South West Region (operated
    by CSCN)** for all nine municipalities, per `data/geography_crosswalk.csv`.
  - ⭐ **There is a waitlist and RSA says so**: "RSA maintains a **prioritized waitlist** for
    clinical services including behaviour consultation and psychological assessment. Service is
    initiated based on need and clinical capacity… those on the waitlist are encouraged to reach
    out to RSA to advise of any changes to circumstances." Combined with "must already be involved
    with RSA behavioural services", the real answer to "can we get ESS?" is "not before you are an
    RSA behavioural client, and that has a queue."
  - **French-language service on request**, verbatim: "At the time of engagement in RSA services,
    **French language services can be requested and will be accommodated**… RSA services are
    provided in designated French Language communities."
  - **The finder's disclaimer flag is correct and is the row's most important line**, verbatim and
    live on the page today: "**ESS is NOT a crisis service, emergency admission program, a
    long-term treatment program, or a respite program.**" Say it in the same breath as "secure
    living environment, two to four weeks", or the answer does harm.
- **Catchment, per municipality:** ⭐ **published and area-uniform, and the register row had it
  blank.** RSA `/about`, verbatim: "RSA provides specialized services for people who live with an
  intellectual/developmental disability living within **RSA's catchment area – the Sarnia and Essex
  areas to the west, south to Haldimand County, and north to Owen Sound and the Bruce Peninsula**."
  Answering it twice: *City of London family* — **YES**. *Middlesex township family* — **YES, all
  eight**, including Newbury and Southwest Middlesex in the far west. This is one of the few
  genuinely uniform rows in the batch, and the catchment reaches far beyond London-Middlesex.
- **Dated facts:** ESS page `modified` **2023-09-06**; site "© 2026"; `/about` 2026-05-22. Stay
  lengths are durations, not dates — "typically two to four weeks" (In-Home and Safe Space) and
  "typically measured in months" (Treatment) — safe in both windows.

### L084 Day Break (Hutton House) — ⚠ the register row's confidence note belongs to a DIFFERENT organisation
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — **Hutton House Association for Adults with Disabilities**, "a registered charity
     with over 70 years experience", **Registered Charitable #108071861RR0001** (site footer).
     Org domain + CRA registration number. PASS.
  2. *URLs* — `www.huttonhouse.com/respite` 200/1,206,557 b and `www.huttonhouse.com/` 200/942,280 b,
     both read in full today. ⚠ **The register row types no URL.** PASS after supplying them.
  3. *Catchment* — ⭐ **published, first-party, and the register row had it blank.** See below.
     PASS.
  4. *In-population* — ⭐⭐ **the register row's note says "low that it is in scope". That note is
     not about this organisation** (see below), and the eligibility list settles it: "Require **24
     hour care or support due to physical or physical/cognitive/intellectual disability**". Dead
     centre of population. PASS.
  5. *Contact* — **519-472-6381 · hhservices@huttonhouse.com · Hutton House, 654 Wonderland Road
     North, London**; the programme itself is at **140 Ann Street, London**. The page routes you to
     an "**Intake Specialist**" or a contact form. Two addresses — read the label: 654 Wonderland
     Road North is the association, 140 Ann Street is Day Break. PASS.
  6. *Currency* — live site, live waitlist notice, current programme page. PASS.
- **What moved:**
  - ⚠⚠ **THE EXTRACTOR MERGED TWO FINDER BLOCKS.** `L084`'s `already_carried` field reads
    "`grep -i 'hutton'` → 0 hits in both CSVs. **· 0 hits.**" and its confidence note reads "**high
    it exists and serves Middlesex County; low that it is in scope. Verdict: LEAD** — one page
    (`/programs` or a shelter-accessibility page) would settle it either way." **That note is the
    finder's verdict on the WOMEN'S RURAL RESOURCE CENTRE OF STRATHROY & AREA**, the next block in
    `06_snowball.md`, not on Day Break. Reading L084's confidence field as a judgement about Day
    Break would have got this row wrongly rejected. **Day Break's own finder note carries no such
    doubt.** (And the WRRC — 145 Beech Street, Strathroy N7G 1K9, crisis 1-800-265-5390, general
    519-246-1526, "services for individuals and families impacted by violence against women **in
    Middlesex County**", disability hook not found — is a separate lead whose metadata was
    swallowed. It should not be lost.)
  - ⭐⭐ **A five-point eligibility list is published and appears nowhere in the row**, verbatim
    under "How to qualify for our service": "**Must live at home with your family or caregiver ·
    Reside in London or Middlesex County · Require 24 hour care or support due to physical or
    physical/cognitive/intellectual disability · Are not attending high school · Are at least 18
    years of age.**" That closes tests 3 and 4 in one block. Note "**not attending high school**" —
    this is explicitly the *after-school-ends* answer, which is precisely the 18-transition
    question caregivers ask.
  - **The funding mechanics are the operational core and the finder had them right**, verbatim:
    "Day Break is a program that runs **Monday thru Friday 9am to 4pm**. Individuals can attend Day
    Break **up to 20 hours of funding per week through Ontario Health @Home**. **Additional hours
    may be available for a fee** through Hutton House. **Fee for service is offered if space is
    available.** Individuals are **responsible for their own lunch and transportation** to and from
    Hutton House."
  - ⭐ **There IS a waitlist and the page says so twice**: "New to Us - Get Added to the Waitlist!"
    and "Please note that currently, the Day Break Program **has a wait list**." Ship it — a family
    told about a day programme with no mention of the queue will plan around a start date that
    does not exist.
  - **The physical plant is genuinely unusual and worth carrying** because it answers "will they
    take someone with my son's needs": "Two large accessible bathrooms · Open leisure areas ·
    **Lifts and lift tracks throughout** · A computer lab · **Snoezelen room** · **Spa room** ·
    Games and crafts area · Large, open kitchen · Community garden", plus "**its own
    wheelchair-accessible van**" for outings.
  - **The programme content**: fitness/walks, massage, OT and physiotherapy, alternative therapies,
    Snoezelen sensory stimulation; literacy, computers, communication skills, crafts; cooking and
    nutrition, personal care, laundry, personal safety; friendships and peer support, community
    events, bowling, shopping.
- **Catchment, per municipality:** ⭐ **AREA-UNIFORM AND FIRST-PARTY — one of the very few in this
  batch: "Reside in London or Middlesex County."** Answering it twice: *City of London family* —
  **YES**. *Middlesex township family* — **YES, all eight**, stated in the eligibility list itself.
  ⚠ **But the access caveat is severe and must ship with it:** Day Break is at 140 Ann Street in
  downtown London and "**Individuals are responsible for their own… transportation to and from
  Hutton House.**" For a Newbury, North Middlesex or Southwest Middlesex family with no transit,
  eligible and reachable are different questions — and that is the transportation gap the County's
  own material documents. Say both.
- **Dated facts:** none dated. The waitlist is a present-tense fact — phrase as "the programme has
  a waitlist as at 22 August 2026", not "you will wait".

### L071 Home Visiting Program for Infants (HVPI) — ICDP for London-Middlesex, run by CPRI
- **VERDICT:** SHIP-WITH-CORRECTION — **two of the finder's own flagged gaps are refuted; the
  register does publish a phone number.**
- **Six tests:**
  1. *Entity* — **Child Parent Resource Institute (CPRI)**, directly operated by the Government of
     Ontario (MCCSS), as the sponsoring agency of the London ICDP. Two independent authoritative
     places, one governmental: the **OAICD member register** and **ontario.ca**'s own ICDP page.
     PASS.
  2. *URLs* — `www.oaicd.ca/memberdirectory/homevisitingprogramforinfantslondon` 200/16,460 b;
     `www.ontario.ca/page/infant-child-development-program` 200/28,868 b; `www.oaicd.ca/sitemap.xml`
     200/818 b. ⚠ **The finder needed `r.jina.ai` to read both; a plain Chrome-header curl reads
     them fine.** No proxy is required. PASS.
  3. *Catchment* — see below; register-grade and detailed. PASS.
  4. *In-population* — ontario.ca verbatim: "The program serves children **from birth to school
     entry who have a developmental disability and/or risk of developmental delay**. It is
     primarily a **home-based** early intervention program…" and, decisively for a caregiver: "The
     Program works with children based on **functional needs and concerns; a medical diagnosis is
     not required, you do not need a referral from your doctor** to access ICDP services." PASS.
  5. *Contact* — ⚠⚠ **THE FINDER'S GAP IS REFUTED. The register record publishes an address and a
     phone number with an extension**, verbatim: "**Address: 600 Sanatorium Rd., London, ON, N6H
     3W7 · Phone 1: 519-858-2774 ext. 2289 · Fax 1: 519-858-3930**". The row says "**No public
     intake phone number is given in the register record** — this is a real gap for a family, and
     the practical route is the SmartStart Hub line (519-685-8716)." That is wrong; 600 Sanatorium
     Rd is CPRI's own address and the number is in the record's contact block. **Ship
     519-858-2774 ext. 2289 as the programme's published line**, with the SmartStart Hub as a
     secondary door rather than the primary one. PASS.
  6. *Currency* — ⚠ **also better than the row says.** The row records ontario.ca's "Published Time
     2022-09-29". The live page carries **both**: "**Updated: April 15, 2026** · Published:
     September 29, 2022". OAICD footer "© 2025". Currency goes MEDIUM → good. PASS.
- **What moved:**
  - **Contact gap refuted** (test 5) — the most consequential change on the row.
  - **Currency corrected** (test 6) — ontario.ca updated 2026-04-15, not last touched in 2022.
  - ⚠ **A second finder claim I could not reproduce and am flagging rather than repeating.** The row
    says "the register's mailto is **mis-wired** — the visible text is `bob.rabaey@ontario.ca` but
    the `mailto:` target is `michele.mcaffer@ontario.ca`." **On the record as served today the
    `mailto:` target IS `bob.rabaey@ontario.ca` and the string "mcaffer" appears nowhere in the
    HTML (0 occurrences).** Either it has been fixed or the finder read a different record. **Do
    not carry the mis-wiring claim.**
  - **The proxy was unnecessary** (test 2) — worth recording as method, since `r.jina.ai` in the
    chain is an extra failure point and a third-party read of a government page.
  - **The finder's method note is excellent and should survive into the row's provenance**: the
    London entry is titled "**Home Visiting Program for Infants London**" and the word *Middlesex*
    appears only **inside** the record, so a place-name grep of the register returns nothing.
    Enumerate registers; do not grep them.
  - **The local brand is the name a family will see** — "**Home Visiting Program for Infants**",
    not "Infant Child Development Program". Carry both, lead with the local one.
  - **Route confirmed verbatim**: "You can register by contacting an ICDP program near you.
    **Referrals to ICDP can be made by parents, physicians and community agencies.** Check with
    your local program or a **SmartStart Hub**…" and OAICD's structural note that "**ICDPs are
    required partners for the SmartStart Hubs**".
  - **Cost confirmed**: ontario.ca calls it "**a free early child development program**".
  - **Services, from ontario.ca**: assessments to determine needs and connect to resources ·
    information about the child's needs and what that means for home routines · support,
    information and early intervention **within the child's daily environment**, built on the
    family's usual routines · support for positive parent/caregiver-child interaction ·
    collaborative provision of supports with other services.
- **Catchment, per municipality:** **AREA-UNIFORM, and the register names our towns explicitly.**
  Verbatim: "**Area: London, Middlesex, Huron, Perth, Oxford, Elgin Counties**" and "**Includes:**
  Aylmer, Clinton, **Dorchester**, Goderich, Ingersoll, Listowel, **London**, **Parkhill**, Port
  Burwell, St. Mary's, St. Thomas, Stratford, **Strathroy**, Tillsonburg, Vienna, Woodstock,
  Wroxeter". Answering it twice: *City of London family* — **YES**. *Middlesex township family* —
  **YES, all eight**; the "Includes" list names **Dorchester (Thames Centre), Parkhill (North
  Middlesex) and Strathroy (Strathroy-Caradoc)** by name and the "Area" line covers Middlesex
  County entire. ⚠ Six counties — **a different catchment again from TVCC's eight-county Infant
  Hearing footprint (L066) and from RSA's (L194).** Do not harmonise them into one "southwest
  region"; each row's catchment is its own.
- **Dated facts:** ontario.ca **Updated: April 15, 2026 / Published: September 29, 2022** — carry
  the updated date. OAICD "© 2025". Age range **birth to school entry** (not "birth to 6" — that is
  L066's Infant Hearing range; the two differ and both are right for their own programme). No
  future-dated fact.

### L152 LIFE*SPIN Money Smarts — RDSP and benefits guides
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — LIFE*SPIN, **Charity Number 89196 7069 RR0001** (page footer, confirmed). Same body
     as L153. PASS.
  2. *URLs* — `lifespin.org/legal-financial-advice` 200/53,782 b (the Money Smarts RDSP text,
     confirmed verbatim); `lifespin.org/resources` 200/2,419,188 b; `lifespin.org/video-resources`
     200/570,142 b — all three fetched and read today. ⚠ **The RDSP booklet itself is NOT hosted on
     lifespin.org**: the "RDSP Informational Booklet" button points at **Google Drive**
     (`drive.google.com/file/d/1jTDHCoDrIY7LqE6in_iDoDjsbQqlLKBd/view`, 200, title
     "**RDSP BOOK with logo-Aug 1.pdf**"). A third-party host is a durability risk worth recording.
     PASS.
  3. *Catchment* — see below; the finder's grain distinction is right and important. PASS.
  4. *In-population* — verbatim from the page: "**MONEY SMARTS** — LIFE*SPIN Publication on the
     **Registered Disability Savings Plan**. Who can get one, How to get one and What are the
     advantages. It covers the definition of a disability by the CRA and process of getting a RDSP
     **if under the age of 49**. Benefits may include **$1,000 + government matching of up to 3
     times of the contribution** made **without affecting any type of assistance you may be on**."
     PASS.
  5. *Contact* — 519-438-8676 · life@execulink.com · 866A Dundas St, London N5W 2Z7 · mailing P.O.
     Box 2801, London N6A 4H4 · fax 519-438-7983 (see L153). PASS.
  6. *Currency* — guides carry their own vintages: **RDSP Guide 2018 · Assistive Devices Guide 2022
     · ACSD Guide 2023 · Co-Op Housing Guide 2023 · Senior's Benefits Guide 2024**. The finder is
     right to ship the existence and flag the vintage. PASS with the vintage flagged.
- **What moved:**
  - ⭐⭐ **A free service on the SAME page that the row does not mention, and it is the unlock for
    every other item on this row: the Community Volunteer Income Tax Program.** Verbatim:
    "LIFE*SPIN provides **free assistance to file income taxes for low-income individuals, for
    current and past years**… This is part of the Canada Revenue Agency's Community Volunteer
    Income Tax Program (CVITP)." **Back-filing returns is the standard blocker on the DTC, the
    RDSP, the Canada Disability Benefit and the CCB-DTC supplement**, and here is a London agency
    that will do it free for prior years. This is the most consequential addition on the row.
  - ⭐ **A published guide to discretionary benefits for people NOT on OW or ODSP.** From
    `/video-resources`: "**How to Apply for Discretionary Benefits if you are not in receipt of
    Ontario Works or ODSP. Watch in English · Watch in Arabic · Notes for Discretionary Benefits.**"
    That directly contradicts the common assumption that discretionary benefits are OW/ODSP-only,
    and it pairs with L112 and L210 in this batch.
  - **The Assistive Devices guide has a stated purpose that is itself the finding**: "Did you know
    that the government's Assistive Devices Program guide is **over 100 pages** long? Luckily, we
    summarized the basics down to **17 pages**."
  - **A London-specific housing guide the row does not list**: "**Co-Op Housing Guide (2023)** — An
    all-inclusive guide to co-op housing **in London**. Each property includes information on how
    close they are to nearby schools… with contact information."
  - **The ACSD guide's own selling point**: "This guide walks you through applying for ACSD, **with
    QR Codes included**", and it is "**available in English and Arabic**".
  - **Other confirmed videos**: July 2023 Health Benefits Workshop (OHIP, Ontario Works,
    **Exceptional Access Program**, Assistive Devices); October 2023 Utility Assistance 101; the
    disability-benefits video covering "Canada Pension Plan-Disability… the federal **Excise
    Gasoline Tax Refund**, **Disability Tax Credits**, and Benefits for Veterans"; and a June 2022
    workshop on the **Play Your Way** subsidy (L001).
  - ⚠ **The finder's flag on the Excise Gasoline Tax Refund is worth acting on separately** — it is
    a real federal refund for people with a permanent mobility impairment and it surfaces almost
    nowhere. Not this row's job, but log it as a Layer 1 census lead.
  - **The age-49 gate is stated correctly and corroborates the project's own earlier RDSP age-49
    fix** — this is confirmation, not a new finding.
- **Catchment, per municipality:** ⭐ **the finder's distinction is exactly right and is the useful
  answer**: the ORGANISATION is City-of-London-grained, but **the guides are downloads and are not
  geographically gated**. Answering it twice: *City of London family* — **YES** for the guides,
  the workshops and the in-person tax help. *Middlesex township family* — **YES for the guides and
  the videos** (nothing on the download pages restricts them, and the RDSP/ACSD/ADP content is
  provincial and federal law, not London policy); **the in-person appointment and the tax clinic
  are London-based** and the county family travels. So: **for a Middlesex family the answer is the
  guide, not the appointment** — carry the finder's sentence. One exception: the **Co-Op Housing
  Guide is explicitly about London properties** and is of no use in the county.
- **Dated facts:** every guide carries a vintage and they must ship with it — **RDSP Guide 2018**
  (predates several federal changes and must not be presented as current law), Assistive Devices
  2022, ACSD 2023, Co-Op Housing 2023, Senior's Benefits 2024. Phrase as "LIFE*SPIN's RDSP guide,
  published 2018, explains the basics — check current federal limits separately", never as "the
  RDSP rules are…". No future-dated fact.

### L127 London Blizzard Sledge Hockey Club
- **VERDICT:** SHIP-WITH-CORRECTION — **the finder's two open items (cost and first-party contact)
  are both now closed, and there are two financial-access provisions the row does not have.**
- **Six tests:**
  1. *Entity* — London Blizzard Sledge Hockey Club, own Wix domain, home arena named, current
     registration form and a 2027 tournament. ⚠ **No charity registration, no business-registry
     entry and no incorporation evidence found** — it is a community sports club, and the second
     independent witness is TVCC's own resource listing rather than a registry. Ship it as a club,
     not as a registered charity. PASS, thin on test 1.
  2. *URLs* — `www.londonblizzard.com/` 200/1,427,021 b (zero-byte 200 on a `br` request —
     refetched); `/registration` 200/1,977,733 b. ⚠ **`/contact-us` and `/about-us` are 404s with
     2,207-byte bodies** even though both appear in the site nav — the nav links resolve elsewhere.
     Do not type those two. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — verbatim: "Our mission is to make hockey inclusive and accessible to as many
     **physically challenged** individuals as possible", and the registration form asks for
     "**Diagnosis/Disability: CP · Spinal Cord · Spina Bifida · Other**". ⚠ **Physical-disability
     orientation, and the row should say so** — this is not an all-disabilities programme, and the
     brief's "the title is not the filter" trap cuts the other way here. PASS.
  5. *Contact* — ⭐ **first-party contact now captured**: **blizzardtreasurer@gmail.com** (payment
     and e-transfer), plus a "Click here to send us an email" form on every page. ⚠ **There is no
     phone number anywhere on the site.** The finder's **519-432-0258 comes from TVCC's listing and
     I could not confirm it first-party** — ship it flagged, or ship the email and put the number
     in the phone ledger for a call. PASS, thin.
  6. *Currency* — the **2026-2027 Hockey Season Registration Form** is live and open; footer
     "© 2025". PASS.
- **What moved:**
  - ⭐⭐ **THE PRICE, WHICH THE FINDER COULD NOT FIND, IS ON THE REGISTRATION PAGE**: "**Annual
    Season Fee: $500. Early-Bird Price $450. To qualify for the Early Bird price, the $450 must be
    paid in full prior to September 17, 2026.**" Payment by cheque to "London Blizzard Sledge
    Hockey Club" or e-transfer to blizzardtreasurer@gmail.com, and "**Registration is not complete
    until payment has been received.**"
  - ⭐⭐ **TWO FINANCIAL-ACCESS PROVISIONS THE ROW DOES NOT HAVE, AND THEY ARE THE WHOLE POINT FOR A
    LOW-INCOME FAMILY**, verbatim: "**Financial Assistance & Equipment Loans — Need a little help?
    Financial assistance and equipment loans are available to help make registration more
    accessible. Payment Plans: Payment plans can be arranged upon request. Equipment Loans:
    Equipment may be available to borrow for players who require it.**" There are dedicated forms
    for both in the site nav — "FORM - Equipment Loan Agreement" and "FORM - Player Payment Plan
    Request". Sledge equipment is the classic cost barrier and this club lends it.
  - **FOUR programmes, not three divisions**, with published age bands: "**Junior Team (Ages 6-15)
    · Open Division (16+ Recreational/Non-Contact) · Intermediate C Division (16+
    Competitive/Contact) · Intermediate A Division (16+ Competitive/Contact)**." The row's "age 6
    through adulthood" is right; the split at 16 and the contact/non-contact distinction are new.
  - ⚠ **The same transportation clause as Day Break, and the applicant signs it**: "I am aware that
    I am **responsible for arranging my own transportation** to and from all practices, games and
    tournaments." For a county family that is the binding constraint.
  - **A signed Player/Parent Code of Conduct is required for all registrations**, on a separate
    form.
  - **Two consent checkboxes on the form** worth knowing before signing: permission to be
    photographed/videotaped for Blizzard promotions, and permission to give your phone number and
    email to other team players.
- **Catchment, per municipality:** **no residency test is published at all** — the only geographic
  fact is the venue: "**Home Arena: Western Fair Sports Centre, 865 Florence Street, London, ON**."
  Answering it twice: *City of London family* — **YES**. *Middlesex township family* — **YES on
  eligibility (nothing excludes them) but every practice, game and tournament is in London and
  transport is the family's own responsibility by signed declaration.** Sledge hockey draws
  regionally by nature; write it as "open to anyone who can get to Western Fair", not as "London
  only" and not as "serves Middlesex".
- **Dated facts — two, and both are future-dated as at 2026-08-22:**
  - **"To qualify for the Early Bird price, the $450 must be paid in full prior to 17 September
    2026."** Phrase as "the season fee is $500, or $450 if paid in full before 17 September 2026" —
    true both before and after that date, unlike "early bird ends September 17".
  - **"London Blizzard 21st Anniversary Tournament: 29–31 January 2027"** (the site writes "21th").
    Phrase as "the club's anniversary tournament runs 29–31 January 2027", not "is coming up".

### L129 TVCC Dental Funding clinic
- **VERDICT:** SHIP-WITH-CORRECTION (minor — this row is close to right as written)
- **Six tests:**
  1. *Entity* — Thames Valley Children's Centre, the region's MCCSS-funded children's treatment
     centre. PASS.
  2. *URLs* — `www.tvcc.on.ca/program/dental-funding` 200/32,048 b (zero-byte 200 on a `br`
     request; refetched). The page links a "**Funding Guide**" and an "**Intake & Referrals**"
     child page. ⚠ **Two neighbouring TVCC child URLs in this batch are broken and worth recording
     as method**: `tvcc.on.ca/resource/abs-locations` is a **25,288-byte 403** and
     `tvcc.on.ca/tyketalk/service-provider-agencies` is a **28,031-byte 404**. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — verbatim: "**Assessment of eligibility for funding for dental services for
     CLP, craniofacial anomalies, congenital oral defects and acquired facial/oral defects.**" The
     gate is the diagnosis itself. The clinic team, verbatim: "**Dental Specialists: Paediatric
     Dentist and Orthodontist. TVCC Staff: Clinic Assistant.**" PASS.
  5. *Contact* — **clinic@tvcc.on.ca · 519-685-8700 Ext 54086**, both from the page. ⚠ **The email
     is obfuscated on the page as `clinic [at] tvcc.on.ca (clinic[at]tvcc[dot]on[dot]ca)`** — a
     scraper reading rendered text records the bracketed form. Decode it. PASS.
  6. *Currency* — the page carries no date; currency rests on the live site and sitemap. MEDIUM, as
     the finder said. PASS, thin.
- **What moved:** the least of any row in this batch — the finder's quotes are verbatim-correct.
  Three additions:
  - **The clinic is multi-disciplinary and a family may see only part of the team**, verbatim:
    "Clients and their families **may see some or all of the Clinic team in one visit. This depends
    on their needs, priorities and the availability of the team members.** Other disciplines (for
    example **Social Worker or Speech Language Pathologist**) may also be available to act as a
    resource to clients, families and community service providers." The social-work access is the
    part a caregiver would want to know.
  - **The page links a "Funding Guide" and sits alongside a "Cleft Lip and Palate (CLP)" programme
    page** — the CLP clinic is the clinical service, this is the *funding assessment* attached to
    it. Keep them distinct; the row's name is right.
  - **Referral gate confirmed and it is the most important operational line**: "**A doctor, dentist
    or orthodontist referral is required for this clinic**" — not parent-initiated, exactly as the
    row says.
- **Catchment, per municipality:** verbatim: "Specialty Clinic Services are available for clients
  and families in Southwestern Ontario in the following counties: **Middlesex, Elgin, Oxford,
  Perth, Huron, Bruce, Grey, Essex, Kent and Lambton**." **Ten counties — a SIXTH distinct
  catchment in this batch**, different again from TVCC's own eight-county Infant Hearing footprint
  (L066), from RSA's (L194) and from HVPI's six (L071). Answering it twice: *City of London family*
  — **YES**; London is the separated city inside the Middlesex census division and TVCC is
  headquartered there (779 Base Line Road East). *Middlesex township family* — **YES, all eight**,
  under "Middlesex". Area-uniform. ⚠ Do not merge this catchment with L066's — the same
  organisation publishes different service areas for different clinics, which is the addenda's
  "catchment is per-ARM, not per-organisation" rule showing up inside TVCC.
- **Dated facts:** none on the page — that is the row's currency weakness and it is honestly
  labelled.

### L027 "Can I Play, Too?" / "Play It Forward" — **Municipality of Strathroy-Caradoc**
- **VERDICT:** SHIP-WITH-CORRECTION — **the rate contradiction the finder could not settle is now
  quoted from BOTH sides, and it is a genuine source disagreement, not a misreading.**
- **Six tests:**
  1. *Entity* — Municipality of Strathroy-Caradoc, Community Services Department. Municipal
     government. ⭐ **Co-funded, and the row does not say so**: the form's own words — "The
     Municipality of Strathroy-Caradoc **with the assistance of the County of Middlesex and the
     Dairy Farmers of Ontario**, offers two subsidy programs known as 'Can I Play, Too?' and 'Play
     It Forward'." PASS.
  2. *URLs* — subsidy page `strathroy-caradoc.ca/recreation-community-culture/recreation-day-camps-
     and-aquatics/subsidy-program-s/` 200/75,103 b; application PDF
     `…/media/e05lp25e/can-i-play-too-play-it-forward-form-updated-january-31-2020.pdf`
     200/455,179 b, 3 pp, extracted (⚠ zero-byte 200 on a `br` request — refetched); Documents &
     Forms index 200/83,439 b. All live and each read. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — ⚠ **the finder's classification is right and I endorse it: NO
     disability-keyed test.** The test is financial — "whose financial situation creates barriers
     that limit children, in their care, from participating in community sports and recreation
     programs". The ODSP hook is only in the proof-of-income list ("recent pay stub, Ontario Works,
     **ODSP**, T4, etc."). **Income-based with an explicit ODSP hook = includable under the
     disability-relevance rule, but the row must not imply a disability test.** PASS as
     income-based.
  5. *Contact* — **Community Services, Recreation, 52 Frank Street, Strathroy ON N7G 2R4 ·
     519-245-1105 · recreation@strathroy-caradoc.ca** (page footer); the PDF gives
     **519-245-1105 ext. 245** and **plattimore@strathroy-caradoc.ca**; main municipal line
     **519-245-1070**, fax 519-245-6353. PASS.
  6. *Currency* — the subsidy page is live on the municipality's current Govstack CMS in August
     2026 and is a permanent nav item; the 2020 form is the only one in the municipality's own
     Documents & Forms index. PASS.
- **What moved:**
  - ⭐⭐ **THE RATE CONTRADICTION, SETTLED AS A CONTRADICTION — both sides quoted.**
    - **Live web page (current CMS):** "With the assistance of the County of Middlesex, the 'Can I
      Play Too?' Program supports programs offered in Strathroy-Caradoc by paying **up to 50% of
      registration costs** for children of families in financial need." **No dollar cap given.**
    - **Application form, "Updated January 31, 2020":** "What Costs Are Covered? 1. **Up to a
      maximum of 75%** of the sport or recreational program registration. 2. **Maximum subsidy per
      child is $500.00 per year.** 3. **Maximum subsidy per family is $1,000.00 per year.** 4.
      **Proof of Registration Cost Required (Copy of Invoice).**"
    - These cannot both be operative. The newer, municipally-maintained surface says 50%; the older
      form says 75% with caps. **Ship the conservative figure with both cited**: "the municipality's
      current page says up to 50% of registration; its application form (last updated January 2020)
      says up to 75%, capped at $500 per child and $1,000 per family per year — ask when you
      apply." Do **not** publish 75% as the entitlement and do not silently drop the caps.
  - **Five exclusions, verbatim and not in the row's cost field**: "**Uniforms, not included in
    registration · Equipment · Volunteer Fees · Fundraising Items · Travel Costs.**"
  - **The refund clause is a real risk to a family** and the row has it, but the mechanism matters:
    "If a child does not participate or **drops out** of the funded sports or recreation program,
    the municipality will expect a **full or pro-rated refund** of the program, **paid on behalf of
    the funded recipient**. Returned funds will be reinstated to the 'Can I Play, Too?' program."
  - **Process facts confirmed**: applications with proof of income go to the Community Services
    Department; "**Applicants will be notified of acceptance or denial, for all submissions**";
    "the cheque(s) are issued **directly to the service provider**"; "**INCOMPLETE APPLICATIONS
    WILL NOT BE CONSIDERED**"; "Application forms are to be given **directly to the Director of
    Community Services, or designate**"; information is handled under **MFIPPA**.
  - ⚠ **This row is NOT a duplicate of L026.** Same programme name, **different municipality,
    different money, different form, different office.** See L026.
- **Catchment, per municipality:** **Strathroy-Caradoc ONLY**, stated twice on the form: "families
  whom **reside within the boundaries of Strathroy-Caradoc**" and "families who reside in the
  boundaries of Strathroy-Caradoc". Programme scope is separately narrowed: "The emphasis will be
  placed on supporting programs offered in Strathroy-Caradoc **but exceptions may be made at the
  department's discretion**." Answering it twice: *City of London family* — **NO.** *Middlesex
  township family* — **YES for Strathroy-Caradoc only; NO for the other seven.** ⚠ **The County of
  Middlesex co-funds it but does not open it up** — county money, municipal gate. That is a
  structural pattern worth carrying: **each Middlesex lower-tier runs its own County-assisted
  recreation subsidy, and they are not interchangeable.**
- **Dated facts:** the form is stamped "**Updated January 31, 2020**" in its own filename and
  header path. That vintage is the reason to distrust its 75%/$500/$1,000 figures against the live
  page's 50%. No future-dated fact.

### L026 ★ "Can I Play, Too?" / "Play It Forward" — **Municipality of Southwest Middlesex**
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **and it must NOT be merged with L027: two municipalities,
  two different programmes, same name.**
- **Six tests:**
  1. *Entity* — Municipality of Southwest Middlesex. Municipal government; PDF letterhead
     "MUNICIPALITY OF SOUTHWEST MIDDLESEX, **153 McKellar Street, Glencoe, ON N0L 1M0 •
     519-287-2015**". PASS.
  2. *URLs* — `southwestmiddlesex.ca/recreation` 200/15,306 b; document page
     `/documents/can-i-play-too-application` 200/10,147 b; the PDF
     `/sites/default/files/2023-04/Can%20I%20Play%20Too%20-%20Application%202023.pdf` 200/192,650 b,
     2 pp, extracted. All live. ⚠ **The finder's warning is right and I reproduced it**: the
     document-page URL serves HTML, not the PDF — fetching it as a PDF fails on the header. The
     real file is under `/sites/default/files/2023-04/`. PASS.
  3. *Catchment* — see below; the internal contradiction is real. PASS.
  4. *In-population* — ⚠ **NO disability test**, exactly as the finder says. Income-based, assessed
     against a threshold: "Please note that the **Low Income Threshold Table** will be used to
     determine financial need." The ODSP contact point is in the income form: "**OTHER MONTHLY
     INCOME** (include rent, alimony, child support, **Disability benefits**, E.I., Ontario Works
     or **Ontario Disability Support Program** and all other income sources other than
     employment)". Includable as income-based-with-an-ODSP-hook; do not imply a disability test.
     PASS.
  5. *Contact* — **153 McKellar Street, Glencoe ON N0L 1M0 · 519-287-2015 ·
     treasurer@southwestmiddlesex.ca**; the form is returned "**TO THE ATTENTION OF THE DIRECTOR OF
     OPERATIONS**". Both the letterhead details and the email are first-party. PASS.
  6. *Currency* — the recreation page is live in August 2026 and says "**Apply today for available
     funds!**" (confirmed in the raw page source); the form is "**Can I Play Too - Application
     2023**" under a `2023-04` path. PASS.
- **What moved:**
  - ⚠⚠ **L026 AND L027 ARE NOT DUPLICATES AND MUST NOT BE MERGED.** Same programme name, two
    different municipalities, and **the money is materially different**:
    - **Southwest Middlesex (L026):** "generally covers **50% of the recreational program's
      registration costs to a maximum subsidy of $300.00 per child or $900.00 per family per
      year**."
    - **Strathroy-Caradoc (L027):** page says up to **50%** with no cap; 2020 form says up to
      **75%**, **$500 per child**, **$1,000 per family**.
    A family that reads one and applies to the other gets the wrong answer twice over.
  - ⭐ **The programme is narrower than its name — the finder found this and it is the sharpest
    catch on the row.** Statement of Eligibility, verbatim: assists participation "in community
    recreation programs, **namely basketball, hockey and soccer**." **An adapted, therapeutic or
    sensory recreation programme is not named**, which is exactly the kind a disabled child is
    likely to be in. The intro says the programme "is **open to all recreational programs**" — a
    second internal contradiction. Tell a family: apply, and say what the programme is.
  - **The second, stackable stream is real**, from the office-use box: "**Play it Forward Amount
    (up to 35% of basketball, soccer and hockey)**" — so the two named schemes can layer.
  - **Discretion is reserved, in both the form and the web page**: "The Municipality of Southwest
    Middlesex reserves the right to **fund any amount of the subsidy request or to deny said
    request.**"
  - **Route confirmed on the live page**: "Please complete the application and submit it to the
    municipal office **in person or by emailing treasurer@southwestmiddlesex.ca**", and the cheque
    is made payable to the sport organisation — **paid to the provider, not the family**, the same
    as Strathroy-Caradoc.
  - **The form asks for the child's birth date and the cheque payee up front**, so the family needs
    the organisation's details before applying.
  - Minor currency note: the same `/recreation` page still advertises a volleyball league whose
    "**Winter program begins January 2026**" — a past date on a live page. The subsidy text is the
    current part; do not read the page as wholly fresh.
- **Catchment, per municipality:** ⚠ **the document contradicts itself and the finder caught it.**
  Both sides, verbatim:
  - Intro: "The 'Can I Play Too?' program has been established to support **families in Middlesex
    County** to enable the participation of children in community recreation programs. This program
    is open to all recreational programs however the emphasis will be placed on supporting programs
    offered in the **Municipality of Southwest Middlesex**."
  - Statement of Eligibility: "This subsidy program is intended to assist **children from the
    Municipality of Southwest Middlesex families** whose financial situation limit a child's
    ability to participate…"
  Answering it twice: *City of London family* — **NO** (London is not in Middlesex County for this
  purpose and is not Southwest Middlesex on either reading). *Middlesex township family* —
  **YES for Southwest Middlesex; UNSETTLED for the other seven** — the intro invites them, the
  eligibility statement excludes them. The finder's instruction is the right one and I repeat it:
  **apply if you are in Southwest Middlesex; ask if you are elsewhere in the County.** ⚠ And note
  the same County-assists-the-lower-tier pattern as L027 — the County's money moves through
  municipal gates, so "Middlesex County" in an intro paragraph is a funder statement, not a
  catchment.
- **Dated facts:** form titled "Can I Play Too - Application **2023**" under a `2023-04` path;
  recreation page live August 2026. No future-dated fact.

### L142 TVCC — Strathroy site (Thames Valley Children's Centre)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Thames Valley Children's Centre, MCCSS-funded children's treatment centre; the
     Strathroy site is listed on TVCC's own `/maps-and-directions`. PASS.
  2. *URLs* — `tvcc.on.ca/maps-and-directions` 200/34,697 b (address and phone confirmed today);
     `tvcc.on.ca/` 200/35,816 b; `tvcc.on.ca/tyketalk` 200/34,163 b. ⚠ The finder's two broken legs
     are reproduced exactly: `tvcc.on.ca/resource/abs-locations` **403 / 25,288 b** (Drupal
     unpublished) and `tvcc.on.ca/tyketalk/service-provider-agencies` **404 / 28,031 b**. **The
     finder's instruction is right and I endorse it: do NOT store a per-site URL — TVCC publishes
     none. Store `/maps-and-directions`.** PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — children and youth with physical, behavioural, communication or
     developmental needs; the Strathroy-specific offer is early childhood speech, language and
     feeding/swallowing assessment and therapy. PASS.
  5. *Contact* — ⭐ **re-confirmed on the live page today, in TVCC's own site list: "Strathroy —
     114 Albert St. Strathroy ON N7G 1V5 — Phone: 519.245.0999."** Head office London-South,
     779 Base Line Road East, London N6C 5Y6, 519.685.8700 / 1.866.590.8822. PASS.
  6. *Currency* — live site list; referral forms dated 2026.07.06; org chart June 2026; annual
     report 2024-25. PASS.
- **What moved:**
  - ⭐ **A free, parent-initiated offer sits in TVCC's site-wide banner and appears in no row in
    this batch**, verbatim: "**Book a free 'Talk With Me' consultation for parents/caregivers of
    children/youth with autism.**" That is exactly the unasked-for thing a caregiver should be told
    about, and it is on every TVCC page.
  - ⚠ **THERE ARE TWO LONDON SITES AND THE BATCH ONLY KNOWS ONE.** TVCC's list: "**London - South**
    779 Base Line Road East, London ON N6C 5Y6, 519.685.8700 / 1.866.590.8822" **and** "**London -
    North** 745 Fanshawe Park Road West, Unit 4, London, ON N6G 5B4, **519.930.2533**". Every other
    TVCC row in this batch (L066, L129) carries only Base Line Road. A north-London family has a
    closer site and a different number.
  - **The full site network, for catchment reasoning**: London-South, London-North, Chatham-Kent
    (Chatham), Owen Sound, St. Thomas, Sarnia, Stratford, **Strathroy**, Windsor — nine sites.
  - **Two practical access facts from the same banner**: "All TVCC sites are **NUT, LATEX, and
    FRAGRANCE-FREE** facilities" and a **self-screening requirement** before attending. Both matter
    to a family planning a visit.
  - **Route confirmed**: TVCC referral form (family, or community professional with consent), live
    at `/sites/default/files/Referrals/TVCC_Family_and_Community_Referral_Form-2026.07.06_website.pdf`
    and the physicians' variant; tykeTALK intake **519-663-0273 / 1-877-818-8255**; ABS
    **1-866-590-8822 press 1**. **Family self-referral is permitted** — say so, because most
    children's services in this batch are professional-gated.
  - **Cost confirmed**: "**Free** — services are covered by the Ministry of Children, Community and
    Social Services."
- **Catchment, per municipality:** **the SITE is in Strathroy-Caradoc; the SERVICE AREA is wider,
  and the two must not be conflated.** The tykeTALK record for this site says "Area Served:
  **Middlesex County**"; the org chart puts Early Years OT/PT across "Middlesex, Elgin, Strathroy,
  Huron, Perth, Grey and Bruce Counties"; org-wide TVCC serves "all 10 counties of South-Western
  Ontario". Answering it twice: *City of London family* — **served by TVCC, but at the London
  sites, not this one.** *Middlesex township family* — **YES; this is the staffed TVCC door in the
  county**, and for Strathroy-Caradoc, Adelaide-Metcalfe, Southwest Middlesex and Newbury it is
  materially closer than Base Line Road. ⚠ **This is a per-ARM catchment, exactly as the addenda
  warns** — TVCC publishes at least three different service areas in this batch (L066 eight
  counties, L129 ten counties, this site Middlesex County). Do not harmonise.
- **Dated facts:** referral forms **2026.07.06**; org chart **June 2026**; healthline TVCC record
  "Updated January 22, 2026"; Annual Report 2024-25 notes "relocating to a new office in Strathroy"
  — phrase that as "TVCC reported relocating its Strathroy office in 2024-25; the current address
  is 114 Albert St", not as a pending move. Accreditation Canada **Exemplary Standing**, survey
  May 2023.

### L018 Middlesex County and Local Municipal Partners Joint Multi-Year Accessibility Plan 2022–2027
- **VERDICT:** SHIP-WITH-CORRECTION — **the annual-report URL is three cycles stale and must be
  repointed.**
- **Six tests:**
  1. *Entity* — County of Middlesex plus its eight Local Municipal Partners, advised by the
     Middlesex Accessibility Advisory Committee (MAAC). Statutory AODA instrument. PASS.
  2. *URLs* — the plan PDF loads from two hosts and **they are byte-identical (894,671 b, 57 pp)**:
     the Strathroy-Caradoc Govstack CDN copy and `middlesex.ca/media/762/download?attachment`. I
     extracted and read it. `strathroy-caradoc.ca/city-hall/accessibility/` 200/104,530 b.
     `middlesex.ca/media/763/download?attachment` 200/263,055 b, 9 pp — ⚠ **this is the Joint
     Annual Accessibility Status Report for 2021**, "the **sixth** Joint Annual Accessibility Status
     Report update". PASS with the repoint below.
  3. *Catchment* — see below; **fully resolved.** PASS.
  4. *In-population* — the plan's own commitments are the family-facing entitlements and the
     finder quoted them correctly; two more below. PASS.
  5. *Contact* — from the plan's Contact Information section, verbatim: "Phone: **519-631-1460
     x 167** · Fax: **519-633-7785** · Mail: **Sarah Savoie, Accessibility Coordinator**, Middlesex
     County Administration Offices, **399 Ridout Street North, London, ON, N6A 2P1** · Email:
     **ssavoie@middlesex.ca**." ⚠ **These are 2022 artifacts. The County's live accessibility page
     publishes NO coordinator name, number or email** — only the general County line 519-434-7321.
     **Do not ship a named staffer from a four-year-old PDF without re-confirming** (same rule
     applied to VON in L076). Ship the role and the feedback form; put the name in the phone
     ledger to verify. PASS with the caveat.
  6. *Currency* — plan term **2022–2027**, still in force. PASS.
- **What moved:**
  - ⚠⚠ **REPOINT THE STATUS REPORT.** The row types `middlesex.ca/media/763` = the **2021** report.
    The County's live accessibility page lists, today: "Joint Annual Accessibility Status Report
    **2022** · **2023** · **2024** · **2025**", plus "Middlesex County **2023** Accessibility
    Compliance Report" and "Middlesex County **2025** Accessibility Compliance Report". Point at
    the 2025 report, or at the accessibility page itself.
  - ⭐ **A NEW, MISSING PARENT URL: `middlesex.ca/living-here/accessibility` (200/109,056 b)** is the
    County's live accessibility landing page and carries the whole document set plus the feedback
    routes. The row types only the Strathroy-Caradoc page as parent.
  - ⭐⭐ **The plan independently corroborates L036's support-person free fare, from a second
    source**, verbatim: "**Middlesex County Connect offers ride free of charge to support persons
    accompanying a person with a disability who has a need for a support person**" and "Permit
    riders to have services animals or support persons **at no additional cost**". Two witnesses,
    two backends.
  - ⭐ **A capacity constraint on County Connect that appears nowhere else**, verbatim: "**Each of
    the two busses are wheelchair accessible with high floor ramp access, with 2 wheelchair seats
    per bus, and is AODA compliant**", the service "is contracted out to **Voyago**", "**Service
    animals are welcome on all busses**", and "In cases where the bus stop is temporarily
    inaccessible, riders can board or exit" elsewhere. **Two buses, two wheelchair seats each** is
    the real constraint behind L036's "the passes do not guarantee entry on the bus".
  - **Two more entitlements from the County's live page**: "**Allow people with disabilities to use
    their own personal assistive devices** to obtain, use or benefit from the services offered by
    the County", and the four fields a Notice of Disruption must carry — "Type of Disruption ·
    Reason for Disruption · **Disruption Duration** · **Alternate Facilities/Services** · Contact
    Information".
  - **The feedback route is two-channel**: an "Online Accessible Feedback Form" **or** a
    "printable accessible feedback form" to mail or fax — the printable route matters for someone
    who cannot use the web form.
  - **MAAC's own composition is a finding**: the committee includes people "involved in a
    disability related profession or **caregiver for a person with a disability**", and — verbatim
    — "Advisory Committee's are only required for municipalities with a population of 10,000 or
    more; however, Middlesex County and its Local Municipal Partners decided to form a committee to
    include **all municipalities across the County regardless of population size**." So Newbury
    (pop. ~450) has a seat it is not legally owed.
- **Catchment, per municipality:** ⭐ **ALL EIGHT, and the plan settles the open question by naming
  them.** Verbatim: "Participating municipalities include: **County of Middlesex, Municipality of
  Adelaide Metcalfe, Municipality of Lucan Biddulph, Municipality of Middlesex Centre, Municipality
  of North Middlesex, Municipality of Southwest Middlesex, Municipality of Strathroy-Caradoc,
  Municipality of Thames Centre and the Village of Newbury.**" Each has its own named section (TOC:
  County p.14, Middlesex Centre p.21, North Middlesex p.26, Southwest Middlesex p.30,
  Strathroy-Caradoc p.34, Thames Centre p.39, Adelaide Metcalfe p.45, Lucan Biddulph p.49,
  **Village of Newbury p.52**), and municipal addresses are printed (e.g. **Adelaide Metcalfe, 2340
  Egremont Drive – RR #5, Strathroy**; **Lucan Biddulph, 270 Main Street, Lucan N0M 2J0**;
  **Newbury, 22910 Hagerty Road, PO Box 130, Newbury N0L 1Z0**). Answering it twice: *City of
  London family* — **NO.** London is not a party to this plan; the City has its own AODA plan and
  its own accessibility@london.ca (see L005). *Middlesex township family* — **YES, all eight**, and
  the entitlement is the same in Newbury as in Strathroy.
- **Dated facts:** plan term **2022–2027** — phrase as "the current joint plan runs to 2027", not
  "expires 2027". The AODA's own "accessible by **2025**" target is quoted inside the plan and has
  now passed — do not repeat it as a forward-looking promise. Status reports run 2022–2025; the
  compliance reports are 2023 and 2025.

### L080 Middlesex EarlyON
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **Autism Connections is a PLANNED programme in a board
  report, not a confirmed running one.**
- **Six tests:**
  1. *Entity* — **Middlesex County Library**, operating the County's EarlyON Child and Family
     Centre programme. Upper-tier municipal service, reported to the Library Board. PASS.
  2. *URLs* — `pub-middlesexcounty.escribemeetings.com/FileStream.ashx?DocumentId=18227`
     200/**6,389,643 b**, 46 pp, extracted and read: "Agenda – FullPackage Library Board_May26_2026",
     containing the EarlyON Quarter 1 2026 report and the May 2026 programme calendar. ⚠ **This is
     a meeting agenda, not a service page** — the family-facing surfaces are
     `library.middlesex.ca/events` and `library.middlesex.ca/locations`, which the row cites but
     does not type. **Type those as the row's URLs and keep the eScribe document as evidence.**
     PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — the disability content is real and quoted accurately: Autism Connections,
     Check & Connect developmental screening, M.I.friends emotional self-regulation, Little Sensory
     Seekers, and standing TVCC/tykeTALK partner clinics. PASS.
  5. *Contact* — ⚠ **none in the row and none in the report** beyond the library system. Use
     `library.middlesex.ca` branch contacts and the County line 519-434-7321. PASS, thin.
  6. *Currency* — Q1-2026 report tabled **2026-05-26**. PASS as of May 2026; see the dated-facts
     caution.
- **What moved:**
  - ⚠⚠ **"AUTISM CONNECTIONS" IS FUTURE TENSE IN THE SOURCE.** Verbatim: "Autism Connections **is**
    an EarlyON drop-in program specifically designed for children under six… The program **will be
    co-facilitated** with a Family and Community Consultant from TVCC's Autism & Behavioural
    Services. **This new initiative is designed to**…" — and it appears in the report's **Quarter 2
    preview** section, alongside "**Starting in May**, we welcome Mike Masse and his Planting Seeds
    program". So as at **22 August 2026** this is a programme announced in a May board report, and
    **I have not confirmed it is running.** The row presents it as live. **Check
    `library.middlesex.ca/events` before telling a family it exists** — a parent of an autistic
    four-year-old sent to a drop-in that never started is the exact harm the brief describes.
  - ⭐ **A borrowable-kit programme the row does not have**: "A total of **26 families borrowed the
    Ready Set Learn kit**, and another **32 families borrowed the Social Emotional Learning for
    Families kit**." Take-home kits are a real answer for a family that cannot get to a session.
  - ⭐ **Evening and weekend programming, County-Council-funded**: "a total of **24 evening or
    weekend programs** have been offered between January and March, resulting in 195 child visits",
    made possible by "funding from County Council" which also paid for "a part-time EarlyON
    Facilitator, as well as an extension of hours for our existing casual" staff. For a working
    caregiver that is the difference between using EarlyON and not.
  - **Kinder Connect includes screening and the row does not say so**: "monthly drop-in… ask
    questions, and **access early developmental screenings**", running since January in **six**
    locations — **Strathroy, Ilderton, Lucan, River Heights (Dorchester), Glencoe, Parkhill**.
  - **Ready Set Learn's shape**: "**six bi-weekly sessions**", registered not drop-in, **43
    families across four locations: Strathroy, Ilderton, Komoka, Dorchester**.
  - **Virtual programming with named specialists** — TykeTALK SLP (January), a Vanier Child &
    Family Therapist on attachment (March), a Four Counties Family Health Team dietitian on infant
    nutrition (March). Only **25 caregivers** participated, so this is small.
  - **The sensory programmes have a schedule**: "In April, we launched the **Sensory Seeker**
    program in Strathroy… Due to the program's success, Sensory Seeker will be offered again in
    **June, August, and October**"; and "Our **Little Sensory Seekers** program, featuring the
    **Sensory Light Room**… We welcomed **160 children and 143 caregivers**… we look forward to
    welcoming more families… **in June**." An August offering is therefore plausibly running now —
    but confirm, do not assert.
  - **Check & Connect is confirmed verbatim**, including the referral destinations: "**160
    developmental screens were completed. Additionally, 12 referrals were made** to various
    specialized services, including **TVCC, Vanier, Tyke Talk, Family Provider, and the MI Friends
    program**", and the clinics "take place **during regularly scheduled Play & Learn and Baby
    Time programs**" — i.e. you do not book a screening, you turn up to a normal session.
  - **The standing partner list is confirmed verbatim** (TykeTALK speech and language · London
    Health Sciences car-seat safety · **TVCC occupational therapy** · **TVCC physiotherapy** ·
    Middlesex-London Health Unit oral health · **TVCC Autism & Behavioural Services** · West Elgin
    Community Health Centre infant care).
  - **Scale, for calibration**: Q1 2026 served **1,697 children and 1,322 caregivers** (3,019
    unique individuals), 6,139 visits.
- **Catchment, per municipality:** **County of Middlesex only, and not all of it.** Named sites:
  **Strathroy** (Strathroy-Caradoc) · **Glencoe** (Southwest Middlesex) · **Parkhill** (North
  Middlesex) · **Lucan** (Lucan Biddulph) · **Ilderton** and **Komoka** (Middlesex Centre) ·
  **Dorchester** and **River Heights** (Thames Centre). That is **eight sites across six
  municipalities**. Answering it twice: *City of London family* — **NO**; London runs its own
  EarlyON centres, this is the County's programme. *Middlesex township family* — **YES for six of
  eight; Adelaide-Metcalfe and Newbury have NO site** and their families travel (Adelaide-Metcalfe
  to Strathroy, Newbury to Glencoe). ⚠ **Two of the eight site names are the same municipality
  twice** (Ilderton/Komoka = Middlesex Centre; Dorchester/River Heights = Thames Centre) — do not
  read eight sites as eight municipalities.
- **Dated facts:** the report is **Q1 2026, tabled 2026-05-26**, with a Q2 preview. Everything in
  the preview — Autism Connections, Planting Seeds — must be phrased as "announced for Quarter 2
  2026; confirm on the library's events calendar", never as running. Sensory Seeker's stated
  cadence is "again in **June, August, and October**". Earlier report editions for trend:
  DocumentIds 17647 (2026-03-24), 15249/15269/15021 (2025-05-27), 9774 (2023-09-26), 6314
  (2022-09-27).

### L172 Four Counties Health Services — Adult Day Away Program (Newbury)
- **VERDICT:** SHIP-WITH-CORRECTION — **corroboration upgraded from one index to two backends, and
  the hours and a second fee are new.**
- **Six tests:**
  1. *Entity* — **Four Counties Health Services**, a site of the **Middlesex Hospital Alliance**
     (the other being Strathroy Middlesex General Hospital). ⭐ **Corroboration is NOT
     single-backend**: the `southwesthealthline.ca` record (200/70,217 b, 5-digit id 11125 =
     healthline family) **and** the hospital's own `mhalliance.on.ca/service/outreach-programs/`
     (200/284,353 b), which describes the same programme in its own words. PASS.
  2. *URLs* — ⚠ **the healthline record's own Website field is `www.mhalliance.on.ca/service/
     outreach-programs/` and the row does not carry it.** ⚠ **`mha.tvh.ca` — the domain in the
     coordinator's email — does NOT resolve as a website** (DNS failure on `www.mha.tvh.ca` and
     `mha.tvh.ca`); it is a mail domain only. Do not type it. PASS after adding the MHA URL.
  3. *Catchment* — see below; **this row is where the Newbury/Erie St. Clair split bites.** PASS
     with a flag.
  4. *In-population* — "**Older adults and adults with disabilities, who need physical, social, or
     emotional supports**"; mixed population, in scope but not disability-only, exactly as the
     finder says. Service description: "social, recreational, and therapeutic activities… in a
     group setting for part of the day * helps to support family caregivers who provide day-to-day
     care… **caregivers are given respite**, support information and appropriate agency referral".
     PASS.
  5. *Contact* — **519-693-4441 ext 2443** (ext 2478 for the parent Community Support Services);
     coordinator **Amanda Starling, amanda.starling@mha.tvh.ca**; **1824 Concession Dr, Newbury ON
     N0L 1Z0** (mailing RR 3 Newbury; intersection Middlesex County St 14 & County St 11);
     **Wheelchair Accessible**. ⚠ **Read the label on the fax: 519-693-1202 is "(Health Records)"**,
     not an intake fax. PASS.
  6. *Currency* — healthline record "last completely updated on **October 21, 2025**"; MHA's own
     site is live with news dated **15 July 2026**. PASS.
- **What moved:**
  - ⭐⭐ **THE HOURS, WHICH THE ROW DOES NOT HAVE AND WHICH DECIDE WHETHER IT IS USEFUL.** Both
    sources agree: healthline "Hours — Service: **Wed 10am-3pm · Thu 10am-3pm**"; MHA "The Adult
    Day Program **(FCHS Site only) operates on Wednesdays and Thursdays, from 10am – 3pm**." **Two
    days a week, five hours a day.** A caregiver planning respite around a five-day work week needs
    this in the first sentence.
  - ⭐⭐ **THE WHIRLPOOL FEE HAS A NUMBER AND IT IS NOT SMALL.** The row says "Whirlpool bath
    available for an additional fee". MHA's own page: "includes hot lunch, **whirlpool bath (for an
    additional fee of $35)**, health checks, crafts, activities, music and guest speakers. Cost is
    just $13 per day." **$13/day plus $35 for the bath** is a different proposition from "$13 per
    day * additional fee".
  - **What the $13 buys, from MHA**: "**hot lunch**, whirlpool bath…, **health checks**, crafts,
    activities, music and guest speakers." The healthline record adds "Hot meals with supervision".
  - ⭐ **A SECOND PROGRAMME ON THE SAME PAGE, in population, that the row does not mention**:
    "The **Supportive Housing** program is for residents at **Four Counties Community Villa**
    (adjacent to the FCHS). The program offers **personal care and homemaking assistance, by
    qualified Personal Support Workers**, enabling the frail elderly and **people experiencing
    disability** to remain safely in their homes."
  - **Transport is a separate paid add-on**: "**Wheelchair accessible, door-to-door service for an
    additional fee**" — so the true day cost is $13 + transport (+ $35 if bathing).
- **Catchment, per municipality:** healthline verbatim: "**Area Served: Chatham-Kent ; Elgin County
  ; Lambton County ; Middlesex County and area**", with the record's own Location field reading
  "**Southwest Middlesex**". Answering it twice: *City of London family* — **YES on paper** (London
  is inside "Middlesex County and area"), but Newbury is ~55 km from London and the programme runs
  two mornings a week, so this is realistically a west-county service. *Middlesex township family*
  — **YES, all eight**, and it is genuinely the nearest adult day programme for **Newbury,
  Southwest Middlesex and Adelaide-Metcalfe**.
  ⚠⚠ **AND THIS IS THE ROW WHERE THE ADDENDA'S NEWBURY SPLIT BITES.** The application route on both
  sources is "**Contact Ontario Health atHome South West area**" (healthline also lists "Related
  Service: Ontario Health atHome - **London**"). But `data/geography_crosswalk.csv` assigns
  **Newbury `oh_athome_region = Erie St. Clair`**, not South West — and the facility sits in
  Newbury. **A Newbury resident told to "call Ontario Health atHome South West" may be at the wrong
  agency for their own home care**, even though the day programme itself is FCHS's. Same rule as
  Waterloo: **give the route, not the fact** — send the family to the province's own postal-code
  router with their postal code, then to whichever HCCSS it returns, and note that the day
  programme is reached through a care coordinator either way. The split appears nowhere else in
  this batch.
- **Dated facts:** healthline record "last completely updated **October 21, 2025**"; MHA news
  current to July 2026. The $13/day and $35 bath fee should be carried as "as published" and
  re-confirmed on the phone. No future-dated fact.

### L051 Cheshire Independent Living Services (Cheshire London)
- **VERDICT:** SHIP-WITH-CORRECTION — **corroboration is two-backend, the population is narrower
  than the row says, and there are FOUR programmes, not two.**
- **Six tests:**
  1. *Entity* — ⭐ **Cheshire London**, "Since 1979… a non-profit, government funded organization",
     **Charitable No. 13180 4940 RR0001** (own site footer). So the finder's healthline record is
     corroborated by a **first-party site with a CRA registration number** — two independent
     witnesses, two backends, not one index. PASS.
  2. *URLs* — ⚠ **the register row types NO URL.** `www.cheshirelondon.ca/` 200/53,185 b, read
     today. Add it. PASS after supplying it.
  3. *Catchment* — see below. PASS.
  4. *In-population* — ⚠⚠ **CORRECTION, and it is the brief's trap-4 exactly.** The row quotes the
     healthline's generic "Older adults and people with disabilities, who need physical, social, or
     emotional support." **Cheshire's own words are narrower**: it "works to enable **adults with
     significant physical disabilities** and frail seniors to live actively, independently and with
     dignity"; Attendant Outreach is "Scheduled support to assist **Adults with Physical
     Disabilities** with daily activities"; Community Assisted Living is for "**High Risk Seniors
     or Adults with Physical Disabilities**." **A family whose care receiver has a developmental
     disability without a physical one is very likely out of scope here**, and the healthline
     wording would have told them otherwise. PASS, with the population narrowed.
  5. *Contact* — **1111 Elias St, Unit 2, London N5W 5L1 · 519-439-4246 ext 310 ·
     cheshire.info@cheshirelondon.ca**; the site's own header repeats "Call Us Today:
     **519-439-4246 ext. 310**". Services daily, 24 hours. PASS.
  6. *Currency* — site footer "**©2009-2026**"; healthline record updated **February 17, 2026**.
     PASS.
- **What moved:**
  - **Population narrowed to PHYSICAL disability** — see test 4. Most consequential change.
  - ⭐ **FOUR programmes, not two.** The row has Community Assisted Living and Attendant Outreach.
    The site's own service menu adds:
    - **"London Middlesex Community Support Services Referral Form"** — "We focus on promoting
      independent living through prevention, early intervention, self-management, and health and
      wellness services such as **nutrition, personal, social and palliative supports**."
    - ⭐ **"LEGHO — the Let's Go Home Program"** — "designed to meet the needs of seniors and adults
      with physical disabilities who are going **from hospital to home** or who come to the
      **emergency department (ED)** with needs related to **social determinants of health**." A
      transition-of-care service reached at the hospital door is exactly the moment a family is
      most lost, and it is absent from the row.
  - ⚠ **The route is not only Ontario Health atHome.** The row says "Contact Ontario Health atHome
    (care-coordinator gated)". Cheshire's own site carries direct "**I'm interested in…**" enquiry
    buttons for each of the four programmes **and** a named "London Middlesex Community Support
    Services Referral Form". **There is a self-referral path**; say both.
  - **Funder named first-party**: the two main programmes are "funded by the **Ministry of Health
    and Long Term Care**" — not MCCSS, which changes who to escalate to.
  - **Accreditation / network**: the site's "proud member and/or supporter of" block links **CARF**,
    OCSA, OAILSP, Pillar Nonprofit, and the **Middlesex-London**, **Huron Perth** and **Oxford**
    Ontario Health Teams — useful independent corroboration of its footprint.
  - **Cost**: healthline says "Support services are **free** * rent geared to income" — carry both
    halves; the support is free, the housing is RGI, and those are different things.
- **Catchment, per municipality:** **first-party and area-uniform.** Cheshire's own strapline:
  "**Making Independence Possible within London & across Elgin, Middlesex, Huron, Oxford, and
  Perth Counties**", matching the healthline record's list. Answering it twice: *City of London
  family* — **YES**, and the office is at 1111 Elias St in London. *Middlesex township family* —
  **YES, all eight** under "Middlesex". ⚠ But note this is an **in-home** service — the catchment
  is where the attendant travels, not where the family travels, so the usual county transport
  caveat does **not** apply here. That is worth saying explicitly, because it is rare in this
  batch.
- **Dated facts:** healthline record updated **2026-02-17**; site © 2009-2026. No dated or
  future-dated fact. ⚠ **Do not confuse with the carried `Cheshire` hit**, which is Hamilton's
  Capability Support Services — different organisation.

### L112 Burial Assistance (County of Middlesex Discretionary Benefits)
- **VERDICT:** SHIP-WITH-CORRECTION — **the row is missing the one rule that decides whether a
  family gets anything.**
- **Six tests:**
  1. *Entity* — County of Middlesex Human Services, Discretionary Benefits. Upper-tier
     governmental. PASS.
  2. *URLs* — `middlesex.ca/departments/human-services/discretionary-benefits/burial-assistance`
     200/24,550 b, read in full. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — verbatim: "**County of Middlesex residents receiving Ontario Works or
     Ontario Disability Support Program benefits may be eligible** for this financial assistance.
     **Low-income, non-social assistance recipients may be eligible for services.**" ODSP hook plus
     an explicit non-social-assistance door. PASS.
  5. *Contact* — **519-434-7321** and **benefits@middlesex.ca** (ROT13-decoded from
     `data-mail-to="orarsvgf/ng/zvqqyrfrk/qbg/pn"`; the page renders it as `@email`). ⭐ **A service
     standard the row does not have: "All calls are returned within one business day."** PASS.
  6. *Currency* — live County page; no date stamp. MEDIUM. PASS, thin.
- **What moved:**
  - ⭐⭐⭐ **AUTHORISE BEFORE YOU SIGN, OR YOU GET NOTHING. The page says it twice and the row says it
    never.** Verbatim: "**Applications for assistance must be approved by the County of Middlesex
    before funeral arrangements may be completed**", and "**Important: Social Services must
    authorize services before a contract is signed with a funeral home or cemetery. We are unable
    to reimburse the cost of a funeral, cremation, and/or burial after a contract is signed, as we
    are not in a position to interfere with a legally binding contract.**" A bereaved family that
    signs with a funeral home first is permanently out. **This is the single most consequential
    omission in the whole batch** — it sits at a moment when people act fast.
  - ⭐ **Only the family can apply**: "The Next of Kin, designate or executor/executrix must contact
    Discretionary Benefits at 519-434-7321 or [benefits@middlesex.ca] to complete the application
    process (**applications from funeral homes or third parties are not accepted**)." And "before
    making the funeral arrangements you must **advise the Funeral Director that you will be seeking
    assistance for payment** from the County."
  - ⭐ **Four alternate funding sources the page names and the row omits** — this is exactly the
    proactive routing a caregiver never gets: "Alternate funding may exist for: **Deaths related to
    a Motor Vehicle accident · the Last Post Fund for ex-service members · Victims of Crime ·
    Work related deaths.**"
  - ⭐ **The money is recovered from the estate**: "The County of Middlesex will complete recoveries
    for the cost of funeral, burial and cremation services **from the estate of the deceased**,
    including any income or assets eligible for recovery, such as cash in bank accounts and **CPP
    Death Benefits**." This is assistance, not a grant.
  - ⭐ **The County keeps the original death certificates**: "**Original Death Certificates are held
    by the County of Middlesex while recoveries are pursued.** Discretionary Benefits can provide
    **certified copies** for approved purposes such as closing a utility account (Bell, Rogers,
    Hydro), Service Ontario, Service Canada, debtors (Visa, OSAP), OHIP etc. at the request of the
    Next of Kin. **Originals are returned when the funeral file is closed.**" A family expecting to
    hold the original — for insurance, banks, land registry — needs to know.
  - **Four exclusion criteria, verbatim**: the deceased is a County resident · "has **no valid life
    insurance policy or prepaid funeral services**" · estate funds (bank accounts, RRSPs, **CPP
    Death Benefit**, other assets) are "less than the maximum assets allowable for Discretionary
    Benefits" · "**There are no other funding sources available.**" And "A **full eligibility
    review of the deceased person's estate must be completed** by the County before completing
    funeral arrangements."
  - **The finder's amount finding stands and is correct**: no dollar figure is published — "the
    County will agree to pay the funeral costs **up to a prescribed maximum**" and "a basic,
    respectful service according to the **County of Middlesex's Fee Schedule. Only items and
    services provided for in the Fee Schedule will be approved.** Additional items can be purchased
    by the Next of Kin." **The Fee Schedule is not linked or published** — I looked; it is a
    phone-ledger item.
  - **The reassurance line is real and should ship**: "**Please continue with the application even
    if you do not have access to all of the above information.**"
- **Catchment, per municipality:** **County of Middlesex only — all eight, and NOT the City of
  London.** The test is the deceased: "The deceased is **a resident of the County of Middlesex**",
  with "Verification of a Middlesex County address" required (lease/mortgage, utility bill, piece
  of government mail). Answering it twice: *City of London family* — **NO**; the City runs its own
  discretionary benefits and its own funeral assistance, at a different counter. *Middlesex
  township family* — **YES, all eight.** ⚠ Another row that is true in the county and false in the
  City — do not let a "London" area label swallow it. And per L102, a **Munsee-Delaware member on
  reserve** goes to the Nation's own OW office, not here.
- **Dated facts:** none dated. The age rule is not a date: "If the deceased is a minor (**17 years
  of age or younger**), the application for funeral assistance will be based on the parent or legal
  guardian's eligibility." No upper age limit.

### L214 DeafBlind Ontario Services
- **VERDICT:** SHIP-WITH-CORRECTION — **the finder's two open items (contact, dated artifact) are
  now closed, and the route splits in two.**
- **Six tests:**
  1. *Entity* — DeafBlind Ontario Services, a provincial charity with a volunteer board "consisting
     of up to 10 members from various professional backgrounds across the province", plus a
     separate DeafBlind Ontario Foundation. PASS.
  2. *URLs* — `deafblindontario.com/wp-sitemap.xml` 200/424 b; `/apply-for-service/` 200/103,389 b;
     **`/deafblind-service-locations/` 200/82,599 b** (the finder's guessed `/where-we-are/` is
     indeed a 404 — do not type it); `/contact-us/` 200/69,639 b. All read today. PASS.
  3. *Catchment* — see below; **now confirmed from the locations finder, not just prose.** PASS.
  4. *In-population* — ⭐ **the finder's read is right and it is the most valuable thing on the
     row**, verbatim: "This service is a good fit for individuals who: **Are deafblind, as well as
     those living with a developmental disability who are Deaf, hard of hearing, or use
     non-traditional forms of communication.**" A family whose adult child has a developmental
     disability and uses non-speech communication is eligible **without** deafblindness — which the
     organisation's name actively conceals. PASS.
  5. *Contact* — ⭐⭐ **CLOSED. The finder wrote "not captured — fails test 5 as read." It is in the
     footer of every page**: "**T: (905) 853-2862 · T: 1-855-340-DBOS (3267) · E:
     info@deafblindontario.com**." The row no longer fails test 5. PASS.
  6. *Currency* — ⭐ **"Copyright © 2026 DeafBlind Ontario Services"** on the live pages, plus a
     current impact feature. Weak but dated. PASS.
- **What moved:**
  - **Contact closed** (test 5) and **a dated artifact found** (test 6) — the two things the finder
    said were missing.
  - ⭐⭐ **TWO DIFFERENT APPLICATION DOORS, and our population uses the second one.** `/apply-for-
    service/`, verbatim: "People who are **deafblind** or their families who wish to apply for new
    or enhanced ministry-funded services must apply through the **Access Intervenor Services
    (AIS)**. AIS is a digital, single point of access for the **Intervenor Services program** in
    Ontario…" **and** "People with a **developmental disability who are Deaf, hard of hearing or
    use non-traditional forms of communication** can apply for service through **Developmental
    Services Ontario (DSO)**. There are 9 DSO locations across Ontario…" So for a London family in
    our population the door is **DSO South West Region (CSCN)**, which the crosswalk already
    carries for all nine municipalities — **not** an application to DeafBlind Ontario directly.
  - ⭐ **The London presence is RESIDENTIAL ONLY, and there are three homes.** The locations finder
    splits its list into "Supported Living Homes" and "Community Services". **London (3)** appears
    under **Supported Living Homes**; London appears **nowhere** under Community Services (which
    lists Belleville, Burlington, Casselman, Hawkesbury, Iroquois Falls, Kitchener, Lakeshore,
    Newmarket, Ottawa, Pic River, Timmins). So: three staffed homes in London, and no
    community/outreach service here.
  - **The service menu is wider than the row shows**: for individuals and families — "Supported
    Living Homes · **Tremplin** · Supported Independent Living"; for organisations — "**Bridge:
    Community Training**".
  - The enquiry form on `/apply-for-service/` asks the applicant to self-identify "Sensory Loss:
    **Deafblind** / **Deaf, hard of hearing, use non-traditional forms of communication**" — the
    two-population design is built into the intake.
- **Catchment, per municipality:** verbatim from the service page: "This service is available in:
  North: Sudbury, Greater Sudbury · East: Ottawa, Vars, Embrun · Central East: Peterborough,
  Oshawa · Central: Barrie, Innisfil, Georgina · **West: London, Kitchener, Waterloo, Ayr**",
  corroborated by the locations finder's "Supported Living Homes — **London (3)**". Answering it
  twice: *City of London family* — **YES**, three homes. *Middlesex township family* — **NO
  residence in the county**; the nearest homes are in London, and **for a supported-living
  placement that is a move, not a commute** — so unlike an outreach service, "the county family
  travels" understates it. **No Middlesex County location is named anywhere.** Say so plainly.
- **Dated facts:** © 2026. No dated or future-dated fact.

### L048 PHSS Medical and Complex Care in Community
- **VERDICT:** SHIP-WITH-CORRECTION — **this is TWO programmes with different hours, different
  fees and different catchments, and the row runs them together.**
- **Six tests:**
  1. *Entity* — PHSS Medical and Complex Care in Community. ⭐ **Corroboration is not
     single-backend**: the `southwesthealthline.ca` records (ids 164678, 12137 — 5–6 digits =
     healthline family) **and** the organisation's own `phsscommunity.com/support-services`
     (200/1,758,423 b, live and read). PASS.
  2. *URLs* — ⚠ **the register row types no URL.** Add the first-party
     `www.phsscommunity.com/support-services` (named in the healthline record's own Website field)
     alongside the index records. PASS after supplying it.
  3. *Catchment* — ⚠ **the two records give DIFFERENT catchments** — see below. PASS.
  4. *In-population* — Overnight Respite: "Adults considered **medically fragile and
     technologically dependent, including those who are vent-dependent**, who live at home with
     their families and **cannot access any other overnight respite service**." Day programme:
     "Adults with physical disabilities and complex medical needs **who are no longer eligible for
     educational supports** and live at home with their families." ⭐ **The finder's flag on that
     last clause is exactly right and should ship as the row's headline for a caregiver: this is
     the after-school-ends landing place.** PASS.
  5. *Contact* — **620 Colborne St, Unit 101, London ON N6B 3R9** (Colborne St & Central Ave) ·
     **519-660-6635** · fax **519-660-1654** · info@phsscommunity.com · **Bailey Dawson, Family and
     Community Supports Associate, baileyd@phsscommunity.com** · **Wheelchair Accessible**. PASS.
  6. *Currency* — records updated **March 18, 2026** (org record April 16, 2026); the
     organisation's own site is live. PASS.
- **What moved:**
  - ⚠ **Split the row in two, because every operational field differs.**
    | | **Overnight Respite** (164678) | **Day Respite and Adult Day Program** (12137) |
    |---|---|---|
    | Fee | **$15 per night** | **Free** |
    | Hours | **Daily, 24 hours** | **Mon–Fri 8am–4pm** |
    | Stay | "**short-term stays of 4-7 days** available on a scheduled basis" | day |
    | Area served | Bruce, Grey, Huron, Oxford, Perth, Elgin, Lambton, **Middlesex** | **London and Middlesex** |
    | Eligibility | medically fragile / technologically dependent / vent-dependent, and **cannot access any other overnight respite service** | physical disabilities + complex medical needs, **no longer eligible for educational supports** |
    A family told "PHSS, $15 a night" when they need weekday day supports has the wrong programme
    and the wrong price.
  - ⭐ **LANGUAGES, and only on the overnight record**: "English * French * **American Sign Language
    (ASL)**", with the note "**French reception; French programming available upon request**." The
    day-programme record lists English and French but **not ASL**. For a Deaf family that
    difference is the whole answer, and neither is in the row.
  - **What the overnight service actually does**: "Overnight respite services provided in a
    community-based setting with **24/7 specialized support** * short-term stays of 4-7 days
    available on a scheduled basis * assistance provided with daily living, personal care,
    **medical health**, and wellness and safety."
  - **What the day programme does**: "**Centre-based** day supports for adults with physical
    disabilities and complex medical needs * individually-designed support and assistance provided
    in all areas, including activities of daily living, leisure and social activities, as well as
    community participation."
  - **Route is care-coordinator-gated for both**: "**Contact Ontario Health atHome**". There is no
    self-referral path published.
  - ⚠ **The exclusion clause is a gate, not colour**: the overnight service is for people who
    "**cannot access any other overnight respite service**" — so a family will be asked what else
    they have tried (VON L164, Salvation Army L049, Four Counties L172).
- **Catchment, per municipality:** ⚠ **not uniform between the two arms, and neither says "all
  nine" outright.**
  - *Overnight Respite* — "Bruce County, Grey County, Huron County, Oxford County, Perth County,
    Elgin, Lambton, and **Middlesex**." **London is not named separately.** *City of London family*
    — almost certainly yes (London sits inside the Middlesex census division and the centre is at
    620 Colborne St **in London**), but say it is inferred. *Middlesex township family* — **YES,
    all eight**, explicitly.
  - *Day Respite / Adult Day Program* — "**London and Middlesex**." Both, explicitly, all nine.
  - ⚠ **Access caveat**: both are delivered at 620 Colborne St in central London, and for a
    medically fragile adult the transport question is larger than for anyone else in this batch.
    Neither record mentions transport.
- **Dated facts:** records updated **2026-03-18** (org record 2026-04-16). Fees ($15/night; free
  day programme) carried as published. No future-dated fact.

### L210 Homelessness Prevention Program (HPP) — County of Middlesex
- **VERDICT:** SHIP-WITH-CORRECTION (small — the page is short and the row copied it faithfully)
- **Six tests:**
  1. *Entity* — verbatim: "This program is **sponsored by the Government of Ontario and
     administered by the County of Middlesex**." Provincial money, County counter — the finder's
     "this one really is the County" is correct. PASS.
  2. *URLs* — `middlesex.ca/departments/human-services/housing-and-homelessness/homelessness-
     prevention-program-hpp` 200/111,179 b, read in full. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — verbatim: "**HPP may be available to OW and ODSP recipients as well as
     low-income residents of Middlesex County.**" ODSP hook plus a non-social-assistance door, same
     shape as L112. PASS.
  5. *Contact* — **519-930-1012** and **outreach@middlesex.ca** — I re-decoded the ROT13
     `data-mail-to="bhgernpu/ng/zvqqyrfrk/qbg/pn"` myself and it matches the finder exactly. PASS.
  6. *Currency* — live County page, no date. MEDIUM. PASS, thin.
- **What moved:**
  - ⭐ **The trigger words are on the page and the row's summary buries them.** The page opens:
    "**Problems with hydro bills? Do you have an eviction notice?** You may be eligible for some
    help through the Homelessness Prevention Program (HPP)." Those two sentences are how a family
    will recognise their own situation; lead with them.
  - ⭐⭐ **519-930-1012 IS THE COMMUNITY NAVIGATOR'S NUMBER (L008).** The same line answers HPP.
    That is not a coincidence to smooth over — it means **the Community Navigator is in practice
    the front door to HPP**, and the two rows should cross-reference. It also means the
    Navigator's "no referral, no eligibility requirements, no cost" framing is the way into a
    programme that *does* have eligibility requirements.
  - **The two-door route is confirmed verbatim and is the row's most useful line**: "To see if you
    qualify for help through HPP, contact **Middlesex County Human Services, at 519-930-1012 or
    email [outreach@middlesex.ca]**" **and** "**If you are already on OW or ODSP, please contact
    your caseworker.**" Two different doors depending on whether you already have a caseworker.
  - **The finder's "amount NOT PUBLISHED" finding is confirmed** — I read the whole page: no
    amounts, no caps, no arrears limits, no application window. That is the honest state and it
    should ship as "the County does not publish amounts; ask", not left blank.
  - **`already_carried` needs care**: "Homelessness Prevention" returns **4 rows in
    `data/programs.csv`, none Middlesex.** HPP is a provincial programme delivered by every Service
    Manager, so the Middlesex row is a **new delivery instance**, not a duplicate — but check
    whether the carried rows are generic-provincial before authoring.
- **Catchment, per municipality:** **County of Middlesex — all eight — and NOT the City of
  London.** The eligibility line says "low-income residents of **Middlesex County**". Answering it
  twice: *City of London family* — **NO**; London is its own Service Manager and runs its own HPP
  allocation through the City. *Middlesex township family* — **YES, all eight.** ⚠ **This is one of
  the four split social services the addenda names, and the pool carries only the County side.**
  The City of London's HPP is the missing half of the two-body answer and is not in this batch.
  Do not let a "London" area label answer for the County, and do not tell a Middlesex family they
  are "part of London".
- **Dated facts:** none.

### L049 Salvation Army London Village — Respite Program
- **VERDICT:** SHIP-WITH-CORRECTION — **the first-party site more than doubles this row and changes
  the adult route.**
- **Six tests:**
  1. *Entity* — The Salvation Army London Village. ⭐ **First-party domain found and it is not the
     one anyone would guess**: **`salvationarmyvillage.ca`** (`londonvillage.salvationarmy.ca`,
     `salvationarmylondon.ca` and `londonvillage.ca` do not resolve; `salvationarmy.ca/ontario/
     london-village/` is a **131,106-byte 404**). Footer: "**Charitable Number: 10795 1618
     RR0001**", "© **2026** The Salvation Army". Two independent witnesses, two backends. PASS.
  2. *URLs* — ⚠ **the register row types NO URL.** Add `salvationarmyvillage.ca/services/respite-
     programs` (200/204,168 b, read in full) and `/contact-us` (200/201,183 b). ⚠ **Corroboration
     caution for the index side**: the healthline record id **14414** resolves identically on
     `southwesthealthline.ca`, `atlaslondon.ca` and `informationlondon.ca` — **three hostnames, one
     backend, one witness.** PASS after supplying the first-party URLs.
  3. *Catchment* — see below; first-party and area-uniform. PASS.
  4. *In-population* — ⚠ **first-party wording is narrower than the index's**: the site says
     "programs and supports for individuals with **intellectual** disabilities and their families"
     and "short term respite support to adults and children with **intellectual** disabilities";
     the healthline record says "developmental disability". Carry the first-party wording. PASS.
  5. *Contact* — **1340 Dundas Street East, London ON N5W 3B6** (corner of Dundas and Highbury) ·
     **519-455-4810** · **Lv.Generalinquiries@salvationarmy.ca**. **Three named supervisors, each
     with their own extension and their own programmes**: **Ray Boersma (ext. 324)**, **Kara Walls
     (ext. 325 — ASD programming)**, **Laura Hunka (ext. 360 — Passport management, PA Days,
     Snoezelen)**. PASS.
  6. *Currency* — © 2026 on the live site; healthline record updated **June 8, 2026**. PASS.
- **What moved:** the most of any row in this batch after L034.
  - ⭐⭐⭐ **THE ADULT ROUTE IS DSO, NOT AN INFORMATION PACKAGE.** The row says "Information package
    and medical form required." The site says, twice: "**Adults must access this program through
    Developmental Services Ontario - South West Region (DSO-SWR).**" and, under How to apply:
    "**Adults 18 years and over — Contact Developmental Services Ontario (DSO) - South West Region
    at 519-963-1891 or toll-free at 1-855-437-6797** to confirm eligibility and complete the
    application process for adult developmental services." **Children and Youth (5–17), or anyone
    exploring fee-for-service, contact a Program Supervisor at London Village directly.** An adult
    family sent to fill in an information package is at the wrong door. ⭐ **The DSO SWR numbers
    (519-963-1891 / 1-855-437-6797) are useful far beyond this row** and belong in the phone
    ledger.
  - ⭐⭐ **IT IS NOT FREE, and the row says nothing about cost.** In-centre respite: "**Program fees
    apply.**" Day Programs: "**fee-for-service and based on support needs.**" Activity Night /
    Saturday Hangouts: "**Registration fees apply.**" ASD Saturday Program: "Registration fees
    apply." Summer Teen Camp: "Camp fees apply." **PA Days: "Program Fee $87.50 per participant."**
    Snoezelen: "user fees apply." **Sibshops: "There is no cost."**
  - ⭐⭐ **FOUR programmes the row does not have:**
    - **Passport Management** — "For those who are currently self-administering their funding we can
      take over that responsibility for you… Identifying goals for your funding · Creating an
      annual budget · Providing support workers · Providing funding balance updates · Submitting
      eligible receipts for reimbursement · Purchasing approved items or paying for eligible
      services on your behalf. **There is an administration fee charged for this service.**"
      (Contact Laura Hunka.) **This makes London Village a SECOND Passport fund-manager alongside
      VON (L062/L163) — and, like VON, it charges. The fee is not published here; VON's is 8%.**
    - **Sibling Workshops (Sibshops)** — "recreational and therapeutic activities for children and
      youth, **ages 6-13, who have a sibling with special needs**… hosted at The Salvation Army
      London Village and facilitated in partnership with **Community Living London, Paediatric
      Family Resource Centre – LHSC, Kids Country Club**. **There is no cost, but pre-registration
      is required.**" A free sibling-support programme is rare and nothing else in this batch has
      one.
    - **PA Days** — "**8:30 AM – 3:30 PM**, Program Fee **$87.50 per participant**. Support is
      provided at a **1:4 staff-to-participant ratio**. If your family member requires additional
      support, please contact us to discuss available options and associated fees." Named childcare
      on a school PA day is exactly the gap working caregivers hit.
    - **Snoezelen** — "Our multi-sensory environment… **Our room is open to the community for
      personal use. Training is required prior to the first visit and user fees apply.**" A
      community-bookable Snoezelen room.
  - ⭐ **ASD programming is more specific than "Autism Respite"**: "for children/youth between the
    ages of **5-17 years** who have a diagnosis of Autism Spectrum Disorder. **Saturday Program** is
    offered on designated Saturdays throughout the year… **Summer Teen Camp is offered for 6 weeks
    in the summer.**" (Kara Walls, ext. 325.)
  - **Age split confirmed**: "Respite services are available for: **Children (5–17 years)** ·
    **Adults (18+ years)**". Activity Night and Saturday Hangouts are **18+**.
  - **Everything is on one site**: "**All programming is offered on-site at our East London
    location** (corner of Dundas and Highbury)." Transport is the family's problem, as with L084
    and L127.
  - **The site also routes families to ACSD and SSAH** ("Funding Supports for Families… Families
    can apply online for the following programs below: Assistance for Children with Severe
    Disabilities (ACSD) · Special Services at Home (SSAH)") — good corroboration of L076's SSAH
    framing.
  - **Keep the row's accessibility quote** from the index: "**Cottages are accessible ·
    administration building is not accessible.**" Not repeated first-party, but it is a real and
    specific limitation.
  - **There is a wait list for adult respite** — reported on the index side; not stated on the
    first-party page. Carry it as index-sourced and confirm by phone.
- **Catchment, per municipality:** ⭐ **first-party and area-uniform**: "short term respite support
  to adults and children with intellectual disabilities and their families **who reside in London
  and Middlesex County**." Answering it twice: *City of London family* — **YES**. *Middlesex
  township family* — **YES, all eight**, on the organisation's own words. ⚠ But all programming is
  in east London, so for Newbury or North Middlesex an overnight stay is feasible and a Wednesday
  Activity Night is not.
- **Dated facts:** index record updated **2026-06-08**; site © 2026. Activity Night runs
  "**Wednesday evenings September–June**" and Saturday Hangouts "**2 Saturdays per month**" — phrase
  the first as "runs Wednesday evenings from September to June, so it is not sitting in July or
  August", which is true in both windows and matters **today, 22 August 2026**. Summer Teen Camp is
  "6 weeks in the summer" — same caution.

### L023 Accessibility & Inclusion — Municipality of Middlesex Centre
- **VERDICT:** SHIP-WITH-CORRECTION — **the register row lost the entire finding; the finder file
  has it.**
- **Six tests:**
  1. *Entity* — Municipality of Middlesex Centre. Lower-tier municipal government. PASS.
  2. *URLs* — `middlesexcentre.ca/services/residents/accessibility-and-inclusion` 200/17,883 b,
     read in full today. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — the entitlements are disability-keyed by construction. PASS.
  5. *Contact* — **Office of the Clerk / Legislative Services, (519) 666-0190 ext. 5225**
     ("General Inquiries: Council Meetings, Commissioner of Oaths, Lottery, Marriage" — read the
     label: this is the Clerk's general line, not a dedicated accessibility desk). ⭐ **Added from
     the page footer**: **Municipal Office, 10227 Ilderton Road, Ilderton ON N0M 2A0 · Phone
     519-666-0190 · Toll Free 1-800-220-8968 · Fax 519-666-0271.** PASS.
  6. *Currency* — the page links Diversity, Equity and Inclusion Policy annual reports for **2023,
     2024 and 2025**, and Middlesex County's Joint Multi-Year Accessibility Plan (L018). PASS.
- **What moved:**
  - ⚠ **The register row is a stub — 859 characters with no catchment, no cost, no route and no
    disability hook.** `notes/w1_pool/london/findings/01_municipal_sub_eight.md` § "Accessibility &
    Inclusion — support-person admission-fee waiver (first-party)" carries the finding, and I
    re-verified every quote against the live page. Same lossy-ingest defect as L034 and L084.
  - ⭐⭐ **THE HEADLINE ENTITLEMENT, verbatim and confirmed on the live page: "Middlesex Centre will
    allow people with disabilities to be accompanied by a support person in **all
    municipally-owned and operated public facilities**" and "**Admission fees will be waived for
    support persons who accompany a person with a disability.**"** That is real money at a pool, an
    arena or a community centre, and it is a first-party municipal commitment.
  - ⚠⚠ **A TWO-WAY CLAUSE THE FINDER OMITTED, and a family should know it exists**: "**The
    municipality reserves the right to request a person with a disability to be accompanied by a
    support person when on the premises**, but only if, after consulting with the person with a
    disability, [it is necessary] to protect the health or safety of the person with a disability
    or the health or safety of others on the premises; **and there is no other reasonable way** to
    protect [them]." The waiver and the requirement sit in the same policy.
  - **Service animals**: "an individual accompanied by a service animal is permitted to enter the
    premises with the animal and to keep the animal with the individual, **unless the animal is
    otherwise excluded by law** from the premises."
  - **Assistive devices, with a genuine backstop**: personal assistive devices are permitted, and
    "**if a person with a disability is unable to access a service through the use of their own
    personal assistive device, the municipality will work with the individual to determine an
    alternate means for accessing services.**"
  - **Accessible formats, with the cost rule**: alternate formats "upon request, in a timely manner
    and **at a cost that is no more than the cost charged** [to other people]", and "**When it is
    not practicable to provide an alternate format, Middlesex Centre will provide an explanation
    and a summary of the document in an accessible format.**"
  - **Emergency information** "in an accessible format or with appropriate communication supports,
    as soon as practicable, **upon request**."
  - **Notice of disruption** must state "the reason for the disruption, its anticipated duration
    and a description of alternative facilities or services, if any."
  - The finder's two parked items are worth keeping visible: Middlesex Centre's **Age-Friendly
    Community Action Plan** (skews 65+, out of the V1 window) and its **Community Services Master
    Plan 2023-2027**.
- **Catchment, per municipality:** **Municipality of Middlesex Centre ONLY** — the commitment binds
  "all **municipally-owned and operated** public facilities", i.e. Middlesex Centre's (Ilderton,
  Komoka, Kilworth, Arva, Delaware, Coldstream and the rest). Answering it twice: *City of London
  family* — **NO** (the City has its own AODA regime; see L005). *Middlesex township family* —
  **YES for Middlesex Centre only; the other seven each have their own policy.** ⚠ **This is the
  per-municipality grain the addenda demands**: the *County-level* joint plan (L018) binds all
  eight, but the *admission-fee waiver* is Middlesex Centre's own wording and must not be asserted
  for Strathroy-Caradoc or Newbury without reading theirs. The County-wide equivalent that IS
  safe to state everywhere is the County Connect free support-person fare (L018, L036).
- **Dated facts:** DEI annual reports 2023, 2024, 2025; County joint plan 2022–2027. No
  future-dated fact.

### L062 VON Middlesex-Elgin — Passport Program (the 8% administrative fee)
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **the row's `name` field is a broken sentence fragment, and
  the fact that matters never made it into any field.**
- **Six tests:**
  1. *Entity* — Victorian Order of Nurses – Middlesex-Elgin. PASS (see L076 for the two charitable
     registration numbers).
  2. *URLs* — `southwesthealthline.ca/displayService.aspx?id=134727` 200/65,211 b, read in full;
     the record's own Website field points at `von.ca/en/von-care/family-supports-passport-program`
     (= L163's page, 200/12,910 b). PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — "**Adults with intellectual disabilities**", and the service is
     "**Community participation supports and respite supports** for adults with intellectual
     disabilities * plans for support based on each person's needs and goals * help arrange
     services eligible for the funding including: personalized support plans, finding support
     workers, arranging caregivers respite." PASS.
  5. *Contact* — **1151 Florence St, Suite 100, London ON N5W 2M7** (Eleanor St & Florence St) ·
     **Administration 519-659-2273** · toll-free **1-866-865-6711** · fax 519-659-6191 ·
     **Wheelchair Accessible** · **Administration Mon–Fri 8:30am–4:30pm** · Cherry Groulx (Senior
     Manager, Community Support Services) · Eric Nigh (Manager, Home and Community Care).
     ⚠ **Read the labels — two sources disagree about one number.** This record lists
     **1-866-865-6711** as the branch toll-free; **VON's own branch page labels 1-866-865-6711 as
     "Home care" and gives 1 (866) 559-5532 as the general toll-free.** Do not publish
     1-866-865-6711 as a Passport line. PASS with the flag.
  6. *Currency* — record "last completely updated **October 24, 2025**". PASS.
- **What moved:**
  - ⚠⚠ **THE NAME FIELD IS BROKEN.** `L062`'s `name` is "*surprise in this modality, and it changes
    what 'the Passport agency' means here*" — a fragment of the finder's prose heading, not a name.
    The row must be renamed **"VON Middlesex-Elgin — Passport Program (fund administration)"**.
  - ⭐⭐⭐ **THE 8% ADMINISTRATIVE FEE — the whole point of the finding — is in NO field of the
    register row.** The record's Fees field reads, verbatim: "**8% administrative fee.**" **That
    comes straight out of a family's Passport allocation**, and the finder notes it "appears
    nowhere on CSCN's or passportfunding.ca's pages". On a $10,000 Passport allocation that is
    $800 of support not purchased. **This is the most consequential number in the batch and the
    extractor dropped it.**
  - ⭐⭐ **A DEDICATED INTAKE NUMBER, and it corroborates something I flagged against in L076.** The
    record's Application field: "**Call 519-657-4570 ext 22336 or ext 22353 for program intake.**"
    In L076 I said the archived **519-657-4570** should not ship because it came from a 2023
    Wayback capture. **It appears here on a record last updated 24 October 2025**, as the *program
    intake* line, distinct from the branch switchboard 519-659-2273. **Correcting my own note:
    519-657-4570 ext 22336 / ext 22353 is a live-as-of-2025 intake line for VON Middlesex-Elgin's
    Family Supports** — carry it with its extensions and its date, and confirm on the phone.
  - ⭐ **The structural point is right and must survive into the row**: **CSCN is the Passport
    funder/administering agency for the South West; VON is a fund-MANAGER a family may choose.**
    The record's own "Related Service: Ontario. Ministry of Community and Social Services –
    Passport Program" supports the brokerage reading. **Do not print "VON is the Passport agency."**
    And note that **Salvation Army London Village (L049) offers the same service** with an
    unpublished fee — so a family has at least two paid fund-managers in London and should be told
    to compare.
  - **This row and L163 are two views of the same service** (VON's national page vs the local
    index record) and should be **merged into one row**, not shipped as two. L163 supplies the
    programme prose and the DSO-first route; L062 supplies the fee, the intake number, the hours,
    the address and the named managers.
  - ⚠ **The record still names "Ontario. Ministry of Community and Social Services"** — the
    pre-2018 name, same defect as L163 and L072.
- **Catchment, per municipality:** the record's Area Served is "**London, Middlesex and Elgin**".
  Answering it twice: *City of London family* — **YES**. *Middlesex township family* — **YES, all
  eight**, on this record. ⚠ **This is BROADER than VON's own branch page**, which names only
  "Elgin · London · Strathroy · Thames Centre" (L076, L162, L163). **Two first-party-ish sources
  disagree about how much of Middlesex VON covers.** The honest answer: the *Passport fund-
  management* service is published as county-wide; VON's general service-community list is
  narrower. Tell a family in the other six townships that this service is listed for Middlesex and
  to confirm on the intake line — do not assert either version.
- **Dated facts:** record updated **2025-10-24**. The 8% fee should be carried as "as published
  October 2025" and confirmed, because a percentage fee is exactly the kind of thing that changes.

### L212 Middlesex Children's Services Network (MCSN)
- **VERDICT:** SHIP-THIN — **routing knowledge, not a benefit. The finder says so and I agree.**
- **Six tests:**
  1. *Entity* — County of Middlesex Human Services; a planning table, not a service provider.
     PASS.
  2. *URLs* — `middlesex.ca/departments/social-services/middlesex-childrens-services-network`
     200/112,870 b and `middlesex.ca/mcsn-contacts` 200/92,990 b, both read today. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — ⚠ **NONE, and that is the correct finding.** Verbatim: "The Middlesex
     Children's Services Network was established to create a **coordinated forum for children's
     services across Middlesex County**. Its purpose is to bring **service providers** together to
     work collaboratively and in an integrated way to better support children and families." Its
     audience is agencies, not families. **Carry as routing knowledge; do not author it as a
     programme a family can access.** PASS as routing.
  5. *Contact* — **Joe Winser, Director of Human Services, 519-434-7321 ext. 2260,
     jwinser@middlesex.ca** and **Nadine Devin, Early Years Project Manager, 519-245-8237 ext.
     4023, ndevin@middlesex.ca** — both ROT13-decoded by me independently
     (`wjvafre/ng/zvqqyrfrk/qbg/pn`, `aqriva/ng/zvqqyrfrk/qbg/pn`) and both match the finder.
     ⚠ **The finder's title discrepancy is real and I reproduced it**: the MCSN page says "Joe
     Winser **Director** of Human Services" while `/mcsn-contacts` says "Joe Winser **Acting
     Director** of Human Services". Carry the role loosely. PASS.
  6. *Currency* — Terms of Reference footer "**Updated March 2026**". PASS.
- **What moved:**
  - ⭐ **Membership is open, and that is the only family-facing fact on the row**, verbatim:
    "Membership: The Network will consist of **any organization, agency or individual** with a
    mandate and/or interest in the provision of service and/or the well-being of children and their
    families residing in Middlesex County." A parent advocate could in principle join a
    service-system planning table — worth saying, since nothing else here is usable by a family.
  - **Mission and objectives, verbatim**: "Mission: **Strategic Planning, Networking, Collaboration,
    and Knowledge Mobilization within an Inter-professional Community of Practice.** Vision:
    Middlesex County; where children and families reach their full potential **within their own
    unique, rural community**. Objectives: Strategically review, update and implement the current
    service system plan · Networking to understand local services… · Collaboration of local
    organizations within Middlesex County and region · Develop and or support professional learning
    opportunities · Identify and support addressing any emerging issues within Middlesex County."
  - ⭐⭐ **A STRUCTURAL FINDING FROM THIS PAGE'S NAVIGATION THAT IS BIGGER THAN THE ROW.** The
    County's Human Services → **Children's Services** menu lists, live today: "Child Care Service
    Plan · **Middlesex and London Child Care Waitlist (OneHSN)** · Child Care Centres · **Childcare
    Fee Subsidy Program** · Canada-Wide Early Years and Child Care Program · Fanshawe College
    Bursary – Early Childhood Education Program." **This is direct evidence for the addenda's claim
    that the County of Middlesex delivers child-care fee subsidy itself** — there is a
    `Childcare Fee Subsidy Program` page on `middlesex.ca` — **and the addenda says the County
    child-care subsidy is missing from the pool entirely.** It is not in this batch either.
    **Flagging it for the orchestrator: the County-side child-care subsidy row is authorable from
    `middlesex.ca/departments/human-services/children-s-services`, and the OneHSN waitlist is
    explicitly SHARED between Middlesex and London**, which is itself a two-body fact.
- **Catchment, per municipality:** **Middlesex County — all eight — and not the City of London.**
  The network's own scope is "children's services **across Middlesex County**" and membership is
  open to anyone serving "children and their families **residing in Middlesex County**". Answering
  it twice: *City of London family* — **NO**; London has its own children's services planning
  structures. *Middlesex township family* — **YES, all eight**, though as a planning table rather
  than a service.
- **Dated facts:** Terms of Reference "**Updated March 2026**". No future-dated fact.

### L074 OAP Core Clinical Services
- **VERDICT:** EDIT — **fold into the carried AccessOAP / OAP rows. This is program depth, not a
  London find, and the finder says so.**
- **Six tests:**
  1. *Entity* — Government of Ontario / MCCSS, with **AccessOAP** as the independent intake
     organisation. Governmental. PASS.
  2. *URLs* — `ontario.ca/page/ontario-autism-program-core-clinical-services` 200/30,624 b and
     `…-foundational-family-services` 200/32,394 b, both read today by direct curl. PASS.
  3. *Catchment* — provincial; see below. PASS.
  4. *In-population* — children and youth registered in the Ontario Autism Program. PASS.
  5. *Contact* — **AccessOAP: info@AccessOAP.ca, toll-free 1-833-425-2445**; and, for the older
     funding route, the **ministry's Central Resource Team, oap@ontario.ca, 1-888-444-4530**. ⚠
     **Read the labels — these are two different offices for two different cohorts** (below). PASS.
  6. *Currency* — core clinical services page "**Updated: March 10, 2026**" (Published: February
     11, 2022); foundational family services "**Updated: April 02, 2026**". Better than the row
     records. PASS.
- **What moved:**
  - ⭐ **The finder's headline is a genuine finding and should be recorded as a verified structural
    absence, not as a gap in the sweep**: **there is no local core-clinical provider register, by
    design.** Core clinical services is a *funding-allocation* stream — AccessOAP issues money and
    the family purchases from qualified regulated professionals. Verbatim: "Children and youth will
    be invited to enter core clinical services **in the order that they registered for the Ontario
    Autism Program**"; AccessOAP "**is responsible for inviting** children and youth… **issues
    funding** to families and individuals to purchase core clinical services… **checks expenses**
    that families and individuals submit." **A future finder reporting "no local core-clinical
    provider list found" is describing the programme's design.** Name the grain: the absence is at
    the level of *an assigned local provider*, and it is verified from the province's own page, not
    from a failed search.
  - ⭐ **Five operational facts that belong on the carried OAP rows and are the reason to EDIT
    rather than reject:**
    - "**You must report your expenses before you can receive your next payment.** This requirement
      applies whether you receive a single payment or multiple payment installments in one year."
    - "**You must keep all original records of your expenses… for seven years** from the date shown
      on the invoice or receipt. If we audit you, we might request these documents."
    - **Two different reporting routes for two cohorts**: an allocation from AccessOAP is reported
      **in the AccessOAP account**; an allocation from the ministry "**through the launch of core
      clinical services in 2021-22**" goes to the **ministry's Central Resource Team**
      (oap@ontario.ca, 1-888-444-4530). A family in the older cohort filing in the wrong place is a
      real failure mode.
    - **The recommendation gate**: for "technology, program materials and/or therapy equipment" you
      "**must submit the invoice for these expenses with a letter of recommendation** from your
      service provider", and that provider "must be a **regulated professional**… a member in good
      standing" of a named college (College of Occupational Therapists of Ontario; College of
      Audiologists and Speech-Language Pathologists of Ontario; **College of Psychologists and
      Behaviour Analysts of Ontario**).
    - **What the funding can buy**: "applied behaviour analysis · speech-language pathology ·
      occupational therapy · **mental health services, including counselling and/or psychotherapy**
      · technology, program materials and/or therapy equipment at the recommendation of a regulated
      professional."
  - ⭐ **The most useful sentence for a waiting family, verbatim**: "**If you haven't received an
    invitation from AccessOAP to enter core clinical services, you may be eligible for other
    streams** of OAP supports, including: foundational family services · caregiver-mediated early
    years programs · entry to school program · **urgent response services**." A family stuck on the
    registration queue is not out of options, and this is the line that tells them.
  - **The account gate**: "**You must have an AccessOAP account to receive an invitation** to enter
    core clinical services." Registering is the precondition for the queue.
  - **The one local fact worth keeping**: **TVCC delivers core clinical services here** — but as one
    purchasable provider among many, not an assigned one. Do not author a "London core clinical
    provider" row.
  - **Already carried is correct**: AccessOAP has 4+4 rows. This is enrichment.
- **Catchment, per municipality:** **provincial — uniformly true for a City of London family and
  for a family in all eight Middlesex municipalities.** There is no geographic gate; the gate is
  OAP registration and the invitation queue. ⚠ **Do not attach a London-specific catchment to an
  OAP row**, and do not imply a local provider list exists.
- **Dated facts:** core clinical services page **Updated 2026-03-10**; foundational family services
  **Updated 2026-04-02**. The "**seven years**" retention rule is a duration from the invoice date,
  safe in both windows. The "**2021-22** launch of core clinical services" is a historical marker
  that defines a cohort, not a deadline — phrase it as "families whose allocation came from the
  ministry when core clinical services launched in 2021-22 report to the Central Resource Team",
  never as "if you applied in 2021-22".
