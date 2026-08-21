# p13a — independent second witness on 17 single-modality Ottawa SHIP proposals

Sub-agent A of `13_pass2_index_snowball`. Model: **claude-opus-5** (named explicitly on spawn).
Assigned: O075 O076 O085 O102 O107 O154 O162 O172 O174 O210 O247 O260 O283 O285 O299 O313 O322.
Status: IN PROGRESS — re-saved as work proceeds. All quotes below are from bodies I actually read.

Method note: a second witness must be a DIFFERENT KIND from the pass-1 finder's modality.
- Pass-1 index finds (02_211index) → I went to the **organisation's own live site**.
- Pass-1 own-site finds (04/06/08/09) → I went to an **index/registry record**, principally
  `champlainhealthline.ca` (plain `curl --compressed` + browser UA; no proxy, no browser needed),
  reading the in-region run off the `rptRegionalServices` repeater id, never off the alphabet restart.

---

### O075 — Personal Choice Independent Living / Choix personnel vie autonome
- **Verdict:** CORROBORATED-WITH-CORRECTION
- **Second witness:** **the organisation's OWN live site** (pass 1 had only index records, and its own
  register row marks both as "WebSearch-sourced, not directly browser-loaded").
  `https://www.pcilcpva.org/` → HTTP 200, 1,316 bytes (a frameset-era splash with an English/French
  image map, no prose). `https://www.pcilcpva.org/English/index.php` → **HTTP 200, 2,661 bytes**, real
  prose. Quoted: *"Today, PCIL/CPVA offers 24 hours attendant living services for adults with a physical
  disability and assisted living services for seniors in the community through our Assisted Living
  Services (ALS) program."* and *"Concerned with the lack of housing alternatives for young adults with
  physical life challenges … In December 1975, the Pullen Avenue Group Home opened its doors."*
  I also loaded the healthline record the register cites but never opened:
  `https://www.champlainhealthline.ca/displayService.aspx?id=208805` → 200, 17,862 bytes.
- **What it adds or changes:**
  1. **The own site independently confirms the register's most important caution.** The register warns
     the "Assisted Living Services Program for high-risk seniors is a DIFFERENT population, not
     disability-hooked, do not conflate." PCIL's own words split the two the same way in one sentence:
     *"attendant living services for adults with a physical disability AND assisted living services for
     seniors."* Keep the caution; it is now two-source.
  2. **AGE — correction.** Register: `ages = not confirmed exactly, framed as adult (18+ implied)`.
     Healthline 208805 eligibility, verbatim: *"Individuals 16 years and older living with a permanent
     disability"*. The floor is **16, not 18**. This matters — a 16- or 17-year-old is inside our
     population and the register would have hidden them.
  3. **HOOK — a real divergence between the two sides, both quoted.** Register's hook is *"attendant
     services for persons living with a physical disability"*. Healthline's **service description** says
     *"Housing and Attendant Services for persons living with a physical disability"* but its
     **eligibility field** says *"…living with a permanent disability"* — no "physical". Per the brief's
     37%/eligibility-prose rule the eligibility field is the filter, so the gate may be broader than
     "physical". Unresolved from two sources; the org's own site says "physical". Flagging, not deciding.
  4. **COST — register says "not confirmed".** Healthline: *"Rent geared to income at Bronson and
     Carpenter locations * the person must be on the housing registry list if subsidy is needed. The
     Housing Registry can be reached at 613-526-2088"*. This is a **second building (Carpenter)** the
     register does not carry, and a **third-hop** (Social Housing Registry, 613-526-2088) on top of the
     VHA hop. The real route for a subsidised unit is PCIL → VHA (613-238-8420) → Housing Registry.
  5. Adds fax 613-238-8551; hours *"Daily 24 hours"*; *"Designated Agency under the French Language
     Services Act"* with the note *"Only offered at Bronson Ave Site"* — i.e. **French service is
     site-specific**, a fact a francophone family needs.
- **Currency evidence:** healthline record: *"This information was last completely updated on September
  25, 2025"*. ⚠ The **own site is the stale side**: its footer reads *"Copyright © … 2019"* / *"2020"*
  and its only external link is an image map to `champlainlhin.on.ca` — the Champlain **LHIN**, an
  entity wound up in 2021. Wayback CDX confirms the homepage has been served essentially unchanged
  since at least 2023-09-05 (captures 2023-09-05, 2024-01-19, 2024-05-21, 2024-06-27, 2024-09-11,
  2025-01-19, 2025-04-23, all 200).
- **Notes for the verifier:** existence and catchment are settled from two kinds of source. Currency
  rests on the healthline record (Sept 2025), NOT on the org's own site, which is a documented-stale
  surface. Contact the register carries from the index (Liney Jones, Operations Manager,
  liney.jones@pcilcpva.org) is confirmed on healthline but is a named individual — treat as ageing.
  Take the **16+** floor and the **Carpenter site / Housing Registry** hop into the row.

---

### O076 — Carleton University / Algonquin College Attendant Services
- **Verdict:** CORROBORATED-WITH-CORRECTION — and this is the highest-value block in my set for a family.
- **Second witness:** **the organisation's OWN live site** (pass 1 had index records only).
  `https://carleton.ca/attendant-services-program/` → **HTTP 200, 27,315 bytes**. Quoted:
  *"Ottawa's Algonquin College and Carleton University offer attendant and personal care services,
  24-hours per day, 12 months of the year at no cost to students with physical disabilities living in
  residence"*.
  `https://carleton.ca/attendant-services-program/apply-to-the-program/` → **HTTP 200, 28,919 bytes**.
  Also loaded the index record for the other side: healthline `displayService.aspx?id=209299` → 200,
  17,953 bytes.
- **What it adds or changes:**
  1. **ROUTE — the register says `route = not confirmed precisely`. It is now fully confirmed**, and it
     is not what the register guessed (it guessed "likely via Centre for Accessible Learning at
     Algonquin"). The own site publishes a **seven-step formal process**: Step 1 online application
     form → Step 2 Direct Services Manager sends Intake Form + medical documentation forms → Step 3
     applicant returns them by email → Step 4 Direct Services Manager **and Nurse Supervisor from
     Health and Counselling Services** review and schedule an intake interview → Step 5 interview →
     Step 6 individualized service plan built → Step 7 services offered.
  2. **DEADLINES — a hard, dated gate the register has no idea about.** Verbatim: *"Returning students
     are required to apply for the following year by **May 1**. New students are required to apply by
     **May 15**. Summer residents are required to apply for service by **March 1**."* Plus: *"After
     these dates, students that apply after the deadline may be placed on the waiting list"* and
     *"Completed applications do not guarantee that services will be provided."* A family reading our
     row in June has already missed the year.
  3. **ANNUAL RE-APPLICATION.** Verbatim: *"Clients of the Attendant Services Program are required to
     **re-apply each year** and meet with the Nursing Supervisor … and the Manager of Direct
     Services."* Also: someone away *"for one or more semesters (not including summer)"* is treated as
     a **new** client, not a returning one.
  4. **COST — correction.** Register: `cost = no cost to student — funded through health system`.
     Healthline fees field, verbatim: *"**None for Ontario Residents * Non-Ontario residents will be
     evaluated individually**"*. Free is conditional on Ontario residency. Both sides quoted.
  5. **AGE — correction.** Register: `ages = post-secondary (typically 18+, no upper bound stated)`.
     Healthline eligibility: *"**Adults 16 years and older** * Algonquin College or Carleton University
     students with a physical disability living in residence"*.
  6. Adds the apply URL `https://carleton.ca/attendant-services-program/apply-to-the-program/`, the
     named ED **Matthew Cole** (matthew.cole@carleton.ca), fax 613-520-2364, a **crisis line
     613-520-4444**, hours *"Administration: Mon-Fri 8:30am-4:30pm * Program: Daily 24 hours"*, and the
     scope limits: attendants **will not** assist with *"shopping, homework, wake-up calls, cleaning up
     after guests, moving"*.
  7. The own site adds a caveat worth carrying: *"In addition to applying to the Attendant Services
     Program, academic and housing applications are separate."*
- **Currency evidence:** healthline record: *"last completely updated on **November 25, 2025**"*, and it
  carries a current named ED. The own site's *News* rail is stale (newest item Monday, May 27, 2019),
  but the **apply page** is live-current (deadline structure, virtual meetings, "This will be done
  virtually"), so the stale news rail is not evidence of a dead programme.
- **Notes for the verifier:** all six tests now clear from two kinds of source. The May 1 / May 15 /
  March 1 deadlines and the annual re-apply are the operational facts worth the row.

---

### O085 — Aphasia Centre of Ottawa
- **Verdict:** CORROBORATED-WITH-CORRECTION — and the correction is material to how we describe it.
- **Second witness:** **the organisation's OWN live site** (pass 1 had index listings only, and the
  register row states `urls = not stated`). `https://www.aphasiaottawa.org/` → **HTTP 200, 21,582
  bytes**, final URL `https://aphasiaottawa.org/`. Also loaded the index side for comparison:
  healthline `displayService.aspx?id=210702` → 200, 20,934 bytes.
- **What it adds or changes:**
  1. **DELIVERY MODEL — the register describes a place; the org describes a virtual service.** Own
     site's lead banner, verbatim: *"**We provide Virtual Aphasia Services in Eastern Ontario**"* and
     *"Individual, Group, and Family/Caregiver Support in Ottawa and Eastern Ontario"*, then *"With
     Virtual services, we can get started very quickly."* Healthline agrees and is more precise:
     *"Virtual Communication and Counselling Groups"*, *"Individual Speech-Language Therapy (**Virtual
     or in person**)"*, *"Caregiver Support Groups (Primary Progressive Aphasia-PPA only Virtual)"*,
     *"Workshops and Information Sessions (Virtual)"*. So: **individual therapy can be in person; the
     groups are virtual**. The register's Merivale Rd address is real but is not where most of the
     service happens.
  2. **CATCHMENT is far wider than the register's "Ottawa area".** Healthline Area Served, verbatim:
     *"Lanark County ; Renfrew County ; Stormont, Dundas and Glengarry United Counties ; Prescott and
     Russell United Counties ; North Grenville ; Ottawa (City of)"*.
  3. **AGE — the two witnesses DISAGREE, both sides quoted.** Healthline eligibility: *"**Individuals
     18 years and older** with aphasia as a result of stroke or other acquired brain injury or a person
     with primary progressive aphasia due to a neurodegenerative disease, and their families"*. The
     org's own site: *"**Aphasia can happen at any age**."* The register said "not age-gated in what was
     read". Read the org's line as awareness copy and healthline's as the intake gate — but a verifier
     should not record "no age gate" from the own site's slogan.
  4. **COST — register says "not confirmed".** Healthline: *"**Set fees * sliding fee scale**"*. Not free.
  5. **HOURS — correction.** Register: *"Mon-Fri 9:00-5:00"*. Healthline: *"**Mon-Fri 9am-4:30pm**"*.
  6. **ROUTE — register says "direct contact"; both witnesses give a real route.** Own site: *"Download
     and Fill out the Referral Form … Email the form to [the main ACO address] … Virtual Intake
     Assessment"*. Healthline: *"Referrals accepted by a speech-language pathologist, a social worker or
     other qualified health professional * **Self referral also accepted** by person with aphasia,
     family member or friend"*. Self-referral is explicitly permitted — a high-value fact.
  7. Adds info@aphasiaottawa.org, fax 613-567-8930, ED **Gillian Gailey**, Education and Outreach
     Coordinator **Emilia Perri** (613-627-2586). ⚠ healthline prints the ED's email as
     `gillian@aphasiattawa.org` — **one "o" short of the domain**, almost certainly a typo in the index;
     do not carry that address.
- **Currency evidence:** two independent dated signals. Healthline: *"last completely updated on **April
  17, 2026**"*. Own site carries **live, time-bound fundraising**: *"Plant Fundraiser — Fall Sale on
  now"* and a *"Comedy Night"* with a *"Buy Your $21 Ticket!"* call to action — an organisation running
  a fall 2026 event calendar is operating. (The register's "CanadaHelps + caredove" signal, which it
  itself graded weak-to-medium, is now superseded.)
- **Notes for the verifier:** describe this as an **Eastern-Ontario virtual service with an Ottawa
  office**, not an Ottawa drop-in centre. Carry 18+, sliding-scale fees, self-referral, and the
  downloadable referral form.

---

### O102 — Miracle League of Ottawa
- **Verdict:** ⚠ **COULD-NOT-CORROBORATE — and the currency evidence points the wrong way. Do not ship
  on the register's "high confidence / multiple independent citations" as it stands.**
- **Second witness:** attempted **the organisation's own live site** (pass 1 was index/citation-only and
  the register row records `urls = not stated`). `https://www.miracleleagueofottawa.ca/` → HTTP 200,
  24,088 bytes — **but the 200 is the blocked/hijacked variant the brief warns about: the final URL is
  `https://thehomeshare.com/`**, an unrelated home-decor content farm. Quoted from the body actually
  returned: *"Home - TheHomeShare"*, *"30 Stunning Vaulted Ceiling Designs Ideas for Your Modern
  Home"*, *"21 Gorgeous Pink Couch Living Room Ideas You'll Love"*. Nothing about baseball, Ottawa or
  disability. **The domain no longer belongs to the organisation.**
- **What it adds or changes:** the register's row rests on citations, an address (3659 Navan Rd) and a
  fee ($40/session, $60/both sessions) with `currency_evidence = multiple independent citations` — and
  per the brief, *"a page that exists is not evidence that a program runs"* and citations are not
  currency evidence at all. The registry check moves the other way:
  **Wayback CDX** (`web.archive.org/cdx/search/cdx?url=miracleleagueofottawa.ca…`) dates the
  disappearance. Last homepage capture returning **200**: `20230601222142 http://miracleleagueofottawa.ca/ 200`.
  Every capture after that is a redirect: `20231023202657 https://www.miracleleagueofottawa.ca/ **301**`,
  `20240822050154 … **301**`, `20241124210042 … **301**`, `20250410020505 … **301**`. Deep content pages
  (`/board-of-directors/`, `/team-coaches/`, `/player-of-the-week/`, `/rules-and-regulations/`,
  `/canteen/`, `/donate/`, `/fr/`) all last returned 200 in **March–June 2023**; the PDFs
  (`Player-Registration-Form.pdf`, `MiracleLeagueDonationForm_1311.pdf`, `Sponsor-Book-Jan-2014.pdf`)
  were **301** by July 2024. So: the organisation's web presence went dark between **June 2023 and
  October 2023**, and the domain has since been re-registered by a third party.
- **Currency evidence:** none in favour. The only dated artifacts I could reach point at a **mid-2023
  shutdown of the org's own surface**.
- **Notes for the verifier:** I am **not** asserting the league is defunct — the brief is explicit that
  a domain probe does not settle liveness and that a lapsed domain often hides a live successor (the
  "dissolved United Way had merged, same office" case). What I *am* asserting, with method named, is
  that **the register's currency evidence for O102 does not exist**, and that the one first-party
  surface it ever had died ~2023. Before this ships someone must find a live operator — the most
  likely shapes are (a) a Rotary/Optimist club that owns the Navan diamond, (b) an East-Ottawa
  minor-baseball association hosting the league, or (c) a City of Ottawa facility record for 3659
  Navan Rd. **This one should be pulled from the single-modality SHIP pile into a targeted liveness
  check.** A stale-but-live-looking row is exactly the failure mode the brief names.

---

### O154 — Special Services at Home (SSAH), MCCSS Eastern Regional Office
- **Verdict:** CORROBORATED-WITH-CORRECTION — **the register's flagged postal-code unknown is now
  resolved, and one load-bearing quotation in its rationale does not survive re-reading.**
- **Second witness:** two, of two different kinds.
  (a) **First-party, dated:** `https://www.ontario.ca/page/special-services-home` → HTTP 200, 38,463
  bytes; footer verbatim *"Updated: **April 01, 2026** / Published: April 19, 2021"*.
  (b) **First-party contact register:** `https://www.ontario.ca/page/regional-offices-ministry-children-community-and-social-services`
  → HTTP 200, 30,189 bytes.
  (c) **Index record pass 1 never opened:** healthline `displayService.aspx?id=**212548**` (MCCSS Ottawa —
  ACSD / Special Services at Home) → 200, 18,367 bytes. (Pass 1 used 212545, the generic regional-office
  record; 212548 is the SSAH-specific one.)
- **What it adds or changes:**
  1. ✅ **POSTAL CODE RESOLVED — the register's open question.** Register: *"347 Preston St 3rd Floor,
     Ottawa ON (K1S 2T7 or K1S 3H8 — see rationale)"*, unresolved. Both sides now quoted:
     • ontario.ca regional-offices page, East region: *"347 Preston Street, 3rd floor / Ottawa, Ontario
       / **K1S 3H8** / Tel: 613-234-1188 / SSAH / ACSD Fax: 613-787-5284 / Toll-free: 1-800-267-5111"*.
     • healthline **212548**: *"347 Preston St, 3rd Flr / Ottawa, ON / **K1S 3H8**"*.
     • healthline **212545** (the record pass 1 used): *"347 Preston St, 3rd Flr / Ottawa, ON / **K1S
       2T7**"*.
     Two of three, including the **first-party ministry page**, say **K1S 3H8**. K1S 2T7 is the postal
     code of **351** Preston St — the ODSP office next door (see O162) — so 212545 has almost certainly
     copied its neighbour's code. **Use K1S 3H8 for 347 Preston.** The register's SSAH/ACSD fax
     613-787-5284 is confirmed verbatim by ontario.ca.
  2. ⚠ **A LOAD-BEARING QUOTE IN THE RATIONALE IS NOT ON THE PAGE.** Register rationale, presented as a
     quotation from ontario.ca: *"Applications are processed by the MCCSS regional offices directly...
     The program is not administered through Developmental Services Ontario (DSO)."* I read the full
     rendered body of `ontario.ca/page/special-services-home` today: the string *"not administered"*
     occurs **0 times**; *"processed"* occurs **once**, and that occurrence is about invoice payment
     timelines (*"30 business days … for payment to be processed"*), not about applications. The
     **substance** of the register's point survives — the page says *"You can also download a paper copy
     of the SSAH application to fill out and send to **your local regional office of the Ministry of
     Children, Community and Social Services**"* and *"If you have any questions or need help, please
     contact your local ministry regional office"*, and DSO is mentioned **only** in the transition
     context — but the **quotation marks must come off**. Per the brief, a correction quotes both sides;
     both are above.
  3. **A NEW, HIGH-VALUE TRANSITION FACT the register does not carry**, verbatim from ontario.ca:
     *"**Adults with a developmental and physical disability are not eligible for SSAH funding.** It is
     important that families start planning for their child's transition to adulthood long before they
     turn 18."* and *"When SSAH funding is approved for a child who is **17 years old**, staff will:
     suggest appropriate community linkages and resources; for example **Developmental Services Ontario
     (DSO)** local office for access to adult developmental services (for example, the **Passport**
     program), and the **Ontario Disability Support Program (ODSP)** local office; **establish an
     end-date with the family for the SSAH contract**."* That is the SSAH→Passport/ODSP cliff, stated by
     the ministry, with the age it fires. This is the single most useful thing on the page for a
     caregiver and it belongs in the row.
  4. **More operational adds from ontario.ca:** *"You have **90 days** to complete and submit your
     online application"*; *"You can only submit **one application per child** … Submitting duplicate
     applications will result in delays"*; a separate **change-in-circumstance** application exists;
     funding is managed and expenses submitted through **MyDirectPlan** (`www.MyDirectPlan.com`,
     support@MyDirectPlan.com, 1-844-637-6371, Mon–Fri 10:00–18:00 EST); *"**30 business days** from the
     date your completed invoice is received … for payment to be processed"* plus 3–5 business days to
     deposit (7–10 if mailed); banking changes go through your **Special Agreements Officer**, not a
     call centre. The register's eligibility quote is confirmed verbatim on ontario.ca.
  5. **CATCHMENT — a nuance, not a contradiction.** The register quotes the 211 record's Champlain-only
     list. ontario.ca's **East region** area served is broader: *"Cornwall, **Durham**, Hastings,
     **Kawartha Lakes**, Kingston, Lanark, Leeds & Grenville, Lennox & Addington, **Northumberland**,
     Ottawa, **Peterborough**, Prescott & Russell, Renfrew"* — but East region runs **three** offices
     (347 Preston St Ottawa; 33 King St W, 4th Fl, Oshawa; 11 Beechgrove Lane, Kingston). The register's
     list describes the **Ottawa office's** share; ontario.ca describes the region. Both are right.
  6. ⚠ **A defect on ontario.ca itself, worth knowing before we route anyone:** the East-region block
     prints tel **613-234-1188** against the **Oshawa** and **Kingston** offices as well as Ottawa.
     A 613 number on an Oshawa office is implausible; treat 613-234-1188 as the **regional** switchboard
     and do not present it as an Oshawa local number.
  7. healthline **212548** adds a concrete benefit list the register lacks: *"travel to doctors and
     hospitals * special shoes and clothing * parental relief * wheelchair repairs * hearing aid
     batteries * basic dental care * drugs * eyeglasses * hearing aids"*, plus *"medical or
     psychological assessment required"* and hours *"Mon-Fri 8:30am-5pm * appointment necessary in most
     cases"*. ⚠ Its **Area Served** field reads *"Renfrew, Frontenac, Hastings, Lanark, Leeds and
     Grenville, and Stormont, Dundas and Glengarry"* — **omitting Ottawa**, in a record for an office
     located in Ottawa. Index data defect; do not read it as an absence.
- **Currency evidence:** ontario.ca *"Updated: April 01, 2026"* (first-party, dated); healthline 212548
  *"last completely updated on May 25, 2026"*; healthline 212545 *"last completely updated on July 2,
  2026"*.
- **Notes for the verifier:** ship, with K1S 3H8, with the quotation marks removed from the DSO line,
  and with the age-17 transition cliff added.

---

### O162 — ODSP Ottawa office (Income Support)
- **Verdict:** CORROBORATED-WITH-CORRECTION
- **Second witness:** an **index record from a different index than pass 1's** — pass 1 had only
  `211central.ca/record/68972585/`; I loaded healthline `displayService.aspx?id=**212537**` ("Ontario.
  Ministry of Children, Community and Social Services - Ottawa - Ontario Disability Support Program -
  Income Support") → **HTTP 200, 19,181 bytes**. I also confirmed the sibling-office structure against
  the first-party ontario.ca regional-offices page (200, 30,189 bytes).
  ⚠ Caveat I owe the verifier: both witnesses are indexes. I could not reach a first-party page that
  publishes the **351 Preston St** address — `ontario.ca/page/social-services-office-locations` **404s**
  (200-status body is the ontario.ca 404 template, 27,512 bytes) and ontario.ca routes address lookup
  through a JS office-finder. So the address is index-corroborated (two independent indexes agreeing),
  not first-party-confirmed.
- **What it adds or changes:**
  1. **Everything the register carries is confirmed verbatim and independently**: *"351 Preston St, 2nd
     Flr / Ottawa, ON / **K1S 2T7**"*, 613-234-1188, 1-800-267-5111, TTY 613-787-3959, fax 613-783-5958,
     *"Mon-Fri 8:30am-5pm"*, IVR 1-800-808-2268, and the apply route *"call direct intake or Ontario
     Works at 3-1-1 (select your language, and then option 4) or 613-580-2400"*. Two indexes, dated a
     month apart, agreeing to the digit. This is the cleanest corroboration in my set.
  2. **NEW — a dedicated applications-only line the register does not have:** healthline Phone Numbers,
     verbatim: *"613-234-1188 * **Applications only 613-787-3951**"*.
  3. **AGE — refinement.** Register hook: *"a substantial physical or mental impairment that is
     continuous or recurrent and is expected to last one year or more"*. Healthline eligibility gives
     the full gate: *"**Individuals 18 years and older who qualify financially and** have a substantial
     physical or mental impairment…"*. The financial test and the 18 floor are part of the gate.
  4. **CATCHMENT — the two indexes DISAGREE, both sides quoted.** Register (from 211central):
     `catchment = 211 record: "Ottawa"`. Healthline Area Served: *"**Eastern Ontario**"*. For an office
     at 351 Preston St, "Ottawa" is the operationally right answer (ODSP assigns by address) and
     "Eastern Ontario" is healthline's coarse regional tag — I'd keep the register's value and note the
     divergence rather than widen it.
  5. **NEW — the benefit list a caregiver actually wants**, verbatim: *"accommodation * basic living
     expenses * prescription drugs * basic dental care"* plus *"eyeglasses * hearing aids * **special
     diet allowance** * diabetic supplies * ostomy supplies * **Extended Health Benefits** * surgical
     supplies * emergency home repairs * **transportation needed to attend medical appointments** *
     **guide dog allowance** * **Upfront Child Care Benefit** * **wheelchair/mobility device repairs and
     batteries**"*. The register carries none of this.
  6. Named staff with direct lines (Senior Manager Jennifer Lajeunesse 613-787-3958; ODSP Managers
     James McGrath 613-787-5271 and Juliet Smith 613-787-4231, all @ontario.ca). Useful for escalation,
     but named individuals age fast — mark low-durability.
  7. **Confirms the register's own rationale.** It says *"Same building/switchboard as the MCCSS Eastern
     Regional Office that runs SSAH — one address, two doors."* Not quite: healthline puts SSAH at
     **347** Preston 3rd floor and ODSP at **351** Preston 2nd floor, sharing the switchboard
     613-234-1188 and the same intersection (*"Rochester St and Hwy 417"*). **Two adjacent buildings,
     one switchboard, two doors** — worth fixing the phrasing, because a family told "same building"
     will walk into the wrong lobby.
- **Currency evidence:** healthline *"last completely updated on **February 4, 2026**"* (register's
  211central record: 2026-01-14). Two dated index records three weeks apart, agreeing.
- **Notes for the verifier:** ship. Fix "same building" → "347 and 351 Preston, adjacent, shared
  switchboard". Add the applications-only line 613-787-3951 and the benefit list.

---

### O172 — CHEO Access Team
- **Verdict:** CORROBORATED-WITH-CORRECTION — **the programme has been renamed/expanded since the
  register was written, and one quoted sentence in the register is not on the page.**
- **Second witness:** an **index record** (pass 1 had the CHEO page only): healthline
  `displayService.aspx?id=**211244**` ("CHEO - Development and Rehabilitation - Ottawa Centre") → HTTP
  200, 18,833 bytes; plus the parent CHEO record `id=211247` → 200, 18,547 bytes. I then re-read the
  pass-1 page itself to adjudicate the differences: `https://www.cheo.on.ca/en/clinics-services-programs/access-team.aspx`
  → **HTTP 200, 43,567 bytes** (plain curl, no proxy needed).
- **What it adds or changes:**
  1. 🔴 **THE NAME HAS CHANGED AND THE REGISTER MISSES IT.** The page's own H1, verbatim: *"**Access
     Team — delivering SmartStart Hub services**"*, and in the body: *"CHEO's Access Team, **now
     delivering SmartStart Hub services**, is available to direct families and physicians to the correct
     care and treatment"*, and *"CHEO and **20+ other Children's Treatment Centres across Ontario** are
     proud to offer SmartStart Hub services … **SmartStart Hubs act as a clear point of entry** and help
     connect families with child development services in their communities."* A family who has been
     told by a school or paediatrician to "call the SmartStart Hub" will not find us if our row says
     only "Access Team". Carry **both** names.
  2. 🔴 **THE REGISTER'S SELF-REFERRAL QUOTE IS NOT ON THE PAGE.** Register, in quotation marks:
     *"SELF-REFERRAL IS EXPLICITLY PERMITTED — 'Families may call directly; physicians and community
     organizations (with family consent) may also refer.'"* That sentence does not appear in the body I
     read. What the page actually says: *"**You will need to complete this form to request services
     from the Access Team**, including SmartStart Hub services"* and *"The Access Team is here to help
     make referrals to services for: children who have missed important developmental milestones…"*.
     The **one** place a direct phone route is stated is First Words specifically: *"Referrals to First
     Words may **also be made directly to the CHEO Access Team by phone at 613-737-2757 or by fax at
     613-738-4841**."* The **substance** (families do not need a physician) is consistent with a public
     online form and with healthline's *"Fill out the Access Team's referral form found on the website.
     Send the completed form by fax or mail"* — but the quotation must come off, and "families may call
     directly" should be narrowed to First Words unless someone finds it elsewhere.
  3. ✅ **The MyChart claim is confirmed and now has an exact URL.** Register: *"Online form at
     mychart.kidshealthalliance.ca (preferred)"*. The page's "Make a referral to CHEO's Access Team"
     link resolves to
     `https://mychart.kidshealthalliance.ca/mychart/publicforms.asp?mode=showForm&formname=cheoaccess`.
     The paper alternative is also exact: `/en/clinics-services-programs/resources/Documents/Accessteamenglish.pdf`,
     *"fax it to **613-738-4841** or send by mail to: Access Team, CHEO, **395 Smyth Road, Ottawa ON
     K1H 8L1**"*.
  4. **ADDRESS — new, and the two witnesses disagree on the last character.** The register carries no
     address for O172. CHEO's own page: **395 Smyth Road, Ottawa ON K1H 8L1**. healthline 211244: *"c/o
     Main Reception / **395 Smyth Rd** / Ottawa, ON / **K1H 8L2**"*. Take the org's own page (**8L1**).
     Note this is **395**, not the 401 Smyth Road that O383 carries for CHEO's main campus — the Access
     Team's mailing address is a different street number and both are correct for their purposes.
  5. **AGES — the register says "infancy through youth; specific ages vary". healthline is exact:**
     *"**Children and youth 17 years and under** who have: missed important developmental milestones,
     like sitting or talking; complex physical and cognitive health issues; simple rehabilitation needs,
     like temporary treatment after a sports injury; **and families who may need a break from caring for
     their child or youth with complex needs**."* The last clause is the respite door, stated as
     eligibility.
  6. **COST — register says "publicly funded (hospital-delivered)". healthline is more careful:** *"**Set
     fees * Covered by the Ontario Health Card**"* — i.e. OHIP-covered rather than free-by-nature.
  7. **CATCHMENT — the two sides disagree, both quoted.** Register (from the CHEO page): *"Ottawa,
     Lanark-Leeds-Grenville, Stormont-Dundas-Glengarry, Prescott-Russell, Renfrew County, and western
     Quebec."* healthline Area Served: *"**Eastern Ontario ; Northern Ontario**"*. The CHEO page itself
     adds the caveat that decides it: *"**Services may vary by region.** CHEO Access Team will support
     families to connect with agencies within their region."* Keep the register's list; add the caveat.
  8. **The service bundle is confirmed and slightly larger than the register's five**, verbatim: *"Clinic
     for Augmentative Communication (CAC), Coordinated Service Planning, Diagnostic Services (assessment
     for autism, developmental and or physical delays), FASD Assessment Clinic, First Words Preschool
     Speech and Language Program, Infant Child Development Program (ICDP), Occupational therapy,
     Physiotherapy, Recreation therapy, **Respite**, **Seating and mobility**, Social work, Speech
     therapy."*
  9. **Doors that are NOT this door** — the page routes four things away from the Access Team, and this
     is exactly the kind of mis-routing our answers cause: Coordinated Service Planning has **its own**
     CSP referral form; CHEO **Autism Services** has its own webpage; the **Ontario Autism Program**
     goes to **AccessOAP**, not CHEO; mental health / substance use goes to **1Call1Click.ca**;
     School-Based Rehabilitation Services (SBRS) has its own referral page. Note the internal tension
     with point 8 — CSP is listed *inside* the Access Team bundle **and** given a separate form.
  10. Adds VP **Jennifer Proulx** (Child Development and Community Services, jproulx@cheo.on.ca), the
     Central Ottawa line 613-737-0871 / fax 613-523-5167, and hours *"Mon-Fri 8am-4pm"*.
- **Currency evidence:** healthline 211244 *"last completely updated on **March 4, 2026**"*. The CHEO
  page carries no visible date stamp (its "Last Updated" string is an empty JS resource label, not a
  date) — so the dated artifact here is the index record, and the SmartStart rebrand is corroborated by
  both (healthline's record predates the rebrand language; CHEO's page carries it).
- **Notes for the verifier:** ship, but rewrite the row: add "SmartStart Hub", drop the self-referral
  quotation marks, add 395 Smyth Rd K1H 8L1, add the exact MyChart form URL, and carry the four
  route-elsewhere doors.

---

### O174 — Integrated Legal Services Office (ILSO), Legal Aid Ontario Ottawa
- **Verdict:** CORROBORATED-WITH-CORRECTION — **and it adds an opening-hours fact that changes the
  advice we would give.**
- **Second witness:** **Legal Aid Ontario's own live site** (pass 1 had only a dated PDF and recorded
  `urls = not stated`). The public page is FacetWP/JS-driven and returns nothing to curl —
  `https://www.legalaid.on.ca/legal-clinics/?fwp_office_type=integrated-legal-services-office` → HTTP
  200, 9,405 bytes containing **no** "Ottawa", "Slater" or "Integrated" in the rendered text (a
  textbook blocked-200). `wp-sitemap.xml` → **404**. I got round it with the **WordPress REST API**, as
  the brief prescribes: `wp-json/wp/v2/search?search=Integrated%20Legal%20Services%20Office` → 200,
  606 bytes, which named the page id, then
  `https://www.legalaid.on.ca/wp-json/wp/v2/pages/11499340` → **HTTP 200, 2,524 bytes**, full content.
  Canonical URL: `https://www.legalaid.on.ca/more/corporate/contact-legal-aid-ontario/ottawa-integrated-legal-services-office-ilso/`.
- **What it adds or changes:**
  1. ✅ **The referral gate — the whole point of the register's row — is confirmed word for word from
     LAO itself:** *"ILSO also provides the following services **upon referral from a community legal
     clinic**: **Ontario Disability Support Payment claims**; landlord-tenant issues."* And in detail:
     *"**Clients who are referred to ILSO by a community legal clinic in Ottawa** can receive legal
     assistance for the following: Appeals of reduction or refusal of ODSP benefits; Suspension or
     termination of ODSP benefits; Assistance with document preparation, negotiations and
     **representation before the Social Benefits Tribunal**."* The register was right, and it is now
     first-party.
  2. 🔴 **NEW AND OPERATIONALLY DECISIVE — the office is open two days a week.** Verbatim: *"**Service is
     available: Tuesdays and Thursdays, 8:30 a.m. to 4:30 p.m.**"* The register has no hours at all.
     Telling a family "call ILSO" on a Monday is telling them to call a closed office.
  3. **NEW — a walk-in advice clinic with no referral gate**, verbatim: *"Do you have a question about a
     consumer protection matter? Do you have questions about your tenancy? Do you need an affidavit
     sworn? You may qualify for our general advice clinic. Hours are **Tuesday and Thursday from 9:00 AM
     to 12:00 PM., first come, first served**."* And separately: *"Staff lawyers can also provide summary
     advice regarding any type of immigration or refugee matter on **Monday, Wednesday and Thursday
     afternoons between 1 p.m. to 4 p.m. (by appointment)**."*
  4. **ADDRESS — correction/completion.** Register: *"1101-275 Slater St, Ottawa"*, no postal code. LAO:
     *"**275 Slater Street, Suite 1101 / Ottawa, ON K1P 5H9**"*. Phone 613-569-7448 confirmed verbatim.
  5. **SCOPE — the register's "Also family law, immigration/refugee, and evictions if clinic-referred"
     is slightly wrong on which items are gated.** LAO's own split: **not gated** — *"Family law;
     Independent legal advice; Immigration and refugee law; Some administrative tribunal matters"*;
     **gated on clinic referral** — *"Ontario Disability Support Payment claims"* and *"landlord-tenant
     issues"*. So family law and immigration are **direct-access**; only ODSP and evictions need the
     clinic. Both sides quoted; this materially changes the advice.
  6. Adds that services are offered in English and French and that ILSO *"arranges for interpreters and
     the translation of documents"*, and that it covers *"detention reviews for clients held on
     immigration matters at the Ottawa Detention Centre"*.
- **Currency evidence:** ⚠ mixed, and the register is the stronger side here. The WordPress REST record
  gives `"date": "2022-12-28T10:33:57"` and `"modified": "**2022-12-28T10:33:57**"` — LAO has **not
  touched this page in over three and a half years**. The register's own currency evidence (*"First-party
  dated PDF, November 2025"*) is more recent than the live page. So: content is first-party and
  unambiguous, but **hours and the two-day schedule should be treated as needing a phone confirmation**
  before we route anyone on them.
- **Notes for the verifier:** ship. Add K1P 5H9, add the Tue/Thu service days, and fix the gated-vs-
  ungated split. Flag the 2022 `modified` date as the one soft spot.

---
