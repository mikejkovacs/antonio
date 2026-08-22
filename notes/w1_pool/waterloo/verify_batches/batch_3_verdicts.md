# W1 Waterloo — batch_3 verdicts (39 rows)

Verifier pass, 2026-08-22. Format per `notes/w1_pool/00_verifier_brief.md`.
Method note: every typed URL in the batch was re-fetched independently with a browser UA
(54 URL fetches, one pass), HTML stripped to text, and the finder's quoted claims grepped
against the body I actually loaded. Where a row was thin, the originating finder block was
opened from `notes/w1_pool/waterloo/findings/` before any verdict was written.

⚠ **Cross-cutting finding that governs W038 and W193** — recorded once here so both blocks can
point at it. The Region of Waterloo tax-deferral policy (By-law 98-048) defers only
*assessment-related* increases, and its own §4(a) limits relief to "each year of **reassessment**
following 1998", §4(d) defining the increase as taxes in the reassessment year minus taxes in the
year preceding reassessment. **Ontario has not had a province-wide reassessment since the
January 1 2016 valuation date; the 2026 tax year is still assessed on 2016 values** (postponed in
2021, 2022, 2023, 2024, 2025 and 2026 — MPAC, and Miller Thomson's note on the Assessment Act
amendment of 16 August 2023). So in a non-reassessment year **the formula produces a deferrable
amount of zero.** Neither Kitchener's nor Cambridge's page says this. A row that tells an ODSP
homeowner "you can defer part of your property tax increase" is telling them to file a November 1
application that computes to nothing. Both rows must carry the reassessment gate; both need a
phone confirmation before any dollar mechanics ship.

---

### W003 Elmira sidewalk snow clearing — DISCONTINUED (Township of Woolwich)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Township of Woolwich, a lower-tier municipality of the Region of Waterloo; the
     claim is a Council service decision, not an org. `woolwich.ca` loaded 200 / 111,051 bytes,
     byte-identical in size to the finder's own fetch.
  2. *URLs* — `https://www.woolwich.ca/learn-about/roads-and-sidewalks/` 200. Single URL, no child.
  3. *Catchment* — **Elmira only**, not Woolwich-wide. The Township-wide fact is the opposite one:
     Elmira was the *exception* and is being brought back to "standard practice across the
     Township". St. Jacobs, Conestogo, Breslau, Maryhill, Floradale, West Montrose etc. never had
     the programme, so nothing changes for them.
  4. *In-population* — not disability-gated; it is a universal municipal service *removal* whose
     impact is disability-specific (wheelchair users, blind pedestrians, mobility-impaired). Carried
     as a hazard/routing fact, not as a benefit row.
  5. *Contact* — verified verbatim on the page: Operations **519-669-6043**, after-hours Region
     **519-575-4400**. Both greps returned exact matches.
  6. *Currency* — the "*** Service Update" block is live on the page today and names the
     **2026–2027 winter season** prospectively.
- **What moved:**
  - **The row's `name` field is literally "Ended Program".** That is an extractor artifact, not a
    name. It must be authored as *"Elmira sidewalk snow clearing (Township of Woolwich) —
    discontinued"*. Shipping the register's `name` verbatim would put the string "Ended Program"
    in front of a family.
  - **The register row carries no catchment at all** (the `catchment` column is empty). The finder
    block has it; the extract dropped it. Elmira-only is the whole point of the row.
  - The register row drops the **replacement duty**, which is the actionable half: *"Residents are
    required to clear snow and ice from the sidewalk adjacent to their property **within 24
    hours** after the end of a snowfall"*, under the Sidewalk Snow Clearing By-law. Verified
    verbatim on the live page.
  - The finder's own note that **Woolwich runs no assisted snow-clearing programme** is the
    companion absence and belongs with this row, not separated from it.
- **Catchment, per municipality:** Woolwich Township → **Elmira settlement only**. All other
  Woolwich settlements: no change, never had it. Not applicable to any other municipality in the
  Region.
- **Dated facts:** ⚠ Today is 2026-08-22 and the 2026–2027 winter has **not started**. Phrasing
  that reads true in both windows: *"Woolwich Council has discontinued the Elmira sidewalk snow
  clearing programme. **From the 2026–2027 winter season onward**, property owners and businesses
  in Elmira are responsible for clearing their own sidewalks within 24 hours of the end of a
  snowfall. The Township continues to clear sidewalks on municipal property, parks and public
  spaces."* Do **not** write "the programme ended" — as of today it has not yet ceased operating,
  and it will never operate again; only the "from 2026–2027 onward" form is true in both windows.

---

### W008 Neighbours Helping Neighbours (Ayr)
- **VERDICT:** REJECT as a Layer 1 row — retain as routing knowledge
- **Six tests:**
  1. *Entity* — real, but **only one witness**. It is an unincorporated ecumenical volunteer group
     of four Ayr churches with no domain, no CRA BN and no registry entry of its own. The single
     authoritative place it appears is the Township of North Dumfries' own page. Test 1 requires
     ≥2 independent authoritative places; it has one.
  2. *URLs* — `northdumfries.ca/play-and-explore/clubs-and-organizations/` 200 / 77,137 bytes.
     Live. No org URL exists to check.
  3. *Catchment* — Ayr / North Dumfries, from the Township's own community-groups page.
  4. *In-population* — **FAILS.** Verbatim from the page I loaded: *"a community group that collects
     food and donations throughout the year to assist families in the community… collecting food,
     doing the yearly Christmas baskets, and providing gas cards to help families get to
     appointments outside of town when needed."* There is **no disability gate, no disability
     mention, and no eligibility prose of any kind**. Under the project's disability-relevance
     inclusion rule (generic need-based = routing knowledge, not rows) this does not produce a row.
  5. *Contact* — **519-573-4621** verified verbatim on the page.
  6. *Currency* — the Township page is live and maintained; but there is no dated first-party
     artifact from the group itself. Currency is inherited from the municipality's listing.
- **What moved:** The finder was honest about the hook ("⚠ none stated") and then argued it in
  anyway on the transport reasoning. I am not taking that argument: a gas card handed out by four
  churches is not a transport programme, it is discretionary charity with no published eligibility,
  no published amount and no published intake. The finder's own confidence note conceded
  "MEDIUM on current operating detail (no first-party site of its own found)". **What I add:** the
  same Township page carries a *better* North Dumfries answer that the pool row does not name —
  **Porchlight Counselling & Addiction Services**, with a named **North Dumfries Outreach Worker
  (Brenda Clements, BrendaC@porchlightcnd.org)** and a weekly "Young At Heart" lunch at Knox United
  Church. That is a staffed body with a named worker, and it is the one worth a look.
- **Catchment, per municipality:** North Dumfries (Ayr) only.
- **Dated facts:** none.
- **If REJECT:** not refuted — *out of scope*. The entity is real and the quote is exact. It fails
  test 4 on its own source's prose and test 1 on witness count. Keep the sentence as routing
  knowledge for a North Dumfries family ("four Ayr churches run a gas-card fund for out-of-town
  appointments, 519-573-4621") and do not author a row.

---

### W013 Leisure Buddy Program (City of Cambridge inclusion support)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Cambridge, lower-tier municipality. Named programme on the City's own
     domain and on the City's own forms host. Two first-party surfaces, one municipality.
  2. *URLs* — parent `cambridge.ca/resident-services/equity-accessibility/support-accommodations/`
     **200 / 96,739 bytes**; child form `form.cambridge.ca/Community-Services/Leisure-Buddy`
     **200 / 104,530 bytes**, `<title>` = "Leisure Buddy - City of Cambridge", heading "Leisure
     Buddy Application & Child Participant Information". **Both live, checked separately.**
  3. *Catchment* — Cambridge. The prose states no residency test; it is an accommodation attached
     to City of Cambridge programme registration, so in practice it is gated by whatever the
     programme's own registration allows. Recorded as the source states it, not tightened.
  4. *In-population* — met, verbatim: *"Some participants may require additional support due to
     personal care needs, a diagnosed physical, medical, or developmental disability, or support
     from a formal agency."* Ages **4 to 21** — inside the 0–65 bound.
  5. *Contact* — `inclusion@cambridge.ca`, verified twice in the body.
  6. *Currency* — page live; but see the currency correction below.
- **What moved — four corrections, one of them material:**
  1. ⚠ **The row attributes the wrong staffing sentence to Leisure Buddy.** Row says: *"Support is
     provided by Inclusion Facilitators—City of Cambridge staff available at no extra cost."* The
     live page puts that sentence in the **"Internal Support (City of Cambridge Staff)" column of a
     comparison table**, i.e. it describes City inclusion support generally. The Leisure Buddy
     paragraph itself reads: *"Support is provided by trained program staff known as Leisure
     Buddies. **Leisure Buddies are typically students and do not provide the same level of support
     as educational assistants or behaviour therapists.**"* A caregiver who reads our row as
     written will arrive expecting EA-grade one-to-one support and get a student. **This is the
     correction that changes a family's decision.** (The comparison table carries the same caveat
     for Inclusion Facilitators: *"trained in program adaptations, behaviour management, First
     Aid/CPR C & AED, and HIGH FIVE®, but do not provide the same level of support as educational
     assistants or behaviour therapists."*)
  2. **The Step 1 route is misnamed.** Row: build an Inclusion Portfolio *"via the Leisure Buddy
     Application & Child Participant Information form"*. Live page Step 1: *"please fill out our
     **Participant Information Form**… we will add an inclusion membership to the applicant's CORAL
     account."* The Leisure Buddy form is named in the **camps** sub-route, not as the universal
     Step 1. Both forms exist; the row collapses two doors into one.
  3. ⚠ **The City's own page publishes a typo'd address — `inclusion@cambrdge.ca`** (missing the
     "i") in the Step 1 paragraph, while the rest of the page uses `inclusion@cambridge.ca`. Ship
     the correct spelling and never copy the page's Step 1 string.
  4. **A cost fact the row omits and a family needs:** *"External support workers are arranged by
     the participant's family and may attend City of Cambridge programs and camps **at no cost**.
     Support persons may be a family member, friend, or agency worker, and **must be at least 16
     years old**."* So a family that already has a worker can bring them in free — which is often
     the better answer when Leisure Buddy capacity runs out.
  - **Currency correction:** the row cites *"Inclusion Support – Summer Camp 2025 Week 1 (June 30 -
    July 4)"* as its live evidence. That string is still on the page today, in August 2026 — it is
    a **stale example on an otherwise current page**, not evidence of currency. The genuine currency
    signal is the rebuilt page structure and the live forms host, not the barcode example.
  - Capacity caveat verified verbatim: *"While every effort is made to provide additional support,
    availability is based on staff capacity."* Row had this right.
  - Gating test verified verbatim: *"Participants must be program ready, meaning they can follow
    staff direction, engage safely in a group setting, and participate in at least 50 percent of
    program activities with support if needed."* Row had this right. It is a real exclusion.
- **Catchment, per municipality:** City of Cambridge (lower tier). Not the Region; Kitchener and
  Waterloo run their own separate inclusion routes.
- **Dated facts:** none binding. Camp barcodes are per-season.

---

### W018 Adapted Leisure Swim (City of Cambridge)
- **VERDICT:** SHIP-WITH-CORRECTION · **PHONE** (schedule)
- **Six tests:**
  1. *Entity* — City of Cambridge. Named on the City's own accessibility page.
  2. *URLs* — parent `…/support-accommodations/` 200; claimed child
     `cambridge.ca/recreation-culture/pools-aquatics/swim-schedules-lessons/` **200 / 155,749
     bytes — live, and this is where the row breaks.**
  3. *Catchment* — Cambridge (City pools: John Dolson Centre and the other indoor pools).
  4. *In-population* — met, verbatim: *"Adapted Leisure Swim offers a fun, supportive, and
     supervised open swim for children, youth, and adults with diverse abilities. This
     sensory-friendly environment features no music and whistles used only in emergencies."*
     No age cap — inside 0–65.
  5. *Contact* — none published for this swim specifically; `inclusion@cambridge.ca` is the
     section's door.
  6. *Currency* — **this is the failure.** See below.
- **What moved — the signpost is broken and the programme is not on the current schedule:**
  - The accessibility page ends its Adapted Leisure Swim paragraph with *"**See our Swim Schedules
    page for more details.**"* I loaded that page in full. **The string "Adapted" appears zero
    times in it** (`grep -c -i adapted` on the raw HTML = 0).
  - The schedule the page actually publishes is *"Pay As You Go Aquatics Schedule – Indoor Pools
    **Summer 2026**"* / *"John Dolson Pool Schedule (**June 29 – September 6, 2026**)"*, and its
    "Drop-in Swim Descriptions" block enumerates exactly: **Lane Swim, Family Swim, Public Swim,
    AquaCombo, AquaDeep**. Adapted Leisure Swim is not among them.
  - So as of today a family following our row's own route lands on a current, correct, live page
    and finds no adapted swim. The honest reading is that it is a **fall/winter-season slot that is
    not running in the Summer 2026 block**, but the page does not say that either.
  - **Row must ship with:** the programme description (which is first-party and exact), plus
    "not listed on the City's Summer 2026 drop-in schedule; confirm the current time with
    inclusion@cambridge.ca or 519-623-1340 before travelling." **Phone item to the ledger.**
  - **A fact the row omits, from the same paragraph:** *"The diving board, spa, and sauna are
    available, with two lanes open for lap swimming."*
  - **Two sibling adapted programmes on the same page that the pool separates or misses**, worth
    naming beside this one: *"Sunblast & Imagination Station: An inclusive summer day camp for
    children ages 4–12 with exceptionalities… led by trained inclusion facilitators with a reduced
    staff-to-camper ratio of **1:4**"* and *"Adaptive Sport Fundamentals… open to participants
    **ages 6–12 and 13–20**."*
- **Catchment, per municipality:** City of Cambridge only.
- **Dated facts:** the Summer 2026 aquatics block runs **June 29 – September 6, 2026** and is
  therefore still current today (2026-08-22) and expires in about two weeks. Phrase as "the City's
  Summer 2026 schedule (to 6 September 2026) does not list it", not "it is not offered".

---

### W023 Activities for Less (City of Cambridge recreation fee assistance)
- **VERDICT:** SHIP-WITH-CORRECTION (as routing that gates the cost of the disability programmes;
  **not** as a disability benefit)
- **Six tests:**
  1. *Entity* — City of Cambridge, Recreation and Culture Division. Two City-owned hosts.
  2. *URLs* — `online3.cambridge.ca/activitiesforless` **200 / 32,213 bytes** (the live
     application, read in full); `cambridge.ca/recreation-culture/activities-guide-program-
     registration/` **200 / 109,054 bytes**. Both live, checked separately.
  3. *Catchment* — Cambridge, stated three ways on the application itself: *"(Cambridge Permanent
     Residents only)"*, *"Cambridge Permanent Residents Only"*, and the NOA must show a Cambridge
     address. Verified verbatim.
  4. *In-population* — **no disability gate. Pure income test.** In scope only as the fee layer
     under the City's disability programming; and I confirmed the finder's justifying claim —
     "Activities for Less" does appear on the accessibility support-accommodations page itself,
     alongside the PAL Card and Jumpstart blocks.
  5. *Contact* — **this is the correction.** See below.
  6. *Currency* — strong and dated by the City: the form is titled *"**2026** Activities For Less
     Fee Assistance"* and demands the **2025 tax year** Notice of Assessment.
- **What moved — the register row's `contact` field was EMPTY, and the programme has a dedicated
  phone and a dedicated mailbox:**
  - **`519-513-2823`** — *"If you have any questions please contact 519-513-2823."* Verbatim.
  - **`activitiesforless@cambridge.ca`** — the collection-notice mailbox on the form itself.
  - Neither appears anywhere in the register row. Shipping without them routes a family to the
    City switchboard for a programme that has its own line.
  - ⚠ **The operational rule that costs families money, and which the row does not carry:**
    *"**Fee Assistance must be approved before registering for an activity/membership, it will not
    be applied after the registration has been processed.**"* Combined with *"Please allow **20 day
    processing**"*, a family that registers first has lost the credit for that session. This is the
    single most consequential fact on the form.
  - **Renewal mechanics, also absent:** *"You must apply **annually**… Fee assistance starts from
    the date of approval for **one full year**. Subsequent applications are accepted **no earlier
    than 3 weeks prior** to the expiry of current approved fee assistance."*
  - **$0 income still requires a NOA:** *"If income is $0 you must still provide a copy of Revenue
    Canada, Notice of Assessment."* A real trap for an ODSP-only household.
  - **The income table, verified line by line** (Before-Tax LICO): 1 person **$25,077** · 2
    **$30,521** · 3 **$38,005** · 4 **$47,414** · 5 **$53,991** · 6 **$59,877** · 7+ **$65,763**.
    Value: *"Qualified family members receive **$300 assistance per year**."* Row's "$300" and
    thresholds confirmed.
  - **Seven drop-off points**, verified: W. G. Johnson Centre (31 Kribs St) · G. E. (Ted) Wake
    Centre (31 Kribs St) · Allan Reuter Centre (507 King St) · Centre for the Arts (60 Dickson St)
    · City Hall (50 Dickson St) · David Durward Centre (62 Dickson St) · John Dolson Centre (212
    South St).
  - *"Submission of an application does not guarantee receiving fee assistance"* — not a formality;
    ship it.
- **Catchment, per municipality:** City of Cambridge permanent residents only. A Kitchener or
  North Dumfries family is excluded, and the row must say so — this is the exact "true in the city,
  false next door" failure the brief warns about.
- **Dated facts:** the current cycle is the **2026** programme year on **2025** tax-year income.
  Phrase as "the 2026 application asks for the 2025 Notice of Assessment", which stays true as a
  description of the cycle rather than of a moment.

---

### W028 Cambridge Community Connections Grant
- **VERDICT:** SHIP-WITH-CORRECTION — **and the correction reverses what the row is for**
- **Six tests:**
  1. *Entity* — City of Cambridge, Community Development team. First-party.
  2. *URLs* — `cambridge.ca/recreation-culture/funding-grants/` **200 / 166,495 bytes** (grant
     block read in full); launch news item **200 / 55,789 bytes**. Both live.
  3. *Catchment* — Cambridge. Project *"Takes place in the City of Cambridge"*; applicants must be
     Cambridge residents / groups of *"at least two Cambridge residents"*.
  4. *In-population* — **the disability mention is real but it is a priority flag, not a gate.**
     Verified verbatim in the equity list: *"Applications led by and/or focused on providing
     programs and services to equity deserving individuals and groups are strongly encouraged…
     Black · Indigenous · People of Colour/Racialized · 2S & LGBTQIA+ · Women · Low Income · Older
     Adults · Newcomers · **Experiencing disability** · Experiencing barriers participating in
     community events."*
  5. *Contact* — verified verbatim: **communityconnections@cambridge.ca**, **(519) 623-1340
     ext. 4248**.
  6. *Currency* — the grant block is live on the current funding-grants page with a full current
     eligibility section, confirming the finder's read that the pilot graduated. The launch news
     item's in-body links still point at pre-rebuild `.aspx` URLs, which is a stale-artifact trap,
     not evidence of an ended programme.
- **What moved — the row's framing is misleading in a benefits-navigation product:**
  - The provenance heading sells it as *"micro-grant, **INDIVIDUALS eligible**, disability named as
    a priority"*. Both halves are literally true and the combination reads, to a caregiver, like
    money they can apply for. **It is not.** Verified verbatim: *"Projects must be an event,
    activity, program, or similar initiative that: Takes place in the City of Cambridge. **Open to
    the public at no cost.**"* And in the ineligible list: *"**Activities that charge an admission
    or registration fee**"*, *"Organizational operating costs"*, *"Travel and accommodation"*,
    *"Major capital expenditures"*. **An individual resident may apply, but only to run a free
    public community event** — never to fund their own child's support, equipment or respite. The
    row must lead with that or it will waste a caregiver's six weeks.
  - **A disqualifier the row does not carry:** *"A group that has already received City funding or
    in-kind support including grants administered by other organizations (e.g., Business
    Improvement Areas (BIAs), Community Grants Program, Cultural Awards Committee) **within the
    same calendar year**"* cannot apply. So it does not stack with the City's Community Grants
    Program.
  - **Another:** *"The same or similar to another approved application submitted by a different
    applicant in the same year"* is ineligible — a first-come race on topic, not just on money.
  - Confirmed as written: **up to $2,500 per applicant**; help-to-apply offered by the Community
    Development team; first-come-first-served with a **minimum six-week** review.
  - The finder's MEDIUM note on the intake window stands: the live page publishes **no 2026/2027
    open or close date** for this grant, unlike the Community Grants Program. Ship as
    "open until the fund is exhausted; confirm the window on the funding page or at ext. 4248".
- **Catchment, per municipality:** City of Cambridge only.
- **Dated facts:** none published. Do not write a deadline — there isn't one on the page.

---

### W033 Assistive devices at City of Kitchener facilities
- **VERDICT:** SHIP-WITH-CORRECTION (as a facility attribute, not a programme row)
- **Six tests:**
  1. *Entity* — City of Kitchener. First-party.
  2. *URLs* — `kitchener.ca/recreation-and-sports/accessibility-and-inclusion/assistive-devices/`
     **200 / 78,341 bytes**; parent section page also fetched **200 / 79,159 bytes**.
  3. *Catchment* — Kitchener, at named City facilities. Per-facility, and the row should keep it
     per-facility because the inventory is not uniform.
  4. *In-population* — met, verbatim: *"We equip our facilities with assistive devices to reduce
     the barriers for entry for people with disabilities."* No age gate.
  5. *Contact* — **CORRECTION, see below.**
  6. *Currency* — live inventory table naming currently-open facilities; page sits in the
     maintained accessibility-and-inclusion section.
- **What moved:**
  - ⚠ **The row's contact is not on the page.** Row: *"the section's contact is the inclusion line
    **519-904-5793**."* I grepped both the assistive-devices page and its parent
    accessibility-and-inclusion page: **`904-5793` returns 0 hits on either.** The only numbers
    published anywhere in that section are the City's general **519-741-2345** and **TTY
    1-866-969-9994**, with `info@kitchener.ca`. I could not corroborate 519-904-5793 from any
    City surface. Ship the City line and the TTY; do not ship 519-904-5793 without a phone check.
    (I am not asserting the number is dead — only that no Kitchener page I loaded publishes it,
    and an uncorroborated intake number is exactly the failure the brief's test-5 warning
    describes.)
  - **The row's facility list is incomplete and one entry is wrong-shaped.** The live table lists
    **fifteen** community centres plus a separate pools-and-arenas table. Missing from the row:
    **Forest Heights** (personal PA receiver), **Kingsdale**, **Victoria Hills**, **Bridgeport**,
    **Chandler Mowat** (headphones), and **Activa Sports Complex** (elevator). Also, the row
    lists "Doon Pioneer Park **and Huron** — adult change table" as one item; those are two
    separate community centres and **the adult change table is the single most searched-for item
    on the page**, so the two sites should be named as two facts, not one.
  - **Confirmed exactly as written:** Breithaupt (wheelchair, commode chair, pool lifts, accessible
    showers with bench and handheld head, ramp/stair pool entry); Downtown CC (PA, wheelchairs,
    walkers, canes, elevator, FM system/sound field, smartboard); Country Hills (wheelchair lift to
    stage, PPA receiver in gym); Rockway Centre (wheelchairs, elevator, ramp entry, evacuation
    chair, PA); Stanley Park (wheelchair, accessible showers); Centreville Chicopee and
    Mill-Courtland (screen magnification).
  - **The finder's Phase-A resolution stands and is the most useful thing here:** Kitchener's
    "assistive devices" page is a **facility equipment inventory**, not a funding or lending
    programme. Any row implying the City funds assistive devices would be wrong. Keep that
    sentence — it prevents a future sweep re-opening the question.
- **Catchment, per municipality:** City of Kitchener facilities only. Cambridge and Waterloo
  publish nothing equivalent that I found in this pass.
- **Dated facts:** none.

---

### W038 Property tax deferral for low-income disabled persons (City of Kitchener route, Region of Waterloo By-law 98-048)
- **VERDICT:** SHIP-WITH-CORRECTION · **PHONE**
- **Six tests:**
  1. *Entity* — Regional Municipality of Waterloo By-law 98-048, administered by the Treasurers of
     the Area Municipalities. Two independent governmental artifacts: the Region's policy PDF and
     the City of Kitchener's own application form, both hosted by the City.
  2. *URLs* — page **200 / 66,953 bytes**; policy PDF **200 / 24,038 bytes, 4pp** (extracted with
     pypdf and read in full); application PDF **200 / 37,702 bytes, 2pp** (extracted and read in
     full). **All three checked separately; all live.**
  3. *Catchment* — the *policy* is region-wide across every Area Municipality; the *application
     route* is per-municipality. Verbatim: *"applications for tax relief will be accepted and
     processed by the Area Municipality in which the individual resides"* and *"applications will
     be addressed to the Treasurer of the Area Municipality."*
  4. *In-population* — met and exact: *"a low-income disabled person is a person in receipt of an
     increment paid under the Ontario Disability Support Program Act (ODSP) [formerly known the
     Family Benefits Act (Ontario)]"*. No age condition on the ODSP branch. Spouses included.
  5. *Contact* — **519-741-2450** verified on the page and printed on the form itself; PO Box 1113,
     Kitchener ON N2G 4R6 verified on the page. (The page links "email us" rather than printing
     `revenuecustomerservice@kitchener.ca` as text — carry the phone as primary.)
  6. *Currency* — page live and maintained; policy document undated after 2001. See below.
- **What moved — five things, and the first two change the advice:**
  1. ⚠⚠ **THE DEFERRAL IS A DEBT AND THE ROW DOES NOT SAY SO.** Policy §3, verbatim: *"Annual
     eligible amounts shall be deferred **until the property is sold or transferred, at which time
     the total amount deferred, including any part year portions, becomes a debt payable to the
     applicable Area Municipality**."* And: *"If at any time, an eligible person … **ceases to be
     an eligible person, all tax relief ceases and all amounts previously deferred … become a debt
     payable**."* So an ODSP recipient who comes off ODSP — by starting work, by inheriting, by
     any of the ordinary reasons — owes the whole deferred balance at once. A row that says
     "deferral" and stops has understated the product to a family. (Mitigant, also verbatim, also
     absent from the row: *"Tax relief granted in this policy **will not be subject to interest
     charges**."*)
  2. ⚠⚠ **IT ONLY OPERATES IN A REASSESSMENT YEAR, AND THERE HAS NOT BEEN ONE SINCE 2016.** Policy
     §4(a): *"tax relief is provided in each year of **reassessment** following 1998"*; §4(d)
     defines the increase as taxes in the reassessment year minus taxes in the year preceding
     reassessment. Ontario's province-wide reassessment has been postponed every year from 2021
     through 2026 and the 2026 tax year is still assessed on **January 1 2016** values. On the
     policy's own arithmetic the deferrable amount in a non-reassessment year is **zero**. See the
     cross-cutting note at the head of this file. **This is the correction I would least want
     dropped**, and it is why this row carries a PHONE item rather than dollar mechanics.
  3. **Two more gates absent from the row:** *"such eligible owner … has or have been assessed as
     the owner of the property … for a period of **not less than one year** immediately preceding
     the date of application"*; and *"Tax relief applies to **current taxes only, not tax arrears**.
     Tax relief amounts will not be deferred until payment is received in full for any current or
     past years amounts payable."* A family in arrears — the likeliest applicant — is excluded
     until they clear the arrears.
  4. **Deadline and renewal, verified on both the page and the policy:** *"applications must be
     submitted **on or before November 1st** in the year for which the application applies"* and
     *"applications must be made **annually** to the Area Municipality to establish continued
     eligibility."* The row had the deadline only as an unverified recommendation to phone; it is
     published, twice.
  5. **Scope limits:** one dwelling unit per year only; for residential properties of 2–6 units,
     relief is prorated to the eligible owner's unit; jointly-held property requires every
     non-spouse co-owner to qualify.
  - **What did NOT move:** the 3.0% / $50.00 thresholds are exact, the ODSP-receipt test is exact,
     the (a)–(e) computation lines on Kitchener's form are exact, and the finder's caveat that the
     governing documents are dated 1998/2001 with no later revision is correct. Good row.
- **Catchment, per municipality:** Kitchener homeowners apply to Kitchener. Cambridge → the
  Cambridge Tax Office (see **W193**, which is the same regional policy through a different door).
  Waterloo, Woolwich, Wellesley, Wilmot, North Dumfries → each Township/City Treasurer; **the pool
  carries only the Kitchener and Cambridge doors, so five of seven municipalities have no door
  named.** That is the two-tier gap on this row.
- **Dated facts:** November 1 deadline is annual and recurring — phrase as *"apply by November 1
  each year"*, never as a single date. The reassessment gate must be phrased forward-safely:
  *"the deferral applies to assessment-related increases in a **reassessment year**; Ontario has
  not reassessed since 2016 values, so confirm with the City (519-741-2450) whether there is
  anything to defer this year before applying."*
- **PHONE ledger:** 519-741-2450 — ask (a) whether deferrals are currently being granted given no
  reassessment since 2016, (b) whether the 3%/$50 thresholds are still the operative numbers.

---

### W043 Kitchener Utilities — arrears management and substitute-decision-maker account access
- **VERDICT:** SHIP-THIN (routing knowledge + one caregiver-specific fact; **not** a disability
  benefit)
- **Six tests:**
  1. *Entity* — Kitchener Utilities, *"a division of the City of Kitchener"*. Municipal, on its own
     domain.
  2. *URLs* — `kitchenerutilities.ca/about/customer-service-practices/` **200 / 60,241 bytes** and
     `/billing-rates/billing-and-payments/` **200 / 63,742 bytes**. Both live, checked separately.
  3. *Catchment* — City of Kitchener utility customers (gas/water/sewer/stormwater).
  4. *In-population* — **no disability gate.** Income-based arrears help only. Fails the
     disability-relevance test as a benefit; ships as routing plus the POA fact below.
  5. *Contact* — **519-741-2450** verified, 3 occurrences on each page.
  6. *Currency* — utility sitemap `lastmod` 2026-07-20; pages live today.
- **What moved:**
  - **The register row is nearly empty** — it carries only `route`, `contact` and `urls`. The entire
    substance the finder recorded (the arrears clause, the LICO+15% definition, the POA/guardian
    access rule, the disconnection ladder, the deposit rules) was lost in extraction. **Rebuild
    the row from the finder block, not from the register.** I re-verified each element against the
    live page:
  - *"For individuals who meet provincial low-income criteria, information relating to receiving
    emergency financial assistance from the Region of Waterloo's social services programs will be
    made available upon request"* — **verified verbatim.**
  - Low-income definition *"Low Income Cut-Off, according to Statistics Canada, **plus 15%**"* —
    **verified verbatim.** The finder's flag that this is a *different line* from the City's
    Leisure Access LICO+30% is worth carrying; two City programmes, two low-income tests.
  - ⭐ **The caregiver fact, which is the only reason this row should exist** — verified verbatim,
    with one wording correction: the live page reads *"the individual's attorney under a continuing
    power of attorney, the individual's attorney under a power of attorney for **person care**, the
    individual's guardian of the person, or the individual's guardian of the property."* The finder
    quoted it as "personal care". **The City's own page carries the typo**; render it as *personal
    care* in our copy and do not quote the string. Substance is unaffected: a POA or guardian can
    get account information with proof of consent. That is the answer to *"can I deal with my adult
    child's gas bill?"* and it is published nowhere a family would look.
  - Disconnection ladder — **verified verbatim**: bill message at *"arrears value of $50 and a forty
    day threshold from date of issue"*; disconnection letter giving *"eight days from the date the
    letter was issued"*; *"a grace period of three additional days"*; then a 24-hour notice. Late
    payment charge *"two percent"*.
  - Equal payment plan, *"any time of the year"* — verified. Security deposits — verified present.
- **Catchment, per municipality:** Kitchener only. Waterloo and Cambridge are served by different
  utilities; the townships buy water from the Region (see **W138**). Do not generalise this row.
- **Dated facts:** none.

---

### W048 Curbside Waste Support — Assisted Waste Collection Service + Medical Exemption Program (Region of Waterloo)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Region of Waterloo, Waste Management. Regional tier, first-party.
  2. *URLs* — programme page **200 / 241,099 bytes**; separate forms host
     `forms.regionofwaterloo.ca/Waste-Management/Assisted-Waste-and-Medical-Exemption` **200 /
     101,472 bytes**, `<title>` "Assisted Waste and Medical Exemption - Region of Waterloo"; and I
     additionally checked the **three Medical Professional Confirmation PDFs the finder listed but
     did not fetch** — `/media/5b0jjjno/both-medical-services.pdf`,
     `/media/mjymwws1/medical-professional-confirmation-form-medical-exemption.pdf`,
     `/media/vmnj543x/_assisted_waste_collection.pdf` — **all three 200, content-type
     application/pdf.** Parent and every child live.
  3. *Catchment* — region-wide, bounded by service not geography: *"It is available to eligible
     households that receive municipal curbside waste collection."* Verified verbatim. The only
     municipal mentions on the page are footer nav, so there is no per-township variation
     published; the real exclusion is properties on private collection.
  4. *In-population* — met and exact, verified verbatim: *"The Region of Waterloo's Assisted Waste
     Collection Service is for residents living with a disability or physical limitation who need
     assistance placing the Region-issued black garbage and green organics carts to the curb for
     collection **and do not have someone available to help them**."* The finder's flag on that
     last clause is correct and it is a real filter. Medical Exemption prose verified verbatim too.
     No age condition anywhere on the page.
  5. *Contact* — `wastesupport@regionofwaterloo.ca` (3 occurrences) and **519-575-4400** (7
     occurrences). Verified.
  6. *Currency* — page live; the NEW-2026 resource path and the Circular Materials reference stand.
- **What moved:**
  - **The register row is truncated mid-sentence.** Its `disability_hook` field literally ends at
    *"The Region of Waterloo's **Assisted Waste Collection Service is"*, and `route`, `cost` and
    `currency_evidence` are cut off too. The row as it sits in the register cannot ship. Rebuild
    from the finder block, which I have now verified line by line — **every one of the finder's
    quotes is exact.** This is the most accurate finder block in my batch.
  - ⚠ **One material addition the finder missed**, and it sits inside the Medical Exemption answer:
    *"Please note that **hazardous or biomedical waste such as syringes or unused medications
    cannot be set out for regular curbside collection**."* A family reading "30 free bag tags for
    medical waste" will assume sharps are covered. They are not. Ship this sentence beside the
    programme, not below it.
  - **Two more, both operational:** *"Any remaining tags from the Medical Exemption Program must be
    returned. Do not give away or sell the tags"*; and the termination rule *"Once an application
    is approved, applicants are to renew on a yearly basis **unless it was identified that their
    need is temporary**. The service may be terminated if the conditions noted in the application
    form no longer apply."*
  - Verified exactly as the finder wrote them: 30 tags/yr free; annual renewal with **no** new
    Medical Professional Confirmation; 5-business-day review; site visit for Assisted Collection;
    *"Collection staff will not enter homes or garages"*; the wide signer list including **home
    care aide, occupational therapist and social worker** — which matters, because a family without
    a responsive GP can get this signed by the OT or the social worker they already have.
- **Catchment, per municipality:** all seven, wherever the household receives municipal curbside
  collection. No per-municipality variation is published.
- **Dated facts:** none. Annual renewal is a rolling obligation, not a date.

---

### W053 Supportive Housing (onsite support) — Region of Waterloo
- **VERDICT:** SHIP-WITH-CORRECTION (as routing + a disconfirmation; the row's value is telling a
  family what this is **not**)
- **Six tests:**
  1. *Entity* — Region of Waterloo Housing Services, funded by the Ministry of Municipal Affairs
     and Housing. First-party, verified on the page.
  2. *URLs* — **the register row's URL is truncated to a fragment.** The live page is
     `https://www.regionofwaterloo.ca/programs-and-services/housing-and-shelter/help-to-find-and-
     keep-a-home/housing-support-programs/` — **200 / 227,308 bytes**. I also probed the legacy
     form `regionofwaterloo.ca/en/housing-and-shelter/help-to-find-and-keep-a-home.aspx` →
     **404 (61,774-byte 404 body)**. Ship the full path; the `/en/…aspx` shape is dead.
  3. *Catchment* — Waterloo Region, with a **one-year residency history** requirement.
  4. *In-population* — **the disability hook is absent and that is the finding.** Verified verbatim:
     eligibility is *"Currently living without permanent housing"* + *"Lived in Waterloo Region for
     at least one year"* + an assessed support need + consent to the wait list. And the boundary:
     *"This support is **not** specialized mental health support, crisis support, therapeutic
     counselling, or medical support."* **A housed disabled adult does not qualify, however great
     their support need.** All ten of the finder's quoted strings returned exact matches.
  5. *Contact* — **the register row has none.** The page carries **519-575-4400** and
     `Regionalinquiries@regionofwaterloo.ca`, and names the front door in practice: *"Visit a
     **Starling – Housing Services Resource Centre** in Kitchener or Cambridge for more
     information."*
  6. *Currency* — page live and current.
- **What moved — one addition that turns a refusal into an answer:**
  - ⭐⭐ **The same page publishes the Region's own disability-keyed routing table, and neither the
    finder block nor the register row mentions it.** Under *"Other options for housing with
    support"*, verbatim structure:
    - **Physical disability** → *Independent Living Centre of Waterloo Region* · *Traverse
      Independence (acquired brain injury)* · *DeafBlind Ontario*
    - **Developmental disability** → *Developmental Services Ontario (DSO) **Central West***
    - **Older adults/retirement** → *Sunnyside Supportive Housing* · *Ontario Health atHome*
    - **Mental health and addictions** → *Here 24/7*
    This is the Region telling a disabled family, on its own page, exactly where to go instead —
    and it names **DSO Central West** as Waterloo's DSO office, a crosswalk fact worth carrying on
    its own. **This is the most consequential single addition in my batch.**
  - **The staffing caveat must ship, verbatim:** *"Buildings are typically **single-staffed and
    staff may not always be present onsite** (e.g., out at appointments, meeting with other
    tenants, on-call)."* This is not 24-hour supervised care and a family must not be told it is.
  - **The Region's own rationing warning must ship:** *"**Immediate access to supportive housing is
    not available through PATHS. There is more need for these supports than resources available.**"*
    And the priority rule: *"people who have the highest support needs and the longest experience
    of homelessness are first."*
  - The sibling **Portable Home-Based Support** figures are verified: *"approximately **10 people
    to each support worker**"*, *"Support is not available 24/7"*, three-to-six or twelve-to-
    eighteen month terms, Housing First principles.
  - **Still unsettled** (finder flagged, I confirm): the Region publishes **no list of Supportive
    Housing providers or buildings**, and nothing on whether an OW/ODSP personal-needs allowance is
    paid in these settings. Both need a call to Housing Services.
- **Catchment, per municipality:** region-wide eligibility; the physical front doors (Starling
  Resource Centres) are **Kitchener and Cambridge only**. A Wellesley, Wilmot, Woolwich or North
  Dumfries family must travel, and the row should say so rather than say "region-wide".
- **Dated facts:** none.

---

### W058 KidsAbility SPOT team, in the Special Needs Resourcing Collaborative (SNRC)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — KidsAbility (the Region's children's treatment centre) as a partner in the SNR
     Collaborative. Two witnesses: the SNRC site and KidsAbility's own domain.
  2. *URLs* — `snrcwaterlooregion.ca/kidsability/` **200 / 63,176 bytes**, read in full. ⚠ I
     re-confirmed the finder's dead link: **`https://www.kidsability.ca/spot` returns HTTP 404**
     with a 299,267-byte body — a soft-looking 404 that a size check alone would pass. SNRC's own
     `/about/` page links to it. **Do not type `kidsability.ca/spot` into any row.**
  3. *Catchment* — *"The SNR Collaborative provides support to licensed child care programs
     **across Waterloo Region**"*; all seven municipalities.
  4. *In-population* — met, verbatim: *"SPOT supports children with physical, communication,
     behavioural, or developmental challenges – **regardless of diagnosis or not**."* Ages: *"for
     children **up to 12 years of age**."* Inside 0–65.
  5. *Contact* — `spotservices@kidsability.ca`. Verified as the finder recorded it.
  6. *Currency* — page footer *"© 2026"*; brochure re-uploaded under a `/2026/06/` path.
- **What moved — the access route is narrower than the row implies:**
  - ⚠ **SPOT is a service to the child-care programme, not to the family.** Verbatim: *"The SNR
    Collaborative provides support to **licensed child care programs** across Waterloo Region"*, and
    SPOT *"strives to support **child care staff and caregivers** through consultation services"*.
    **A parent cannot self-refer.** The child must be enrolled in a licensed child-care programme in
    Waterloo Region, and that programme makes the SNAP referral. The register row says only "SNAP
    referral only", which reads as a form a parent fills in. Ship the enrolment precondition.
  - **The five clinician types are exact** and worth keeping because they are what a family is
    actually buying access to: Speech and Language Pathologists · Occupational Therapists ·
    Physiotherapists · Recreation Therapists · **Instructor Therapists (providing behaviour
    support)**.
  - **Funding, newly verified from the page footer:** *"Funding for the SNR Collaborative is
    provided by the **Region of Waterloo and the Province of Ontario**."* Free at point of use is
    the reasonable inference, but the page still **does not state a fee either way** — the finder's
    open question stands and I could not close it from the site.
  - **The other SNRC partner is KW Habilitation**, named in the site nav beside KidsAbility. If the
    pool carries SPOT it should carry the pair, or a family will think SNRC is KidsAbility.
- **Catchment, per municipality:** all seven — but gated on the *child care programme* being
  licensed and in Waterloo Region, not on the family's address.
- **Dated facts:** none.

---

### W063 SNR service-model evaluation (Access and Inclusion Plan, action 15)
- **VERDICT:** REJECT as a candidate row — fold into W058 and W148 as dated evidence
- **Six tests:**
  1. *Entity* — **it is not one.** This is item 15 of a Region of Waterloo Children's Services
     planning document, not a service, provider or benefit. Test 1 does not apply and the row
     cannot pass it.
  2. *URLs* — `regionofwaterloo.ca/media/54vgnmp5/access-and-inclusion-plan-final-access_dec2023.pdf`
     **200 / 3,469,630 bytes, 26 pages**, extracted with pypdf and read.
  3. *Catchment* — Waterloo Region, licensed child care.
  4. *In-population* — the evaluated service (SNR) is in scope; the document is not a service.
  5. *Contact* — none; it is a PDF.
  6. *Currency* — ⚠ **the document is dated December 2023 and calls itself Phase 1**, promising
     *"We commit to releasing **Phase 2**, which will build on the actions below."* Nearly three
     years on I found no Phase 2 in this pass. So it is a dated artifact, but a **2023** one, and
     it should never be used as evidence that something is running **today**.
- **What moved:** the finder's quotes are exact — *"A tiered service model was introduced in 2019"*
  with Tier 1 whole classrooms / Tier 2 small groups / Tier 3 individual children; *"More than 80%
  of educators reported that the tiered system addresses their concerns"*; and the named weak
  points *"increased clarity of roles in the system; the referral form completion process; and
  coordination of services between tiers."* **What the finder did not extract, and which is a
  genuine Layer 1 fact:** action 16 of the same plan — *"In 2023, two additional resource
  consultants began supporting children with special needs **in licensed home child care**"* —
  which is the disability hook that **W148** (Region of Waterloo Home Child Care) is missing.
- **Catchment, per municipality:** region-wide.
- **Dated facts:** the plan is **December 2023**, Phase 1. Any use of it must be phrased *"the
  Region's December 2023 Access and Inclusion Plan reported…"*, never in the present tense.
- **If REJECT:** not refuted — mis-typed. A 26-page plan PDF is a source, not a candidate. Attach
  the three-tier structure and the referral-form weak point to W058; attach action 16 to W148.

---

### W068 KidsAbility Seating and Mobility Services (paediatric ADP authorizers)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — KidsAbility Centre for Child Development, the Region's children's treatment centre.
     Two witnesses: its own domain and the provincial ADP authorizer register (per the finder).
  2. *URLs* — parent `kidsability.ca/programs-services/seating-and-mobility/` **200 / 320,659
     bytes**, read in full. **Child: I fetched the vendor-list PDF the finder left unfetched** —
     `kidsability.ca/wp-content/uploads/2026/02/Assistive-Devices-Vendor-List.pdf` **200 / 266,173
     bytes, 4 pages, extracted.** Both live.
  3. *Catchment* — ⚠ **CORRECTED.** The row says *"sites in Waterloo, Cambridge and Guelph"* and
     treats that as the catchment. The page's eligibility line is different and wider: *"**Live in
     the Region of Waterloo, Guelph, or Wellington County.**"* Sites ≠ catchment — exactly the
     failure the Waterloo addendum names on Community Support Connections. **All seven Waterloo
     municipalities are in catchment** even though there is no clinic in the townships.
  4. *In-population* — met, verbatim: *"Have a developmental or physical disability. Require a
     specialized seating and mobility system…"* Ages *"until they have completed high school"* —
     inside 0–65, with an explicit hand-off above it.
  5. *Contact* — fax **519 886-7292** for referrals and **1 888 372 2259 ext. 1373** for
     re-referrals, both verified (the page prints them with spaces, not the row's hyphens — same
     numbers). ⚠ **Both are referral-routing numbers, not a family intake line.** A caregiver
     dialling ext. 1373 without an OT is in the right place only for a *re*-referral.
  6. *Currency* — the vendor PDF sits at a `/2026/02/` upload path and I confirmed it resolves.
- **What moved:**
  1. **Catchment corrected** (above) — the biggest change on this row.
  2. ⚠ **The row's cost claim was not sourced from the page it cites.** Row: *"ADP funds 75% of the
     device (100% if the family receives OW/ODSP/ACSD)."* I grepped the seating-and-mobility page:
     **`75%` returns 0 hits.** The claim is nevertheless **true**, and I found its actual source —
     the vendor-list PDF: *"The ADP typically funds **up to 75%** of the approved device cost, while
     the remaining 25% is the client's responsibility, payable directly to the vendor"* and
     *"Individuals receiving **Assistance for Children with Severe Disabilities, Ontario Works or
     Ontario Disability Support Program**, may be eligible for **full (100%) coverage**."* Repoint
     the citation to the PDF. (This is the shape the brief warns about: a right answer attached to
     a page that does not say it.)
  3. **Three ADP eligibility conditions the row omits, all from the PDF:** Ontario residency **plus
     a valid OHIP card**; the device must be needed for **a minimum of six months**; and *"devices
     primarily used for **sports, employment, or educational purposes are not eligible**."* That
     last one is a live trap — a family seeking a chair for school will be refused on that ground.
  4. **The PDF is itself a Layer 1 asset the pool does not have:** a KidsAbility-curated list of
     ADP-authorised paediatric mobility vendors with addresses and phones, flagging that
     **"Vendors shown in bold offer paediatric products and services and have an established
     working relationship with KidsAbility"** — Mobility in Motion (Cambridge 519-623-9930; Guelph
     519-824-7789), Motion Kitchener (855-358-0414), National Home Health Care (Kitchener
     519-578-3188), Ontario Home Health (Cambridge 519-624-7587), Health is Best (Fergus
     226-383-1001), among others. Families may choose any vendor, *"however, some vendors primarily
     serve adult and long term care clients."*
  5. **Two adjacent KidsAbility programmes named on the same page** that the pool should check it
     has: the **ASD Diagnostic Hub** (*"as part of the MCCSS's Diagnostic Hubs"*, Guelph-Wellington
     and Waterloo Region) and **Augmentative Communication Services**, whose intake is the
     **SmartStart Hub**.
  - Verified exactly as written: OT-only referral rule; fax destination; rental/loaner wheelchairs
    need no clinic; *"Equipment repairs are the responsibility of the client and are arranged
    directly with the vendor. Seating and Mobility clinic is not involved with repairs."*
- **Catchment, per municipality:** all seven Waterloo municipalities + Guelph + Wellington County,
  by the page's own eligibility sentence. Clinic locations: Waterloo and Cambridge (and Guelph).
- **Dated facts:** vendor list is the February 2026 edition — phrase as *"KidsAbility's February
  2026 vendor list"*, since it is periodically replaced.

---

### W073 Affordable Transit Program (ATP) — Grand River Transit / Region of Waterloo
- **VERDICT:** SHIP-WITH-CORRECTION — **and one correction is an eligibility gate that excludes
  minors**
- **Six tests:**
  1. *Entity* — Region of Waterloo Transit Services (GRT). Three independent first-party witnesses
     now: the eSCRIBE staff report, GRT's ATP page, and GRT's fare-prices page.
  2. *URLs* — staff report `pub-regionofwaterloo.escribemeetings.com/FileStream.ashx?DocumentId=17688`
     **200 / 144,694 bytes, 3 pages**, extracted and read in full. I additionally loaded
     `grt.ca/en/fares-passes/affordable-transit-program.aspx` **200** and
     `grt.ca/fares-and-payment/fare-prices/` **200 / 76,047 bytes**.
  3. *Catchment* — all seven; *"You live in the Region of Waterloo."*
  4. *In-population* — met through the product, not the eligibility: the ATP product set includes
     **MobilityPLUS tickets**, and MobilityPLUS is the Region's specialized/para transit. Income
     test only, with a disability-gated product attached.
  5. *Contact* — **the register row's contact field lists the report's authors, which is useless to
     a family.** The usable route, newly verified: apply online at
     `webapps.regionofwaterloo.ca/ATP/ApplicationWizard`, in person at a **Community Services
     Welcome Space**, or phone **519-883-2100** (Region of Waterloo Community Services).
  6. *Currency* — report **TSD-TRS-26-007, dated June 2 2026**; and the prices are corroborated
     today on GRT's live public fare table.
- **What moved:**
  1. ⚠⚠ **ATP is age-gated at 18 and the row says it is not.** Row: *"not age-gated in the
     report."* True of the report — and the report is not the eligibility source. GRT's own ATP
     page states the criteria: *"You are **18 or older**"* · *"You live in the Region of
     Waterloo"* · *"You are **not a full-time college or university student**."* So a disabled
     16-year-old cannot hold an ATP card, and a disabled 19-year-old in full-time college is
     excluded outright. Both are squarely our population. **This is the correction that would
     otherwise have shipped a false eligibility.**
  2. **The price set is incomplete in the row**, which quotes only the MobilityPLUS strip. The full
     2026 set, verbatim from the report and confirmed on the live fare table: **ATP Stored Value
     $1.35 · ATP Monthly Pass $47.00 · ATP MobilityPLUS tickets (strip of 5) $6.75.**
  3. **The reference point the row lacks, from the live fare table:** regular **MobilityPLUS
     tickets, strip of 5, $15**; regular **MobilityPLUS monthly pass $104**. So ATP more than
     halves the specialized-transit ticket price — that is the sentence a family needs.
  4. ⭐ **A fact worth more than the discount, found on the fare page and absent everywhere in the
     pool:** *"**MobilityPLUS customers ride free on conventional buses and light rail.**"*
  5. **Household income limits are published and the row has none** (net income): 1 person
     **$31,875** · 2 **$45,078** · 3 **$55,208** · 4 **$63,749** · 5 **$71,724** · 6 **$78,077**.
     The report's *"Market Basket Measure"* basis is correct but not actionable on its own.
  6. **Scale, from the report:** *"today, over **22,000** applicants are approved for ATP - more
     than 2.5 times the original projection"*, and the subsidy has risen *"from 48% to 55%"*.
  7. Confirmed verbatim: *"All members of a household eligible for ATP can purchase the discounted
     fare products."*
  8. **Three sibling GRT services surfaced in the fare-page nav that the pool should check it
     holds:** *Specialized transit services for township residents*, *Taxi coupons*, and the
     **Transit support person program**.
- **Catchment, per municipality:** all seven for ATP. Note the township asymmetry: GRT/MobilityPLUS
  serves Kitchener/Waterloo/Cambridge/North Dumfries, while Wellesley, Wilmot and Woolwich are
  Kiwanis Transit territory (see **W181**) — and whether ATP applies to Kiwanis fares is **still
  unsettled**, exactly as the finder flagged.
- **Dated facts:** ⚠ The June 2 2026 report is a *recommendation* to amend the 2026 Fees and Charges
  By-law; I did not confirm passage. It does not matter to the family, and the report says why, in
  its own words: *"**GRT does not plan to raise ATP prices in its fare collection systems at this
  time.**"* Phrase the row as *"2026 ATP prices are $1.35 / $47.00 / $6.75, a 55% discount"* — which
  is corroborated on the live fare table today — not as *"Council approved on June 17"*.

---

### W078 Adult Emergency Dental Services (Region of Waterloo, Public Health & Paramedic Services)
- **VERDICT:** SHIP-WITH-CORRECTION — **the route the finder could not find is published, and it
  carries a once-per-lifetime cap**
- **Six tests:**
  1. *Entity* — Region of Waterloo Public Health. The finder's only witness was a Council minutes
     document. **I found the second, family-facing witness**: the Region's own dental-health
     branch, enumerated from `regionofwaterloo.ca/sitemap.xml`.
  2. *URLs* — the register row types **none**. Ship these, both **200**:
     `…/public-health/dental-health/public-health-dental-clinics/` (224,129 bytes) and
     `…/public-health/dental-health/access-dental-care/` (239,602 bytes). ⚠ The obvious guess
     `…/dental-health/dental-services-for-adults/` **404s** — do not type it.
  3. *Catchment* — Region-wide (Waterloo Region Public Health clinics).
  4. *In-population* — the finder's honest flag stands: the programme is defined by *not* being
     OW/ODSP, so it is the residual door. But the same branch **does** carry the ODSP-specific
     fact, verbatim: *"Ontario Disability Support Program (ODSP) recipients and their spouse 18
     years of age or older are eligible for dental coverage, managed by the province of Ontario.
     **In Waterloo Region, ODSP recipients may also be eligible for discretionary benefits
     including dentures and root canals**"* — questions to **519-575-4400 ext. 5010**. That is the
     in-population leg and it belongs on this row.
  5. *Contact* — **the register row has none.** Now verified: financial eligibility
     **519-575-4400 ext. 3086**; discretionary emergency coverage **519-883-2100 (option 1)**,
     Community Services; OW/ODSP dental questions **519-575-4400 ext. 5010**; free child dental
     screening ext. 5010, **TTY 519-575-4608**.
  6. *Currency* — the branch pages are live today; the budget vote is dated by the minutes.
- **What moved — four things, one of them decisive:**
  1. ⚠⚠ **ONCE PER LIFETIME.** Verbatim from the clinics page: *"Adults 18 and older who are not
     eligible for social assistance or discretionary benefits may be eligible for limited services
     in public health dental clinics. **Services are limited to extractions or fillings to
     eliminate pain and are accessible once per lifetime.**"* Neither the register row nor the
     finder block has this. It changes the advice completely: it is a one-shot, pain-elimination
     service, not a dental programme.
  2. ⚠ **The age band in the row is wrong on its own source's terms.** Row: *"low income adults
     (18-65)"*. That phrasing is from a **budget** document. The service page says *"Adults **18
     and older**"*, and routes 65+ to the Ontario Seniors Dental Care Program. Write it as
     "18 and older, with 65+ routed to OSDCP", which is true in both readings.
  3. **The escalation ladder the row lacks**, verbatim and in order: (a) OW or ODSP → **Canadian
     Dental Care Plan**; (b) *"If you're 18 or older and not registered for the CDCP, you can still
     get emergency dental care through OW. You'll need to call dental offices directly and ask if
     they accept patients on social assistance"*; (c) *"If you are not eligible for assistance and
     are experiencing a dental emergency, you may be eligible for **temporary emergency dental
     coverage through discretionary benefits**; to determine your eligibility, please call
     Community Services at **519-883-2100 (option 1)**"*; (d) only then the once-per-lifetime
     public health clinic.
  4. **How to apply, and the document a family will be sent away for:** *"To determine financial
     eligibility, call 519-575-4400 ext. 3086 or submit the Income Assessment form. **Eligibility
     must be determined once a year and this form needs to be completed each time.**"* And the
     required documents include *"Your and your spouse's… Notice of Assessment or proof of income"*
     **and** *"**Letter from Sunlife denying eligibility to the Canadian Dental Care Plan**."* That
     last one is the trap: a family must first be *refused* by CDCP, in writing, before this door
     opens.
  - Verified as the finder wrote them: the caseload and gate prose (*"An average of 72 adults are
    served per year and are not eligible for other financial assistance programs through OW, ODSP,
    or discretionary benefits"*), the $102,228 figure, and the defeated 2-to-13 vote.
- **Catchment, per municipality:** region-wide; the clinics are Public Health sites, so no
  township-specific door.
- **Dated facts:** the near-cut is a **defeated** motion, not a change. Phrase as *"a proposal to
  end the service was defeated 2–13"* — never as "the service was cut" or "the service was saved
  in 2025", both of which age badly. CDCP eligibility now reaches under-18s and adults; the row
  should not restate CDCP's own rules, only route to them.

---

### W083 Autism Direct Funding (ADF) — Sunbeam Developmental Resource Centre + Extend-A-Family Waterloo Region
- **VERDICT:** SHIP-WITH-CORRECTION — **the intake window is CLOSED today and the row does not say
  so**
- **Six tests:**
  1. *Entity* — two named agencies, two independent first-party sites. SDRC is MCCSS-funded
     (*"Funded by: The Ministry of Children, Community & Social Services"*, page footer).
  2. *URLs* — `sdrc.ca/applying-autism-direct-funding/` **200 / 160,810 bytes** (I loaded the
     rendered page directly, not the `wp-json` shortcode payload the finder had to read through);
     `eafwr.on.ca/autism-direct-funding-2026/` **200 / 79,415 bytes**. Both live, checked
     separately.
  3. *Catchment* — Waterloo Region only, stated twice and negatively: *"**NOTE: Funding is NOT
     available to individuals living outside of the Waterloo Region.**"* (twice on the EAFWR page)
     and *"children and youth under the age of 18 who live in Waterloo Region"* on SDRC's.
  4. *In-population* — met, verbatim: *"Families residing in Waterloo Region who have a child under
     the age of 18 with an **ASD diagnosis** are eligible to apply."* Under 18 — inside 0–65.
  5. *Contact* — **the register row gives an address and no phone.** SDRC's own footer publishes
     **Sunbeam Developmental Resource Centre, 205 – 1120 Victoria St. N., Kitchener, ON **N2B 3T2**,
     **(519) 741-1121**.** Postal code and phone both new.
  6. *Currency* — excellent and forward-dated; see below.
- **What moved:**
  1. ⚠⚠ **"Thank you to all who applied for funding in 2026. The application period is now
     closed."** And: *"**The form is currently not available. It will be posted on this page
     January 1, 2027.**"* The register row ships four application routes (online + three paper
     options) as if live. **Today none of them works.** A caregiver told to "pick up a paper form
     at Sunbeam's office" in August will make a wasted trip.
  2. ⚠ **The priority rule, which is the whole targeting logic, is not in the row:** *"**Note – Not
     every applicant is guaranteed to receive funding. Priority applicants will be those who are
     not yet receiving Special Services at Home funding.**"* A family already on SSAH should be
     told they are deprioritised, not sent to apply.
  3. **"INCOMPLETE FORMS WILL NOT BE CONSIDERED."** Verbatim, in capitals, on the EAFWR page.
  4. **The three permitted uses, absent from the row:** (1) *"cover the cost of summer camp
     programs (all camp programs are eligible i.e., inclusive and specialized programs)"*;
     (2) *"Respite support (e.g., to give caregivers a break) or 1-1 support (e.g., Support Worker
     at a camp program)"*; (3) *"Recreation/Leisure/Skill Developmental Programs"*.
  - Confirmed exactly as written: the **up to $500** amount; the joint SDRC/EAFWR initiative; the
    Kitchener office address; the three non-digital application options (which do exist, in the
    window — and the finder is right that they matter for Old Order Mennonite families).
  - **Newly surfaced from SDRC's own affiliations block:** Sunbeam Community & Developmental
    Services · Developmental Services Ontario · OADD · OHA · OASIS · **Brightside ABA Services**.
- **Catchment, per municipality:** all seven, and explicitly nobody else.
- **Dated facts:** ⚠ Today is 2026-08-22. Phrasing that reads true in both windows: *"Autism
  Direct Funding opens for applications each **January 1–31** for the programme year running the
  following **April 1 – March 31**. The 2026 round closed on 31 January 2026. The **2027-2028**
  form will be posted on SDRC's page on **1 January 2027** and the window runs to **31 January
  2027**, for programmes occurring **1 April 2027 – 31 March 2028**."* All four dates are quoted
  from the live page. Never write "apply now".

---

### W088 KidsAbility Resource Centre (lending library)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — KidsAbility Centre for Child Development, the region's CTC. First-party.
  2. *URLs* — `kidsability.ca/resource-centre/` **200 / 364,724 bytes**, read in full. (The finder
     recorded 75,141 bytes; the page has grown or renders differently — same page, live.)
  3. *Catchment* — KidsAbility's, i.e. Waterloo Region + Guelph-Wellington; pick-up sites named
     as Guelph, Kitchener, Cambridge, Waterloo.
  4. *In-population* — met, verbatim: *"Our resources include a wide selection of books, games,
     toys, and augmentative devices. In addition, we have a wide range of therapy equipment, such
     as standers, walkers, wheelchairs, and more!"* Not age-gated on the page.
  5. *Contact* — `rcentre@kidsability.ca`, verified 6 times on the page.
  6. *Currency* — site footer © 2026; the page is part of the maintained programme tree.
- **What moved:** the finder block is **exact on every quoted string** — the *"over 6,000 resources…
  you do not need to be a client"* line, the two-week loan with a one-week email extension, and,
  critically, the exclusion: *"**The Resource Centre is not staffed by therapists. Families are
  welcome to access any materials they wish from the Resource Centre except for therapeutic
  equipment. For therapeutic equipment such as walkers, bikes, sledges, wheelchairs, etc., please
  consult with your therapist.**"* The finder's own warning — *do not write "borrow a wheelchair
  with no referral"* — is correct and must survive into the row. **What I add:**
  - **A borrowing limit the row does not carry:** *"You can borrow **up to 4 resources at a time**,
    and they're due back in 2 weeks."*
  - ⭐ **No late fees**, stated as policy: *"we don't impose any late fees on our borrowed
    resources"*, with a request to return promptly. For a family already juggling appointments,
    "no late fee" is the fact that makes them use it.
  - **Two ways in, and both need an account first:** in-person borrowing (receptionist checks items
    out) and online-browse-then-pick-up; the account form can be completed on-site or online.
  - **Browse categories published:** Toys & Games · Books · **Augmentative Communication Devices**.
- **Catchment, per municipality:** pick-up at Kitchener, Cambridge, Waterloo (and Guelph, outside
  the area). No pick-up point in North Dumfries, Wellesley, Wilmot or Woolwich — say so, because
  the whole value is collecting a physical item.
- **Dated facts:** none.

---

### W093 Community Healthcaring Kitchener-Waterloo (CHC) — and its onsite ODSP/OW navigator
- **VERDICT:** SHIP-WITH-CORRECTION — **and one correction stops us sending a refugee family to a
  site the Centre has left**
- **Six tests:**
  1. *Entity* — real, and the finder's Public Accounts derivation is sound. ⚠ **But the origin
     story needs correcting** — see below.
  2. *URLs* — `healthcaringkw.org/` **200 / 92,909 bytes**, `/primary-health-care` **200 / 28,829
     bytes**, `/onsite-partners` **200 / 29,781 bytes**. All three live, checked separately.
  3. *Catchment* — Kitchener–Waterloo. The site still publishes no formal municipal catchment
     sentence; the framing is *"anyone facing barriers to health services… in the Kitchener-Waterloo
     region"*. Recorded as a gap, not invented. **The operative gate is rostering, not geography.**
  4. *In-population* — met through the onsite partners, not through a disability eligibility
     sentence. The Home and Community Care coordinator's listed supports (OT · PT · PSW · SW · SLP ·
     Nursing incl. wound care and IV meds · Nursing Clinic · Palliative Care Support) are the
     in-population leg.
  5. *Contact* — **now first-party verified**, which the finder explicitly declined to assert:
     **(519) 745-4404**, fax **(519) 745-3709**, **44 Francis St S, Kitchener, ON N2G 2A2**, all
     printed in the site footer and header. Community programmes: **519-745-4404 ext. 234**.
  6. *Currency* — footer *"© Copyright 2026"*; the events block on the home page lists dated
     **August 2026** programmes (Aug 24 "Let's Grow Together", Aug 24 "Eat Well Spend Less",
     Aug 25 "Hearing Clinic – Francis St.").
- **What moved:**
  1. ⚠⚠ **THE REFUGEE HEALTH SITE HAS MOVED, AND OUR ROW WOULD SEND A FAMILY TO THE OLD ONE.** The
     home page's booking block reads: *"Primary Location — 44 Francis St. South, Kitchener,
     Ontario… Book Refugee Health Appointment — **(Refugee Health Appointments formerly at 310
     King St. E.)**"* The register row publishes *"refugee-health site at 310 King Street East"* as
     a current address. ⚠ The Centre's **own onsite-partners page still says** *"a Settlement Worker
     at our Refugee Health location at 310 King Street East"* — so the two first-party surfaces
     disagree and the home page is the newer one. **Ship 44 Francis St S; mark 310 King St E as
     "formerly".**
  2. ⚠ **It is a MERGER, not a rename.** Verbatim: *"Founded by **The Kitchener Downtown Community
     Health Centre** and **Sanctuary Refugee Health Centre**… Our founding organizations are the
     Kitchener Downtown Community Health Centre, which opened in **2000** and the Sanctuary Refugee
     Health Centre which opened in **2013**."* The register row calls it *"the RENAMED successor of
     Kitchener Downtown Community Health Centre"*. That is half the story and it loses Sanctuary,
     which is the body a refugee family would search for.
  3. **The rostering exclusion is verified verbatim** and must lead the row: *"Community
     Healthcaring Kitchener-Waterloo **is not a walk-in clinic**. The Health Centre does provide
     some same day appointments. **The following services are provided for rostered clients of the
     Centre.**"* So the onsite partners are not a drop-in door.
  4. **The ODSP-vs-OW contradiction is confirmed live** — the nav item and heading read *"ODSP
     Assistance"* / *"ODSP – Navigator"* while the sentence beneath reads *"an **Ontario Works
     Caseworker** who helps clients navigate social assistance benefits."* Carry the contradiction
     and route the caregiver to phone and ask, exactly as the finder said.
  5. **The onsite-partner and service list is longer than the row's three**, from the site's own
     nav: WRIDS (Waterloo Region Integrated Drug Strategy) · Home and Community Care · **Outreach
     Worker – House of Friendship** · ODSP Assistance · **Respirology – St. Mary's General
     Hospital** · KW Multicultural Centre Settlement Worker · **Camino – Counselling**. And on the
     services side: **HART Hub Waterloo Region**, Ontario Seniors Dental, Diabetes Education,
     Breastfeeding Buddies, Chiropodist, Pharmacist, Dietitian, Counselling, **Outreach Primary
     Care team** (physician, NPs, nurses, outreach workers and a social worker for people
     experiencing homelessness).
  6. ⭐ **A fact worth a row of its own:** *"Community Healthcaring Kitchener-Waterloo located at 44
     Francis Street South, Kitchener **is a warming/cooling and clean air space**. We provide space
     for the public to get temporary relief from heat or cold, or poor air quality during regular
     business hours."* No rostering needed for that.
- **Catchment, per municipality:** Kitchener (both sites); serves Kitchener–Waterloo. Nothing for
  Cambridge or the four townships.
- **Dated facts:** the August 2026 event dates are per-month and must not be shipped. The
  "formerly at 310 King St E" wording is itself the durable phrasing — use it.

---

### W098 Muslim Social Services Waterloo Region (MSSWR)
- **VERDICT:** REJECT as a standalone row — **author the Counselling Collaborative instead and list
  MSSWR as one of its doors**
- **Six tests:**
  1. *Entity* — real and well-evidenced. ⚠ **And the finder's domain finding is refuted:** the row
     records `muslimsocialservices.ca` and `mssk-w.org` as DNS failures and says msswr.org was
     never loaded. **I loaded it: `https://msswr.org/` → 200, 2,761,454 bytes, live**, redirecting
     to the `www.` host. The org's own site exists.
  2. *URLs* — `msswr.org` **200**; `counsellingwr.ca` **200 / 93,850 bytes**.
  3. *Catchment* — Kitchener office; regional through the Collaborative.
  4. *In-population* — **STILL FAILS, and now on better evidence.** I read MSSWR's own site. Its
     published service structure is *Youth Empowerment / Youth Programs*, *Pathways for Adults*,
     *Counselling Services*, *Community Resources*, *Knowledge Hub*. **There is no
     disability-eligibility sentence anywhere on its own surface.** The disability relevance is
     entirely inherited from CCWR's scope line (*"Autism, ADHD, Neurodiveristy"*; *"Coping with
     health concerns and disabilities"* — I confirmed those strings on `counsellingwr.ca`). The
     finder was right to call this MEDIUM; having now read the site the finder could not reach, the
     answer is that test 4 is met by the **Collaborative**, not by this agency.
  5. *Contact* — verified on MSSWR's own site: **Phone (226) 240-8996**, **info@msswr.org**,
     **Mailing Address: 480 Charles St E, Kitchener, ON N2G 4K5**. ⚠ **A second address appears in
     the site's own `<title>`: "65 Hanson Avenue, Kitchener, ON"** — so the org publishes a mailing
     address and a location that differ. Do not ship one as the other. `counsellingwr.ca`
     independently lists *"Muslim Social Services Waterloo Region · 480 Charles St. E, Kitchener ·
     226 240-8996 · www.msswr.org"* — two backends agreeing.
  6. *Currency* — the site banners *"Our **2025** Annual and Impact Reports are available to view"*
     and a *"2025 Impact Snapshot"*; CCWR lists it live. Current, if a year behind.
- **What moved:** the domain finding (above) is the correction — it turns "verified only through a
  third party" into "verified first-party, and the first-party read makes the scope answer worse,
  not better". **The structurally right row is the Counselling Collaborative of Waterloo Region**:
  it is the body with the published disability scope, the sliding scale (*"No one is turned away
  based on an inability to pay"* — confirmed on counsellingwr.ca), and the centralized intake
  **519-884-0000**. MSSWR, Interfaith Counselling (519-662-3092), Shalom, Woolwich Counselling and
  the other partners are its doors, and each has a "Group Information Page" on the CCWR site.
- **Catchment, per municipality:** through CCWR, region-wide; MSSWR's own office is Kitchener.
- **Dated facts:** none.
- **If REJECT:** not refuted — **scope**. Every factual element checks out, including one the
  finder could not check. It fails test 4 on its own source's prose, which is the test the finder
  itself flagged. Ship CCWR, name MSSWR inside it.

---

### W103 Woolwich Community Health Centre — a FOURTH site (New Hamburg, Wilmot)
- **VERDICT:** SHIP-WITH-CORRECTION — **and the register row is a MERGED EXTRACT that must not be
  shipped as it stands**
- **Six tests:**
  1. *Entity* — Woolwich Community Health Centre, a CHC. First-party; funded in part by **Ontario
     Health West** and receiving **Public Health Agency of Canada** support (both stated in the
     footer).
  2. *URLs* — `https://wchc.on.ca/` **200 / 56,894 bytes** (the `www.` host redirects to the bare
     host — record the bare host). The register row types **no WCHC URL at all**.
  3. *Catchment* — ⚠ **CORRECTED UPWARD, and confirmed live today.** The footer publishes **four**
     sites: **WCHC – New Hamburg Site, 145 Peel Street, New Hamburg, ON N3A 1E7 (Temporary
     Location)** · WCHC – Linwood Site, 3777 Manser Road, Linwood N0B 2A0 · WCHC – Wellesley Site,
     1401 Queen's Bush Rd., P.O. Box 187, Wellesley N0B 2T0, **(519) 656-9025** · WCHC – St. Jacobs
     Site, 10 Parkside Drive, P.O. Box 370, St. Jacobs N0B 2N0, **(519) 664-3794**. The site's own
     "Locations & Contact" nav lists only **three** (Wellesley, St. Jacobs, Linwood). **The two
     first-party surfaces still disagree, exactly as the finder found, and the disagreement is
     live.** New Hamburg is in **Wilmot**, so WCHC reaches a fourth municipality.
  4. *In-population* — CHC primary care plus (from the nav) the **Ontario Seniors Dental Care
     Program (OSDCP)** and Community Health Links.
  5. *Contact* — the two site phones above, plus a **nurse line 226-338-4132** published on the
     home page (*"one of our nurses at 226-338-4132"*). New.
  6. *Currency* — *"© 2026 Woolwich Community Health Centre"* and a **Fall 2026 Newsletter**
     linked from the home page. Strong and dated.
- **What moved:**
  - ⚠⚠ **THE REGISTER ROW IS A MECHANICAL MERGE OF TWO UNRELATED FINDER BLOCKS.** Its `route` and
    `contact` fields carry **Community Housing Access Centre** content — `housingapplication@
    regionofwaterloo.ca`, *"Christina Hall, 1-888-941-1121, c.hall@sunbeamcommunity.ca"*, a DSO
    Housing Navigator, a Supportive Housing Registry — none of which has anything to do with WCHC.
    The `already_carried` field is a CHAC grep block. **Shipping this row as extracted would attach
    a Sunbeam housing worker's direct line to a Wilmot health centre.** This is the extractor error
    class the verifier brief warns about, caught in the act. The row must be split: WCHC's fourth
    site is one fact; the CHAC/Housing Navigator material is a separate candidate and is **not**
    verified here.
  - **The finder's caution was right and I confirm it:** flagged, not asserted as a correction to a
    shipped row. Ask WCHC which list is current — but ship the New Hamburg address, because a
    temporary location that is published in the footer with a postal code is a real door.
- **Catchment, per municipality:** Woolwich (St. Jacobs), Wellesley (Wellesley village, Linwood),
  and now **Wilmot (New Hamburg)**. ⚠ Cross-reference the Waterloo structural addendum: **New
  Hamburg sits inside the N3A postal FSA that the province's own router splits between Waterloo
  Wellington and South West home care.** A WCHC New Hamburg patient's home-care region is not
  determinable from the address — route them to the postal router.
- **Dated facts:** *"(Temporary Location)"* is itself the durable phrasing for New Hamburg — carry
  the parenthesis, and set a re-verification trigger, because a temporary site moves.

---
