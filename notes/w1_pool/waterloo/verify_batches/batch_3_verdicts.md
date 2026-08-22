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

### W108 Looking Out For Me — Abuse Prevention and Awareness (Extend-A-Family Waterloo Region)
- **VERDICT:** SHIP-THIN · **PHONE**
- **Six tests:**
  1. *Entity* — Extend-A-Family Waterloo Region, a Waterloo developmental-services charity, on its
     own domain. Second witness: EAFWR is the named co-deliverer of Autism Direct Funding on
     SDRC's site (**W083**), which is an independent first-party corroboration of the agency.
  2. *URLs* — `eafwr.on.ca/training/looking-out-for-me/` **200 / 90,515 bytes**, read in full.
  3. *Catchment* — Kitchener office (91 Moore Ave.); delivered as a **private** session, so the
     location is arrangeable. No municipal restriction published.
  4. *In-population* — met, verbatim: *"This workshop is geared towards an adult audience. It is
     designed for **adults living with a disability**, Direct Support People, employees in
     developmental services, families and community members."*
  5. *Contact* — **519-741-0190** verified on the page, plus the online expression-of-interest form.
  6. *Currency* — ⚠ **this is why it ships THIN.** The finder recorded the page `modified`
     **2023-12-21**, carried on a `/training/` index modified 2026-05-29. The page is live and the
     form is live, but nothing on it is dated later than 2023.
- **What moved:**
  - **A sentence that explains why the training exists, and which the row does not carry:** *"This
    workshop is offered in compliance with **Quality Assurance Measures (QAM) for Adults
    Served**."* QAM is the O. Reg. 299/10 compliance regime for MCCSS-funded developmental
    services — so this is a regulatory-driven offering, which is a much better predictor that it is
    still running than the page's 2023 timestamp is.
  - **The intake asymmetry the finder flagged is confirmed:** the form's *"I am a"* options are
    *Community Member · EAFWR Employee or Volunteer · EAFWR Family or Person who receives support*
    — so a **non-client can request it**, which the page's own "speak to your Support Coordinator"
    instruction would otherwise hide. Keep that in the row; it is the difference between a family
    calling and not calling.
  - The form's wording is *"Let us know you are interested and we will contact you to arrange a
    private training"* — i.e. **there is no scheduled public session**; this is a request-and-wait.
    The row should not imply a calendar.
  - **Free** — confirmed.
- **Catchment, per municipality:** not published. Do not assert region-wide; EAFWR is a Waterloo
  Region agency and the row should say "Waterloo Region agency, delivered privately on request".
- **Dated facts:** none published, which is the problem. **PHONE ledger:** 519-741-0190 — confirm
  the training is still offered and whether a community member (non-client) request is accepted.

---

### W113 New Haven Learning Centre — OAP Caregiver-Mediated Programs into Waterloo Region
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — real; live commerce site on `newhavencentre.com`. ⚠ The finder's warning stands and
     I confirm it: **`www.newhavenlearning.com` does not resolve**; the live domain is
     `newhavencentre.com`. Second witness: wwhealthline record 220377 (healthline family, 6-digit
     id — **not** a 211 skin, so this is a genuine second backend).
  2. *URLs* — `newhavencentre.com/products/prt-waterloo` **200 / 182,105 bytes**, read in full.
  3. *Catchment* — a **Waterloo-named product page** on the operator's own site: *"Interested in
     our **Waterloo** Caregiver-Mediated Early Years Program?"* The head office is not local. Carry
     it as a body serving Waterloo from outside, exactly as the finder advised.
  4. *In-population* — ⚠ **CORRECTED, and the correction is a hard age gate.** The register row
     takes its eligibility from the healthline record's generic *"children and youth with a
     diagnosis of Autism Spectrum Disorder"*. **The product page publishes: AGES — "Under 48
     months."** That is under four years, not "children and youth". A family with a seven-year-old
     will be turned away. **This is the correction that matters most on this row.**
  5. *Contact* — `info@newhavencentre.com` verified on the page. The row's **647-465-7811** and the
     two named clinicians (Sandra Hughes BCBA, Sarah Palermo RBT) come from the healthline record,
     not from this page — attribute them there.
  6. *Currency* — a live commerce page with a registration call to action; no date published.
- **What moved:**
  1. **Ages: under 48 months** (above).
  2. ⚠ **It is not a private purchase — it is an OAP delivery.** Verbatim: *"**For families funded
     through the Ontario Autism Program (OAP)**, caregivers will work with a dedicated team to
     complete group and individual consultations."* The register row frames New Haven as *"A
     private ABA provider"*, which is true of the company but wrong about this product: the family
     pays with OAP funding, and the row must say so or a family without OAP funding will assume
     they can buy it.
  3. **Dose and duration, absent from the row:** **4–6 months**, **1–2 hours weekly**.
  4. **The programme has a name:** *"**Ready, Set, Thrive!** uses the PRT (Pivotal Response
     Training) Model… a child-led approach focusing on 4 key areas of early childhood development:
     motivation, responding to multiple cues, self-management and social interactions."* The row
     calls it "PRT" and "SCERTS" generically.
  5. **No price is published** anywhere on the page. Do not assert one.
  - The finder's reason for the row is sound and worth preserving: the pool records that
    **KidsAbility has paused its ABA therapy service**, so this is the purchasable substitute for
    the same programme type in the same region.
- **Catchment, per municipality:** a Waterloo-Region delivery point with in-home / community /
  virtual options; no per-municipality detail published, and the townships are unaddressed.
- **Dated facts:** none.

---

### W118 Parkinson Society Southwestern Ontario — Waterloo Region
- **VERDICT:** SHIP-WITH-CORRECTION — **there are FOUR local groups, and one of them is a
  caregiver group**
- **Six tests:**
  1. *Entity* — verified with a registry leg the row lacks: the site footer publishes **Charitable
     Number 83130 2708 RR0001**. Second witness: wwhealthline 214967 (6-digit healthline id).
  2. *URLs* — `psso.ca/programs-services/support-groups/` **200 / 97,072 bytes** (the `www.` host
     301s to the bare host, as the finder recorded). ⚠ **The row's URL is the wrong child.** The
     page that actually lists the groups is
     `https://psso.ca/programs-services/support-group-listings/` (plural), which I loaded
     **200 / 99,471 bytes**. The guess `psso.ca/support-group-listing/` **404s** — I checked.
  3. *Catchment* — southwestern Ontario; the listing's own city filter includes **Cambridge,
     Kitchener and Waterloo**.
  4. *In-population* — met; and the under-65 leg is real: **"Young-Onset Parkinson's Disease
     (YOPD)"** is a named programme in the site's own Programs & Services nav. Confirmed.
  5. *Contact* — verified verbatim in the footer: **123-4096 Meadowbrook Drive, London, ON N6L
     1G4**, Toll Free **1-888-851-7376**, Local **(519) 652-9437**, Fax (519) 652-9267,
     **info@psso.ca**.
  6. *Currency* — excellent: the site's own banner reads *"The Walk for Parkinson's Starts Soon!
     … Join us **September 12 & 13** at one of 14 Walk locations across southwestern Ontario"* —
     a forward-dated 2026 event, three weeks out.
- **What moved:**
  1. ⭐⭐ **The row names two Waterloo-Region groups; the live listing publishes FOUR, and the
     fourth is the one this project exists for:** *Cambridge Parkinson's Support Group* ·
     *Kitchener Parkinson's Support Group* · *Waterloo Parkinson's Support Group* · **_Waterloo
     Carepartners Support Group_**. A dedicated caregiver group in Waterloo is not in the register
     row, not in the finder block, and not in the healthline records the finder worked from. There
     is also a *Carepartner Support Group* run from London **"Virtual via Zoom and In-person"**,
     reachable from anywhere in the region.
  2. ⚠ **The row makes PSSO look like it has a Waterloo office. It does not.** The row's *"service
     base at Westhill Retirement Residence, 25 Westhill Dr, Waterloo"* is from healthline record
     214967. **PSSO's own site publishes exactly one address — the London head office.** Westhill
     is a group *meeting venue*, and venues change. Ship "meets in Waterloo; confirm the venue on
     the group's page" rather than an address.
  3. **The finder's index-defect warning is well made and I endorse it:** record 214967 gives the
     address as Waterloo N2T while its Location field says "Kitchener (Rockway)". Two different
     cities. Trust the address field, not the Location field — and better, trust PSSO's listing.
  4. **Registry leg added:** charitable number, above.
  - Confirmed as written: *"Free"*; *"Call or email"*; eligibility *"People diagnosed with
    Parkinson's disease, their families and friends"*; the programme list (counselling, voice
    training "Louder, Clearer", newly diagnosed series, music choir, boxing, PEP Online, getting
    connected).
- **Catchment, per municipality:** groups in **Cambridge, Kitchener, Waterloo**. **Nothing in North
  Dumfries, Wellesley, Wilmot or Woolwich** — a township family travels, and the London virtual
  carepartner group is their realistic option. Say both.
- **Dated facts:** the Walk is **12–13 September 2026** — a per-year event; do not ship the date,
  ship "an annual September walk".

---

### W123 Cystic Fibrosis Canada — Kitchener-Waterloo and District Chapter
- **VERDICT:** REJECT as a row — **replace with the WRHN @ Midtown Paediatric CF Clinic**
- **Six tests:**
  1. *Entity* — the chapter exists (CF Canada runs volunteer chapters and a KW & District one is
     referenced in search results and on Facebook), but I could not corroborate it from a live
     first-party page.
  2. *URLs* — ⚠⚠ **BOTH FAIL, AND ONE IS A SOFT 404.** The row's typed URL
     `cysticfibrosis.ca/about-us/in-your-community/chapters` returns **HTTP 200 with 132,273
     bytes** — and the body reads *"Sorry! Page Not Found."* The finder recorded it as *"LOADED-OK
     200, 37,046 bytes"*, which a status check and a size check both pass. I also tried
     `cysticfibrosis.ca/about-us/our-teams/chapter-presidents` — **also a 200-with-404-body**,
     confirmed twice (curl and an independent fetch). **This is precisely the "verify a 200 by its
     body" trap, and it fired on the only URL this row has.**
  3. *Catchment* — only from wwhealthline 214590: Area Served *"Waterloo Region and area"*.
  4. *In-population* — met in the abstract (*"People affected by cystic fibrosis and their
     families"*), but from an index record, not from the body's own prose.
  5. *Contact* — ⚠ **there is no local contact.** The only address is the national office in
     **Toronto** and a national toll-free line, **1-800-378-2233**. The finder was right not to
     publish a Kitchener address.
  6. *Currency* — the healthline record was updated 2 September 2025; CF Canada's own footer says
     **© 2025**. No dated first-party artifact for the chapter.
- **What moved:** the corroboration the row leans on is thinner than it looks. The two `211ontario.ca`
  hits that surface for this body carry the **same 8-digit record id (73448634)** under two
  different slugs — **one record published twice, not two witnesses** — and 211 is out of scope for
  discovery here in any case. Strip that, and the chapter rests on one healthline record and a
  Facebook page.
- **The replacement, which is what a CF family actually needs, and which I verified exists:**
  **WRHN @ Midtown — Paediatric Cystic Fibrosis Clinic**, *835 King Street West, Kitchener*,
  **(519) 749-4300 ext. 3649**; quarterly visits, multidisciplinary team (paediatrician, nurse,
  dietitian, physiotherapist, respiratory specialists). Adult CF sits with the St. Mary's
  respiratory/thoracic service. ⚠ **Structural note for the orchestrator:** Grand River Hospital
  and St. Mary's now publish as **Waterloo Regional Health Network (WRHN)**, and `grhosp.on.ca`
  titles itself *"Waterloo Regional Health Network @ Midtown (formally Waterloo Regional Health
  Network)"*. Any Waterloo row naming "Grand River Hospital" needs re-checking against that.
- **Catchment, per municipality:** the clinic serves the region from Kitchener.
- **If REJECT:** the evidence is the soft 404 on both first-party URLs, the absence of any local
  address or phone, the absence of a dated first-party artifact, and the collapse of the claimed
  second index witness into one record id. A volunteer fundraising chapter with no local door is
  not a Layer 1 row; the clinic is.

---

### W128 Healing Little Hearts — Hospice Waterloo Region children's grief programme
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Hospice Waterloo Region, accredited charity (the finder records CRA 140415795
     RR0001). First-party.
  2. *URLs* — parent `hospicewaterloo.ca/peer-support-groups/` **200 / 299,274 bytes** and **the
     real child** `…/peer-support-groups/healing-little-hearts/` **200 / 297,498 bytes** — I loaded
     the child separately and it is live. The finder's warning holds: the *guessed* top-level
     `/healing-little-hearts/` returns an empty body on a 200-class fetch.
  3. *Catchment* — region-wide; sites at **100 Solstice Way, Waterloo N2K 0G3** (Gies Family
     Centre) and Langs Community Hub, **1145 Concession Road, Cambridge N3H 4L5**.
  4. *In-population* — met, verbatim and exact: *"Healing Little Hearts is a 7-week program for
     children ages 4-12 and their parents/caregivers…"* plus *"We recommend any 4-year-olds
     registered for Healing Little Hearts be attending kindergarten"* and *"The children's programs
     are led by professional therapists and 1-2 trained volunteers."* All three grepped exact.
  5. *Contact* — **519-743-4114** verified four times (the child page prints it as
     *"Call Us Today At 519.743.4114"*). ⚠ **Every email address on the site renders as
     `[email protected]`** — the site obfuscates them, so **ship the phone, never an email.**
  6. *Currency* — the finder's `wp-json` `modified` of 2026-08-19 on the child page is consistent
     with what I loaded; the site is actively edited.
- **What moved:**
  1. ⭐ **The caregiver half of the programme is missing from the row**, and it is the half that
     matters here: *"This program also features a **peer-led group for parents and caregivers** to
     help them understand how children mourn and how to help them express their feelings of loss."*
     A grieving caregiver is not just a chauffeur to this programme; they get their own group.
  2. ⚠ **The "free" claim is not on either page.** I grepped both: *no charge*, *free*, *no cost*
     and *fee* all return **zero**. The finder's cost line comes from an **org-level statement
     quoted in a different finder file** (`06_snowball.md`). That may well be right, but the
     citation must point there, not at the programme page. Do not assert "free" on this page's
     authority.
  3. ⚠ **No dates are published.** The page says *"To see upcoming group dates, please visit the
     complete calendar"*, and the sibling "Death by Substance" group on the parent page says
     *"**2026 dates to be determined**"*. So the row must route to the calendar and the phone, not
     imply an open intake.
  4. **The four published outcomes, worth carrying because they set a parent's expectations:**
     children *"Learn about and name a wide range of feelings · Practice healthy ways of expressing
     their emotions · Share memories about the person who died · Develop a sense of community among
     understanding, grieving peers."*
  5. **The self-referral rule is confirmed:** *"Community members looking for help do not need to
     fill in a form. Please call us directly."* The referral form is for health professionals only.
  6. Minor internal inconsistency to be aware of: the parent page's framing sentence describes
     *"either an eight-week program or a monthly drop-in"* while Healing Little Hearts is a
     **7-week** programme. Ship 7 weeks — it is the programme's own number.
- **Catchment, per municipality:** delivered at **Waterloo** and **Cambridge** sites. A Kitchener,
  North Dumfries, Wellesley, Wilmot or Woolwich family travels to one of the two.
- **Dated facts:** none shippable. Route to the calendar.

---

### W133 The six French-language health planning entities were abolished — Entité² is folded into the CPSSF
- **VERDICT:** SHIP-WITH-CORRECTION (as a closure/redirect fact) — **and the finder's one open
  item is now closed in the successor's favour**
- **Six tests:**
  1. *Entity* — Entité² (planning entity for Waterloo, Wellington, Hamilton, Niagara, Haldimand,
     Brant) — **abolished**. Successor: the **Centre de planification des services de santé en
     français**, which publishes in English as the **French Language Health Services Planning
     Centre (FLHSPC)**.
  2. *URLs* — `entitesante2.ca/` **200 / 58,277 bytes** — the dead body's site is still fully
     served. ⚠⚠ **AND THE SUCCESSOR IS LIVE — the finder's `000` was a hostname artifact.** The
     finder probed `https://www.cpssf.ca/` and got no body. I reproduced that (`www.cpssf.ca` is
     **not in the TLS certificate's altnames** and returns **404 over HTTP**) and then probed the
     **bare host**: `https://cpssf.ca/` → **200 / 122,801 bytes**, `<title>` *"Centre de
     planification des services de santé en français"*, with a working English mirror at
     `https://cpssf.ca/en/` (200 / 122,748 bytes) and *"2026 CPSSF. All rights reserved."* in the
     footer. **The successor is confirmed live, first-party, and current.** This is the brief's
     "registries settle liveness, domain probes don't" rule firing on a `www` prefix.
  3. *Catchment* — the abolished entity covered **Waterloo, Wellington, Hamilton, Niagara,
     Haldimand, Brant**; the successor is province-wide with regional directors.
  4. *In-population* — a planning body, not a service. It produces no family-facing row; its value
     is negative — stopping us from sending a francophone family to a body that no longer exists.
  5. *Contact* — the durable artifact remains the named human on the predecessor's page,
     **Annie Boucher, Directrice régionale, annieboucher@cpssf.ca**. ⚠ The successor's English home
     page publishes **no email or phone in its body** (I extracted and found none); its contact
     sits behind a "Contact us" page. Ship the named director's address and the site.
  6. *Currency* — predecessor: *"opérationnel depuis le 1er septembre 2025"*, © 2026 site still
     served. Successor: © 2026.
- **What moved:**
  - **The successor is live** (above) — the finder explicitly could not confirm this and flagged it.
    Closed.
  - **The English name is new and it is the one our users need:** *"French Language Health Services
    Planning Centre"*. The whole pool carries only the French string.
  - The abolition prose is verified verbatim on `entitesante2.ca`: *"Le Centre remplace les six
    entités régionales de planification des services de santé en langue française qui remplissaient
    leurs fonctions respectives depuis 2010. Le personnel des six entités existantes a été
    transféré au Centre."*
  - **The trap the finder identified is real and still live today:** `entitesante2.ca` serves a
    complete site with a 2026 copyright. Anyone landing there takes it for the operating body.
- **Catchment, per municipality:** all seven Waterloo municipalities were inside Entité²'s
  territory; all seven are now inside the CPSSF's.
- **Dated facts:** ⚠ Phrase as *"the six regional French-language health planning entities were
  replaced by the Centre de planification des services de santé en français (French Language Health
  Services Planning Centre), operational **since 1 September 2025**"* — a past event stated as a
  standing state, which reads true indefinitely. Do not write "will be replaced".

---

### W138 North Dumfries and Wellesley — water and wastewater are REGIONAL
- **VERDICT:** SHIP-THIN (structural routing knowledge; not a programme)
- **Six tests:**
  1. *Entity* — Region of Waterloo Water Services; Townships of North Dumfries and Wellesley.
     Two municipal first-party pages.
  2. *URLs* — `northdumfries.ca/living-here/utilities/water-and-waste-water/` **200 / 68,371
     bytes**; `wellesley.ca/home-property-and-roads/regional-services/` **200 / 86,640 bytes**.
     Both live, checked separately.
  3. *Catchment* — North Dumfries and Wellesley, per-township, each stated on its own page.
  4. *In-population* — **none.** This is a structural fact about which counter to call, not a
     benefit. It ships as routing.
  5. *Contact* — verified verbatim: **ARWater@regionofwaterloo.ca**, **226-753-2261** for billing;
     **519-575-4400** for meters and shut-off valves.
  6. *Currency* — pages live; the rate table is published as current.
- **What moved:**
  - **The register row's `name` is "North Dumfries + Wellesley"** — an extractor artifact, not a
    name. Author it as *"Water and wastewater billing in North Dumfries and Wellesley — the Region
    bills, not the Township."*
  - **The rates, verified on the page:** water **$3.65 per cubic metre + $12.00 monthly**;
    wastewater **$2.76 per cubic metre + $11.00 monthly**, under a table headed *"Current Water
    Rates in Wellesley and North Dumfries"*, with the caution *"Please note that the Township of
    North Dumfries has a **different water rate** than other parts of the Region."*
  - **The load-bearing consequence, which the row states and which is the reason to carry it:**
    *"Residents of the Townships of Wellesley and North Dumfries are billed for water and
    wastewater **by the Region of Waterloo**… operation and maintenance of the water distribution
    and wastewater collection systems for both Townships are the responsibility of the Region."*
    **So there is no municipal water bill to relieve in those two townships** — every arrears or
    affordability question is a Region question. That is what prevents us sending a family to the
    wrong counter.
- **Catchment, per municipality:** North Dumfries and Wellesley only. Kitchener bills its own water
  (see **W043**); Cambridge, Waterloo, Wilmot and Woolwich are not covered by this fact and must
  not be swept into it.
- **Dated facts:** the rates are a current-year table with no effective date printed. Phrase as
  *"the Region publishes a single water/wastewater rate for Wellesley and North Dumfries; as
  published it is $3.65/m³ plus $12.00 monthly for water"* and set a re-verification trigger at the
  Region's budget.

---

### W143 Vote at Home — City of Waterloo 2026 municipal election
- **VERDICT:** SHIP-WITH-CORRECTION — **and the correction is that a family cannot request it yet**
- **Six tests:**
  1. *Entity* — City of Waterloo Clerk's office / elections team. First-party, statutory.
  2. *URLs* — `waterloo.ca/council-and-committees/municipal-elections/election-accessibility-
     support/` **200 / 96,806 bytes**, read in full. The 2026 Election Accessibility Plan PDF is
     linked from it on the City's CDN host.
  3. *Catchment* — **City of Waterloo only.** ⚠ This is the one to say loudly: Kitchener, Cambridge
     and the four townships each run their own election and each publishes its own accessibility
     plan. A Kitchener elector cannot use this. The pool carries only the Waterloo door.
  4. *In-population* — met, verbatim: *"Vote at Home is an accessible voting option for eligible
     electors in Waterloo who cannot attend a voting location without unreasonable difficulty due
     to **illness, injury, or disability, or restricted mobility**. **Caregivers who live at the
     same address and provide care, assistance, or support to another person are also eligible.**"*
     Both sentences grepped exact. The second is unusual and directly on-point for this project.
  5. *Contact* — **519-747-8704** (3 occurrences) and **elections@waterloo.ca** (4 occurrences),
     verified.
  6. *Currency* — the page is the statutory 2026 Election Accessibility Plan content, required
     under s.12.1 of the Municipal Elections Act.
- **What moved — the row has the eligibility and none of the mechanics:**
  1. ⚠⚠ **THE REQUEST CHANNEL IS NOT OPEN YET.** Verbatim: *"Requests for Vote at Home appointments
     will be made available **once voter notification cards are mailed out at the end of
     September**. Check back here at that time for more information on how to request an
     appointment."* Today is 2026-08-22. A caregiver following our row today finds no way to book.
  2. ⚠⚠ **THE DEADLINE IS PUBLISHED AND THE ROW DOES NOT HAVE IT:** *"Appointments are limited and
     **must be requested by October 13, 2026**."*
  3. **The appointment dates are published:** *"Vote at Home appointments will be available on:
     **Thursday, October 8 · Friday, October 9 · Tuesday, October 13 · Wednesday, October 14 ·
     Thursday, October 15**."* Note the deadline (Oct 13) falls **inside** the appointment window —
     so the last two dates can only be booked earlier. That is a real trap.
  4. **Four other accessibility measures on the same page that the pool does not carry**, each a
     separate answer for a different family: **proxy voting** under the Municipal Elections Act for
     electors who cannot attend; **accessible voting equipment** — *"audio ballot markers · tactile
     controls · magnification tools · assistive devices designed to support voters with physical or
     visual disabilities"*; **ASL interpretation** — *"Interpretation services, including American
     Sign Language (ASL) interpretation, will be available at the **Waterloo Memorial Recreation
     Centre** voting location on voting day"*; and **support persons** — *"Voters may also choose
     to be accompanied by a support person while voting."*
  5. **A quiet but useful one:** *"Where voters attend an incorrect voting location within their
     ward, vote tabulators will be programmed to accept ballots for all polls in that ward, allowing
     electors to vote without requiring a transfer."*
- **Catchment, per municipality:** City of Waterloo electors only.
- **Dated facts:** ⚠ This row is time-boxed and will become a dead recommendation in November. It
  must read true in both windows: *"For the **2026 municipal election**, the City of Waterloo ran a
  Vote-at-Home on Request programme: appointments on 8, 9, 13, 14 and 15 October 2026, requests
  open once voter notification cards are mailed at the end of September and closing **13 October
  2026**. It is an election-cycle service and is dormant between elections — contact
  elections@waterloo.ca (519-747-8704) to confirm what runs in the next cycle."* Set an expiry
  trigger for November 2026.

---

### W148 Region of Waterloo Home Child Care (directly operated licensed agency)
- **VERDICT:** SHIP-WITH-CORRECTION (as routing; the disability hook is setting-level, not
  eligibility-level)
- **Six tests:**
  1. *Entity* — the Region of Waterloo itself, licensed by the Ministry of Education as a home
     child care agency. First-party.
  2. *URLs* — `…/child-care-and-early-learning/find-child-care/home-child-care/` **200 / 258,171
     bytes**, read in full.
  3. *Catchment* — Waterloo Region; caregivers are placed by area (*"what spaces are available in
     your area"*).
  4. *In-population* — ⚠ **weak, and the row should say so.** The page's only inclusive sentence is
     *"Our program is available to **all families, even if you need help to pay for it**."* The
     real disability hook is external: the Region's own December 2023 Access and Inclusion Plan
     (see **W063**) records at action 16 that *"In 2023, **two additional resource consultants
     began supporting children with special needs in licensed home child care**."* Cite that, or
     the row has no hook at all.
  5. *Contact* — **the page publishes none for this programme** beyond site-wide Region contacts.
     The row has none either. Ship the Region's Children's Services line via the
     Help Paying for Child Care route below.
  6. *Currency* — the rate table's newest column is *"Effective **April 1, 2025**"*, verified.
- **What moved:**
  1. ⚠ **"OneList" is not corroborated by this page.** The register row's route is *"OneList"*. I
     grepped the page's rendered text and its full raw HTML: **`onelist` returns zero hits**, and
     there is no external application link — the "Apply for home child care" control is an on-page
     anchor (`href="#apply"`). What the page actually says is: *"Once you apply, you will be
     contacted by email to review your child care needs when you are within **3 months** of your
     start date. **Home Child Care differs from centre care in the sense that we do not have the
     same waitlist process.** We will let you know what spaces are available in your area closer to
     the time that you require care."* A family told to join the OneList centre queue may be in the
     wrong line. Ship the page's own words and route to the Region.
  2. **The fee-subsidy signpost is missing from the row and is the fact that decides affordability:**
     *"If you are unable to afford child care, you may qualify to have **some or all of the cost
     covered by the Region**"* → the Region's *Help Paying for Child Care* page
     (`…/child-care-and-early-learning/help-paying-for-child-care/`).
  3. **The full rate table is verified**, including a third band the row omits. H1 (before/after
     school, under 5 hrs): preschool **$12.29**, school age **$26.00 → $28.00** effective 1 Apr
     2025. H2 (0–10 hrs): infant **$25.99 → $22.00**, toddler **$23.15 → $22.00**, preschool
     **$22.21 → $22.00**, school age **$45.00 → $47.00**. **H3 (10–18 hrs)**: infant $29.30,
     toddler $28.35, preschool $27.41, school age $56.00 — the row stops at H2.
  4. **The finder's reading of the CWELCC shape is correct and worth keeping:** under-six rates were
     pushed **down** to a flat $22/day while **school-age rates went up** — so a school-age child
     with a disability in before/after care is on the rising side. And *"Any fees for insufficient
     funds are considered non-base fees and are **not** eligible for a reduction under the Canada
     Wide Early Learning and Child Care Agreement."*
  5. **Context a family should have:** the page's caregiver-recruitment section states *"At this
     time, we have reached our agency's **full capacity**. Moving forward, applications received
     will be placed on a waiting list."* That is about recruiting caregivers, **not** about family
     intake — do not misread it as a closed programme, but it does bear on placement supply.
  - Confirmed as written: *"Over 350 caregivers contract with us to provide quality care to more
    than 1,000 children in Waterloo Region"*; *"children from birth to age 12"*.
- **Catchment, per municipality:** region-wide, placement-by-area. No township-level detail is
  published; a Wellesley or Wilmot family cannot tell from this page whether a caregiver exists
  near them.
- **Dated facts:** the rate columns are dated **Jan 1 2023 / Jan 1 2025 / April 1 2025**. Ship only
  the April 1 2025 column, labelled as such, so the figure carries its own vintage.

---

### W153 Golf Fore Life — Doon Valley Golf Course, City of Kitchener
- **VERDICT:** SHIP-WITH-CORRECTION — **the row says "registration is now open" and the 2026 season
  is nearly over**
- **Six tests:**
  1. *Entity* — City of Kitchener, Doon Valley Golf Course. First-party news post.
  2. *URLs* — `kitchener.ca/news/posts/golf-fore-life-program-supports-individuals-living-with-
     dementia/` **200 / 56,279 bytes**, dated on the page **"May 20, 2026"**. The referenced
     vanity path `Kitchener.ca/GolfForeLife` was not separately probed by the finder and I did not
     probe it either — flag it as unverified rather than typing it into a row.
  3. *Catchment* — Kitchener (Doon Valley). Not restricted in the post; registration runs through
     the City's ActiveNet, so non-residents may pay a non-resident rate — the post does not say.
  4. *In-population* — met, verbatim: *"Golf Fore Life offers individuals living with dementia the
     opportunity to enjoy the game of golf… **Each participant is paired with a trained volunteer
     caddie who provides one-to-one support throughout the round.**"* ⚠ **No age band is
     published**, and the finder is right to flag it against the project's ≤65 bound: dementia
     skews older, young-onset dementia is squarely in scope, and the post settles neither. Do not
     assert an age range.
  5. *Contact* — **519-783-8615** (volunteer caddies) verified; ActiveNet program codes **214706**
     and **214707** verified.
  6. *Currency* — the post is dated and describes a **returning** programme: *"A unique and
     supportive recreation program is **returning** to Doon Valley Golf Course this summer."*
- **What moved:**
  1. ⚠⚠ **The schedule is published and it ends about now.** Verbatim: *"Participants will play
     Doon Valley's **Classic 9-hole course** once a week over the course of a **9- or 10-week
     program**. Each participant is paired with a trained volunteer caddie… The program runs
     **Tuesdays and Thursdays from 9 to 11:30 a.m. starting June 23 and June 25**."* Nine to ten
     weeks from 23/25 June lands in **late August / early September 2026**. Today is 2026-08-22.
     **"Registration is now open" was true on 20 May and is almost certainly false today.** Shipping
     the row as extracted sends a family to register for a programme in its final week.
  2. **No cost is published** — the finder is right not to assert that Leisure Access applies. Keep
     it unasserted.
  3. **The volunteer side is a real, separate offer** for a caregiver who wants it: knowledge of
     golf, willingness to encourage, availability Tuesday and/or Thursday mornings, 519-783-8615.
  4. The pool's existing *"Accessible golf cart — Doon Valley Golf Course"* is a different thing;
     the finder is right that this is new. Both belong on the same facility.
- **Catchment, per municipality:** Kitchener facility; no residency restriction published.
- **Dated facts:** ⚠ Must read true in both windows: *"A seasonal summer programme at Doon Valley
  Golf Course, Kitchener. In 2026 it ran Tuesdays and Thursdays, 9–11:30 a.m., for 9–10 weeks from
  23 and 25 June, registered on ActiveNet (2026 codes 214706 and 214707). It returns each summer —
  check kitchener.ca in the spring for the next season's dates."* Never ship "registration is now
  open".

---

### W159 Southwestern Ontario Aboriginal Health Access Centre (SOAHAC) — Waterloo Wellington site, Cambridge
- **VERDICT:** SHIP-WITH-CORRECTION — **and the correction is a contradiction inside SOAHAC's own
  site that the finder found and I confirm**
- **Six tests:**
  1. *Entity* — Indigenous-governed Aboriginal Health Access Centre. First-party site with a
     location page, hours, a distinct local phone and a street address.
  2. *URLs* — `soahac.on.ca/locations/waterloo-wellington` **200 / 36,652 bytes** (read in full);
     `/services/fetal-alcohol-spectrum-disorder-services` **200 / 30,246 bytes**;
     `/services/jordans-principle` **200 / 33,733 bytes**. **All three loaded and read separately.**
  3. *Catchment* — verified verbatim: *"Our offices in Cambridge are located at 745 Coronation
     Blvd, Unit #102… In addition to Waterloo Wellington, we offer outreach services to the
     surrounding communities of **Six Nations of the Grand River** and **Mississaugas of the Credit
     First Nation**."* SOAHAC's location set is Chippewa of the Thames · London · Newbury · Owen
     Sound · **Waterloo Wellington** · Windsor.
  4. *In-population* — met. The location page's service list is verbatim: Child & Youth Outreach ·
     Diabetes Education · **Fetal Alcohol Spectrum Disorder Services** · Mental Health & Addiction
     Services · Primary Care · Tele-Mental Health for Children and Youth · Traditional Healing ·
     **Jordan's Principle** · Indigenous Midwifery & Women's Health Promotion. ⚠ Eligibility is by
     lineage and it is a real gate: *"You will be asked for **proof of lineage**… a status card,
     proof of Métis registration, or a letter from the community that you are affiliated with"*,
     with the partial escape *"Some groups and events are open to any community member and do not
     require you to be registered as a SOAHAC client."*
  5. *Contact* — verified verbatim, and note the page's own formatting: **745 Coronation Blvd, Unit
     #102, Cambridge, Ontario N1R 7R1 · Tel 226.476.3672 · Fax 519.623.2929 · Monday–Friday
     8:30 a.m.–4:30 p.m.** (The page prints the phone with dots; normalise to 226-476-3672.)
  6. *Currency* — live hours, a landmark direction (*"just past Cambridge Memorial Hospital on the
     other side of the road"*), and forward-looking service statements.
- **What moved:**
  1. ⚠⚠ **THE FASD CONTRADICTION IS REAL AND STILL LIVE.** The Waterloo Wellington location page
     lists *"Fetal Alcohol Spectrum Disorder Services"* under "Services provided at this location
     include". The FASD service page says the opposite, twice: *"**Plans are underway to expand
     FASD services to Windsor and Waterloo Wellington (Cambridge) sites**"*, and its own **Location
     Availability** block lists only **Chippewa of the Thames · London · Owen Sound**. Waterloo
     Wellington is **not** in it. **Write the row exactly as the finder prescribed** — FASD is a
     SOAHAC programme, expansion to Cambridge is announced but not confirmed live; call
     226-476-3672 before relying on it. Referrals: FASD@soahac.on.ca. Never write "FASD assessment
     is available in Cambridge."
  2. ✅ **Jordan's Principle IS available here — confirmed independently.** The Jordan's Principle
     page's **Location Availability** block lists **London · Waterloo Wellington · Owen Sound ·
     Windsor**. So the two services differ in exactly the way the finder said, and the row must
     treat them as two facts, not one service list.
  3. **The Jordan's Principle mechanics are exact and are the most material money instrument on
     this row:** *"This could include help filling out an application, assistance in obtaining
     documentation, referrals and support letters, and support navigating the Jordan's Principle
     system. **SOAHAC also has a contribution agreement with Indigenous Services Canada to be able
     to efficiently set up services or purchase products on behalf of your family once the
     application is approved by Indigenous Services Canada.**"* Contact
     **JordansPrinciple@soahac.on.ca**.
  4. **FASD eligibility is all-ages and diagnosis-optional:** *"First Nations, Inuit and Métis
     people of all ages, from infant to adult"*, *"**diagnosed or undiagnosed**"* — the second half
     is the part families do not expect.
  5. The finder's enumeration caution is confirmed: `soahac.on.ca/sitemap.xml` is empty (Webflow),
     and `soahac.on.ca/waterloo-wellington` (without `/locations/`) 404s. Type the full path.
- **Catchment, per municipality:** the clinic is in **Cambridge**; catchment is Waterloo Region +
  Wellington, plus outreach to Six Nations of the Grand River and Mississaugas of the Credit. A
  Kitchener, Waterloo or township family travels to Cambridge.
- **Dated facts:** the FASD expansion is announced with **no date**. Phrase it as *"announced, not
  confirmed live — confirm by phone"*, which stays true whether or not it launches.

---

### W164 Autism Dog Services (ADS)
- **VERDICT:** SHIP-WITH-CORRECTION — **ships only because the closure is the fact worth carrying**
- **Six tests:**
  1. *Entity* — Autism Dog Services, Brantford. First-party site, live.
  2. *URLs* — `autismdogservices.ca/` **200 / 189,557 bytes** and `/services/` **200 / 187,294
     bytes**. Both live, checked separately.
  3. *Catchment* — verified verbatim: *"Autism Dog Services provides service to **Kitchener-Waterloo,
     Cambridge**, Guelph, most parts of the GTA, Hamilton, London, Brantford, Niagara and
     surrounding areas. **Please note that we cannot provide service outside of our territory.**
     To find out if you live in our area of service please email: allison@autismdogservices.ca"*
  4. *In-population* — met: autism service dogs and Skilled Companion Plus Dogs for people with a
     special need who *"would benefit from the comfort, companionship, and deep pressure tasks"*.
  5. *Contact* — **102 North Park St, Brantford ON N3R 4K1 · (519) 722-2685 ·
     info@autismdogservices.ca**, plus **allison@autismdogservices.ca** for the territory question.
     All verified. Weekend closed.
  6. *Currency* — the site is live and the intake status is dated by its own wording (below).
- **What moved:**
  1. ⚠⚠ **BOTH streams are closed to new applicants, not one.** The register row quotes only the
     Skilled Companion Plus notice. The `/services/` page carries **two** closure statements:
     *"Autism Dog Services is **not currently open to accepting any requests for applications for
     Autism Service Dogs**. Please check back here for a future date to be posted for when we will
     be open to accepting new application requests."* **and** *"*PLEASE NOTE THAT WE ARE **NOT
     ACCEPTING NEW APPLICANTS AT THIS TIME**. PLEASE CHECK BACK HERE FOR UPDATES."* A row that
     closes one door and leaves the other open is worse than no row.
  2. **A barrier the row does not carry, and it excludes families:** *"Please note that **access to
     a vehicle and the ability to travel to Brantford, ON for workshops is required**."* For a
     Wellesley or Wilmot family with no car — the exact families the townships' transit gap already
     strands — that is disqualifying before the fee is.
  3. **Ownership, which changes what the $3,500 buys:** *"**ADS retains ownership of the dog for the
     first year** to support the client-dog team and ensure the dog's needs are fully met"*, and
     *"After the first year, you will be eligible to adopt the dog for no charge."*
  4. **Product naming:** the page's product is the **Skilled Companion Plus Dog**; the row says
     "Companion Plus Dog". Use the site's name, and note the $3,500 attaches to that product.
  5. ⭐ **The routing gift the row misses:** *"For a list of other accredited autism service dog
     providers please visit: https://assistancedogsinternational.org/"* — the operator's own
     referral for families it cannot serve. That is the useful thing to give a family while ADS is
     closed.
  6. Confirmed exactly as written: **$75 application fee**, **$3,500 on matching**, eight weeks of
     free trial pet insurance, approved applicants waitlisted *"on a first-come, first-served
     basis"*.
- **Catchment, per municipality:** *"Kitchener-Waterloo, Cambridge"* are named; **North Dumfries,
  Wellesley, Wilmot and Woolwich are not**, and the page tells you to email to find out. Do not
  write "serves Waterloo Region".
- **Dated facts:** ⚠ Phrasing that survives: *"Autism Dog Services' published territory includes
  Kitchener-Waterloo and Cambridge. **As of August 2026 it is not accepting new applications for
  either Autism Service Dogs or Skilled Companion Plus Dogs**, and says a reopening date will be
  posted on its services page. Fees when open: $75 to apply, $3,500 on matching."* Set a
  re-verification trigger; a closed intake is exactly the fact that goes stale in our favour.

---

### W170 Vulnerable Persons Registry — Waterloo Region
- **VERDICT:** SHIP-WITH-CORRECTION — **and the addition names who actually holds the data**
- **Six tests:**
  1. *Entity* — a shared multi-community portal, `vulnerablepersonsregistry.ca`, plus Waterloo
     Region Family Network as the local face. Two independent first-party surfaces.
  2. *URLs* — `vulnerablepersonsregistry.ca/` **200 / 11,273 bytes**, `/Home/WhoCanRegister`
     **200 / 5,629 bytes**, `/Home/Faqs` **200 / 15,826 bytes**, `/Home/Partners/2` (Waterloo
     Region) **200 / 11,623 bytes** — all four loaded separately. ⚠ **`wrfn.info/Community-Links.htm`
     returns HTTP 403 to a normal browser-UA fetch** — the byte-identical CDN block the Waterloo
     addendum documents (Cloudflare on `wrfn.info`). The finder cleared it with a browser and I did
     not re-spend on it; **this is a known-block, not an absence**, and the WRFN leg stands on the
     finder's browser read plus the registry's own partner page naming WRFN.
  3. *Catchment* — verified verbatim on the FAQ: *"The VPR is currently open to anyone, free of
     charge, living in the **Waterloo Region**, City of Guelph, Stratford, Brantford and South
     Simcoe communities."* The Partners menu enumerates exactly five communities.
  4. *In-population* — met, and it is the best disability definition in my batch, verbatim: *"A
     vulnerable person is defined as a person who due to medical, cognitive, mental health or
     physical condition may exhibit patterns of behavior that may pose a danger to that person.
     Examples of Vulnerable Persons may include persons with **autism, dementia, acquired brain
     injury, cerebral palsy** that may cause a person to exhibit atypical behaviours (e.g.
     **wandering**, physical instability, inability to communicate, aggression, irrational fear,
     oversensitivity to sensory stimulus)."*
  5. *Contact* — WRFN **519-886-9150 / info@wrfn.info / 500 Hallmark Drive, Waterloo N2K 3P5**
     (from the finder's browser read). **New, and better for a data question:
     `info@vulnerablepersonsregistry.ca`**, published on the Waterloo partner page.
  6. *Currency* — *"© 2026 - Vulnerability"* on every page I loaded; the registration flow is live.
- **What moved:**
  1. ⭐⭐ **The Waterloo partner page names the operational chain, and neither the row nor the
     finder block has it.** Verbatim: *"**KidsAbility Centre for Child Development hosts the online
     registration form**; a secure File Transfer Protocol (FTP) is used to transmit this
     information to **Waterloo Region Police Services** for the vulnerable person database.
     KidsAbility is a **Health Information Custodian** and legislated by the Personal Health
     Information Protection Act (2004) and PIPEDA. For further information please contact the
     Privacy Officer at KidsAbility (**519-886-8886**)."* This answers the question a caregiver
     actually hesitates on — *who will hold my child's photo and information* — and it names a
     privacy officer they can call. It also **sharpens the finder's structural point**: Waterloo's
     registry is not published by the police, but the police **are** the database holder and
     **KidsAbility** is the form host. And WRFN's role is stated as *"integral to community
     awareness and informing families"* — awareness, not custody.
  2. **The registry actively recruits agency partners:** *"Social service agencies across Waterloo
     Region are invited to support this vulnerable persons registry by informing their families,
     providing their logo… please contact us at info@vulnerablepersonsregistry.ca."*
  3. **A consent nuance the row states one way and the FAQ states the other way round** — both are
     on the site and both should ship: `/WhoCanRegister` gives the parent/guardian and POA-for-
     personal-care route and the age-16 consent transfer; the FAQ adds *"In addition to individuals
     registering themselves, the **parent/legal guardian, or other legal authority** of a
     vulnerable person may voluntarily register an individual who is **unable to do so or give
     consent**."*
  4. **Confirmed exactly as written**, and these are the operationally load-bearing ones: *"free of
     charge"*; *"**The registry must be updated every year**"* (twice); the 24/7 line — *"Victim
     Services is a 24/7 365 days a year service; the registry will be accessed when needed by
     designated police staff"*; the age-16 consent rule; the face-only photo requirement.
  5. **The finder's warning not to author it by analogy with the six carried police-run registries
     is correct and I endorse it.** Waterloo's is a portal partnership, and that difference is
     precisely why a family cannot find it.
- **Catchment, per municipality:** all seven — registration selects "Waterloo Region" as a single
  option, so there is no per-municipality variation.
- **Dated facts:** the annual-renewal rule is a rolling obligation, not a date. Phrase as *"a
  registration lapses if it is not updated every year"* — the site states the consequence twice
  (*"until they ask to be removed **or until there is a lapse in updated information**"*), and it
  is the way families silently lose the service.

---

### W175 Support Our Troops — National Child and Youth Disability Reimbursement Program
- **VERDICT:** SHIP-WITH-CORRECTION — **the URL has moved and the exclusion list rules out respite**
- **Six tests:**
  1. *Entity* — Support Our Troops, the CFMWS charitable arm. First-party.
  2. *URLs* — ⚠ **the row's typed URL now REDIRECTS.**
     `cfmws.ca/support-services/education/education-supports/national-child-and-youth-disability-
     reimbursement-program` resolves **200 / 52,571 bytes** but the effective URL is
     **`https://www.supportourtroops.ca/Get-Support/Special-Needs-Grant`**. The page title is still
     *"National Child and Youth Disability Reimbursement Program"*. Ship the supportourtroops.ca
     URL as canonical and keep the cfmws.ca one only as a working alias.
  3. *Catchment* — national, reached locally through SWOMFRC (whose catchment names Waterloo).
     Relevant here because **Reserve families in Cambridge and Kitchener qualify** — and the
     eligibility sentence says so explicitly.
  4. *In-population* — met, verbatim: *"Currently serving **Regular and Reserve Force** CAF members
     with dependent school-aged children with disabilities who require accommodations to access
     their education. Dependent school-aged children must be enrolled in an accredited elementary
     or secondary school or **following a homeschool program**. Additional populations will be
     considered on a case-by-case basis."*
  5. *Contact* — **education@cfmws.com** verified on the page. (Local: SWOMFRC 519-660-5366, from
     the finder — not re-verified here.)
  6. *Currency* — outstanding: three forward-dated windows running to March 2027 and a fiscal year
     *"starting 1 April 2026"*.
- **What moved:**
  1. ⚠⚠ **THE EXCLUSION LIST RULES OUT THE THING A CAREGIVER WILL ASK FOR FIRST**, verbatim:
     *"Exclusions: **Camps, respite care, tutoring services**, life sustaining medical services,
     medical travel expenses"*, plus *"Warranties, repair/replacement packages, cellular devices,
     delivery/shipping fees, accessories (such as cases, screen protectors and equipment covers),
     life sustaining medical equipment/prescriptions."* Neither the register row nor the finder
     block has any of this. **Respite is excluded. So is camp. So is tutoring.** This is the single
     most consequential completion on the row.
  2. ⚠ **The cap is per CHILD, not per applicant.** Row: *"up to $2,500 per applicant per fiscal
     year"*. Page: *"The program provides a one-time reimbursement **per category of support per
     child per fiscal year**"* — up to $1,500 assessments/therapies and up to $1,000 equipment,
     *"One reimbursement request for assessments/therapies **per child** per fiscal year"*. A family
     with two disabled children can claim for each; our row would have told them otherwise.
  3. **The windows carry times, and they are hard:** *"Application Window 1: 15 June 2026 at
     **06:00** – 3 July 2026 at **16:00** · Window 2: 15 October 2026 at 06:00 – 5 November 2026 at
     16:00 · Window 3: 15 February 2027 at 06:00 – 5 March 2027 at 16:00. All application window
     open and close times are listed in **Eastern Time (ET)**."* And the fund can close early:
     *"or until the maximum funding amount for the application window is reached, whichever comes
     first."*
  4. **A flexibility the row does not carry:** *"You may submit assessment/therapy receipts in one
     application window and **equipment receipts in a different application window**."*
  5. **The realistic action for a family today:** *"The request for reimbursement form will be
     available here in the next application window"* and *"join the program notification list to
     receive program updates directly to your inbox."* Route them to the notification list, not to
     a form.
  6. Confirmed as written: no pre-approval; paid invoices required; the Member Personnel Record
     Resume; *"Submitting the reimbursement request form does not guarantee funding"*; *"This
     program is entirely funded by charitable donations."*
- **Catchment, per municipality:** national eligibility; no Waterloo-specific gate. Reserve families
  in any of the seven municipalities qualify on the same terms.
- **Dated facts:** ⚠ Today is 2026-08-22, so **Window 1 has closed and Window 2 has not opened.**
  Phrasing true in both windows: *"Reimbursement is accepted in three windows each fiscal year. For
  FY2026-27 they are **15 June – 3 July 2026**, **15 October – 5 November 2026** and **15 February
  – 5 March 2027** (06:00–16:00 ET), or until that window's funding is exhausted. Receipts dated any
  time from 1 April 2026 can be submitted in any window."* That sentence is correct before, during
  and after each window.

---

### W181 Kiwanis Transit eligibility, as published by the Township of Wellesley
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — the *publisher* is the Township of Wellesley; the *service* is Kiwanis Transit, a
     specialized-transit operator. Two Township pages carry it identically.
  2. *URLs* — `wellesley.ca/council-and-administration/accessibility/` **200 / 76,802 bytes** and
     `wellesley.ca/home-property-and-roads/regional-services/` **200 / 86,640 bytes**. **Both
     loaded; the five-criterion test appears verbatim and identically on both.**
  3. *Catchment* — Wellesley Township residents, per the Township's own publication. The
     Wellesley/Wilmot/Woolwich → Kiwanis vs Kitchener/Waterloo/Cambridge/North Dumfries →
     MobilityPLUS split is the differentiator, and the finder is right that it is **geography, not
     eligibility**.
  4. *In-population* — met, verbatim and confirmed on both pages: *"Kiwanis Transit provides
     specialized transit services for residents who can answer yes to one of the following: **65
     years of age or older** (proof of age required) · **Canadian National Institute for the Blind
     registrant** (proof of registration required) · **Physically disabled** · **Developmentally
     disabled** · **Have a temporary disability that affects mobility**."*
  5. *Contact* — ⚠ **NEITHER Township page publishes a phone, address, website or application route
     for Kiwanis Transit.** The row's **519-669-4533** comes from Phase A, not from these pages.
     A correction must quote both sides, so: the source publishes the eligibility test **and
     nothing else**; the phone must be attributed to its own source and, ideally, phone-confirmed.
  6. *Currency* — pages live; no date published on either.
- **What moved:**
  1. ⭐ **The sentence that makes this row matter is on the same page and is not in the row:**
     *"**Grand River Transit does not currently have any bus routes in the Township of
     Wellesley.**"* That is the Township's own first-party statement that there is no conventional
     transit at all — which is what turns Kiwanis Transit from "an option" into "the only option",
     and which the ATP row (**W073**) needs in order not to promise a Wellesley family a bus
     discount.
  2. **Contact gap** (above). The Township names the service and gives no way to reach it — itself
     worth recording, because a family reading the Township's accessibility page hits a dead end.
  3. **Township office address, for completeness:** 4639 Lobsinger Line, St. Clements, ON N0B 2M0.
  4. **The finder's wrong-door warning is well made:** this is word-for-word the same five-criterion
     test Phase A recorded for MobilityPLUS in North Dumfries, so the two services look
     interchangeable to a family and are not. Ship the geography rule beside the eligibility test.
  5. **Phase A open question 3 stays open** and I could not close it: nothing on either Township
     page says whether the Region's Affordable Transit Program discount applies to Kiwanis fares.
     GRT's own fare table prices only *GRT* and *MobilityPLUS* products. **Unsettled.**
- **Catchment, per municipality:** Wellesley (this publication). Wilmot and Woolwich are also
  Kiwanis territory per the finder's geography rule, but **their** Townships' own publication of
  the eligibility test was not checked in this batch.
- **Dated facts:** none. The "no GRT routes in Wellesley" statement carries *"currently"* — keep the
  word, it is the source's own hedge.

---

### W186 Community Support Connections — Meals on Wheels
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Community Support Connections, a non-profit community support services agency.
     Registry leg verified on its own About page: **charitable registration number 12962-1298-
     RR0001**.
  2. *URLs* — `/meals-on-wheels/` **200 / 236,489 bytes**, `/fees/` **200 / 181,790 bytes**,
     `/about/` **200 / 260,036 bytes**, `/contact/` **200 / 210,058 bytes** — four pages loaded
     separately. The `www.` host 301s to the bare host, exactly as the finder recorded; **record
     the bare host**.
  3. *Catchment* — ⚠ **this is the row's whole point and it is verified twice, verbatim:**
     `/meals-on-wheels/` — *"Delivery options are available in **Cambridge, Kitchener, North
     Dumfries, and Waterloo**"*; `/contact/` — *"If you are outside our service area of Cambridge,
     Kitchener, North Dumfries, or Waterloo, there may be similar services to ours offered in your
     region."* **Woolwich, Wellesley and Wilmot are NOT served.**
  4. *In-population* — met, verbatim from `/about/` and nowhere else on the site: *"Our
     client-centred approach ensures we offer personalized care that helps **older adults and
     persons with different abilities** live a healthy life in the comfort of their homes."* The
     finder's point stands and is important: a sweep reading only the service page scores this
     zero-for-disability.
  5. *Contact* — **519-772-8787**, fax **(519) 648-3737**, **info@cscmow.org**, **61 Woolwich St.
     N., P.O. Box 29, Breslau, ON N0B 1M0**, Mon–Fri 8:30 a.m.–4:00 p.m. — all verified on
     `/contact/`. ⚑ **The office is in Breslau, inside WOOLWICH, a township the agency does not
     serve.** Address-based catchment inference gets this exactly backwards, which is why the
     Waterloo addendum flags this body.
  6. *Currency* — the finder's `wp-json` `modified` dates (meals 2026-08-10, fees 2026-05-14,
     class-cancellations 2026-08-19) are consistent with a live, actively edited site.
- **What moved:**
  1. ⭐ **The out-of-area answer is published and the row does not carry it.** `/contact/` completes
     the sentence: *"…there may be similar services to ours offered in your region. **Visit the
     Ontario Community Support Association service finder** for more information."* For a Woolwich,
     Wellesley or Wilmot family — the three this agency excludes — that is the actual next step, and
     it is on the agency's own page. (Community Care Concepts is the local answer for those three;
     the OCSA finder is the general one.)
  2. **The broken fee signpost is confirmed exactly as the finder described it**: the meals page
     says *"Please see the fees page for pricing information"* and `/fees/` publishes **no meal
     prices at all**. What `/fees/` does publish, verified verbatim, is the thing that matters:
     *"Effective July 1st 2019, we have **seven different fee levels based on client income**.
     **Income verification is not a requirement** to receive Community Support Connections'
     services; however, if you choose to not share your income information, you will be charged the
     standard fee… Once your income has been verified, your approval **covers all programs for at
     least one year**."* Ship the income-band mechanism and say plainly that the price is not
     published — do not send a family to a page that does not answer the question they were sent
     there with.
  3. **Registry leg added** (charitable number, above).
  4. **Ages: nothing is published.** The finder is right — do not author an age range out of the
     seniors framing. The About page's wording is ability-based.
  - Confirmed as written: intake by phone (*"simply call our office to arrange a convenient intake
    appointment"*, 519-772-8787), the Caredove "REGISTER NOW" path, frozen re-orders via
    mealsclient@cscmow.org, monthly billing / finance ext. 207.
- **Catchment, per municipality:** **Cambridge · Kitchener · Waterloo · North Dumfries** — yes.
  **Woolwich · Wellesley · Wilmot** — no, and the row must say so in those words, because the
  Breslau office address invites the opposite inference.
- **Dated facts:** the *"Effective July 1st 2019"* fee-level date is a policy start, not an expiry.
  Ship it as written; it is the source's own vintage marker.

---

### W193 Cambridge property tax deferral for disabled persons
- **VERDICT:** SHIP-WITH-CORRECTION · **PHONE**
- **Six tests:**
  1. *Entity* — City of Cambridge Tax Office, administering the Region of Waterloo policy
     (By-law 98-048). See **W038** for the regional half; this is the Cambridge door.
  2. *URLs* — `cambridge.ca/resident-services/taxes/` **200 / 114,002 bytes**, content inside a
     collapsed accordion (the finder's raw-HTML grep method was necessary and correct). I grepped
     every `href` on the page for a deferral application or PDF and, like the finder, **found
     none** — physical pickup is the only published route.
  3. *Catchment* — Cambridge. The underlying policy is region-wide; see W038's catchment note on
     the five municipalities whose doors the pool does not have.
  4. *In-population* — met, verbatim: *"Seniors who receive the Old Age Security benefit and
     supplement, and **disabled persons who receive Ontario disability support payments** can also
     apply for a tax deferral."* No age condition on the disability stream.
  5. *Contact* — Tax Office, **50 Dickson Street, Cambridge ON N1R 5W8**; *"For questions call
     (519) 623-1340"*. Verified.
  6. *Currency* — present-tense description on the live parent Taxes page linked from primary nav.
- **What moved:**
  1. ⚠⚠ **The reassessment gate — see the cross-cutting note at the head of this file.** Cambridge's
     page says *"**Annual tax increases determine the amount of the deferral.**"* The governing
     policy limits that to a **reassessment year**, and Ontario has not reassessed since the
     January 1 2016 valuation date. Cambridge does not say this any more than Kitchener does.
  2. ⚠ **A timing rule Cambridge publishes and Kitchener does not**, verbatim: *"Seniors and
     disabled persons must apply **annually** for this tax deferral. **We only accept applications
     once the City issues the final tax bills.**"* So the Cambridge window opens on final billing,
     while the Region's policy sets a November 1 deadline — a family needs both halves. The
     register row has neither.
  3. **The repayment terms are absent here too.** Cambridge's page never says the deferral becomes
     a debt on sale or transfer, or that it becomes immediately payable if the person stops
     receiving ODSP. Both are in the Region's policy (quoted in full under **W038**) and both must
     ship with this row.
  4. **The accessibility problem the finder flagged is real and confirmed:** *"Pick up an
     application from the Tax Office located at: 50 Dickson Street"* is the **only** published
     route, with no PDF, no online form and no mail option on the page. For a disabled applicant
     that is itself a barrier worth surfacing, alongside the suggestion to phone (519) 623-1340 and
     ask whether the form can be mailed or emailed.
  5. Confirmed as written: *"You must pay a portion of the tax increase, with a **minimum deferral
     of $50**"*, and that this defers part of the **increase**, not the bill.
  - **Cross-row correction:** the finder logged *"LOW/unsettled on the relationship to any Region of
    Waterloo program."* **That is now settled.** Cambridge's deferral **is** the Region's By-law
    98-048 programme administered by the Area Municipality, as W038's policy PDF states: *"the
    administration of this policy is the responsibility of the Treasurers of the Area
    Municipalities."* Cambridge's $50 minimum is the policy's §4(c) *"where the impact exceeds
    $50.00"*, and the "portion you must pay" is the policy's §4(b) first 3.0%. **W038 and W193 are
    one programme with two doors and must be authored as such.**
- **Catchment, per municipality:** Cambridge homeowners apply in Cambridge. See W038 for the
  five municipalities with no door in the pool.
- **Dated facts:** annual and recurring. Phrase as *"apply each year after the City issues final
  tax bills, and by the Region's November 1 deadline"*.
- **PHONE ledger:** (519) 623-1340 — ask (a) whether the form can be mailed or emailed rather than
  collected in person, (b) whether deferrals are currently being granted given no reassessment
  since 2016.

---

### W198 Community Justice Initiatives of Waterloo Region (CJI)
- **VERDICT:** REJECT as a Layer 1 row — retain as routing knowledge (**agreeing with the finder's
  own verdict**)
- **Six tests:**
  1. *Entity* — real and substantial: `cjiwr.com` **200 / 319,582 bytes**, live, region-wide, the
     organisation behind the 1974 Elmira Case.
  2. *URLs* — live parent; the finder enumerated 37 pages via `wp-json` with most `modified`
     2026-08-18, three days before its sweep — an actively maintained site.
  3. *Catchment* — Waterloo Region and Wellington County (fee rule), region-wide.
  4. *In-population* — **FAILS, and the finder proved it properly rather than assuming it.** It
     read the eligibility prose of every substantial programme and found no disability gate. My own
     grep of the live home page returns **zero** occurrences of `disabilit`. The finder's catch on
     the near-miss is exactly right and worth preserving so nobody re-does this: Stride's *"Stride
     encourages people of all gender identities, abilities…"* is a **volunteer-recruitment**
     sentence, not participant eligibility — the kind of string a keyword sweep misreads.
  5. *Contact* — not needed for the disposition.
  6. *Currency* — strong (site modified three days before the finder's read; live today).
- **What moved:** nothing factual. **The register row is a fragment** — it carries `confidence`,
  `already_carried` and `rationale` and no catchment, URL, hook, cost or route, so it cannot ship
  as extracted in any case. The finder's block is complete and its conclusion is correct under the
  project's disability-relevance inclusion rule.
- **Catchment, per municipality:** region-wide; free *"for residents of Waterloo Region and
  Wellington County"*, fee-for-service otherwise.
- **Dated facts:** the Sexual Harm Dialogue page publishes a live intake status — *"Current Program
  Status: We are actively accepting new inquiries for facilitated dialogues"* with a waitlist. That
  is a dated-status string and must not be shipped as a standing fact.
- **If REJECT:** out of scope, not refuted. Every element is real. It fails test 4 on its own
  sources' prose across a complete programme enumeration. **Keep the routing sentence** — free,
  self-referral, region-wide, the only restorative-justice route in the area, so a family whose
  disabled adult child has been charged or harmed has somewhere to call — and record that the
  37-page enumeration has been done, so no future sweep repeats it.

---

## Batch summary

| Verdict | Count |
|---|---|
| SHIP | 0 |
| SHIP-WITH-CORRECTION | 31 |
| SHIP-THIN | 3 |
| EDIT | 0 |
| REJECT | 5 |
| ABSENCE | 0 |
| PHONE (as a secondary tag) | 4 |
| **Total rows** | **39** |

- **SHIP-THIN:** W043, W108, W138.
- **REJECT:** W008 (no disability hook, single witness), W063 (a plan PDF, not a candidate),
  W098 (hook only at the collaborative level; ship CCWR instead), W123 (soft-404 on both
  first-party URLs, no local contact, claimed second index witness is one 211 record id twice),
  W198 (complete programme enumeration shows no disability gate — the finder's own verdict).
- **PHONE tags:** W018 (adapted swim schedule), W038 and W193 (reassessment gate + Cambridge form
  access), W108 (2023-dated page).
- **Moved: 39 of 39 = 100%. Zero rows were right as written.** Of the movement, **34 (87%) was
  CORRECTION/COMPLETION** and **5 (13%) was REJECTION**.

**A split the calibration run should record, because it changes what verification costs.** The
movement has two distinct causes and they need different fixes:

1. **Register-extraction defects — ~13 of 39 (33%).** The row in `batch_3.csv` is truncated,
   merged or artifact-named, and could not ship whatever the finder did. Worst cases: **W103**, whose
   `route`/`contact`/`already_carried` fields carry **Community Housing Access Centre** content
   (a Sunbeam housing worker's direct line) attached to a Woolwich health centre; **W048**, whose
   `disability_hook` ends mid-sentence; **W003** and **W138**, whose `name` fields are *"Ended
   Program"* and *"North Dumfries + Wellesley"*; **W043**, **W053** and **W198**, which lost their
   entire substance. These are fixed by re-reading the finder file, not by re-verifying — and the
   calibration brief's instruction to open the finder block before rejecting a thin row is what
   saved them. **Cheap to fix, but invisible unless someone opens the source file.**
2. **Substantive corrections to first-party fact — ~24 of 39 (62%).** Facts wrong, missing, or
   attributed to a page that does not say them. These required loading the page and are the real
   cost of verification. Nine of them would have shipped a family a wrong instruction: W013, W018,
   W038, W073, W078, W083, W143, W153, W164, W175, W193.

Two directions of movement worth naming, because the brief says verification moves both ways: I
**refuted two finder findings in the finder's favour** — `msswr.org` is live (W098, recorded as a
DNS failure) and `cpssf.ca` is live (W133, recorded as unreachable, and the finder's open item is
now closed) — and I **refuted one finder "LOADED-OK"** as a soft 404 (W123).

### Corroboration that collapsed to one backend

**One row: W123.** The Cystic Fibrosis Canada KW & District Chapter surfaces as two
`211ontario.ca` URLs with two different slugs and **the same 8-digit record id, `73448634`** — one
record published twice, not two witnesses. (211 was not used for discovery here, per the owner
decision; it appeared incidentally while I was trying to corroborate a dead first-party URL, and
it is recorded because the register's implicit "found in two places" reading is what the brief
warns about.)

Two near-misses that are **not** this failure, recorded so they are not miscounted: **W113, W118
and W123** all lean on `wwhealthline` records, whose ids are 5–6 digits (220377, 214967, 214590,
100957) — the healthline family, a genuinely different backend from the 211 skins, and each was
paired with the organisation's own site. And **W103**'s WCHC nav-versus-footer disagreement is a
single body contradicting itself on one site, not a corroboration collapse.

### Could not settle

1. **Whether the Region of Waterloo / Cambridge / Kitchener tax deferrals currently yield anything**
   given no Ontario reassessment since 2016 values. Two phone items logged (W038, W193). This is
   the batch's largest open question and it governs two rows.
2. **Whether the Affordable Transit Program discount applies to Kiwanis Transit fares** (W073,
   W181). Phase A open question 3 remains open; GRT's fare table prices only GRT and MobilityPLUS
   products, and neither Wellesley page addresses it.
3. **The Adapted Leisure Swim schedule** (W018) — described on Cambridge's accessibility page,
   absent from the Summer 2026 aquatics schedule it points at. Cannot tell from the site whether
   it is a fall/winter slot or discontinued.
4. **Whether SPOT is free** (W058). Neither the SNRC page nor the brochure states a fee either way;
   the finder hit the same wall.
5. **Whether the Region's Access and Inclusion Plan Phase 2 was ever published** (W063). Phase 1 is
   December 2023 and promises Phase 2; I found none. Affects how much weight W058 and W148 can put
   on it.
6. **The Region's list of Supportive Housing providers/buildings, and whether an OW/ODSP
   personal-needs allowance is paid in those settings** (W053). Not published; needs a call to
   Housing Services.
7. **Kitchener's 519-904-5793 inclusion line** (W033) — published on no Kitchener page I loaded.
   Not asserted dead; simply uncorroborated.
8. **Whether the June 2026 ATP by-law amendment passed** (W073). Immaterial to the family, because
   the staff report states GRT will not change prices either way, and the live fare table confirms
   the prices.

### Flagged to the orchestrator, outside this batch

- ⚠ **Grand River Hospital and St. Mary's now publish as Waterloo Regional Health Network (WRHN)**;
  `grhosp.on.ca` titles itself *"Waterloo Regional Health Network @ Midtown (formally Waterloo
  Regional Health Network)"*. **Any Waterloo row naming "Grand River Hospital" or "St. Mary's
  General Hospital" needs re-checking against that rename**, including W093's onsite
  *"Respirology – SMGH"*.
- **W103's register row must be split** before anything is authored from it — it merges WCHC with
  Community Housing Access Centre content.
- **W038 and W193 are one programme with two doors** and should be authored together; five of the
  seven municipalities' doors are missing from the pool entirely.
- **Replacement candidates surfaced while verifying, not in this batch:** WRHN @ Midtown Paediatric
  CF Clinic (835 King St W, Kitchener, 519-749-4300 ext. 3649) for W123; the Counselling
  Collaborative of Waterloo Region (intake 519-884-0000) for W098; Porchlight Counselling &
  Addiction Services' North Dumfries outreach worker for W008; KidsAbility's ASD Diagnostic Hub and
  Augmentative Communication Services (intake via SmartStart Hub) from W068; GRT's **Transit support
  person program**, **taxi coupons** and **specialized transit services for township residents**
  from W073; and the Region's own disability-keyed supportive-housing routing table from W053
  (Independent Living Centre of Waterloo Region · Traverse Independence · DeafBlind Ontario · **DSO
  Central West** · Here 24/7 · Sunnyside).
