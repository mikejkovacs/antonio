# York SUB-B / FINDER 14 — Axis N3: disability camps by FACILITY GEOGRAPHY, operator-blind

STATUS: in progress (started 2026-08-19). Written early per the brief; re-saved as work lands.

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
- **Confidence:** high.
- **Modality + provenance:** MCH REST API, filtered on `location.addresses[].city` ∈ the nine
  York municipalities and on `category.id == 1 ("Camps")`.
- **New?** The ENTITY is critic 2's F2-2 (not in the carried inventory). **Everything in this
  block below the eligibility quote is new** — critic 2 explicitly deferred the fee schedule
  ("fee schedule via mycommunityhub/phone"). It is now extracted, dated, and no longer a phone item.
- **DISPOSITION: SHIP** — extends F2-2 from an entity to a bookable, priced, dated,
  Passport-spendable year-round overnight respite offer. Ship as one programme row with the
  ratio fee table; the ratio-pricing structure is the caregiver-actionable fact.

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

### C. Remaining legs — IN PROGRESS
(see continuation below; this file is re-saved as each lands)

### D. Tool-call count
~14 at this save point (2 file reads, 4 repo greps/CSV reads, 8 API/curl legs). Running total updated at each re-save.
