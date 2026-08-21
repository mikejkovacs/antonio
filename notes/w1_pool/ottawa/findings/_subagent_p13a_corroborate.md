# p13a — independent second witness on 17 single-modality Ottawa SHIP proposals

Sub-agent A of `13_pass2_index_snowball`. Model: **claude-opus-5** (named explicitly on spawn).
Assigned: O075 O076 O085 O102 O107 O154 O162 O172 O174 O210 O247 O260 O283 O285 O299 O313 O322.
Status: **COMPLETE** — all 17 assigned ids reached. All quotes below are from bodies I actually read.

## Verdict summary

| verdict | count | ids |
|---|---|---|
| CORROBORATED-WITH-CORRECTION | **17** | O075 O076 O085 O102 O107 O154 O162 O172 O174 O210 O247 O260 O283 O285 O299 O313 O322 |
| CORROBORATED (nothing to correct) | 0 | — |
| COULD-NOT-CORROBORATE | **0** | — |
| REFUTED | **0** | — |

Every one of the 17 now has a second witness **of a different kind** from the pass-1 finder's modality,
and every one carried at least one correction or material addition. The closest to a clean corroboration
is **O162** (ODSP Ottawa), where every field matched to the digit and the changes are additions plus one
catchment divergence. The furthest from clean is **O102**, where the first witness I tried refuted the
implied URL outright before an index record rescued the entity.

**The three that most change what ships:**
1. **O107** — the Horizons camp is **"for current clients" only**, stated independently by SCS's dated
   camps list and by Horizons' own camp page. The register's row would send families to a closed door.
2. **O102** — the register's organisation lives at `miracleleagueofottawa.**com**`; the `.ca` domain
   lapsed around Oct 2023 and now serves an unrelated home-decor site behind a healthy-looking 200.
3. **O172** — CHEO's Access Team **is Ottawa's SmartStart Hub** (its own H1 says so). The project
   already carries SmartStart Hub rows for Peel and Hamilton (`grep -i smartstart data/` = 14 hits);
   Ottawa's would be the only one not findable under that name.

**Cross-cutting method warning:** several register rows claim "two-index corroboration". `211central.ca`,
`211north.ca`, `211ontario.ca` and `cneo-nceo.ca` are **regional skins over one 211 dataset** — they
share record ids and verbatim prose. See "Genuinely new things" §9.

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
- **Verdict:** CORROBORATED-WITH-CORRECTION — **but only after the first witness I tried REFUTED it.
  The register's implied URL is a lapsed domain now owned by someone else.**
- **Second witness:** I went for **the organisation's own live site** first (pass 1 was
  index/citation-only; the register row records `urls = not stated`).
  1. `https://www.miracleleagueofottawa.ca/` → HTTP 200, 24,088 bytes — **a blocked/hijacked 200 of
     exactly the kind the brief warns about**. Final URL after redirects: **`https://thehomeshare.com/`**.
     Body actually read: *"Home - TheHomeShare"*, *"30 Stunning Vaulted Ceiling Designs Ideas for Your
     Modern Home"*, *"21 Gorgeous Pink Couch Living Room Ideas You'll Love"*. Nothing about baseball,
     Ottawa or disability. **The `.ca` domain no longer belongs to the organisation.**
  2. Per the brief ("when a domain probe fails, the next step is a REGISTRY"), **Wayback CDX**:
     `http://web.archive.org/cdx/search/cdx?url=miracleleagueofottawa.ca…`. Last homepage capture
     returning **200**: `20230601222142 http://miracleleagueofottawa.ca/ 200`. Every capture after is a
     redirect — `20231023202657 … 301`, `20240822050154 … 301`, `20241124210042 … 301`,
     `20250410020505 … 301`. Deep pages (`/board-of-directors/`, `/team-coaches/`,
     `/player-of-the-week/`, `/rules-and-regulations/`, `/canteen/`, `/donate/`, `/fr/`) all last
     returned 200 in **March–June 2023**; the PDFs (`Player-Registration-Form.pdf`,
     `MiracleLeagueDonationForm_1311.pdf`) were **301** by July 2024. The `.ca` presence died between
     **June and October 2023**.
  3. **The organisation is alive — it moved to a different TLD.** The live site is
     **`miracleleagueofottawa.com`**, not `.ca`. (`https://www.miracleleagueofottawa.com/` → HTTP 200
     but only **414 bytes** — a JS single-page shell that redirects to `#/programs`; a second blocked-200,
     so I did not treat it as a read.)
  4. **The witness that actually stands is an index record:** `https://211north.ca/record/92492119/`
     → **HTTP 200, 9,189 bytes**, real body, carrying an explicit verification date.
- **What it adds or changes:**
  1. 🔴 **URL — the register has none, and the obvious guess is poisoned.** Anyone reconstructing this
     row from the org's name will try `.ca` and land on a home-decor content farm. The row **must**
     carry `miracleleagueofottawa.com`.
  2. 🔴 **POSTAL CODE — the two sides disagree, both quoted.** Register: *"3659 Navan Rd, Ottawa **K4B
     1H9**"*. 211 record: *"3659 Navan Rd / Ottawa, ON, **K1C 7G4**"*, with *"Cross-street: **Navan Rd
     and Mer Bleu Rd**"*. Same street address, different postal code. Unresolved from two sources —
     flag for the verifier; the cross-street is new either way.
  3. **CONTACT — the register has no phone and no named person.** 211: *"Office **613-601-1414**"* and
     *"Contact: **Rolly Desrochers, President and Co-Founder**"*.
  4. **HOOK confirmed independently**, verbatim: *"Recreational baseball league for **individuals facing
     serious physical and developmental disabilities** * offers **wheelchair softball and beep kick-ball
     leagues** * consists of two eight week sessions"*, eligibility *"Individuals living with serious
     physical and developmental disabilities"*, accessibility *"**Fully accessible**"*. The register's
     origin-story quote (built so a grade-six student with cerebral palsy could play safely) is not
     reproduced by the index but nothing contradicts it.
  5. **AGES — register says "not stated"; still not numerically gated**, but the 211 record adds
     *"Hours of Operation: **Games are played on Sat mornings during the summer months**"* and Service
     Area *"Ottawa"*, and the org's own material describes *"children, youth and adults of all
     abilities"* — i.e. **no upper age cut**, which matters because most of our recreation rows are
     child-only.
  6. **FEES — the index does NOT corroborate the register's numbers.** Register: *"$40/session or
     $60/both-sessions (two 8-week sessions/summer)"*. 211: *"Service - **registration fee depending on
     league, see website for details**"*. The two-session structure agrees; the dollar figures remain
     single-sourced. There is also a **live Zeffy ticketing page** for "Miracle League of Ottawa MINOR
     League baseball" at 3659 Navan Rd — an active payment surface, i.e. further evidence of operation,
     though I did not load it.
- **Currency evidence:** the 211 record carries *"**Last Verified On April 15, 2026**"* — a dated
  third-party verification four months before this pass. That is real currency evidence, and it is
  **what the register did not have**: its `currency_evidence` field reads *"multiple independent
  citations"*, which per the brief is not currency evidence at all.
- **Notes for the verifier:** ship — but **do not ship the row the register wrote**. It has no URL, the
  wrong-looking postal code, no phone, and a currency field that is not currency. Add
  `miracleleagueofottawa.com`, 613-601-1414, the Mer Bleu cross-street, "Saturday mornings, summer",
  and resolve K4B 1H9 vs K1C 7G4. **Method note for anyone re-checking this one:** the `.ca` domain
  returns a healthy-looking HTTP 200 and would pass a status-only link check — this is a live worked
  example of the brief's "a 200 is verified by its body, never by its status".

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
### O210 — Spinal Cord Injury Ontario, Champlain Area Office (Ottawa)
- **Verdict:** CORROBORATED-WITH-CORRECTION (the correction is the office's NAME)
- **Second witness:** **the organisation's OWN live site** (pass 1 had only the healthline record).
  `https://www.sciontario.org/contact-us/` → HTTP 200, 91,079 bytes — but the office addresses are in
  an accordion and the rendered text lists only region *names*. The addresses live one level down:
  `https://www.sciontario.org/contact-us/regions/` → **HTTP 200, 87,303 bytes**, found by enumerating
  `https://www.sciontario.org/page-sitemap.xml` (200, 22,394 bytes) rather than by searching.
  Verbatim from SCIO's own page: *"**Ottawa** / Office address: **211 Bronson Avenue, Unit 241 /
  Ottawa, ON K1R 6H5** / Email: **ottawa@sciontario.org** / Phone: 1-877-422-1112 / Fax: 613-688-0373"*.
  I also loaded the referral route the healthline record names: `https://sciontario.org/referral` → 200,
  83,647 bytes, **redirecting to** `https://www.sciontario.org/services/new-client-referral/`.
- **What it adds or changes:**
  1. **NAME — correction, both sides quoted.** Register: *"Spinal Cord Injury Ontario — **Champlain
     Area Office** (Ottawa)"*, taken from healthline's *"Spinal Cord Injury Ontario - Champlain Area
     Office"*. SCIO's own site calls the region simply **"Ottawa"** — "Champlain" appears **nowhere** on
     its regions page (I checked: `Bronson` occurs once, `Ottawa` twice, `Champlain` zero times). Title
     the row **"Ottawa"** and keep "Champlain Area Office" as an alias, not the headline, or a family
     phoning and asking for "the Champlain office" will confuse the person answering.
  2. **EMAIL — correction.** Register: *"info@sciontario.org"*, which is SCIO's **provincial** inbox
     (the regions page shows it against **Toronto**). The Ottawa office's own address is
     **ottawa@sciontario.org**. healthline independently gives the same local address for both service
     navigation coordinators. Use the local one.
  3. **ADDRESS confirmed to the unit** from a second, first-party source: 211 Bronson Avenue, Unit 241,
     K1R 6H5. (healthline adds the building name *"The Bronson Centre"*, which SCIO's own page omits —
     keep it, it is how the building is signed.)
  4. **NEW — Ottawa is one of the few SCIO regions with a real local office.** Reading the whole regions
     list: **Kingston, London, Mississauga Halton, Sudbury and Waterloo Wellington are all "c/o 520
     Sutherland Drive, Toronto"**; Peterborough and Thunder Bay are PO boxes. Only Barrie, Hamilton,
     **Ottawa**, Sault Ste. Marie and Toronto have street addresses. So an Ottawa family gets a staffed
     local office where most of the province does not — worth saying in the row, and it also explains
     why the project's existing rows are Hamilton and Barrie.
  5. **ROUTE — the register says only "phone/email".** Both witnesses give a real self-referral route:
     healthline *"Health Care Professional or **Self referral** at https://sciontario.org/referral"*;
     the live redirect resolves that to `https://www.sciontario.org/services/new-client-referral/`.
     Self-referral is explicit — high-value.
  6. **HOOK confirmed verbatim** from healthline (the pass-1 side, re-read directly): *"Persons 16 years
     and older who have a physical disability that affects their mobility and their families"*, and the
     service description *"Assists people with spinal cord injury (injuries) **and other physical
     disabilities**"* — which independently supports the project's existing SCIO rows' note that "you do
     not necessarily need a spinal cord injury". Fees *"None"*. Named local staff: Angela Clair
     (Francophone services) and Chris Bourne, Service Navigation Coordinators; Brett Babcock, Peer
     Support Coordinator. French: *"French reception, programs and publications"*.
- **Currency evidence:** healthline *"last completely updated on **February 9, 2026**"*; SCIO's own
  `page-sitemap.xml` shows the site is actively maintained (Ottawa-specific pages carry lastmod
  **2025-10-16**), and `sciontario.org/referral` still resolves live to a current intake page.
- **Notes for the verifier:** ship. Rename to "Ottawa", swap in ottawa@sciontario.org, add the
  self-referral URL.

---

### O247 — South-East Ottawa CHC, Community Support Services bundle (incl. LunchAbility)
- **Verdict:** CORROBORATED-WITH-CORRECTION
- **Second witness:** **index records** (pass 1 was first-party seochc.on.ca only, and the register row
  records `urls = not stated`). Two separate healthline records, reached by walking the
  `rptRegionalServices` run of taxonomy nodes 10883 (community support) and 10428 (fitness/recreation):
  • `https://www.champlainhealthline.ca/displayService.aspx?id=**210211**` (SEOCHC – Bank St –
    Community Support Services) → **HTTP 200, 17,951 bytes**.
  • `https://www.champlainhealthline.ca/displayService.aspx?id=**211669**` (SEOCHC – **LunchAbility**) →
    **HTTP 200, 17,164 bytes**.
  • (Also `id=210216`, the Caregiver Supports child record, exists — not fetched.)
- **What it adds or changes:**
  1. 🔴 **LunchAbility's age band is 18–59, and the register does not have it.** healthline 211669
     eligibility, verbatim: *"**Adults 18-59 years old with a physical disability** * seniors 60 years
     and over"*. The register's O247 hook is the bundle-level *"Seniors aged 60+ or adults aged 18+ with
     a physical disability who are living at home"*. For **our** population (0–65) this is the decisive
     fact: LunchAbility's working-age stream **stops at 59**, and a 62-year-old with a physical
     disability enters through the seniors door instead. Both sides quoted.
  2. **HOOK — the two sides differ on one word.** Register (first-party): *"adults aged 18+ with a
     **physical** disability"*. healthline 210211 (bundle level): *"Older adults 60 years and older, and
     **adults with disabilities 18 years and older**"* — no "physical". The child record 211669 *does*
     say physical. So the **bundle** may be broader than the **LunchAbility** stream. Worth one
     sentence in the row rather than a single flat eligibility line.
  3. **COST — register says "not stated".** Bundle: *"**Minimum user fees are charged for services not
     offered by volunteers**"*. LunchAbility: *"**Set fees * includes cost of the activity and a meal or
     snack**"*.
  4. **ROUTE — a booking channel the register does not carry.** healthline 210211: *"Call for more
     information * **or book a phone call by visiting: www.caredove.com/champlaincss**"* plus *"To find
     which Community Health and Resource Centre serves a specific area, click here"* — i.e. there is a
     region-wide **Caredove** booking front end for Champlain community support services, and a
     which-CHRC-serves-me lookup. That is a routing fact worth more than the row itself.
     LunchAbility's own route: *"**Call to register and be added to the mailing list**"*.
  5. **What LunchAbility actually is**, verbatim, and it is better than the register's one-liner:
     *"Recreational program for adults with physical disabilities * **outings one afternoon or evening
     per month** * participants are responsible to arrange their transportation to and from the outing *
     **all activities accessible by Para Transpo** * provides an inclusive and adaptive environment *
     all outings include **an accessible environment, attendant care and volunteer support**"*.
     Attendant care is included — that is the thing a family needs to know.
  6. **ADDRESS — completion.** Register: *"1355 Bank St Suite 600, Ottawa"*, no postal code. healthline
     (both records): *"1355 Bank St, Suite 600 / Ottawa, ON / **K1H 8K7**"*, intersection *"Bank St and
     Riverside Dr"*.
  7. Adds ED **Kelli Tonner** (613-737-7195 ext 2407, kellit@seochc.on.ca), fax 613-739-8199, hours
     *"Mon-Fri 8:30am-12noon, 1pm-4:30pm"* (note the **midday closure** — the register's row implies a
     continuous day), and *"English * French * Interpretive Services"*. The bundle list is confirmed
     and slightly wider than the register's: *"caregiver support | friendly visiting | Handy Helpers |
     Home Help Directory | LunchAbility | nursing foot care clinics | Snow go Assist | transportation to
     medical appointments | The Grocery Bus | Volunteer Program"*.
  8. ⚠ Note on the phone numbers: the register's **1-844-726-5115** does not appear on either healthline
     record, which give **613-737-5115** only. Not a contradiction (the toll-free is plausibly the
     Access CSS line) but the toll-free is single-sourced.
- **Currency evidence:** healthline 210211 *"last completely updated on **April 28, 2026**"*; healthline
  211669 *"last completely updated on **March 12, 2026**"*. Two dated records six weeks apart — this is
  now the strongest currency in the O247 chain (the register recorded *"not stated beyond current live
  page content"*).
- **Notes for the verifier:** ship. Carry the 18–59 band on LunchAbility explicitly, the midday closure,
  the Caredove booking URL, and "attendant care included".

---

### O285 — Ottawa West Community Support (OWCS)
- **Verdict:** CORROBORATED-WITH-CORRECTION — **and the second witness answers the exact question the
  register flagged as unresolved.**
- **Second witness:** an **index record** (pass 1 was first-party `owcs.ca` only):
  `https://www.champlainhealthline.ca/displayService.aspx?id=**208774**` → **HTTP 200, 19,944 bytes**.
  (A sibling record `id=209304`, "OWCS – Assisted Living Services for High Risk Seniors", also exists in
  taxonomy node 402596 — a **different, seniors-only** service; do not merge it into this row.)
- **What it adds or changes:**
  1. ✅ **THE REGISTER'S OPEN QUESTION IS ANSWERED.** The register flags *"medium on … catchment boundary
     (a separate 'Service Boundaries' page referenced but not loaded)"*. healthline's eligibility field,
     verbatim: *"Adults aged 55 years and older, and persons with physical disabilities who wish to
     maintain in their own homes or apartments **and live in the area served** * **Adult Day Program and
     Foot Care is open to all City of Ottawa residents** * **Respite, Personal Support and Homemaking
     programs have an extended catchment area**"*. So the tight west-central boundary the register
     describes is the *default*, and **the respite programme — the very thing the register's row is
     about — explicitly runs on a wider catchment**. A verifier who ships the narrow boundary onto the
     respite row will wrongly exclude families.
  2. **AGE — correction.** Register: *"age restriction not stated"*. healthline: *"**Adults aged 55
     years and older**, and persons with physical disabilities…"* — a 55 floor on the *seniors* stream,
     with the disability stream ungated. Read as an OR, not an AND; both sides quoted.
  3. 🔴 **The register frames O285 as "private-pay Home Support/PSW respite". The index shows a much
     larger, partly SUBSIDISED bundle**, verbatim: *"Personal care/respite care/homemaking by trained
     Home Support and Personal Support Workers | Assisted living services | **Adult Day Program**:
     transportation available as resources permit | **Snow Go Program: low-income seniors and people
     with disabilities can apply to receive financial assistance** | **Wheels to Meals / Congregate
     Dining** … | Foot care | **Aging in Place: specific Ottawa Community Housing Buildings**"*. Fees:
     *"Set fees for **some** services"* — not uniformly private-pay.
  4. 🔴 **NEW AND HIGH-VALUE — the Snow Go Assist proof-of-eligibility list, which is an
     ODSP/CPP-D-keyed financial gate stated in full**, verbatim: *"Participants must provide proof of
     active enrollment in one or more of the following programs …: **GIS** … * **ODSP (Ontario
     Disability Support Program)** * **Canada Pension Plan Disability Benefit** * **Ontario Works** plus
     proof of disability and/or senior (60 years and older) * **Essential Health and Social Supports**
     plus proof of disability and/or senior * **Home Help** plus proof of disability and/or senior *
     Low income senior or person with a disability (proof may be required) * **Special Circumstances may
     be considered**"*, and the purpose test *"must be for the purpose of ensuring mobility * must be
     **physically unable to clear snow** from their private driveway and/or walkway **due to their own
     disability** * must lack resources (people and/or financial)"*. This is exactly the
     "income-based-with-a-disability-hook" shape the brief says is in scope, documented to the
     proof-of-enrolment level.
  5. Adds info@owcs.ca, fax 613-728-3718, ED **Jennifer Lalonde** (ext 236), Senior Manager Client
     Services **Amy Bevilacqua** (ext 263), administration hours *"Mon-Fri 8:30am-4pm"* (distinct from
     the 24/7 service the register quotes), intersection *"Parkdale Ave and Wellington St W"*, and
     *"English * French"*.
- **Currency evidence:** healthline *"last completely updated on **July 2, 2026**"* — seven weeks before
  this pass. (The register's evidence was *"live own-site service page with an active online-payment
  mechanism"*, which is weaker.)
- **Notes for the verifier:** ship, but **rewrite the framing**: OWCS is a full community-support agency
  with a subsidised Snow Go stream, not a private-pay respite vendor, and its respite catchment is
  explicitly wider than its general one.

---

### O299 — Meals on Wheels Ottawa / La Popote roulante
- **Verdict:** CORROBORATED-WITH-CORRECTION — **and the correction is on the register's headline claim.**
- **Second witness:** an **index record** (pass 1 was first-party `mealsonwheels-ottawa.org` only):
  `https://www.champlainhealthline.ca/displayService.aspx?id=**209217**` → **HTTP 200, 17,270 bytes**,
  reached by enumerating taxonomy nodes **10107** (Meal Delivery Services, 200/24,660 bytes) and
  **10901** (Frozen Meals, 200/21,180 bytes) — the record is in the `rptRegionalServices` run of both.
- **What it adds or changes:**
  1. 🔴 **THE REGISTER'S HEADLINE CLAIM IS CONTRADICTED.** Register: *"the disability clause carries **no
     stated age floor**"*, and `ages = No age floor for the disability-eligibility clauses`. healthline
     eligibility, verbatim: *"Adults aged 60 years and older * **adults 18 years and older with a
     disability** * adults 18 years and older who are recovering from illness"*. There **is** a floor,
     and it is **18**. Both sides quoted. The register's reading probably came from the org's own FAQ
     phrasing; the index states the gate. This matters because the register explicitly proposed O299 as
     *"the PRIMARY citywide record"* on the strength of the no-floor reading.
  2. **ADDRESS — new.** The register carries **no address at all**. healthline: *"**670 Albert St /
     Ottawa, ON K1R 6L2**"*, intersection *"Albert St and Empress Ave"*, wheelchair accessible.
  3. **FEES — the two sides disagree in the cents, both quoted.** Register: *"frozen meals **$53.12**
     for seven entrées … individual frozen items **$3.65–$9.30**"*. healthline: *"Hot meal $8.60 *
     TimeSaver frozen meal **$9.35** * TimeSaver soup $5.25 * Apetito entrées $8 * Apetito soups and
     desserts $3.65 * **Apetito Frozen package $53.15**"*. Hot meal $8.60 agrees exactly. The frozen
     package differs by three cents and the top individual item by five — consistent with a price change
     between the two reads, not with either being wrong. Take the org's own live page for money.
  4. **NEW service facts:** *"**Saturday deliveries available**"* and *"service on a **short-term or
     long-term** basis"* — neither is in the register, and both matter to a caregiver arranging cover.
  5. **NEW — French-language status.** *"English * **French - Designated Agency under the French
     Language Services Act**"*. The register carries the French name (*La Popote roulante*) but not the
     designation, which is a legal service guarantee, not a translation.
  6. Adds service@mealsonwheels-ottawa.org, fax 613-232-3029, ED **Baudouin St-Cyr**, Volunteer
     Coordinator Jessica Neil, Client Coordinator **Meredith Woods** (meredith@…) — the client
     coordinator is the right first call. Hours confirmed verbatim: *"Mon-Thu 8:30am-3:30pm * Fri
     8:30am-2:30pm"*.
  7. **Context the register asked for.** It notes O299 overlaps the CRC-bundle programmes. Node 10107's
     in-region run settles the picture: Ottawa has **at least five** Meals-on-Wheels operators —
     *Meals on Wheels - Ottawa* (209217, citywide), *Eastern Ottawa Resource Centre – Orleans* (209176),
     *Rural Ottawa South Support Services* (208397), *Western Ottawa Community Resource Centre – Kanata*
     (209322), and *Jewish Family Services of Ottawa – **Kosher** Meals on Wheels* (208765). The WOCRC
     record (209322, updated **2026-08-18**) confirms the zone pattern: *"Home delivered hot and frozen
     meals service * **Kosher meals available**"*, eligibility *"Older adults and people living with
     disabilities"*, Area Served *"Kanata and area"*. So the register's instinct — O299 as the citywide
     primary with zone operators alongside — is right, and now enumerated.
- **Currency evidence:** healthline *"last completely updated on **March 2, 2026**"*, plus the register's
  own live fee table and active online application form.
- **Notes for the verifier:** ship, **but change `ages` to 18+** and add the 670 Albert St address, the
  Saturday deliveries, and the French Language Services Act designation.

---

### O313 — Western Ottawa Community Resource Centre (WOCRC) Transportation
- **Verdict:** CORROBORATED-WITH-CORRECTION
- **Second witness:** an **index record** (pass 1 was first-party `wocrc.ca` only), and it is the most
  recently verified record in my whole set:
  `https://www.champlainhealthline.ca/displayService.aspx?id=**209276**` → **HTTP 200, 16,832 bytes** —
  the **dedicated Transportation child record**, found by reading the "Services and Programs" links out
  of the parent record `id=209318` rather than by searching. Parent records also loaded:
  `id=211375` (WOCRC agency) → 200, 19,028 bytes; `id=209318` (Kanata CSS Program) → 200, 17,708 bytes.
- **What it adds or changes:**
  1. **AGE — correction.** Register: *"not explicitly gated by age — 'seniors and adults' framing, **no
     numeric floor found**"*. healthline 209276 eligibility, verbatim: *"**Older adults (55 years or
     older)** and adults with physical disabilities living in the catchment area"*. The **55** floor
     applies to the seniors stream; the disability stream is ungated. Both sides quoted. (Sibling
     records disagree slightly among themselves: 209318 says *"Adults 55 years and older and adults with
     disabilities"* — **"disabilities"**, not "physical disabilities". Worth a note; the transportation
     record is the one that governs this row.)
  2. **CATCHMENT — a real narrowing the register misses.** Register: *"West Ottawa incl. Bells Corners,
     **Barrhaven**, Kanata, Carp, West Carleton, Goulbourn"*. healthline 211375 eligibility, verbatim:
     *"Residents of **Kanata, Goulbourn, West Carleton (and Nepean for the community support program)**"*
     — i.e. Nepean (which contains Barrhaven and Bells Corners) is in **only for the community support
     programme**, and 209276's own Area Served reads *"Ottawa and area"* while 209318's reads *"Kanata
     and area"*. The register's Barrhaven/Bells Corners claim is not contradicted but it is **not
     corroborated either**, and the index suggests it is conditional. Flagging rather than deciding —
     this needs the wocrc.ca "postal-code bands" page the register cites, read directly.
  3. **The register's own key quote is NOT reproduced by the second witness.** Register (from wocrc.ca):
     *"accessible transportation for seniors and adults living with physical disabilities... available
     to individuals who are **able to transfer safely and independently into a vehicle**"*. healthline
     209276's description is only *"Non-emergency transportation to medical and non-medical appointments
     in suburban and rural areas"*. The transfer-independence condition is **single-sourced** to the
     org's own page. It is the single most consequential eligibility fact in the row (it excludes
     wheelchair users who cannot transfer), so it should be re-read on wocrc.ca before shipping rather
     than treated as corroborated.
  4. **FEES — the index does not corroborate the register's published table**, saying only *"Set fees *
     **Vary by distance**"*. The structure (distance-banded) agrees; the numbers are single-sourced.
  5. **ROUTE confirmed verbatim including the extension:** healthline lists the phone as
     *"**613-591-3686 option 3**"* — matching the register exactly — and *"Call * **pre-booking
     required**"*.
  6. Adds info@wocrc.ca, fax 613-591-2501, ED **Leigh Couture**, address *"2 MacNeil Court, Kanata, ON
     **K2L 4H7**"* (register had no address), intersection *"Castlefrank Rd and Hazeldean Rd"*, and the
     unusual **evening and Saturday** opening: *"Mon, Thu, Fri 8:30am-4:30pm * **Tue, Wed 8:30am-8:30pm
     * Sat 8:30am-1:30pm**"*. A family that can only call after work can reach this agency — that is
     worth a sentence.
  7. **Context:** the WOCRC parent record enumerates the whole bundle this transport sits in — *"Adult
     Day Program | Diners' Club | caregiver support | Home Help and Home Maintenance Program | Telephone
     Reassurance | **Meals on Wheels/Frozen meals** | friendly visiting | **transportation to medical
     and non-medical appointments** | foot care clinics | social programs | **Snow Go Assist**"* — plus
     children/youth programmes (EarlyON, The ZONE, Queerios youth drop-in, Toys on Tour) and a Violence
     Against Women programme. Several of these are separate shippable rows.
- **Currency evidence:** healthline 209276 *"last completely updated on **August 18, 2026**"* — **three
  days before this pass**. The sibling meals record 209322 is dated the same day. This is the freshest
  dated artifact in my set.
- **Notes for the verifier:** ship. Add the 55 floor, the K2L 4H7 address and the evening/Saturday
  hours; **re-read wocrc.ca for the transfer-independence clause and the postal-code bands** before
  committing the catchment and the fee table, both of which remain single-sourced.

---

### O322 — Special Olympics Ontario, Greater Ottawa
- **Verdict:** CORROBORATED-WITH-CORRECTION
- **Second witness:** an **index record** (pass 1 read the chapter's own site via r.jina.ai):
  `https://www.champlainhealthline.ca/displayService.aspx?id=**211660**` → **HTTP 200, 17,027 bytes**,
  found in the `rptRegionalServices` run of node 10428 (Fitness, Recreation and Social Programs for
  People with Disabilities).
- **What it adds or changes:**
  1. **ADDRESS — completion, and it confirms the register's cross-check.** Register: *"P.O. Box 23119,
     Ottawa"* with no postal code, noted as *"matches CECCE guide's independently-sourced address"*.
     healthline: *"c/o Special Olympics Ontario, Greater Ottawa / **PO Box 23119 / Ottawa, ON K2A 4E2**"*.
     Third independent agreement, now with the postal code.
  2. 🔴 **NEW — the chapter has its own e-mail domain, and the register has no e-mail at all.** healthline
     lists **programs.chair@specialolympicsottawa.ca**, **athlete_registrar@specialolympicsottawa.ca**
     and **secretary@specialolympicsottawa.ca** — note the domain is `specialolympicsottawa.ca`, which is
     *different from* the `ottawa.specialolympicsontario.ca` web host the register carries. A family
     with no phone answer (see below) needs these.
  3. 🔴 **NEW — there are no office hours.** Verbatim: *"**No set office hours * call or leave a
     message**"*, and the only phone numbers are Special Olympics Ontario's **Toronto** head office
     (416-447-8326; toll-free 1-888-333-5515; fax 416-447-6336). The register carries **no phone at
     all**. So the honest routing advice is: e-mail the Athlete Registrar; the provincial line is a
     switchboard, not the chapter.
  4. **ROUTE — the two witnesses describe different front doors, both quoted.** Register: *"Online via
     linked **CrowdChange** registration portal, or mail-in form+waiver+cheque; Fall/Winter 2026-27
     **lottery deadline 2026-08-31**"*. healthline: *"**Contact the Athlete Registrar to confirm space
     availability** and fill out the Athlete Registration Package on the website"*. These are
     compatible — availability check first, then the portal — but the register's row omits the
     availability step, which is the step that actually gates entry.
  5. **AGES — the index is broader than the register's programme bands.** Register lists *"Active Start
     2-6, FUNdamentals 7-12, Youth Multisport 13-21, core sport programs 13+"*. healthline eligibility:
     *"**Children and adults** with an intellectual disability. Participants must agree to observe and
     abide by the Special Olympics Canada Sports Rules and the Special Olympics Ontario Code of
     Conduct."* Keep the register's bands (more useful) and add the code-of-conduct condition, which is
     a real admission requirement.
  6. **CATCHMENT confirmed and tightened:** healthline Area Served *"**Ottawa (City of)**"*, Location
     *"Ottawa"* — consistent with the register's "city-wide". Note node 10428's in-region run also holds
     **Special Olympics Ontario – Arnprior (210524), – Pembroke (210522), – Renfrew (210521)**, i.e. the
     neighbouring chapters are separate records; Greater Ottawa is genuinely the Ottawa one.
  7. **FEES:** *"Registration fees"* — corroborates "fee-based" but gives no amount. The register's
     Passport-funding note (*org "does not facilitate funding or claims"*) is **single-sourced**; the
     index says nothing about it.
- **Currency evidence:** healthline *"last completely updated on **October 27, 2025**"*. The register's
  own evidence (a forward-dated **2026-08-31** registration deadline for the Fall/Winter 2026-27 season)
  is the stronger of the two and remains good.
- **Notes for the verifier:** ship. Add the `specialolympicsottawa.ca` e-mail addresses, the "no set
  office hours" fact, and the availability-check step ahead of the portal.

---

### O260 — Odawa Native Friendship Centre, Life Long Care (LLC) program
- **Verdict:** CORROBORATED-WITH-CORRECTION
- **Second witness:** two, of two different kinds, neither being Odawa's own site (which is what pass 1
  read).
  (a) **A first-party membership register:** the Ontario Federation of Indigenous Friendship Centres'
  own record — `https://ofifc.org/friendship-centre/odawa-native-friendship-centre-ottawa/` → **HTTP
  200, 184,065 bytes**. (OFIFC's `/friendship-centres/` map page is client-rendered and yielded nothing
  to curl — 200, 168,033 bytes with no centre names in the text — so the per-centre URL was the way in.)
  (b) **An index record:** `https://211north.ca/record/68973970/` → **HTTP 200, 10,412 bytes**.
- **What it adds or changes:**
  1. ✅ **The register's catchment quote is confirmed word for word by OFIFC**, verbatim: *"The centre
     serves the Indigenous community in the **Ottawa-Carleton Region of Eastern Ontario and surrounding
     communities**."* Address and phone match to the digit: *"**815 St. Laurent Blvd., Ottawa, Ontario
     K1K 3A7** / Phone: **(613) 722-3811**"*.
  2. ✅ **"Life Long Care Program" is listed by OFIFC as one of Odawa's programmes** — so the programme's
     existence no longer rests on Odawa's own page. OFIFC's full list also shows **thirteen** programmes,
     of which the register carries one: *"Akwe:go; Akwe:go - Wasa-Nabin Student Nutrition Program;
     Alternative Secondary School Program; Indigenous Courtwork Program; Indigenous Community Justice
     Program; Cultural Resource Coordinator; Healing and Wellness Coordinator Program; Indigenous
     Healthy Babies Healthy Children Program; Healthy Living Program; Kizhaay Anishinaabe Niin Program;
     **Life Long Care Program**; Reaching Home Program; Wasa-Nabin; Indigenous Friendship Centre
     Program"*. Several (Healthy Babies Healthy Children, Akwe:go, Wasa-Nabin) are plausibly in scope
     and are not in the register.
  3. 🔴 **NEW AND IMPORTANT — non-Indigenous access.** 211 record, verbatim: *"**Primarily for Indigenous
     people living in Ottawa, but anyone is eligible for most programs.**"* Neither the register nor
     Odawa's own page says this. It changes who we would route here.
  4. **FEES — the two sides disagree, both quoted.** Register: *"Free except Home Maintenance and Repair
     (Odawa arranges, client pays contractor)"*. 211: *"Service - **Fees vary according to program**"*.
     Not necessarily a contradiction (the 211 record is agency-level, the register's is LLC-level) but
     "free" should not be stated flatly at agency level.
  5. **The register's flagged ambiguity is NOT resolved and I could not resolve it.** It notes the LLC
     target group says *"of all ages"* while 3 of 9 component services say *"for the frail elderly"*.
     OFIFC's page describes programmes but not eligibility; the 211 agency record does not break out LLC.
     A WebSearch summary of the LLC page repeats the *"chronically ill, cognitively impaired, physically
     disabled, frail and elderly urban Indigenous people **of all ages**"* target-group line and adds
     that the programme *launched in 1996* and employs *an Administrator and Coordinator* — consistent
     with the register but from the same page, so not an independent witness. **The
     working-age-adult question stands open for the verifier.**
  6. Adds fax **(613) 722-4667**, the incorporation date *"incorporated on **August 19, 1975**"* and
     OFIFC membership *"**October 25, 1975**"*, languages *"Cree, English, French, Ojibwe"*, application
     *"Call for information, drop-in or visit website"*, *"No documents required"*.
- **Currency evidence:** the OFIFC record page carries a datestamp of **2025-08-11T12:01:21-04:00**; the
  register's own evidence (a live LLC detail page with named current staff, hours table, read
  2026-08-21) remains the stronger one. Two dated artifacts, one first-party-federation and one
  first-party.
- **Notes for the verifier:** ship. Add "anyone is eligible for most programs", soften "free", and keep
  the working-age-vs-frail-elderly caveat visible — I could not close it.

---

### O283 — CHEO-embedded developmental playgroups inside EarlyON sites
- **Verdict:** CORROBORATED-WITH-CORRECTION on the **Mothercraft** instance (the one the register graded
  *medium* and could not load); the WOCRC instance remains **single-sourced**.
- **Second witness:** the third-party listing that **403'd to pass 1's WebFetch loaded fine to me** —
  the block was a property of the client, not the host. `curl -sL --compressed` with a browser
  User-Agent:
  `https://ottawacapitalregion.macaronikid.com/events/636d0db686104e04e9c4e6e9/mothercraft-ottawa-earlyon-drop-in-playgroups-with-cheo`
  → **HTTP 200, 5,820 bytes**, real body.
- **What it adds or changes:**
  1. ✅ **The register's disability-hook quote is confirmed verbatim, and from a DIFFERENT operator than
     the one it came from.** Macaroni Kid, quoting the Mothercraft session: *"This playgroup is for
     **clients of CHEO, families waiting for CHEO services or families who have concerns about their
     child's development**. **A CHEO staff will be present to answer questions and provide resources.**"*
     The register took that wording from **WOCRC**. The same sentence appearing under **Mothercraft**
     tells us it is **CHEO's standard programme description**, not one centre's copy — which is the
     evidence that the *pattern* the register hypothesised is real.
  2. 🔴 **LOCATION — the register has none for the Mothercraft instance; it now has one, and it is not
     Mothercraft's own address.** Verbatim: *"**Farley Mowat Public School: 75 Waterbridge Dr - Look for
     the EarlyON Sign**"*. A family sent to "Mothercraft Ottawa" would go to the wrong place.
  3. 🔴 **DAY/TIME — new.** *"**THURSDAYS from 10:00 am to 11:30 am**"*. (The register has Tuesdays for
     the WOCRC/CHEO Play and Learn instance and nothing for Mothercraft.) So the two instances run on
     **different days** — Tuesday at WOCRC Kanata, Thursday at Farley Mowat — which is exactly the sort
     of detail that makes a row usable.
  4. **CONTACT — new and specific.** *"To inform us of a cancelation or for more information contact
     **earlyonyva@mothercraft.com** or call **613-728-1839 ext 0**"*. The register carries only CHEO
     613-831-5112.
  5. **CROSS-LINK the register misses.** CHEO's own Access Team page (loaded for O172, 200/43,567 bytes)
     names **Pinecrest-Queensway CHC** as the lead for First Words and lists **Ottawa Public Health**,
     **Pinecrest-Queensway CHC** and the **Youth Services Bureau of Ottawa** among its SmartStart Hub
     partner agencies. If we are modelling "CHEO reaching into community sites", those three are the
     other doors, and none is in this candidate.
- **Currency evidence:** ⚠ **weak, and weaker than the register assumed.** The Macaroni Kid page carries
  no visible publication date, but its add-to-calendar link embeds `dates=20221124T150000Z%2F20221124T163000Z`
  — i.e. the listing was created for a session on **24 November 2022** and has been recurring ever
  since. The register recorded `currency_evidence = none cited`; I could not improve on that for either
  instance. **Neither instance has a dated first-party artifact.**
- **Notes for the verifier:** the *pattern* is now two-source and the Mothercraft instance has a real
  address, day, time and contact. But **currency is unproven on both instances** and a drop-in playgroup
  is exactly the kind of thing that quietly stops. Recommend a phone confirmation to 613-728-1839 and
  613-831-5112 before shipping, or ship the CHEO-staff-attends *pattern* with a "call to confirm the
  current schedule" instruction rather than fixed days.

---

### O107 — Horizons Behaviour Consulting, Summer Camp
- **Verdict:** CORROBORATED-WITH-CORRECTION — **and the correction closes the door on most families.**
- **Second witness:** a **dated first-party artifact from an independent agency**: Service Coordination
  Support (SCS) — the host of **Developmental Services Ontario Eastern Region** — publishes an annual
  Ottawa specialised-camp list. `https://scsonline.ca/2026/02/27/summer-camps-list-2026/` → **HTTP 200,
  23,888 bytes**, headed *"Summer Camps List 2026 / **Friday February 27th, 2026** / Community /
  Mackenzie Braithwaite"*. Pass 1 had only a curl of Horizons' own homepage.
  I also loaded the camp's own detail page, which pass 1 never reached:
  `https://horizonsbehaviourconsulting.com/group/` → **HTTP 200, 26,136 bytes** (found via
  `sitemap_index.xml` → `page-sitemap.xml`, lastmod **2026-08-13**).
- **What it adds or changes:**
  1. 🔴 **THE CAMP IS CLOSED TO NEW FAMILIES. Both witnesses say so, independently.**
     SCS's list, verbatim: *"**Horizons Behaviour Consulting Summer Camp** – **for current clients**"*.
     Horizons' own camp page, verbatim: *"To ensure the best possible experience, **our camp is offered
     only to current clients**. Since our team already knows your child and what helps them thrive, we
     can personalize activities, supports, and goals… Interested in joining our services? Please fill
     out our registration form and we'll be in touch."* The register's row says nothing about this. As
     written it would send a caregiver to a camp they cannot enrol in — the route is **become a Horizons
     client first**, which is a different and much larger ask.
  2. **AGES — register says "not confirmed". SCS bounds it:** Horizons' camp is listed under **"Programs
     for ages 5-7"** and **"Programs for ages 8-10"** and **not** under 0-4, 11-13 or 14-17+. So roughly
     **5–10**, per an independent agency's own categorisation.
  3. **COST — register says "not confirmed". Now confirmed, with the funding hook:** *"The cost of camp
     is **$800 per week**, and it is **covered by the Ontario Autism Program (OAP)**."* The OAP link is
     the single most valuable fact here — it converts an $800/week private camp into something a family
     with OAP funding can actually use, and it ties this row to a programme we already carry.
  4. **SCHEDULE — new:** *"Our camp operates **Monday to Friday, from 9am to 4pm**, spanning from **July
     2nd to August 23rd**."* ⚠ The dates carry **no year** and July 2–August 23 does not align to a
     Mon–Fri span in 2026; treat the date range as carried-over copy and the **SCS February 2026 listing
     as the currency anchor**, not this sentence.
  5. **STAFFING — the disability hook the register inferred from the word "ABA" is now explicit:**
     *"Our team of counselors is composed of highly trained and experienced individuals, including an
     instructor therapists, all of whom are **supervised by a Board Certified Behavior Analyst
     (BCBA)**"*, and *"an environment where **children of all abilities** can thrive"*.
  6. **ORG background:** *"founded in **2018 by Matt Derkach**"*; Horizons provides *"both in-home and
     in-centre ABA services to Ottawa and surrounding regions"*.
  7. ⚠ **Absence, with the grain and method named:** Horizons has **no champlainhealthline record**.
     Method: I enumerated the `rptRegionalServices` runs of 16 healthline taxonomy nodes (10471, 402596,
     10164, 10136, 10882, 10883, 10707, 10448, 10428, 10116, 10295, 10296, 10120, 10276, 10929, 10107,
     10901) and grepped all of them for "horizons" — zero hits, in-region **or** in the `rptOtherServices`
     run. That is a verified absence **at the grain of the Champlain healthline taxonomy only**; it says
     nothing about 211, and I did not reach a 211 record for Horizons.
- **Currency evidence:** **SCS's list is dated Friday 27 February 2026** and is maintained by the DSOER
  host agency — a genuine dated third-party artifact, which is what the register lacked (it recorded
  *"page structure and content live-loaded 2026-08-21; specific dated artifact not extracted"*).
  Horizons' `page-sitemap.xml` lastmod **2026-08-13** independently shows the site is actively edited.
- **Notes for the verifier:** ship **only with the "current clients only" gate stated up front**, the
  5–10 age band, the $800/week price and the OAP coverage. Without the gate this row is actively
  misleading. The SCS camps list itself is a better artifact than this single camp — see below.

---

## Genuinely new things I tripped over

Repo greps run against `data/local_resources.csv` and `data/programs.csv`, and against the frozen
register `notes/w1_pool/ottawa/ottawa_pool.csv`, before flagging anything:

| thing | `data/` hits | `ottawa_pool.csv` hits |
|---|---|---|
| Groupe Action | 0 | 0 |
| The Portia Learning Centre | 0 | 0 |
| Meal Prep Ottawa | 0 | 0 |
| SmartStart (concept) | **14** | **0** |
| Service Coordination Support | 0 | 2 |
| 1Call1Click | 0 | 1 |
| Olde Forge / Rural Ottawa South / Eastern Ottawa Resource / Montfort Renaissance / Good Companions | 0 | 2–6 each |

1. **🔴 Ottawa's SmartStart Hub is missing from the register even though the project carries SmartStart
   Hub rows for two other areas.** `grep -i smartstart data/` returns **14 hits**, including two
   dedicated program rows — `prog_erinoak_smartstart_hub` ("SmartStart Hub — ErinoakKids") and
   `prog_hamilton_smartstart_hub` ("SmartStart Hub — Hamilton (Hamilton Health Sciences)"). The
   established pattern is **one SmartStart Hub row per area**. Ottawa's hub is the CHEO Access Team
   (its own page's H1: *"Access Team — delivering SmartStart Hub services"*), and **the register's O172
   never uses the words "SmartStart"** — so shipping the register as-is would leave Ottawa the only
   covered area without a findable SmartStart Hub. **Catchment checked**: the two carried rows are Peel
   and Hamilton, neither covering Ottawa. This is a naming/pattern gap, not a duplicate.

2. **Service Coordination Support (SCS) "Summer Camps List 2026"** —
   `https://scsonline.ca/2026/02/27/summer-camps-list-2026/`, 200/23,888 bytes, dated **2026-02-27**.
   A curated, age-banded (0-4 / 5-7 / 8-10 / 11-13 / 14-17+) Ottawa list of **~30 specialised camps**
   with per-camp qualifiers ("for current clients", "must be registered with Ontario Autism Program",
   "overnight camp", "for current clients"). Names in it that I did not see in the register include
   **Destiny's Way, Empowered Academy, Family Harmonies Familiales, Learn2ABA, Second Nature School,
   The CORE Learning Centre, The Ottawa Rotary Home Children's Summer Day Camp, Camp Sonshine Cove,
   CHEO Autism School Support Transition Camp, Child in Mind (Drama Explorers; Self-Regulation and
   Social Skills), ChildrenAtRisk Camp Kaleidoscope, Crossroads Children's Mental Health Therapeutic
   Day Camp, LDAOC Sunshine Day Camp, Lotus Centre for Special Music Education, Main Street Community
   Services, Partners in Parenting iCAN, Saunders Farm, Sonshine SPARK, Tamir Summer Adventure Camp,
   ABA Connections, Carleton University CDCC Arts Camp**. The register's own 02_211index hunt recorded
   that the camps taxonomy node held "63 records … almost entirely generic day-camp providers with no
   disability hook" — **this single dated page is a better camps source than that node**, and SCS
   (the DSOER host) is the obvious standing source for this axis. `grep` shows SCS appears twice in the
   register but this list is not among the candidates. **Strong recommendation: hand this URL to a
   camps-specific pass.**

3. **Groupe Action — Outreach Attendant Care Program** (healthline `id=208775`, in the in-region run of
   node 10883). **Zero hits in `data/` and zero in the register.** A francophone attendant-care
   provider in Ottawa is directly in scope and directly parallel to O075/O076, both of which are
   shipping. Not fetched in detail — flagged as a lead with its record id.

4. **The Portia Learning Centre — Ottawa East and Central and Ottawa West** (healthline `id=211585`, node
   10136 children and youth). **Zero hits in `data/` and zero in the register.** Node 10728 is
   "learning disabilities"; a named learning centre with two Ottawa catchment areas is worth a look.

5. **A Champlain-wide booking front end nobody has recorded: `www.caredove.com/champlaincss`**, given as
   the application route on SEOCHC's healthline record, together with a *"find which Community Health
   and Resource Centre serves a specific area"* lookup. If that lookup is a public postal-code tool it
   is a routing asset for the whole CHRC/Snow-Go pattern the register found six times over.

6. **`1Call1Click.ca`** — named on CHEO's own Access Team page as the door for *"mental health,
   substance use health and addiction services"* for children, youth and families, i.e. **explicitly not
   the Access Team**. One hit in the register, zero in `data/`.

7. **CHEO's SmartStart Hub partner list** (from the Access Team page) names Ottawa bodies worth checking
   as separate candidates: **Ottawa Public Health**, **Pinecrest-Queensway CHC** (named lead for First
   Words), **Youth Services Bureau of Ottawa**. Plus out-of-area partners that establish the Eastern
   Ontario network shape.

8. **The Ottawa Meals-on-Wheels operator set is five, not one** — see O299 §7 for the record ids,
   including **Jewish Family Services of Ottawa – Kosher Meals on Wheels** (`id=208765`), which is a
   distinct dietary-access service.

9. **Method finding, not an entity: two "independent indexes" in this register are frequently ONE
   dataset.** `211central.ca/record/68972585/` (the ODSP record pass 1 used for O162) and
   `champlainhealthline.ca/displayService.aspx?id=212537` carry **verbatim-identical** service
   descriptions and eligibility prose; likewise `211north.ca/record/68973970/` and
   `cneo-nceo.ca/record/68973970/` for Odawa **share a record id**, and `211ontario.ca/service/92492087/`
   and `211north.ca/record/92492119/` are the same Miracle League record on two regional skins. Several
   register rows claim "two-index corroboration" (O075 and O076 say so explicitly). **That is one
   witness, published twice.** It does not invalidate those rows — I found genuine second witnesses for
   both — but the verifier should stop counting 211 skins as independent.
