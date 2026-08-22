# Durham — batch 3 verdicts (44 rows)

Verifier pass, 2026-08-22. Method: bulk curl of all 82 typed URLs in the batch (browser header
set, HTTP/1.1 retry for the brotli-empty hosts), local text/PDF extraction, then targeted
second-witness work. Durham addenda applied: region-wide claims are tested against **Brock,
Scugog, Uxbridge**, not Oshawa; north-west Durham runs on York-region health infrastructure so a
Lakeridge-scoped absence is weak for Uxbridge; MSIFN flows by member-community and the live
domain is `scugogfirstnation.com`; Grandview Kids is the LEAD AGENCY for preschool speech.

---

### D002 Whitby Inclusion Services
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Town of Whitby, a municipal corporation; the service page sits inside the live
     `whitby.ca` Register-for-a-Recreation-Program section, and the application form is served
     from the Town's own separate forms host `webforms.whitby.ca`. Two first-party governmental
     surfaces. PASS.
  2. *URLs* — parent `whitby.ca/.../inclusion-services/` **200, 108,586 bytes**, full prose read.
     Child (the form) `https://webforms.whitby.ca/Recreation-Services/Inclusion-Services-Form`
     was **not typed by the finder at all**; it is linked from the page body. Fetched
     separately — see What moved. PASS on the parent.
  3. *Catchment* — "eligible only for Whitby residents". **Whitby only**, single-tier lower.
     Confirmed verbatim. PASS.
  4. *Population* — in scope, and stronger than the row says: personal-care duties (feeding,
     toileting and diaper changing, transfers and mobility), sensory rooms, visual schedules,
     and an explicit developmental-age placement rule. PASS.
  5. *Contact* — **the row is wrong here.** See What moved. PASS after correction.
  6. *Currency* — page references the current summer camp season, current section menu, footer
     address 575 Rossland Road East, 905-430-4300. PASS.
- **What moved:**
  - **The row's ⚠ "no direct phone or email published on this page" is FALSE.** The page publishes
    **`inclusionservices@whitby.ca`** three separate times, in the body. That is the coordinator
    route the whole programme turns on, and the row currently tells a family it does not exist.
    This is the single most consequential change in the row.
  - **The application form URL was never captured:**
    `https://webforms.whitby.ca/Recreation-Services/Inclusion-Services-Form`. The row describes
    "complete the Inclusion Services Participant Information Form" with no link.
  - **A hard rationing cap the row omits:** *"You can request up to **two weeks** of inclusion
    support for your child… If support is not available during the week you have requested, you
    will be placed on a **waiting list**."* A family planning eight weeks of summer coverage is
    being materially misled by the row as written.
  - **An exclusion list the row omits:** *"We do **not** provide support for Community Connection
    camps, Station Gallery camps, Playground Program and third-party camps."*
  - **An outside-support-worker route the row omits**, and it is free: the family may send their
    own worker, subject to an Outside Support Worker Release Form plus criminal reference **and
    vulnerable sector** checks filed before the program starts, and *"the worker is admitted to
    the program free of charge."*
  - **A refusal/withdrawal clause the row omits:** the Town "reserves the right to refuse a
    participant's registration or require a participant to withdraw" where needs cannot be safely
    met, and removes a participant after a second injury incident.
  - **A medication limit that matters clinically:** *"Staff will not administer needles or
    medication"* — staff hand the child their medication at the designated time only. Two EpiPens
    required on day one of camp.
  - Confirmed as written: free membership, valid two years, Whitby residents only, private 1:1 and
    semi-private (1 instructor : 3 participants) swim lessons "at a discounted rate", discount
    amount genuinely unpublished, and the "start early, membership must be in place by
    registration day" warning.
  - The finder's secondary claim "recreation subsidy line 905-655-2010" is **not on this page**;
    the only number the page carries is the Town general line 905-430-4300. Do not publish
    905-655-2010 off this row's evidence.
- **Catchment, per municipality:** Whitby only (single-tier lower). Not available to residents of
  Ajax, Brock, Clarington, Oshawa, Pickering, Scugog or Uxbridge.
- **Dated facts:** membership validity is a rolling two years from approval, not a fixed date —
  no date-window phrasing needed. Camp support is seasonal: phrase as "for a given camp season,
  contact the coordinator before you register", not "apply by <date>".

### D174 Whitby Inclusion Services *(substantially richer than the Phase A summary)*
- **VERDICT:** REJECT — duplicate of D002
- **Six tests:** not run separately; not needed.
- **What moved:** D174 is **byte-for-byte identical to D002 in every field** — same modality, same
  catchment, same quoted prose, same URL, same contact, same rationale, same provenance string.
  The only difference is that the extractor pulled the heading's trailing annotation ("⭐
  substantially richer than the Phase A summary") into the `name` field, producing a second row.
  This is the extractor duplicate failure the verifier brief warns about; the other id is **D002**.
  Ship D002 with the corrections above; drop D174.
- **Catchment, per municipality:** n/a.
- **Dated facts:** n/a.
- **If REJECT:** `diff` of the two row records is empty except `name`. Not a refutation of the
  service — the service is real and ships as D002.

### D030 UxCamps Camp Inclusion
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Township of Uxbridge Recreation Department (municipal). Camp guide PDF served
     from `uxbridge.ca`, registration on the Township's own ActiveNet tenant
     `ca.apm.activecommunities.com/Townshipofuxbridge/` (**200, 13,059 bytes**, live tenant).
     Two first-party surfaces, one a booking system provisioned to the municipality. PASS.
  2. *URLs* — parent `uxbridge.ca/explore-and-play/recreation/camps` **200, 22,867 bytes**; the
     accessible camp guide `uxbridge.ca/public/download/files/333798` **200, application/pdf,
     299,341 bytes**, text extracted with pypdf, "Camp Inclusion" located under *UxCamps Specific
     Rules*. ActiveNet tenant **200**. All three checked individually. PASS.
  3. *Catchment* — Township of Uxbridge; the guide does **not** impose a residency bar, so the
     row's "residency not stated as a bar" is right. This is one of the batch's genuine northern-
     township rows and it is evidenced from Uxbridge's own document, not inferred from Oshawa.
     PASS.
  4. *Population* — 1:1 support for a child who needs it to take part. **But see the exclusion in
     What moved — this row does NOT serve the severe end of the population.** PASS with a
     material limit.
  5. *Contact* — `camps@uxbridge.ca` confirmed on the camps page; **905-852-7831** confirmed in
     both the guide and the camps page (it is the Recreation/registration line and also given as
     the Uxpool enquiry line). PASS.
  6. *Currency* — guide is the 2026 season: "Registration opens Tuesday, March 3 at 12:00 p.m.",
     minimum-age test "by December 31, 2026", 2026 refund and late-fee schedule. PASS.
- **What moved:**
  - **A withdrawal clause the row omits, and it is the harshest sentence in the guide:** *"If a
    camper requires 1:1 support that hasn't been arranged in advance, continued registration will
    depend on staff availability, and the **Recreation Department may withdraw the camper's
    registration** if adequate support cannot be provided."* The row records only the "notify
    before registration" advice; the consequence of not doing so is removal.
  - **A provider-scope exclusion the row omits:** *"Note: 1:1 support is only available for
    **UxCamps**. **Museum and Library camps cannot provide this support**."* The row's rationale
    gestures at "Museum camps and Library camps are separate providers" but does not carry the
    published consequence, which is the fact a parent needs before choosing a camp.
  - **The registration channels differ by provider** and the row gives only ActiveNet: UxCamps and
    Museum camps register online via ActiveNet, **by phone (905) 852-7831, or in person at the
    Uxbridge Arena**; **Library camps register only by emailing `corrinne.morrison@uxlib.com`**
    from noon on the opening day.
  - **A cost fact the row misses:** cancellation carries a **$25 administration fee per child per
    camp** more than 7 days out, **$50 in person** on the later route, and **no refund inside 7
    days** of the camp start. The row says only "no dollar figure published for inclusion
    support", which is true of the support and false of the programme.
  - Confirmed as written: the two-week 1:1 cap, the pre-registration interview requirement, the
    explicit "cannot accommodate complex needs (e.g., medical, behavioural, or physical)"
    exclusion, ages 5–15 with the calendar-year age test, and no surcharge attached to 1:1 support.
- **Catchment, per municipality:** Township of Uxbridge (northern Durham). Open to non-residents on
  the guide's own terms. Not a region-wide row and must not be written as one.
- **Dated facts:**
  - *"Registration opens Tuesday, March 3 at 12:00 p.m."* — that is **3 March 2026 and has already
    passed** (today is 2026-08-22), and the 2026 camp season itself has now run. Phrase as: **"the
    2026 season's registration opened 3 March 2026 and that season is over; Uxbridge publishes a
    new camp guide each winter and registration has opened at noon on the first Tuesday of March."**
    Never as "registration opens March 3".
  - *"minimum age requirement within the current calendar year (December 31, 2026)"* — phrase as
    "age is measured by 31 December of the camp year", which stays true after 2026.
  - The **$25 / $50 / 7-day** refund rules are 2026-season terms; phrase as "for the 2026 season".

### D033 Scugog Inclusion Services
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Township of Scugog, municipal corporation; page on the Township's own domain
     inside the live Parks/Recreation section menu. Corroborated by the Township's contact
     directory block (address, phone, fax) on the same surface. PASS.
  2. *URLs* — `scugog.ca/parks-recreation-culture/recreation/accessible-recreation/` **200,
     18,858 bytes**, full prose read. Single typed URL, and it is the parent. PASS.
  3. *Catchment* — Township of Scugog. Northern-township evidence, from Scugog's own page. PASS.
  4. *Population* — the eligibility test is published and broad: extra support used at school,
     extra help needed at home for basic care, or "a physical, medical, behavioral and/or
     developmental disability that could affect your safety or ability to participate". Squarely
     in scope, and it is one of the few Durham municipal rows that names **developmental**
     disability rather than physical only. PASS.
  5. *Contact* — `recreation@scugog.ca` confirmed as the inclusion route; **905-985-8698**
     confirmed on-page as the Recreation line, 1655 Reach Street, Port Perry L9L 1P2, fax
     905-985-2697. PASS.
  6. *Currency* — live page inside the current section menu, current Instagram handle @RecScugog,
     current partner set. The row's `currency_evidence` field was **empty**; it is now evidenced.
     PASS.
- **What moved:**
  - **A removal clause the row omits:** *"The Township of Scugog has the right to remove
    participants from a program if they cannot follow the code of conduct. The Township of Scugog
    Refund Policy will apply."*
  - **The row captured one of five programmes on this page.** The same Accessible Recreation page
    is Scugog's recreation-affordability hub and carries four more routes the row does not
    mention, all of which a Scugog family needs and none of which are in the register:
    - **Their Opportunity** — Durham grassroots charity, household income **$45,000 or less**,
      funds enrolment in organized sport/recreation, with a mandatory "pay-it-forward" Giveback
      within 3 months. **1-844-943-4767**, `program@theiropportunity.com`. Apply to the charity
      first, then call Recreation to register.
    - **Canadian Tire Jumpstart** — Township is a named partner; ages 4–18; `jumpstart.canadiantire.ca`;
      **1-844-YES-PLAY**.
    - **Durham Regional Social Services Recreation Cards** — OW participants get fee assistance via
      their caseworker; **Region of Durham Social Services 905-428-7400**.
    - **Child Care Fee Subsidy** — Regional programme, `durham.ca/subsidy`, explicitly extends to
      "approved recreation program".
    - **Grade 5 Action Pass** — free drop-in swim/skate/youth shinny region-wide from each
      September; obtained at the Scugog Community Recreation Centre with proof of address and
      grade; `durham.ca/physicalactivity`.
    **This last block is load-bearing for the batch as a whole**: it is *northern-township
    first-party evidence* that the Regional recreation-card and Grade 5 Action Pass routes really
    do reach Scugog, which is exactly what D028 and D236 need and do not carry.
  - Confirmed as written, verbatim: the **November 1 (March Break)** and **February 1 (Summer)**
    request deadlines, the three-part "you may need extra support if" test, "eligible children"
    with no numeric band, no fee published, and the `recreation@scugog.ca` route.
- **Catchment, per municipality:** Township of Scugog only for Inclusion Services. Their
  Opportunity is Durham-wide (charity), Jumpstart national, Recreation Cards and Child Care Fee
  Subsidy Region-wide, Grade 5 Action Pass Region-wide.
- **Dated facts:** the two deadlines are **recurring annual** dates, not one-off. Phrase as
  "requests are due by **1 November** for March Break and by **1 February** for summer, every
  year" — a bare "by November 1" reads as expired to a family in, say, December.

### D036 Uxbridge Public Library — Home Library Service
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Uxbridge Public Library, a municipal library board (separate corporate body from
     the Township, as the row correctly notes). Second witness is governmental and independent of
     the library's own site: the **Township of Uxbridge's own 2026 camp guide** routes Library
     camp registration to `corrinne.morrison@uxlib.com`, i.e. the municipality publishes the
     `uxlib.com` domain as the library's. Not a guessed domain. PASS.
  2. *URLs* — parent `uxlib.com/services/` **200, 20,845 bytes**; child
     `uxlib.com/services/home-library-service/` **200, 19,887 bytes** with the service prose
     present. Each checked on its own. PASS.
  3. *Catchment* — "resident members of the Township of Uxbridge", both branches (Uxbridge and
     Zephyr). Northern-township evidence. PASS.
  4. *Population* — "generally unable to visit the library for an extended period of time, due to
     **disability**, illness, or surgery". In scope; no age bar. PASS.
  5. *Contact* — named staff route `jennifer.thorson@uxlib.com` confirmed in the page body.
     Branch details confirmed: **9 Toronto St S, Uxbridge — (905) 852-9747**; **13000 Durham Rd
     39, Zephyr — (905) 473-2375**. PASS.
  6. *Currency* — current sitemap position, current hours table, named current staff member. PASS.
- **What moved:**
  - **Two branch mailboxes the row omits**, and they are the fallback when a single named person's
    address bounces: **`uxbridgelibrary@uxlib.com`** and **`zephyrlibrary@uxlib.com`**.
  - The row's hours are **confirmed exactly**, including the easily-mangled one: Zephyr Saturday
    10 am – 3 pm, **1st and 3rd only**. Uxbridge Mon/Wed/Fri 10–5, Tue/Thu 10–8, Sat 10–5, Sun
    10–4. No change.
  - Membership is a real precondition — the service is for "resident **members**" — so the row
    should carry "you need a library card first" as a step, not a parenthetical.
  - Nothing else moved: the service prose is a single sentence and the row quotes it in full and
    correctly.
- **Catchment, per municipality:** Township of Uxbridge only (Uxbridge and Zephyr branches).
- **Dated facts:** none. No effective dates on this row.

### D009 Ajax Snow Removal Program for Qualified Residents
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Town of Ajax, Operations and Environmental Services. Two first-party surfaces:
     the application PDF on `ajax.ca` and the Town's Accessibility & Mobility Services page, which
     links it. Municipal corporation, governmental. PASS.
  2. *URLs* — all four checked individually: application PDF **200, application/pdf, 310,905
     bytes**, 4 pages, pypdf-extracted; `ajax.ca/life-in-ajax/getting-around/accessibility-mobility-services/`
     **200, 175,766 bytes**; `ajax.ca/life-in-ajax/town-services/winter-roads-maintenance/`
     **200, 167,090**; `ajax.ca/az-services/snow-clearing/` **200, 125,155**. PASS.
  3. *Catchment* — Ajax only. Ajax **homeowners** — and the exclusion is published: *"this program
     is not to be used as a service to rental tenants."* PASS.
  4. *Population* — **physical disability only**, "as indicated by a doctor's note". No cognitive
     or developmental route is published. In scope for the physical-disability half of the
     population; a family whose care receiver has a developmental disability and no physical
     limitation is **not** served by the disability arm and must use the 65+ arm or pay. PASS with
     that limit stated.
  5. *Contact* — 905-683-2951 confirmed on both the PDF and the web page; storm line 905-619-2529
     ext. 4124 and `ajax.ca/WinterResponse` confirmed in the PDF; `Operations@ajax.ca` confirmed.
     PASS, but see the hours contradiction below.
  6. *Currency* — the accessibility page **still links the 2025–2026 form as the current one on
     22 August 2026**; no 2026–2027 form is posted. Checked by re-reading the page's raw `href`
     set today. PASS as evidence of what is current, and it is the reason the dated-facts note
     below matters. PASS.
- **What moved:**
  - **The liability waiver is missing from the register row and it is the single thing a caregiver
    must be told before signing.** Verified in my own extraction of pages 3–4: *"an Owner
    (including a tenant) agrees to **release and hold harmless and indemnify** The Corporation of
    the Town of Ajax … from any and all liability, loss, or damage of any nature, including but
    not limited to property damage, personal injury, and **death**"*, and the staff checklist line
    *"I have explained the risks involved … and **specifically told the residents that they are
    giving up their right to sue the Town** by participating in the program."* Level 1 applicants
    get a phone call from a CSR to review it before enrolment.
  - **Two service exclusions the row omits, both winter-critical:** *"The Service **does not
    include sanding or salting** private driveways, nor will the Town provide residents with
    salt"* and *"The Service **will not be provided in the event of freezing rain**."* An icy
    driveway after freezing rain is precisely the day a disabled resident cannot get out, and the
    programme does not cover it.
  - **The service trigger the row omits:** service starts only once there is **more than 5 cm
    (2 in)** of snow, **24 hours after snow stops falling and after the Town's plows have finished
    the roads**, with no guaranteed schedule.
  - **Three internal contradictions inside the Town's own materials — the finder found them, the
    register row lost all three. I re-verified each first-hand, both sides:**
    - *Renters.* PDF p.1: *"this program is **not to be used as a service to rental tenants**."*
      PDF p.3 Release: *"an **Owner (including a tenant)** agrees to release…"* The same document
      excludes and contemplates tenants. **A disabled renter in Ajax cannot rely on the published
      wording either way** — this must be carried as an open question, not resolved silently.
    - *Start time.* PDF p.1 and the web page: *"seven days"*; PDF p.2 acknowledgment: *"seven (7)
      **business** days after this Application Form has been **approved**"*. Nine calendar days at
      worst, and the clock starts at approval, not submission.
    - *Office hours.* Web page **7:30 a.m.–4 p.m.**; PDF **8:00 a.m.–4 p.m.**. Publish the later
      opening (8:00) so nobody calls a dead line.
  - **Payment mechanics the row half-carries:** mail/in-person takes a **cheque payable to Town of
    Ajax, Attn: Snow Removal Program**; the email route is **credit card only** (VISA/Mastercard
    fields on page 4) and *"If paying by credit this page will be destroyed upon payment being
    processed."*
  - Confirmed exactly as written: **$360.70 incl. HST** (Level 1: driveway area, windrow,
    municipal sidewalk, pathway to specified door) and **$41.13 incl. HST** (Level 2: windrow +
    municipal sidewalk), both marked *"price to change Jan 1, 2027"*; the 65+/disability OR test;
    the annual doctor's-note rule waived for a doctor-identified permanent disability; the
    mailing address 65 Harwood Avenue South, Ajax L1S 2H9.
  - The filename trap the row flags is real and correctly flagged: the file is
    `Senior-Snow-Application-Form` and the eligibility text carries a full disability stream.
- **Catchment, per municipality:** Town of Ajax only, homeowners. Not Brock, Scugog, Uxbridge,
  Whitby, Oshawa, Pickering or Clarington — each of those runs its own scheme at its own price.
- **Dated facts:**
  - *"No refunds will be issued after January 1, 2026"* — that date **has passed**. Phrase as:
    "for the 2025–26 season the Town's refund cut-off was 1 January 2026; expect the same rule
    dated to the coming season."
  - *"price to change Jan 1, 2027"* — **has not happened yet**. Phrase as: **"the prices are
    $41.13 and $360.70 incl. HST and the Town has published that they change on 1 January 2027"**
    — never "the price changed" and never a bare "$41.13" with no horizon.
  - **The form itself is the 2025–2026 form and that season is over.** As of 22 August 2026 the
    Town has not posted a 2026–2027 form and still links this one. Phrase as: "the most recent
    published form and prices are the 2025–26 ones; call 905-683-2951 before the snow to confirm
    this winter's form and price." Do **not** tell a family to submit the 2025–26 form for the
    coming winter without that call.

### D022 Snow Clearing Assistance Program — City of Oshawa
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Oshawa, Community and Operations Services. First-party service page plus
     the **consolidated Fees and Charges By-law 109-2024** (Council instrument) — a governmental
     second witness independent of the service page. PASS.
  2. *URLs* — all five checked individually. `oshawa.ca/getting-around/snow-clearing/snow-clearing-help/`
     **200, 21,263 bytes**; parent `/snow-clearing/` **200, 26,158**; fee by-law index page **200,
     15,719**; by-law PDF **200, 1,038,482 bytes**, 77 pages, pypdf-extracted; Wayback capture
     `20251002115120` **200, 21,733**. PASS.
  3. *Catchment* — Oshawa only, and narrower than "Oshawa": *"Community members must live in the
     **single family dwelling** associated with the application."* An apartment or condo resident
     is out. PASS.
  4. *Population* — "65 years of age (or older) **or** have a disability". Disability arm has no
     age floor, so 0–65 is served. The household test bites hard: *"There must be **no community
     members without disabilities under the age of 65** living at the residence"* — a disabled
     adult living with a non-disabled adult child under 65 does not qualify. PASS with the limit.
  5. *Contact* — Service Oshawa **905-436-3311**, City Hall, 50 Centre St. S. Consistent across
     the service page and the by-law materials. PASS.
  6. *Currency* — live page carrying a **currently-closed** application state and a
     forward-dated opening; by-law consolidated to **April 2026**. The row's `currency_evidence`
     field was **empty**; it is now evidenced. PASS.
- **What moved:**
  - **The row's `cost` field is EMPTY, while its own rationale says the fee question is settled at
    free.** That is an ingest defect, not a finder error, and it must be repaired before ship:
    **the programme is free.** My independent confirmation: the service page publishes no fee, and
    the consolidated fee by-law's Community and Operations schedule contains **no line item for
    the Snow Clearing Assistance Program**. ⚠ **And here is the trap for whoever repairs it:** the
    by-law *does* carry a "Snow and Ice Clearing (Per metre)" table — Salting $6.25→$6.40/m,
    Plowing $11.25→$11.50/m, plus a **new $40 Administrative Charge effective 1 January 2026**.
    Those are **by-law-enforcement charges billed to an owner who fails to clear**, not this
    programme's price. Do not let them be read across.
  - **The seven accepted proofs of disability are missing from the row and they are the most
    actionable thing on the page:** Access 2 Entertainment card · MTO Accessible Parking Permit ·
    CPP Disability benefit card · CNIB client card · Disability travel card · **doctor's note or
    signature on the application** · **ODSP receipt**. A family that has any one of these has its
    proof already.
  - **The service does NOT clear the path from the house to the sidewalk.** Twice on the page:
    *"The program does NOT provide for clearing of private property walkways leading to City
    sidewalks."* Windrow only, not the rest of the driveway. **Windrows are cleared only if at
    least 20 cm (8 in) high.** Service begins only after a snowfall of more than 2.5 cm, and the
    programme is **last in the City's priority order** — primary roads, then residential roads,
    then City sidewalks, then this.
  - **The City's own warning belongs in the row verbatim, because it is the honest limit:** *"If
    you frequently need to leave your home to attend appointments, we urge you to make alternate
    arrangements … and **not rely solely on** the City Snow Clearing Assistance Program."*
  - **A missed-service window the row omits:** report a miss to Service Oshawa *"only if not done
    by midnight the day after the snowfall ends."*
  - **The finder's drift claim is CORRECT and I confirm it with both sides quoted.** Wayback
    2025-10-02: *"will receive a renewal letter in **September**."* Live page today: *"will
    receive a renewal letter **or email** in **October**."* The City moved the renewal month and
    added an email channel.
  - Confirmed as written: the eligibility triplet, the single-family-dwelling rule, annual
    renewal, and clearing **and salting** of City sidewalks.
- **Catchment, per municipality:** City of Oshawa only, single-family dwellings only.
- **Dated facts:**
  - *"Application period currently closed. The online application opens September 1."* — today is
    **22 August 2026, so this is true right now and stops being true in ten days.** Phrase as:
    **"applications are closed at the moment; Oshawa's online application opens on 1 September
    each year"** — never a bare "the application period is closed", which reads as permanent, and
    never a bare "apply now".
  - Renewal letters/emails go out **in October** each year, to last year's participants. Recurring,
    not one-off.
  - The by-law's **$40 Administrative Charge for Snow and Ice Clearing** is new **effective 1
    January 2026** — i.e. it is in force now, and it is an enforcement charge, not this programme.

### D024 Waste Assistance Programs — City of Oshawa (TWO programmes)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Oshawa. Two independent first-party surfaces confirm both programmes: the
     Garbage/Recycling hub page **and** Council's consolidated Fees and Charges By-law 109-2024,
     Schedule B, which names "**Waste Assistance Program: Special Consideration for Garbage Bag
     Limits**" and "**Waste Assistance Program: Large Item Collection Waiving of Fees…**" as fee
     lines. A by-law is as governmental as a witness gets. PASS.
  2. *URLs* — five checked individually: hub `/garbage-recycling-and-green-bin/` **200, 26,506
     bytes**; `/garbage/` **200, 24,144**; `/large-item-collection/` **200, 24,822**;
     `/accessible-programs-and-services/` **200, 27,353**; by-law PDF **200, 1.04 MB**. PASS.
  3. *Catchment* — the row's `catchment` field is **EMPTY**. It is **Oshawa only, single family
     dwellings only** — both programmes say so. Fill it.
  4. *Population* — in scope on all three routes. PASS.
  5. *Contact* — Service Oshawa **905-436-3311** confirmed. PASS.
  6. *Currency* — by-law consolidated April 2026 with a live 1 January 2026 column; hub page
     current. PASS.
- **What moved:**
  - **A benefit worth real money that the row misses entirely:** on the bag-limit programme,
    *"By providing your **licence plate number** on the application form, you may also take extra
    bags to the **Region's Waste Management Facility (1640 Ritson Rd. N.) at no charge**. Garbage
    must be placed in **clear** plastic bags with a bag tag on each bag."* Region of Durham
    **905-579-5264**. For a household generating medical waste this is the larger half of the
    programme and it is not in the row at all.
  - **The two Oshawa waste programmes have DIFFERENT household tests, and the difference is easy
    to lose:** the **bag-limit** programme says *"There must be **no residents without
    disabilities** living at the residence"* — **no under-65 qualifier**; the **cart** programme
    (and the snow programme) say *"no community members without disabilities **under the age of
    65**."* As published, the bag-limit test is the stricter of the two. Carry them separately.
  - **The cart programme's biggest practical fact is missing:** *"The City **does not purchase or
    supply carts**"* — the resident buys their own (wagon/utility cart with heavy-duty wheels, or
    a wheeled garbage can, **maximum 32 gal, lid removed for collection**); *"Carts must not
    require waste collection staff to reach in"*; the City is not responsible for a lost or stolen
    cart; the approval sticker is **mailed or dropped off** by Waste Operations.
  - **The same seven proofs of disability as the snow programme** apply to both waste programmes
    (Access 2 · MTO permit · CPP-D card · CNIB card · disability travel card · doctor's note ·
    ODSP receipt). Not in the row.
  - **The route field is EMPTY in the row.** It is: submit an *Application for Special
    Consideration for Bag Limits*, or an *Application for Waste Collection Cart Program*, to
    Service Oshawa; notify Service Oshawa if anything about the application changes; tag every bag
    over the four-bag limit each fortnight.
  - **The finder's universalisation finding is CONFIRMED and it is the right call.** By-law
    Schedule B: Large Item Collection **$35 → N/A**, and the seniors/disability waiver of "3
    additional collections per calendar year" **→ N/A**, both at 1 January 2026. Service page:
    *"There is no fee to book a Large Item Collection."* The disability waiver was **superseded by
    the service becoming free for everyone**, not withdrawn. Model as a universal service; **a
    universal service is not an absence.** New operational detail: limit **6 items** per
    collection (properties ≤8 units) or **12** (≥9 units); book at least **two business days**
    before your garbage day; collections run **every other week**; *"spots are limited"*; book
    online or via Service Oshawa **905-436-3311**.
  - Confirmed as written: the three bag-limit eligibility routes including *"a medical condition
    that generates excessive waste"*, the **50 bag tags** annual allotment, the **$2.50** tag price
    (unchanged in both by-law columns, so **$125** of value is right), the four-bag base limit, and
    the cart-programme sticker mechanic.
- **Catchment, per municipality:** City of Oshawa only, single family dwellings. The Region's
  Waste Management Facility drop-off at 1640 Ritson Rd. N. is a Regional facility reached through
  the City programme.
- **Dated facts:**
  - **Large item collection:** *"through 31 December 2025 it cost $35, and seniors and persons
    with a disability got 3 free extra collections a year; **since 1 January 2026 it is free for
    everyone**, so the disability waiver is no longer needed."* That reads true in both windows.
    Never "the disability waiver was cancelled."
  - Bag tags **$2.50** in both the pre- and post-2026 columns — no date phrasing needed.

### D018 GoHere Washroom Access Program — Clarington
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — two entities, and the row conflates them. **GoHere** is a national programme of
     **Crohn's and Colitis Canada** (registered charity); **Clarington** is a participating
     municipality. Municipal page is first-party governmental. PASS.
  2. *URLs* — `clarington.net/community-and-people/accessibility/` **200, 120,476 bytes**, prose
     read. Single typed URL and it is the parent. The row types **no link to the app or to
     Crohn's and Colitis Canada** — a family cannot act on this row as written. PASS on what was
     typed; incomplete.
  3. *Catchment* — the row's `catchment` field is **EMPTY**. It is **Municipality of Clarington**
     for the listed facilities; the GoHere app itself is national.
  4. *Population* — *"individuals who face incontinence challenges – including those with Crohn's
     and colitis as well as others."* In scope, and materially broader than the row implies: this
     serves anyone with bowel or bladder urgency, which includes many people with spina bifida,
     cerebral palsy, MS and post-surgical bowel conditions. PASS.
  5. *Contact* — the row's `contact` field is **EMPTY**. The page carries
     **`accessibility@clarington.net`** and **905-623-3379**. Fill both.
  6. *Currency* — page carries a **2025 Accessibility Annual Status Report** and a full status-
     report series through 2025. Dated first-party artifact. The row's `currency_evidence` field
     was **EMPTY**; it is now evidenced. PASS.
- **What moved:**
  - **The twelve participating facilities are not in the row, and they are the whole point** — the
    app is useless without knowing which buildings are in it. Verbatim: Alan Strike Aquatic and
    Squash Centre · Courtice Community Complex · Diane Hamre Recreation Complex · Garnet B.
    Rickard Recreation Complex · South Courtice Arena · Municipal Administrative Centre (Town
    Hall) · Clarington Library, Museums and Archives — **Bowmanville, Courtice, Newcastle and
    Orono branches** · Sarah Jane Williams Heritage Centre.
  - **Four empty fields filled** (catchment, contact, ages, currency) — see the tests above. Ages:
    no age bar published.
  - "The app is free and available for **iPhone and Android**" — the row has the price and not the
    platforms.
  - **A separate, unrelated disability service sits on the same page and no row in this batch
    carries it:** Clarington's **translation and ASL service** — *"inclusive customer services in
    over 240 languages … supports **American Sign Language (ASL)**"*, delivered by a toll-free
    number plus a video-on-demand app for in-person service, and a conferencing feature that pulls
    an interpreter onto a phone call. That is a real municipal accommodation for a Deaf resident
    and it should be a row.
- **Catchment, per municipality:** Municipality of Clarington (Bowmanville, Courtice, Newcastle,
  Orono). The GoHere app is national; Clarington's participation is what is local.
- **Dated facts:** none on the programme. The 2025 status report is the currency anchor.

### D028 Durham Region Social Services routes delivered inside Oshawa and Clarington recreation
- **VERDICT:** SHIP-WITH-CORRECTION (and it should be split into several rows, not one)
- **Six tests:**
  1. *Entity* — Regional Municipality of Durham, Social Services and Children's Services, with the
     City of Oshawa and the Municipality of Clarington as delivery agents. **I located the policy
     the register lost:** City of Oshawa **Access to Recreation Policy, number SRV-14-01**,
     Effective 7 April 2014, Revised 23 April 2019 —
     `https://www.oshawa.ca/media/rpfnivwk/access-to-recreation-policy.pdf` (**200, 156,232 bytes**,
     6 pages, pypdf-extracted). PASS.
  2. *URLs* — `oshawa.ca/explore-play/recreation/assistance-and-support/` **200, 29,071 bytes**;
     `clarington.net/parks-and-recreation/financial-assistance/` **200, 98,997**. **The row's
     third URL was recorded only as "policy PDF — LOADED-OK", with no address** — an ingest
     defect. It is now typed, above. PASS after repair.
  3. *Catchment* — Oshawa and Clarington are the two delivery agents this row covers, but the
     **underlying programmes are Regional and reach the northern townships too** — see the
     catchment note below, which is the Durham addendum test and this row currently fails it.
  4. *Population* — the disability hook is real and I verified it **verbatim in the policy**, page
     4: *"Fee subsidy may be provided for children attending a recreation program who are four
     years old and up to twelve years old (**up to 18 years for children with diagnosed special
     needs**)."* PASS — and it is no longer single-witness prose, it is quoted from a numbered
     Council policy.
  5. *Contact* — **this row's phone question is now settled; see What moved.** PASS after
     correction.
  6. *Currency* — SRV-14-01 revised 23 April 2019 and still the published policy; both municipal
     pages current. PASS, with the 2019 revision date carried honestly.
- **What moved:**
  - **⚠ THE PHONE NUMBER — three different numbers are published for one department, and I can
    settle it.** The finder found two and correctly refused to pick. I found a third and a
    tiebreak:
    - Oshawa publishes **905-666-6239**
    - Clarington publishes **905-428-8982**
    - **Scugog publishes 905-428-7400** (third variant, new here)
    - **Durham Region's OWN Ontario Works page publishes `Telephone: 905-666-6239`** (with Bell
      Relay 905-660-6223 and an interpreter language line 1-800-523-1786).
    **Use 905-666-6239 — the Region's own number, which Oshawa matches.** Carry the two municipal
    variants as unverified alternates, do not delete them, and send the pair to
    `notes/phone_ledger.md` for a dial check. This is exactly the failure mode the brief names:
    a live, answered, wrong-department number that no link or status check would ever flag.
  - **A whole disability-keyed municipal programme is missing from this batch and I found it while
    running this row: R.A.M.P. — the Recreation Access Membership Program, City of Oshawa.**
    Policy SRV-14-01 §5.5: *"Oshawa residents with a **permanent disability** are eligible. RAMP
    members receive a **free Level 1 membership**, **35% discount on a Level 2 membership** and a
    **35% discount on registration for all instructional programs**."* Approved on the spot by
    Recreation Information Clerks, not by the subsidy supervisor. Two live application forms:
    - Adult/Youth `https://www.oshawa.ca/media/k5zbxf4e/ramp-application-adult-youth.pdf`
      (**200**, form OFN 61-2) — Adult (18+) or Youth (under 18) streams; *"All persons with
      permanent disabilities are eligible"*; proof is **any one of** ODSP, **CPP-Disability**,
      CNIB card, Access 2 Entertainment, Disability Travel Card — **or, if none of those apply, a
      professional reference letter dated within the past 6 months on letterhead**. That last
      route matters enormously: **you do not need to be on ODSP to get RAMP.**
    - Family `https://www.oshawa.ca/media/qgfdqfbe/assistance-and-support_ramp-application-family.pdf`
      (**200**, form OFN 62-0) — but the family extension is narrower: *"Family R.A.M.P.
      memberships are only extended to the spouse and children of an adult R.A.M.P. member who is
      the **primary family caregiver** and who is the **recipient of ODSP**."* Family is defined as
      2 adults plus children **17 and under** at the same address.
    **This is the most consequential omission I found in the batch** — a free recreation
    membership keyed directly to permanent disability, in Durham's largest city, reachable without
    ODSP, and no row in this pool carries it. It needs its own row.
  - **The policy's four other subsidy streams, now quoted from the numbered policy rather than
    from prose:**
    - **Services Rendered Voucher** — **75%** off any direct Community Services programme for
      residents on fixed/low incomes or the working poor; split **50% City / 25% Region**, the
      applicant pays the remaining 25%. Eligibility managed by Durham Region Social Services.
    - **Recreation Services Certificate** — up to **two group instructional programs per season**,
      a youth room membership, **or** a youth/family 10-ticket leisure swim/skate pass; **and in
      the summer session, up to two weeks of camp**. Split **50% City / 50% Region**.
    - **Childcare Subsidy Program** — applies to City **Summer, March Break and Christmas camps**;
      *"could receive **up to 100%** of their registration fees covered"*, on a Region income
      formula; approved by **Durham Region Children's Services**, who then *"communicate directly
      with us to complete your camp registration."* This is the stream carrying the 12→18
      special-needs age extension.
    - **Recreation Fee Assistance Program** (City-run, income-tested): **50%** below LICO, **35%**
      within 25% above LICO, capped at **$150 per person per program session**, non-combinable,
      annual reapplication, up to **five business days** for a decision. The live LICO table is on
      the page (1 person $27,478 / $34,348 … 7+ persons $72,715 / $90,894).
    - **Jumpstart** as administered by Oshawa: ages **4–17**, up to **$600 per child per year**,
      **75% Jumpstart / 25% family**, LICO-tested, approved by the Supervisor, Recreation Programs.
      ⚠ **Clarington publishes ages "four to 18"** for the same national programme. Both quoted;
      do not silently harmonise.
  - **Clarington has a disability-keyed row of its own on the same page that this row misses:** the
    **Inclusion Membership Discount** — *"aims to increase recreation opportunities for
    individuals with disabilities by providing a **reduced fee for fitness facility
    memberships**"* (page **200, 87,336 bytes**). Clarington subsidy contact: **905-623-3379**
    (ext. 2590 for financial assistance generally), `subsidy@clarington.net`, decision within
    **15 business days**, documents must be from the current tax year and OW/ODSP proof from the
    **current month**.
  - Eligibility for the City-run subsidies lasts **one year from approval**, then a full
    reapplication. The Director of Recreation & Culture *"may approve the waiving of the full
    fee"* in exceptional situations — a discretionary escape hatch worth telling a family about.
- **Catchment, per municipality:** ⚠ **This row is written from Oshawa and Clarington only, which
  is exactly the failure the Durham addendum names.** The Regional programmes underneath it are
  **not** Oshawa-and-Clarington programmes. **Northern-township evidence, first-party:** the
  Township of Scugog's own Accessible Recreation page publishes *"Durham Regional Social Services
  Recreation Cards … contact their caseworker … at 905-428-7400"*, the **Child Care Fee Subsidy**
  (`durham.ca/subsidy`, which the Region's own page confirms covers *"licensed child care **and
  approved full-day recreation programs**"*, with *"no waitlist for Child Care Fee Subsidy in the
  Region of Durham"*), and the **Grade 5 Action Pass**. So the Regional layer reaches Scugog and
  is safe to state region-wide. **The municipal delivery details are NOT region-wide** — RAMP,
  the Recreation Fee Assistance Program, the LICO table and the Services Rendered Voucher are
  Oshawa's; the Inclusion Membership Discount is Clarington's. **Brock has not been evidenced
  either way and must not be asserted.** Split the row accordingly.
- **Dated facts:**
  - SRV-14-01: *"Effective: April 7, 2014 · Revised: April 23, 2019"* — carry the revision date;
    a 2019 policy is current-but-old and the dollar figures inside it should be treated as the
    policy's, not as this year's price list.
  - LICO thresholds are restated by Statistics Canada annually — phrase as "the thresholds Oshawa
    publishes for the current year", never as fixed numbers.
  - Recreation-subsidy approval lasts **one year from the date of approval**, recurring.

### D185 Low-income seniors and persons with a disability property tax rebate — City of Oshawa
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Oshawa Taxation Services, under **Council policy FNCL-20-01** and
     Municipal Act s.319. Three first-party surfaces: the service page, the numbered Council
     policy PDF, and the City's separate forms host `forms.oshawa.ca`. PASS.
  2. *URLs* — all five checked individually. Service page **200, 23,556 bytes**; forms index
     **200, 21,304**; policy media page **200, 15,728**; **policy PDF 200, 243,748 bytes**, 10
     pages, pypdf-extracted, §6.6.2 located; application form
     `forms.oshawa.ca/Finance-Services/Finance-Forms/Tax-Forms/Tax-Grant-Application` **200,
     19,794**. PASS.
  3. *Catchment* — Oshawa only. Every Durham town runs its own version at its own amount and
     deadline — see D278, which is the row that makes this one safe to publish. PASS.
  4. *Population* — the disability arm is **ODSP receipt with no age test whatsoever**; only the
     seniors arm is age-gated (65 before December 31, plus GIS). Verified verbatim in policy
     §6.6.1 vs §6.6.2. Squarely 0–65. PASS.
  5. *Contact* — Taxation Services, City Hall, 50 Centre St. S.; Service Oshawa **905-436-3311**.
     Consistent across page and policy. PASS.
  6. *Currency* — **the strongest currency evidence in the batch**: the live application form URL
     itself returns the state **"Application Period Closed"** today, which is exactly what the
     published Jan 1 – April 30 window predicts on 22 August. Policy revised 13 December 2021 and
     still the linked document. PASS.
- **What moved:**
  - **⚠ A discrepancy between the policy and the web page on the core eligibility test, and it
    decides cases.** Policy §6.6.2: *"Applicant must **own** the property for a minimum of 1 year
    prior to December 31st."* Web page: *"All applicants must have been **occupying** the property
    for a minimum of one year immediately prior to December 31."* Own ≠ occupy. Someone who bought
    the home eight months ago but has lived in it for three years reads as eligible on the page
    and ineligible in the policy. Carry both sides; do not pick.
  - **The application window's OPENING date is missing from the row.** Web page: *"The application
    period **opens on January 1** and closes April 30 annually."* The policy states only the
    closing date, and states it differently — *"April 30 **of the year following the year of
    application**"* — i.e. the 2026 grant is claimed by 30 April 2027. A family needs the open
    date as much as the close date.
  - **Three limiting rules from the policy that the row omits:** *"Only **one applicant** will be
    accepted per property"*; *"Only **one application** will be accepted per applicant per year"*;
    and proof of ODSP **must be attached to the application** — it is not verified for you.
  - **$535 is verified on both arms**, §6.6.1 (seniors/GIS) and §6.6.2 (ODSP), identically, and
    the finder's caution is right: it is a flat Council-set amount fixed by report **FIN-17-94**,
    with the policy saying "currently", so it is **not indexed**. Re-verify each January. For
    scale, Pickering pays **$620** and Scugog **$375** for the same population (see D278).
  - Confirmed as written: it is a **grant/rebate, not a deferral**; *"the grant is applied to your
    property tax account and reduces the amount of property taxes owing (**cheques are not
    issued**). One grant per household."*
  - Same page, adjacent and separate: Oshawa's **s.357(1)(d.1) sickness-or-extreme-poverty tax
    relief**, filed on the Municipal Act Section 357 form, deadline **February 28** of the
    following year, *"for relief of the previous year's property taxes"*. Different programme,
    different form, different deadline. It is the Oshawa half of the contrast D278 draws with
    Clarington, and it is worth its own row.
- **Catchment, per municipality:** City of Oshawa only.
- **Dated facts:**
  - **The application window is 1 January – 30 April each year, and today it is CLOSED** — the
    live form says so in its own words. Phrase as: **"Oshawa's tax grant application opens 1
    January and closes 30 April each year; it is closed right now and reopens 1 January."** Never
    "apply now", and never "the application period is closed" without the reopening date.
  - **$535** is current under a policy revised 13 December 2021 and set by report FIN-17-94.
    Phrase as "$535 as set by Council; the amount is not indexed and should be reconfirmed each
    January", not as a permanent figure.
  - Policy FNCL-20-01: effective 22 June 2020, revised 13 December 2021.

### D186 Property Tax Deferral for Low Income Seniors / Low Income Persons with Disabilities — Oshawa
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — the **Regional** reassessment deferral, administered by City of Oshawa Taxation
     Services. **Second witness found, and it is the Region itself**, not just Oshawa's policy:
     `durham.ca/regional-government/property-taxes/` (**200, 21,357 bytes**) publishes the
     programme in the Region's own words. The row was single-witness on Oshawa's policy PDF; it is
     now two-witness across two levels of government. PASS.
  2. *URLs* — policy PDF **200, 243,748 bytes**, §6.6.8 located and read. Only one URL was typed;
     the Region's page above should be added as the parent. PASS after addition.
  3. *Catchment* — the row's `catchment` field is **EMPTY**. It is **region-wide across all eight
     Durham municipalities**, because it is a Regional programme — and that claim now survives the
     Durham northern-township test: the Region's own page states it region-wide, and I confirmed a
     lower-tier northern implementation exists (Pickering publishes the s.319 lien language;
     Clarington's treasurer states in FND-008-20 that s.319 relief *"is determined by the Region
     of Durham"*). Fill it as region-wide, administered locally, **and say that each town's
     application route differs.**
  4. *Population* — *"available to low-income persons with a disability who are eligible for the
     Ontario Disability Support Program (ODSP)"*, **no age test on the disability arm**. `ages`
     field is EMPTY; fill it. PASS.
  5. *Contact* — `contact` field **EMPTY**. Oshawa: Taxation Services, City Hall, 50 Centre St. S.,
     Service Oshawa **905-436-3311**. Region: 311 in-region, **905-668-7711**, 1-800-372-1102,
     605 Rossland Road East, Whitby L1N 6A3. Fill both, because the Region's own page says
     *"Contact your local area municipality for more information."*
  6. *Currency* — live on both durham.ca and inside a policy revised December 2021. **But there is
     no dated artifact showing the deferral has been USED**, which is the finder's dormancy point
     and I could not close it either. PASS on existence; see What could not be settled.
- **What moved:**
  - **`cost` and `route` are EMPTY in the row, and `cost` is where the danger is.** This is not
    free money. Policy §6.6.8, verified verbatim: *"full payment of the deferral will be due to
    the City **upon ownership transfer**."* Pickering states the same thing more bluntly:
    *"Deferred amounts represent a **lien against the property**, under provisions established
    under **Section 319** of the Municipal Act, and must be repaid when the property is sold or a
    change in ownership occurs."* **A family must be told this is a debt secured against the home,
    not a rebate.** That single sentence is the most important correction on this row.
  - **The threshold is missing from the row:** only the reassessment-related increase **in excess
    of the first 5% or $100** may be deferred (the Region says "five per cent or $100"; Pickering
    says "in excess of the first 5% or $100, **whichever is greater**"). The base increase is still
    payable.
  - **Scope missing from the row:** *"a tax increase for **1998 and subsequent years** on property
    in the **residential/farm class**"*, for owners *"who are, **or whose spouses are**"* low
    income seniors or low income persons with disabilities — the spouse route is a real widening.
  - **The absence claim in the row is CORRECT and I re-verified it by method, not by impression.**
    I extracted the full text of both `oshawa.ca/living-here/property-taxes/tax-rebates-and-reductions/`
    and `.../applications-and-forms/` and regex-searched each for `defer`: **zero hits on both**.
    The deferral exists only inside the Council policy PDF and on the Region's page — Oshawa
    publishes no application route for it at all. **Grain: a City-of-Oshawa-published web route to
    the deferral. Method: full-text extraction of both candidate pages, not a fetch-only 404.**
  - Region's added detail the row lacks: the Region also runs a **40 per cent registered-charity
    rebate** on the same page (out of population, but it is why the tax page exists).
- **Catchment, per municipality:** Region-wide — Ajax, Brock, Clarington, Oshawa, Pickering,
  Scugog, Uxbridge, Whitby. **Administered by each lower tier**, and the application route differs
  by town; Oshawa publishes none, Pickering publishes an online Tax Deferral Application form.
  This is the one row in the batch where a region-wide claim is safe, because the Region publishes
  it itself and a lower-tier treasurer's report confirms the Region owns the decision.
- **Dated facts:** the deferral bites only when a reassessment produces an increase over the
  threshold. Phrase as: **"it defers reassessment-related increases above 5% or $100 — and Ontario
  has not run a general reassessment for several cycles, so there may currently be no deferrable
  increase to claim. Whatever is deferred becomes payable in full when the home changes hands."**
  Never "you can defer your property taxes."

### D278 Non-uniformity — a correction to the Region's own claim
- **VERDICT:** SHIP-WITH-CORRECTION — and this is the highest-value row in the batch
- **Six tests:**
  1. *Entity* — the Regional Municipality of Durham plus all eight lower tiers. Governmental
     throughout. PASS.
  2. *URLs* — **the row types NO urls at all** (`urls` field empty) — a total ingest loss on a row
     whose entire value is its source set. I recovered them from the finder file and checked six
     of the eight myself, each individually, today:
     `durham.ca/regional-government/property-taxes/` **200, 21,357**;
     `pickering.ca/.../tax-deferrals-grants-and-rebates/` **200, 106,585**;
     `scugog.ca/.../tax-incentive-and-rebate-programs/` **200, 17,074**;
     `townshipofbrock.ca/.../tax-rebates-and-reductions/` **200, 79,852**;
     `uxbridge.ca/living-here/property-taxes/tax-rebates` **200, 20,839**;
     `whitby.ca/.../tax-rebate-and-relief-programs/` **200, 104,312**;
     plus `oshawa.ca/.../tax-rebates-and-reductions/` **200, 23,556** from D185. PASS after repair.
  3. *Catchment* — per-municipality by construction. **This row is the batch's answer to the
     Durham addendum**: it is evidenced from Brock, Scugog and Uxbridge's own pages, not from
     Oshawa. PASS.
  4. *Population* — ODSP-keyed disability arms. PASS.
  5. *Contact* — Region 311 / **905-668-7711** / 1-800-372-1102, 605 Rossland Road East, Whitby
     L1N 6A3, confirmed on the Region's page. PASS.
  6. *Currency* — Pickering's page states a **2026** amount; Brock, Scugog and Uxbridge pages are
     live and maintained; regional rating by-law 2026-006 adopted 2026-01-28. PASS.
- **What moved:**
  - **The register row is a husk.** `catchment`, `disability_hook`, `ages`, `cost`, `route` and
    `urls` are **all empty**, and the `modality` field has swallowed the "already carried" prose.
    The finding itself — the per-town table — did not survive ingest at all. **Do not ship this row
    as it stands; it currently carries no finding.** Everything below is recovered from the finder
    file and then re-verified by me, first-party, today.
  - **The correction is CONFIRMED, both sides quoted.**
    - *The Region's claim, verbatim:* **"Durham Region offers several property tax rebate
      programs, administered by local municipalities. **Program eligibility requirements and
      rebates are the same in all local area municipalities**, but the application processes may
      be different for each of them."**
    - *What the towns actually publish* — I read each page myself:

      | Town | Local low-income grant/rebate | Disability arm? | Deadline |
      |---|---|---|---|
      | **Pickering** | **$620 for 2026** | **Yes** (ODSP) | **19 August** |
      | **Oshawa** | **$535** (from policy FNCL-20-01, not the page) | **Yes** (ODSP) | **1 Jan – 30 April** |
      | **Scugog** | **$375** | **Yes** (ODSP) | **31 August** |
      | **Brock** | grant | **NO — GIS seniors only** | **1 Jan – 30 September** |
      | **Uxbridge** | **none** — the Tax Rebates page carries only the 40% charity rebate | — | — |
      | Whitby | rebate, amount not published on the page | Yes (ODSP) | 31 December |
      | Ajax | none found on its property-tax pages | — | — |
      | Clarington | not located | — | — |

    **The Region's sentence is false as published.** The rebates are **not** the same — $620 vs
    $535 vs $375 — and the eligibility requirements are **not** the same, because **Brock's grant
    has no disability arm at all**: its page reads only *"Homeowners who are low-income seniors
    can apply for a property tax grant… You are age 65 prior to December 31 of the current year"*,
    with the GIS as the only proof. A disabled 40-year-old homeowner in Brock gets **nothing**;
    the same household in Pickering gets **$620**.
  - **My additions to the finder's table, all first-party today:**
    - **Pickering's co-ownership rule, and it is brutal:** *"**Every registered owner** must be
      receiving the GIS/ODSP benefit or must be the spouse of the owner who is in receipt of the
      benefit… If the property is owned by individuals who are **not spouses** of each other,
      **all owners** must be receiving the GIS/ODSP benefit."* A disabled adult who co-owns with a
      non-disabled parent or sibling is **excluded**. This is the single most disqualifying clause
      I found in the property-tax layer and it appears in no register row.
    - **Pickering pays by offset, not by cheque:** *"The rebate is applied to your account to
      offset the **final instalment** of your property taxes in **late September**. No cheques will
      be issued."* And late-payment charges accrued before the credit lands are **not** reversed.
    - **Scugog's rule the finder's table compressed:** the applicant must *"own the residential
      property and **occupy it as their principal residence**"*, and applies to the **Finance
      Department by 31 August of the current taxation year** — note "of the current taxation year",
      which is the opposite convention to Oshawa's "the year following".
    - **Brock's window is the longest in the region** (1 January – 30 September) and it applies to
      seniors only; applications go online or in person at the **Cannington Municipal Office**.
    - **Uxbridge's absence is now verified by method, not by impression:** I extracted the complete
      text of `uxbridge.ca/living-here/property-taxes/tax-rebates` and the page contains **only**
      the Registered Charity Rebate (40%, deadline 28 February of the following year, Property Tax
      Department, 51 Toronto St. S., P.O. Box 190, Uxbridge L9P 1T1, 905-852-9181). **Grain: a
      Township-of-Uxbridge-published local low-income property tax grant. Method: full-text read of
      the Township's own Tax Rebates page. Result: absent.** ⚠ **This is NOT a finding that an
      Uxbridge family gets nothing** — the *Regional* deferral (D186) still reaches Uxbridge. The
      absence is of a **local grant**, and it must be written that way.
  - The finder's structural resolution is sound and worth carrying: **s.319 = the Regional
    reassessment deferral** (Clarington's treasurer, FND-008-20 ¶1.7: *"Any relief under this
    section is determined by the Region of Durham"*), while **s.357(1)(d.1) sickness-or-extreme-
    poverty = a separate, locally-run cancellation**. Whitby by-law #7856-22 is therefore **not**
    the enabling by-law for the deferral. I did not re-fetch FND-008-20; that citation stays at
    the finder's evidence level.
- **Catchment, per municipality:** the whole point of the row — see the table. Brock is the
  exception that breaks the Region's uniformity claim, and Uxbridge is the town with no local grant
  at all. **Northern Durham is where this row's evidence comes from, which is exactly what the
  addendum asks for.**
- **Dated facts:** ⚠ **This row is a minefield of live deadlines and today is 22 August 2026.**
  - **Pickering, 19 August — that was THREE DAYS AGO.** Phrase as: **"Pickering's deadline is 19
    August each year; the 2026 window has just closed and the next one is 19 August 2027."** A row
    that says "apply by August 19" tells an Ontario family on 22 August that they still can.
  - **Scugog, 31 August — that is NINE DAYS AWAY and still open.** Phrase as: **"Scugog's deadline
    is 31 August of the current taxation year; for 2026 that is nine days from now — apply
    immediately."** This is the single most time-critical fact in the entire batch.
  - **Brock, 1 January – 30 September** — currently open, seniors only.
  - **Whitby, 31 December** — currently open. **Oshawa, 1 January – 30 April** — currently closed.
  - **Pickering's $620 is stated as the 2026 amount** — phrase as "$620 for 2026", never "$620".

### D182 CLMA — CELA accessible-format collection + DAISY
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Clarington Library, Museums & Archives (municipal library board) as the local
     registration point for **CELA**, a national service. Second witness: the **Municipality of
     Clarington's** own accessibility page links CLMA's four branches, and CLMA's page reciprocally
     links "Municipality of Clarington Accessibility" — mutual first-party linkage between two
     governmental bodies. PASS.
  2. *URLs* — `cplma.ca/about-us/accessibility/` **200, 94,845 bytes**, full prose read. Single
     typed URL, and it is the parent. PASS.
  3. *Catchment* — the row's field is **EMPTY**. It is **Municipality of Clarington** for the local
     sign-up and facilities (Bowmanville, Courtice, Newcastle, Orono branches); the CELA collection
     itself is national and reached through any participating public library card. Fill it.
  4. *Population* — the row quotes only "print disability"; **the page publishes the actual
     three-part eligibility test**, which is much more usable — see What moved. PASS.
  5. *Contact* — the row's field is **EMPTY**. The page carries **905-623-7322 ext. 2712**
     (Information/Member Services), **ext. 2701** and a named officer, **Ted Paulsen, Manager,
     Business Operations & Fundraising**, for alternate formats, and `hello@cplma.ca`. Fill them.
     ⚠ Read the labels: 2712 is the service desk, 2701 is the alternate-formats officer — they are
     not interchangeable.
  6. *Currency* — **weaker than the row implies.** The newest dated artifacts the page carries are
     a **Multi-Year Accessibility Plan 2021–2025** (its window has now ended) and a **2023
     Accessibility Compliance Report**. The page also says *"We'll be expanding our Accessible
     Collection **soon**"* — undated. Live page, current staff, but no 2026 artifact. Downgrade
     currency to medium and note it; the row's `currency_evidence` field was **EMPTY** anyway.
- **What moved:**
  - **The eligibility test is published in full and the row does not carry it.** Verbatim: access
    is for people *"unable to read conventional print due to a disability"*, being — *"**Learning
    disability**: an impairment relating to comprehension of print · **Physical disability**: the
    inability to hold or manipulate a book · **Visual disability**: severe or total impairment of
    sight or the inability to focus or move one's eyes."* **The learning-disability route is the
    one families never know about** and it is first in the list.
  - **The sign-up route is missing from the row:** *"Sign up for CELA service **with your public
    library card** through CELA's website, or contact Clarington Library, Museums and Archives for
    assistance."* A library card first, then CELA.
  - **The delivery modes are missing, and one of them removes the technology barrier entirely:**
    download to a computer/tablet/phone; download to a **DAISY player over wi-fi with no computer
    at all**; or **audio CDs or braille mailed directly to the home**. Also 50 newspapers and 150
    magazines, not only books.
  - **Six physical accommodations at the branches, none in the row**, and several are unusual
    enough to be worth a family's trip: **charging stations for scooters and powered wheelchairs**
    (Bowmanville and Newcastle) · **hearing loops at all service points**, transmitting to hearing
    aids and cochlear implants · **priority computer stations at all locations with high-contrast
    keyboards and adaptive mice with adjustable tremor settings, button delays and click timers**
    · lowered service-desk sections at Bowmanville, Courtice and Newcastle · **rollator walkers
    available to borrow on site** · a passenger elevator with **Braille and audio announcements**
    at the multi-storey Bowmanville branch.
  - **A second collection the row misses:** the **Decodables / Accessible Reading Collection**,
    aimed explicitly at *"students with **dyslexia** (or any reader in early stages of literacy)"*.
  - **Alternate formats on request** for the library's own documents, via the named manager.
  - **Language Services with ASL**, delivered in partnership with the Municipality — the same
    240-language system noted under D018, surfaced again here.
  - **Service-disruption channel worth carrying:** cancellations are posted to the home page, news
    feed, web calendar and social media, and can be checked by calling **905-623-7322 ext. 2712**.
- **Catchment, per municipality:** Municipality of Clarington (Bowmanville, Courtice, Newcastle,
  Orono). CELA itself is national.
- **Dated facts:** the Multi-Year Accessibility Plan **2021–2025** has now run out; phrase as "the
  library's published accessibility plan covered 2021–2025 and a successor was not posted as of
  August 2026", not as a current plan. The collection expansion is promised "soon" with no date —
  do not present it as available.

### D134 Fetal Alcohol Syndrome Diagnostic Clinic — Lakeridge Health
- **VERDICT:** SHIP — right as written. Saying so explicitly, because a clean pass is the
  surprising outcome and an accurate count matters more than a flattering one. Every published
  value in this row (catchment, ages, cost, route, contact, currency) reproduces exactly against
  the live page; nothing in it is wrong and nothing material is missing. The items under *What
  moved* are additions I made from the PARENT page, not corrections to the row.
- **Six tests:**
  1. *Entity* — Lakeridge Health, a public hospital corporation. First-party clinic page plus the
     corporation's presence in FY2024-25 Public Accounts. PASS.
  2. *URLs* — child `lh.ca/our-services/kids-care/fetal-alcohol-syndrome-diagnostic-clinic/`
     **200, 117,348 bytes**, and parent `/our-services/kids-care/` **200, 139,288 bytes** —
     **both checked individually**, which the row only claimed for the child. PASS.
  3. *Catchment* — quoted verbatim and confirmed: *"Child or youth resides in **Scarborough,
     Durham Region, Haliburton County and City of Kawartha Lakes, Northumberland County, or
     Peterborough**."* Six areas, not one region. PASS.
  4. *Population* — birth to 18, multidisciplinary FASD assessment. In scope. PASS.
  5. *Contact* — **905-576-8711 ext. 33798**, fax **905-721-4857**, **fasd@lh.ca** — all three read
     off the clinic page's own Contact block today, with the label "Fax **Referrals** to" correctly
     attached. PASS.
  6. *Currency* — live named extension, live clinic mailbox, current **Ocean e-Referral** route,
     and the site carries an **Annual Report 2025/2026**. PASS.
- **What moved:**
  - **NOTHING IN THE ROW MOVED — and that is the finding.** Every quoted string reproduces
    exactly against the live page: the multidisciplinary team list, the eligibility criteria, the
    six-area catchment, the walking directions from Hospital Court through the A-wing to the third
    floor PARC Clinic desk, "By appointment only", and the Ocean e-Referral route. This is one of
    the very few rows in the batch that was written accurately.
  - **The finder's ⚠ gating exclusion is REAL and correctly emphasised**, verbatim: *"Eligibility
    Criteria for assessment: **Clear confirmation of prenatal alcohol exposure**."* A child with
    every FASD feature and no confirmable maternal alcohol history is not eligible here — which is
    the situation of many adoptive, kinship and CAS-involved families. Keep that sentence in the
    row.
  - **The counterweight is equally real and equally important**, and the row already has it: *"We
    can also help connect you to the **FASD worker** in your community. The FASD worker program is
    available to **any family** with a child or youth with FASD, **or suspected of having FASD**."*
    **The worker has no prenatal-exposure requirement.** So the honest answer to a family without
    confirmable exposure is not "you cannot be helped" — it is "the diagnostic clinic will decline
    you, and the FASD worker will not." That pairing is the whole value of the row and it must
    survive into the shipped copy.
  - Additions: the parent Kids Care page shows the clinic's four siblings — **Feeding and
    Swallowing Clinic, Mental Health and Addiction, Paediatric Acute Referral Clinic, Paediatric
    Respiratory Clinic** — the whole Lakeridge paediatric front door in one place.
  - `cost` is stated as "none published (OHIP hospital clinic)" and that is the correct honest
    phrasing; the page publishes no fee.
- **Catchment, per municipality:** all eight Durham municipalities are inside "Durham Region" in
  the clinic's own words, so Brock, Scugog and Uxbridge are covered **by the source's own text**.
  ⚠ One caveat consistent with the Durham addendum: north-west Durham runs on **York-region**
  health infrastructure, so an Uxbridge family whose paediatrician sits with Oak Valley Health may
  be referred through a different pathway even though this clinic's catchment admits them. Say
  "you are eligible here"; do not say "this is where you will be sent."
- **Dated facts:** none with an effective date. Annual Report 2025/2026 is the currency anchor.

### D135 Feeding and Swallowing Clinic ("FUNN Clinic") — Lakeridge Health
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Lakeridge Health, Oshawa site. Listed on the hospital's own Kids Care parent.
     PASS.
  2. *URLs* — `lh.ca/our-services/kids-care/feeding-and-swallowing-clinic/` **200, 120,150 bytes**;
     parent Kids Care **200, 139,288**. Both checked. PASS.
  3. *Catchment* — *"serves children and youth in **Durham Region**, from birth to 16 years of
     age."* Region-wide as written by the hospital. PASS — with the northern note below.
  4. *Population* — in scope for dysphagia, aspiration risk and tube-to-oral transition; **out of
     scope for a large slice of the developmental-disability population** — see the exclusion.
     PASS with the limit stated.
  5. *Contact* — **905-576-8711 ext. 36390**, Lakeridge Health Oshawa **3A, Rm. 20A**, FUNN Clinic
     check-in desk, with published walking directions from the North entrance. Confirmed verbatim.
     PASS.
  6. *Currency* — live page, live named extension, live Referral Form and Questionnaire links in
     the More Information block. PASS.
- **What moved:**
  - **The row's `cost` field is EMPTY.** The page publishes no fee; it is an OHIP hospital clinic.
    Fill it the same way D134 is filled — "none published (OHIP hospital clinic)".
  - **The referral clauses the row compresses:** *"You will need a referral to be completed by your
    child's **doctor**"* — the clinic does not take self-referrals — and the referral form lives in
    the site-wide `our-services/referral-forms/` section, with a **separate questionnaire** the
    family fills in. Two documents, not one.
  - **The full referral-appropriate list is longer than the row's three items** and two of the
    extras will match families the row would otherwise turn away: *"Unable to meet nutrition needs
    resulting in **poor weight gain** due to oral dysfunction"*, *"Severe **gastroesophageal reflux
    disease (GERD)**, frequent spitting up"*, *"**Poor progress to age-appropriate textures**"* and
    *"**Noisy breathing or gurgly voice** before, during or after drinking and/or eating."*
  - **The finder's ⚠⚠ exclusion is verified verbatim and is correctly called the most important
    line on the page:** *"Lakeridge Health does not have clinical expertise to service
    **behavioural issues, mental health, or parent/child interaction difficulties** related to poor
    feeding/nutrition. For the sole purpose of nutrition/dietitian consultation or **picky eating**,
    the child should be referred to a community dietitian or their family doctor."* **The autistic
    child with severe food selectivity is explicitly out.** That is the exact population this
    project serves most, so the row must lead with the exclusion, not bury it — and it must name
    the alternative (community dietitian or family doctor) in the same breath, because "you are
    not eligible" without a next step is the failure mode.
  - **The age ceiling is 16, not 18** — the row flags this correctly and it is right; it is one
    year narrower than the FASD clinic on the same Kids Care page and two below the usual
    paediatric boundary. A 17-year-old with a G-tube has no Lakeridge paediatric feeding clinic.
  - The clinic performs **videofluoroscopic swallow studies** — a real diagnostic capability, not
    just assessment. Confirmed.
- **Catchment, per municipality:** "Durham Region" in the hospital's own words, so all eight
  municipalities including Brock, Scugog and Uxbridge. Same York-infrastructure caveat as D134:
  eligible everywhere, referred from wherever the child's doctor sits.
- **Dated facts:** none.

### D136 General Genetics Assessments (Adult and Pediatric) — Lakeridge Health
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Lakeridge Health Clinical Genetics, Oshawa Hospital. PASS.
  2. *URLs* — child `/our-services/genetics/general-genetics-assessments-adult-and-pediatric/`
     **200, 132,730 bytes**; **parent `/our-services/genetics/` 200, 137,060 bytes — which the row
     did not check and which turns out to carry the missing contact block**; contacts directory
     **200, 50,301 bytes**. All three checked separately. PASS.
  3. *Catchment* — **still not published**, on either the child or the parent. The row is right to
     flag it. Do not invent one; write "catchment not published — a referral is required, so the
     referring clinician's relationship to Lakeridge is the real gate."
  4. *Population* — paediatric indications *"**Intellectual disability, Global Developmental
     Delay, Autism Spectrum Disorder**; Birth differences, dysmorphology, poor growth; Family
     history of genetic disorder."* Squarely in scope, and the row is right that this is a
     little-known local front door to a developmental diagnosis. PASS.
  5. *Contact* — **⚠ the row's core caution is now RESOLVED, and it resolves the opposite way to
     what the row says.** The row records "no phone published on this page — recorded as a gap
     rather than guessed", which was honest and correct about the child page. **The parent page
     publishes it: "The Genetics Clinic can be reached at 905-433-2733."** Location:
     Lakeridge Health Oshawa Hospital, **second floor of the R. S. McLaughlin Durham Regional
     Cancer Centre (C wing)** — from the main lobby take the escalator to the second floor, turn
     left, continue into the Cancer Centre and follow the sign to Clinical Genetics. PASS after
     correction. **This is the clean illustration of test 2: the child page did not imply the
     parent, and the parent held the fact.**
  6. *Currency* — live page referencing the current GECKO resource and current Ontario referral
     practice; site-wide Annual Report 2025/2026. PASS.
- **What moved:**
  - **The phone number, per above — 905-433-2733.** The row shipped a gap where a fact existed one
    level up.
  - **The `cost` field is EMPTY and the answer is on the page, in two parts:** *"There is usually
    **no cost to you** for genetic testing arranged through our clinic"*, **but** *"For patients
    who do not meet criteria for OHIP-funded genetic testing, **self-pay options may be
    available**. Most self-pay genetic testing options are organized at **out-of-country
    laboratories** and are arranged by your primary care provider."* A family should be told both
    halves.
  - **Who may refer, which the row states only generically:** *"We require a referral from a
    **physician, midwife or nurse practitioner**."* Referral form **REFG0010**, or via the hospital
    EPIC system. **Nurse practitioners can refer** — that matters where a family has no family
    doctor.
  - **A protection worth telling families about, published on the page:** the federal **Genetic
    Non-Discrimination Act** protects someone who pursues genetic testing from insurance or
    employment discrimination. Families routinely refuse testing over exactly this fear.
  - **Appointments may be in-person or virtual (video or telephone)** — a real access fact for a
    family in Brock or Uxbridge, and the only thing on this page that speaks to northern reach.
  - **The finder's two hard gates are verified and both are refusal conditions:** *"Previous
    testing including blood work, metabolic screening, **microarray and fragile X** if indicated
    (**referrals without baseline testing will be declined**)"*, and the not-seen list — *"Ehlers
    Danlos (recommend referral to the **EDS clinic at UHN**); Hemochromatosis (hematology);
    Predictive testing for Alzheimer's (unless there is a known family variant); Metabolic
    conditions (including alpha-1-antitrypsin)."* The EDS routing-out to UHN is genuinely useful.
  - Two siblings exist in the same section and are separate services: **Prenatal Genetics** and
    **Hereditary Cancer Genetics**.
- **Catchment, per municipality:** not published. Referral-gated. Virtual appointments are offered,
  which is the only published fact bearing on whether a northern family can realistically use it.
- **Dated facts:** none.

### D159 DMHS Crisis Services — Durham Mental Health Services / Lakeridge Health
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Durham Mental Health Services, now within Lakeridge Health. Two witnesses: the
     hospital's own DMHS service page, and DMHS's listing as one of the **19 signatory
     organizations** of the Durham Ontario Health Team (D242). PASS.
  2. *URLs* — **⚠ this is the row's biggest defect and it is a live one.** The URL the register
     types, `lh.ca/our-services/mental-health-and-addictions/mental-health-crisis-support/`
     (**200, 54,813 bytes**), **does NOT contain the Crisis C.A.L.L. Line numbers at all** — I
     grepped its raw HTML: `666-0483` **0 hits**, `742-1890` **0 hits**, `C.A.L.L` **0 hits**,
     `Safe Bed` **0 hits**. It publishes only **Central Connect** (see below). The crisis numbers
     live on `lh.ca/our-services/mental-health-and-addictions/durham-mental-health-services/`
     (**200, 155,235 bytes**), which the register lost. **And the "Crisis Services" tile on the
     crisis-support page points at the CMS vendor hostname**
     `https://lh-016-ca.govstack.com/...#CrisisServices` — a staging/vendor domain leaked into
     production on a crisis page. It does resolve (**200, 159,298 bytes**), so it is not broken,
     but it must not be what we publish. I also probed
     `.../mental-health-crisis-support/crisis-services/` on the assumption it existed: **404
     (37,807-byte body — a body is not a status)**. **Type the `www.lh.ca` DMHS URL with the
     `#CrisisServices` anchor and nothing else.** PASS only after this repair.
  3. *Catchment* — *"Residents of **Durham Region 16 years of age and older**."* See the
     per-municipality note — the phone line and the physical services do not have the same reach.
  4. *Population* — **the row misses the single clause that puts this service squarely in our
     population.** DMHS's Specialized Community Support Services list: *"**Dual Diagnosis –
     individuals with a developmental disability and mental health problems**."* Also
     *"**Transitional Aged Youth** – youth between the ages of **16 – 24** who are newly diagnosed
     and/or new to the mental health system."* The row's disability hook quotes only the justice-
     involved Safe Beds, which is the narrowest hook on the page. PASS, on much better grounds
     than the row gives.
  5. *Contact* — **Crisis C.A.L.L. Line (Crisis Access Linkage Line) 905-666-0483 /
     1-800-742-1890 toll-free, 24/7** — confirmed verbatim on the DMHS page. PASS. ⚠ **Read the
     labels, because this page carries four different numbers for four different jobs and they are
     not interchangeable:** the C.A.L.L. Line is the **crisis** number; **Central Connect
     905-440-7534 / 1-833-392-7363, CentralConnectMHA@lh.ca** is the **intake/referral** number;
     **Distress Centre Durham 905-430-2522 / 1-800-452-0688** is a separate 24/7 volunteer-staffed
     line; and **905-439-0268 / cspencer@lh.ca** reaches one named outreach worker.
  6. *Currency* — sitemap `lastmod` 2025-09-24 / 2025-09-26 as the row records; live page today.
     PASS.
- **What moved:**
  - **The URL correction above** — the row as typed sends a family to a page that does not carry
    the crisis number.
  - **The Dual Diagnosis and Transitional Aged Youth streams** — added, per test 4.
  - **An entire caregiver-facing programme the row omits, and it is the most directly relevant
    thing on the page to this project: the DMHS Family Support Program**, *"services to the family
    caregivers of **ADULTS** with mental health issues"*, in five distinct forms:
    1. **Individual Support Meetings** with a family support worker — coaching, education,
       referrals, personalised system navigation. By appointment, **intake required via Central
       Connect**.
    2. **Family Peer Support Groups** — staff-facilitated, with an educational component; parents,
       spouses and siblings welcome. ⚠ *"Members are expected to commit to the **full 10-week
       cycle**"* — a real barrier that must be stated up front.
    3. **Family Empowerment Workshops** — standalone events; intake and registration required.
    4. **Family Education Nights** — **drop-in, no intake required**; speakers include
       psychiatrists, pharmacists, addictions counsellors, crisis intervention workers, court
       support workers, therapists and peer support specialists. **This is the no-barrier entry
       point** and should be the first thing a new caregiver is told about.
    5. **Suicide Survivors Groups** — for those whose loss occurred **at least three months ago**;
       two group types; intake and registration required.
    Eligibility: *"family caregivers in Durham Region **16 years of age or older**."*
  - **Indigenous Addiction and Mental Health Outreach** — a named worker, **Connie Spencer,
    905-439-0268, cspencer@lh.ca**, providing service navigation to self-identified First Nation,
    Métis and Inuit community members. Relevant to MSIFN families, and no other row in the batch
    carries an Indigenous-specific mental-health route.
  - **Distress Centre Durham** as a distinct organisation with its own 24/7 line, whose volunteers
    do *"suicide risk assessment"* and *"emergency intervention"*. Separate from DMHS; the row
    treats DMHS as the only crisis option.
  - Confirmed as written: 24/7, free and confidential; **Crisis Mobile Service runs Mon–Fri only**;
    Crisis Beds for short-term stays; and Mental Health Safe Beds as an alternative to
    incarceration or hospitalisation for justice-involved people.
- **Catchment, per municipality:** ⚠ **Do not write this row as flatly region-wide.** The **phone
  line** is genuinely region-wide — it is toll-free and 24/7, which reaches Brock, Scugog and
  Uxbridge by construction. The **mobile crisis team, the crisis beds and the Safe Beds are
  physical services and the page publishes nothing about their northern reach**, and the mobile
  team runs weekdays only. Per the Durham addendum this is exactly the "true in Oshawa, false in
  Brock" shape. Write: "the line reaches all of Durham; whether a mobile visit can reach North
  Durham is not published — ask when you call."
- **Dated facts:** none with an effective date. The 10-week group commitment is a duration, not a
  deadline, and reads true in any window.

### D242 Durham Ontario Health Team
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — the Durham OHT, a Ministry-of-Health-designated Ontario Health Team. Two
     witnesses: Lakeridge Health's page about it, and **the OHT's own live site `doht.ca`**, which
     the finder explicitly did not probe and which I did. PASS.
  2. *URLs* — `lh.ca/about-us/durham-ontario-health-team/` **200, 66,139 bytes**; **`doht.ca`
     200, 17,827 bytes** (`www.doht.ca` redirects to the apex). ⚠ I also probed the plausible
     `durhamoht.ca`: **DNS does not resolve** — a guessed domain, and exactly the trap the brief
     names. Only `doht.ca` is real. PASS.
  3. *Catchment* — Durham Region-wide, and this claim survives the northern test on its own
     membership: **Brock Community Health Centre**, **North Durham Family Health Team** and
     **Medical Associates of Port Perry** are three of the 19 signatories, all northern. That is
     first-party northern evidence, not an Oshawa extrapolation.
  4. *Population* — indirect, as the row says. The partner list is the value.
  5. *Contact* — **Lisa Kitchen, Director, Durham OHT, submissions@doht.ca** — confirmed verbatim.
     ⚠ Read the label: `submissions@` is a partnership-submissions mailbox, not a patient intake
     line. Do **not** publish it as a way for a family to get help. PASS with that caveat.
  6. *Currency* — sitemap `lastmod` 2025-09-16; *"Please continue to watch this page for updates"*.
     Medium currency; the OHT's own site is the fresher surface. PASS.
- **What moved:**
  - **⚠ The finder's central judgement is WRONG, and correcting it is the point of this verdict.**
    The row says the OHT is *"not itself a family-facing programme"* and is useful *"mainly as a
    validated provider list."* **`doht.ca` is substantially family-facing.** Its own navigation
    carries **Community Resources · Cancer Resources · COPD Community Exercise Clinic · Durham OHT
    at Home · Elder Care Navigation · External Navigation Supports · Family Supports · Navigation
    Services · Mental Health and Addictions Services · Travel Medicine**, plus a **Durham Care
    Compass**, and the site says in its own words that it is for *"a patient looking for local
    health services."* Several of those — Family Supports, Navigation Services, External Navigation
    Supports, Durham OHT at Home — are candidate rows in their own right and none are in this pool.
    **Recommend a follow-up sweep of `doht.ca`.**
  - **A second live site the row does not mention:** **`pcndurham.ca`** — Primary Care Network
    Durham, the clinician-facing half. Not family-facing; record it so it is not re-discovered.
  - **A dated fact the row omits:** *"The Ministry of Health announced the province's first OHTs in
    **December 2020**. The Durham OHT was among this group."*
  - **A naming drift worth catching:** the signatory list still reads **"Grandview Children's
    Centre"**, while the organisation itself now brands as **Grandview Kids** (see D261, D206,
    D298, D236). Same body, two names in circulation — carry the alias so a family searching either
    name lands in the right place.
  - The **19-signatory list is confirmed verbatim**, name for name, and the *"more than 70
    health-care partners"* figure with it.
  - `ages` and `cost` fields are EMPTY and should stay empty-by-design here — this is a
    partnership, not a programme. Say so explicitly rather than leaving blanks that read as
    unknowns.
- **Catchment, per municipality:** Durham Region-wide, with named northern members (Brock CHC,
  North Durham FHT, Medical Associates of Port Perry). Safe to state region-wide.
- **Dated facts:** first OHTs announced **December 2020**, Durham among them — a founding date, so
  it reads true in any window. Do not phrase the partner list as fixed; it is a signatory roster
  that changes.

### D261 Grandview Kids Preschool Speech and Language Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Grandview Kids (formerly Grandview Children's Centre), Durham's only Children's
     Treatment Centre, founded 1953, a non-profit. Two independent witnesses beyond its own site:
     it is one of the **19 signatory organizations of the Durham OHT** (D242, on Lakeridge's
     domain), and the programme is *"one of **30 preschool speech and language initiatives funded
     by Ontario's Ministry of Children, Community and Social Services**"* — a provincial
     designation. PASS, strongly.
  2. *URLs* — four checked individually: `/services-programs/speech-language-pathology/` **200,
     426,246 bytes**; `/refer/` **200, 421,866**; `/services-programs/speech-language-pathology/aac/`
     **200, 447,673**; the WP REST enumeration `/wp-json/wp/v2/pages?search=speech` **200,
     185,876**. PASS.
  3. *Catchment* — *"**Geographic Criteria: Children living in Durham Region**"* plus lead-agency
     designation. See the per-municipality note. PASS.
  4. *Population* — *"Diagnostic Criteria: Concerns with potential delays in expressive and/or
     receptive communication skills"* — **no diagnosis required**, which is the point. PASS.
  5. *Contact* — **905-728-1673 confirmed, and the row is missing the number that matters most for
     this area: the toll-free line 1-800-304-6180.** Both are published on `/refer/` as the
     **Service Navigation team**. PASS after correction.
  6. *Currency* — WP `modified` timestamps (referral page 2026-06-25, AAC 2026-01-08), plus a
     **future-dated referral deadline of 1 March 2027** on the live page today. PASS.
- **What moved:**
  - **The toll-free number `1-800-304-6180` is absent from the row.** For a family in Brock or
    Uxbridge this is not a nicety — it is the difference between a long-distance call and a free
    one, and it is the published route into Service Navigation.
  - **The referral page routes by WHO is referring**, and the row does not carry it: the form asks
    *"Who is submitting the referral?"* — **Parent/Caregiver · Myself · Physician/Healthcare
    Provider · School Staff (School-Based Rehabilitation)**. The "Myself" option means a **youth
    can self-refer**, which is not the same thing as a parent self-referring.
  - **The full intervention menu is missing.** After assessment the SLP proposes one of: **Parent
    Workshops** (led by an SLP or Communicative Disorders Assistant); **Hanen-based Workshops** —
    adapted *It Takes Two to Talk* and *More Than Words*, delivered as **2.5–3 hour adult-only
    virtual sessions** plus personalised home plans and individual coaching; **Parent-Child
    Groups**; and **Individual Coaching**. And: *"Depending on the child's age and communication
    needs, they may be eligible for a **reassessment in six months**."*
  - **What the assessment actually is**, which families always ask: parent/caregiver reporting,
    observation and interaction through play, and formal assessment tools *"if appropriate"* —
    then results explained and goals set at the end of the same appointment or a follow-up.
  - **The model is caregiver-coaching, not direct child therapy**, and the page says so plainly:
    *"Grandview Kids focuses on **coaching parents and caregivers** to learn strategies."* A family
    expecting weekly one-to-one speech therapy for their child will be surprised, and the row does
    not warn them.
  - Confirmed verbatim: the lead-agency sentence, the 30-initiative MCCSS funding line, all three
    eligibility criteria, the *"self-referral… no medical referral is required"* clause, the eight
    target areas, and the 1-in-10 framing.
  - The row's ⚠ on **Purchased Services** is a real and important flag — Grandview runs a separate
    **paid** line, and the site's own service menu lists "Purchased Services" alongside the funded
    programmes. A family must be told which door they are being sent through. Keep the flag.
- **Catchment, per municipality:** region-wide, and **this is one of the few region-wide claims in
  the batch that passes the northern test on published evidence**: Grandview delivers from six
  sites including **Port Perry/Scugog (S.A. Cawker P.S., 16200 Old Simcoe Rd)** — a physical
  northern site, not an Oshawa extrapolation — plus Ajax HQ (1461 Harwood Ave N), Oshawa (590
  Rossland Rd W), Bowmanville/Clarington (222 King St E) and Whitby (Abilities Centre, 1 Jim
  Flaherty St). ⚠ **Brock and Uxbridge still have no Grandview site**; the toll-free line and
  virtual delivery are what reach them, and that is what the row should say.
- **Dated facts:** ⚠ these are birth-cohort rules and they expire.
  - *"We are accepting referrals to the Preschool Speech and Language Program for children **born
    in 2023 or later**. The deadline to refer if your child is born in 2023 is **1 March 2027**."*
    That date is **in the future** — phrase as **"if your child was born in 2023, you must refer by
    1 March 2027; children born 2024 or later are accepted now"**, never "the deadline was".
  - The same page carries two more, and the row does not: **Occupational Therapy** and
    **Physiotherapy** referrals for children **born in 2022 or later**, both with a **1 March 2027**
    deadline for the 2022 cohort. If the row is shipped without these, a family referring for
    speech will not know their OT/PT window is also running.

### D206 Ontario Autism Program — Durham (OAP-D) caregiver-mediated early years programs
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — a named four-party partnership. Two independent witnesses, exactly as the row
     claims and I confirm both: Grandview's own page (*"The Ontario Autism Program, Durham (OAP-D)
     partnership provides caregiver-mediated programs through **Grandview Kids, Lake Ridge
     Community Support Services, and The Regional Municipality of Durham**"*) and durham.ca. PASS.
  2. *URLs* — `grandviewkids.ca/caregiver-mediated-programs/` **200, 460,935 bytes**, full prose
     read. The row's second URL ("durham.ca special-concerns page") **was not typed** — ingest
     loss; it needs to be recovered before ship. PASS on what was typed.
  3. *Catchment* — Durham Region; delivery sites named per programme. PASS with the note below.
  4. *Population* — children with autism **12 to 48 months**. In scope, narrow window. PASS.
  5. *Contact* — the row's `contact` field is **EMPTY**. Use Grandview Service Navigation
     **905-728-1673 / 1-800-304-6180**; entry is via the provincial **AccessOAP** portal. Fill it.
  6. *Currency* — *"We are currently accepting registrations"* on the live page; comparison-chart
     asset named `2026-06_Ontario-Autism-Program…`. PASS.
- **What moved:**
  - **⚠ The row's headline restriction is stated too harshly and the difference is a year of a
    child's life.** The row says *"Children may only participate in one of the three."* The page
    says: *"Children may only participate in one of these programs **per fiscal year (April to
    March)**"* and *"You will be invited to participate in these programs **once per fiscal year**.
    For each participation, you will need to **submit a new referral**."* So it is one programme
    **per year**, repeatable — not one programme ever. A family told the row's version would not
    re-apply.
  - **A family is not locked into Durham**, and the page says so: *"**Wait times vary across
    provincial providers.** Click here to identify other provincial providers if you wish to pursue
    other options."* That is a genuine escape hatch for a family facing a Durham waitlist and it is
    not in the row.
  - **The three programmes are materially different and the row gives only ages.** Verified from
    the page:
    - **Social ABCs** — provider **Grandview Kids**; **12–42 months at the start**; adult-only
      workshops **virtual**, coaching virtual or in person at **Ajax, Dwyer (Oshawa) or
      Bowmanville**; **7 weeks** (baseline week + 6-week intervention); **6 weekly 90-minute
      adult group sessions plus 9 individual 60-minute parent-child coaching sessions**. Based on
      Pivotal Response Treatment. ⚠ **A published precondition the row omits:** *"Children should
      be able to **move (walk, crawl, reach) towards preferred items** or activities and to **hear
      others speaking**."* A child with severe motor impairment or unaddressed hearing loss does
      not fit this one.
    - **Project ImPACT** — provider **Lake Ridge Community Support Services** (see D099);
      **12–48 months**; individual and group coaching; **virtual or in-person in the home or
      clinic**; **12 weeks**, one 60–90 minute visit per week. ⚠ *"Project ImPACT **does not
      include SLP/OT services** or services directly targeting the **reduction of interfering
      behaviours**."*
    - **The PLAY Project** — provider **The Regional Municipality of Durham: Children's
      Developmental and Behavioural Supports**, in consultation with Grandview Kids; **12–48
      months**; individual; **6 months**, roughly two 60–90 minute visits a month; virtual or
      in-person in the home or community. ⚠ **A catchment restriction inside a region-wide row:**
      *"**In-home visits are offered to caregivers with a Durham Region postal code, only**."*
  - Confirmed as written: the MCCSS-invitation gate via **AccessOAP** (*"The Province of Ontario
    will invite families directly via your Access OAP Portal"*), and that a family cannot
    self-register.
- **Catchment, per municipality:** Durham Region. **The three programmes reach the north
  differently and the row must not flatten this.** Social ABCs' in-person coaching is only at Ajax,
  Dwyer and Bowmanville — **no northern site**, so a Brock, Scugog or Uxbridge family does the
  workshops virtually and travels for coaching. Project ImPACT and The PLAY Project offer in-home
  delivery, and PLAY explicitly requires a Durham postal code — so those two are the ones that
  actually reach North Durham.
- **Dated facts:** the participation cycle is the **fiscal year, April to March** — phrase as "one
  programme per April-to-March year, and you can be invited again next year", which reads true
  whenever it is read. The chart asset is dated 2026-06; treat the programme specs as current as
  of that month.

### D298 Grandview Anesthesia Procedure (GAP) Clinic
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Grandview Kids with Lakeridge Health. Two first-party releases plus the service's
     presence in Grandview's own live Medical Services navigation ("Grandview Anesthesia Procedure
     (GAP) Clinic" sits between "Complex Care Program" and "Hypertonia Clinic"), which is
     independent of the news posts. PASS.
  2. *URLs* — `grandviewkids.ca/gapclinic-announcement/` **200, 447,144 bytes**; the April 2025
     announcement **200, 452,290 bytes**. Both checked individually. PASS.
  3. *Catchment* — `catchment` field is **EMPTY**. It is **Grandview Kids clients** — i.e. Durham
     Region children already attending the CTC — with the clinic physically at the **Ajax**
     headquarters. That is the honest catchment and it should be written as a *client-status* gate,
     not a geographic one.
  4. *Population* — as launched: children and youth receiving **botulinum toxin (Botox) injections
     for spasticity or dystonia from conditions such as cerebral palsy**. In scope. PASS.
  5. *Contact* — `contact` field is **EMPTY** and no clinic-specific number is published. Route via
     Grandview Kids Service Navigation **905-728-1673 / 1-800-304-6180**. Lakeridge Health
     Foundation (donations only, not intake) is 905-433-4339. ⚠ Do not publish the Foundation
     number as a way in.
  6. *Currency* — a dated first-party launch release and the older announcement edited in place to
     read *"is now OPEN!"*. PASS.
- **What moved:**
  - **The row says the referral route is "not published" — it IS published, in the launch release
    the row itself cites.** Verbatim: *"The GAP Clinic will operate **once per month**. Clients
    must attend an **assessment with a Lakeridge Health anesthesiologist** to determine whether care
    in the GAP Clinic is right for their needs."* Combined with *"for **Grandview Kids clients**"*,
    the route is: be a Grandview Kids client → your developmental paediatrician refers → you attend
    an anesthesiologist assessment → if approved, a monthly slot. The row's `route` field marks
    this "not published", which understates what a family can be told. **This is the row's most
    consequential correction.**
  - **The alternative pathway is published and still exists** — *"Before the GAP Clinic was
    introduced, Grandview Kids clients requiring anesthesia for Botox injections were referred to
    **Lakeridge Health Oshawa and treated in an operating room**."* A child who does not qualify for
    the GAP Clinic is not left with nothing.
  - **⚠ The two releases describe DIFFERENT scopes and the row's caution is right to insist on the
    narrower one.** The **April 2025 announcement** describes an intended scope of *"blood work,
    injections, ear and nose care, routine exams and more"* for children *"with autism, cerebral
    palsy and other developmental and physical disabilities"* — and includes a parent's story about
    an **ingrown toenail** removal after being *"turned away from three Greater Toronto Area
    hospitals."* The **May 2026 launch release** says only Botox for spasticity/dystonia. **Publish
    the launched scope; record the announced scope as an aspiration.** A family sent for blood work
    on the strength of the 2025 post will be turned away.
  - **The row's `cost` reasoning is right to refuse to assert.** Neither release states a fee. Say
     "no fee is published; it is delivered by hospital anesthesia staff inside a CTC" — do not
     assert OHIP.
  - **Location precision the row lacks:** *"Located within the **Medical Services area** at
    Grandview Kids' Ajax-based headquarters, **The Jerry Coughlan Building**."*
  - **The clinical lead is named** — **Dr. Carolyn Hunt, Medical Director and Executive Lead,
    Medical Services** — which is a useful anchor for a referring clinician.
  - The **$1 million Lakeridge Health Foundation campaign** funded the equipment (including the
    anesthesia gas machine); a **$50,000 community match** was offered by two named donors. Funding
    detail, not family-facing.
  - **A leads set surfaced while verifying this row**, from Grandview's own service navigation, and
    none of these are in the batch: **ASD Diagnostic Hub · Complex Care Program · Hypertonia
    Clinic · Infant Hearing Program · Orthopaedic Clinic · Preschool Outreach Program · Service
    Navigation · SmartStart Hub (Parents / Partners) · Social Work · Therapeutic Recreation ·
    Behaviour Services · OAP Core Clinical Services · Ability Acceptance Program · Grandview
    School.** Worth a follow-up sweep.
- **Catchment, per municipality:** Grandview Kids clients across Durham; the clinic itself is in
  **Ajax**, so a Brock or Uxbridge family travels the full length of the region for a monthly
  sedation appointment. Say the travel out loud.
- **Dated facts:**
  - **The opening date is 6 May 2026** (*"Starting on May 6"*), from the May 2026 release —
    **not** the 11 April 2025 announcement, which was edited in place afterwards to add the "is
    now OPEN!" banner. The row's warning about this is correct and I confirm the edit-in-place.
    Phrase as **"opened 6 May 2026 and is running monthly"** — it is in the past and still true.
  - *"The GAP Clinic will operate **once per month**"* — a cadence, not a date; reads true in any
    window.

### D123 "The durable finding inside that article"
- **VERDICT:** REJECT as a candidate row — fold the substance into the Durham area note instead
- **Six tests:** not applicable; there is no entity to test. `catchment`, `disability_hook`,
  `ages`, `cost`, `route`, `urls`, `contact` and `currency_evidence` are **all empty**, and the
  `name` is a heading fragment, not a name.
- **What moved:**
  - **The register row is corrupt in a specific, diagnosable way**: its `rationale` has been
    assembled from **two unrelated findings** — the Region's poverty-reduction grant to non-profits
    *and* the GAP Clinic — with two different finders' confidence notes concatenated. It is an
    extractor artifact, not a candidate. **The GAP Clinic half is already carried properly as
    D298**; naming the other id per the brief's duplicate rule.
  - **The underlying finding is real and worth keeping, but it is not a resource.** Opening the
    finder file (`05_news.md`) shows what it actually was: journalistic corroboration of the
    north-Durham service gap, quoted — *"There is, however, **not much programming in Uxbridge**"*
    — together with the post-school transition cliff (*"the transition after high school -
    typically around age 20 - can be challenging"*, *"a real lack of support"*, and a parent on her
    26-year-old daughter: *"it's been really hard to find something where she can have meaningful
    days"*).
  - **That is context, not a service a family can be sent to**, so it fails the six-test bar by
    construction — and it should be preserved as an area note, because it independently
    corroborates the Durham addendum's northern-thinness rule from outside our own sweep.
  - **The finder's own exclusion should be honoured:** the article's Community Living Ontario
    waitlist figures (18,200 → ~28,200 since 2017, from a 2021 publication) are **second-hand and
    five years old — do not carry them.** I did not verify them and they should not be shipped.
- **Catchment, per municipality:** n/a.
- **Dated facts:** n/a.
- **If REJECT:** the evidence is the row itself — no entity, no URL, no contact, a fragmentary
  name, and a rationale spliced from two other rows. Nothing about the service landscape is being
  refuted; one row is being recognised as an extraction artifact.

### D236 ⚑ Durham recreation-funding crosswalk (Grandview Kids, "Recreation Funding Handout TR H #10")
- **VERDICT:** SHIP-THIN — as a routing artifact with an explicit staleness warning, never as a
  source of figures
- **Six tests:**
  1. *Entity* — Grandview Kids, publishing a therapeutic-recreation handout. PASS.
  2. *URLs* — `grandviewkids.ca/wp-content/uploads/Recreation-Funding-Info-Sheet-Final-Edit.pdf`
     **200, 335,616 bytes**, 7 pages, pypdf-extracted (7 malformed-object warnings, text intact).
     PASS. ⚠ **Every application URL printed inside the PDF is a dead CMS path** — `ajax.ca/en/play-and-discover/…​.aspx`, `oshawa.ca/things-to-do/…​.asp`,
     `pickering.ca/en/living/FinancialAssistance.aspx` — all from the previous generation of those
     sites. The document's own links do not work.
  3. *Catchment* — all eight Durham municipalities by construction. PASS.
  4. *Population* — mixed: some routes are disability-keyed (RAMP, Clarington MAP, Access 2), most
     are income-keyed. PASS.
  5. *Contact* — a full per-municipality contact table, treated as **leads** — see below.
  6. *Currency* — **FAILS, and the finder called it correctly.** Three independent staleness
     markers I confirmed in the extracted text: it cites **CERB** as a live Jumpstart eligibility
     route (CERB ended in 2020); it prints the **2016** LICO table as its income reference; and its
     footer carries Grandview's **former address, "600 Townline Road South, Oshawa, ON L1H 7K6"**,
     not the current Ajax HQ. A fourth: the Uxbridge staff email uses the **retired
     `town.uxbridge.on.ca`** domain. The media-library date of 2026-01-26 is an **upload record,
     not a revision date**. **Every figure in it is a lead, not a value.**
- **What moved:**
  - **The row is empty of everything except the URL** — `catchment`, `disability_hook`, `ages`,
    `cost`, `route`, `contact` and `currency_evidence` are all blank. What follows is what the
    document actually contains, read today.
  - **⚠ THE STRUCTURAL FINDING, and it is exactly what the Durham addendum asks for: BROCK HAS NO
    JUMPSTART CONTACT OF ITS OWN — IT IS SERVED BY SCUGOG.** The document's per-municipality
    Jumpstart table reads: *Ajax → Boys and Girls Club of South West Durham · **Brock → Township of
    Scugog, Tanya Budgen, 905-985-8698 ext. 101** · Clarington → Municipality of Clarington ·
    Oshawa → Boys and Girls Club of Durham · Pickering → City of Pickering · **Scugog → Township of
    Scugog, Tanya Budgen, same number** · Uxbridge → Township of Uxbridge · Whitby → Town of
    Whitby.* Two municipalities, one contact. **That is a durable structural fact about northern
    Durham even though the named individual may have moved on**, and it survives the document's
    staleness because the delegation pattern is what matters. The main Scugog number
    **905-985-8698** is independently confirmed live on Scugog's own recreation page (D033).
  - **It independently corroborates RAMP — the programme I found via Oshawa policy SRV-14-01 under
    D028 — and adds a fact neither the policy nor the application form carries:** *"**A caregiver
    may accompany participants for supportive purposes at no additional cost.** Caregivers who wish
    to fully participate in programs or actively use facilities are required to pay applicable
    fees."* Free support-person admission is a first-order fact for this project's users. It also
    describes the professional-reference route in more usable language than the form does: *"two
    professional references who can verify that you have a permanent disability, that the
    disability **restricts you from performing activities within the range considered normal**, and
    that the disability **cannot be eliminated by the use of a technical aid**."*
  - **A Clarington disability programme surfaces here under a third name.** The PDF calls it
    **"Membership Access Program (MAP)"** — *"Youth and adults living with a permanent disability;
    **16–17 years old for 20% discount; 18+ receive 'senior' rates**"*. Clarington's live site today
    calls the same thing the **Inclusion Membership Discount** (D028). **Two names, one programme,
    and the discount structure is only published in the stale PDF.** Verify the current rates with
    Clarington before shipping any number.
  - **Whitby's Access Program, with figures the live pages do not give:** *"children ages **0 to
    14** … up to a maximum of **$125 per fall, winter or spring session**, and **$225 per summer
    session**; participants **ages 14 and up** … up to **$150 per session**"*, at **100% or 50%
    coverage** depending where you fall against LICO, *"Values are updated each year in
    **February**."* Leads, not values.
  - **Clarington's Fee Assistance Program is quoted as "a $300 credit per person"** — the live
    Clarington page publishes no amount at all, so this is a lead worth chasing with
    `subsidy@clarington.net` / 905-623-3379.
  - **Access 2 Card, modelled properly** — *"support person (parent/PSW/caregiver) can attend
    venue/activity for **free or reduced cost**; **child pays full admission** based on their
    age"*, with a named venue list (Flying Squirrel, Sky Zone Whitby, Reptilia, CNE, Cineplex,
    Landmark, Rainbow, Imagine Cinemas, Pickering Museum, Chestnut Hill Developments Recreation
    Complex, AGO, Ripley's, CN Tower, Casa Loma, Ontario Science Centre, ROM, Toronto Zoo) and
    contacts **access2card.ca · access2card@easterseals.ca · 416-932-8382 · 1-877-376-6362**. The
    "child pays full price, the support person is free" structure is the part families get wrong.
  - **The per-municipality subsidy contact table**, all leads: Ajax 905-619-2529 x7247 · Oshawa
    905-436-3311 · Whitby 905-655-2893 / subsidy@whitby.ca · Pickering Sharon Milton
    905-420-4620 ext. 3601 / smilton@pickering.ca · Clarington Katelyn Aucoin 905-623-5728 ext.
    2590 / kaucoin@clarington.net · **Scugog Craig Belfry 905-985-8698 ext. 102 /
    cbelfry@scugog.ca** · **Uxbridge Amanda Ferraro 905-852-9181 ext. 400 /
    aferraro@town.uxbridge.on.ca** (dead domain — the Township is now `uxbridge.ca`; the main
    number 905-852-9181 IS confirmed live on the Township's tax page).
    ⚠ **Note: Whitby 905-655-2893 here vs the 905-655-2010 the D002 finder attributed to Whitby's
    recreation subsidy line. Two different numbers, neither confirmed on a live Whitby page.**
    Send both to `notes/phone_ledger.md`; publish neither until dialled.
  - **KidSport Ontario**, which appears nowhere else in the batch: 18 and under, financial barrier
    (proof of income, no official cut-off, endorsement letters accepted), programme must run **8
    weeks** and belong to a provincial sport organisation (**camps not accepted**), **up to $250**,
    must apply **60 days before the start date**, *"does not reimburse by personal cheque —
    applications must be granted **prior** to purchasing equipment or paying fees."*
- **Catchment, per municipality:** all eight, by design — this is the batch's only document that
  attempts a per-municipality crosswalk, which is why it is worth keeping despite its age.
- **Dated facts:** ⚠ **the whole document is a dated fact.** Ship it as: **"Grandview Kids
  publishes a per-municipality recreation-funding handout; the copy currently on their site is
  several years old — it still lists CERB and the 2016 income table — so use it to learn WHICH
  programme to ask about, and get every dollar figure and phone number from the municipality
  itself."** Never quote a figure from it as current.

### D089 WindReach Farm
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — **registry-grade, and better than the row claims.** WindReach Farm publishes its own
     **CRA Registered Charitable Business Number: 13454 2497 RR0001** in its site footer. Second
     and third independent witnesses: the healthline record (id 166229) and the **Durham Community
     Foundation's published 2025 para-sport grantee list** (D233), which names *"WindReach Farm –
     expand para sport activities including cycling, archery, bocce, and yoga."* PASS.
  2. *URLs* — `windreachfarm.org` **200, 142,541 bytes** (⚠ `https://www.windreachfarm.org/` and
     the apex both resolve; `https://www.windreachfarm.org/programs/` **404**, so do not type a
     `/programs/` path). Healthline record **LOADED-OK**. PASS.
  3. *Catchment* — sited at **312 Townline Rd, Ashburn (Whitby)**; the index says "Durham Region".
     The farm's own site publishes **no catchment**, so "Durham Region" is the index's word, not
     the operator's. Record it that way.
  4. *Population* — *"individuals of all abilities"*, *"therapeutic programs and services"* using
     *"an accessible farm environment"*, *"with full accessibility at the forefront"*. In scope.
     PASS.
  5. *Contact* — **905-655-5827 confirmed on the farm's own site.** ⚠ **Email correction:** the
     site publishes **`information@windreachfarm.org`**, not `info@`. Get that wrong and the
     family's message bounces. PASS after correction.
  6. *Currency* — the row calls the index stamp *"June 8, 2026"* **WEAK** and is right to; but I
     can strengthen it independently: WindReach appears in **Durham Community Foundation's 2025
     grantee list** and its own site is running a current lottery/ticket campaign. Upgrade from
     WEAK to adequate.
- **What moved:**
  - **The email address** — `information@`, not `info@`.
  - **The programme list is the index's, not the farm's.** The five programmes the row quotes
    (*Acres of Fun summer camp · day visitor program · homespun wool program · Learning-4-Life
    Adult Day program · overnight accommodations*) come from the healthline record. The farm's own
    homepage does not enumerate them. **Ship them attributed to the index and re-confirm by phone
    before telling a family a specific programme runs** — the row's `route` ("registration forms or
    application forms as needed") and `cost` ("fees vary depending on program") are both index
    boilerplate, not operator prose, and neither can be acted on.
  - **A first-party programme fact the index does not have**, from D233's grantee list: WindReach
    runs **cycling, archery, bocce and yoga** as para-sport activities, grant-funded in 2025.
  - **`ages` is under-specified.** The row says "not restricted"; the honest statement is that the
    *farm* publishes no age policy and the index implies camp = children, Learning-4-Life = adults.
  - **Corroboration collapses to one backend.** The healthline record id `166229` is 6 digits —
    the **Ontario Health atHome healthline family**, the same backend as D204, D095 and D251. Four
    rows in this batch rest on that one index. It is strong for existence and catchment and **weak
    for currency**, exactly as test 6 says.
- **Catchment, per municipality:** physically in **Ashburn, Whitby**. "Durham Region" is the
  index's claim; the farm publishes none. ⚠ Under the Durham addendum, **do not write this as
  region-wide** — Ashburn is in south-central Durham and a Brock or Uxbridge family is travelling.
- **Dated facts:** none published. The index stamp (June 2026) is a review date, not a programme
  date.

### D204 Community Living Oshawa/Clarington (+ 5 child programs)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Community Living Oshawa/Clarington, a charity. Own site confirms identity, mission
     and head office. Second witness: the healthline records (ids 50460–50466). PASS.
  2. *URLs* — `communitylivingoc.ca` **200, 86,136 bytes** (⚠ **use `www.` — the bare apex
     `https://communitylivingoc.ca/` returned an empty body on repeated tries, and
     `/programs-services/` is a **404**). The six healthline record ids were not typed as full
     URLs in the register — they are bare `?id=` fragments and must be expanded before ship. PASS
     after repair.
  3. *Catchment* — Oshawa and Clarington (Bowmanville/Courtice). ⚠ The index says "Durham Region";
     **the agency's own name says otherwise, and so does its sibling structure** — Durham has at
     least three separate Community Living bodies (Oshawa/Clarington; **Community Living Ajax,
     Pickering, Whitby (CLAPW)**; **Community Living Durham North**, which is the Uxbridge/Port
     Perry one, per the DDSB guide at D154). **Write Oshawa/Clarington only.** This is a textbook
     "true in Oshawa, false in Brock" row and the index's "Durham Region" label is the trap.
  4. *Population* — *"adults and children with developmental disabilities"*; the agency's own
     mission line confirms *"people with developmental disabilities and their families"*. PASS.
  5. *Contact* — **905-576-3011**, **info@communitylivingoc.ca**, **39 Wellington Ave East,
     Oshawa** — all three confirmed on the agency's own site today, matching the index. Foundations
     **905-576-3261**, The Wellness Centre, 947 Adelaide Ave E, Oshawa; The Clarington Project
     **905-623-4179** — these come from the index only. PASS.
  6. *Currency* — all six index records stamped *"July 7, 2026"*; the agency site is live. The row
     calls this WEAK and consistent, which is the right reading — a same-day bulk review of six
     records is one act of maintenance, not six.
- **What moved:**
  - **The catchment, per above — the most consequential change on this row.**
  - **`route` is wrong as a general statement.** The row gives *"Contact Developmental Services
    Ontario at 1-855-277-2121"* as the route. DSO is the gate for **adult** developmental services
    and for the funded residential/respite streams; it is **not** the route to every listed
    programme, and the agency's own general line is 905-576-3011. Give both and say which is which.
  - **Foundations Services for Young Adults deserves its own row and its wait must be published
    with it.** The index: *"Planning and support for young adults with a developmental disability
    between the ages of **18-30** to ensure successful transition from school to community life"*;
    eligibility *"Must have an **intellectual disability** and be between 18 - 30 years of age"*;
    **wait "6 - 12 months"**. The row is right that this is the clearest transition-to-adulthood
    asset in Durham — and a 6-to-12-month wait is the fact that changes what a family does today.
  - **The respite programme's cost is unpublished and the row should say so plainly** — *"Contact
    office for fee schedule"* means a family cannot compare it to anything.
  - **The programme detail is all index-sourced.** The agency's own site is thin (1,989 characters
    of prose on the homepage) and its `/programs-services/` path 404s. **Every sub-programme
    description in this row rests on one backend** (healthline ids 50460–50466, 5 digits =
    Ontario Health atHome). Flag it as single-witness for service detail even though the
    organisation itself is doubly witnessed.
- **Catchment, per municipality:** **Oshawa and Clarington only.** Ajax/Pickering/Whitby →
  **CLAPW**. Uxbridge/Scugog (and by extension north Durham) → **Community Living Durham North**.
  Brock is not covered by any of the three on the evidence I have.
- **Dated facts:** the 6–12 month Foundations wait is a duration, not a date — phrase as "expect
  six months to a year from referral", which reads true whenever it is read.

### D099 Lake Ridge Community Support Services (LRCSS)
- **VERDICT:** SHIP-WITH-CORRECTION — and the row is far thinner than the organisation is
- **Six tests:**
  1. *Entity* — LRCSS, a charity. ⚠ **The row's disambiguation warning is correct and important:
     "Lake Ridge" (two words) Community Support Services is a completely different body from
     "Lakeridge" (one word) Health.** Two independent witnesses beyond its own site: it is a named
     **OAP-D delivery partner on Grandview Kids' own page** (D206) and a **Durham OHT context**
     partner. PASS.
  2. *URLs* — `http://www.lrcss.com/` **200, 111,384 bytes**, full prose read. Note the row types
     **`http://`**; the site serves on both, but store `https://www.lrcss.com/`. PASS.
  3. *Catchment* — "Serving Durham Region" per the index. See the northern note. PASS.
  4. *Population* — *"Individualized, quality, behavioural services for children, youth and adults
     with **autism and intellectual disabilities**"* — **from LRCSS's own site**, which is broader
     and better evidenced than the row's Grandview one-liner. PASS.
  5. *Contact* — **905-666-9688** and **lrcss@lrcss.com**, from the agency's own site. The row's
     `contact` field is **EMPTY**. Fill it. Also on the site: AccessOAP **1-833-425-2445** /
     info@AccessOAP.ca, DSO **1-855-277-2121**, OAP **oap@ontario.ca**, **1-888-444-4530**.
     ⚠ Read the labels — only 905-666-9688 reaches LRCSS.
  6. *Currency* — **strong, and the row has none.** The site advertises a **12 September 2026**
     family event at the Abilities Centre (a future-dated first-party artifact) and a live
     `#ABAforAll` campaign. PASS.
- **What moved:**
  - **The row is a stub and the agency runs a large, specific group-programme catalogue.** The
    finder's own note admits it read only the index name plus Grandview's one-line description.
    From LRCSS's own site today, the programme set includes: a **12-week group on emotional
    regulation, self-advocacy and healthy relationships**; a **6-week puberty guide for girls**; a
    **12-week play-based social-skills group**; a **9-week programme on developing and navigating
    healthy romantic relationships**; a community-outings social-skills group for children; a
    **12-week social-skills group for building friendships and confidence**; a **12-week teen
    group blending in-session lessons with outings for communication and independence**; an
    **11-week programme helping children "crack the code" of emotions and friendships**; and a
    **9-week group on safe and secure internet usage**. Plus **LEAP (Learn, Explore & Play)** with
    a virtual information session for parents, **free tools and resources for OAP-registered
    caregivers**, and an *"Understanding Autism: Thriving Through the Medical and Social
    Perspectives"* workshop for parents and caregivers.
    **The relationships, puberty and internet-safety groups are the rarest items here** — almost
    nothing else in the Durham landscape addresses sexuality, puberty or online safety for autistic
    and intellectually disabled young people, and this row currently hides all of it.
  - **`cost` and `route` are EMPTY.** The OAP streams are provincially funded; the group programmes'
    fees are not published on the pages I read. Say "fees not published — ask" rather than leaving
    blanks.
  - **The OAP-D role is confirmed first-party from the other side**: Grandview's own page names
    LRCSS as the **Project ImPACT** provider, 12–48 months, 12 weeks, in-home or clinic (D206).
- **Catchment, per municipality:** "Durham Region" per the index and LRCSS's own "across Durham"
  framing. ⚠ **No northern site or northern delivery statement is published**, and its named event
  venue is the Abilities Centre in **Whitby**. Project ImPACT's in-home option is what actually
  reaches Brock, Scugog and Uxbridge. Do not assert northern group-programme delivery.
- **Dated facts:** the **12 September 2026** family event is **in the future** — phrase as "an
  event is scheduled for 12 September 2026", and expect it to need retiring after that date.

### D095 Rapha Residential and Community Living (RaphaRCL)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — **the domain in the register was WRONG in my first probe and that is worth
     recording**: `raphar.ca` **does not resolve (DNS failure)**; the real domain is
     **`rapharcl.com`**, which returns **200, 269,741 bytes**. The row does type `www.rapharcl.com`
     correctly; the near-miss is a warning for anyone abbreviating it. Legal name on the site:
     **Rapha Residential and Community Living Inc.** Second witness: healthline record 224358. PASS,
     thinly — I found **no CRA charity number, no incorporation record** on the site, and it
     presents as an **Inc.**, i.e. likely a for-profit operator, not a charity.
  2. *URLs* — `rapharcl.com` **200**. Only the homepage was typed and only the homepage exists in
     any depth. PASS.
  3. *Catchment* — the index says *"Ontario East"*, the site says **Oshawa**. Two different
     answers. For a **four-room group home** the site's answer is the real one: it is a residence
     at **661 Olive Ave, Oshawa**, and residency is placement-based, not catchment-based.
  4. *Population* — *"Vulnerable youth and youth with developmental disabilities"* (index);
     the site says *"youth and young individuals"*, *"staff model group home"*, *"foster home /
     Youth Fostering"*, with *"Residential care, Educational Support, Life Skills Development"*.
     **The site's own framing is child-welfare-shaped (fostering, URS), not developmental-services-
     shaped** — the developmental-disability half of the description comes from the index, not the
     operator. Say so.
  5. *Contact* — **(647) 460-9908** and **info@rapharcl.com**, confirmed on the site, matching the
     index. Address 661 Olive Ave, Oshawa L1H 2R9. PASS.
  6. *Currency* — **the weak leg, and it is weak.** The index stamp is *"September 3, 2025"* —
     nearly a year old and the second-oldest in the sweep. The site carries **no dated artifact at
     all**: no news, no annual report, no year in the footer. Live site, undated. **`low` on
     currency is why this is SHIP-THIN, not SHIP.**
- **What moved:**
  - **The row's ⚠ "Not Wheelchair Accessible" flag is correct to carry and must be carried** — for
    a residential placement that is a disqualifying fact for many families, and it comes from the
    index record.
  - **The population framing needs splitting.** Operator prose = youth care, fostering, transition
    to independent living. Index prose = *"youth with developmental disabilities"*. Only the index
    makes the developmental-disability claim. **Do not present this as a developmental-services
    residence on one index record's word.**
  - **`cost` is "not published" and stays that way** — the site publishes no fee, and a group-home
    placement is normally funded by a placing agency rather than paid by a family, which is itself
    the useful thing to say.
  - **The route is placement-shaped:** *"Community services referral and self-referral. Assessment
    provided to create a care plan"* — index prose again.
  - **Corroboration collapses to one backend** (healthline id 224358, 6 digits) plus the operator's
    own marketing site. No third party, no registry.
- **Catchment, per municipality:** a single residence in **Oshawa**. Not a Durham-wide service and
  must not be written as one; the index's "Ontario East" describes referral reach, not service.
- **Dated facts:** none published — which is the problem. Re-verify by phone before this ships to
  anyone.

### D144 Sarah's Place
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Sarah's Place, a day programme / learning centre. **Two independent witnesses, one
     of them governmental**: its own site, and the **Durham District School Board's 2024 Life
     Beyond High School Event Guide**, which lists it under **COMMUNITY SUPPORTS → Whitby**, page 4
     — I confirmed that placement myself in the guide's own table of contents. A school board
     curating it into a transition directory is a real second witness. PASS.
  2. *URLs* — `sarahsplace.ca` **200, 394,817 bytes**; `/contact` **200, 267,531 bytes**. ⚠ **The
     finder's method note is now out of date and worth correcting for the next verifier**: the site
     is Wix and the finder had to route through `r.jina.ai`. A plain `curl` with a **complete
     browser header set over HTTP/1.1** reads both pages directly. The `r.jina.ai` proxy itself
     now returns **403** — do not rely on it. PASS.
  3. *Catchment* — the row calls this **open** and it is **still open**. The site prints no
     catchment. The only geographic evidence is the DDSB guide's **Whitby** heading. Write "based
     in Whitby; no catchment published."
  4. *Population* — **partially closed today.** The site's own title is *"Sarah's Place | **Learning
     Centre for Adults with All Exceptionalities**"* and the body says *"a supportive and inclusive
     day program **for adults** with all exceptionalities."* So **ages ≥ 18 is now published**,
     which the row records as "not published on-site". Upper bound still unpublished. PASS.
  5. *Contact* — **(905) 556-1632** and **info@sarahsplace.ca** confirmed on both the homepage and
     the contact page, matching the DDSB guide. **A second, named address the row lacks:
     `kim@sarahsplace.ca`** — the leader named in the site's own testimonial ("the staff at Sarah's
     Place are wonderful and **Kim** is amazing"). ⚠ Read the label: `kim@` is published as a
     **donation** address for the Ashley's Legacy fund, not as an intake address. Publish `info@`
     for intake. PASS.
  6. *Currency* — **upgraded from MEDIUM.** The homepage banner today reads *"Join us for our
     Annual Golf Tournament – **Friday, August 21st**!"* — that was **yesterday** (today is
     2026-08-22). A dated first-party artifact from the last 24 hours is the strongest currency
     evidence available. PASS.
- **What moved:**
  - **Ages: "adults" is published after all** — in the site's own title and lead paragraph. The
    row's "not published on-site" is wrong.
  - **Currency: a dated banner from yesterday**, replacing the row's "no dated first-party
    artefact was captured."
  - **A programme the row does not mention, and it is directly relevant to this project's users:
    Ashley's Legacy for Life** — *"a dedicated fund to support **families in crisis and families in
    need** within our community… providing them with vital resources and support"*, established in
    honour of Ashley Lynn Legault. **A hardship fund attached to a day programme is a real
    benefit** and no other row in the batch carries one. Its terms, amounts and application route
    are **not published** — that is the gap to chase.
  - **`cost` remains genuinely unpublished** and the row is right to say so. For a day programme
    that is the single most decision-relevant missing fact; chase it by phone.
  - **The finder's `r.jina.ai` dependency is removable** — see test 2.
  - `catchment` and `ages` upper bound stay open; **that is why this is SHIP-WITH-CORRECTION and
    not SHIP**, and both gaps should be tracked rather than guessed.
- **Catchment, per municipality:** based in **Whitby** (DDSB's classification). No published
  service area. Do not assert Durham-wide.
- **Dated facts:** the golf tournament of **21 August 2026 has now passed** — if any copy quotes
  it, phrase as "their annual golf tournament runs each August", never "join us Friday 21 August".

### D142 Sawubona Africentric Circle of Support
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — **fully corroborated, governmental second witness.** I read the DDSB SEAC page
     today and **"Sawubona Africentric Circle of Support" appears verbatim in the Current
     Associations list**, alongside Association for Bright Children, Autism Ontario – Durham
     Chapter, Durham Down Syndrome Association, Easter Seals Ontario, Learning Disabilities
     Association of Durham Region and Ontario Parents of Visually Impaired Children. A school
     board's statutory advisory committee roster is as good a second witness as this tier gets.
     PASS.
  2. *URLs* — `sawubonaacs.org` **200, 236,590 bytes**; `/mission-vision` **200, 222,331 bytes**;
     `ddsb.ca/about-ddsb/special-education-advisory-committee/` **200, 110,471 bytes**. All three
     checked. ⚠ Same method correction as D144: **a full browser header set over HTTP/1.1 reads
     this Wix site directly** — `r.jina.ai` is no longer needed and now 403s. PASS.
  3. *Catchment* — **the row asks the verifier to close this, and I can close it, board-attested:**
     DDSB SEAC's published requirements state *"Associations must have provincial context and
     **operate locally within Durham Region supporting families**"*, and *"Nominated
     representatives… must **reside in Durham Region** and be a public school elector."* **Durham
     Region catchment is confirmed by the Board's own eligibility rule, not by the organisation.**
     The org's own site still says only *"families of African descent"*. Record both.
  4. *Population* — in scope and explicitly unbounded: *"raising Black children or supporting **a
     sibling of any age** with a disability"*, *"a child or adult with a disability"*. PASS.
  5. *Contact* — `info@sawubonaacs.org`, confirmed. **No phone published — confirmed by regex over
     the full page text, zero phone numbers.** ⚠ **CORRECTION: the row's "SEAC rep Jenny
     McLaughlin" is NOT on the live DDSB page.** The page names **Eva Kyriakides (SEAC Chair,
     bill.eva.k@rogers.com)** and **Tara Culley (Vice-Chair, SEAC@ddsa.ca)** and lists no
     per-association representatives at all. **Do not publish the name Jenny McLaughlin off this
     evidence.** PASS after correction.
  6. *Currency* — seated on the live 2026 SEAC roster; the site carries a live funders panel and
     translation into **AM/AR/ES/FR/SO/SW/TI/YO**. PASS.
- **What moved:**
  - **The catchment is now closed, board-attested** (test 3).
  - **The cost inference is now confirmed, not inferred:** DDSB's by-law text, verbatim — *"As per
    the DDSB SEAC by-laws, **associations must be no fee for services**. For profit or fee-based
    organizations are not eligible to have membership."* The row reached this by inference; it is
    now a quoted rule. **Free at the point of use.**
  - **The named SEAC rep is unverified — remove it** (test 5).
  - **Founders are named on the site and the row does not have them:** **Clovis and Sherron
    Grant**, *"parents of 2 adult children, one of whom has special needs"* — Sherron is an
    educator. Founder-parents are a trust signal for the family this row serves.
  - **The organisation's original name should be carried as an alias**, because families will
    search for it: the **Black Parents of Children and Adults with a Disability Support Group
    (BPSG)**, created **November 2020**.
  - **The name's meaning is published and is worth keeping in the copy** — *"Sawubona… is a Zulu
    greeting that means '**I see you**'"* — and the site prints the pronunciation.
  - **⚠ A much larger find sits behind this row and no row in the batch carries it: the DDSB SEAC
    itself is a free, region-wide, open-to-the-public caregiver access point.** *"All parents and
    interested members of the public can register to attend SEAC meetings. We meet at the **DDSB
    Education Centre, 400 Taunton Rd. E., Whitby at 6:30 p.m., the 1st Thursday of the month**"*,
    at least **ten times per school year**. Contacts: **Lauren Bliss, Superintendent of Education,
    905-666-6371**; nominations to **lisa.wry@ddsb.ca**. **And the six other seated associations
    are six more Durham disability parent organisations that this pool does not carry** —
    Association for Bright Children, Autism Ontario – Durham Chapter, Durham Down Syndrome
    Association of Durham Region, Easter Seals Ontario, Learning Disabilities Association of Durham
    Region, Ontario Parents of Visually Impaired Children. Recommend a follow-up sweep.
- **Catchment, per municipality:** Durham Region, board-attested. No municipality-level detail is
  published, and meetings of the parent SEAC are in **Whitby**.
- **Dated facts:** BPSG founded **November 2020** — a founding date, true in any window. SEAC
  meetings are the **1st Thursday of the month**, recurring; phrase as recurring, never as a single
  date.

### D154 DDSB "Life Beyond High School"
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Durham District School Board, a public school board. PASS.
  2. *URLs* — the guide PDF on the Board's CDN **200, 1,092,056 bytes**, 13 pages, pypdf-extracted
     and read. ⚠ **The row's other URL is the string "page as above" — the DDSB web page URL was
     lost in ingest entirely and must be recovered before ship.** PASS on the PDF only.
  3. *Catchment* — the row's field is **EMPTY**. It is the **DDSB's catchment, i.e. all of Durham
     Region**, and the guide is explicitly organised **by municipality**. Fill it.
  4. *Population* — the row's field is **EMPTY**. The guide is a **post-secondary transition
     directory for students with disabilities** — its sections are Government/Regional Supports,
     Community Supports, Employment Supports, Education Supports, Family Supports and Health
     Supports. In scope, and squarely on the transition cliff. Fill it.
  5. *Contact* — the row's field is **EMPTY**. Route via DDSB Inclusive Student Services; the SEAC
     page (D142) gives **Lauren Bliss, Superintendent of Education, 905-666-6371** and
     **lisa.wry@ddsb.ca**. Fill it.
  6. *Currency* — the guide's own line, confirmed verbatim: *"This Event Guide includes general
     information from all the participating Community Partners that attended this year's Life
     Beyond High School Event, **on October 23rd, 2024**."* A hard date — and **an old one**, 22
     months before this pass. PASS as evidence of what it is; see Dated facts.
- **What moved:**
  - **Four empty fields filled** (catchment, disability hook, ages, contact), plus a missing URL
    flagged.
  - **The guide's real value is its per-municipality organisation, and the row does not mention
    it.** Its Community Supports section is grouped exactly the way a family needs:
    **Uxbridge/Port Perry** — *Community Living Durham North, Precious Minds*; **Whitby** —
    *Abilities Centre, Sarah's Place, Participation House Durham, Karis Disability Services,
    Sunrise Developmental Support Services, Nova's Ark, WindReach Farm*; **Ajax/Pickering** —
    *Community Living Ajax Pickering Whitby (CLAPW), Tania's Place, Progressive Life Centre, Global
    Community Development Network (GCDN), My Place*; **Oshawa** — *Community Living Oshawa
    Clarington (CLOC), Brodie Community & Residential Services, Kerry's Place, Tristan's Place*.
    **That the north gets exactly two named bodies and Whitby gets seven is itself the Durham
    addendum's finding, published by the school board.**
  - **The rest of the directory is a ready-made lead list** and much of it is not in this pool:
    Government/Regional — DSO, ODSP, **Passport Program**, Durham Region Transit, **Adult
    Protective Services**; Recreation/respite — LRCSS, **RespiteServices.com**, **Recreational
    Respite**, Phoenix Home Care, **Greater Durham Special Olympics**, **All Abilities Pickering
    Football Club**, **Inclusive Hoops**; Employment — **Melly's Workplace**, RWA/Kerry's Place,
    **META Employment Services**, YMCA of Greater Toronto; Education — **Durham College CICE
    Program**, **Fleming College CICE Program**, Durham College Academic Upgrading, **Transition
    Resource Guide for Students with Disabilities**; Family — **Grandview Kids Adolescent
    Transition Program**, **Durham Association for Family Resources & Support (DAFRS)**,
    **Resources for Exceptional Children & Youth (RFECY)**, **Partners for Planning (P4P)**;
    Health — Canadian Hearing Services, **CMHA Durham**, Durham Mental Health Services.
  - **The guide's own honest caveat must be carried, verbatim as the row says:** *"Please note,
    this is **not an exhaustive list** of all service providers and/or resources."*
  - The row's claim that the event is *"now replaced by an always-on web resource"* rests on the
    DDSB page whose URL was lost. **I could not verify that replacement.** Do not ship the
    "replaced by" claim until the page URL is recovered and read.
- **Catchment, per municipality:** all eight, and the guide is explicitly grouped into
  Uxbridge/Port Perry · Whitby · Ajax/Pickering · Oshawa (with an "Other" section).
- **Dated facts:** ⚠ **the guide is the 2024 edition, from an event on 23 October 2024.** Phrase as
  **"the most recent published Life Beyond High School guide covers the October 2024 event; the DDSB
  runs the event annually, so check for a newer edition"** — never as a current directory, and
  never quote a partner's details from it without re-checking.

### D246 Autism Registry — Durham Regional Police Service
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Durham Regional Police Service, a police service board. Governmental. PASS.
  2. *URLs* — child `drps.ca/online-services/online-reporting-and-registries/autism-registry/`
     **200, 60,834 bytes** (I confirm the finder's byte count exactly); parent
     `/online-reporting-and-registries/` **200**. **⚠ And I checked the DESTINATION, not just the
     status — see What moved.** PASS on the DRPS pages; **the registration destination is the
     problem.**
  3. *Catchment* — **all eight municipalities**, because DRPS polices the whole Region. This is the
     cleanest genuinely region-wide row in the batch: the catchment follows from the police
     service's jurisdiction, not from an inference off an Oshawa page. PASS.
  4. *Population* — *"an individual **with Autism**"*, confirmed verbatim. Diagnosis-keyed. PASS.
  5. *Contact* — non-emergency **1-888-579-1520** confirmed in the site header; DRPS HQ **605
     Rossland Rd E, Whitby, ON L1N 0B8**. ⚠ **The only email on the page is `webmaster@drps.ca`,
     and the page itself says in bold: "Please use this email for website feedback ONLY, NOT crime
     reporting."** Never publish it as a contact route — this is precisely the "read the label"
     failure. PASS.
  6. *Currency* — in the live `sitemap.xml`; sits in the current nav beside the CAMSafe and
     Security Camera registries. PASS.
- **What moved:**
  - **⚠ THE REGISTRATION ROUTE IS A THIRD-PARTY SYSTEM AND THE DEEP LINK DOES NOT LAND ON A FORM.**
    The *"Click here to register a person with autism"* button points at
    **`https://www.coplogic.ca/dors/startreport/118182700`** — the **LexisNexis Desk Officer
    Reporting System**, not a DRPS form. Following it **redirects to a generic, session-initialised
    `…/dors/en/startreport;jsessionid=…` page of 942 bytes** whose entire body is a JavaScript
    redirect keyed to the browser's screen width. So: the route leaves the police domain, lands on
    a vendor system, and cannot be confirmed to reach an autism-specific form without a real
    browser. **Ship it as "you register through a third-party police e-reporting system
    (coplogic.ca); expect to be handed off, and call 1-888-579-1520 press 0 if the form does not
    load."**
  - **⚠ AND THE VULNERABLE PERSON REGISTRY BUTTON POINTS AT THE IDENTICAL URL.** I read both raw
    pages: `/autism-registry/` and `/vulnerable-person-registry/` both link to
    `coplogic.ca/dors/startreport/**118182700**` — the same report id. Either the two registries
    share one intake form, or one page's button is a copy-paste error. **Both readings matter to a
    family and DRPS should be asked which it is.**
  - **A SECOND, BROADER REGISTRY THE ROW DOES NOT MENTION AND ARGUABLY SHOULD LEAD WITH: the DRPS
    Vulnerable Person Registry** (**200, 10,410 bytes**), verbatim: *"This registry will ensure a
    **photo and descriptive information** is on file, allowing police to immediately coordinate
    search efforts and commence searching **should the person go missing**. This service will
    **compliment any registration done with the Alzheimer's Society or the Medic Alert
    Program**."* **For a wandering-risk family this is the more useful of the two**, it is not
    autism-gated, and it explicitly stacks with Alzheimer Society and MedicAlert registration
    rather than replacing it. It belongs in Layer 1 as its own row.
  - **The two registries do different jobs and the row should say so:** the Autism Registry is
    about **how to interact** with the person (communicating, attending the residence, handling an
    emergency); the Vulnerable Person Registry is about **finding them if they go missing**.
  - **The fee reasoning is right and should be kept as written.** The row says *"no fee is stated
    anywhere on the page"* and instructs "state 'no fee published', not 'free'". I re-read the full
    60,834-byte body: **no fee text of any kind.** Given the wave's two paid-vendor registries at
    $129.99/yr and $60/yr, that discipline is correct — but note the practical point: **this is a
    police service's own registry, and a police service does not sell registrations.**
  - `ages` and `cost` fields are empty; fill `ages` as "not stated" and `cost` as "no fee
    published".
- **Catchment, per municipality:** **all eight — Ajax, Brock, Clarington, Oshawa, Pickering,
  Scugog, Uxbridge, Whitby.** DRPS is the police service for the entire Region, so this claim needs
  no northern-township corroboration; jurisdiction supplies it.
- **Dated facts:** none.

### D251 Parkinson Canada — Durham Region
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — Parkinson Canada, a national charity. Two witnesses: the healthline record (id
     161028) and the charity's own live site. PASS for the national body; **see test 3 for the
     Durham grouping.**
  2. *URLs* — healthline record **200, 19,513 bytes**, full record read.
     **⚠ The row's path-move finding is CONFIRMED first-hand:** `parkinson.ca/support-groups/`
     **200 but redirects to `parkinson.ca/resources/support-groups/`** — my fetch of the old path
     recorded `url_effective = https://www.parkinson.ca/resources/support-groups/`. **Store the
     destination.** PASS.
  3. *Catchment* — record's *"Area Served: **Durham Region**"* confirmed verbatim, and it lists the
     sibling groupings (Durham Region · Brighton · Haliburton · Northumberland · Peterborough ·
     Kawartha Lakes). ⚠ **No meeting town, address or time is published anywhere** — not on the
     record, not on parkinson.ca. So "Durham Region" is a service-area label with no located
     service behind it. **Under the Durham addendum this cannot be written as reaching Brock,
     Scugog or Uxbridge.**
  4. *Population* — *"For people living with Parkinson's disease and their **carepartners**"*, and
     the row's key sentence is confirmed verbatim: *"Some groups are subject specific (**young
     onset**, newly diagnosed and care partners) while others are more general."* **Young onset is
     what puts a body usually read as seniors-facing inside the 0–65 bound**, and the reasoning is
     sound. ⚠ Small drift worth carrying: **parkinson.ca's own current page says "early onset"**
     where the healthline record says "young onset". Same thing, two labels — carry both so a
     search on either finds it. PASS.
  5. *Contact* — **1-888-664-1974** and **support@parkinson.ca** confirmed on **both** the record
     and parkinson.ca ("Toll free support line: 1-888-664-1974 **Mon. to Fri. 9 a.m. to 4 p.m.
     ET**"). Admin address c/o Parkinson Canada, 4211 Yonge St, Suite 316, Toronto M2P 2A9;
     *"Wheelchair Accessible"*; **Karen Lee, President and CEO, ceo@parkinson.ca**.
     ⚠ **Read the labels — parkinson.ca also publishes 1-888-664-1973 and 1-800-565-3000 on the
     same page.** Only **1-888-664-1974** is the support line. Publish that one and nothing else.
     PASS.
  6. *Currency* — **improved on the row, but still the weak leg.** The record carries its own
     review date: *"This information was **last completely updated on April 17, 2026**"*, footer
     *"© 2026, **Ontario Health atHome**"*. So it is a four-month-old registry review, not an
     undated one. **But a registry is strong for existence and weak for currency, and there is
     still no dated first-party artifact for the Durham grouping.** `low` on the located service is
     why this ships THIN.
- **What moved:**
  - **The redirect is confirmed and the destination path must be stored** (test 2).
  - **The review date April 17, 2026 is new evidence the row did not have** — it partially answers
    the finder's "verifier must confirm the group still meets", but only partially: a directory
    reviewing its own record is not the group confirming it meets.
  - **"Young onset" vs "early onset" naming drift** — carry both.
  - **Two decoy phone numbers on the charity's own page** — carry only 1-888-664-1974.
  - **The route sentence is the row's most valuable content and it is confirmed verbatim:**
    *"Application: **Call for information or to connect with the current local volunteer contact
    for the support group**"* and *"Meetings: **Contact Parkinson Canada for both in-person and
    online support group listings**."* The local contact is a rotating volunteer and is
    deliberately unpublished — **a family cannot self-serve and must call.** Say that plainly
    rather than implying a listing exists.
  - *"Fees: **No fees**"* confirmed verbatim.
  - **Language detail worth keeping:** *"English * French * Chinese (Mandarin)"*, with *"French
    reception, programs, and publications"* — a genuine French-language route, and the only other
    one in this batch besides D252.
  - **Corroboration collapses to one backend for the Durham grouping.** The healthline record is
    the only source that says "Durham Region" at all; parkinson.ca's page describes a national
    network with no Durham entry I could read. **Fourth row in this batch resting on the Ontario
    Health atHome healthline backend** (with D089, D204, D095).
- **Catchment, per municipality:** "Durham Region" per the index. **No town, venue or time is
  published for any Durham group.** Write it as "Parkinson Canada says it runs groups in Durham
  Region; where and when is not published — call 1-888-664-1974 to be connected to the local
  volunteer." Do **not** assert northern access.
- **Dated facts:** the record's own *"last completely updated April 17, 2026"* — carry it as the
  freshness stamp, not as a service date. **Whether a Durham group is currently meeting is not
  settled** — see the final message.

### D266 Lions Foundation of Canada Dog Guides
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Lions Foundation of Canada Dog Guides, a national charity, Oakville. Two
     witnesses: its own site and the Central East Healthline record (id 13414) filing it under both
     Durham West and Durham North East. PASS.
  2. *URLs* — **⚠ this row is a live demonstration of test 2 and the finder handled it correctly.**
     `dogguides.com/get-a-dog-guide/` **200, 44,432 bytes** — the working page. `dogguides.com/`
     **200, 41,652 bytes**. **`dogguides.com/programs/` — 404, with a 24,033-byte body.** I
     re-confirmed the 404 independently; a fat body is not a status, exactly as the wave brief
     says. ⚠ Also note: **the apex serves an empty body over HTTP/2 with brotli and only yields
     content over HTTP/1.1** — an `https`-only, HTTP/2 check would have recorded this live national
     charity as dead. PASS.
  3. *Catchment* — **all of Canada**, so all eight Durham municipalities. Training is **residential
     in Oakville**, which is the real constraint. PASS.
  4. *Population* — **confirmed verbatim, all seven programmes with their published ages**, and
     they differ by programme: *Hearing* **16+** deaf or hard of hearing · *Seizure Response*
     **14+** with intractable epilepsy · *Service* **14+** with a physical or medical disability ·
     *Autism Assistance* **children ages 3–12** · *Diabetes Alert* **14+** with type 1 diabetes ·
     *Canine Vision* **14+** blind or visually impaired · *Facility Support* for professional
     agencies, not individuals. PASS.
  5. *Contact* — ⚠ **the row gives only a street address. The site publishes a phone: (905)
     842-2891.** Add it. Address **152 Wilson St, Oakville ON L6K 0G6** confirmed. PASS after
     correction.
  6. *Currency* — site footer **"© 2026 Lions Foundation of Canada Dog Guides"** — a current-year
     first-party date. PASS.
- **What moved:**
  - **The phone number, per test 5.**
  - **⚠ THE ROW'S OWN AGE CORRECTION IS CONFIRMED, AND IT MATTERS.** The earlier finder file
    recorded *"Seizure Response **10+**"*; the organisation's own current programme page says
    **"14 years or older"**. **Both sides quoted, and the live page wins: carry 14+.** A family
    told 10+ would apply for a 10-year-old and be refused.
  - **The Autism Assistance ceiling of 12 is the cruellest published fact in the batch and must be
    stated up front, not buried:** *"Autism Assistance Dog Guides assist **children (ages 3-12)**
    on the autism spectrum."* **A Durham parent of a 13-year-old autistic child cannot apply to
    that programme at all** — and, because Service and Seizure Response start at 14, a 13-year-old
    is in a **one-year gap where no Dog Guides programme is open to them**. Nobody has written that
    down and a family will hit it.
  - Confirmed as written: **free of charge**, residential training in Oakville, follow-up care
    provided, and the three-step route (*applicant's online application → an online application
    completed by a **physician** → wait list*), with waits *"often between 4 months – 1.5 years."*
    The physician-completed second application is the step families do not expect.
  - The row's framing of value is right and worth keeping: a placement worth tens of thousands of
    dollars, where **the family's only real cost is getting to and staying in Oakville**.
- **Catchment, per municipality:** national, therefore all eight — but the **service is delivered
  in Oakville**, so for a Brock or Uxbridge family this means residential training roughly 130 km
  away. Say the travel out loud rather than reporting "serves all of Durham."
- **Dated facts:** the wait of "4 months – 1.5 years" is a duration; phrase as a range from
  application, true in any window.

### D271 Community Care Durham — Community Food Box (Fresh Food Box)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Community Care Durham, a charity. Three witnesses: its own site, the Central East
     Healthline record (id 194634), and **its named membership in the Durham Ontario Health Team's
     19 signatories** (D242) — the third is independent of both the first two. PASS.
  2. *URLs* — **⚠ method correction, and it removes a dependency.** The row says the origin *"403s
     to curl (Cloudflare)"* and had to be read through `r.jina.ai`. **Today the origin loads
     directly: `communitycaredurham.on.ca/services/community-food-box/` returns 200, 47,446 bytes
     to a plain curl with a complete browser header set over HTTP/1.1** — and the `r.jina.ai`
     proxy the row depends on now returns **403** itself. **Retype the origin URL and drop the
     proxy.** Also live: `/services/` **200, 44,999**, `/` **200, 56,809**, and the Caredove intake
     `search.caredove.com/service/23904/request` **200, 22,373**. PASS.
  3. *Catchment* — **region-wide, and this one genuinely passes the northern test** on the
     operator's own words plus a physical northern office: *"**Available for all residents of
     Durham Region!**"*, with an office at **Port Perry/Scugog, 16100 Old Simcoe Rd, 905-985-2294**.
     Delivery is free region-wide. PASS.
  4. *Population* — **the row's conflict-handling is correct and I confirm both sides.** The
     operator's own page says **"Available for all residents of Durham Region!"** with no gate at
     all. The healthline record narrows it to *"Adults with needs related to aging or physical or
     mental health."* **Carry the operator's sentence for the food box; carry the index's as the
     agency-level population.** CCD's own framing of the agency is people **16 and over** and their
     caregivers. PASS.
  5. *Contact* — **1-888-255-6680** confirmed verbatim on the operator's page, twice.
     ⚠ **A second number appears on the same page — 905-668-6223 — which the row does not carry
     and which I could not label from the page.** Do not publish it until its label is known; send
     it to `notes/phone_ledger.md`. Office list confirmed as in the row. PASS.
  6. *Currency* — re-read live today; a current seasonal produce list and named current suppliers.
     PASS.
- **What moved:**
  - **The Cloudflare/proxy dependency is gone** (test 2) — the most useful change for whoever
    maintains this row, because a row that can only be read through a third-party proxy will
    silently rot when the proxy blocks.
  - **The second unlabelled phone number** (test 5).
  - **Everything else in the row reproduces exactly**, and it is one of the best-written rows in
    the batch. Confirmed verbatim: **Regular box $39.00 · Small box $25.00 · "There is no charge
    for delivery"**; delivered **every Friday** by CCD staff and volunteers or picked up at the
    **Whitby** location; **orders by Thursday at noon a week before delivery**; available
    **weekly, bi-weekly or as needed**; contents **1 dozen fresh eggs from White Feather Farms, 1
    litre of 1% Kawartha Dairy milk, 1 loaf of freshly baked whole wheat bread from Bun King (not
    in the Small Food Box)**, plus locally sourced seasonal produce.
  - **The route is confirmed as low-barrier and that is the point:** call **1-888-255-6680** or
    request a telephone intake through Caredove. **No referral required for the food box** — the
    Ontario Health atHome referral applies to CCD's adult day programme, not to food. The page's
    own line: *"Order a Food box by Thursday at noon for FREE delivery the following Friday."*
  - One small precision the row could add: the bread exclusion is the only difference the page
    publishes between the $39 and $25 boxes, so a family choosing on price is choosing bread.
- **Catchment, per municipality:** **all eight, delivered.** Pick-up is Whitby only. Offices:
  Pickering/Ajax (1420 Bayly St #6, 905-837-0896) · Whitby/Oshawa (20 Sunray St #1, 905-430-1506) ·
  Clarington (2440 Hwy 2 #1, inside Garnet B. Rickard Rec Complex, Bowmanville, 905-623-8210) ·
  **Port Perry/Scugog (16100 Old Simcoe Rd, 905-985-2294)**. ⚠ **Brock and Uxbridge have no CCD
  office**; they are served from Port Perry and by region-wide delivery. That is the honest
  northern statement.
- **Dated facts:** the order cycle is **Thursday noon → the following Friday**, recurring weekly.
  Phrase as a recurring cycle, never as a single date.

### D233 Durham Region Para Sport & Recreation Opportunities Fund (+ the Legacy Fund)
- **VERDICT:** SHIP-WITH-CORRECTION — as **routing knowledge**, not a family row, exactly as the
  finder recommends
- **Six tests:**
  1. *Entity* — Durham Community Foundation, **registered charity 898797931RR0001**, in partnership
     with the Region of Durham. Registry-grade. PASS.
  2. *URLs* — parent `durhamcommunityfoundation.ca/` **200, 76,246 bytes**; `/parasport/` **200,
     90,511**; `/parasport-application/` **200, 479,615**. All three checked individually.
     ⚠ All three returned **empty bodies over HTTP/2 with brotli** and only yielded content on an
     HTTP/1.1 retry — same trap as D266. PASS.
  3. *Catchment* — *"**Durham Region-based organizations supporting residents of Durham Region**"*,
     confirmed verbatim, and **the published grantee list evidences the north directly** — see
     below. PASS.
  4. *Population* — disability-scoped throughout: *"to support **parasport** activities, programs,
     equipment and events offered within the Region of Durham"*, with the criterion *"Application
     will **increase opportunities for participation in para or adapted sport** for residents of
     Durham Region."* PASS.
  5. *Contact* — **905-430-6507**, 2-157 Harwood Avenue North, Box 250, Ajax, Ontario L1Z 0B6.
     PASS.
  6. *Currency* — `wp-json` modified **2026-05-30**; a **2025** grantee list published; next
     application stream stated. PASS.
- **What moved:**
  - **The finder's central judgement is right and should be honoured: this is ORGANISATION-FACING.**
    Eligible applicants are *"Charitable organizations (non-profit organizations must partner with
    a registered charity)"*. **A family cannot apply.** Ship it as routing knowledge — "the
    programme your child uses may be funded from here; ask the programme, not the foundation."
  - **The grantee list is the actual asset, and it is northern-township evidence.** Confirmed
    verbatim from the live page: *Abilities Centre* (Eagles wheelchair basketball — latex-free
    basketballs and a youth wheelchair basketball tournament) · *Golf Canada* (equipment and coach
    training for First Tee) · *ParaSport Ontario* with **Pickering Pickleplex** (pilot Para
    Pickleball with paddles and sport wheelchairs) · **Precious Minds Support Services — the
    *Fitness Zone Gym Program*, "an accessible workout initiative for youth and adults with
    developmental disabilities, in partnership with **Curves, Uxbridge**"** · *WindReach Farm*
    (cycling, archery, bocce and yoga). Earlier round: *Abilities Centre* · *Durham College
    Athletics* (sitting volleyball equipment) · **J. Clarke Richardson Collegiate — a racing
    wheelchair for a Grade 9 student with cerebral palsy** · *Lacrossing Barriers* · *Precious
    Minds* (Fitness Zone **Swim** Program).
    **Precious Minds' Uxbridge gym partnership is a concrete, funded, named northern service** —
    and it corroborates the Durham addendum's statement that Precious Minds is the north's
    footprint. **Precious Minds is not a row in this batch and should be.**
  - **The two funds are different instruments and the row runs them together.** The **Opportunities
    Fund** is a *flow-through* fund (*"has already provided **$22,616.20** in grants since
    inception"*); the **Legacy Fund** is a *permanent endowment* *"to be invested by DCF with
    interest earned to be granted annually in perpetuity."* One spends, one endows.
  - The **$145,579 raised against a $60,230 target** is a fundraising figure, not a grant pool —
    do not let it read as money available to applicants.
  - The fund exists as *"a legacy of hosting the **Durham Region 2023 Ontario Parasport Games**"* —
    useful provenance.
- **Catchment, per municipality:** grants evidenced in **Whitby (Abilities Centre), Ashburn/Whitby
  (WindReach), Pickering (Pickleplex), Ajax (J. Clarke Richardson CI), Oshawa (Durham College) and
  Uxbridge (Precious Minds/Curves)**. **Six of eight; Brock and Scugog have no evidenced grant.**
  That is the honest per-municipality statement and it should not be rounded up to "all eight".
- **Dated facts:** ⚠ *"The application stream will open **September 1, 2026**."* That is **ten days
  from today** and **has not happened yet**. Phrase as **"the next application stream opens 1
  September 2026"** — and note it is a date organisations act on, not families.

### D252 Catholic Family Services of Durham / Services à la famille catholiques de Durham
- **VERDICT:** SHIP-WITH-CORRECTION — and the correction is severe
- **Six tests:**
  1. *Entity* — **strongly witnessed.** CRA charity **106880057RR0001**, published on the agency's
     own site *and* independently listed on CharityData and CanadaHelps. The FLSA designation under
     **O. Reg. 398/93** is independently corroborated (CanLII and vLex both carry the regulation and
     the wording matches the finder's quote — *"in respect of the programs carried out on behalf of
     the Ministry of Children, Community and Social Services"*). PASS.
  2. *URLs* — five checked individually: `cfsdurham.com/` **200, 9,242 bytes** · `/sitemap.xml`
     **200, 495 bytes** (⚠ **empty over HTTP/2+brotli; only yields on HTTP/1.1**) ·
     `/help/cfsd-services` **200, 8,410** · `/help/renewal-services` **200, 11,323** ·
     `/contact/renewal-contact-us` **200, 9,238**.
     ⚠ **`ontario.ca/laws/regulation/930398` is NOT readable by fetch** — it returns a **54,247-byte
     JavaScript shell with zero regulation text**, and CanLII's copy is behind **Cloudflare (403)**.
     So **I could not personally re-read item 25.1.** The designation is corroborated; the *item
     number* is not. Flag it for a browser check. PASS with that caveat.
  3. *Catchment* — **Oshawa** (main, 707 Simcoe St. S., L1H 4K5) and **Ajax** (250 Bayly Street
     West, Unit 22, L1S 3V4), serving Durham Region. Confirmed verbatim: *"We have two convenient
     locations to serve you – Ajax and Oshawa. Our Oshawa office is our main location."* PASS.
  4. *Population* — **the row's own framing is correct and must be preserved: this is a
     French-language-ACCESS row, not a disability-service row.** There is no disability-specific
     eligibility clause anywhere on the site. PASS on that basis and no other.
  5. *Contact* — confirmed: toll free **1-877-282-8932**, `info@cfsdurham.com`; Renewal
     Psychotherapy **Oshawa 905-725-3513** (fax 905-725-8377), **Ajax 905-428-1984**. ⚠ **A fourth
     number the row does not have appears on `/help/renewal-services`: 905-433-1551** — unlabelled;
     send to `notes/phone_ledger.md`, do not publish. PASS.
  6. *Currency* — live booking route, a 2025 news item, current consolidated regulation. PASS.
- **What moved:**
  - **⚠⚠ THE FRENCH-LANGUAGE CONTENT ON THE AGENCY'S OWN WEBSITE IS UNFINISHED PLACEHOLDER TEXT.**
    Every page I read carries this, verbatim, in the French slot: *"**C'est en francais dolor sit
    amet, élite sociétal du lorem. Vérité douce, avenir lorem sans souci.**"* — lorem-ipsum filler
    dressed as French. It appears on the homepage, `/help/cfsd-services`, `/help/renewal-services`
    and `/contact/renewal-contact-us`. **For a row whose entire value proposition is French-language
    access, this is the finding.** It does **not** refute the statutory designation — designation
    governs service delivery, not a website — and the site does carry one genuine French sentence
    (*"En cas d'urgence, composez le 911. Pour obtenir un soutien immédiat, communiquez avec une
    ligne d'aide 24 heures."*) plus *"Numéro d'organisme de bienfaisance : 106880057RR0001"*. But a
    francophone Durham caregiver who lands on `cfsdurham.com` **finds gibberish where the French
    should be**. Ship the row as: *"designated to serve you in French — but their website's French
    pages are unfinished, so ask for service in French by phone."*
  - **The three divisions are confirmed and the row under-uses them:** **Renewal Psychotherapy
    Durham** (individuals, couples, families), **Rose of Durham** (young parents), **Safety Network
    Durham** (*"helps survivors of gender-based violence access community supports with **just one
    call**"*). *"Each division has their own intake process, which can be found on their Getting
    Started page."*
  - **Operational facts the row lacks, and two of them are safety-relevant:**
    - *"If leaving a voicemail… let us know **if we can safely leave a message for you**. Be aware
      that when we return your call, our phone number will **not appear – our name and number are
      'private' or 'blocked'**."* A family expecting a callback will not recognise the number.
    - *"Your call will be returned **within 2 business days**."*
    - *"Email… should **never** be used as a way to handle a crisis. Personal information should not
      be shared over email."*
    - Booking is *"most easily scheduled through **OnCall Health**."*
  - **Two published routings-OUT the row does not carry**, and they save a wasted call: *"we do not
    offer marriage preparation or classes, but they are offered by **Catholic Family Services of
    Toronto**"* and *"We also do not offer **anger management** classes, but they are offered by
    either the **John Howard Society** or the **Salvation Army**."*
  - Confirmed verbatim and unchanged: *"Our services are available in both English and French"*,
    *"Our offices are fully accessible"* and scent-free, self-referral (*"Individuals interested in
    any psychotherapy program may refer themselves"*), and the sliding fee — **"$0-80"** with
    *"**No one is turned away because of the fee**."*
- **Catchment, per municipality:** offices in **Oshawa and Ajax**; serves Durham Region. ⚠ **No
  northern presence, and no statement about serving the north.** For a Brock or Uxbridge francophone
  family this is a phone-and-travel service. Do not write it as region-wide delivery.
- **Dated facts:** the designation sits in the **current consolidated** O. Reg. 398/93 (amendments
  cited: O. Reg. 533/24 and O. Reg. 181/25). Phrase the designation as standing, not dated.

### D168 ABA Kids (by KidsClinic)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — **two live, mutually-linking first-party sites, and the parent is the better
     witness.** `abakids.ca` **200, 77,898 bytes** links to `kidsclinic.ca`, and **`kidsclinic.ca`
     (200, 14,946 bytes) reciprocally states *"ABA Kids works in partnership with Kids Clinic"***.
     Both publish the identical address. I did **not** find a CRA number or a business-registry
     entry for either — these are private clinics, so registry corroboration is not available and
     should not be claimed. PASS on two first-party surfaces; note the registry gap.
  2. *URLs* — `abakids.ca/` **200, 77,898 bytes**; `kidsclinic.ca/` **200, 14,946 bytes** (I added
     the parent, which the row did not check). PASS.
  3. *Catchment* — confirmed verbatim: *"Across **Ajax, Pickering, Whitby, Oshawa, Clarington**,
     Oakville, Milton & Burlington."* ⚠ **The row's northern finding is CORRECT and is exactly the
     Durham addendum's shape: Brock, Scugog and Uxbridge are NOT named.** Five of eight. Carry the
     omission explicitly — a Uxbridge family reading "serves Durham" would be misled. PASS.
  4. *Population* — OAP-approved ABA provider; the OAP gate (an autism diagnosis and an AccessOAP
     funding allocation) is the eligibility. In scope. PASS.
  5. *Contact* — **⚠ THE ROW'S CONTACT IS INADEQUATE AND I CAN FIX IT.** `abakids.ca` publishes
     **no phone and no email at all** — I checked the raw HTML for `tel:` and `mailto:` links and
     found **zero of each**; the only contact affordance is a "Book a Consultation" form. Address
     **300 Rossland Rd E, Suite 301, Ajax, ON L1Z 0M1**. **The parent practice publishes the
     numbers: KidsClinic 905-683-3303 and 905.683.4440, `reception@kidsclinic.ca`, same address.**
     Ship the KidsClinic numbers as the way to reach ABA Kids, and say that is what you are doing.
     PASS after correction.
  6. *Currency* — **split, and the row only saw the good half.** `abakids.ca` footer: **"© 2026 ABA
     Kids"** — current. **`kidsclinic.ca` footer: "Copyright © 2016 KidsClinic"** — a **ten-year-old
     copyright line** on the parent's site. The parent site is live and its content is current in
     substance (it links the new ABA venture), but its own date stamp is stale. Record both, and do
     not present KidsClinic's site as freshly maintained. PASS with the caveat.
- **What moved:**
  - **The contact route — the row was unactionable and now is not** (test 5).
  - **The parent practice is verified and the row's instinct about it was right.** `kidsclinic.ca`,
    first-party: *"Kids Clinic improves the quality of life of **children and youths with
    behavioural, developmental and psychiatric disorders**"*; *"We offer comprehensive services to
    support children who may have developmental, behavioural or psychiatric disorders"*;
    *"**Extended hours** available for services, please inquire"*; and it runs *"group programs,
    specialty events, trainings and workshops"* on a published calendar, plus **clinical trials**
    (*"Check out current trials available"*). **A named local developmental-paediatrics practice is
    a scarce Durham asset** — developmental-paediatric assessment is the bottleneck in front of
    OAP, the DTC and school IEPs alike, and Durham's only other published route is Grandview Kids.
    Founder **Dr. Sohail Khattak**; *"For over 25 years, families across the Durham Region have
    trusted KidsClinic."*
  - **A third affiliated body surfaced that nobody has recorded: *Integrate Health Services*** —
    *"Our affiliated company Integrate Health Services offers a variety of comprehensive and
    accessible services unique to our clients needs."* Unverified; recorded as a lead.
  - **`cost` and `ages` remain unpublished on both sites.** For an OAP provider the funding comes
    through the family's AccessOAP allocation, so "cost" is really "what your OAP funding buys" —
    say that rather than leaving it blank.
  - **The row should be split.** ABA Kids (the OAP ABA service) and KidsClinic (the developmental-
    paediatrics practice) are different services with different value to a family, and the
    paediatrics half is the scarcer one.
- **Catchment, per municipality:** **Ajax, Pickering, Whitby, Oshawa, Clarington** — named. **Brock,
  Scugog, Uxbridge — not named, and must not be inferred.** Plus a Halton leg (Oakville, Milton,
  Burlington) that is outside our scope.
- **Dated facts:** none. The two copyright years (2026 and 2016) are currency signals, not
  programme dates.

### D140 DC Kids Speech and Language Clinic — Durham College
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Durham College, a public college — a provider tier that appears in no service
     directory, which is why this is genuinely new. PASS.
  2. *URLs* — **⚠ the finder's "blocked-200" finding is CONFIRMED and is a good catch.** The public
     page `durhamcollege.ca/academic-faculties/faculty-of-health-sciences/dc-kids-speech-and-language-clinic`
     returns **200, 21,816 bytes of navigation with no clinic prose**. The content is only readable
     through the WP REST route
     `durhamcollege.ca/wp-json/wp/v2/pages?slug=dc-kids-speech-and-language-clinic` (**200, 16,515
     bytes**), which I re-fetched and parsed myself. **Ship the human-readable page URL, but know
     that a link-checker reading its body will see nothing.** PASS.
  3. *Catchment* — **the row is right that none is published**, and right to refuse to infer one.
     The clinic is physically at the **Oshawa campus**. Record "no geographic restriction published".
  4. *Population* — *"children with **speech and/or language delays**"*, covering *"speech, fluency,
     phonological awareness, reading, expressive/receptive or **social communication**-related
     challenges."* In scope. ⚠ **The gate the row identifies is real and I confirm it verbatim:**
     *"Participation is for children with speech and/or language delays **who consent to and can
     actively participate in therapy with CDA students under the direction of an SLP**."* **A child
     who cannot actively participate in a supervised-student session is excluded** — and that is a
     large slice of the severe end of this project's population. PASS with the limit stated.
  5. *Contact* — **`speechandlanguageclinic@durhamcollege.ca`**, confirmed twice in the page body;
     **Durham College CDA lab, room A113, Gordon Willey building, Oshawa campus**. ⚠ **No phone is
     published** — email only. PASS.
  6. *Currency* — REST record `modified: **2024-11-07T18:19:41**`, which I re-read myself. **That is
     21 months before this pass**, and the row is right to call it out. A live maintained page, not
     a 2026 artifact. PASS, thinly — **confirm the current semester's intake by email before this
     ships.**
- **What moved:**
  - **⚠ The row's `cost` field is EMPTY while the headline cost sits in the `ages` field** — a field
    -assignment defect from ingest. The fact itself is confirmed verbatim: *"Services are provided
    with a **one-time registration fee of $40**."* **Move it to `cost`.** For an SLP-supervised
    block of weekly sessions against a private-practice rate in the low hundreds per session, $40
    is the most striking price in the batch.
  - **`ages` is genuinely unpublished** — "children", no range. The row is right that this must be
    closed by email before ship. Do not guess.
  - **The service model needs stating precisely, because a family will otherwise expect an SLP
    every week:** a **registered Speech-Language Pathologist assesses the child in week one** and
    writes the therapy plan; thereafter **CDA students deliver weekly 30-minute treatment sessions
    under that SLP's direct supervision**. Confirmed verbatim.
  - **It runs only in the fall and winter semesters** — *"offers speech and language clinics during
    the **fall and winter semesters**"*. A family enquiring in, say, June is enquiring out of
    season, and the row does not say so.
  - **A waitlist exists and is published:** *"A waitlist will be created and maintained should there
    be a higher demand for speech language therapy than available, and clients will be contacted as
    space becomes open."*
  - **The payment warning is unusual and worth carrying verbatim, because paying early is the
    obvious mistake:** *"Payment should **only** be made once time of attendance and commencement of
    the program has been confirmed… **please do not proceed with payment until then**."*
  - **Free onsite parking for programme participants** — a real cost for a family driving in from
    Clarington or Scugog weekly.
- **Catchment, per municipality:** none published; delivered **in person at the Oshawa campus
  only**, so travel is the real constraint and it falls hardest on Brock, Scugog and Uxbridge.
- **Dated facts:** the page was last modified **7 November 2024**. Phrase as *"the college last
  updated this page in November 2024 and runs the clinic in the fall and winter semesters — email
  to confirm this term's intake"*, never as a currently-open intake.

### D103 Canada-Ontario Housing Benefit (COHB) — Durham's local administration
- **VERDICT:** SHIP-WITH-CORRECTION — and this is the second most consequential correction in the
  batch
- **Six tests:**
  1. *Entity* — the Region of Durham as Service Manager, administering a federal-provincial
     benefit. PASS.
  2. *URLs* — `durham.ca/living-here/housing-and-homelessness/` **200, 31,138 bytes**; **FAQ PDF
     `durham.ca/media/1utfgrkb/cohb-faq_approved-jul_2026.pdf` 200, 139,174 bytes**, pypdf-extracted
     and read. Both checked. PASS.
  3. *Catchment* — the row's field is **EMPTY**. It is **Durham Region-wide** for the local
     administration (the benefit itself is portable anywhere in Ontario — *"You can use the benefit
     to help you pay your rent **anywhere in Ontario**"*). Fill it.
  4. *Population* — the disability priority is confirmed verbatim: *"Priority… will be given to
     applicants who are homeless or at risk of homelessness, **people with disabilities**,
     survivors of domestic violence or human trafficking, Indigenous people and seniors."* PASS.
  5. *Contact* — the row's field is **EMPTY**. The FAQ publishes an accessible-format line:
     **1-888-721-0622 ext. 2461**. Regional main: 311 in-region / 905-668-7711 / 1-800-372-1102.
     Fill it.
  6. *Currency* — FAQ **approved July 2026**, from its own filename and content. Strong. PASS.
- **What moved:**
  - **⚠⚠ YOU CANNOT APPLY FOR THIS. THE WEB PAGE READS AS THOUGH YOU CAN; THE JULY 2026 FAQ SAYS
    OTHERWISE.** The public page lists eligibility criteria in the second person and links a FAQ.
    The FAQ, verbatim: *"Applicants on the DASH wait list **may be invited to apply** for the COHB;
    however, **due to limited program funding, applications are not open to the general public**.
    Priority will be given to households currently residing in Durham Region and connected to the
    DASH wait list. Additionally, eligible households are **identified through referrals within the
    Region's housing and homelessness system**."* **This is invitation-and-referral only.** A row
    that lists the criteria without this sentence sends a family to fill in a form that does not
    exist for them — precisely the Waterloo calibration failure ("a benefit whose own page says the
    application process is by invitation only, carried as though you could apply"). **The
    actionable instruction is: get on, and stay on, the DASH wait list, and tell your housing worker
    you want to be referred.**
  - **⚠ A second correction that cuts the OTHER way and rescues families the row would exclude.**
    The web page says you must *"not be receiving… another portable housing benefit, a housing
    allowance, rent supplement or other housing benefit"* — which reads as excluding anyone on
    ODSP or OW shelter support. The FAQ says explicitly: *"Homeowners and people who are already
    receiving rent-geared-to-income (RGI), or another form of housing assistance or subsidy, are
    not eligible… **This does not include Ontario Works or ODSP shelter amounts**."* **Being on ODSP
    does NOT disqualify you.** For this project's population that is the single most important
    clause on the page.
  - **How much it pays, which the row does not carry at all:** *"If you are **not** receiving social
    assistance — COHB pays you **the difference between 30 per cent of your income and the average
    market rent in the area where you live**. **It does not matter how much you pay for rent.**"*
    And *"If you are receiving Ontario Works or ODSP — the **total** of your COHB **and** your
    shelter allowance **cannot be more than you pay for rent, utilities, and tenant insurance**",
    and the COHB *"will not be more than the difference between 30 per cent of your income and the
    average market rent."* **Reviewed every year**, and also **when you move** and **if your OW or
    ODSP ends**.
  - **A hard precondition the row does not carry:** *"To be eligible to apply, applicants must have
    **filed their most recent income tax return**. You will need to provide proof of your income tax
    **Notice of Assessment** from the CRA for **all family members aged 18 years and older who are
    not full-time students**."* This connects directly to D265 — an unfiled return blocks the
    benefit.
  - **Portability is the benefit's distinguishing feature and belongs in the row:** *"If you move to
    another area in Ontario, your COHB will continue, but the amount may change."* Unlike RGI, it
    follows the person.
  - `ages`, `cost` and `route` fields are all **EMPTY** and are now fillable from the above.
- **Catchment, per municipality:** administered region-wide by the Region across all eight
  municipalities; **the benefit itself is portable across Ontario.** The DASH wait list is the
  single regional gate, so there is no per-municipality variation — one of the few rows where
  "region-wide" needs no northern corroboration because the administering body is the Region and
  the gate is a single regional list.
- **Dated facts:** the FAQ is *"approved **Jul 2026**"* — one month old; cite it as the July 2026
  FAQ. The benefit amount is *"**reviewed every year**"* — phrase as an annual review, never as a
  fixed amount.

### D108 Ontario Works Additional Benefits (Durham)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Region of Durham, Social Services, as Ontario Works delivery agent. PASS.
  2. *URLs* — `durham.ca/living-here/ontario-works-social-assistance/additional-benefits/` **200,
     25,014 bytes**, full prose extracted (14,486 characters of text). Parent
     `/ontario-works-social-assistance/` **200, 34,932 bytes** — checked separately, and it is where
     the phone numbers live. PASS.
  3. *Catchment* — the row's field is **EMPTY**. **Durham Region-wide**, because Ontario Works is
     regionally delivered; the recreation-card benefit is explicitly *"through the municipality
     where you live"*, so it lands differently in each town. Fill it.
  4. *Population* — the row's `disability_hook` field is **EMPTY**, and the hook is real. **The gate
     is being an OW client** (*"To receive additional benefits, you must already be an Ontario Works
     client"*), and several of the benefits are directly disability-relevant. Fill it.
  5. *Contact* — the row's field is **EMPTY**. From the parent page: **Telephone 905-666-6239**
     (see D028 — this is the Region's own published Social Services number and the tiebreak against
     the municipal variants), **Bell Relay 905-660-6223**, **Interpreter Language Line
     1-800-523-1786**, and an **IVR line 1-800-808-2268, Monday to Friday 8 a.m. to 9 p.m.** Fill
     all four, with labels.
  6. *Currency* — the row's field is **EMPTY**; the page is live inside the current site structure.
     Weak-but-adequate; no dated artifact is published on it.
- **What moved:**
  - **Every field except `urls` was empty. The row carried a heading and a link.** Everything below
    is read off the page today.
  - **The finder's headline claim is CONFIRMED: eight categories, and effectively zero published
    amounts.** The eight, verbatim from the page: **Dental · Prescription medication · Vision ·
    Diabetic supplies, surgical supplies or dressings · Education · Recreation subsidy programs ·
    Travel and transportation for medical purposes · Extended health benefits.** Seven of the eight
    end with the same sentence — *"Contact your Ontario Works Caseworker to learn more"* — and
    publish no dollar figure, no cap and no frequency. **A family cannot plan against this page.**
    That is a real, quotable finding about the Service Manager's transparency and should be said
    plainly rather than glossed.
  - **⚠ THE ONE EXCEPTION IS THE MOST USEFUL SENTENCE ON THE PAGE AND THE ROW DOES NOT HAVE IT:**
    *"Eye examinations: OHIP covers eye examinations for people who are **under 20** years of age,
    or who are **65 years of age or older**. **If you are between the ages of 20 to 64, Ontario
    Works will cover the costs for routine eye examinations once every 24 months.**"* That is a
    quantified benefit filling the exact OHIP gap that hits working-age adults with disabilities —
    **the 20-to-64 band is this project's core population**, and this is the only place in the batch
    where anyone publishes a fix for it.
  - **Two more categories deserve their own treatment:**
    - **Extended health benefits** — *"If you **no longer qualify** for Ontario Works, but you
      require financial support with medical expenses, extended health benefits may be available."*
      **A benefit that survives leaving OW** is the kind of thing nobody tells families about.
    - **Travel and transportation for medical purposes** — *"rehabilitation, routine medical
      appointments, counselling"*. For a North Durham family travelling to Oshawa for every
      appointment, this is the difference between attending and not.
  - **Dental has an age split the row should carry:** dependent children **17 and under** are
    *"automatically enrolled"* in **Healthy Smiles Ontario**; adults **18+** on OW *"may qualify"* —
    automatic for children, discretionary for adults.
  - **The recreation benefit ties this row to D028 and D033:** *"Recreation cards are available to
    cover funding for recreational activities **through the municipality where you live**. Activities
    include **camps** and programming for you and your children"*, with an onward link to the
    Region's **Low Cost and Subsidized Recreation Programs** page
    (`durham.ca/health-and-wellness/healthy-living/low-cost-and-subsidized-recreation-programs/`,
    **200, 29,028 bytes** — a URL no row in this batch carries).
  - **Diabetic/surgical supplies has a published exclusion:** you qualify only *"if you have a
    prescription for these items **and do not have any other coverage** (e.g. from the Canadian
    Diabetes Association)."*
- **Catchment, per municipality:** Durham Region-wide as an OW programme. ⚠ **The recreation card is
  delivered "through the municipality where you live", so what it actually buys differs town by
  town** — see D028 and D236. And Scugog's own recreation page (D033) confirms the card reaches the
  north, which is the northern evidence this row would otherwise lack.
- **Dated facts:** the eye-exam entitlement is *"once every **24 months**"* — a rolling interval, not
  a date. The IVR hours (Mon–Fri 8 a.m.–9 p.m.) are current operating hours.

### D208 Housing Durham (Durham Regional Local Housing Corporation)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — **Durham Regional Local Housing Corporation (DRLHC)**, *"a **Local Housing
     Corporation**, defined by the **Housing Services Act**"*, whose *"**Regional Councillors are
     appointed as the Board of Directors**."* Statutory body, governmental. PASS.
  2. *URLs* — `durham.ca/living-here/housing-and-homelessness/housing-supports/community-housing/housing-durham/`
     **200, 40,130 bytes**, full prose read; parent `/housing-and-homelessness/` **200, 31,138**.
     Both checked. PASS.
  3. *Catchment* — the row's field is **EMPTY**. **Durham Region-wide** — *"the **largest community
     housing provider** in Durham region."* Fill it.
  4. *Population* — the row's `disability_hook` field is **EMPTY**, and honestly, **the disability
     hook here is indirect**: DRLHC is a landlord, not a disability service. What makes it
     in-population is (a) the parent page's note that *"Community and affordable housing providers
     may offer seniors' housing or **accessible (modified) units**"*, and (b) the RGI/DASH pathway
     that D103 depends on. **Say that rather than inventing a disability clause.**
  5. *Contact* — the row's field is **EMPTY**. Region: 311 in-region / **905-668-7711** /
     1-800-372-1102, 605 Rossland Road East, Whitby L1N 6A3. Fill it.
  6. *Currency* — live page carrying a **2022 Council resolution** and a current Stage 1
     redevelopment list. Adequate. Fill the empty field.
- **What moved:**
  - **All six substantive fields were empty. The row was a heading, a link and a half-sentence.**
  - **The page's real content is a TENANT-RIGHTS block during redevelopment, and it is the most
    consequential housing content in the batch for a family already housed.** Confirmed verbatim:
    *"In **2022**, Durham Regional Council passed a resolution identifying DRLHC properties to be
    considered for revitalization. The Region and DRLHC have identified two properties, **Malaga
    Road and Christine Crescent**, as part of **Stage 1** of the redevelopment."* Tenants of those
    properties face relocation, and the page publishes what they are owed:
    - *"You'll receive **official notice (Form N13)** if your tenancy is ending due to repairs or
      redevelopment"*, and *"you may also receive a **one-year advance notice**."*
    - **Temporary vs permanent relocation** are distinguished: temporary means *"You'll return to
      your original unit after the work is done"*; permanent means *"you may not return."*
    - *"If your relocation is temporary… you have the **right of first refusal** to return to your
      original unit once work is complete. **You must notify DRLHC in writing before moving out if
      you wish to return.**"* **That written-notice condition is the trap** — the right exists but
      is forfeited by silence.
    - *"DRLHC will offer you a relocation unit that meets your household's size… **You will not be
      relocated to a unit that makes you 'overhoused'** unless no other options are available."*
    - *"If you are an **RGI tenant, your rent will continue to be based on your income**"* — but
      *"If you move to a **different housing provider, their rent rules may apply**."*
    - Paperwork: a new lease plus an **Agreement to End Tenancy (N11)** for the current unit; a
      **Temporary Shelter Agreement** if the move is temporary.
    - *"DRLHC must follow the **Residential Tenancies Act**… **You cannot be relocated unfairly or
      without proper legal notice**."*
    **For a disabled tenant in a modified unit, relocation is not a neutral event** — the modified
    unit is the accommodation. None of that is in the row.
  - **The parent page carries two adjacent items no row in this batch has**, both currently open:
    the **Durham Affordable Housing Rent (DAHR) Program** (*"Currently accepting registrations"*;
    the Region *"bridge[s] the affordability gap between market rent set by the landlord and a more
    affordable rent"*; named buildings at **80 Bond Street East and 100 Bond Street East, Oshawa**,
    with utility/parking inclusions specified per building; *"**Priority is based on the order of
    registration submission**"* — i.e. first-come, not needs-tested), and the **Housing Stability
    Program** for *"last month's rent, rental or utility arrears."*
  - **A blunt expectation-setting line the Region publishes and we should repeat:** *"There can be
    **long waits** for community housing and for housing assistance. You will likely need to find
    your own rental housing in the private market **while you are on the affordable housing waiting
    list**."*
  - **A structural fact for retrieval:** *"Some community housing providers in Durham Region are
    **not funded by the Region** of Durham. **They keep their own wait lists**"* — so DASH is not
    the only list, and a family on DASH alone is not on every list.
- **Catchment, per municipality:** region-wide as the Region's own housing corporation. ⚠ The two
  named Stage 1 redevelopment properties and both DAHR buildings are in **Oshawa**; no northern
  property is named on this page. Do not extrapolate the redevelopment content region-wide.
- **Dated facts:** the Council resolution is **2022** and Stage 1 is ongoing — phrase as *"Council
  designated these properties for revitalization in 2022 and Stage 1 is under way"*, which reads
  true in both directions. DAHR is *"currently accepting registrations"* — a live state that will
  change; phrase as "was open as of August 2026; check before relying on it."

### D114 Domiciliary Hostels — Region of Durham
- **VERDICT:** REJECT as a current programme — **and ship the successor instead**
- **Six tests:**
  1. *Entity* — the programme was real. The Region's own page, captured **30 July 2012**, is
     first-party evidence that it existed. **But existence in 2012 is not existence now.**
  2. *URLs* — the Wayback replay **200, 12,041 bytes** — loads. **The live equivalent does not
     exist**: no `domicil*` or `hostel*` URL in the current durham.ca sitemap (finder), and I
     independently regex-searched the full text of the Region's live housing hub and of DMHS's live
     service page for `hostel|domicil` — **zero hits on both**. FAIL on the live web.
  3. *Catchment* — *"two locations in Durham Region"*, towns never named. Unverifiable now.
  4. *Population* — the 2012 gate: *"adults with **psychiatric or related disabilities**, who
     require supervision of their daily living activities. Residents must be able to live
     co-operatively with others."* **See What moved — the successor's population is narrower and
     the difference excludes people this project serves.**
  5. *Contact* — **⚠ FAIL. The row's phone, DMHS 905-666-0831, is NOT published anywhere on DMHS's
     current page** — I searched the full text and it returns zero hits. The current DMHS intake is
     **Central Connect 905-440-7534 / 1-833-392-7363**. **Publishing 905-666-0831 would be shipping
     a fourteen-year-old number.**
  6. *Currency* — **FAIL, decisively.** The only first-party source is a **2012** capture; the most
     recent independent mention is a **2014** blog post; the operator no longer exists as an
     independent agency. The finder's own note — *"THIS IS THE WEAK POINT AND I AM NOT PAPERING
     OVER IT"* — is correct, and the honest conclusion is the one the finder stopped short of.
- **What moved:**
  - **The brief says: before recording a dissolution, look for a live SUCCESSOR. I found it, and it
    is fully documented.** DMHS — now inside Lakeridge Health — publishes a complete **Residential
    Programs** ladder today at
    `lh.ca/our-services/mental-health-and-addictions/durham-mental-health-services/`:
    - **High Support — McKay House, Whitby**, *"offers the highest level of support… This home for
      **15 residents** is **double staffed 24 hours per day**"*, for clients needing help with daily
      living skills, problem solving, coping skills and accessing services.
    - **Medium Support — Scott, Skene, Sims and Ballantyne**: *"Clients actively participate in
      household management and have an increased level of responsibility."*
    - **Low Support — Smith and Barlow**: *"clients have the ability to live independently with
      minimal support… on site staff during specific hours. **After hours emergency support is
      provided through staffing in our other programs**."*
    - **Rent Supplement Program**: *"a rent supplement, **plus housing support**, is available."*
    - Plus **Addictions Supportive Housing**, a **Women's Residential Addictions Treatment
      Program**, and a **Seniors Program** delivering RPN/PSW/recreational-therapy support inside
      named Durham Region Non-Profit Housing, Ajax Municipal Housing, Realstar and DRLHC sites.
    - The model is explicitly a ladder: *"Clients have the opportunity to **progress through** our
      housing programs as greater independence is sought and achieved, starting with the highest
      level of supportive housing."*
  - **⚠⚠ THE SUCCESSOR'S POPULATION IS NARROWER THAN THE 2012 PROGRAMME'S, AND THE EXCLUSION IS
    EXPLICIT.** Published eligibility, verbatim: *"Individuals between the ages of **16 and up**
    with a **serious, long-standing mental illness** · Those who are **willing and able to live
    cooperatively with others** · Those who want and need the services we offer · **The program
    cannot accommodate individuals who have a significant cognitive/intellectual impairment as a
    primary diagnosis** or who are **in need of ongoing medical services**."* The 2012 hostel text
    said *"psychiatric **or related** disabilities"*; the live programme **excludes people whose
    primary diagnosis is a cognitive or intellectual impairment**. **A family with a developmentally
    disabled adult reading the archived row would be sent somewhere that will refuse them** — they
    belong at DSO and the Community Living bodies (D204) instead. **This is the single most
    important thing this verdict produces.**
  - **The "co-operatively with others" clause survived intact from 2012 to today** — the one line
    that carries across.
  - **The subsidy question is not answered by the successor's page.** The 2012 text said *"The
    Region of Durham provides financial assistance for hostel residents who are unable to afford
    room and board costs"*, with no per-diem and no comfort allowance stated; the live DMHS page
    publishes no fee or subsidy structure at all. **Unsettled.**
- **Catchment, per municipality:** McKay House is in **Whitby**; the other homes are named but not
  located. **No northern residence is published.** Do not write the successor as region-wide
  housing; it is region-wide *intake* into south-Durham houses.
- **Dated facts:** the archived Region page is captured **30 July 2012**. If any part of this row is
  kept for provenance, phrase it as *"the Region ran a Domiciliary Hostel programme, last published
  in 2012; it is no longer published and DMHS — now part of Lakeridge Health — runs a supportive
  housing ladder in its place."* **Never** present the 2012 page or the 905-666-0831 number as
  current.
- **If REJECT:** the evidence, not the impression — (a) zero `domicil|hostel` hits in the current
  durham.ca sitemap; (b) zero hits in the full extracted text of the Region's live housing hub;
  (c) zero hits in the full extracted text of DMHS's live service page; (d) the row's phone number
  absent from that same page; (e) the operator dissolved into Lakeridge Health; (f) a documented
  live successor with a **published exclusion that contradicts the archived row's population**.
  Six checks, four of them mine, none of them a fetch-only 404.

### D265 CVITP community volunteer tax clinics in Durham
- **VERDICT:** SHIP-THIN — as routing knowledge, with the absence claim NOT verified by me
- **Six tests:**
  1. *Entity* — not an organisation. This is a **coverage-gap observation** about the CRA's
     Community Volunteer Income Tax Program as it lands in Durham. The row says so itself. The
     underlying source is the Region's own page,
     `durham.ca/living-here/living-with-low-income/file-your-taxes/` — **which the register does not
     type at all** (`urls` field empty). I recovered it from the finder file and fetched it: **200,
     31,868 bytes**. PASS after repair.
  2. *URLs* — see above; one URL, recovered and checked. The individual clinic operators (CADJPro,
     Diverse Financial Group, AL-IKRAM Foundation, North House, Muhammad's Community Tax Clinic)
     have **no typed URLs anywhere in the row** and I did not verify them.
  3. *Catchment* — Durham Region-wide as a Regional page; the clinics themselves are per-town.
  4. *Population* — **confirmed verbatim, and the disability hook is real:** a tax situation is
     simple if income comes from *"Employment · Pension · **Benefits such as Canada Pension Plan,
     Disability, Canada Child Benefit, Employment Insurance or Ontario Works** · RRSP · Support
     payments · Scholarships, fellowships, bursaries or grants · Interest (under $1,000)."* **A
     person whose income is CPP-D or ODSP qualifies as "simple" and can use a free clinic.** PASS.
  5. *Contact* — the row's field is **EMPTY**. See the ID-clinic map below for real, named,
     per-municipality contacts. Fill it.
  6. *Currency* — live Regional page. The row's field is **EMPTY**; fill it.
- **What moved:**
  - **⚠ I COULD NOT VERIFY THE ABSENCE, AND THE ROW'S WHOLE POINT IS THE ABSENCE.** The claim is
    that **Whitby and Oshawa have no community CVITP clinic**. The Region's page does **not** list
    clinics by municipality — it links out to the **CRA's "Find a local income tax clinic"** tool.
    So the finder's clinic-by-clinic list (Ajax: CADJPro, Diverse Financial Group; Clarington:
    AL-IKRAM Foundation, Newcastle; north Durham: North House, Uxbridge, serving Brock/Scugog/
    Uxbridge; Pickering: Muhammad's Community Tax Clinic) came from **the CRA tool, which I did not
    re-run**. **Per the absence bar — grain, method, named — this absence is NOT verified by me and
    must not ship as verified.** Grain would be: *a CVITP clinic with a Whitby or Oshawa address, in
    the CRA clinic finder, for the current filing season*. Method would be: re-run the CRA finder by
    postal code. **That is the one open action on this row.**
  - **⚠ AND THE ABSENCE IS SEASONAL BY NATURE**, which the row does not say. The finder's own dates
    show most clinics run in windows (*Feb–Jun*, *Mar–Dec*, *Mar–Nov*, *Apr–Nov*). **A clinic list
    read in August is not the same list a family sees in March.** An "absence" found out of season
    is a weak absence.
  - **What I DID verify, first-party, is richer than the row and northern:** the same Regional page
    publishes a **per-municipality ID-clinic map**, which matters because you cannot file without a
    SIN and you cannot get a SIN without a birth certificate:
    - **Whitby, Oshawa and Clarington** — ID clinics for birth-certificate applications, **8:30 to
      11 a.m. on the last Monday of each month**, at **John Howard Society** offices in Durham
      Region; bring a completed application and proof of income.
    - **Ajax and Pickering** — **Community Development Council Durham (CDCD)** holds ID clinics
      **every Thursday** for low-income residents; book on **905-686-2661 ext. 147** or
      **outreachservices@cdcd.org**.
    - **Uxbridge, Scugog and Brock** — **North House** offers **year-round ID replacement for birth
      certificates and Ontario Photo Cards**; contact a service navigator on **289-640-1929** or
      **705-432-8654 ext. 103**.
    **That last entry is exactly what the Durham addendum asks for: a named, year-round, northern
    service with its own phone numbers, covering all three northern townships.** It is not in the
    row and it should be its own entry.
  - **The income thresholds are confirmed verbatim** — 1 person **$40,000** · 2 **$55,000** · 3
    **$60,000** · 4 **$65,000** · 5 **$70,000** · more than 5 **$70,000 plus $5,000 per additional
    person** — with the Region's own caveat that *"**Organizations can modify** the total family
    income based on the local economic environment, the population they serve, and their resources.
    Community organizations may also establish additional criteria."* **The thresholds are guidance,
    not entitlement**, and the row does not say so.
  - **The "not simple" list is the exclusion and is missing from the row:** self-employed or with
    employment expenses · business or rental income · capital gains or losses · bankruptcy · a
    return for a deceased person.
  - **The reason this matters, in the Region's own words:** *"In Ontario, there are **41 income and
    benefits programs that can only be accessed by filing income tax**"* — including CCB, GIS,
    HST/GST credits and Trillium. **And this row is the precondition for D103**, whose July 2026 FAQ
    requires a filed return and a Notice of Assessment for every household member 18+ who is not a
    full-time student.
- **Catchment, per municipality:** the ID-clinic map covers **all eight** — JHS for Whitby/Oshawa/
  Clarington, CDCD for Ajax/Pickering, North House for Uxbridge/Scugog/Brock. The **CVITP clinic**
  map is the part I could not verify.
- **Dated facts:** ⚠ **clinic seasons are dated and this is an August read.** Any clinic window
  (Feb–Jun, Mar–Nov, Mar–Dec, Apr–Nov) must be phrased as a recurring season — *"runs roughly March
  to November each year"* — never as a current open state. The ID clinics are the exception: JHS is
  **the last Monday of every month**, CDCD **every Thursday**, North House **year-round** — all
  recurring and safe to state.
