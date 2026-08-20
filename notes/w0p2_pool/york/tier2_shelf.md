# York TIER-2 SHELF — what the tier-1 build did NOT ship, and why

**Written 2026-08-20, at the close of the York tier-1 build** (`scripts/add_w0p2_york_rows.py`,
`scripts/apply_w0p2_york_edits.py`).

**The tiering rule this shelf is the other half of.** Owner decision "A": the York slice must land
at or under **72,000 real tokens**. It stood at ~25.4K before the build and lands at **≤57.6K**
(validator's calibrated estimate, which errs +0/+6% high). So roughly **68 of the ~82 verified
items shipped**, and the rest are here.

**⚠ READ THIS BEFORE TREATING THE SHELF AS A BACKLOG OF WEAK ITEMS.** Three different reasons put
something here and they are not interchangeable:

| reason | what it means for the next pass |
|---|---|
| **BUDGET** | verified to the six-test bar, ships as-is when the slice has room. No re-verification needed beyond a freshness check. |
| **EVIDENCE** | a named test fails — usually test 5 (no contact) or test 2 (no URL). Needs one page-load or one call, not a re-sweep. |
| **UNVERIFIED** | never taken to the bar by anyone. **Shelved as UNVERIFIED, not as verified-and-deferred.** Do not promote without doing the work. |

---

## A. BUDGET — verified, ready, no room

### A1. The nine municipal windrow/snow rows (shipped as ONE row instead)
`prog_york_windrow_snow_clearing` carries all nine towns, their four service shapes, each town's own
whole-household gate quoted, and the non-overlapping application sequence. **The verifier's verdict
was nine rows and that is the better shape** — one row can still be read as a regional programme,
which it is not.

**But the split is blocked on evidence, not only on budget**, and that is why it was not simply
squeezed in: **three of the nine have no URL that could be stored today.** Richmond Hill's windrow
page 404s and has moved within richmondhill.ca (a 404 is not a discontinuation — the programme is
still in the site's live nav). Newmarket's page was never loaded by anyone; only its Sept 1-30
window is known. Vaughan's own page is browser-lane-only, so the only loadable source is a
third-party directory record, which additionally publishes a wrong city on the address. Splitting
into nine now would ship two or three rows with empty or guessed doors.

**To promote:** load Richmond Hill's moved page, Newmarket's snow page, and Vaughan's own service
page in a browser; then split. The prose is already written and can be lifted row by row.

### A2. York Region Early Intervention Services — the remaining rows
The umbrella (`loc_york_eis`) and four programmes **did ship**. Still shelved:

- **Child Care Fee Subsidy — special-needs / exceptional-circumstance stream (Y143).** ⭐ The
  disability door inverts the usual need-a-job-to-get-childcare rule: *"an exceptional circumstance
  (in child or parent)"*. Two outcome-changing operational facts: a **15-business-day appeal clock**
  and a **60-day document deadline**. **EVIDENCE, not budget:** V4 did not load the york.ca page it
  lives on, so there is no verified URL. One page-load closes it.
- **Y151 Housing York Inc. Social Work Program.** Verified, first-party dated (brochure
  /CreationDate 2025-03-03, doc code 24-HS4-243), 1-877-464-9675 ext. 73433, CISS.Intake@york.ca.
  Supports named verbatim include *"Managing hoarding and clutter"* and *"Advocating for client
  needs, including for physical and mental health supports"*, with the Region's own boundary:
  *"People with severe primary mental health diagnosis may be better served by a mental health case
  manager or healthcare provider."* No age gate. ⚠ **THREE NAMES, ship all as aliases** — the page
  says "Housing York Inc. Social Work Program", the brochure says "Social Work Program for Housing
  York Inc. Residents", the PDF's /Title says "York Region's Community Housing Social Worker
  Program". **Never ship "Housing Support Services (HSS)"** — that name is on neither source today.
- **⭐ Community Housing Family Support Worker Program** — on the same page, captured by nobody:
  *"system navigation, financial education training, income benefits education and financial
  assessments to individuals and families who live in community housing"*. **Income-benefits
  navigation, free, delivered by the Region** — our own job description. Brochure at
  york.ca/media/121776/download?attachment.
- **Y153 Client Intervention and Support Services (CISS).** Verified, first-party dated
  (2025-01-07). **Ship thin and lead with the age gate:** *"available to seniors 60 years of age or
  older"* — only the 60-65 sliver is in V1's frame, and a row that buries that over-promises to the
  0-59 majority.

### A3. School boards and the transition ladder (YRDSB / YCDSB)
All verified 2026-08-20; none shipped except Project SEARCH.

- **YRDSB Work Experience Program (WEP)** — ages **15-21**, the only rung with a published band, and
  the ENTRY rung: ship it before PEAK and Project SEARCH. *"speak to Special Education Department at
  your local secondary school"*.
- **YRDSB PEAK** — ⏰ referral deadline **November 15 for the following school year**, verified in
  the brochure PDF itself; three sites (PEAK West/Thornhill SS, PEAK Central/Richmond Green SS, PEAK
  North/Huron Heights SS); 25% in-class, 75% community placement; families **cannot** self-refer.
  ⚠⚠ **THE BOARD CONTRADICTS ITSELF AND BOTH SIDES MUST SHIP:** the web page says *"Mild
  Intellectual Disability or Developmental Disability or Autism"*, the brochure says *"Intellectual
  Disability or Autism"* — a student identified with a Developmental Disability but not an
  Intellectual Disability qualifies on one board page and not the other. Do not pick a side. ⚠ And
  the functional screen that must travel with the eligibility: *"able to work and transit
  independently"* excludes a student who needs a support person or door-to-door transit.
- **YRDSB CTEP / day treatment** — 6 agencies, 28 classrooms, 9 locations, class sizes 4-8,
  transportation provided by the Board, some summer programming. ⚠ **"York Academy" is the school
  REGISTER a student is enrolled on, not a school, campus or set of classes** — writing "the York
  Academy classes" sends a family looking for a place that does not exist. ⚠ The referral route is
  **three clauses and none may ship alone**: the default is school-mediated through a staff-only
  internal system; *"Some agencies also accept referrals directly from the parent/guardian"*; and
  *"A student is admitted to a day treatment program through the agency's admissions process"* —
  admission is always the agency's decision. **VERIFIED ABSENCE with its method:** the six agencies
  and nine locations are named nowhere on either plan page. Do not infer them from the Community
  Class transition sentence that names Kinark, Kerry's Place, Bloorview and CTN — those are not
  stated to be the CTEP partners.
- **YRDSB Preschool Home Visiting (Deaf/Hard of Hearing)** — a 2-to-4 disability service delivered
  by a school board; *"from the year in which a child turns two until Year 1 Kindergarten entry"*,
  in the home and/or daycare. ⚠ The intake door is genuinely unpublished → PHONE.
- **YRDSB Transitions Hub and Transition Navigators** — routing, not a programme. Its value is a
  **named mailbox**: `transition.strategy@yrdsb.ca`, where every other board channel is a general
  line.
- **YCDSB:** SEAC + the member-association index (**write it as FIVE York bodies plus a pointer to
  EIS, not "eight disability associations"** — Autism Ontario York Chapter, Community Living York
  South, DSAYR, LDA York-Simcoe and York Hills; **ABC Ontario is a giftedness association with no
  York chapter and is a REJECT** under the disability-relevance rule; Easter Seals and Inclusion
  Action are out-of-region HQs; "Early Intervention Services, York Region" is the Region itself and
  must not be double-carried) · Early Facilitation Process + 8 preschool agencies · OAP interfaces +
  Kerry's Place ASD School Support (capacity *"approximately 5-7 students at any given time"*) ·
  Home Instruction up to 10 hours a week (**write as discretionary and interim, not an
  entitlement**) · DHH/BLV numeric thresholds (CELF-5 ≤70 at 90% CI; 20/70 acuity or 20° field — a
  checkable numeric gate is the most useful shape of eligibility fact there is) · **Pathways to
  EmployABILITY (PEP)**, 16+, MID/DD/ASD, funded transit to placements, `pep@ycdsb.ca` ⚠ *not*
  independently confirmed — needs one more load before shipping · the **"Life After High School"
  symposium**, which must ship as an **annual spring event** ("the 2026 edition was May 7; watch for
  the 2027 date"), never with a past date rendered as actionable.
- **⛔ `ldayr.org` is live on YCDSB's own SEAC page today.** The LDAYS row shipped
  (`loc_ldays`, ldays.org, LDAYR as alias only). Any board-facing pass must not copy the board's
  link.

### A4. Hospice, bereavement and adapted sport (the community annex)
Verified 2026-08-20, all first-party, none shipped.

- **Hope House Community Hospice (Aurora)** — the strongest disability-hook prose on the axis, and
  the reason to ship it is the **caregiver-support and bereavement** side, not a bed: free,
  self-referral, open to non-clients, **caregivers of all ages**, a children's stream (HUUG) and a
  **young-caregiver service — a category with no coverage anywhere in Layer 1**. 15105 Yonge Street
  Unit 105, Aurora L4G 1M3, 905-727-6815. Catchment *"KING TOWNSHIP, SOUTH AURORA & RICHMOND HILL"*
  **with its overflow clause, which is what makes it reachable region-wide**: *"Individuals from
  other areas of York Region are welcome to attend if programs are not available at their local
  hospice."* ⛔ **DO NOT STORE the Richmond Hill office at 10909 Yonge St Suite 212** — a critic
  added it and the organisation's own contact page publishes Aurora ONLY (zero hits for "Richmond
  Hill"). A critic's added depth is subject to the same bar as a finder's.
- **Margaret Bahen Hospice** — `myhospice.ca` (**not** betterlivinghealth.ca, which the register had
  and which 200s to /password), © 2026, 905-967-1500. Publishes the structural fact: *"We partner
  with 5 community hospice organizations to deliver palliative care and support group services
  throughout the York region"* — **the five are JS-rendered and unnamed; naming them is the
  highest-value open thread on this axis**, because it is a hospice's own enumeration of York's set.
  ⚠ Keep the decision-changing contrast: Margaret Bahen ~3 months prognosis vs Hill House 1 month.
- **Hill House Hospice** — `hillhousehospice.com` (the `.ca` is NXDOMAIN and hid the live site: the
  organisation was one character away). Ships at **medium-high**: its own "Fall 2025 Newsletter" is
  ~10 months old and the footer reads © 2023.
- **Hospice Georgina** — Unit C PO Box 721, Sutton West L0E 1R0, (905) 722-9333, © 2025. ⭐ Keep
  verbatim: *"There is no fee for services and you do not need an OHIP card"* — the only service in
  the register that explicitly waives the health-card requirement.
- **Cortellucci Hospice Vaughan** — `hospicevaughan.com`, fills the gap in York's largest
  municipality. ⚠ Its eligibility prose was inherited, not re-quoted — **re-quote before shipping
  test 4.**
- **Evergreen Hospice (Markham)** — `evgcares.org` ONLY (`evergreenhospice.ca` times out, `.com` is
  a parking lander). Carries a source-stated absence worth keeping: *"there are no hospice
  residences currently operating in Markham, Stouffville or Thornhill."*
- **Bereaved Families of Ontario — York Region** — ⚠⚠ **the age gap must ship with it**: 18+
  individual/group support, a 17-24 youth stream, and **no under-17 children's stream**. For a
  bereaved child in York the route is Hope House's HUUG or Hospice Georgina, not BFOYR.
- **Special Olympics York South / York North**, and **the Vaughan gap (Y305)** — verified
  first-party: the GTA district lists three York communities and York South's catchment sentence
  names *"Richmond Hill, Markham, Thornhill, King City and Whitchurch-Stouffville"* with zero
  occurrences of "Vaughan", **while York South demonstrably runs Vaughan Bocce at Maple Community
  Centre**. The published catchment under-states actual delivery. ⚠ **Ship the qualifier or not at
  all:** that entry's own schedule line reads *"starting Thursday September 12, 2024"* — the gap in
  the catchment prose is verified today, the Vaughan programme's current operation is not.
- **Islanders Sledge Hockey Club** — *"open to players of all ages, genders, and abilities"*. ⚠ The
  row must say plainly that **the only route in is a web form with a 2-business-day callback: there
  is no club phone.** ⚠ Newest club-dated content is 2025; the 2026 dates belong to the OSHA
  **league** calendar — do not let a league date stand in for a club date.
- **Circle of Care Meals on Wheels** — recovered to SHIP (own news post 2026-08-17). ⚠⚠ **The 55+
  floor must never be flattened**: the in-scope window against V1's ≤65 population is **55-65 only**,
  and the gate is CONJUNCTIVE (55+ AND a physical/emotional/cognitive/developmental disability AND
  difficulty shopping or cooking). Catchment is five York municipalities only — King City, Aurora,
  Newmarket, Richmond Hill, Vaughan.

### A5. The municipal inclusion, waste, parking and library layer
All verified 2026-08-20 with quoted prose; ~16 rows.

- **Inclusion / recreation:** Whitchurch-Stouffville assistive devices at Town facilities (a Hoyer
  lift and an aqua wheelchair at the municipal pool decide whether a family can use it at all) ·
  Georgina B.A.S.E. Camp ⚠ *"staff are unable to assist with toileting, medication administration
  or feeding"* and a **five-day application window** · Georgina inclusion supports (free "caregiver
  or volunteer" admission; ⚠ a separate paid **Adapted Membership** gate for adapted swim, which
  appears nowhere else in York) · King Inclusion Membership ⭐ **the ordering trap that costs money:
  "Do not register for the camp that you requested support for until support has been confirmed by
  the Township"** · King adaptive equipment (Hippocampe all-terrain wheelchair at Cold Creek) ·
  Aurora **Mediator Passes** and Aurora Inclusion Services (two weeks' notice; biennial intake).
- ⭐ **THE HIGHEST-LEVERAGE INSTRUCTION ON THIS WHOLE SHELF:** the free-companion benefit exists in
  at least five towns under five different names — Aurora **"Mediator"**, Vaughan "Support Person
  Access", Markham and King "external support person", Georgina "caregiver or volunteer". **No
  caregiver searching "support person" finds the word "Mediator".** Every row must carry the local
  name AND a plain-language alias.
- **Waste:** Vaughan Medical Waste Exemption (20 extra bags/year, physician-signed, **year-round
  intake — the only one of its class in York with no window**, and ⭐ a dignity provision worth
  quoting: *"To protect your privacy, all tags provided are standard City of Vaughan garbage
  tags"*) · Aurora Assisted Recycling and Garbage (dialysis-waste allowance; ⚠⚠ it lives on the
  ACCESSIBILITY page inside a collapsed accordion, not on any waste page — a discoverability failure
  that belongs in the row) · **Markham is a REJECT as a row and a MUST-CARRY as prose**: no
  application, no gate, but *"There is no bag limit"* plus *"Small privacy bags for personal garbage
  items, 4 bags per collection"* — saying "Markham has no medical-waste exemption" would be true and
  useless. · **Region-wide depth fact:** the Region's own Bindicator says *"Adult Incontinence
  Products — Please place this item in the green bin"*, which removes volume from a capped bag limit.
- **East Gwillimbury Accessible Parking Exemption** — explicitly covers *"Residents or visitors"*.
  ⚠ The trap: an Accessible Parking Permit does **not** beat EG's 2-6am overnight on-street ban, and
  permits are void during snow events. ⏰ It sits inside a one-year parking pilot begun 2026-05-01 —
  set the ~May 2027 trigger.
- **Libraries (5 rows):** Aurora VLS+CELA (⚠ VLS is explicitly rationed by *"availability of
  volunteers"*) · King CELA · East Gwillimbury Home Library ⭐ **whose gate must not be narrowed —
  *"Do you struggle to get to the library due to any sort of limitation?"*, extended to "busy
  families, shift workers"; EG deliberately does not require a disability** · Georgina VLS (⚠ *"VLS
  volunteers are not authorized to transport VLS patrons"*) · Whitchurch-Stouffville. **The
  cross-town shape to preserve: two of nine systems offer no home delivery at all (King and
  Whitchurch-Stouffville) and in both cases CELA is the only substitute — which covers a print
  disability but NOT a mobility-only case.** · Newmarket PL support-person waiver + VLS (**ship at
  MEDIUM currency**: the "Updated: August 12, 2026" banner is a site-wide alert about painting a
  staircase, not a date on the content) · Vaughan PL's four collections (ASD Tools, Cognitive Care
  Kits, Dyslexia Toolkits, CELA) + *"program admission fees are waived for support persons"* ⚠ ship
  as depth, not as current — no dated signal exists.
- **East Gwillimbury water/wastewater deferral** — a SECOND deferral we carry nothing about:
  *"The Town also has a similar deferral option for water/wastewater."* **EVIDENCE:** the form's own
  eligibility prose is unread. ⛔ Do NOT infer it from the property-tax row — that is the exact
  mistake the tax-deferral correction exists to fix.

### A6. Provincial and cross-area rows that are not York's to ship
- **The Extended Health Benefit (EHB)** — open-ended (not six months), triggered by **CPP/OAS/EI**
  income, for people with *"high prescription drug or other health-related costs"* who leave income
  assistance. ⭐ For a disabled adult who ages or earns off assistance with high drug costs this may
  be the single most valuable thing in the OW benefit set, **and neither York nor Antonio mentions
  it.** It is PROVINCIAL: it renders into the shared core, so it belongs to a core batch with a core
  gate, not to an area build.
- **The LTC Rate Reduction** shipped as depth inside `prog_york_short_stay_respite`; it is
  provincial in substance and may deserve its own core row.
- **Caledon / Dufferin Project Lifesaver** — handed to Peel as a lead, with its scope caveat: the
  catchment is *"Caledon or Dufferin County"*, **wider than Peel and narrower than Peel-wide**, and
  Dufferin is not one of our twelve areas. Brampton and Mississauga are not in it.
- **⭐ CWELCC AS A CAMP-SUBSIDY MECHANISM, and it is not a York quirk.** A disability camp run by a
  **CWELCC-enrolled licensed child-care operator** carries the capped rate for ages 2-5. Measured at
  Kayla's Children Centre: **$585 against $3,312 for the same five-week session — 82% off, roughly
  $2,700 per child per summer.** Nobody on the sweep named it. **Check it against every carried and
  candidate camp with a licensed-daycare operator, in York and in the other eleven areas.** It is
  the largest single dollar figure this verification surfaced, and it is a mechanism, not a
  programme — which is exactly what a per-row sweep cannot see.

---

## B. EVIDENCE — a named test fails; one load or one call closes it

| item | what is verified | what fails |
|---|---|---|
| **Kayla's Children Centre** | 6 weeks to 21 years; licensed daycare + accredited high school + on-site therapy clinic + **overnight and weekend respite** + adapted sports + hydrotherapy pool; /about/ page-dated **2026-05-28**; ⭐ *"therapy clinic open to the public - no diagnosis or disability necessary"*; **CWELCC-capped camp** (above); a **$50/night respite apartment** | **TEST 5 — no domain, phone or address is recorded anywhere in the verification files.** A row with no door is not a row, and the TLD-guess rule forbids inventing one. One page-load closes it. |
| **Vaughan Fire and Rescue Vulnerable Persons Registry** | *"Please note: the City's registry is separate from York Regional Police's registry"* → **register TWICE**; *"the list is retained for a period of one year from the date received"* → an unrenewed entry silently disappears | **TEST 2 — no URL captured; vaughan.ca is browser-lane-only again as of 2026-08-20.** The load-bearing facts SHIPPED as prose inside `prog_yrp_vulnerable_person_registry` rather than as a row with an invented link. |
| **ADAPT (transportation)** | named in the assembled York wheelchair-transport picture | **nothing else.** No verification file carries an operator, catchment, gate, contact or URL. **Do not build it from the name.** |
| **Y080 Kinark's York sites** | the 2026-02-18 discontinuation SHIPPED as depth on `loc_kinark_central_east` | its currency leg counted ~30 clinicians at the **Thornhill site that closed 2026-03-31**. Rebuild required before any York Kinark row: drop Thornhill, drop the clinician count as a currency leg, delete SLP/OT/Psychological Assessment from every service list, re-verify the remaining four sites against Kinark's own pages. |
| **Vaughan accessible taxis at meter rate (Y404)** | passes the disability-relevance rule — a meter-rate guarantee that exists *because* the vehicle is accessible | **NV-HOLD + PHONE.** The rendered page was regexed for any broker, operator or booking number: **no match**, and the sentence is historical (*"was the first municipality... to provide"*). It asserts a three-municipality catchment with nothing to call, and given no disability fare and no scrip, a wheelchair user is the worst family to hand a dead end. |
| **Y407 "no sensory kit in eight of nine libraries"** | ⛔ **REFUTED — DO NOT SHIP AT ANY COUNT.** Whitchurch-Stouffville publishes a catalogue collection literally named `collection:"Sensory Kit"`; Georgina lends C-Pens, explicitly framed for *"dyslexia, vision impairments, or other reading challenges"* | the nine systems **were not checked the same way** — accessibility pages for four, Library-of-Things for two — and **both false absences are in the accessibility-page group while both real collections live in the Lendery.** Richmond Hill's enumeration is not reproducible (JS-rendered); King, Newmarket and Markham were never tested by anyone. **Send it back for a Lendery-scoped re-sweep of all nine with a keyword list containing `sensor\|kit\|autis\|dyslex\|adaptive\|C-Pen\|fidget\|weighted\|communication`.** |
| **Y400 Newmarket PL currency** | content fine | its "first-party dated" leg is a site-wide alert about painting a staircase. **Ship at medium.** |

---

## C. UNVERIFIED — never taken to the bar. Shelve as UNVERIFIED, not as verified.

**These are the York pass's stated coverage gap, and the cause is recorded rather than hidden: the
providers cluster's sub-agent spawn was refused (`Concurrent subagent limit reached`, 2026-08-20
08:57), so that cluster ran at orchestrator capacity alongside assembly.**

1. **⛔ Ten registry-currency rows were never reached** — **Y081, Y083, Y084, Y085, Y086, Y087,
   Y088, Y091, Y092, Y093.** They remain `NEEDS-VERIFICATION` on registry-only currency. Nothing
   about them is verified.
2. **Eighteen SHIP provider rows were not individually re-driven** — Y002 Y004 Y090 Y106 Y108 Y110
   Y111 Y115 Y203 Y205 Y209 Y220 Y222 Y229 Y234 Y251 Y270 (Y284/Y285 were later driven and their
   findings shipped as `loc_routes_cc` and `loc_chats`). **They remain at the register's
   disposition, unverified by this pass.**
3. **Mackenzie Health's five OAP stream pages were not walked.** Correction C4 — *"York-Simcoe Brain
   Injury Services is a stream inside Mackenzie Health's Centre for Behaviour Health Sciences, not a
   free-standing agency"* — stands verified, but its OAP siblings are unswept, and **Mackenzie
   Health has no row of its own** (it appears in `data/` exactly once, inside `loc_ysan`'s member
   list). Acquired brain injury has almost no York content; the ABI facts that ARE verified shipped
   inside `prog_york_adult_day_programs`.
4. **The YSAN 10-vs-11 membership count is unresolved and must stay so** until YSAN's **own**
   membership page is read. One member's number against another's is not decisive.
5. **The Shadow Lake fee ladder and the paused-fund contradiction were not re-verified 2026-08-20** —
   they stand on 2026-08-19 work. Both are build-critical and both are traps: the booking platform
   under-states the price by **2.4×** (the operator publishes a six-tier support ladder, 1:1 $5,500
   down to 8:1 $2,250, and the platform lists only the 8:1 tier), and ⛔ **do not tell a family a
   Shadow Lake subsidy exists** — the camp's own fee page says *"Financial assistance through Shadow
   Lake is not available at this time"* and routes to a fund whose own page says it is **paused until
   October 2026**, while the camp still advertises a September 30 deadline. Also: every 1:1 session
   is `Closed` for the whole of fall 2026, so for the highest-needs family the honest August answer
   is "not this year". ⚠ `shadowlakecentre.ca/camp-fees` 404s — do not guess it again.
6. **Georgina Island's ODSP Employment Supports delivery-site status remains OPEN** — four
   independent nulls. **Do not close it in either direction without a source.** The Chippewas of
   Georgina Island First Nation administers its own Ontario Works (corroborated by MCCSS's own
   office locator for L0E 1R0) and **that provider row was not built** — it is a real gap, because
   "social assistance in York is administered by York Region" is wrong at that address.
7. **`marchofdimes.ca` could not be read by any fetch lane**, so Y271/Y272 (Brain Injury Outreach,
   Aphasia and Communication, Richmond Hill) hold as **blocked, not negative**, and the MoD
   toll-free conflict stays PHONE.
8. **Not built and named here so they are not lost:** the Employment Ontario York provider roster
   (14 entries; ⚠ **Corbrook and Deaf Services carry Toronto `M` addresses UNDER the York catchment
   tag — write it as "serves York; you travel to Toronto"**; Achev, Deaf Services and Stride are new
   provider rows; **Stride is listed as "Mobile Community Services"**, which is itself the answer for
   someone who cannot travel) · Catulpa's three York-catchment programmes (Regional Complex Care
   Services, the **Regional Service Resolution Process** with its York route `ccc@yssn.ca` /
   905-898-1171 — *the named next step when a York family is stuck, and Layer 1 cannot answer it
   today* — and **FASD Key Services**, a diagnostic category with no York row at all) · Mary Centre
   (**York gets community connections ONLY; Mary Centre homes are Toronto and Peel, and respite
   carries a fee** — the pool's guess was half wrong on the half that would hurt) · Oak Valley
   Health Child Development Programs as a provider row · Vision Loss Rehabilitation Canada Newmarket
   (1091 Gorham St Suite 202 — **a York office, which refutes the "no York-located CNIB/VLRO office"
   closure**) · YRP Remote Care Monitoring.

---

## D. The PHONE ledger — 20 items, no calls made

Not shelved work: **questions no amount of reading can answer.** Ranked, the four that block the
most answers:

1. **Home Repair — Access York 1-877-464-9675 → Housing Services.** Does it still run? Is the cap
   still $7,500 / $15,000 lifetime? What are the current indexed thresholds? Is there a live URL?
   *Six negative legs and no termination record; the Commissioner holds delegated approval, so a
   wind-down leaves no paper.* **Absence of records is not cancellation.**
2. **Housing with Supports — which door, and is the home accessible?** Call each of the 21 homes.
   Second call, Access York: **the per diem and the personal allowance**, both unpublished, and the
   income test is *defined* in terms of them; and is the $10,000 asset limit still the figure?
3. **Georgina Revenue — revenue@georgina.ca · 905-476-4301.** Is there a tax-deferral deadline?
   Eight towns publish Sept 30 and Georgina publishes none, on its page or its 2026-07 form. ⚠ **Sept
   30 is 41 days out from 2026-08-20.** *A deadline cannot be inferred from neighbours.*
4. **Employment Ontario SSM — EOWorks 1-888-353-8140.** Who holds the York SSM contract today? The
   only dated artefact gives "April 2022 - March 2024 + 2 years extension", expired March 2026; WCG's
   own page claims the role in the present tense and is undated. **Three agents have hit the same
   wall on the same document. Do not infer.**

Then: York vision-care caps still current? · Adult Day Programs daily fee and subsidy criteria (ext.
76079) · Breast Pump cap · Sutton clinic days and hours (an availability confirm, no longer an open
question) · LOFT Crosslinks van text line 416-274-4972 · York Emergency Assistance for drug costs ·
CTN Family Fund cap and criteria · Personal Medical Information Kit stock · **YSSN safe beds without
police involvement — this decides whether we can offer it to a caregiver at all** · MoD York
toll-free (dial both) · YRP Project Lifesaver fee and battery cost · YRP VPR fee (Halton's is free;
**do not infer**) · Wayne's Cup age gate (18-64 vs *"over the age of twenty-one"*; site untouched
since 2020) · Clarico Place $76/day on a © 2024 page (⭐ and its **Saturday Respite Program at
$50/day**, a purchasable respite option of exactly the kind Passport dollars are spent on, which the
register does not carry at all) · CHATS Mobility Plus carve-out (2021 document) · Tony Wong Place
55+ → 30+ · Home on the Hill supportive housing *"currently full"* · Markham Recreation's unpublished
fee-assistance programme · Vaughan 1:1 support charge and RecAssist/PLAY stackability · Markham PL
Work Experience Program · Vaughan's accessible-taxi broker.

---

## E. Standing method notes this build acted on, kept where the next area can find them

1. **First-party is not current.** York links three first-party documents as live guidance with three
   different vintages, and one is actively wrong. **Date every York fact to its own document, and
   never ship a York PDF's contents as a block.** This is the exact inverse of the Kinark case —
   there a third-party registry outlived a closure; here a service manager's own live-linked document
   outlives the province's rule change. Both directions are live in York simultaneously.
2. **`york.ca` returns `Last-Modified: <now>` on every HTML page.** No york.ca HTML page can supply
   a currency date; York currency comes from the `/media/` PDFs, whose `/CreationDate` and `/ModDate`
   are real.
3. **A block response varies in size AND status code — only the BODY is a detector.** Measured on one
   day: `marchofdimes.ca` returned a 212-byte 200 to one agent and an 847-byte 200 to another;
   `cilt.ca` returned a 403 where the day before it returned a 200 of 482 bytes; `r.jina.ai` beat
   `vaughan.ca` one day and not the next. **"Host X is reachable via lane Y" has a short half-life
   and must carry the date it was measured.**
4. **An N-site absence is only as good as its WORST site's method** — a mixed-method enumeration is
   not an enumeration (Y407).
5. **A negative from a subtree walk must name the subtree it walked** — the YRT Support Person
   Assistance Card was invisible to a `/fares-and-passes/` enumeration because it lives under
   `/schedules-and-maps/`.
6. **A date is currency evidence only when it is attached to the CONTENT being cited** (a staircase
   -painting banner, a 404 page's own date, a league calendar standing in for a club's).
7. **Enumerate by FACILITY, not by operator** — 40% of York-facility programmes have an out-of-York
   operator, and every prior modality filtered on operator. The `camp_subsidy` and `respite_provider`
   cells were assessed against a systematically incomplete set.
8. **Template placeholders in a contact block are the cheapest test of a live-but-unmaintained site**
   (Langar Seva still publishes `(+91)-1231231231` and `info@website99.net`).
9. **A TLD or path guess produces false absences and false doubts** — `hillhousehospice.ca` hid the
   live `.com`; `ontariocamps.ca` would have falsified the entire camp axis.
10. **Shipping a row can ARM a dormant defect in another area's row.** York's Project Lifesaver row
    made the carried Halton sentence reachable and wrong; **the fix shipped in the same commit.**
