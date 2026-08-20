# York SUB-B / FINDER 14 — Axis N3: disability camps by FACILITY GEOGRAPHY, operator-blind

STATUS: **COMPLETE / CONVERGED** (2026-08-19). Written early per the brief and re-saved five times
as work landed. WebSearch ceiling **not** reached (3 calls used) — this sweep is converged, not truncated.

**Result in one line:** two independent complete enumerations (MyCommunityHub's 1,136-programme
catalogue and the Ontario Camps Association's 468-camp directory), filtered by **facility address**
rather than operator name, found **three disability camps at York facilities that the sweep did not
carry** — Shadow Lake Centre (now with its full 2026 fee schedule, session calendar and an
invisible-to-platform PA-day camp), **Kayla's Children Centre in Thornhill/Vaughan** (an entire
missing organisation: day camp, brand-new overnight camp, **a $50/night overnight respite apartment**,
and **a CWELCC-capped camp fee worth ~$2,700 a summer**), and **Camp Reena** — plus five verified
absences and two domain traps.

**Axis premise:** a camp sits in York whether or not its operator does. Enumerate by FACILITY
ADDRESS + POSTAL CODE (York = `L`, Toronto = `M`), never by operator name.

**Method headline:** the MyCommunityHub REST API (base `https://api.v2.mycommunityhub.ca/api`,
discovered by finder 07 / candidate Y229) carries a `location.addresses[].postalCode` and
`city` on **every** programme record, and a `category` taxonomy whose node **id 1 = "Camps"**.
That makes an **operator-blind, facility-geography enumeration mechanically possible** — the
exact query no prior modality ran. Results below.

---

## CANDIDATES

### N3-1 ⭐ Shadow Lake Centre (Community Living Toronto) — 2026 FEE SCHEDULE + SESSION CALENDAR EXTRACTED
- **What it is:** a 300-acre year-round overnight camp for people with an intellectual disability at
  **15041 Ninth Line, Whitchurch-Stouffville ON L4A 3E4** — summer overnight camp, plus **weekend
  camps and week-long camps Sept–Dec**, sold at four staff-support ratios.
- **Who runs it:** Community Living Toronto (charity). **Toronto operator, York facility.** The
  MCH agency record for Community Living Toronto carries postal `M5R 2S7` / `M5T 1H7` — so an
  agency-postal filter puts this camp in Toronto and a facility-postal filter puts it in York.
  **This single record is the axis's whole justification.**
- **Catchment:** the camp is destination-based, not catchment-gated. centralhealthline record
  131581 states "Area Served: York Region" (already recorded by critic 2). Nothing in the
  operator's own 2026 programme prose restricts by residence.
- **Disability hook — QUOTED, first-party (operator-authored programme record, MCH id 54551 / 54549 / 54542):**
  *"Shadow Lake Centre is committed to inclusivity and accessibility. Our staff are trained to
  support **individuals with developmental disabilities**, and we take pride in creating a
  welcoming space where everyone can belong, grow, and thrive."*
  (Registry leg, already carried by critic 2: *"Ages 7 years of age and older and have an
  intellectual disability."*)
- **Ages:** every 2026 programme record is `minAge 7`, `maxAge 100` — **7+, no upper bound**. In
  scope 7–65.
- **⭐ NEW — 2026 FEE SCHEDULE, taken from the operator's own live registration records
  (`price` field, MCH `/api/programs`):** pricing is **by staff-support ratio**, not by session:

  | Session type | 1:1 | 3:1 | 4:1 | 5:1 | 8:1 |
  |---|---|---|---|---|---|
  | Week-long camp (Mon–Fri) | **$3,750** | **$2,500** | **$2,300** | **$2,200** | — |
  | Weekend camp (Fri–Sun) | **$2,000** | **$1,250** | — | **$1,000** | — |
  | Summer overnight week (Sat–Fri) | — | — | — | — | **$2,250** |

- **⭐ NEW — 2026–27 SESSION CALENDAR (all dated, all first-party operator records):**
  - Summer 2026 season `2026-06-14 → 2026-09-03`: Week 9 *"Steps to Independence Week 1"*
    **Aug 16–22**; Week 10 *"Steps to Independence Week 2"* **Aug 23–29** (8:1, $2,250).
  - Fall 2026 season `2026-09-01 → 2026-12-31`:
    - **Weeklong** *Fall Adventure Week* **Sep 21–25** · *Friendsgiving Week* **Oct 19–23** ·
      *Music Week* **Nov 16–20** · *Winter Holiday Camp* **Dec 18–22**
    - **Weekend** *Science Weekend* **Oct 2–4** · *Hallo-Weekend* **Oct 30–Nov 1** ·
      *Fall Learn-to-Bake Weekend* **Nov 6–8** · *Fall Superhero Weekend* **Nov 27–29** ·
      *Winter Wonderland Weekend* **Dec 4–6**
- **⭐ RESPITE VALUE — the load-bearing fact for a caregiver.** Every one of these is an
  **overnight** stay. Nine fall/winter sessions between Sep 21 and Dec 22, 2026 — five weekends
  and four full Mon–Fri weeks — is, in caregiving terms, **a standing year-round overnight
  respite calendar for an adult or child with a developmental disability, bookable online.**
  York's `respite_provider` cell is answered by Y002 (Respite Now, in-home); this is the
  **out-of-home overnight** half, and it is in York.
- **⭐ SPEND ROUTE (Passport / SSAH):** registration is on **mycommunityhub.ca**, which candidate
  Y229 established is wired to **MyDirectPlan** (`window.mdpLoginUrl = "https://mydirectplan.com/web/"`)
  and banners Passport/SSAH funding. So these camp fees are **Passport-spendable through the
  platform's own claim loop** — find, pay, claim. The ratio pricing is what makes it work:
  a family with a small Passport allocation buys 5:1 at $1,000/weekend.
- **⭐ NEW — CAPACITY / DEMAND SIGNAL.** Status per record: **every 1:1 session is `Closed`**
  (Sep 21–25, Oct 19–23, Nov 16–20, Dec 18–22, and all five weekends); the 3:1 / 4:1 / 5:1
  sessions are `Open`. **The highest-support tier sells out first and is gone by mid-August for
  the whole fall.** A caregiver told "there's an overnight camp in Stouffville" in October is
  being told something that is only half true for a high-support child.
- **How to apply, quoted:** register on **mycommunityhub.ca** for Camp Programs. Online
  registration windows are published per session (e.g. Winter Holiday Camp opened
  `2026-07-20 17:00Z`, closes `2026-12-14 05:00Z`). Waitlist is enabled (`isWaitListAllowed: true`).
- **URLs:**
  - `https://api.v2.mycommunityhub.ca/api/programs?pageSize=500&pageNumber=1..3` — LOADED-OK, JSON, totalCount **1137**
  - `https://api.v2.mycommunityhub.ca/api/programs/54551` (and 54549, 54542) — LOADED-OK, JSON, carries the eligibility prose in a URL-encoded `description`
  - `https://api.v2.mycommunityhub.ca/api/agencies?pageSize=100` — LOADED-OK, JSON, totalCount **42**
  - `https://api.v2.mycommunityhub.ca/api/locations/17` — **401** (auth-gated; the location object is reachable only nested inside a programme record — noted for the next agent)
  - first-party site leg: see hunt record
- **Contact:** `shadowlake.office@cltoronto.ca` (published inside the operator's own 2026
  programme description) · 905-640-6432 · 15041 Ninth Line, Whitchurch-Stouffville L4A 3E4.
- **Currency evidence:** operator-authored programme records carrying **Dec 2026 session dates**,
  a **2026 fee schedule**, live `spacesRemaining` and per-session `Open`/`Closed` status, and
  registration windows opened `2026-07-20`. This is a **first-party dated signal**, not a registry echo.
- **⭐⭐ FIRST-PARTY OWN-SITE LEG — shadowlakecentre.ca, and it CONTRADICTS the platform on price.**
  Sitemap enumerated (`/sitemap.xml`, LOADED-OK, **28 URLs**); the fee page is `/camp-fees-2026`.
  - **`/camp-fees-2026` — LOADED-OK. SUMMER CAMP 2026 (per week) is priced on a SIX-tier ratio
    ladder the platform never exposes:** **1:1 $5,500 · 2:1 $3,750 · 3:1 $3,000 · 4:1 $2,750 ·
    5:1 $2,500 · 8:1 $2,250.** MyCommunityHub listed only the **8:1 $2,250** tier for summer.
    **⚠ A finder who priced summer camp off the platform would have told a family the top-support
    week costs $2,250. It costs $5,500 — 2.4× the platform figure.** Year-round week-long and
    weekend prices on the own site match the platform exactly (1:1 $3,750 / 3:1 $2,500 / 4:1 $2,300 /
    5:1 $2,200; weekend 1:1 $2,000 / 3:1 $1,250 / 5:1 $1,000), so the discrepancy is summer-specific.
  - **Check-in/out, quoted:** *"Check-in: Monday 12–2 p.m. (lunch not included); Check-out: Friday
    10 a.m.–2 p.m."*
  - **⭐ SUBSIDY — QUOTED, and it is a NEGATIVE a caregiver needs before they plan:**
    *"Financial assistance through Shadow Lake is not available at this time; however, families may
    secure a spot with a deposit and complete payment at a later date or request an
    installment-based payment plan if needed."* The page instead routes families to **two external
    subsidy doors**: the **Choices that Can Change Lives Fund** (see N3-1b) and *"the Ontario Camps
    Association subsidies page."*
  - **`/camp-support-ratios` — LOADED-OK.** Ratios are defined by staffing, **not** by disability
    level — e.g. 1:1 = *"one dedicated staff member who supports them from morning until bedtime"*;
    8:1 = *"designed for more independent campers who require minimal staff supervision."*
    **No ratio carries a medical, disability-severity or age gate.** So the family self-selects the
    tier, and the tier sets the price — which is why the ratio table IS the fee schedule.
  - **`/welcome-to-shadow-lake-centre` — LOADED-OK. The offer split, quoted:**
    *"**Summer Camps** for people with an intellectual disability · **Year-Round Camps** for people
    with an intellectual disability · **PA Day Camps** for children and youth of **all abilities**"*,
    *"Since **1965** … proudly owned and operated by Community Living Toronto"*, *"Each summer
    (June-August), the camp comes alive with **over 500 campers** and **100 dedicated staff**"*,
    *"Our **Year-Round Camps (September–April)** extend the joy of summer … with **Day, Weekend,
    and Week-Long camps**."*
    **Site/accessibility, quoted:** *"two fully furnished houses, seven cozy cabins, a dining hall,
    and a commercial kitchen"* on a *"lakeside property"*. Local ties named: **Whitchurch-Stouffville
    Fire and Emergency Services** and the **Whitchurch-Stouffville Museum & Community Centre** — an
    independent, non-registry corroboration that the site is embedded in its York municipality.
  - **`/summer-camp` — LOADED-OK. Serves *"people with an intellectual disability"*; 2026 season =
    **10 weekly sessions, June 21 → August 29 2026**, themed ("Way Back Week" … "Steps to
    Independence Week 2"); staff provide **"24-hour support"**; *"70% capacity and welcoming all
    support levels."***
  - **⭐ `/pa-day-camp` — LOADED-OK. A WHOLE SESSION TYPE THAT IS INVISIBLE ON THE PLATFORM.**
    *"children ages 5 and up"*, **all abilities**, **$75 per day**, **8:00 a.m.–5:00 p.m.**,
    2026 dates **January 30 · June 5 · June 26**. **Registration is NOT on MyCommunityHub** —
    *"contact us directly at 905-640-6432 or Shadowlake.office@cltoronto.ca"*. **This is the axis's
    second measured lesson: the platform enumeration is not the whole camp.** For a working parent
    a PA-day is precisely the day childcare collapses, and $75 for 8am–5pm is the cheapest
    disability-inclusive option this sweep has priced anywhere in York.
  - **`/year-round` — LOADED-OK. Accessibility, quoted:** *"Participants who need personal support
    staff are **more than welcome to bring them along**."* Weekend camps run **Friday–Sunday with
    up to 10 campers**; day camps **9 a.m. to 4 p.m.**
  - **`/latest-news` — LOADED-OK. ⭐ DATED FIRST-PARTY CURRENCY: "Media Release **May, 2026** —
    Spring 2026 Newsletter"**, naming *"Summer Camp 2026: Registration updates"*, a **"Doors Open
    2026"** community open house on **June 6th**, and a featured programme *"Steps to Independence
    Weeks"* — the same programme the platform sells as Aug 16–22 / Aug 23–29. **Two independent
    first-party artefacts corroborate each other.**
  - **`/healthandsafety` — LOADED-OK, dated "Health and Safety **2026**".** Tick/Lyme protocol;
    *"Our staff are trained to support campers and respond to tick bites following Shadow Lake
    Centre's health and safety procedures"*; *"you will not need to provide proof of COVID-19
    receipts unless requested."* **Note the accessibility gap: the page covers ticks and COVID and
    says nothing about mobility access, medication administration or nursing** → stays a PHONE item.
- **Confidence:** high.
- **Modality + provenance:** MCH REST API, filtered on `location.addresses[].city` ∈ the nine
  York municipalities and on `category.id == 1 ("Camps")`; then the operator's own sitemap.
- **New?** The ENTITY is critic 2's F2-2 (not in the carried inventory). **Everything in this
  block below the eligibility quote is new** — critic 2 explicitly deferred the fee schedule
  ("fee schedule via mycommunityhub/phone"). It is now extracted, dated, and no longer a phone item.
- **DISPOSITION: SHIP** — extends F2-2 from an entity to a bookable, priced, dated,
  Passport-spendable year-round overnight respite offer. Ship as one programme row with the
  ratio fee table; the ratio-pricing structure is the caregiver-actionable fact.

### N3-1b Choices that Can Change Lives Fund (Community Living Toronto) — the subsidy door Shadow Lake's own fee page names
- **What it is:** a wish/needs grant fund. **Surfaced only because Shadow Lake's `/camp-fees-2026`
  page names it as the funding route after stating its own financial assistance is unavailable.**
- **Who runs it:** Community Living Toronto. **20 Spadina Rd, Toronto ON M5R 2S7** — an **M** postal,
  i.e. a Toronto fund, reached through a York facility's fee page.
- **Disability hook — QUOTED:** *"Granting wishes and making dreams a reality for **people with an
  intellectual disability**."*
- **What it pays for — QUOTED:** *"From trips to tutoring, to a bicycle or a baseball glove, dreams
  and goals can come true!"* and it provides *"relief and **respite** support"* to families.
- **⭐ CURRENCY — a dated PAUSE, which is exactly the "quietly ended but live-looking page" class
  the brief points at:** *"The Choices that Changes Lives fund is **taking a pause** and will be
  accepting new applications in **October 2026**."* Shadow Lake's fee page still advertises the old
  cadence (*"applications twice yearly with deadlines of March 31 (spring) and September 30 (fall)"*).
  **The two first-party pages disagree, and the fund's own page is the later, governing one.**
  A family sent by the camp to a Sept 30 deadline would find a paused fund.
- **Catchment:** **NOT STATED on the fund's page.** This is its failing leg — whether a York-resident
  family who is not a Community Living Toronto service recipient can apply is unestablished.
- **URLs:** `https://www.choiceschangelives.ca/` — LOADED-OK · `application.html` referenced on-page,
  not yet loaded.
- **Contact:** 20 Spadina Rd, Toronto ON M5R 2S7 · 647-426-3220 · fax 416-968-7320 · fundraising@cltoronto.ca.
- **New?** `grep -rin "choices that can change\|choiceschangelives" notes/ data/` → **ZERO HITS.**
  Not in Layer 1, not in the pool, and **not in `notes/provincial_funder_register.md`** — despite that
  register being declared built. Recorded as a register gap, not swept further (standing-facts rule).
- **DISPOSITION: NEEDS-VERIFICATION** — fails test 3 (no documented catchment). Two actions for the
  build: (a) settle whether York families are eligible; (b) **correct the stale deadline that Shadow
  Lake's own fee page publishes.** Hand the register gap to whoever owns `provincial_funder_register.md`.

### N3-2 ⭐ Kerry's Place Autism Services — York camps at 17345 Leslie St, Newmarket L3Y 0A4
- **What it is:** day camps and a clinical ABA camp run out of Kerry's Place's **Newmarket** office.
- **Who runs it:** Kerry's Place Autism Services (charity). **Already carried as an ORG
  (`loc_kerrys_place`) — these priced, dated camp programmes are not carried.**
- **Catchment:** programme titles are branded "- York -"; delivery address is Newmarket.
- **Disability hook — QUOTED first-party:** *"Kerry's Place camp services give **Autistic children
  and youth** full days of fun and games with new friends."*
- **Ages / fees / sessions (operator's own records):**
  - **Summer Break Camp – York – Ages 5-8** — **$200**, ratio *"2 staff and 5 participants"*,
    **Aug 17–21 2026**, 9:00–16:00, registration closed Aug 10 2026. `spacesRemaining: 0` (full).
  - **Summer Break Camp – York – Ages 12-16** — **$200**, same ratio, **Jul 27–31 2026** (record
    reachable only via `/api/programs/47959`; it has aged out of the list endpoint).
  - **ABA Winter Camp – York – Ages 8-12** — **$1,980**, ratio *"3 participants to 1 staff"*,
    **Dec 21–23 2026**, 9:00–15:00, registration closes **Nov 9 2026**, status `Open`.
  - **The Rec Room – York – Ages 8-12** — **$220**, **Oct 14 – Dec 16 2026**, status `Open`
    (season *"Rec/Respite Groups and Camps 2026-2027"* — respite-framed by the operator itself).
- **⭐ FUNDING ROUTE, QUOTED:** *"This program is overseen by a Registered Behaviour Analyst and
  is an **eligible expense under Core Clinical Services (CCS) within the Ontario Autism Program
  (OAP)**."* — i.e. the $1,980 ABA Winter Camp is **OAP-fundable**, and the $200/$220 rec camps
  sit in the operator's own **"Rec/Respite"** season, i.e. the Passport/SSAH lane.
- **Respite value:** day camp only (9:00–16:00) — daytime respite, not overnight.
- **Accessibility:** not stated in the programme prose → PHONE.
- **URLs:** `https://api.v2.mycommunityhub.ca/api/programs/47958` · `/47959` · `/54870` · `/55583`
  — all LOADED-OK, JSON. Registered-address corroboration: MCH agency record for Kerry's Place
  carries `L4G 1W9` (**Aurora** — this operator is itself a York body).
- **Contact:** 17345 Leslie St, Suite 200, Newmarket ON L3Y 0A4 (from the address record).
- **Currency evidence:** a **Dec 2026** camp with a **Nov 9 2026** registration deadline, `Open`,
  in a season labelled 2026-2027. First-party, dated, forward-looking.
- **Confidence:** high (entity + prices + dates); medium on whether these recur annually.
- **New?** Org carried; **camps, fees, the OAP-CCS eligibility line and the Rec/Respite framing are new.**
- **DISPOSITION: DEPTH** — attach to `loc_kerrys_place` as its York camp/respite offer. The
  quoted **OAP Core Clinical Services eligibility** is the highest-value fact here: it tells a
  parent an autism camp fee is claimable against OAP funding they already hold.

### N3-3 ⭐ Camp Reena (Reena) — summer day camp, Vaughan/Thornhill
- **What it is:** an eight-week summer day camp for people with developmental disabilities, sold
  at three staff-support ratios.
- **Who runs it:** **Reena** — a Vaughan body (MCH agency postal `L4J 8G6`), site
  **Toby & Henry Battle Developmental Centre, 927 Clark Ave W, Thornhill (Vaughan) ON L4J 8C1**.
- **Disability hook:** the camp record itself carries **NO eligibility prose** — the description is
  activity copy only → **flag NO-ELIGIBILITY-PROSE on the camp record.** The disability hook comes
  from the platform gate (MCH: *"created to help people with developmental disabilities or autism"*)
  and from Reena's own mandate → needs a first-party quote from reena.org. See disposition.
- **Ages:** the camp records carry `minAge 0 / maxAge null` (unset). Reena's co-located **Outreach
  Fall 2026** clubs at the same address are age-banded 6+/7+/10+/17+ → camp ages = PHONE / first-party.
- **⭐ Schedule, QUOTED first-party:** *"Summer Camp Reena 2026 Schedule Times: Daily 9am – 4pm
  Week 1: June 29 - July 3 (no camp July 1) … Week 8: August 17 - August 21"* — **eight weeks,
  day camp, 9–4.** Activity prose: *"Campers take weekly trips to exciting places including: Wild
  Water Works, The Toronto Zoo, UPLA, beaches, splash pads & more."*
- **Fees:** the three camp records carry `price 0.0` and no dates — **the platform record is a
  registration shell, not a price list.** Ratio tiers exist (1:1, 1:1½, 1:3) but are unpriced here.
  Reena's co-located Fall 2026 Outreach clubs at the same address ARE priced by the same ratio
  ladder ($816 at 1:1 / $1,224 at 1:1½ / $484.50 at 1:3 for an 8-week evening club), which
  establishes the pricing MODEL but not the camp's numbers → **camp fee = NEEDS-VERIFICATION.**
- **Respite value:** day camp, 9–4, eight consecutive weeks — the full summer, daytime.
- **URLs:** `https://api.v2.mycommunityhub.ca/api/programs/48318` — LOADED-OK (1:1 tier; carries the
  schedule prose) · list records 48821 (1:1½), 48822 (1:3) — present in the list endpoint ·
  `https://api.v2.mycommunityhub.ca/api/programs/48321` — **404 `ProgramNotFound`** (an id I guessed; recorded as a null probe).
- **Currency evidence:** registration window `2026-02-20 → 2026-08-14`, status `Open`, 2026 dates —
  first-party but **now expired for 2026**; a 2027 signal is not yet published.
- **Confidence:** medium — entity and schedule solid, fee and ages and eligibility prose absent.
- **New?** Reena appears nowhere in the York inventory and (per critic 2's name-presence grep)
  nowhere in the pool. **The operator AND the camp are both new.**
- **DISPOSITION: NEEDS-VERIFICATION** — the camp is real, dated and York-sited, but it fails test 4
  (no quoted eligibility prose on the record) and has no published fee. Needs one first-party pass
  on reena.org for eligibility prose + 2027 fees. **Reena itself is a separate, larger gap: a major
  Vaughan developmental-services and supportive-housing operator with no row and no pool candidate.**

### N3-6 ⭐⭐ Kayla's Children Centre — "Camp 18" — 36 Atkinson Ave., Thornhill (VAUGHAN) ON L4J 8C9
- **What it is:** a summer camp attached to Kayla's Children Centre (the former **Zareinu Educational
  Centre**), for children with a wide range of disabilities, on a **York** site.
- **Who runs it:** Kayla's Children Centre (charity).
- **⭐ Disability hook — QUOTED from the OCA record:** the camp serves participants
  *"**6 weeks to 21 years who have a wide range of disabilities** and provides a variety of
  speci[alized services]"*. **This is eligibility prose, not a title inference — the camp exists FOR
  disabled children.**
- **Ages:** **6 weeks to 21 years** — the widest age band any camp in this sweep publishes, and it
  reaches down to **infants**, which is unusual and caregiver-relevant.
- **Declared supports (OCA `supports` taxonomy, 13 of 16 nodes):** ADD/ADHD · Autism Spectrum
  Disorder · Behavioral or Emotional Concerns · Blind or Partially Sighted · Cancer · Deaf or
  Hard-of-Hearing · **Deafblind** · Developmental Disabilities · Dietary Restrictions · Genetic
  Disorders · Learning Disabilities · Physical Disabilities · Tourette Syndrome.
- **Subsidy — QUOTED:** *"Financial Subsidy Program — This program offers subsidies. Contact them
  for more information."*
- **Contact:** 36 Atkinson Ave., Thornhill ON **L4J 8C9** · baila@kaylas.org · site
  `kaylaschildrencentre.org` (all from the OCA record).
- **URLs:** `https://ontariocampsassociation.ca/program/kaylas-children-centre-camp-18/` — LOADED-OK.
- **⭐⭐ FIRST-PARTY LEG COMPLETE — kaylaschildrencentre.org, and KCC is far bigger than a camp.**
  Sitemap enumerated (`/wp-sitemap.xml` → `/wp-sitemap-posts-page-1.xml`, LOADED-OK, **113 pages**).
  - **`/about/` — LOADED-OK, page-dated `2026-05-28`. THE ELIGIBILITY PROSE, verbatim:**
    *"Kayla's Children Centre is a school, therapy clinic, recreation and respite centre, and camp
    for **children with disabilities and complex medical needs**. Our centre supports **children
    aged 6 weeks to 21 years** and provides a variety of specialized programs to help every child
    thrive."* Programme list, quoted: *"a licensed daycare and specialized school; an accredited
    high school; an on-site therapy clinic; early intervention for infants; **overnight and weekend
    respite**; adapted sports; life skills programs for teens; a state-of-the-art hydrotherapy pool"*.
    **Test 4 passes on first-party prose, not on a registry echo.**
  - **⭐⭐ `/camp/` — LOADED-OK, page-dated `2026-01-16`. THE COMPLETE 2026 FEE SCHEDULE, verbatim
    table — and it contains a CWELCC rate, which is the single most valuable number on this axis:**

    | Camp18 Day Camp (Thornhill site) | Dates | **CWELCC rate (ages 2–5)** | Rate (age 6+) |
    |---|---|---|---|
    | Main Division Session 1 | **June 30 – July 31, 2026** | **$585** | **$3,312** |
    | Main Division Session 2 | **August 4 – 14, 2026** | **$233.75** | **$1,325** |
    | Main Division Bonus Week | **August 17 – 21, 2026** | **$115** | **$800** |
    | Adventure Teen Division Session 1 | June 30 – July 31, 2026 | — | $3,312 |
    | Adventure Teen Division Session 2 | August 4 – 14, 2026 | — | $1,325 |

    **⭐ CWELCC — the $30M fact.** A five-week disability day camp costs **$585 instead of $3,312**
    for a child aged 2–5 — **an 82% reduction**, because KCC's daycare licence pulls the camp inside
    the **Canada-Wide Early Learning and Child Care** fee cap. The **`/respite-camp/` page states it
    outright:** *"**Fees covered as part of the CWELCC subsidy system for students under 6**."*
    **Antonio's coverage checklist has a `camp_subsidy` cell. CWELCC-as-camp-subsidy is a route into
    it that no finder on this sweep has named, and it is worth ~$2,700 per child per summer.**
  - **⭐ `/camp/` also publishes CAMP LIONHEART — a brand-new OVERNIGHT camp, first season 2026:**
    | Camp Lionheart Overnight Camp | Dates | Rate |
    |---|---|---|
    | Main Division | **August 3 – 13, 2026** | **$2,500** |
    | Adventure Teen Division | **August 17 – 25, 2026** | **$2,000** |
    Quoted: *"Camp Lionheart is our **new overnight camp in Muskoka**, visit camplionheart.ca to
    learn more!"* — **facility is Muskoka (out of York), operator and intake are Vaughan.** The
    mirror image of Shadow Lake, and in scope under the brief's "bodies serving the area from
    outside it" rule: a Vaughan family books it through a Vaughan office.
  - **⭐ `/muskoka-press-release/` — LOADED-OK. Dated, independent-grade currency:** *"**VAUGHAN, ON,
    Feb. 21, 2025 /CNW/** – Kayla's Children Centre (KCC) … announced today that they have purchased
    the **Camp Tamarack property in Muskoka** … the **only Jewish overnight camp for children with
    disabilities and complex medical needs in the country** … **KCC has their sights set on opening
    in summer 2026**."* (750 acres; Camp Tamarack, Bracebridge, operating since 1981, closed after
    its 2025 season.) **The 2026 dates and rates on `/camp/` confirm the opening actually happened** —
    an announced plan and its delivery, both first-party, both dated. CEO **Yaffi Scheinberg**
    (yaffi@kaylas.org); Director of Marketing **Mira Lax** (mira@kaylas.org).
  - **⭐⭐ `/respite/` + `/respite-apartment/` + `/respite-camp/` — LOADED-OK. A PRICED OVERNIGHT
    RESPITE BED IN VAUGHAN.**
    - `/respite/` (page-dated `2025-10-20`), quoted: *"Having a child with a disability can be
      overwhelming and stressful. We provide opportunities every week … Programs that we offer
      include adapted sports and activities, a **Sunday drop-off program**, and **weekly sleepovers
      in our respite apartment**."*
    - `/respite-apartment/` is a **live payment form**: *"Respite Apartment Payment … **Cost Per
      Night … Price: $50.00 CAD**"*, with card-expiry years running 2026→2045 (i.e. currently
      transacting). **$50 a night for an overnight respite bed, weekly, in Thornhill.**
    - `/respite-camp/` (page-dated `2025-02-14`), quoted: *"Respite camp is best suited for
      **preschool-age children and those in our Skills and Applied tracks**. Acceptance to respite
      camp is **contingent on staffing availability and fit**. … **Purim and Passover respite •
      $90/day** · **June respite • $360** · *Fees covered as part of the CWELCC subsidy system for
      students under 6."*
    - **This answers York's `respite_provider` cell from a third direction:** Y002 (Respite Now) is
      in-home matching, N3-1 (Shadow Lake) is out-of-home overnight camp, and **KCC is a weekly
      overnight respite apartment at a published nightly rate.** Antonio carries none of the three.
  - **`/winter-camp/` — LOADED-OK, page-dated `2025-09-17`.** *"Camp18 Winter Camp offers a magical
    winter break experience at the end of December, set in an **accessible, welcoming environment**
    … swimming in our **state-of-the-art hydrotherapy pool**, skating, and sledding … **music therapy,
    art, and yoga**."* Dates published are **Winter Camp 2025: December 22, 23, 24, 29, 30, 31 &
    January 2** — ⚠ the 2026 winter dates are **not yet posted**; treat the December offer as
    expected-but-unconfirmed.
  - **⭐ `/intake/` and `/new-camper/` — LOADED-OK, both page-dated `2026-06-24`. The live intake
    form is itself the currency proof and it names the current offer set:** *"I am interested in:
    **Camp 18 Day Camp · Camp Lionheart Overnight Camp · School**"*. The form collects *"Diagnosis …
    Medical History … level of communication … level of mobility … level of independence with
    dressing, showering, toileting, feeding … Sensory Concerns … Safety Concerns"* — a genuine
    complex-needs intake, which corroborates the "complex medical needs" claim.
    ⚠ **It also asks: *"My child has at least one Jewish parent — Yes/No"* and *"Jewish Community
    Affiliation"*.** The site nowhere states this is a *gate*, and the OCA listing declares no
    religious restriction — **but a caregiver deserves to know the question is asked. Whether
    affiliation is required is a PHONE item; do not assert either way in a row.**
  - **`/lionheart-medical/` (Camp Lionheart Medical Policies) — LOADED-OK, page-dated `2026-04-28`**
    (content is behind an embed; existence + date recorded). `/fees/` "Fee Schedule" — LOADED-OK,
    page-dated `2026-02-20`, **content likewise embedded and not extractable by fetch → PHONE/browser.**
  - **Also on-site (beyond this axis, flagged for whoever owns provider depth):** licensed
    therapeutic **daycare**, a **specialized day school + accredited high school**, an on-site
    **therapy clinic** (PT incl. **CME-MEDEK**, OT, SLP, **ABA**, music therapy, social-skills
    groups), **early intervention for infants** (The Silver Family Early Intervention Program),
    a **hydrotherapy pool** with **private adapted swimming lessons**, infant hydrotherapy, quiet
    swim and family swim, **AquaSport**, a sensory gym, an accessible playground, and a
    **KCC Jewish Day School Scholarship Fund** (`/funding/`).
- **Contact (first-party):** **36 Atkinson Avenue, Thornhill ON L4J 8C9** · **905-738-5542** ·
  office@kaylaschildrencentre.org / office@kaylas.org · camp contact baila@kaylas.org ·
  **Charitable Reg. No. 12646 2332 RR0001** · applications via
  `https://kaylaschildren.campintouch.com/ui/forms/application/camper/App`.
- **Currency evidence:** **five independently dated first-party artefacts** — `/about/` 2026-05-28 ·
  `/intake/` + `/new-camper/` 2026-06-24 · `/lionheart-medical/` 2026-04-28 · `/fees/` 2026-02-20 ·
  `/camp/` 2026-01-16 — plus a **complete 2026 fee schedule with 2026 session dates** and a live
  payment form. Currency rule satisfied several times over.
- **New?** Kayla's Children Centre / Zareinu appears **nowhere** in the inventory and (per critic 2's
  own name-presence grep across the pool, which explicitly tested "Kayla/Zareinu") **nowhere in the
  pool**. **Entity, camps, respite apartment and CWELCC route are all new.**
- **DISPOSITION: SHIP** — and **ship the ORGANISATION, not just the camp.** This is the largest
  single miss the axis found: a disability-specific children's centre in **Vaughan** running a school,
  a therapy clinic, a day camp, a brand-new overnight camp, and a **$50/night overnight respite
  apartment**, with a **CWELCC-capped camp fee**, invisible to eleven prior finders because nobody
  enumerated camps by facility address. Recommend one org row (`loc_`) plus programme rows for
  **Camp18 Day Camp** (with the CWELCC rate), **Camp Lionheart Overnight**, and the **respite
  apartment / respite camp**. **Charitable registration number published → entity test passes
  independently of any directory.**

### N3-7 ⭐ Autism Ontario — Kids Camp (Camp AOK) & Adult Summer Program — postal L4S 1L2
- **Disability hook — QUOTED:** declared support is a single node, *"**Autism Spectrum Disorder**"*,
  and the record states the programme *"provides each participant with **their own counselor**"* —
  i.e. **1:1 staffing as the default**, not an add-on.
- **Ages:** *"**4 – 17 years**"* for Kids Camp; a separate **Adult Summer Program** is named in the title.
- **Subsidy — QUOTED:** *"This program offers subsidies. Contact them for more information."*
- **Contact:** phone **416-246-9592** · `www.autismontario.com` · address published as
  **postal code only: "L4S 1L2"**.
- **URLs:** `https://ontariocampsassociation.ca/program/autism-ontario-kids-camp-camp-aok-adult-summer-program/` — LOADED-OK.
- **⚠ GEOGRAPHY CAVEAT — the axis's own trap, running in reverse.** **L4S is a York FSA
  (Richmond Hill).** But the pool already carries **Y112 Autism Ontario — Central East Region office
  (Richmond Hill)**, and a **416** phone number on a York postal is a mismatch. The record publishes
  **no street address at all**, so it is not established whether L4S 1L2 is a *camp site* or merely
  the *regional office* that administers a camp held elsewhere. **A finder trusting the postal code
  alone would place a camp in Richmond Hill on no evidence.** Recording the doubt explicitly.
- **DISPOSITION: NEEDS-VERIFICATION** — fails test 5 (no verifiable street address) and the facility
  geography is unsettled. Attach to **Y112** as its camp offer, and settle the site before any row
  claims a York location. The **1:1-counsellor** and **adult** facts are the valuable parts either way.

### N3-8 Mainstream York camps that DECLARE disability accommodation — a whole class, deliberately NOT shipped
The OCA `supports` taxonomy is **self-declared accommodation capacity, not eligibility prose.**
Thirteen further camps sit at genuine York facility addresses and tick multiple disability nodes,
but **none of them exists for disabled campers** — they are ordinary camps saying "we can take your
child". Under the standing disability-relevance inclusion rule these are **routing knowledge, not
rows**. Listed once so the next agent does not re-walk them, with facility address and declared nodes:

| Camp | Facility address (York) | Declared support nodes | Type |
|---|---|---|---|
| **Camp Robin Hood** | Markham **L6B 1A8** | 11 incl. Developmental, Deaf/HoH, Physical, Cancer, Tourette | Day |
| **Rouge Camps (Woodbridge)** | 200 Lawford Rd, Woodbridge **L4H 0Z5** | 10 incl. Deafblind, Developmental, Physical | Day |
| **Rouge Camps (Unionville)** | 75 Waterbridge Lane, Unionville **L3R 4G3** | 11 incl. Developmental, Physical | Day |
| **Rouge Camps (Richmond Hill)** ⚠ *slug says Richmond Hill; the address is 360 Thomas Cook Ave, **Maple = VAUGHAN** L6A 4M1* | Maple **L6A 4M1** | 13 nodes | Day |
| **Eco Camp @ Chimo** | 8205 McCowan Rd, Markham **L3P 3J3** | 14 nodes incl. Deafblind; focus tagged **"Special Needs"**; contact **jmcgarr@markham.ca** | Day, all 4 seasons |
| **Willowgrove Day Camp** | 11737 McCowan Rd, Stouffville **L4A 4C3** | 7 incl. Autism, Developmental, Mental Health; **subsidies offered**; 1–8 week sessions, ages 4–14 | Day |
| **Willowgrove Outdoor Education Centre** | same site **L4A 4C3** | 6 incl. Autism, Developmental, Mental Health | Day, all 4 seasons |
| **Camp Katonim** | 92 Pine Post Rd, **Keswick (GEORGINA) L4P 3C8** | ADD/ADHD, Behavioral/Emotional, Developmental, LD; *"Bussing is available. **Overnight programs are also offered**"* | Day + overnight |
| **Kettleby Valley Camp & Outdoor Centre** | 609 Kettleby Rd, **Kettleby (KING) L7B 0C9** | ADD/ADHD, Autism | Day |
| **Kettleby Valley Camp & Outdoor Education Centre** *(2nd record, same site)* | **L7B 0C9** | none listed | **Day + Overnight** |
| **Lubavitch Day Camp** | Thornhill (Vaughan) **L4J 3V9** · 905-731-7000 | 7 incl. Autism, Developmental, Physical; **subsidies offered** | Day |
| **Adventure Camp (YPCE)** | 19794 Highway 48, **Mount Albert (EAST GWILLIMBURY) L0G 1M0** · daycamp@ypce.com | **13 nodes** — the widest declaration of any mainstream York camp; **subsidies offered**; ages 4–13, 2-week sessions | Day |
| **Royal Canadian Riding Academy** | 4252 Davis Drive, **Cedar Valley L0G 1E0** | ADD/ADHD, Autism, Facial Differences, LD | Day |
| **Trails Youth Initiatives** | 15599 Warden Ave, Stouffville **L4A 2M9** | Behavioral/Emotional, LD, **Mental Health**; **OVERNIGHT ONLY, 2-week sessions, ages 12–15+** | Overnight |
| **Richmond Hill Country Club Day Camp** | 8905 Bathurst St **L4C 0H4** | ADD/ADHD, Diabetes, LD | Day |
| **Discovery Day Camp (TMS/Lauremont)** | 8569 Bayview Ave, Richmond Hill **L4B 3M7** | ADD/ADHD, Dietary | Day |
| **TRCA – Lake St. George Field Centre** | 950 Bethesda Sideroad, Richmond Hill **L4E 3G2** | LD | Day + Overnight |
| **Pickering College – Hilltop Summer Discovery** | 16945 Bayview Ave, Newmarket **L3Y 4X2** | none | Day + Overnight |
| **Robin Hood Leadership Centre** | 10243 Reesor Rd, Markham | none | Day |

- **DISPOSITION: OUT-OF-SCOPE (as rows), KEEP (as routing knowledge).** Two are worth a second look
  by whoever owns recreation depth: **Eco Camp @ Chimo** is a **City of Markham** camp (municipal
  email, "Special Needs" focus, runs in all four seasons) that likely belongs with pool candidate
  **Y026 Camp Inclusion Services — City of Markham**; and **Trails Youth Initiatives** is the only
  *overnight* mental-health-declaring camp in York outside Shadow Lake.

### N3-4 Forever Tyme Sanctuary — 14571 Warden Ave., Whitchurch-Stouffville L4A 3V7
- **What it is:** a therapeutic-horse session ("Creativity and Horse Play") delivered at a
  Whitchurch-Stouffville equine site.
- **Who runs it:** **Community Living York South** (carried org `loc_community_living_york_south`)
  — CLYS's head office is Richmond Hill; the **facility** is a third-party sanctuary in
  Whitchurch-Stouffville. Another operator≠facility case, found by the same query.
- **Ages / fee:** 19+ · **$120** · season *"Passport Events 2026"*, `2026-04-07 → 2027-03-31`, `Open`.
- **Disability hook:** none on the record → **NO-ELIGIBILITY-PROSE**. It sits in a season literally
  named **"Passport Events 2026"**, which is the funding gate, not eligibility prose.
- **URLs:** MCH list record (page 1–3 dump) — LOADED-OK.
- **DISPOSITION: OUT-OF-SCOPE for N3** — it is a single activity session, not a camp. Recorded
  because it is a second facility-geography hit and because **"Passport Events 2026" is a CLYS
  season running to 2027-03-31 that the pool does not carry** — hand to whoever owns CLYS depth.

### N3-5 Canada's Wonderland (Vaughan L6A 1S6) — Extend-A-Family **Waterloo Region** SEEDS trips
- Three programmes (`Adult SEEDS Trip` ×2 at $271.16, 18+; `SSAH SEEDS Trip` at $200, ages 13–17)
  whose facility address is **Vaughan** but which are **day trips from Waterloo to a theme park**.
- **DISPOSITION: OUT-OF-SCOPE** — a destination is not a facility. **Logged deliberately as the
  axis's own false-positive class:** facility-geography filtering catches trip destinations, and a
  finder who did not read the records would have reported "an SSAH-funded youth programme in Vaughan."
  Note in passing: the programme named **"SSAH SEEDS Trip"** confirms SSAH is spent through this platform.

---

## PHONE ITEMS
- **Shadow Lake Centre** (905-640-6432 / shadowlake.office@cltoronto.ca): site accessibility
  specifics (cabin/washroom accessibility, medical/nursing on site, personal-care support,
  wheelchair access to waterfront) — the operator's prose says only *"committed to inclusivity and
  accessibility"*, which is a claim, not a specification. Also: whether a subsidy/bursary exists
  against the ratio fees, and whether Passport can be claimed pre-payment or reimbursement-only.
- **Kerry's Place Newmarket**: site accessibility; whether Summer Break Camp recurs in 2027 and
  when registration opens.
- **Reena / Camp Reena** (927 Clark Ave W, Thornhill L4J 8C1): 2027 camp fees by ratio tier, age
  band, and the eligibility prose the platform record omits.
- **⭐ Kayla's Children Centre** (905-738-5542 / office@kaylas.org): **(a)** whether Jewish parentage
  or community affiliation is an eligibility GATE or only an intake question — the form asks, the
  site never says, and this must not be guessed in either direction; **(b)** the `/fees/` page
  content (2026-02-20) and `/lionheart-medical/` (2026-04-28), both behind embeds a fetch cannot
  read; **(c)** whether the **respite apartment** at $50/night is open to families who are not
  already KCC clients, and how nights are booked; **(d)** whether Camp18 **Winter Camp** runs in
  December 2026 (only the 2025 dates are posted); **(e)** confirm the CWELCC rate applies to camp
  for ages 2–5 in 2027, since it is the single largest dollar fact on this axis.
- **YMCA GTA Cedar Glen Outdoor Centre** (905-859-9622, King Township): whether any disability or
  inclusion programming runs at the site — both OCA records declare none, and no source states it
  either way.
- **Autism Ontario** (416-246-9592): the actual street address behind the OCA record's bare
  "L4S 1L2", i.e. whether Camp AOK is held in York or merely administered from the Richmond Hill
  regional office (pool candidate Y112).

---

## HUNT RECORD

### A. The method that worked — operator-blind facility enumeration on MyCommunityHub
1. `https://api.v2.mycommunityhub.ca/api/agencies?pageSize=100` → **HTTP 200**, JSON, `totalCount 42`.
   Extracted each agency's registered postal code. **Only 5 agencies carry a York postal**
   (Reena L4J 8G6 · Kerry's Place L4G 1W9 · Community Living Central York L3Y 5L5 ·
   Community Living York South L4C 5E5 · — matching Y229's "5 with York-Region registered addresses").
   **Community Living Toronto's agency record is `M5R 2S7` / `M5T 1H7`.** An agency-postal filter
   therefore MISSES Shadow Lake entirely. **This is the measured proof of the axis premise.**
2. `https://api.v2.mycommunityhub.ca/api/programs?pageSize=500&pageNumber=1|2|3` → **HTTP 200** ×3,
   `totalCount` **1137**, 1136 unique ids retrieved (the count drifted 1137→1136 mid-pagination —
   the catalogue is being edited live). **Cap re-confirmed exactly as Y229 recorded it: 500 per
   request regardless of `pageSize`; only `pageNumber` paginates.**
   ⚠ **Drift note for the register: finder 07 measured `totalCount 1132` earlier in this sweep;
   it is 1137 now. The catalogue moved by +5 within the sweep window.**
3. Filtered every programme on `location.addresses[].city` ∈ {the nine York municipalities}.
   **91 programmes have a York FACILITY address**, distributed:

   | Facility city | Operator | n |
   |---|---|---|
   | Whitchurch-Stouffville | **Community Living Toronto** (Shadow Lake Centre) | **33** |
   | Whitchurch-Stouffville | Community Living York South (Forever Tyme Sanctuary) | 1 |
   | Vaughan | Reena (Toby & Henry Battle Developmental Centre) | 19 |
   | Vaughan | Extend-A-Family **Waterloo Region** (Canada's Wonderland) | 3 |
   | Richmond Hill | Community Living York South | 15 |
   | Newmarket | Community Living Central York | 11 |
   | Newmarket | Kerry's Place Autism Services | 6 |
   | Markham | Community Living York South | 3 |

   **Two of the eight operator×facility pairs are operator-out-of-York** (Community Living
   Toronto; Extend-A-Family Waterloo Region) — 36 of the 91 programmes, **40%**.
4. Drove the platform's **own taxonomy**, not keywords: `category.id == 1 ("Camps")`.
   Platform-wide the Camps node holds **66** programmes. York facilities inside it:
   **Shadow Lake 33 · Kerry's Place Newmarket 2**. (Full category census: Camps 66 · Respite 3 ·
   Activities/Programs/Classes/Workshops 915 · Online (Virtual) 152.)
5. **Cross-check against the taxonomy, because a taxonomy under-recalls too:** swept every
   programme whose NAME contains "camp" but whose category is NOT "Camps" → **3 hits**
   (Reptile Camp/North Bay · ACCESS BOOM Sailing Camp ×2/Erieau). **None in York.** The two
   enumerations agree, so the MCH camp census for York is **converged**.
6. **Location-null camps** (5 records with no address object) read individually rather than
   dropped — this is where **Camp Reena** was hiding. A finder filtering on address alone would
   have missed it. EAFWR's two overnight-camp records are also location-null (Waterloo, out of area).
7. Programme **detail** endpoint `/api/programs/{id}` carries a `description` the list endpoint
   does not — **URL-encoded HTML**, needing `urllib.parse.unquote` then tag-strip. **This is where
   every quoted eligibility line in this file came from.** A finder reading only the list endpoint
   gets prices and dates but **no eligibility prose** and would have to flag every record
   NO-ELIGIBILITY-PROSE. Recording as a transferable method note.
8. `https://api.v2.mycommunityhub.ca/api/locations/17` → **HTTP 401**. Location objects are
   auth-gated standalone; they are only readable nested inside a programme record.
9. `https://api.v2.mycommunityhub.ca/api/programs/48321` → **404 `ProgramNotFound`** (guessed id — null probe, recorded).

### B. Verified absences established so far, with METHOD NAMED
- **ABSENCE-1: MyCommunityHub carries NO camp at a York facility other than Shadow Lake Centre
  (Whitchurch-Stouffville), Kerry's Place Newmarket, and Camp Reena (Vaughan, address-null).**
  **Method:** complete enumeration of the platform's programme catalogue (all 1136 records, all
  3 pages, cap established empirically at 500/request) — **not a keyword search** — cross-cut two
  independent ways (taxonomy node `Camps`, and name-contains-"camp" outside that node), plus
  individual reads of all 5 address-null camp records. Both cuts return the same York set.
  This is an enumeration, not a capped query.
- **ABSENCE-2: No Easter Seals Ontario, Campfire Circle, Camp Oochigeas, Camp Kirk, Camp Winston,
  Camp Awakening, Geneva Centre, Silent Voice, Bob Rumball, DANI, Kayla's Children Centre or
  Zareinu programme appears on MyCommunityHub at all** — none of those bodies is among the 42
  registered agencies. **Method:** full agency enumeration (42/42 read). This bounds only the
  platform; it is NOT an absence in York. Those operators are chased in section C.

### C. The second enumeration — the Ontario Camps Association directory, driven by sitemap
**⚠ DOMAIN TRAP, and it is the kind that silently ends a sweep.** The task named
**`ontariocamps.ca`**. That host **refuses every client**: `curl` → **HTTP 000** (connection
refused, 4 URLs tried); `r.jina.ai/https://ontariocamps.ca/…` → **422 TimeoutError** on all four;
`WebFetch` → **`connect ECONNREFUSED 216.40.34.41:443`**. A finder would have recorded "the OCA
directory is unreachable" and moved on. **The live directory is on a different domain —
`ontariocampsassociation.ca`** — recovered by one WebSearch. *Record the correct domain for the
next agent.*

Then, instead of driving the JS camp-finder (which would have capped, per the brief's rule):
1. `https://ontariocampsassociation.ca/robots.txt` → **200**, and it names `wp-sitemap.xml`.
2. `.../wp-sitemap.xml` → **200**. WordPress, with custom post types and **four relevant
   taxonomies: `supports`, `focuses`, `activities`, `divisions`.**
3. `.../wp-sitemap-taxonomies-supports-1.xml` → **200. The disability filter is a real taxonomy with
   16 nodes:** autism · cancer · diabetes · emotional-behavioral · learning · physical · tourette ·
   add-adhd · **deafblind** · developmental · blind-partially-sighted · deaf-hard-of-hearing ·
   facial-differences · genetic · mental-health · dietary-restrictions.
4. `.../wp-json/wp/v2/types` → **200 but the custom post types are NOT exposed** (`oca_program`
   absent; `/wp-json/wp/v2/oca_member_page` → **404**; `/wp-json/wp/v2/supports` → **`rest_no_route`**).
   The REST route is a dead end — **recorded so the next agent does not retry it.**
5. `.../wp-sitemap-posts-oca_program-1.xml` → **200, and it lists ALL 468 camp records.**
6. **Fetched all 468 program pages** (12-way parallel curl, 25 MB on disk, 468/468 retrieved) and
   parsed each for street address, postal code, `supports` nodes, session types, ages and subsidy
   flag. **This is a complete census of the OCA directory, not a search — no cap can apply.**
   *(⚠ `xargs -I{}` blew the command-line length limit on 468 URLs; a two-line wrapper script with
   `xargs -P 12 -n 1` worked. Small, but it cost a call.)*
7. Filtered on **York FSAs** (`L3P L3R L3S L3T L3X L3Y L3Z L4A L4B L4C L4E L4G L4H L4J L4K L4L L4P
   L4S L6A L6B L6C L6E L6G L7B L9N L0E L0G L0H L0J`) **and** on York place-names (including the
   everyday names from the inventory: Kettleby, Nobleton, Schomberg, Keswick, Sutton, Maple,
   Woodbridge, Unionville, Thornhill, Oak Ridges, Mount Albert…). **34 files matched; 21 resolved to
   genuine York facility addresses** after reading each record.

**⚠ THE M-POSTAL RULE EARNED ITS KEEP — and so did its inverse.** Five records matched on a York
place-name but resolved OUT of York on the address, and would have been false positives:
**Hollows Camp** (Bradford **L3Z** = Bradford West Gwillimbury, **SIMCOE**, matched only because L3Z
looks like a York FSA) · **Camp Arrowhead** (**L9S**, Innisfil — "Thornhill" appears as a bus stop) ·
**Earthbound Kids** (New Tecumseth **L0G 1T0**) · **Elite Basketball Camps** (**Toronto M3B 2R2**;
"Richmond Hill, Thornhill & Newmarket" are *rented venues* — the record says *"Day Camp Locations:
Toronto, Richmond Hill, Thornhill & Newmarket"*) · **YMCA Simcoe/Muskoka: Innisfil** (record carries
**L4S 4V7**, a Richmond Hill FSA, for a camp in **Innisfil** — an outright bad datum in the registry).
**Conversely `rougecamps_richmondhill` is slugged "Richmond Hill" and sited at 360 Thomas Cook Ave,
Maple = VAUGHAN.** Slug, place-name and postal code each lie at least once in this directory;
**only the street address is reliable.**

**⚠ THE `supports` TAXONOMY IS NOT ELIGIBILITY PROSE — and this is the axis's main methodological
warning.** It is **self-declared accommodation capacity**. Camp Robin Hood ticks 11 nodes; Eco Camp
@ Chimo ticks 14; Adventure Camp ticks 13. **None of them is a disability camp** — they are ordinary
camps saying "we can take your child." Under the standing disability-relevance inclusion rule those
are routing knowledge, not rows (recorded once, in N3-8, so nobody re-walks them). **Exactly two OCA
York records carry real eligibility prose** — Kayla's Children Centre ("*6 weeks to 21 years who
have a wide range of disabilities*") and Autism Ontario Camp AOK ("*Autism Spectrum Disorder*", 1:1
counsellor) — **plus Shadow Lake, already in hand.** A finder who ranked by node-count would have
ranked the mainstream camps first and the two real finds last.

### D. Verified absences — ALL with the method named
- **ABSENCE-1 (as above): MyCommunityHub carries no York-facility camp beyond Shadow Lake, Kerry's
  Place Newmarket and Camp Reena.** Method: complete 1,136-record catalogue enumeration, cross-cut
  by taxonomy node and by name, plus individual reads of all 5 address-null camp records.
- **ABSENCE-2 (as above): none of the named disability-camp operators is an MCH agency.** Method:
  full 42/42 agency enumeration.
- **⭐ ABSENCE-3: EASTER SEALS ONTARIO OPERATES NO CAMP IN YORK REGION.** It runs exactly two camps —
  **Camp Merrywood (Perth)** and **Camp Woodeden (London)**. **Method:** both OCA directory records
  read (`easter-seals-camp`, `easter-seals-camp-woodeden-camp` — neither publishes any address
  beyond "ON"), corroborated by a WebSearch returning Easter Seals' own `eastersealscamps.org`
  site and its per-camp pages, which name only those two sites. **This answers the task's item 3
  directly: there is no York-located Easter Seals site and no York-run Easter Seals respite camp.**
- **⭐ ABSENCE-4: REENA PUBLISHES NO CAMP PAGE ON ITS OWN WEBSITE.** Camp Reena is sold on
  MyCommunityHub and **appears on reena.org only inside a testimonial** (*"…inspired me to become a
  staff member at Camp Reena…"* on `/programs-housing/`). **Method:** full sitemap enumeration —
  `reena.org/sitemap.xml` → `sitemap_index.xml` → `page-sitemap.xml`, **all 57 pages listed**, none
  is a camp page; then targeted `camp` greps across `/programs-housing/`,
  `/programs-housing/social-programs/`, `/programs-housing/support-services/` and
  `/programs-housing/social-programs/toby-and-henry-battle-developmental-centre/`. **Consequence:
  a first-party-only sweep of Reena would conclude Camp Reena does not exist. It does — the
  platform is the only place it is published.** That is the mirror of the Shadow Lake PA-day
  finding (where the platform was the incomplete source), and together they are the strongest
  argument on this axis for reading BOTH the platform and the operator site.
- **⭐ ABSENCE-5: DANI (Developing And Nurturing Independence), 501 Clark Ave W, Thornhill L4J 4E5,
  RUNS NO CAMP TODAY.** Its week-long summer camp is **historical** — search results describe the
  organisation as having *"started off as a social group, with a week-long summer camp"* that
  *"grew quickly to a daily program"*. Its current recreation offer is **"Recreational Sundays."**
  **Method:** full sitemap enumeration of `dani-toronto.com` (**19 pages**, no camp page; the
  recreation page is `/recreational` = "Recreational Sundays"), plus zero DANI records among the
  468 OCA files. ⚠ **Two domain traps here:** `danitoronto.org` → **HTTP 000** (dead), and
  **`dani.org` returns HTTP 200 serving an unrelated travel blog** — the exact `ldayr.org` failure
  mode the task warned about, hit a second time. The live domain is **`dani-toronto.com`**.
  ⚠ **Also a grep trap:** grepping DANI's homepage for `camp` returns hits — every one of them is
  the Squarespace JS string **`campaigns`**. A substring match on "camp" is not evidence of a camp.
- **ABSENCE-6: none of Camp Awakening, Reena, Extend-A-Family, Silent Voice, Bob Rumball, Kerry's
  Place, Variety Village, Holland Bloorview, Chai Lifeline, Zareinu, Giant Steps, or any muscular-
  dystrophy / cerebral-palsy / spina-bifida camp appears anywhere in the OCA directory.** Method:
  case-insensitive grep of all 468 downloaded records — **zero files each.** (Kayla's Children
  Centre IS listed, under its current name, not as "Zareinu" — which is why a name-grep for
  "Zareinu" returns nothing and a facility sweep finds it.)
- **ABSENCE-7: the other named children's-medical camps are NOT in York.** **Camp Oochigeas day
  camp = 464 Bathurst St, Toronto M5T 2S6 (M-postal, Toronto)**; **Camp Kirk = 1083 Portage Rd,
  Kirkfield K0M 2B0**; **Camp Winston** publishes no address (known Muskoka; 416 phone);
  Camp Trillium / Rainbow Lake likewise outside York. Method: OCA records read individually.
- **ABSENCE-8 (qualified): YMCA of Greater Toronto's Cedar Glen Outdoor Centre** — physically in
  **King Township** — holds **two** OCA records, and **both declare ZERO disability supports and no
  session types**, and publish the address as bare *"Toronto, ON"* (phone 905-859-9622).
  `cedarglen.ymcagta.org` → **200, redirecting to `ymcagta.org/cedar-glen/`** (site live). **So the
  facility is in York but no source states a disability offer** → out of scope on test 4, not an
  absence of the facility. Flagged rather than dismissed: it is the one York-sited outdoor centre
  where a phone call could change the answer.

### E. Sources swept that produced nothing on this axis
- `ontariocamps.ca` — dead/refusing on three clients (see §C). Superseded, not worked around.
- OCA WordPress REST API — custom post types unregistered (404 / `rest_no_route`).
- `kaylaschildrencentre.org/lake-joseph/` — **not an overnight camp**; it is the "Lake Joseph Swim
  Challenge", a fundraiser (page-dated 2023-07-11). Recorded because the slug reads like a camp site
  and would mislead a slug-only sweep.
- `kaylaschildrencentre.org/pno/` — "Parent's Night Out" is a **literacy evening**, not respite care
  (page-dated 2025-01-14). Another slug that reads like respite and is not.
- `kaylaschildrencentre.org/fees/` and `/lionheart-medical/` — pages exist and are 2026-dated, but
  their content sits in an embed a text fetch cannot reach → browser or phone.
- MCH `/api/locations/{id}` — **401**, auth-gated.

### F. Sub-agents
**None.** The task forbids it ("You may NOT spawn sub-agents") and none was spawned.

### G. Tool-call count and search budget
**≈60 tool calls.** Breakdown: 2 file reads · 6 repo greps / CSV parses · ~20 curl+python legs
(MyCommunityHub API, three sitemaps, the 468-file OCA download, KCC, Reena, DANI, Easter Seals) ·
6 WebFetch · **3 WebSearch** · 5 file writes/edits.
**WebSearch budget: 3 calls used, and the ceiling was NOT reached** — search was used only for
disambiguation, as instructed (recovering the OCA domain; Easter Seals camp locations; DANI). Every
enumeration in this file came from direct URL probing, sitemaps or a REST API, never from search.
**This sweep is converged, not truncated.**

### H. Transferable method notes for the next agent
1. **The MyCommunityHub API's `category.id == 1` is "Camps", and every programme carries a facility
   `postalCode` and `city`.** That makes operator-blind facility enumeration a two-line filter.
   Pair it with a name-contains cross-cut, and read the address-null records by hand.
2. **The list endpoint has no `description`; `/api/programs/{id}` does, URL-encoded.** Eligibility
   prose lives only there.
3. **The OCA directory is at `ontariocampsassociation.ca`, is a WordPress site with a working
   sitemap and a broken REST API, and has 468 camp records that can be downloaded whole.** Its
   `supports` taxonomy is a self-declared accommodation claim, **not** eligibility prose.
4. **Neither the platform nor the operator site is complete on its own.** Shadow Lake's PA Day Camp
   is on the operator site and not the platform; Camp Reena is on the platform and not the operator
   site. **Always read both.**
5. **A 200 is not liveness (`dani.org` → travel blog) and a 000 is not death (`ontariocamps.ca` is
   simply the wrong domain).** Both failure modes occurred on this one axis.
