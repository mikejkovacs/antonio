# Durham — verify batch 2 verdicts

Verifier pass, 2026-08-22. 44 rows. Method: bulk first-party fetch with a complete browser header
set (46 URLs in two passes), local HTML→text extraction, then per-row grep against the served body;
targeted WebSearch/WebFetch only where a first-party leg was missing. Governing rules applied:
`00_verifier_brief.md` (six tests), `00_verify_wave_brief.md`, `w1_structural_addenda.md § DURHAM`
(region-wide claims need northern-three evidence; north-west Durham runs on York health
infrastructure; MSIFN flows by member-community).

---

### D001 Whitby Access Program (recreation fee assistance)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Town of Whitby, a municipal corporation; governed by Council policy MS-410 named on
     the page itself. Governmental by definition. PASS.
  2. *URLs* — child `…/register-for-a-recreation-program/subsidized-programs/` **200, 112,190 b**,
     full prose read today. Parent `…/register-for-a-recreation-program/` renders as the section
     landing. The policy media page is a link on the child, not a typed URL I could confirm
     independently — see *what moved*. PASS on the legs that carry the row.
  3. *Catchment* — Whitby only, in the source's words: *"you must be a Whitby resident and living
     within 25% of the low income cut-offs as set by the Government of Canada."* Two proofs of a
     Whitby address required. PASS.
  4. *In-population* — the ODSP route is real and verbatim: proof of family income may be *"Most
     current Government Social Assistance statement through Ontario Works or Ontario Disability
     Support Program listing eligible family members."* An ODSP household proves income on its
     statement instead of an NOA. In-scope. PASS.
  5. *Contact* — **the finder's number is wrong.** See *what moved*. Address 575 Rossland Rd E
     confirmed on the site. PASS after correction.
  6. *Currency* — page carries the forward-dated instruction *"2025 Notice of Assessment will be
     required as of May 1, 2026"* and the note *"Values are updated each year in February"*; income
     table matches the finder's figures digit-for-digit. PASS.
- **What moved:**
  - **CONTACT CORRECTION.** Finder carries `905-655-2010`. The page's own contact block and the
     site footer both publish **905-430-4300 / service@whitby.ca**. `905-655-2010` does appear in
     the page's intro line ("give us a call at 905-655-2010") — so both are on the page, but the
     footer/general Town number is 905-430-4300. Carry **both**, labelled: 905-655-2010 =
     Recreation/Access Program enquiry line (the one the programme text names); 905-430-4300 =
     Town general line. The finder recorded only one and did not label it.
  - **MISSING CROSS-ROUTE — the biggest completion.** The page carries a whole section the finder
     did not: *"**Region of Durham Recreation Program Cards** — If you receive Ontario Works, speak
     to your caseworker to request a Recreation Program Card. The cards grant access to the same
     programs and memberships included with our Access Program."* That is a second, faster door —
     but note it is keyed to **Ontario Works, not ODSP**. An ODSP household must apply to the Town;
     an OW household can ask its caseworker. That asymmetry is exactly the kind a caregiver acts on.
  - **The ODSP statement proves income, it does not waive the income test.** The finder's framing
     ("an ODSP household qualifies on its statement") reads as auto-qualification. The page does
     not say that: the statement is an accepted *proof of total family income* and the household
     still has to fall inside the published table. Phrase it as a document route, not a gate.
  - Sibling page **"Inclusion Services"** sits in the same section menu — a separate candidate, not
     part of this row, but named here so it is not lost.
  - Everything else the finder wrote is right as written: the two-tier 100%/50% table (all seven
     rows match), the $125/$225/$150 session caps, the 55+ membership inclusion, the two-proofs-of-
     address rule, the CCB requirement for any listed child under 18.
- **Catchment, per municipality:** Whitby only. Not region-wide; no claim to the northern three.
- **Dated facts:**
  - *"2025 Notice of Assessment will be required as of May 1, 2026"* — already fired. Phrasing that
    survives: **"since 1 May 2026 the Town requires the 2025 NOA; the requirement rolls forward
    each May 1."**
  - Income table: **"values as published for the 2026 cycle; the Town restates them each February."**

---

### D006 Whitby Sickness or Extreme Poverty tax relief (Municipal Act s.357)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Town of Whitby (intake) + the **Assessment Review Board**, a provincial tribunal
     (decision). Statutory basis s.357 Municipal Act named on the page. PASS.
  2. *URLs* — `…/tax-rebate-and-relief-programs/sickness-or-extreme-poverty/` **200, 110,246 b**,
     full prose read. PASS.
  3. *Catchment* — Whitby only, and narrower than "resident": it is relief against a **Whitby
     property tax bill**, so it reaches property-tax payers. A renter is out. PASS with that added.
  4. *In-population* — disability income named twice in the evidence list: *"income statements from
     your employer or any other sources of income (e.g. long term disability)"* and
     *"documentation related to the Ontario Disability Support Program, if applicable"*, plus a
     WSIB example. Sickness must be *causing* the inability to pay. PASS.
  5. *Contact* — **finder recorded NO contact at all.** Supplied: Town of Whitby – Tax Services,
     575 Rossland Rd E, Whitby ON L1N 2M8; **905-430-4300 / service@whitby.ca** (footer).
  6. *Currency* — live page inside the current tax-relief menu. Weakest leg of the row; no dated
     artifact on the page itself. PASS-thin.
- **What moved:**
  - **⚠ THE HARD DEADLINE, which the finder missed entirely and which decides whether a family can
    use this at all.** Source, verbatim: *"**All applications must be received by the last day of
    February to make application for the previous year.**"* The finder's row describes an open
    application ("Download or contact us for a copy… submit by email or post"). It is not open —
    it is an annual window that closed on **28 February 2026 for the 2025 tax year**. A caregiver
    reading our row today would be told to apply for relief they can no longer apply for this
    cycle.
  - **NOT ONGOING RELIEF.** Source: *"This program is not intended to assist applicants on an
    ongoing basis, but rather it is intended to provide one-time or temporary relief due to
    financial hardship."* The finder's row implies a repeatable benefit.
  - **A MANDATORY HEARING THE APPLICANT MUST ATTEND.** Source: *"You must attend your hearing
    unless you provide authority to someone else to represent you at the hearing. **If you do not
    attend, the ARB may dismiss your appeal.**"* The hearing is a **teleconference**; the ARB mails
    or emails a Notice of Hearing; the first teleconference only sets further dates. For a family
    where the sick person is the applicant, "you must attend a tribunal hearing or send a
    representative" is the operative burden and it was absent from the row.
  - **Evidence burden is heavy and was under-stated**: documentation *for each adult living in the
    household*, a full year of bank statements for **all** accounts, a listing of all assets
    including home/vehicles/RRSPs, and monthly bills — all *"must relate to the tax year of your
    appeal."*
  - Confirmed as written: the Doctor's Statement requirement, the ARB-not-Council decision route,
    the "reduction or cancellation" outcome, the retain-proof-of-submission advice.
- **Catchment, per municipality:** Whitby only, and only against a Whitby property tax account.
- **Dated facts:**
  - Application window: **"applications must reach the Town by the last day of February for the
    previous tax year; the window for the 2025 tax year closed 28 February 2026 and the next opens
    for the 2026 tax year, closing 28 February 2027."** (Not "you can apply.")

---

### D008 Pickering Seniors and Persons with Disabilities Snow Clearing
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Pickering, municipal corporation. PASS.
  2. *URLs* — `…/snow-removal-and-clearing/seniors-and-persons-with-disabilities-snow-clearing/`
     **200, 97,447 b**, table re-read from served markup. Siblings present in the section menu.
     PASS.
  3. *Catchment* — Pickering only; the fee test is keyed to the **Tax Assessment for the home on
     title**, so it reaches Pickering homeowners. PASS.
  4. *In-population* — verbatim: *"You must be over the age of 65, or if under 65 years, have proof
     of permanent physical **or cognitive** disability"*, and *"Priority will be given to residents
     with proof of permanent disability."* The cognitive limb is confirmed first-party — the
     finder's flag that Pickering is unusual in naming it holds. PASS.
  5. *Contact* — Customer Care Centre **905.683.7575**, confirmed twice in this page's own footer
     (the finder had taken it from a different page). PASS.
  6. *Currency* — see the dated-facts problem below. PASS with a rewritten date frame.
- **What moved:**
  - **⚠ THE CURRENCY EVIDENCE IS NOW THE PROBLEM, not the strength.** The finder called it
    *"strong and dated"* on the banner *"Spots are still available for the 2025/2026 winter season
    – apply today!"* That banner is still on the page today — but the page also states
    *"**The program operates from November 1, 2025 to April 30, 2026.**"* **That season ended
    almost four months ago.** The page has not been rolled to 2026/27. A row carrying the banner as
    a live call to action tells an August caregiver to apply today for a season that is over. This
    is the dated-fact failure the brief names, and it is live in this row.
  - **CAPACITY CAP AND LOTTERY — missing, and it changes the answer.** Source: *"The program
    accommodates **750 qualified applicants**"* and *"Qualified applications will be selected by the
    use of an **electronic lottery system**, if applicable or necessary, and applicants will be
    notified accordingly."* Meeting the criteria does not get you the service. The finder's row
    reads as an entitlement.
  - *"Apply any time - Applications will continue to be accepted until all spots are full"* — the
    real intake rule, also missing.
  - A **2025/2026 information sheet** is linked from the page (a second first-party artifact).
  - Confirmed exactly as written: the whole four-band fee table including the **GAINS → $0.00**
    free tier, the line-260 basis, the both-owners-on-title income-combining rule, and the
    cheque-with-application barrier (I re-read that sentence; there is still no published
    pay-later or waiver route).
- **Catchment, per municipality:** Pickering only. No region-wide claim.
- **Dated facts:**
  - Season: **"the most recently published season ran 1 November 2025 – 30 April 2026 at the fees
    in the table; as of 22 August 2026 the City had not yet posted the 2026/27 season, so a family
    should treat the fee bands as last-published and confirm the new season before sending a
    cheque."** Not "spots are still available."
  - Fee bands: **"fees as published for the 2025/26 season."**

---

### D029 Uxbridge Recreation Subsidies page
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Township of Uxbridge, municipal. PASS.
  2. *URLs* — `https://www.uxbridge.ca/explore-and-play/recreation/recreation-subsidies` **200**,
     full body read to the end of the Jumpstart paragraph. PASS.
  3. *Catchment* — **this is one of the few genuinely northern-township-sourced rows in the batch,**
     and it is the Township publishing a region-wide fact about itself: *"All Grade 5 students
     living in Durham Region are eligible"*, redeemable at *"Uxpool, the Uxbridge Arena, or any
     participating recreation centre in Durham Region."* Uxbridge redemption points are named
     first-party. PASS, and it is evidence usable by other rows.
  4. *In-population* — **the honest read is that this page is weak on the disability hook and the
     finder said so.** Grade 5 Action Pass has none. Jumpstart's is the phrase *"regardless of
     financial or accessibility barriers"* and *"kids of all abilities"* — marketing prose, not an
     eligibility clause. Ships as a **recreation-access route**, not as a disability programme.
  5. *Contact* — **finder recorded only the Durham Health Connection Line.** The page's own footer
     publishes the Township: **51 Toronto Street South, PO Box 190, Uxbridge ON L9P 1T1 ·
     905-852-9181 · fax 905-852-9674.** Added.
  6. *Currency* — pass dates are the current 2025–26 cycle. PASS.
- **What moved:**
  - **THE JUMPSTART ROUTE EXISTS AND THE FINDER SAID IT DIDN'T.** Finder: *"the page links to
    Canadian Tire Jumpstart Charities and gives **NO** township-side route, no form, no contact."*
    Half right — there is no *Township* form — but the page's Jumpstart paragraph hyperlinks
    **`https://jumpstart.canadiantire.ca/#wanttoapply`**, i.e. straight to Jumpstart's own
    "want to apply" anchor. That is the family's actual route and it was recorded as absent.
    Extracted from the served markup, not inferred.
  - The Action Pass paragraph also links **`https://www.durham.ca/en/health-and-wellness/physical-activity.aspx`**
    as the Region-side page. Second missing URL.
  - Township contact added (above).
  - The unpunctuated sentence ending *"built through sport"* is still unpunctuated on the live page
    — the finder's transcription is exact.
- **Catchment, per municipality:** Uxbridge is the publisher and a named redemption point. The
  Grade 5 Action Pass itself is **region-wide by its own words, sourced from a northern township** —
  this satisfies the § DURHAM northern-evidence rule for the Action Pass specifically. Jumpstart is
  a national charity programme with no Township-published catchment.
- **Dated facts:**
  - Action Pass: **"the current pass year runs 2 September 2025 to 6 September 2026; a Grade 5
    student picking one up after 6 September 2026 needs the following year's pass, which the
    Township has not yet posted."** The finder wrote "valid to September 6, 2026" — true, but it
    expires in roughly two weeks and the row must not read as open-ended.

---

### D035 Scugog Fire Department — confidential registry of residents with disabilities
- **VERDICT:** SHIP
- **Six tests:**
  1. *Entity* — Scugog Fire Department, a department of the Township of Scugog. Governmental. PASS.
  2. *URLs* — `https://www.scugog.ca/council-and-administration/accessibility/` **200, 22,431 b**;
     the registry paragraph read verbatim off the served body. PASS.
  3. *Catchment* — Township of Scugog only, and the finder claims nothing wider. PASS.
  4. *In-population* — *"a confidential database of residents with disabilities to provide
     assistance during an emergency situation"*; no age or diagnosis gate. Serves anyone with a
     disability in Scugog. PASS.
  5. *Contact* — **Fire Hall 905-985-2384**, confirmed verbatim in the source sentence; it is the
     entire route. Township 905-985-7346 / 181 Perry Street, Port Perry. PASS.
  6. *Currency* — the page also carries the **2025 Accessibility Compliance Report** and the
     **2024-2028 Multi-Year Accessibility Plan**, both dated first-party artifacts on the same
     maintained page. PASS.
- **What moved:** **Nothing on the row's own facts — this is one of the clean ones, and I am saying
  so explicitly because a clean pass is the surprising outcome here.** The quoted sentence matches
  the live page word for word, including its placement near the bottom of the Accessibility page
  rather than under `/fire-and-emergency-services/`; the finder's warning about where a sweep would
  miss it is correct.
  - One addition, not a correction: the same page publishes an **"Accessible Resources"** link list
    naming Abilities Centre, Alzheimer Society of Durham Region, Canadian Hearing Society, CMHA
    Durham, CNIB, Community Care Durham, Diabetes Canada, Durham Medical, Epilepsy Durham,
    Grandview Kids, March of Dimes, Ontario Shores, Vision Loss Rehabilitation Ontario and
    **WindReach Farm** — a Township-curated provider set, and a **northern-township** witness for
    several of them. Worth mining; not part of this row.
- **Catchment, per municipality:** Scugog only.
- **Dated facts:** none in the row. Supporting artifacts: 2025 Compliance Report, 2024-2028 plan —
  both current as at 2026-08-22.

---
### D087 Abilities Centre (+ T.I.M.E. Program, Gentle Motion)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — own domain `abilitiescentre.org` (200) **plus a CRA registry number printed in its
     own footer: Registered Canadian Charitable Organization number 88981 9116 RR0001.** Two
     independent authoritative places. PASS.
  2. *URLs* — org site **200, 55,963 b** (apex redirects to `/home`). The live parent for both named
     programmes is **`https://abilitiescentre.org/programs/post-rehabilitation-(1)`** (200, 45,147 b)
     — the finder typed no programme URL, so this is a gap filled, not an error corrected.
     Healthline record `?id=188169` re-loaded 200. PASS.
  3. *Catchment* — healthline says *"Durham"*; the Centre is a **single site at 1 Jim Flaherty St,
     Whitby**, and publishes no municipal catchment. See the northern note below.
  4. *In-population* — TIME™ inclusion prose confirmed verbatim on the healthline record. Site-side,
     Gentle Motion names *"individuals living with Parkinson's, Multiple Sclerosis, early-onset
     dementia, or older adults"*. PASS.
  5. *Contact* — 905-665-8500, services@abilitiescentre.org confirmed in the site footer; the
     post-rehab desk is **postrehab@abilitiescentre.org / 905-665-8500 ext. 114 (Carrie Dain,
     Manager for Post Rehabilitation)**; fax **289-278-4418**. Hours from the site footer:
     Mon–Fri 6am–9pm, Sat–Sun 8am–3pm. PASS, expanded.
  6. *Currency* — finder called the healthline stamps *"May 22, 2026 — WEAK"*, and was right to.
     Currency is now **strong from the first-party side**: news items dated 2026 (National
     AccessAbility Week 2026, a Region-of-Durham symposium), a `© 2026` footer, and a live 2026-27
     admissions cycle on a sibling programme. PASS on first-party evidence, not on the index.
- **What moved:**
  - **⚠ THE COST LINE IS WRONG AND IT IS THE FIELD A FAMILY ACTS ON.** Finder carries
    *"Membership fees apply"* (the healthline's words) for the whole row. The Centre's own
    post-rehabilitation page prices these classes **separately from membership**: **Gentle Motion
    $240 + tax and fees for 12 weeks / 24 classes ($10/class), Mon & Wed 11:30 am–12:15 pm**;
    **Active Lungs $115 + tax per stream ($5/class)**. "Membership fees apply" understates the cost
    of the exact programmes the row names.
  - **⚠ A FEE-ASSISTANCE ROUTE THE ROW OMITS — and it is keyed to our population.** `/support-us/
    membership/membership-assistance-program`: *"provides reduced membership fees for individuals
    and families who face financial challenges"*; income verification *"may include a Notice of
    Assessment, three recent pay stubs, **an ODSP Statement**, proof of CPP, or any additional proof
    of income."* **Package must be requested at the Welcome Desk** — not downloadable — and
    *"Members supported through the Membership Assistance Program must **re-apply annually**."*
    Also: **$10 administration hold fee**, **$30 cancellation fee**, holds 1–3 months on 10 days'
    notice. This is the single most useful thing on the Centre's site for an ODSP household and it
    was absent from the row.
  - **TIME™ provenance corrected**: the programme was **created by University Health Network** and
    is *facilitated* by Abilities Centre; the site links a **Referral Form** directly. The
    healthline's *"Physician referral required"* is right; the ownership was unstated.
  - **A SCHEDULE CONTRADICTION between the two witnesses.** Healthline record 188169 publishes TIME
    hours as *"Tue, Thu 12noon-1pm, 1:30pm-2:30pm"*; the Centre's own page gives no TIME schedule
    and gives Gentle Motion as Mon & Wed. Do not publish the index's hours as the Centre's.
  - **Two post-rehab programmes the row does not name**: **Active Lungs** (virtual, with Lung Health
    Foundation, for COPD/pulmonary fibrosis/asthma) and **Respiratory & Cardiac Maintenance**.
  - **⚠ DO NOT INGEST "ASAD" AS A DISABILITY PROGRAMME.** It is the **Academy for Student Athlete
    Development** — an elite-athlete academy requiring *"competitive club, provincial or national
    levels of competition"*. It sits under `/programs/` next to the therapeutic streams and is the
    exact test-4 trap the brief describes (the title is not the filter). Named here so a later
    sweep does not carry it.
  - Genuinely present and not in the row: a **Sensory Room**, and a **Therapeutic Recreation**
    stream (Active Connection, Creative Café, MasTR Chef, Girls Get Active, Nature TRek, and
    Therapeutic Recreation in Schools).
- **Catchment, per municipality:** One site, Whitby. Healthline's *"Durham"* is a directory
  area-served field, **not** a service commitment, and there is **no northern-township evidence of
  delivery**. The one real northern witness is indirect and worth carrying: the **Township of
  Scugog's own Accessibility page lists Abilities Centre in its "Accessible Resources"** — i.e. a
  northern municipality points residents here. That is a referral, not a local site: a Brock or
  Beaverton family is looking at roughly an hour each way to Whitby, twice a week for a 24-class
  block. Say that rather than "serves Durham Region".
- **Dated facts:**
  - Gentle Motion / Active Lungs: **"the most recently published block ran 20 April – 8 July 2026
    (12 weeks, 24 classes, two stat-holiday skips on 18 May and 1 July) at $240 / $115 + tax; that
    block has ended and the next had not been posted as at 22 August 2026 — call ext. 114 for the
    current block."** The finder's row implied a standing programme.
  - Healthline stamp: **"index record last updated 22 May 2026; currency rests on the Centre's own
    2026 artifacts, not on the stamp."**

---

### D113 Funerals and Burials (Region of Durham)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — Region of Durham, Social Services Department. Governmental. PASS.
  2. *URLs* — the two eSCRIBE agenda packages are the row's evidence and the finder loaded both
     (2024 and 2023 budget books, 141 pp each). I did **not** re-download 4 MB and 5.7 MB PDFs; I
     tested the claim from the other end — see *what moved*. The `durham.ca/health-and-wellness/
     deceased-management/` page is correctly recorded as NOT this programme.
  3. *Catchment* — the budget line says *"low-income residents of Durham Region"*, upper-tier and
     therefore all eight municipalities by construction (Regional social assistance is delivered
     region-wide from four offices). PASS.
  4. *In-population* — indirect, and the finder framed it correctly: the eligibility sentence is
     defined **by reference to ODSP receipt**, so a caregiver must be told which of the two doors
     applies to them. PASS as routing knowledge with a real disability hinge.
  5. *Contact* — **DOWNGRADE. See below.** The finder's 905-666-6240 is single-witness from a
     funeral home.
  6. *Currency* — the wording appears in two council-tabled budget books (2023 and 2024) and the
     eSCRIBE corpus carries it into the 2026 budget meeting. PASS.
- **What moved:**
  - **I CONFIRMED THE ABSENCE THE FINDER ASSERTED, BY A STRONGER METHOD, AND IT HOLDS.** Method,
    named as the brief requires: I pulled **`durham.ca/sitemap.xml` in full — 2,409 URLs — and
    grepped the complete location list for `funeral|burial|cremat`. Zero hits.** I then read
    `/living-here/living-with-low-income/` and `/living-here/ontario-works-social-assistance/
    additional-benefits/` end to end; the additional-benefits page enumerates dental and vision and
    **does not mention funerals or burials.** Grain: this is an absence **on durham.ca's public web
    estate**, not an absence of the programme — the programme is evidenced in the Region's own
    budget book. Carry it as *"the Region funds this and publishes no page about it."*
  - **⚠ CONTACT CORRECTION — the row's route number is not the Region's.** Finder carries
    *"1-800-372-1102 or 905-666-6240"*, the second sourced only from a funeral-director's website.
    The Region's own Ontario Works page publishes **905-666-6239**, toll-free **1-888-721-0622**,
    Bell Relay 905-660-6223, interpreter line 1-800-523-1786. **905-666-6240 appears nowhere on
    durham.ca.** Do not publish a one-digit-off number sourced from a third party as the intake
    line for a benefit a family needs *before a funeral*. Route to 905-666-6239 or the family's
    local OW office.
  - **THE FOUR OW OFFICES, WHICH THE ROW DID NOT HAVE, AND ONE IS A NORTHERN FINDING.**
    Ajax 140 Commercial Ave (fax 905-428-7401, AjaxOW@durham.ca) · Oshawa 200 John St W Unit C1A
    (905-436-7361, OshawaOW@durham.ca) · Whitby 605 Rossland Rd E (905-666-6218, WhitbyOW@durham.ca)
    — all **Mon–Fri 8:30–4:30** — and **Uxbridge, 2 Campbell Drive Unit 301/305 (905-852-4573,
    UxbridgeOW@durham.ca), open MONDAY 8:30–4:00 AND THURSDAY 8:30–4:30 ONLY.** That is the §DURHAM
    failure mode caught in the field: the counter is open five days in Oshawa and two in Uxbridge,
    and **there is no OW office in Brock, Scugog or Clarington at all.**
  - Unresolved and now doubly confirmed: **the per-funeral maximum is published nowhere.** The
    finder could not find it in the budget book or any HSSC agenda 2022-12→2026-06; I could not
    find it on the web estate either. Ships thin with the gap named, and it belongs in
    `notes/phone_ledger.md` — a caregiver has to phone to learn the cap.
  - Confirmed as written: the two-stream structure (a separate non-recipient low-income stream,
    with OW/ODSP recipients covered through the assistance stream), the *"apply before the funeral"*
    rule, and the ~$275K gross / ~$174K net budget scale.
- **Catchment, per municipality:** all eight for the benefit; **the counters are not**. Ajax,
  Oshawa, Whitby, Uxbridge only, with Uxbridge two days a week.
- **Dated facts:** budget wording stable across the 2023 and 2024 books and carried into the 2026
  budget cycle — phrase as **"the line has appeared in every Regional budget book from 2023 through
  the 2026 cycle"**, not "as of 2024".

---

### D130 Dual Diagnosis Service (DDS) — Ontario Shores
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Ontario Shores Centre for Mental Health Sciences, a public specialty psychiatric
     hospital; provincial Public Accounts line cited by the finder. PASS.
  2. *URLs* — `/services/dual-diagnosis-service` **200, 120,428 b** · `/accessing-care/condition/
     accessing-care-intellectual-disabilities` **200, 125,969 b** · `/accessing-care/make-referral-
     ontario-shores` **200, 127,860 b** (finder had it in sitemap only; now loaded). PASS.
  3. *Catchment* — confirmed as the finder recorded it: **no geographic scoping clause is published.**
     The gate is clinical. Do not infer "Durham only" and do not infer region-wide either.
  4. *In-population* — this is the row that best fits our population and the criteria are exact:
     *"Individuals must be between the ages of 18 and 65 years, have an intellectual developmental
     disorder in the mild to severe range (documentation may be required) that was identified prior
     to 12 years of age."* PASS.
  5. *Contact* — **the finder was right to refuse to guess, and the refusal still stands.** The
     service page publishes **no phone**. I loaded `/contact-us` (200, 126,586 b) and it gives the
     address **700 Gordon Street** and parking information but **no switchboard number in the served
     body**. Route by the **"Make a Referral"** page, not by a number. Phone-ledger item.
  6. *Currency* — the dated first-party article *"Don't worry, she's part of 'the fam' now!",
     **July 08, 2026***, about Grace, 23, with Cornelia de Lange Syndrome, is live on the service
     page. Six weeks old. Strong. PASS.
- **What moved:**
  - **THE UNIT SIZE AND THE SERVICE LIST WERE MISSING.** Source: *"a **10-bed** specialized
    inpatient unit"*, with a published service list: specialized interprofessional assessments,
    diagnostic clarification, medication review, individualized programming, **behavioural
    assessment**, **family support, education and consultation**, inclusion of community partners,
    discharge planning, and **outreach services including education and training for the family and
    community agencies**. The family-education limb matters to a caregiver and was not in the row.
  - **⚠ A THREE-WAY DATE-OF-IDENTIFICATION CONFLICT ACROSS THE HOSPITAL'S OWN PAGES.** DDS service
    page: *"identified **prior to 12 years of age**."* Accessing-care page: *"must have been
    determined **prior to age 12 years**."* But the **Dual Diagnosis Outreach** page (D131) says
    *"diagnosed **prior to age 18**."* Two say 12, one says 18. The finder recorded the 12 for both
    units. Carry the discrepancy: **for the inpatient unit the published gate is 12; the outreach
    arm publishes 18, so a person identified at, say, 15 should be referred to outreach and not
    turned away on the inpatient page's wording.** This is the more consequential of the two
    contradictions on this pair.
  - The finder's process timings (accepted referral → clinician contact within a week → 60–90 min
    virtual assessment → ~90 min virtual psychiatric consultation → admission generally several
    weeks, typically under 90 days) are **confirmed verbatim on the accessing-care page**, plus one
    the row lacks: *"arrangements may be made for this **when an appropriate bed is available on the
    unit which can take several weeks**"* — i.e. a bed wait sits between consultation and admission.
  - The three hard exclusions the finder flagged (18–65 both ends, identification before 12,
    no family self-referral) are all confirmed word for word.
- **Catchment, per municipality:** none published, in any direction. **This row must NOT be written
  as region-wide** — §DURHAM's failure mode dressed as a strength. It is clinically gated and
  physically in Whitby.
- **Dated facts:** the July 08 2026 article is the currency anchor — phrase as **"the hospital was
  publishing about this unit's patients as of 8 July 2026"**, which stays true as it ages.

---

### D131 Dual Diagnosis Outreach — Ontario Shores
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1. as D130, PASS. 2. `/services/dual-diagnosis-outreach` **200, 119,909 b**, body
  read. PASS. 3. no geographic clause; clinical gate. 4. *"assessment and psychiatric consultation
  to individuals with an intellectual developmental disorder and mental health disorder and/or
  challenging behaviour"* — in-population. PASS. 5. no phone on the page; same phone-ledger item as
  D130. 6. same July 08 2026 article; delivered virtually. PASS.
- **What moved:**
  - **⚠ THE ROW'S ELIGIBILITY QUOTE IS INCOMPLETE IN TWO WAYS, AND ONE REVERSES A REJECTION.** The
    page's full inclusion criterion, verbatim: *"Individuals between 18-65 years of age must be
    **medically stable** and present with an intellectual disability (**IQ below 70, diagnosed prior
    to age 18**) and a serious mental health illness and/or associated behavioural difficulties."*
    Two additions: **"medically stable"** is a criterion the row does not carry, and the
    identification cutoff on this page is **18, not 12**. The finder wrote *"Treat 18–65 as
    operative (it matches DDS and the accessing-care page)"* — the ages match, but the
    **identification cutoff does not**, and the finder's row imports DDS's age-12 rule onto a page
    that says 18. Correct it: **the outreach arm is the door that stays open for a person
    identified between 12 and 18.**
  - The internal contradiction the finder DID flag is real and I re-read both blocks: **Age field
    *"For ages 18 +"* against Inclusion Criteria *"Individuals between 18-65 years of age"***, on
    the same page, adjacent. Confirmed exactly as written, typo-free. Keep the caveat.
  - Accessing-care adds the alternative numeric test the row lacks: *"IQ less than 70 **or below the
    3rd percentile**"* — a person with no IQ score on file can qualify on percentile.
- **Catchment, per municipality:** none published. Virtual delivery removes the travel barrier that
  constrains D130 — worth saying, because for a Brock or Beaverton family this is the arm that is
  actually reachable.
- **Dated facts:** as D130.

---

### D132 Vocational Rehabilitation Service (IPS) — Ontario Shores
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — as above, plus a second governmental relationship confirmed on the page: an
     **authorized service provider with Region of Durham Employment Services in collaboration with
     MLITSD**, and an **approved Employment Ontario community employment service provider**. PASS,
     and stronger than the row claims.
  2. *URLs* — `/services-available-self-referral` **200, 118,674 b** · `/services/vocational-
     rehabilitation-services` **200, 123,972 b** (the finder had this one unloaded). Both live. PASS.
  3. *Catchment* — **the finder's "MEDIUM on catchment (none published)" is now REFUTED — it IS
     published.** Verbatim: *"We provide service to **any individual seeking employment within
     Durham Region**"*, and the service *"aims to assist you in finding meaningful employment
     **within Durham Region**."* Correct the row from unpublished to published.
  4. *In-population* — and here the two first-party pages say **different things, both true, and the
     row carries only one.** The self-referral overview: *"IPS is an evidence-based approach that
     supports **individuals with mental illness** to obtain and maintain employment."* The service
     page: *"**You do not require a mental health diagnosis to access our services**"* and *"We are
     **not a clinical treatment service**."* A caregiver told "this is for people with mental
     illness" would wrongly rule themselves out. Carry both sentences.
  5. *Contact* — no phone on either page; the route is a form (below). Phone-ledger item.
  6. *Currency* — live EO provider status and a current OCEAN referral workflow. PASS.
- **What moved:**
  - **THE ROUTE WAS MISSING AND IT IS NOT A PHONE CALL.** Verbatim: *"To access Vocational Service
    support offerings, please complete an **online OCEAN referral** and select **"Vocational
    Rehabilitation Service (18-65 years)"** for community employment supports, or **"Grove School
    Secondary Support Program (17-21 years)"** for academic supports. **Individuals can self-refer
    to our service; you do not require a referral from a healthcare professional.**"* The finder's
    ⭐ point about self-referral is confirmed — but the mechanism (OCEAN, with a specific dropdown
    value) is the operable detail and it was absent.
  - **A 17-YEAR-OLD STREAM SITS BESIDE IT.** *"Grove School Secondary Support Program (17-21
    years)"* — Ontario Secondary School credits earned during treatment, delivered with the **Durham
    District School Board**, also self-referral. That is a transition-age education door in a
    hospital, and it is not in the pool as far as this row shows. Flagged for the orchestrator.
  - **What the service actually does**, none of which was in the row: individualized assessment,
    career counselling, skills training, 1:1 employment counselling, pre-employment workshops, and
    — the money line — *"**Leverage Employment Ontario financial supports** in accordance to strict
    ministry policies to support your employment goals and reduce barriers to employment."*
  - Two other self-referral services on the same page, for completeness: **Health Care Worker Assist
    (18+, health care workers only)** and the **Ontario Structured Psychotherapy Program (18+)**.
- **Catchment, per municipality:** published as Durham Region. §DURHAM check: **the service is
  delivered from Whitby and no northern delivery point is published**, so the region-wide claim is
  a first-party commitment about who may apply, not evidence of a Brock/Scugog/Uxbridge site. State
  it as "open to anyone job-seeking in Durham; delivered from Whitby."
- **Dated facts:** none dated in the row.

---

### D158 DMHS Supportive Housing + Rent Supplement Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Durham Mental Health Services within **Lakeridge Health**, a public hospital
     corporation. PASS.
  2. *URLs* — **the finder's instrument note is confirmed and now has a number on it.**
     `…/supportive-housing-programs/` returns **200 but only 54,791 b and its two accordion tiles
     render with empty bodies** — the served text is nothing but the tile titles and the Central
     Connect block. The real prose is at `…/durham-mental-health-services/` (**200, 155,235 b**).
     Both re-verified today. PASS on the page that carries the content.
  3. *Catchment* — Durham Region agency-wide; **only McKay House is located (Whitby)**, exactly as
     the finder said. Scott/Skene/Sims/Ballantyne and Smith/Barlow remain unlocated.
  4. *In-population* — **⚠ THIS IS WHERE THE ROW FAILS AS WRITTEN. SEE BELOW.**
  5. *Contact* — Central Connect **905-440-7534 / 1-833-392-7363 · fax 905-440-7560 ·
     CentralConnectMHA@lh.ca**, plus patient self-referral and provider e-referral forms —
     all confirmed verbatim on both pages. PASS.
  6. *Currency* — sitemap `<lastmod>2025-09-24</lastmod>`; page footer © 2026 Lakeridge Health.
     PASS-thin.
- **What moved:**
  - **⚠⚠ THE MOST CONSEQUENTIAL CORRECTION IN THIS BATCH: A HARD EXCLUSION THAT EXCLUDES OUR
    POPULATION, QUOTED IN FULL BY THE SOURCE AND ABSENT FROM THE ROW.** Verbatim, in the Eligibility
    (Supportive Housing) block: *"**The program cannot accommodate individuals who have a
    significant cognitive/intellectual impairment as a primary diagnosis or who are in need of
    ongoing medical services.**"* The row as written offers *"Individuals between the ages of 16 and
    up with a serious, long-standing mental illness"* and nothing else — so a caregiver of an adult
    with a developmental disability **and** a serious mental illness reads this row, calls Central
    Connect, and is turned away at the door on the primary-diagnosis test. This is precisely the
    dual-diagnosis population that D130/D131 exist to serve. **The row must ship carrying the
    exclusion and pointing dual-diagnosis families at Ontario Shores instead.**
  - Two further eligibility criteria also missing: *"Those who are **willing and able to live
    cooperatively with others**"* and *"Those who **want and need** the services we offer."*
  - **The ladder's own framing was under-stated**: *"Clients have the opportunity to **progress
    through** our housing programs as greater independence is sought and achieved"* — it is a
    graduated tenancy, not a housing allocation.
  - **McKay House is specified**: *"This home for **15 residents** is **double staffed 24 hours per
    day**."* Low-support (Smith, Barlow) has **on-site staff during specific hours only, with after-
    hours emergency support provided from other programs** — a real overnight-coverage difference
    between rungs, and the thing a family weighing the ladder needs.
  - Present on the same page and not in the row: a **DMHS Seniors Program** operating inside
    **Durham Region Non-Profit Housing, Ajax Municipal Housing, Realstar and Durham Region Local
    Housing Corporation sites**, and an **Indigenous Addiction and Mental Health Outreach Worker,
    Connie Spencer, 905-439-0268 / cspencer@lh.ca**, for self-identified First Nation, Métis and
    Inuit community members. The second is directly relevant to the §DURHAM MSIFN rule and is a
    named, reachable person.
  - Confirmed as written: ages **16+**, the three named support tiers, and the Rent Supplement
    sentence with no dollar figure published.
- **Catchment, per municipality:** Whitby confirmed (McKay House). **Six of the seven named houses
  have no published municipality**, so the row cannot tell a Brock or Clarington family whether
  there is a bed near them. That gap is the row's honest state and must stay visible.
- **Dated facts:** none dated. Currency rests on a 2025-09-24 lastmod — say **"last site update
  September 2025"**, not "current".

---

### D173 Oak Ridges Hospice of Durham (Port Perry)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — own domain live, and **Charitable Registration Number 81051 1329 RR0001 printed in
     the site's own footer** — matching the finder's number, and a CRA registry is the second
     authoritative place. PASS.
  2. *URLs* — `/` **200, 42,220 b** · `/admissions-intake-information/` **200, 36,642 b** ·
     `/faq/` **200, 39,566 b**, all read in full. ⚠ Instrument note for the wave: **all three
     return a 200 with a ZERO-BYTE body to a `curl --compressed` that also sends an explicit
     `Accept-Encoding` header**; they only yield with the header omitted. A sweep using the
     stricter header set would have recorded this hospice as empty. PASS.
  3. *Catchment* — **could not settle, and the finder's flag stands.** I read the home page,
     admissions, FAQ and footer end-to-end: **there is no catchment sentence anywhere on the site.**
     The only placement is the Central East Healthline filing it under Durham North East — **one
     backend**. Ships with catchment recorded as unpublished.
  4. *In-population* — *"individuals living with a life-limiting illness who are approaching the
     final stages of life"*, **no age criterion published**. A working-age adult qualifies on the
     same terms. PASS.
  5. *Contact* — **289-225-0215 (Mon–Fri business hours)** confirmed twice, on admissions and FAQ,
     and labelled as the line for urgent inquiries and for reporting health-status changes.
     1722 Scugog St, Port Perry L9L 1E2. PASS.
  6. *Currency* — © 2026 footer, Rotary bath-trolley donation item, live impact stories. PASS.
- **What moved:**
  - **⚠ THE FINDER'S UNREAD TRUNCATION RESOLVES TO A REAL OUT-OF-POCKET COST.** The finder wrote
    *"with one stated exception (page truncates at 'the cost of…'; verify what it names)."* It
    names this: *"**The only exception is the cost of stretcher transfer to the hospice, which is
    not covered and is the responsibility of the family. This is a private pay service arranged
    through a third-party provider.**"* A row that says "completely free of charge" and stops there
    hands a family a bill at the worst possible moment. **This is the single most valuable
    completion on the row.**
  - **⚠ A PROGNOSIS CONTRADICTION INSIDE THE SITE, AND THE ROW CARRIES ONLY THE STRICTER HALF.**
    Admissions page readiness criteria: *"Your healthcare team has told you that your **prognosis is
    less than 2 months**."* FAQ, same site: *"Someone who has a life-limiting illness with a
    **prognosis of less than 3 months**."* The finder recorded 2 months only. Carry both and say the
    operative determination is made at the **Suitability Assessment** — otherwise a family with a
    ten-week prognosis self-screens out against a page that would have taken them.
  - **The referral rule is stricter than the row says, and it is a barrier.** *"Any healthcare
    provider… can initiate a referral. **However, all referrals must include involvement from the
    client's Most Responsible Physician (MRP)**… **We require direct MRP-to-MRP contact**."* Plus:
    the provider must complete the **Oak Ridges Hospice Intake Form** available on the site, and the
    Intake Coordinator contacts **the client or their SDM/POA within 1 to 3 business days**.
  - **Bed offers go to the referring provider, not the family**: *"Bed Offers are made to the
    **referring healthcare provider**"*, and *"If the client is not yet eligible, they will remain on
    our waitlist, and we will continue to check in with **their healthcare provider**."* A family
    waiting for a call from the hospice will not get one — the loop runs through the doctor. Not in
    the row.
  - Confirmed as written: 24/7 nursing, pain and symptom management, emotional and spiritual
    support, meals and accommodation all free; the Suitability Assessment step; the waitlist.
- **Catchment, per municipality:** **UNPUBLISHED — say so.** Located in Scugog (Port Perry), which
  makes it the one residential end-of-life bed physically in northern Durham. Under §DURHAM this is
  the reverse of the usual failure: a genuinely northern asset with no stated catchment, and the
  honest row says "located in Port Perry; the hospice publishes no catchment — ask at referral."
- **Dated facts:** none with an expiry. Currency: **"the site was publishing news and impact stories
  into 2026 and carries a © 2026 footer."**

---

### D184 R.A.M.P. — Recreation Access Membership Program (City of Oshawa)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Oshawa, municipal, governed by Council policy SRV-14-01. PASS.
  2. *URLs* — `/explore-play/recreation/assistance-and-support/` **200** · `/explore-play/
     recreation/memberships-and-admissions/` **200** · the policy PDF `…/access-to-recreation-
     policy.pdf` **200, 156,232 b, `application/pdf`** (content-type verified, not just the status)
     · the online form host `forms.oshawa.ca/Recreation/Recreation-Access-Membership-Form-RAMP`
     **200, 26,572 b** — the form itself resolves, which is the leg that usually breaks. PASS on all
     four.
  3. *Catchment* — City of Oshawa only: *"If you are an Oshawa resident with a permanent
     disability."* Proof of Oshawa address required on the form. PASS.
  4. *In-population* — five automatic-enrolment proofs confirmed verbatim (ODSP, CPP-Disability,
     CNIB card, Access 2 Entertainment card, Disability Travel Card). PASS.
  5. *Contact* — Service Oshawa **905-436-3311** confirmed in the page footer. PASS.
  6. *Currency* — memberships page stamped **"Membership Fees as of Jan 1, 2026"** and *"Group
     Fitness add-on is $44.99 effective Jan 1, 2026"*; site © 2026. PASS.
- **What moved:**
  - **⚠ A WHOLE SECOND ELIGIBILITY DOOR IS MISSING FROM THE ROW, AND IT IS THE ONE FOR FAMILIES WITH
    NO CARD.** Verbatim: *"**If you do not have one of the above-mentioned verification methods, you
    can complete the R.A.M.P. application form providing two professional references.** Professional
    references must confirm: you have a permanent disability · the disability restricts you from
    performing activities within the range considered normal · the disability cannot be eliminated
    by the use of a technical aid."* The finder's row lists only the five card/benefit proofs — so a
    family whose child has a severe developmental disability but who is not yet on ODSP and holds no
    Access 2 card reads our row and concludes they are ineligible. **They are not.**
  - And the turnaround that goes with it: *"Please note it could take **up to two weeks** before you
    hear back on the status of your application when determining eligibility via a professional
    reference check."* Automatic enrolment is immediate; the reference route is not.
  - **A SUPPORT-PERSON ENTITLEMENT, unstated in the row and separate from R.A.M.P. membership:**
    *"If you are a **caregiver accompanying a participant for supportive purposes, you may do so at
    no extra cost**. Caregivers who wish to take part fully in a program or amenities in a facility
    are required to pay applicable program or admission fees."*
  - **FAMILY R.A.M.P. IS TIGHTER THAN THE ROW SAYS.** The web page says *"any spouse or child, 17
    years of age and younger, living at the same address"*; the **application form adds the test the
    row does not have** — *"any spouse or child living at the same address, **and who are listed as
    dependants on the O.D.S.P. receipt**"* — and defines *"Family"* as *"two adults
    (parents/guardians) and their children 17 years of age and younger living at the same
    residence."* Being at the address is not enough; you must be on the receipt. The finder's ⚠ that
    Family R.A.M.P. is ODSP-gated and not available on CPP-D is **confirmed and now doubly gated.**
  - Siblings on the same page, not part of this row but real: the **Recreation Fee Assistance
    Program** (35% discount, gross family income not more than **25% above the LICO threshold**,
    read from **line 15,000** of the NOA), an **Oshawa Grade 5 Action Pass** giving a free Level 1
    membership, and a note that the **Durham Region Child Care Fee Subsidy** can cover City camp
    fees with the parent portion payable to the City.
  - Everything the finder quoted from the benefits list and the policy PDF is confirmed word for
    word. The finder's ⭐ rating of this row is deserved.
- **Catchment, per municipality:** Oshawa only. No region-wide claim, none implied.
- **Dated facts:** **"membership fees as published effective 1 January 2026; the R.A.M.P. free Level
  1 membership and 35% discounts are not themselves dated, but the fee they discount is restated
  each January."**

---

### D203 Community Living Ajax/Pickering and Whitby (CLAPW)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — **three independent witnesses, two backends.** Own site (see the domain correction
     below); the Central East Healthline record `?id=50451` (5-digit id = healthline family);
     and a **CanadaHelps/CRA charity listing under the legal name "Ajax-Pickering and Whitby
     Association for Community Living"**, linked from the org's own footer. PASS.
  2. *URLs* — **⚠ DOMAIN CORRECTION.** The row types `www.clapw.org`. That host **redirects to
     `https://www.cl-apw.org/site/home`** (200) — the live site is **cl-apw.org**, hyphenated.
     `@clapw.org` remains the live **email** domain, so the two must not be conflated. Children
     verified 200: `/site/contact-us`, `/site/youth-services-suffix`, `/site/services`. Healthline
     record 200. PASS after repointing.
  3. *Catchment* — see below; the healthline's *"Durham Region"* is the field the row copied.
  4. *In-population* — *"Support and services to individuals with developmental disabilities"*,
     DSO-approved for the adult service-support programmes. PASS.
  5. *Contact* — 905-427-3300 · **fax 905-427-3310** · info@clapw.org · 36 Emperor St, Ajax L1S 1M7;
     Community Connections 177 Dowty Rd, Ajax, 905-683-6732 — all confirmed on the org's own contact
     page, which also names **Lisa McNee Baker, Executive Director** (via the healthline) and
     **Sharon Burgess, 905-999-6718** for volunteering. Hours Mon–Fri 8am–4pm. PASS, expanded.
  6. *Currency* — healthline stamp **March 27, 2026** (the finder correctly called this WEAK); the
     org's own site independently advertises a **2026 Spirit of Summer** season and a PA-Day
     edition, which is the strong leg. PASS on first-party evidence.
- **What moved:**
  - **⚠ THE AGE FIELD IS WRONG AND IT SHUTS A DOOR ON 15-, 16- AND 17-YEAR-OLDS.** The row says
    *"adults (DSO-gated, so 18+)"* — reasoning from the healthline's DSO intake sentence. The
    agency's own **Youth Services** page publishes: *"Our Youth Break Program is designed for
    individuals **aged 15–25** and runs during **March Break, PA Days, and Summer Break**."* DSO
    does not gate that; it has its own contact. **A caregiver of a 16-year-old told "18+, go through
    DSO" loses a school-break programme their child is eligible for today.** Correct the age band
    to: adult service-support programmes 18+ via DSO; **Youth Break / Spirit of Summer 15–25,
    direct to the agency.**
  - **THE YOUTH ROUTE IS A DIFFERENT NUMBER FROM THE ROW'S.** *"Contact Us Today: 905-999-6718 ·
    spiritofsummer@clapw.org"*, and for the PA Day edition *"Call us at (905)-261-9377."* The row's
    only route is *"Contact Development Services Ontario at 1-855-277-2121"*, which is the wrong
    door for the youth stream.
  - **THE COST FIELD IS INCOMPLETE.** Row carries the healthline's *"$10 annual membership fee ·
    Community Participation Program is a fee for service."* The agency's own site prices a named
    programme: **Path to Employment — "Cost: $200 per person"** (job interview skills, resume
    building, rights training, handling money and banking, **"Employment Impacts on ODSP"**, travel
    and transit safety). "Fee for service" with no number is not an answer a family can act on;
    this one has a number.
  - **THE SERVICE LIST IS ROUGHLY THREE TIMES LONGER THAN THE HEALTHLINE'S.** The row carries five
    services. The org publishes: Community Connections · Community on Campus · Employment Solutions
    · Youth Services · Supported Group Living · Supported Independent Living · **Intensive Support**
    · **Treatment Home** · **Urgent Response** · **Host Family** · **Individual Transition
    Planning** · **Individualized Funding** · **Case Management Services** · **Passport Funding**.
    **Urgent Response, Host Family, Individual Transition Planning and Passport Funding are four of
    the highest-value things a Durham developmental-disability family can be told exist**, and none
    of them reached the register row. This is the "open the finder file / open the agency's own
    surface" movement the wave brief describes, and it is a third of this row's value.
  - Also on the org's surface: **eight residential group homes**, an **Estate Planning Guide**, a
    **HEROS self-advocates group**, a **Family Group** and quarterly newsletter, and a
    PerfectMind member portal (`clapw.perfectmind.com`).
- **Catchment, per municipality:** **CORRECT THE ROW DOWN, DO NOT COPY THE INDEX.** The healthline
  publishes *Area Served: Durham Region*. The agency's own words are narrower and are the ones to
  use: *"Community Living Ajax-Pickering and Whitby has eight residential group homes and a variety
  of other service locations **in Durham Region**"* — with every named address in **Ajax**, and the
  organisation's own name naming **Ajax, Pickering and Whitby**. **There is zero evidence of a
  Brock, Scugog or Uxbridge presence**, and north Durham is served by a different Community Living
  body. Under §DURHAM this is the exact "true in Oshawa, false in Brock" shape: publishing "serves
  Durham Region" would send a Beaverton family to an agency whose name excludes them. Written
  catchment: **Ajax, Pickering, Whitby (offices and group homes in Ajax); not the northern three.**
- **Dated facts:** healthline stamp 27 March 2026 — phrase as **"index record refreshed March 2026;
  the agency's own 2026 season pages are the currency evidence."** Spirit of Summer runs to a school
  calendar: **"March Break, PA Days and Summer Break; spaces are stated to fill quickly."**

---

### D217 Durham Region Para Sport and Recreation Opportunities Fund
- **VERDICT:** SHIP-WITH-CORRECTION *(as routing knowledge — organisation-facing, not a family row)*
- **Six tests:**
  1. *Entity* — Region of Durham + **Durham Community Foundation, Charity Reg. #898797931RR0001**
     (printed in DCF's own footer). Governmental + registry. PASS.
  2. *URLs* — the November 19 2025 Region release **200** and re-read in full; **the fund's own
     administering page `durhamcommunityfoundation.ca/parasport` 200, 90,511 b** — the finder cited
     this only as a string inside a news release and never loaded it. Loaded now, and it changes
     three fields. PASS.
  3. *Catchment* — *"Durham Region-based organizations supporting residents of Durham Region."*
     PASS.
  4. *In-population* — parasport/adapted sport for people with disabilities; the funded programmes
     name youth and adults with developmental disabilities. PASS as an upstream funder.
  5. *Contact* — **DCF: 905-430-6507 · 2-157 Harwood Avenue North, Box 250, Ajax L1Z 0B6.** The row
     carried only the Region's switchboard and a bare domain. Added.
  6. *Currency* — a **future-dated application window**, below. PASS, strongly.
- **What moved:**
  - **⚠ THE $3,000 CAP IS NOT ON THE FUND'S OWN PAGE.** The row states *"A maximum allowable grant
    of $3,000 is available per organization per year"* as though it were a standing rule; it is
    sourced from a 2024 launch release. **DCF's live parasport page publishes no per-grant maximum
    at all** — it publishes eligible applicants, eligible project types and eleven scored criteria.
    Do not carry a cap the administering foundation no longer publishes.
  - **⚠ THE MONEY FIGURES ARE SUPERSEDED, AND THE FUND IS NEARLY SPENT.** Row: *"Opportunities Fund
    started at $25,000; Legacy Fund is an $85,000 (later $85,500) permanent endowment."* Live from
    DCF: the Opportunities Fund *"**has already provided $22,616.20 in grants since inception**"*
    — against a $25,000 flow-through that the Region's own release says runs *"until the funds are
    fully allocated."* **Roughly $2,400 remains in the Opportunities Fund.** And the legacy total is
    larger than the row's $85,500: *"The initial budgeted legacy fund target of $60,230 was
    surpassed by about 240 per cent for a **total of $145,579**."* Three figures in the row are
    stale; the correct framing is that the **Opportunities Fund is a nearly-exhausted flow-through
    and the Legacy Fund's annual interest is the ongoing source.**
  - **⚠ A LIVE FUTURE-DATED FACT THE ROW DOES NOT HAVE, AND IT IS TEN DAYS AWAY.** DCF, verbatim:
    *"**The application stream will open September 1, 2026.**"* Today is 22 August 2026. Written as
    a date that survives: **"as at 22 August 2026 the stream was CLOSED and due to open on
    1 September 2026"** — not "applications at DurhamCommunityFoundation.ca/Parasport", which reads
    as open now.
  - **BOTH FUNDS ARE PUBLISHED UNDER TWO DIFFERENT NAMES ON THE SAME PAGE** — *"Para Sport and
    Recreation"* in the heading and *"**Adapted** Sport & Recreation"* in the recognition criterion.
    Anyone matching this fund by name later needs both strings.
  - Eligibility tightened from the row's paraphrase: *"Charitable organizations (**non-profit
    organizations must partner with a registered charity**)"* and *"**Requires funding beyond the
    funds requested in this application**"* — i.e. the fund will not be an applicant's only source.
  - **⭐ NORTHERN EVIDENCE, recovered from the recipient list and worth more than this row.** The
    2025 recipients include *"**Precious Minds Support Services**: Introduction of the **Fitness
    Zone Gym Program**, an accessible workout initiative for youth and adults with developmental
    disabilities, in partnership with **Curves, Uxbridge**."* That is a named, funded,
    disability-specific programme **physically in Uxbridge** — independent corroboration of the
    §DURHAM addendum's Precious Minds finding, and a candidate in its own right. Also funded:
    Abilities Centre (wheelchair basketball), Golf Canada, ParaSport Ontario with **Pickleplex
    Pickering** (para pickleball, wheelchairs available), and **WindReach Farm** (cycling, archery,
    bocce, yoga). Four of the five are directly usable leads.
- **Catchment, per municipality:** the fund is region-wide by construction. Its **delivered**
  footprint, from its own recipient list, reaches **Uxbridge** (Precious Minds/Curves), **Pickering**
  (Pickleplex), **Whitby** (Abilities Centre) and **Uxbridge again** (WindReach Farm, Ashburn) —
  which is unusually good northern evidence for a Durham row.
- **Dated facts:**
  - **"Application stream opens 1 September 2026; it was not open on 22 August 2026."**
  - **"~$22,616 of the $25,000 Opportunities Fund had been granted as at the fund page read on
    22 August 2026; the fund runs until fully allocated."**
  - **"Legacy Fund total $145,579, granted from interest annually in perpetuity beginning June
    2025."**

---

### D239 Distress Centre Durham
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — published as a Lakeridge Health MH&A programme on lh.ca. PASS.
  2. *URLs* — `…/distress-centre-durham/` **200, 123,629 b**, read in full. PASS.
  3. *Catchment* — Durham Region, per the parent MH&A page. A phone line, so catchment is not a
     travel question. PASS.
  4. *In-population* — a general distress line, not disability-keyed; it earns its place as the
     24-hour crisis door a caregiver needs at 3 a.m. Routing knowledge with real value.
  5. *Contact* — **905-430-2522 / 1-800-452-0688**, confirmed verbatim under the heading *"Are you
     in distress? Distress Lines:"*. **The label was read, not just the number** — this is the
     crisis line, not an administrative line. PASS.
  6. *Currency* — *"in operation since 1970"*; sitemap lastmods 2025-08-29 / 2025-08-26. PASS.
- **What moved:**
  - **⚠ A SUSPENDED SUB-PROGRAMME, STATED BY THE SOURCE, ABSENT FROM THE ROW.** Verbatim: *"DCD also
    runs a **call-out program** designed for community members, including seniors, who benefit from
    scheduled calls from our amazing volunteers"* — and then: *"**The call out program is not
    currently accepting new referrals. More information will be provided when the referral process
    resumes.**"* This is the Waterloo *"cancelled until further notice"* shape exactly. A caregiver
    looking for scheduled wellness calls for an isolated adult must be told this door is shut, not
    sent to it.
  - **A SECOND STREAM WITH A DIFFERENT DOOR**: *"**Suicide Survivors Program** Referrals can be
    directed to **Central Connect**"* (905-440-7534 / 1-833-392-7363). Bereavement-by-suicide
    support is a distinct need and it does not go through the distress line.
  - **⚠ THE ROW'S COST/HOURS QUOTE IS NOT ON THIS PAGE.** The row carries *"Available 24/7 – free
    and confidential support."* I grepped the served body: **the strings "24/7", "24 hours", "free
    and confidential" do not appear on this page.** What the page does say is *"phone support
    **without a referral or a wait time**"*. The 24/7 claim may be true and is repeated elsewhere,
    but it is **not corroborated by the page the row cites** — the row must either source it
    properly or say "no referral and no wait time" instead. Flagged for the phone ledger.
  - **THE FUNDING FRAGILITY IS PUBLISHED AND IS A CURRENCY SIGNAL**: *"DCD support services relies
    **solely on donated funds** for all operations. Without the generous support from our community,
    this essential service would not be sustainable."*
  - The finder's honest MEDIUM on the age floor is confirmed: **no age floor is published**, and
    absence of a stated floor is still not a stated absence of one. The **18+** on the page is the
    *volunteer* requirement, not a caller requirement — worth stating so nobody mis-reads it later.
- **Catchment, per municipality:** all eight; a toll-free line reaches Brock and Scugog on the same
  terms as Oshawa. One of the few rows where region-wide is safe.
- **Dated facts:** **"operating since 1970; the call-out program was suspended to new referrals as
  at 22 August 2026, with the page stating the process will resume."**

---

### D241 Hospital to Home (H2H)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — *"an integrated team including Lakeridge Health (including Pinewood and Durham
     Mental Health Services) and **Canadian Mental Health Association**"* — confirmed verbatim.
     PASS.
  2. *URLs* — **confirmed: H2H has no page of its own and is not in the sitemap.** Its only
     first-party text is two paragraphs inside `…/durham-mental-health-services/` (200, 155,235 b).
     The finder's note is exactly right. PASS-thin, and the thinness is the source's, not ours.
  3. *Catchment* — *"Services provided **in-person at LHO and LHAP**"* — Lakeridge Health Oshawa and
     Lakeridge Health Ajax Pickering. See the northern note. PASS.
  4. *In-population* — mental-health transition support, not disability-keyed. Routing knowledge.
  5. *Contact* — **Chris Cull, DMHS Peer Support Specialist, chcull@lh.ca, ext. 36154**, confirmed;
     the page adds a line the row lacks and a caregiver would use: *"**Chris can often be found in
     the ED. Please feel free to reach out for any questions.**"* A named person you can find in
     person is a better instruction than an extension. PASS.
  6. *Currency* — 2025-09-24 lastmod, named living staff member. PASS-thin.
- **What moved:**
  - **⚠ THE ROUTE IS CLINICIAN-FACING AND THE ROW DOES NOT SAY SO.** *"Referrals can be sent via
    **Epic**, 'after visit procedures', 'Hospital to Home', 'Peer Support'"* — Epic is the hospital's
    EMR. A family cannot send an Epic referral. The usable family instruction is the email, the
    extension, or finding Chris in the ED; everything else is for staff.
  - **⚠ §DURHAM: THIS SERVICE DOES NOT REACH THE NORTH, AND THE ROW'S SILENCE READS AS IF IT DOES.**
    H2H is in-person **at two lakeshore hospitals only**. Per the established rule that north-west
    Durham runs on **York-region health infrastructure**, a person in crisis presenting at their
    nearest hospital in Uxbridge is inside **Oak Valley Health**, not Lakeridge — so **no H2H team
    meets them**, and no Lakeridge-scoped page will ever say so. Write the row as **"available if
    you are admitted to, or in the ED at, Lakeridge Health Oshawa or Lakeridge Health Ajax
    Pickering"** — never as a Durham-wide service.
  - Confirmed as written: the ED + inpatient scope and the pre-discharge linking function.
- **Catchment, per municipality:** Oshawa and Ajax/Pickering by hospital site. Not Brock, Scugog or
  Uxbridge. Clarington, Whitby and the rest reach it only by being admitted to one of the two sites.
- **Dated facts:** none. Currency **"page last updated September 2025; the named contact was current
  then."**

---
### D249 Toronto Military Family Resource Centre (Toronto MFRC)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — *"a community-based, non-profit charitable organization charged, **under a Memorandum
     of Understanding with the Department of National Defence**, with the delivery of the Military
     and Veteran Family Services Program"* — confirmed verbatim on `cfmws.ca/toronto/toronto-mfrc`.
     A DND MOU is a governmental relationship. PASS.
  2. *URLs* — `/toronto/toronto-mfrc` **200, 26,657 b** · `/toronto/welcome-to-toronto/about-the-
     greater-toronto-area` **200, 25,303 b** · `/support-services/families/children-youth/families-
     with-special-needs` **200, 25,520 b**. All three read. ⚠ Same zero-byte-on-strict-headers
     behaviour as Oak Ridges — cfmws.ca returns a 200 with an empty body when an explicit
     `Accept-Encoding` header is sent. PASS.
  3. *Catchment* — **confirmed verbatim, and Durham is named by the source itself:** *"The area of
     responsibility for the Toronto MFRC spans the Greater Toronto Area and includes the City of
     Toronto and the Regions of **Halton, Peel, York, and Durham**."* PASS.
  4. *In-population* — the H1 *"Families with Children & Youth with Disabilities"* and the sentence
     *"the challenges of the military lifestyle can be greatly amplified for families with children
     with disabilities and/or illness"* are live and exact. ⚠ But the real gate is membership of the
     CAF community — see below. PASS with the gate stated.
  5. *Contact* — **5 Yukon Lane, Toronto M3K 0A1 · info@torontomfrc.ca · 416-633-6200 ext. 4311 ·
     Monday to Friday 8:00 am – 4:00 pm** — all four confirmed verbatim today. PASS.
  6. *Currency* — © 2026 CFMWS; the disability page is live with current programme links. PASS.
- **What moved:**
  - **⚠ THE ELIGIBILITY GATE IS NOT WRITTEN DOWN IN THE ROW AND IT IS THE FIRST THING A FAMILY NEEDS
    TO KNOW.** Everything here is for the **CAF/veteran community** — the site's own membership
    construct is *"Become a CF One member."* The row's ages field says *"family-wide"* and its cost
    field says *"free to the CAF community"* in a parenthesis. A caregiver reading our row could
    reasonably think this is a disability service open to any Durham family. It is not. Put the
    military-family gate in the eligibility field, not in a cost note.
  - **TWO NAMED SUPPORTS MISSING FROM THE ROW'S LIST OF FOUR.** The disability page's own
    "Support and Useful Links" block lists, alongside the three SOT reimbursement programmes and the
    Guide: the **Family Information Line** and — under Related Content — a **Youth Crisis Texting
    Service**. A 24-hour national line and a youth crisis text service are exactly the two things a
    caregiver in distress reaches for, and neither was carried.
  - The finder's ⚠ about the half-finished rename is **confirmed today, unchanged**: the page
    `<title>` still reads *"Families with children with special needs"* while the H1 reads
    *"Families with Children & Youth with Disabilities."* Useful for later matching, exactly as the
    finder said.
  - Route confirmed and slightly widened: contact the centre directly, **or `education@cfmws.com`
    for the MFS Education team**, which the page names as the contact for the whole disability
    stream.
- **Catchment, per municipality:** all eight Durham municipalities are inside the stated area of
  responsibility. **§DURHAM check: an "area of responsibility" is a commitment, not evidence of
  northern delivery.** Everything in-person happens at 5 Yukon Lane in north Toronto. From
  Beaverton or Cannington that is roughly a two-hour drive each way. The reimbursement programmes
  (SOT tutoring, child & youth disability, camps) are money-to-the-family and are genuinely
  location-neutral; the centre's programming is not. Write the row that way.
- **Dated facts:** the FY2026-27 SOT application windows the finder cites are on a sibling
  programme, not this page — phrase as **"the SOT reimbursement programmes publish annual FY
  windows; confirm the current one before applying."**

---

### D260 Special Connections (EarlyON, Region of Durham)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Region of Durham, EarlyON Child and Family Centres. Governmental. PASS.
  2. *URLs* — **⚠ THE ROW'S URL ADVICE IS STALE AND POINTS THE WRONG WAY. See below.**
  3. *Catchment* — **the biggest movement on this row; see below.**
  4. *In-population* — *"a free accessible program for families and children with special needs…
     sensory sensitive, non-judgmental and supportive environment"* — the finder's quotes are from
     the Region's own programme-description catalogue and I have no reason to doubt them; the
     catalogue link (**"Program Descriptions"**) is live on the page today. PASS.
  5. *Contact* — site phones as the finder recorded, plus the Region: 605 Rossland Rd E, 311
     in-region / 905-668-7711 / 1-800-372-1102. PASS.
  6. *Currency* — the finder's KEyON calendar events (2026-08-06, -20, -27) are the right kind of
     evidence and are the strongest leg here. PASS.
- **What moved:**
  - **⚠ URL CORRECTION, AND IT REVERSES THE FINDER'S INSTRUMENT NOTE.** The finder wrote: *"The
    `/en/….aspx` path that other Durham finders recorded as the dead old-site pattern serves a full
    live page here; the new-pattern `…/living-here/earlyon-child-and-family-centres/` is the one
    that 404s. **The correct live URL is the `.aspx` one.**"* Measured today:
    `https://www.durham.ca/en/living-here/earlyon-child-and-family-centres.aspx` returns
    **HTTP/2 301** with `location: /living-here/child-care-and-early-years/earlyon-child-and-family-
    centres/`. The canonical live URL is the **new-pattern one, one path segment deeper than the one
    the finder tested** — and it is the only EarlyON entry in durham.ca's 2,409-URL sitemap. The
    finder's `…/living-here/earlyon-child-and-family-centres/` does indeed 404 (**a 53,911-byte
    404 — another instance of "a body is not a status"**) because it is missing
    `/child-care-and-early-years/`. **Repoint the row to the canonical URL and delete the "use the
    .aspx" instruction**, which will rot the moment the Region drops the redirect.
  - **⚠⚠ THE §DURHAM CATCH, AND IT IS A REAL ONE.** The Region's live page splits EarlyON delivery
    between **two different providers on a north/south line**: *"**Durham Farm and Rural Family
    Resource** (Uxbridge, Brock-Beaverton, Cannington, Sunderland)"* and *"**YMCA Family Support and
    Enrichment Programs** (Pickering, Ajax, Whitby, Oshawa, Port Perry, Clarington)."* The row names
    neither provider. And the four sites where the finder confirmed Special Connections actually
    running — Ajax, South Oshawa, Whitby, Port Perry — are **all on the YMCA side.** **Not one
    confirmed Special Connections event sits at a Durham Farm and Rural Family Resource site**, i.e.
    nowhere in Uxbridge, Brock, Beaverton, Cannington or Sunderland. The row's catchment sentence
    (*"open to all families across the Durham Region… drop-in, no catchment test at the door"*) is
    true of EarlyON generally and **misleading about this programme**: a Brock family told
    "Special Connections is a free Durham-wide EarlyON drop-in" would drive to Cannington and find
    a general EarlyON, not a sensory-sensitive one. Write it as: **confirmed running in Ajax,
    Oshawa, Whitby and Port Perry (Scugog); not evidenced at any of the four northern rural sites,
    which are run by a different provider.**
  - **KEyON registration detail the row lacks**: *"each adult needs their own account"*, and the
    keytag must be **picked up in person at an EarlyON site** — you cannot complete sign-up online.
  - The finder's warning about **"Connections café"** as a published-but-unscheduled sibling is well
    judged and I would keep it exactly as written.
- **Catchment, per municipality:** Ajax ✅ · Oshawa ✅ · Whitby ✅ · Scugog (Port Perry) ✅ ·
  Pickering / Clarington — YMCA sites, programme not confirmed · **Brock, Uxbridge — different
  provider (Durham Farm and Rural Family Resource), programme NOT evidenced.**
- **Dated facts:** *"the programme description catalogue PDF is dated 2023; the currency comes from
  KEyON calendar events, which were live for August 2026 when checked."*

---

### D264 Mobile ID and Benefits Access Hubs (Region of Durham Social Services)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Region of Durham, Social Services, with Service Canada and CRA CVITP volunteers.
     PASS.
  2. *URLs* — `…/id-and-benefits-access-hubs/` **200, 33,122 b** and `…/disability-tax-credits-and-
     benefits/` **200, 26,433 b**, both re-read today in full. PASS.
  3. *Catchment* — **CORRECTED AND NARROWED. See below.**
  4. *In-population* — confirmed verbatim: *"**Service Canada can help with Canada Disability
     Benefit and Canadian Dental Care Plan applications**"* is on the hub services table, and the
     CDCP sentence naming *"adults with a valid **Disability Tax Credit certificate**"* appears
     twice. PASS.
  5. *Contact* — **the row had only the Region switchboard. The page publishes a programme mailbox:
     `LivingwithLowIncome@Durham.ca`.** Added.
  6. *Currency* — a **future-dated Fall 2026 schedule**, below. PASS.
- **What moved:**
  - **⚠ THE CATCHMENT CLAIM IS NOW FALSE FOR THE NORTH, AND THE NORTH IS THE PART THE ROW WAS
    PRAISED FOR.** The finder's catchment reads *"rotates — the current page names Oshawa,
    Bowmanville (Clarington), Ajax, Pickering and **Cannington (Brock)** among others"*, and the
    provenance heading celebrates that *"it travels to Cannington"*. **The Fall 2026 schedule now
    published on that same page lists exactly three events:** Whitby Public Library, 405 Dundas St
    W — **Monday, October 19, 2026, 11:30 a.m.–5:30 p.m.** · Ajax Public Library, 55 Harwood Ave S —
    **Tuesday, October 20, 2026, 11:30 a.m.–4 p.m.** · Clarington Library, Museums and Archives
    (Bowmanville Public Library), 163 Church St — **Thursday, October 22, 2026, 11:30 a.m.–5:30
    p.m.** **No Cannington. No Oshawa. No Pickering. Nothing north of Whitby.** Cannington survives
    on the page only as a leftover exclusion in the services table (*"All hubs except Cannington"*),
    which is what the finder read as a location list. **The hubs do not currently reach Brock,
    Scugog or Uxbridge.** This is the §DURHAM failure mode in its purest form and it was live in
    the row.
  - **AND THE PAGE ITSELF SUPPLIES THE NORTHERN ANSWER — a per-municipality ID-clinic map that is
    the single most useful thing on it and is entirely absent from the row.** Verbatim:
    - *"**Whitby, Oshawa and Clarington**: Identification (ID) clinics for birth certificate
      applications are held from **8:30 to 11 a.m. on the last Monday of each month at John Howard
      Society (JHS) offices** in Durham Region."* (This is the same JHS as D270 — the two rows
      corroborate each other.)
    - *"**Ajax and Pickering**: **Community Development Council Durham (CDCD)** holds identification
      clinics **every Thursday** for Ajax/Pickering residents who have low income. To book an
      appointment for ID replacement, call **905-686-2661, ext. 147**, or email
      **outreachservices@cdcd.org**."* (This supplies D013's missing contact — see that row.)
    - *"**Uxbridge, Scugog and Brock**: **North House** offers **year-round** ID replacement for
      birth certificates and Ontario Photo Cards. For assistance with ID replacement, please contact
      a service navigator at **289-640-1929 or 705-432-8654, ext. 103**."*
    **That is a named, year-round northern door with two phone numbers**, and it is what a Brock
    family should actually be sent to instead of a hub that will not come to them. **North House is
    a new candidate** and I am flagging it to the orchestrator.
  - Full hub service menu, confirmed: RESP/Canada Learning Bond · SIN · **Ontario driver's licence,
    health card and photo ID (all hubs *except Cannington*)** · benefits including CDB and CDCP via
    Service Canada · tax filing (*"we are still confirming volunteers for some locations"*) · birth
    certificate applications · CVITP benefits outreach · food bank information · Social Services ·
    Health Department · Durham Region Transit · **Durham Community Health Centre's Primary Care
    Mobile Clinic (all hubs except Cannington)** · Welcome Centres (Oshawa and Bowmanville only) ·
    CDCD (Ajax and Pickering only). Several of these are municipality-limited and the row treated
    the menu as uniform.
  - **From the DTC page, seven federally-funded navigation organisations the row does not name**, all
    quoted from the Region's list of *"organizations funded to provide disability navigation
    services to persons with disabilities and their families and caregivers"*: Canadian Association
    of the Deaf · Disability Alliance British Columbia / Disability Alliance Canada · **Inclusion
    Canada** · Indigenous Disability Canada / BC Aboriginal Networks on Disability Society · Mood
    Disorders Society of Canada · **Plan Institute** · Vision Loss Rehabilitation Canada. For a
    family stuck on a DTC form, free one-to-one federal navigation help is a better answer than a
    hub date in October.
  - Also on the DTC page and not in the row: **RDSP mechanics with figures** — Canada Disability
    Savings **Bond** up to **$1,000/yr to a $20,000 lifetime limit, with no contribution required**,
    and the **Grant** matching to **$3,500/yr, $70,000 lifetime**.
- **Catchment, per municipality:** Hub events Fall 2026 — **Whitby, Ajax, Clarington only.**
  ID clinics year-round — JHS for **Whitby/Oshawa/Clarington**, CDCD for **Ajax/Pickering**, North
  House for **Uxbridge/Scugog/Brock**. Between them the eight are covered, but **not by the hubs**.
- **Dated facts:**
  - **"The Fall 2026 hubs run 19, 20 and 22 October 2026 at Whitby, Ajax and Bowmanville libraries;
    as at 22 August 2026 they had not yet happened and no further Durham dates were published."**
    Not "Fall Hub events in October and November 2026", which implies a wider programme than the
    three dates listed.
  - CDB: **"Service Canada begins its 2026-2027 eligibility review in June; current clients and
    their spouse must have filed by the 30 April deadline to avoid interruption."**

---

### D270 John Howard Society of Durham Region — Justice Services
- **VERDICT:** SHIP-WITH-CORRECTION *(as routing knowledge — the finder is right that it is not a
  disability row, and I am not upgrading it)*
- **Six tests:**
  1. *Entity* — JHS of Durham Region, a local affiliate of John Howard Society of Ontario; a third
     live domain surfaced, `jhsd.ca` (see contact). PASS.
  2. *URLs* — `johnhoward.on.ca/durham/justice-services/` **200, 29,708 b** · `/durham/contact/`
     **200, 28,834 b** · `/durham/fee-schedule/` **200, 26,193 b**. The finder's instrument
     correction (content lives under `johnhoward.on.ca/durham/`, `jhsdurham.on.ca` is a redirecting
     alias) is **confirmed**. ⚠ Same zero-byte-on-strict-headers behaviour as Oak Ridges and CFMWS.
     PASS.
  3. *Catchment* — **CORRECTED. See below.**
  4. *In-population* — **the finder's honesty holds and I am endorsing it: there is NO disability
     hook published**, and the programmes are gated on charge type and age. `low` as a disability
     row; real as routing knowledge for a caregiver whose adult child faces a minor charge.
  5. *Contact* — **⚠ THE ROW'S OFFICE/PHONE MAPPING IS WRONG. See below.**
  6. *Currency* — WP `modified` dates confirmed by the finder; the contact page names a full current
     staff roster including CEO **Dianna Eastwood**. PASS.
- **What moved:**
  - **⚠ CONTACT CORRECTION, BOTH SIDES QUOTED.** The row carries: *"Oshawa (75 Richmond St W, L1G
    1E3) · Whitby (#200-114 Dundas St E, 905-666-8847) · Bowmanville/Clarington (132 Church St,
    905-623-6814) · **Ajax (by appointment, 905-579-8482)**."* The live contact page says:
    *"**Oshawa (Main Office)** — 75 Richmond St. West, Oshawa, On L1G 1E3 — **t: 905-579-8482** —
    Email: jhsd@jhsd.ca."* **905-579-8482 is the Oshawa main line, not an Ajax line — and there is
    no Ajax office on the page at all.** The row would have a Pickering or Ajax family phoning
    Oshawa believing they were booking a local appointment. Two more locations the row misses:
    **The Loft (Youth Centre), 1595 Prestonvale Rd, Courtice — 905-623-6814 ext. 452** and
    **Newcastle Youth Centre, 1780 Rudell Rd, Newcastle — ext. 454**, plus residences **Whitby
    House 905-668-4614** and **Oshawa House 905-434-5388**. Corrected mapping: Oshawa (main)
    905-579-8482 · Whitby 905-666-8847 · Clarington/Bowmanville 905-623-6814 · Courtice · Newcastle
    · two Oshawa/Whitby residences · **email jhsd@jhsd.ca**.
  - **THE FEE SCHEDULE, WHICH THE FINDER SAID TO CHECK, NOW HAS NUMBERS — AND A DATE PROBLEM.** It
    is headed *"**Agency Fee Schedule 2024**"* and publishes: Anger Management (Adults) 7 sessions
    **$300** · DADS (fathers experiencing separation/divorce) 8 sessions **$160** · Active Parenting
    (5-12) 6-8 sessions **$200** · Active Parenting (Teen) **$200** · Cooperative Co-parenting 7
    sessions **$200** · **Record Suspension Assistance — "determined at intake"** · Smart Serve $40
    · Safe Food Handling $75. So: the diversion programmes are free, the **counselling** programmes
    are not, and the record-suspension price is **unquotable in advance**. The schedule is two years
    old — say **"fee schedule as published for 2024; confirm before booking."**
  - **RECORD SUSPENSION ELIGIBILITY, in the source's own three tests**, absent from the row: convicted
    in Canada under a federal act or regulation (or convicted abroad and transferred to Canada) ·
    **sentence completed including fines, restitution, probation and parole** · **required wait time
    met based on the date of the offence**. The middle one is what stops most applicants and it was
    not carried.
  - **A PROGRAMME THE ROW DOES NOT LIST: John School** — a court-approved one-day 8-hour diversion
    for solicitation offences, *"upon successful completion, the charge is typically withdrawn."*
  - **A CROSS-ROW CORROBORATION worth recording**: the Region's own hubs page (D264) states that
    **JHS offices host birth-certificate ID clinics, 8:30–11 a.m. on the last Monday of each month,
    for Whitby, Oshawa and Clarington residents.** That is a second, governmental witness to JHS
    Durham's operation and a concretely useful service the JHS page itself does not advertise.
  - Confirmed as written: Community Service Order (18+, non-violent, court-ordered, **funded by the
    Ministry of the Solicitor General**), Direct Accountability pre-charge (DRPS referrals) and
    post-charge (Crown referrals, assessed by a Community Justice Worker), self-referral for record
    suspensions.
- **Catchment, per municipality:** Oshawa, Whitby, Clarington (Bowmanville, Courtice, Newcastle).
  **NOT Ajax** — the row's fourth office does not exist on the current page. Pickering, Brock,
  Scugog and Uxbridge have no JHS Durham office; a northern family reaches this only by travelling
  to Oshawa. The Region's ID-clinic line independently scopes JHS clinics to **Whitby, Oshawa and
  Clarington** — the same three, from an independent source.
- **Dated facts:** **"fee schedule as published for 2024"**; WP page-modified dates 2025-09-17
  (Justice Services) through 2026-05-21.

---
### D105 Child Care Fee Subsidy (Region of Durham)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1. Region of Durham, Children's Services — governmental. PASS. 2. `…/child-care-
  fee-help-subsidy/` **200, 26,853 b**; the finder's key PDF `/media/owbpepue/2025_09_01_fee_
  subsidy_page_for_website_special_or_social_need.pdf` **confirmed present as a live link on that
  page**, alongside three siblings (school/work verification, proof of address, revenue-Canada) and
  the Parent Handbook `/media/03oghegp/…rev01.pdf`. The external application host
  **`https://www.missioninc.com/cso/durham/en-ca/` is confirmed in the served markup** (it is a
  link, not visible text — the finder was right). PASS. 3. *"you and your spouse (if applicable)
  must live in Durham Region"* — all eight. PASS. 4. the special/social-need route is real and the
  finder's reading of it is the row's whole value. PASS. 5. **905-666-6239 / 1-800-372-1102**
  confirmed on-page. PASS after the correction below. 6. supporting PDFs dated **2025-09-01**.
  PASS.
- **What moved:**
  - **⚠ HALF THE GATE IS MISSING FROM THE ROW.** The page's four "approved activities" are only the
    first test. Immediately after them the page says: *"**There are also financial criteria that
    must be met.**"* The row presents the activity list as the eligibility. A disabled parent who
    qualifies on "special or social need" still has to pass an unpublished income test, estimated
    only through the Region's calculator.
  - **⚠ CONTACT MISLABEL — read the label.** The row publishes *"CCEYD accessible-format line
    **1-800-387-0642**."* **That number does not appear on the fee-subsidy page at all.** It appears
    on the Region's sibling page `/living-here/child-care-and-early-years/children-with-special-
    concerns-and-needs/`, where its published purpose is different: *"For information on **parent
    groups and behaviour consultation**, please contact **1-800-387-0642 extension 2829** or email
    **behaviouralsupports@durham.ca**."* Carry it with the right label and the extension, or drop
    it — an "accessible-format line" that is really a behaviour-consultation line is the same class
    of defect as the patient-relations number in the brief.
  - **AN ANNUAL REVIEW AND A DUTY TO REPORT, both absent from the row**: *"**Every year we review
    your file to keep your subsidy going.** You must tell us at any time if there have been any
    changes in your family situation"* — specifically if you stop work (**including maternity
    leave**), stop school, if household members change, or if you move. For a family whose approved
    activity is a *parent's disability*, a change in the parent's condition is exactly the kind of
    change this clause reaches.
  - **Response time and two more documents**: *"You will receive email communication from the Fee
    Subsidy team **within one week** of us receiving your application"*, and the document list
    includes a **Custody court order (if you have one)** and proof of address — neither in the row.
  - Confirmed exactly as the finder wrote it: the four gating questions, the three-month rule, the
    secured-space and confirmed-start-date prerequisites, the new-immigrant NOA exemption, the
    subsidy calculator, and **"There is no waitlist for Child Care Fee Subsidy in the Region of
    Durham, however waitlists for licensed child care are growing"** — a distinction that is itself
    worth carrying.
  - Adjacent and worth the orchestrator's attention: the **Special Needs Resourcing** page states
    SNR is *"at no cost to families"*, that referrals are now **online forms submitted by child-care
    professionals** (not by parents), and — the line a family needs — *"If you are a parent looking
    for **in-home** support for a child that **does not attend a licensed child care program**,
    please contact the organization directly."*
- **Catchment, per municipality:** all eight, stated as residence in Durham Region. Delivery is
  through licensed operators, so the practical answer depends on whether there is a licensed space
  in the family's township — which the page itself flags as the binding constraint.
- **Dated facts:** supporting PDFs **"as published 1 September 2025"**; NOA/CCB requirement rolls
  annually.

---

### D177 Ajax Recreation Financial Assistance (34%) + FAIR Pass + the 50% Durham Region stream
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1. Town of Ajax, municipal. PASS. 2. `…/recreation-financial-assistance/` **200,
  151,696 b**, read in full. PASS. 3. Ajax only for the Town streams. PASS. 4. stream 3's disability
  proof list is the hook and it is confirmed. PASS. 5. contact numbers as the finder recorded, plus
  two Region numbers below. PASS. 6. the May 1 NOA cycle rule and a live AAARD statement. PASS.
- **What moved:**
  - **⚠ THE FAIR PASS IS FAR NARROWER THAN THE ROW IMPLIES.** Verbatim: *"Approved residents have
    access to the FAIR Pass **for one week every quarter**."* The row describes free access to
    designated public skate, swim, drop-in basketball, open family gym, pickleball and table tennis
    with no limit. It is **four weeks a year**, not year-round. This is the single most misleading
    field on the row.
  - **THE 50% STREAM'S PROOF LIST IS BROADER THAN THE ROW, AND ONE ITEM CHANGES WHO QUALIFIES.**
    Row: *"ODSP, CPP-D, or T4A disability income."* Source, all four options: *"a recent **Drug
    Benefit Eligibility Card** · **Screenshot of CRA My Account showing all recipients and
    dependents** · **Approval letter from Durham Region Social Services** · CPP Disability Letter or
    T4A showing Disability Income."* A CRA My Account screenshot is a route a family can produce in
    five minutes and it was not in the row. Note also that the stream is *titled* for OW/ODSP but
    **CPP-D qualifies** — the opposite asymmetry to Oshawa's Family R.A.M.P.
  - **TWO REGION-SIDE ROUTES AT THE BOTTOM OF THE PAGE, BOTH MISSING**: *"**Durham Region Recreation
    Program Card** — residents who are participants in the Ontario Works program… Contact your
    caseworker at the Department of Social Services, Region of Durham at **905-428-7400**"* and
    *"**Durham Region Childcare Fee Assistance Program** — for Region residents currently receiving
    child care fee subsidy… If you would like your child(ren) to take part in Town of Ajax summer,
    holiday and March break camps, contact your caseworker at the Department of Children's Services,
    Region of Durham, **905-666-6238**."* The second is the door to **subsidised municipal camps** —
    a respite answer for a caregiver — and it was not carried.
  - **Jumpstart in Ajax has published limits**: *"ages **4-17**"*, *"can only be applied to **one
    activity per child per session**"*, and *"**cannot be applied when registering online**, but can
    be reconciled for eligible programs after online registration by contacting one of our
    centres."*
  - **⭐ THE AAARD MEMBER LIST — 24 named organisations, and it is the best northern-coverage
    artifact I found in this batch.** It includes **Township of Brock, Township of Scugog, Township
    of Uxbridge and Brock Community Health** alongside Abilities Centre, Big Brothers Big Sisters,
    Boys and Girls Club of Durham, Canadian Tire Jumpstart, City of Oshawa, City of Pickering,
    Community Development Council Durham, DDSB, DCDSB, Girls Inc. Durham, **Grandview Children's
    Centre**, Municipality of Clarington, Region of Durham (Social Services and Health), Their
    Opportunity, Town of Ajax, Town of Whitby, Tucker Reid & Associates and YMCA-Oshawa. **All
    eight municipalities are at the same table**, which is a real cross-municipal fact and a
    ready-made lead list.
  - Confirmed as written: *"The highest applicable discount applies. **Discounts cannot be
    combined**"*, the `$` symbol convention, the approve-before-you-register rule, the May 1 NOA
    cycle, and the finder's honest **medium** on the 34% stream's unpublished income threshold —
    which is still unpublished.
- **Catchment, per municipality:** Ajax for the Town streams. The 50% and OW-card streams are the
  Town's application of **Region-wide** programmes, so a Brock or Scugog resident has the same
  Region entitlement but must use their own municipality's counter — and Brock, Scugog and Uxbridge
  are AAARD members, so those counters exist.
- **Dated facts:** **"from 1 May each year the Town requires the previous year's NOA and CCB
  statement"** — a rolling rule, currently on the 2025 documents.

---

### D021 Clarington Library, Museums & Archives — Good Neighbours home delivery
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1. CLMA, a municipal library board. PASS. 2. `https://www.cplma.ca/programs-
  services/good-neighbours/` **200, 82,984 b**. The finder's domain note is **confirmed**: the live
  host is **cplma.ca** and `clarington-library.on.ca/sitemap.xml` 301s to it. PASS. 3. Clarington.
  PASS. 4. *"Anyone with a **legitimate physical reason** for not being able to come to the library
  is eligible"* — physical only; a cognitive or behavioural barrier is not named. PASS with that
  limit stated. 5. **905-623-7322 ext. 2712 · hello@cplma.ca**, confirmed. PASS. 6. live page in a
  maintained section. PASS-thin.
- **What moved:**
  - **⚠ THE PROGRAMME DOES NOT DELIVER. THE FAMILY MUST SUPPLY THE DRIVER.** The finder's row says
    a volunteer the customer nominates does the delivery, which is right — but the source is
    blunter and the row should be too: *"**Home delivery must be arranged by the customer.** Friends,
    neighbours and family members make excellent volunteer drivers!"* and *"**You must have a
    volunteer** (usually a friend or family member) who can pick up materials from one of our
    libraries and deliver them to you."* For an isolated person with no such volunteer this
    programme does not work, and the row as written reads like a delivery service.
  - **A LEAD TIME THE ROW LACKS**: *"Please contact CLMA **at least five (5) days before** your
    preferred pick-up date to allow enough time to gather the materials and arrange delivery."*
  - **THE FACILITY ROUTE IS DIFFERENT AND HAS ITS OWN NAMED CONTACT** — absent from the row:
    *"CLMA will **visit long-term care, retirement, or similar facilities** whose members/clients may
    be eligible… contact **Aiden Brydon, Manager, Community Impact & Insights, at 905-623-7322 ext.
    2708 or abrydon@cplma.ca**."* So: if you live in a facility, CLMA comes to you; if you live at
    home, you find a driver. That is the operative fork and it was not in the row.
  - Smaller completions: a library card is issued as part of sign-up if you don't have one
    (*"Staff will complete the sign-up process as part of your first call and register you with a
    card"*), and most members take **2–5 items** at a time.
- **Catchment, per municipality:** Clarington only (Bowmanville, Courtice, Newcastle, Orono
  branches).
- **Dated facts:** none.

---

### D183 CLMA — Sensory Support Kits (borrowable)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1. CLMA, municipal library board; kits *"Developed by **Autism Canada**"*, a
  national charity — two named bodies. PASS. 2. `…/library-of-things/sensory-support-kits/`
  **200, 83,241 b**. PASS. 3. Clarington; borrowing requires a CLMA card. PASS. 4. autism-specific
  by the source's own words. PASS. 5. as D021. PASS. 6. live page inside a maintained "Library of
  Things" collection. PASS-thin.
- **What moved:**
  - **THE ROW NEVER SAYS WHAT IS IN THE KIT, AND THE CONTENTS ARE THE WHOLE POINT.** Published
    inventory, verbatim: *"Library information sheet; **Autism Canada booklet**; **Noise reducing
    ear covers**; Fidget popper; Fidget spinner; Soft squeeze ball; Pop tube sensory toy; Liquid
    bubbler timer sensory toy; **Tinted safety glasses**; and Glasses case."* A caregiver deciding
    whether a one-week loan is worth the trip needs the list, and noise-reducing ear covers plus
    tinted glasses are the two items that decide it.
  - Confirmed exactly as written: **1-week loans**, holds and renewals permitted if no one is on
    the hold list, the account is billed for loss or damage, and inventory lists are included with
    each kit.
  - Context the row lacks: the kit sits in a **"Library of Things"** collection that also carries
    **Assistive Technology**, a Back2Nature hiking backpack and binocular kits — the Assistive
    Technology entry is a separate candidate.
- **Catchment, per municipality:** Clarington.
- **Dated facts:** none.

---

### D244 MNO ELCC Developmental Resource Consultant Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1. Métis Nation of Ontario — a recognised Indigenous government. PASS.
  2. `…/elcc-developmental-resource-consultant/` **200, 23,342 b**, read in full. PASS.
  3. *"The Program is offered **Ontario wide**"* — confirmed verbatim; covers all eight Durham
  municipalities including the northern three, since it is not site-based. PASS, and this is one of
  the few rows where a Durham-wide claim needs no northern proof. 4. see the age correction below.
  5. **`DRCsupport@metisnation.org`** confirmed; **no phone is published** — phone-ledger item.
  6. page advertises the **2025/26 Early Learning Workshops** schedule. PASS.
- **What moved:**
  - **⚠ THE AGE BAND IS PUBLISHED AND THE ROW HAS NO AGES FIELD AT ALL.** Verbatim: *"provide
    support to **Métis children 0-12 years** through providing advocacy and navigation services."*
    A 13-year-old is outside it. The register row leaves ages blank, which reads as unrestricted.
  - **THE ELIGIBILITY IS ETHNIC AND THE ROW SHOULD SAY SO PLAINLY**: *"for **Métis children, their
    families and educators**."* Not an Indigenous-general programme.
  - **WHAT THE CONSULTANT ACTUALLY DOES was missing, and it changes who calls.** *"In the childcare
    setting, the ELCC DRC capitalizes on the opportunity to support the Métis child through
    **collaboration with the child's early years' educators**. The ELCC DRC **brings together
    parents, guardians and educators**… to discuss the recommendations for resources and supports
    made by either the external community-based partners or internally through the MNO."* It is a
    navigator and convener, not a treating clinician — the row's *"free navigation-and-advocacy
    service"* is right and this is the supporting detail.
  - **THREE SIBLING PROGRAMMES ON THE SAME ESTATE, none in the row**: the **Developmental Services
    and Support Program** (*"intended to support Métis children's needs and enhance access to
    evidence-informed clinical services and early intervention"*) — which is the *clinical* arm the
    DRC programme is not; the **Métis Early Learning Workshops** (2025/26 schedule live); and the
    **Métis Healthy Babies Healthy Children Program**. The first of those is arguably a stronger row
    than this one.
  - The nine challenge areas the finder quoted are confirmed word for word.
- **Catchment, per municipality:** all eight, plus the whole province. Delivery is by a consultant
  team reached by email, so **Brock, Scugog and Uxbridge are reached on the same terms as Oshawa** —
  genuinely region-neutral.
- **Dated facts:** **"the workshop series published is the 2025/26 schedule; confirm the current
  year's before referring."**

---

### D013 Community Development Council Durham — LEAP local intake agent
- **VERDICT:** SHIP-WITH-CORRECTION *(as routing knowledge; the finder's own condition — "needs a
  disability hook confirmed at the agency before a row ships" — is NOT met, and I am not pretending
  it is)*
- **Six tests:**
  1. *Entity* — CDCD is real and independently corroborated three ways: its own live site
     (`cdcd.org`, 200, 194,819 b), the **Town of Ajax**'s page naming it, and the **Region of
     Durham**'s own hubs page naming it with a direct extension. Two of the three are governmental.
     PASS.
  2. *URLs* — the Ajax page `…/senior-financial-assistance-benefits/` **200, 145,825 b**; the
     agency's own `cdcd.org` and `/programs/` **200**. PASS.
  3. *Catchment* — **CORRECTED AND NARROWED. See below.**
  4. *In-population* — **still NOT met.** LEAP is income-based with no disability test, and reading
     the agency's own surface did not produce one. Ships as the utility-relief door, not as a
     disability row — exactly as the finder proposed.
  5. *Contact* — **the row had none. Now filled from two sources:** **905-686-2661**, with
     **ext. 147 / outreachservices@cdcd.org** for ID replacement (Region's hubs page),
     **ext. 200 or 647-925-8929** for the Mental Health Settlement Worker, and **ext. 138** for
     Social Planning (Alison Baxter). PASS.
  6. *Currency* — *"Empowering Individuals, Supporting Families, Strengthening Durham Region for
     **more than 55 years**"*; live 2026 programme pages. PASS.
- **What moved:**
  - **⚠ THE AGENCY'S OWN SITE DOES NOT ADVERTISE LEAP — IT ADVERTISES A DIFFERENT PROGRAMME, WITH A
    NARROWER CATCHMENT. Both sides quoted.** Town of Ajax: *"**Community Development Council Durham
    is the local intake agency that offers this program**"* (of LEAP). CDCD's own home page:
    *"**CDCD Housing is offering the Ontario Energy Support Program (OESP) to low-income families in
    Ajax and Pickering.** This program provides a monthly rebate on your hydro bill through manual
    income verification."* So the row's catchment field — *"the agency is **Durham-wide**, not
    Ajax-only"* — is right about the agency and **wrong about this service**: the energy programme
    CDCD itself publishes is scoped to **Ajax and Pickering**, and it is OESP (a monthly on-bill
    credit), not LEAP (a one-time shut-off grant). The Region's hubs page independently scopes
    CDCD's ID clinics to **Ajax and Pickering** too. **Two independent sources put CDCD's direct
    service in the two lakeshore municipalities.**
  - **⚠⚠ THE ROW'S BREADTH FINDING IS REFUTED, AND ACTING ON IT WOULD HAVE CAUSED DUPLICATE
    AUTHORING.** The finder escalated to the orchestrator: *"**0 hits** for 'LEAP',
    'Low-income Energy Assistance' and 'Ontario Electricity Support' in `data/programs.csv` — the
    energy-affordability layer appears to be **absent from Layer 1 entirely**."* Measured:
    `grep -ic` returns **2 hits for LEAP in `data/programs.csv`** and **2 for "Ontario Electricity
    Support" in `data/local_resources.csv`**. Reading the rows: they occur inside
    **`prog_halton_housing_stability_fund`**, **`prog_simcoe_discretionary_benefits`** and
    **`loc_hamilton_housing_help_centre`**. The accurate finding is narrower and still useful:
    **LEAP and OESP are named inside three other areas' rows but carry no programme row of their
    own, and no Durham intake agent is carried.** The blanket "absent entirely" claim is false and
    should not reach the orchestrator in that form.
  - **A NORTHERN ARM THE ROW DOES NOT MENTION AND THE ORCHESTRATOR SHOULD**: CDCD's own navigation
    carries **"North Durham Social Development Council"** as a programme. Given §DURHAM's northern
    thinness, a CDCD arm named for north Durham is worth its own look.
  - Also on CDCD's surface: a **Welcome Centre Immigrant Services (Ajax)**, a francophone referral
    to **COFRD – Conseil des Organismes Francophones de la Région de Durham** (relevant to any
    French-language axis), **Newcomer Wellness Durham**, **Durham Living Wage Network**, **Durham
    Non-Profit Network**, and a **Point In Time Count**.
  - Confirmed as written: the Ajax page's LEAP description (*"One-time grant toward electricity or
    natural gas bill for those facing service shut-off"*) and the intake-agency sentence, both
    verbatim. The same page also separately lists **OESP** with **help@OntarioElectricitySupport.ca**
    and the **Ontario Energy and Property Tax Credit** (CRA-administered).
- **Catchment, per municipality:** CDCD as an agency is Durham-wide (it is the Region's Social
  Planning Council). **Its direct energy and ID services are published for Ajax and Pickering
  only.** For **Uxbridge, Scugog and Brock** the Region names a different body — **North House**
  (see D264). Do not send a Brock family to CDCD.
- **Dated facts:** none dated. *"CDCD has operated for more than 55 years"* is the currency anchor.

---

### D106 Durham Region Adult Day Programs
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1. Region of Durham, Long-Term Care division. PASS. 2. `…/adult-day-programs/`
  **200, 26,661 b**, read in full. PASS. 3. **three named sites — and two of them are northern.**
  PASS, and this is one of the strongest §DURHAM rows in the batch. 4. eligibility as quoted, **no
  age bar published** — the finder's ⭐ is confirmed. PASS. 5. **the row had only the atHome line;
  three site numbers now added.** PASS. 6. the Hillsdale activity calendar is dated **August 2026**.
  PASS.
- **What moved:**
  - **⚠ THE ROW HAS NO ADDRESSES, NO HOURS AND NO SITE PHONES — AND THE HOURS ARE NOT THE SAME
    ACROSS SITES.** Published:
    - **Hillsdale Estates, 590 Oshawa Boulevard North, Oshawa** — *"Monday to Friday, 9:00 a.m. to
      3:00 p.m."* — **905-579-1777 ext. 6318**
    - **Lakeridge Health Port Perry, 451 Paxton Street, Port Perry (Scugog)** — *"**Tuesday and
      Thursday**, 9:00 a.m. to 3:00 p.m."* — **705-426-7388 ext. 5327**
    - **Lakeview Manor, 133 Main Street, Beaverton (Brock)** — *"**Monday, Wednesday and Friday**,
      9:00 a.m. to 3:00 p.m."* — **705-426-7388 ext. 5327**
    **Five days in Oshawa, three in Beaverton, two in Port Perry.** This is exactly the §DURHAM
    pattern the addendum names with CCD's Wednesday-only Brock meal run — the north is served, but
    not equally, and a row that says "three Adult Day Programs, $23/day" without the days is not
    answerable by a caregiver planning a work week. **Note the 705 area code** for both northern
    sites — a Durham family dialling a 905 assumption will not reach them.
  - **⚠ THE ROW IMPLIES THE REGION'S THREE ARE THE WHOLE PICTURE. THEY ARE NOT, AND THE PRICE GAP IS
    LARGE.** **Community Care Durham runs a parallel adult day programme** — I verified this from
    CCD's own first-party fact sheet (`/wp-content/uploads/2024/04/Fact-Sheets-ADP.pdf`, 200,
    183,055 b, real PDF, pypdf-extracted; the WAF blocks CCD's page routes but serves the uploads
    directory). It operates in **Clarington, Whitby, Pickering and UXBRIDGE**, all *"9 a.m. to 3
    p.m."*, Monday to Friday — and it costs **"$40.75 per day"** against the Region's **$23**.
    Between the two, seven of eight municipalities have an adult day programme; **Ajax is the gap.**
    A Clarington caregiver reading our row alone would learn only about a $23 programme whose
    nearest site is Oshawa.
  - **CCD's programme carries hard limits the Region's does not, and they matter to our
    population**, quoted from that fact sheet: **18 years or older**; *"The client **cannot live in
    a Long Term Care facility** and attend"*; *"The client's needs must be met by a **one-person
    transfer**"*; *"The client needs to be able to **self-feed**"*; medication must arrive *"in a
    dosette box, labelled… with instructions… **If staff do not receive instructions, they will be
    unable to assist**"*; *"a client **must be escorted by a care partner**"* at arrival and
    departure, arriving *"15 minutes prior to closing"*; **two business days' notice to cancel or
    the full day is charged**; and a **late pick-up fee of $22.50 per hour**. ⚠ Its referral line
    still names *"**Home and Community Care Support Services Central East**"* — a body renamed to
    **Ontario Health atHome**; the number (1-800-263-3877) is the same, but the name in the PDF is
    stale.
  - **THE CAREGIVER-RESPITE FRAMING, which is the reason a caregiver would use this at all**, is on
    the Region's page and absent from the row: *"The programs also offer **a break for caregivers
    and family members**, so they can enjoy personal time while professional and experienced staff
    care for their loved one."*
  - **"Assistance with personal care"** is in the published activity list — a meaningful service
    level the row does not state.
  - Confirmed as written: the **$23 daily fee including hot lunch and snacks**, all three
    eligibility criteria verbatim, the Hillsdale dementia specialisation, the Lakeview Manor
    *"wide range of physical and cognitive abilities"* wording, and the ⚠ that the **route is
    Ontario Health atHome (1-800-263-3877), not the Region** — though each site now also publishes a
    direct number for information and tours.
- **Catchment, per municipality:** Oshawa ✅ 5 days · Brock (Beaverton) ✅ 3 days · Scugog (Port
  Perry) ✅ 2 days · Whitby / Pickering / Clarington / **Uxbridge** ✅ via CCD at $40.75 ·
  **Ajax — no adult day programme found in either network.**
- **Dated facts:** **"the Hillsdale Estates activity calendar published was the August 2026
  edition"**; **"the $23 Regional fee and the $40.75 CCD fee are as published on 22 August 2026."**

---
### D016 Adapted Swim + accessible aquatics (Clarington)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1. Municipality of Clarington. PASS. 2. `…/swimming/adapted-swim/` **200, 97,144
  b**. PASS. 3. Clarington; the adapted swim specifically at **Diane Hamre Recreation Complex, 1780
  Rudell Road, Newcastle**. PASS. 4. *"open to people with **physical or developmental disabilities**
  along with a caregiver"* — squarely in-population. PASS. 5. **the row had NO contact; the page
  publishes 905-623-3379** for the facility. PASS after correction. 6. live page in the current
  swimming section. PASS-thin.
- **What moved:**
  - **⚠ A SEASONAL FACT THAT IS FALSE TODAY.** Source: *"We also offer adapted swims at Diane Hamre
    Recreation Complex **from September to June**."* Today is **22 August 2026** — **adapted swims
    are not running**. The row states the fact but not its consequence, and a caregiver reading it
    in July or August would drive to Newcastle for nothing. Phrase it so it survives: **"adapted
    swims run September to June at Diane Hamre; they do not run in July or August."**
  - **THE TIMES ARE NOT ON THE PAGE.** *"**View the swim schedule** to view adapted swim times or
    **call the facility at 905-623-3379**."* The row should send a family to the schedule or the
    phone, not imply published times. Phone-ledger item.
  - **⚠ THE FREE-SUPPORT-PERSON ENTITLEMENT HAS CONDITIONS, PUBLISHED ON THE SIBLING PAGE, AND THE
    ROW CARRIES ONLY THE HEADLINE.** `/parks-and-recreation/accessible-recreation/` sets out the
    External Support Worker rules: support workers must be **at least 16 years of age** for
    registered programs; for **children's programs longer than three hours** they must provide a
    **CPIC vulnerable sector screening**; *"**Participants will not be allowed to enter without
    their support person**"*; and — the prerequisite that will actually turn a family away at the
    door — *"personal support workers must complete the **External Support Worker Release Form** and
    **email it to inclusionservices@clarington.net before the start of the program**."* The support
    worker is also *"fully responsible for the care, support and safety of the participant"* and
    must stay throughout. **`inclusionservices@clarington.net` is a contact the row does not have
    and is the right address for an accommodation question.**
  - Confirmed as written: the caregiver/support-worker free-entry sentence, and the facility
    equipment — *"a large private, accessible change room, washroom and shower. A **transfer lift**
    is also available at this location to help transfer swimmers into the pool safely."*
- **Catchment, per municipality:** Clarington only, and within Clarington the adapted swim is at the
  **Newcastle** facility, not Bowmanville or Courtice.
- **Dated facts:** **"the adapted swim season runs September to June; it was out of season on
  22 August 2026."**

---

### D017 Mobility device charging stations (Clarington)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1. Municipality of Clarington. PASS. 2. `…/accessible-recreation/` **200, 97,229
  b**. PASS. 3. Clarington. PASS. 4. *"to support people using **scooters, wheelchairs and other
  mobility devices** to get around"* — in-population, no gate. PASS. 5. **the row had no contact;
  `inclusionservices@clarington.net` and the Town's general line apply.** 6. live page; a
  *"charging station unveiling video"* is linked. PASS-thin.
- **What moved:**
  - **THE ROW SAYS "15 LOCATIONS" AND THE PAGE PUBLISHES ALL FIFTEEN WITH ADDRESSES.** For a
    powerchair user planning a day out — which is exactly the use the finder identified — the count
    is worthless and the list is the whole value. Verbatim, **7 outdoor**: Port Darlington East
    Beach Park, 54 East Beach Road, Bowmanville · Guildwood Park, 180 Guildwood Drive, Bowmanville ·
    Clarington Fields, 2375 Baseline Road West, Bowmanville · Bond Head Parkette (on the gazebo),
    5 Boulton Street, Newcastle · Orono Park (near the splash pad), 61 Princess Street, Orono ·
    Orono Town Hall, 5315 Main Street, Orono · Harry Gay Neighbourhood Park, 179 Harry Gay Drive,
    Courtice. **8 indoor**: Courtice Community Complex, 2950 Courtice Road · South Courtice Arena,
    1595 Prestonvale Road · Diane Hamre Recreation Complex, 1780 Rudell Road, Newcastle · Bowmanville
    Older Adult Association, 26 Beech Avenue · Clarington Public Library – Bowmanville Branch, 163
    Church Street · Garnet B. Rickard Recreation Complex (west entrance on Pad A), 2440 Durham
    Regional Highway 2, Bowmanville · Newcastle Public Library, 150 King Avenue East · Newcastle
    Memorial Arena, 103 Caroline Street West.
  - **A CAVEAT THE PAGE ITSELF GIVES AND THE ROW SHOULD CARRY**: *"From time to time, services and
    facilities may be unavailable due to preventative maintenance or equipment failure."* Not a
    reason to withhold the row, but a reason not to write "free, no application, always available".
  - Also on the page and not in the row: the full **External Support Worker** policy (see D016) and
    a facility-accessibility audit commitment.
- **Catchment, per municipality:** Clarington only — Bowmanville, Courtice, Newcastle and Orono.
- **Dated facts:** none.

---

### D026 StopGap Ramp Pilot Project (City of Oshawa)
- **VERDICT:** SHIP-WITH-CORRECTION *(routing knowledge — BUSINESS-facing, exactly as the finder
  flagged; do not present it to a family as something they can apply for)*
- **Six tests:** 1. City of Oshawa (Council-approved) with **StopGap Foundation, *"a registered
  Canadian charity"***. PASS. 2. `…/accessibility/stopgap-ramp-pilot-project/` **200, 26,274 b**.
  PASS. 3. Oshawa businesses. PASS. 4. beneficiaries are *"customers using mobility devices,
  strollers and those with limited ability to manage a step"* — the benefit reaches our population;
  the applicant is a business. 5. **clerks@oshawa.ca / 905-436-3311 ext. 2288** (City Accessibility
  Advisor), confirmed verbatim. PASS. 6. *"Businesses **can now apply**"* — present tense, live.
  PASS.
- **What moved:**
  - **⚠ THE BUSINESS-SIDE COST AND LIABILITY BURDEN IS THE REASON MOST BUSINESSES WON'T DO IT, AND
    THE ROW OMITS ALL OF IT.** Verbatim: *"Business owners will be required to **indemnify the
    City** and provide the City with a **Certificate of Insurance in the amount of $2 million
    dollars annually**, naming the City of Oshawa as an additional insured"*; *"The business owner
    is **responsible for maintenance, repair and replacement costs**"*; and the business *"must
    enter into an agreement with StopGap stating that they **take on the responsibility and any
    risk** associated with using the ramp."* A caregiver who asks their local shop to get a ramp
    should know they are asking for a $2M insurance filing.
  - **A SIDEWALK ENCROACHMENT RULE**: ramps may sit on the sidewalk *"during business hours provided
    there is **no more than a 1.2 m encroachment** into the public right of way on an 'as needed
    basis'. In some cases, the business may require entering into a **licence agreement with the
    City**."*
  - The route the finder gave is confirmed and now complete: photograph the **entire storefront**
    plus **two photos of the step/curb height**, upload via StopGap's **Ramps on Request Form**, and
    *"In the Any Other Details section – please add that you wish to participate in the Oshawa
    StopGap Ramp Pilot Project"*, then contact the City's Accessibility Advisor to file the sidewalk
    licence and the annual $2M certificate.
  - Confirmed as written: **up to ten businesses**, **single stepped entrances between 2" and 9"
    high**, StopGap as a registered charity.
- **Catchment, per municipality:** Oshawa only.
- **Dated facts:** *"Businesses can now apply"* — **"the pilot was open to applications on
  22 August 2026, capped at ten businesses; check whether the cap has been reached."**

---

### D004 Whitby Accessibility Improvement Grant (policy A-020)
- **VERDICT:** SHIP-THIN *(routing knowledge, not a family row — the finder's own call, and it is
  the right one)*
- **Six tests:** 1. Town of Whitby, Council policy A-020. PASS. 2. `…/policies/accessibility/a-020-
  accessibility-improvement-grant-policy/` **200, 67,889 b**. PASS. 3. Whitby. PASS. 4. **applicants
  are organisations, not families** — *"Whitby non-profit groups, not-for-profit organizations, and
  small businesses."* Fails as a family row by design. 5. Town general line 905-430-4300 /
  service@whitby.ca. 6. live page in the Town's current policy library and listed under **"Available
  Town Grants"**. PASS-thin.
- **What moved:**
  - **NOTHING ON THE SUBSTANCE — the finder's quote is verbatim and its scoping judgement is right.**
    I am saying so explicitly.
  - What did NOT move and should be recorded as an open gap: **the page carries no dollar maximum,
    no deadline and no intake date.** The policy PDF (183 KB) and the procedure page
    `…/a-020-001-accessibility-improvement-grant-procedure/` are both still unread — the finder
    flagged the procedure as unloaded and it remains so. Anyone who needs the grant amount must
    open the PDF or phone. Phone-ledger item.
  - The one thing worth adding: the page sits in a **"Available Town Grants"** index, which is a
    small lead list for other Whitby grants.
- **Catchment, per municipality:** Whitby only.
- **Dated facts:** none published — which is itself the gap.

---

### D179 Ajax — PECS communication boards in playgrounds
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Town of Ajax, municipal. PASS.
  2. *URLs* — **the register row carried NO URL AT ALL.** Located by enumerating `ajax.ca/
     sitemap.xml` → `page-sitemap.xml` (151 URLs) and reading **`https://ajax.ca/accessibility/`**
     — **200, 175,766 b**. PASS, gap filled.
  3. *Catchment* — Ajax; **three specific playgrounds**, below.
  4. *In-population* — *"**alternative/augmentative communication supports for limited or
     non-speaking persons**"* — explicit and in-population. PASS.
  5. *Contact* — none published for this feature specifically; the Town's accessibility page and
     general line apply.
  6. *Currency* — a **March 2026** PDF asset (below). PASS.
- **What moved:**
  - **THE THREE LOCATIONS, which the register row lost entirely**: *"**Ward 1 – McLean Community
    Centre · Ward 2 – Audley Recreation Centre · Ward 3 – Rotary Park**."*
  - **⭐ A DOWNLOADABLE MOBILE COPY OF THE BOARD — and it is worth more than the three signs.**
    *"Access a mobile copy of the communication board"* links to
    **`https://ajax.ca/wp-content/uploads/2026/03/Lets-Communicate-Picture-Communication-Symbols-Signage-with-QR-code.pdf`**
    — dated **March 2026**, with a QR code. The signs help a non-speaking child in three Ajax parks;
    **the PDF helps them anywhere, including in Brock**. The row described fixed hardware and missed
    the portable version entirely. This is also the row's currency evidence.
  - **A SIBLING IN-SCOPE PROGRAMME ON THE SAME PAGE, NOT IN THIS BATCH — flagging it.** *"**Snow
    Removal Assistance Program** — Residents **65 years of age or older**, with no able-bodied
    persons under the age of 65 residing at this address. **Or; Unable to do the work due to a
    physical disability, as indicated by a doctor's note**"*; *"Applicants will be added to the
    program within **seven days** of your application being processed"*; contact **Operations &
    Environmental Services at 905-683-2951, Monday to Friday, 7:30 a.m.–4 p.m.** That is Ajax's
    counterpart to D008 (Pickering) and D035's Whitby comparison, and it belongs in the same family
    of rows.
  - Also on the page: **Accessible Pedestrian Signals** with the published sound convention
    (*"A cuckoo sound tells you when the walk symbol is on… going north or south. A Canadian melody
    sound tells you when you have right-of-way going east or west"*) — concrete and usable for a
    person with vision loss.
- **Catchment, per municipality:** Ajax only for the physical boards. **The PDF is
  location-independent** — say that, because it is the part that reaches the northern three.
- **Dated facts:** **"the mobile communication-board PDF was published March 2026."**

---

### D247 Vulnerable Person Registry — Durham Regional Police Service
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Durham Regional Police Service, a police service board. Governmental. PASS.
  2. *URLs* — **⚠ THE ROW'S URL IS DEAD AND THE CANONICAL ONE IS THREE SEGMENTS DEEPER.**
     `https://www.drps.ca/vulnerable-person-registry/` returns **404 (an 8,393-byte 404 — a body is
     not a status)**. Re-derived from `drps.ca/sitemap.xml`: the live page is
     **`https://www.drps.ca/online-services/online-reporting-and-registries/vulnerable-person-
     registry/`** — **200, 10,411 b**. PASS after repointing.
  3. *Catchment* — DRPS polices all eight Durham municipalities, so this genuinely is region-wide
     including Brock, Scugog and Uxbridge. One of the few safe region-wide claims here. PASS.
  4. *In-population* — a registry for vulnerable persons at risk of going missing; wandering risk
     is squarely our population. PASS.
  5. *Contact* — **none is published on the page.** The entire route is a *"Click here to register a
     vulnerable person"* form. Phone-ledger item.
  6. *Currency* — the page is live inside a maintained "Online Reporting and Registries" section
     alongside a **CAMSafe Camera Registry** and a **Security Camera Registry** launched recently.
     PASS-thin.
- **What moved:**
  - **⚠ THE ROW'S ⭐ HEADLINE CLAIM IS NOT SUPPORTED BY THE SOURCE. Both sides quoted.** The row
    states the *"load-bearing"* value is that *"DRPS positions its own registry as a **free**
    complement to the paid MedicAlert product… **That is the exact cost distinction the task said is
    'the whole value of the row'** — a Durham family does not need to buy MedicAlert to be in the
    police registry, and **the police page says so itself**."* The page's actual sentence, verbatim
    with both of its typos intact: *"This registry will ensure a photo and descriptive information
    is on file, allowing police **too** immediately coordinate search efforts and commence searching
    should the person go missing. This service will **compliment** any registration done with the
    Alzheimer's Society or the Medic Alert Program."* **The word "free" does not appear anywhere on
    the page, and no cost is stated in either direction.** The complement-not-substitute point is
    genuinely there; the *cost* distinction the row is built on is an inference. It is very likely
    free — but write it as *"the page states the registry complements rather than replaces
    MedicAlert; it does not state a fee"* and put the cost question in the phone ledger.
  - **⚠⚠ DRPS RUNS A SECOND, SEPARATE REGISTRY THAT IS MORE DIRECTLY OURS, AND IT IS ABSENT FROM THE
    POOL.** `https://www.drps.ca/online-services/online-reporting-and-registries/autism-registry/`
    — **200, 10,355 b** — *"**Autism Registry** … This registry provides a platform for **guardians
    to share information with police about communicating with, attending a residence of, or dealing
    with an emergency involving an individual with Autism**."* That is not a missing-person tool; it
    is a *how to interact with my child* tool, and for a family whose fear is a police encounter
    rather than a wandering event it is the more important of the two. **New candidate — flagging to
    the orchestrator.**
  - The finder's instruction to quote the two typos is good practice and I have preserved them.
  - Other in-scope DRPS surfaces found on the same navigation, none in the pool: **Senior Support
    (OASIS) Unit**, **Mental Health Support**, **Durham Connect**, **Missing Persons**, **Victim
    Services**, **Special Victims Unit Support & Information**, **Community Resources**.
- **Catchment, per municipality:** all eight. DRPS is the police service for the whole Region
  including Brock, Scugog and Uxbridge — a genuine region-wide row with northern coverage by
  construction.
- **Dated facts:** none.

---

### D104 Accessible (modified) community housing — Region of Durham
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1. Region of Durham, Housing Services / DASH. Governmental. PASS. 2.
  `…/accessibility/accessible-modified-housing/` **200, 24,811 b**, read in full. PASS. 3. Durham
  Region social housing — all eight, via a single regional waitlist. PASS. 4. *"designed to be
  accessible for individuals who **use a wheelchair or have other mobility-related needs**"* —
  **mobility-scoped**, see the correction. 5. DASH is the route; the DASH login and application
  pages are linked from the same page. 6. live page in the Region's current accessibility section.
  PASS-thin.
- **What moved:**
  - **THE REGISTER ROW WAS ALMOST EMPTY — one URL and one clause — AND THE PAGE CARRIES THE WHOLE
    MECHANISM. This is the largest completion-from-near-zero in the batch.** Everything below is
    first-party and new to the row:
    - **What "modified" means**: *"wider doorways, roll-in showers, grab bars, and lowered
      countertops to support independent living."*
    - **⚠ THE NON-QUALIFICATION SENTENCE, and it will surprise most families**: *"**Please note that
      using a mobility aid such as a walker, scooter, or wheelchair does not automatically qualify a
      household for a modified unit.** To be considered for a modified unit, a medical professional
      must confirm that a household member requires specific accessibility features."* A caregiver
      who assumes the wheelchair is the qualification will be turned down.
    - **TWO applications, not one**: *"To apply, complete the **DASH Waitlist Application** **and**
      the **Medical Request for Modified Unit Application**"* — the second *"completed by a
      **regulated health practitioner**"*, confirming the disability and *"outlining the specific
      modifications required."*
    - **A RENT INTERACTION the row must carry**: *"If you are **also** eligible for rent-geared-to-
      income (RGI) assistance, **you will begin paying RGI rent once you move into a modified
      unit**."* Modified and RGI are separate determinations.
    - **THREE SEPARATE STOCKS WITH THREE SEPARATE WAIT LISTS** — the operative fact, and the one a
      family loses years to: DASH manages the waitlist for Region-funded social housing; **affordable
      housing** providers *"**keep their own wait lists** and may also offer modified units"* (rents
      *"about **80 per cent of average market rents**"*); and non-Region-funded **community/federal
      housing providers** *"**keep their own wait lists** and may offer market rent units, subsidized
      units or units that have been modified for accessibility."* The page's instruction for both:
      **contact the provider directly.** Being on DASH does not put you on the other two.
  - **A SCOPE LIMIT worth stating**: the page frames modified units around **wheelchair use and
    mobility needs**. It says nothing about sensory or cognitive modifications, so do not write this
    row as "accessible housing for people with disabilities" in general.
- **Catchment, per municipality:** all eight through DASH. The page names no per-municipality stock,
  so it cannot tell a Brock or Uxbridge family whether a modified unit exists near them — an
  honest gap to record rather than paper over.
- **Dated facts:** none.

---

### D155 DCDSB "Pathways to Student Success" — Community Resources
- **VERDICT:** SHIP-THIN *(a SOURCE and lead index, not a service row — the finder's framing, and I
  agree)*
- **Six tests:** 1. Durham Catholic District School Board — a public school board. PASS. 2. both
  pages **200** (110,942 b and 108,723 b), read in full. PASS. 3. DCDSB's Durham-wide catchment.
  4. it is a transition-to-adult resource list for students and families; the bodies it names are
  in-population, the page itself is not a service. 5. no contact of its own — and the Board says so:
  *"specific information and questions should be directed to the organization itself."* 6. live.
  PASS-thin.
- **What moved:**
  - **THE REGISTER ROW HAS NO LIST. THE LIST IS THE ENTIRE ARTIFACT.** Recovered in full:
    **Autism** — Kerry's Place · Autism Home Base · Ontario Autism Program. **Community Living** —
    Ajax/Pickering/Whitby · **Durham North** · Oshawa/Clarington. **Day Programs** — Enhanced Day
    Care Program · Nova's Ark · Tania's Place · **WindReach Farms** · Sunrise Youth Group ·
    **Precious Minds** · Participation House. **Networking** — Connectability. **Recreation** —
    Abilities Centre · Greater Durham Special Olympics. **Respite** — Brodie Community and Respite
    Services · Recreational Respite · Respite Services Durham · Durham Association for Family
    Resources and Support. **Other** — Canopy Services · Durham Family Court Clinic · Resources for
    Exceptional Children and Youth · Tropicana Community Services.
    Health-care page: Anishnawbe Health Toronto · Canadian Hearing Services · CNIB SmartLife ·
    Deaf Blind Community Services · Dnaagdawenmag Binnoojiiyag Child & Family Services · Durham
    Community Health Centre · Durham Mental Health Services · **Durham Region Adults with
    Developmental Disabilities Services** · Durham Region Health Department · Frontenac Youth
    Services · Lake Ridge Community Support Services · **Local Health Integration Networks (LHIN)** ·
    National Collaborating Centre for Indigenous Health · TAIBU Community Health Centre · Vision
    Loss Rehabilitation Ontario · **York Support Services Network**.
  - **⚠ THE SOURCE CARRIES A STALE ENTRY AND WE MUST NOT INHERIT IT.** *"**Local Health Integration
    Networks (LHIN)**"* — LHINs no longer exist; their home-and-community-care function is now
    **Ontario Health atHome**. Any row built from this list must not reproduce it.
  - **TWO STRUCTURAL CONFIRMATIONS THIS LIST GIVES US FOR FREE.** First, it lists **three separate
    Community Living bodies** — Ajax/Pickering/Whitby, **Durham North**, and Oshawa/Clarington —
    which independently confirms the catchment correction I made on **D203**: CLAPW is not the
    Durham-wide developmental-disability agency, and **north Durham has its own.** Second, it lists
    **York Support Services Network** among Durham health-care resources, which is a school board's
    own confirmation of the §DURHAM rule that north-west Durham runs on York infrastructure.
  - **Precious Minds appears here too** — a third independent witness (with the Region's parasport
    release and the §DURHAM addendum) that it is the north-Durham day-programme provider.
- **Catchment, per municipality:** DCDSB serves all eight; the list is not municipality-scoped and
  several named bodies are Toronto- or York-based.
- **Dated facts:** none — and that is a weakness: an undated curated list with a defunct entity on
  it should be treated as a lead source, never as a currency witness.

---
### D222 Iain's Art Centre (Community Care Durham, Clarington)
- **VERDICT:** REJECT *(as a candidate row — not as a fact; the underlying service is real and
  should ship under D106's family instead. The finder said "explicitly **not** proposed as a
  candidate row" and that judgement is correct.)*
- **Six tests:**
  1. *Entity* — the art centre is a **named room inside** CCD's Clarington Adult Day Program, not an
     organisation. The parent body (Community Care Durham) passes test 1 easily; the room does not
     have separate existence to verify.
  2. *URLs* — **the single cited URL is unreachable by every tool available to me today.**
     `communitycaredurham.on.ca/honouring-a-life-through-creativity-iains-art-centre-opens/` returns
     a **403 with a 2,116-byte branded body** to a complete browser header set, and the same 403 to
     `WebFetch`. This is the Cloudflare-class WAF the wave brief says *"yields to neither"*. The
     WP REST endpoint and `sitemap_index.xml` are 403 too. **FAIL.**
  3. *Catchment* — Clarington, by the parent programme.
  4. *In-population* — an art space inside an adult day programme; in-population but not a
     separately accessible service.
  5. *Contact* — none of its own.
  6. *Currency* — **the finder's 29 May 2026 date cannot be re-verified.** I went to registries as
     the brief directs rather than probing the domain again: **Wayback CDX returns an empty result
     set for this URL and for any `communitycaredurham.on.ca` URL matching `iain`** — the post has
     never been archived. One WebSearch for `"Iain's Art Centre" Community Care Durham Clarington
     Adult Day Program` returned ten results and **not one of them mentions Iain's Art Centre.**
     **Single witness, unreachable, unarchived, uncorroborated.**
- **What moved:**
  - **THE ROW SHOULD NOT SHIP, BUT THE TRIP WAS NOT WASTED — the service it sits inside is real,
    reachable and materially different from what our Durham rows say.** Method: the WAF filters
    CCD's page routes but **serves the uploads directory**, so I fetched
    `https://www.communitycaredurham.on.ca/wp-content/uploads/2024/04/Fact-Sheets-ADP.pdf` —
    **200, 183,055 b, real PDF, 2 pages, pypdf-extracted** — a first-party CCD artifact. It
    establishes CCD's **Adult Day Program in Clarington, Whitby, Pickering and Uxbridge at $40.75
    per day**, with the full eligibility, limitation, medication, escort and cancellation rules.
    **All of that has been folded into D106**, where it belongs.
  - **⚠ AND A CORROBORATION COLLAPSE WORTH RECORDING.** The WebSearch surfaced what look like four
    independent indexes carrying CCD Clarington: `centraleasthealthline.ca/displayservice.aspx?id=
    **50420**`, `aeswellnessportal.ca/Services/Display/**50420**/Clarington`,
    `caregiverexchange.ca/Services/List/10347/…`, and a second healthline record `id=173707`.
    **`aeswellnessportal.ca` and `centraleasthealthline.ca` serve the identical record id 50420** —
    they are skins over one backend, and `caregiverexchange.ca` uses the same 5-digit id shape and
    the same `Services/List/<node>` route. **Four hostnames, one witness.** The only genuinely
    independent corroboration is CCD's own uploads PDF.
- **If REJECT — the evidence, not the impression:** not that the art centre is fictional. The
  evidence is that **(a)** its only source is one blog post behind a WAF that defeats curl with full
  browser headers, WebFetch, and the WP REST API; **(b)** it has never been captured by the Internet
  Archive, so there is no registry route to it; **(c)** a targeted search returns zero mentions
  anywhere else on the web; and **(d)** even if all of it is true, it is **a room, not a service** —
  a family cannot be "sent to" Iain's Art Centre; they are referred to the Clarington Adult Day
  Program through Ontario Health atHome and may then use the art space. **Shipping it as a row
  would give a caregiver a destination that does not accept referrals.**
- **Catchment, per municipality:** Clarington (Bowmanville, 2440 Hwy 2 Unit #1) via the parent
  programme.
- **Dated facts:** the claimed 29 May 2026 opening is **unverified and should not be published**.

---

### D122 CCD Transportation — the 30-minute vs 15-minute pick-up window contradiction
- **VERDICT:** EDIT — fold into the Community Care Durham transportation row; **do not ship as a
  candidate.** ⚠ **This register row is a pipeline defect and the orchestrator should know.**
- **Six tests:**
  1. *Entity* — Community Care Durham. Real; the parent finding block in `05_news.md` is one of the
     strongest in the Durham corpus.
  2. *URLs* — CCD's page routes are behind the same Cloudflare-class WAF (403 to full browser
     headers and to WebFetch); I could not re-open the live transportation page. The finder read it
     in a real browser and pulled the PDF hrefs from the DOM, which is a legitimate method and is
     named as such. I re-derived the uploads-directory trick independently and it works (see D222),
     but **neither `/wp-content/uploads/2026/08/Transportation-Fact-Sheet-Aug1-2026.pdf` nor
     `/wp-content/uploads/2024/04/Fact-Sheets-Transportation.pdf` resolves (both 404, 167 bytes)** —
     the finder pulled the real hrefs from the DOM and did not record them, so I cannot reproduce
     the fetch. **Record the exact PDF URLs in the row; without them this evidence is not
     re-checkable.**
  3–6. Not separately assessable: this is not a candidate entity.
- **What moved:**
  - **⚠ THE REGISTER ROW IS CORRUPT AND MUST NOT BE INGESTED AS WRITTEN.** `D122`'s `name` is the
    finder's *sub-heading* — "Internal contradiction inside CCD's own two sources (both sides
    quoted)" — while its `already_carried` and `rationale` fields are a **mash-up of at least five
    unrelated findings from `05_news.md`**: Abilities Centre at 1 Jim Flaherty Street, Iain's Art
    Centre, a seasonal café at 7309 Centre Road Uxbridge, the DRT Pickering City Centre closure, and
    a Bill 98 reference. The extractor concatenated adjacent blocks. This is the instrument error
    the verifier brief warns about, caught in the field. **The row has no single referent.**
  - **THE ACTUAL FINDING under that heading is worth keeping and is an amendment, not a row.** Both
    sides, quoted from the finder file: live page — *"for the return trip, please allow a
    **30-minute window** for pick up"*; `Transportation-Fact-Sheet-Aug1-2026.pdf` — *"A **15-minute
    window** should be allowed for pick-up."* The finder's handling is right: **flag, do not
    resolve**; the fact sheet is newer (1 August 2026) but the web page is what a family reads. Fold
    both into the CCD transportation row as a caveat.
  - **⚠ A SECOND, MORE CONSEQUENTIAL FINDING GOT SWEPT INTO THIS ROW'S FIELDS AND WOULD BE LOST WITH
    IT.** From the same finder file: *"**Guest Services at Pickering City Centre permanently closed
    on January 1, 2026**"* (DRT release posted 19 December 2025), *"there are **no plans to
    reopen**"*, redirecting customers to *"the Durham Region Transit (DRT) Customer Service Desk at
    **110 Westney Road South in Ajax**"*. Cross-referenced against a 7 April 2022 TEC release
    listing the in-person points of sale for the **ODSP/OW fare product** as *"the Oshawa Centre,
    Pickering Town Centre, Scugog Municipal Office, Durham Region Headquarters and DRT Customer
    Service"* — **five counters, now four.** That is a permanent Layer 1 correction with a date and
    a cause, and it must be routed to the DRT fare row, not left inside a corrupt register entry.
  - **A cross-programme interaction from the same block that no family would assemble alone, and I
    want it preserved**: CCD transportation requires *"a pathway from their door to the vehicle
    that is safe… and **free from ice and snow during the winter months**… **the drive will be
    cancelled**"* — and Phase A measured that **Brock, Scugog and Uxbridge have no municipal
    snow-clearing assistance programme at all.** In the three townships where CCD's northern vans
    run, a disabled resident who cannot clear their own path can lose the ride at the door with no
    municipal remedy. My own batch corroborates the other half of that map: **Pickering (D008) and
    Ajax (D179) both run disability snow-clearing programmes, and Whitby's requires being
    "physically unable" per a doctor** — so the programme exists in the south and not in the north.
- **Catchment, per municipality:** CCD transportation runs region-wide including the northern
  three; the winter-pathway clause bites hardest exactly there.
- **Dated facts:** **"the CCD transportation fact sheet in force was dated 1 August 2026 and its fee
  schedule effective 1 April 2026"**; **"the DRT Guest Services counter at Pickering City Centre
  closed permanently on 1 January 2026, with no plans to reopen."**

---

### D277 Grandview Anesthesia Procedure (GAP) Clinic
- **VERDICT:** SHIP-WITH-CORRECTION ⚠ **the register row's `name` field is a pipeline defect — it
  reads "And it corrects my own eSCRIBE absence", which is a sub-heading from a different finding.
  The candidate is the GAP Clinic.**
- **Six tests:**
  1. *Entity* — **Grandview Kids** (*"Durham Region's only CTC"*, a provincially designated
     Children's Treatment Centre) with **Lakeridge Health** (a public hospital corporation), funded
     by *"$1 million in community donations through the **Lakeridge Health Foundation**."* Three
     named bodies, all verifiable. PASS.
  2. *URLs* — `https://grandviewkids.ca/gapclinic-announcement/` — **200, 447,282 b**, full release
     read today; post stamped *"Posted **May 6, 2026**."* PASS.
  3. *Catchment* — *"Children and youth with developmental needs in the **Durham Region**"*, and
     Grandview is the Region's only CTC, so this is a genuine all-eight claim. **The service itself
     is at one Ajax address**, so the northern travel burden is real and should be stated. PASS.
  4. *In-population* — a **named condition gate**: *"the GAP Clinic supports children and youth
     receiving **botulinum toxin (Botox) injections to treat spasticity or dystonia caused by
     conditions such as cerebral palsy**."* Squarely our population, and narrower than "sedation for
     any procedure". PASS.
  5. *Contact* — **none published in the release**; the route is via Grandview Kids' Medical
     Services. Phone-ledger item, and the finder said so honestly.
  6. *Currency* — a dated first-party launch release six weeks before this pass. Strong. PASS.
- **What moved:**
  - **⚠ TWO OF THE ROW'S QUOTES ARE NOT IN THE SOURCE IT CITES — they come from the older post, and
    the attribution is wrong. Both sides quoted.** The row attributes to *"Dr. Carolyn Hunt,
    **Developmental Paediatrician and Medical Director**"* the statement that injections currently
    happen *"three times a year at their Oshawa hospital site"* and that *"the new partnership will
    increase access to medical care at Grandview Kids **by 4x**."* **Neither "4x" nor "three times a
    year" nor "monthly" appears anywhere in the 6 May 2026 launch release** — I grepped the full
    447 KB body and the count is zero. Her title in the launch release is different too:
    ***"Dr. Carolyn Hunt, Medical Director and Executive Lead, Medical Services at Grandview Kids."***
    The 4x figure is from the **11 April 2025** announcement, which the finder also read; the row
    blends two documents into one citation. Keep the 4x figure if it is wanted, but **cite the 2025
    post for it and use the 2026 title** — and drop the "monthly appointments for qualifying
    children" claim unless it can be sourced.
  - **THE LAUNCH RELEASE SUPPLIES SOMETHING BETTER THAN 4x, AND THE ROW DOESN'T HAVE IT** — a plain
    statement of what changes: *"**Before the GAP Clinic was introduced, Grandview Kids clients
    requiring anesthesia for Botox injections were referred to Lakeridge Health Oshawa and treated
    in an operating room.** The GAP Clinic enables care to be delivered **in one place, from
    consultation to delivery**. This centralization **eliminates the need for hospital visits** and
    minimizes stress, anxiety and travel for families."* That is the sentence a caregiver needs.
  - **The address is confirmed and it matters for a second reason**: *"Located within the **Medical
    Services area** at Grandview Kids' Ajax-based headquarters, **The Jerry Coughlan Building**"* —
    **1461 Harwood Avenue North, Ajax**. Independently, **D093 (Durham Warm Water Aquatic Program)
    publishes its class location as "Grandview Kids Facility… 1461 Harwood Ave. N. Ajax"** — the same
    building, from an unrelated organisation. Useful cross-corroboration of the address.
  - Also confirmed verbatim and worth keeping: the parent testimony (*"up to **16 Botox injections**
    in his legs **without sedation** every four to six months since he was four years old"*), the
    *"first-of-its-kind in Canada"* framing, the $1M donor-funded equipment including the anesthesia
    gas machine, and CEO Tom McHugh noting the building reached this capability *"less than 18
    months after The Jerry Coughlan Building opened its doors."*
  - The row's honest **LOW** on the referral route and the qualifying criteria stands: **neither is
    published**, and a family cannot self-refer from this release.
- **Catchment, per municipality:** all eight by Grandview's CTC designation; **delivery is at one
  Ajax address**. For a Brock or Beaverton family that is ~90 minutes each way — but the release's
  own point is that the alternative was an operating room at Lakeridge Health Oshawa, so the trip is
  not new, only shorter for the south and unchanged for the north.
- **Dated facts:** **"the GAP Clinic opened at Grandview Kids' Ajax headquarters on 6 May 2026"** —
  never "will open", and do not date it from the April 2025 announcement, which was edited in place
  afterwards to carry an "is now OPEN!" banner.

---

### D015 Access 2 card acceptance + free support-person admission (Clarington)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1. Municipality of Clarington + **Easter Seals Canada** (Access 2 administrator).
  PASS. 2. `…/news/posts/clarington-is-now-accepting-access-2-cards/` **200, 73,541 b**, dated
  **Dec 02, 2024**. PASS. 3. Clarington; *"can be used at **all Municipal recreational facilities
  and community buildings**."* PASS. 4. *"for people with **permanent disabilities** who require the
  assistance of a support person"* — in-population. PASS. 5. Town channels;
  **inclusionservices@clarington.net** for the support-worker process. PASS. 6. see below.
- **What moved:**
  - **⚠ THE ROW'S "FREE SUPPORT PERSON, NO CARD NEEDED" HEADLINE IS TRUE BUT NOT UNCONDITIONAL, AND
    THE CONDITIONS ARE ON A DIFFERENT PAGE.** The news post's sentence is confirmed verbatim:
    *"People with disabilities who do not have an Access 2 card can still bring a support person
    with them, free of charge, however, those who have it **will not have to disclose any additional
    information** when accessing the facilities."* But the live `/parks-and-recreation/accessible-
    recreation/` page attaches real prerequisites to bringing a support worker into a **program**
    (as opposed to a drop-in admission): the worker must be **16+** for registered programs; a
    **CPIC vulnerable sector screening** is required for children's programs over three hours; an
    **External Support Worker Release Form must be emailed to inclusionservices@clarington.net
    before the program starts**; and *"**Participants will not be allowed to enter without their
    support person**."* Free admission, yes — paperwork, also yes. The row promises the first and is
    silent on the second.
  - **THE FINDER'S CURRENCY CALL IS CONFIRMED AND SHOULD BE KEPT AS A CAVEAT.** I grepped the live
    `/accessible-recreation/` page: **the string "Access 2" does not appear on it.** The card-
    acceptance policy still rests on a **December 2024 news post** alone, twenty months old. The
    *substance* is independently corroborated on live pages (*"can bring their own personal support
    worker **at no cost**"*, and the adapted-swim page's *"Caregivers and support workers… will be
    permitted entry **at no charge**"*), so the entitlement is safe; **the card-specific mechanism is
    not restated anywhere current.** The finder's "worth a phone confirm before it is stated as
    current policy" is exactly right — phone-ledger item.
  - Confirmed as written: **$30 for the 5-year option**, Easter Seals Canada as administrator, the
    all-facilities scope, and the show-your-card mechanic.
  - Small addition: the post's framing is tied to **International Day of Persons with Disabilities
    (December 3)** — which is why it is a December news item and not a policy page, and is part of
    why it was never migrated into the standing content.
- **Catchment, per municipality:** Clarington only. The **Access 2 card itself is national** and is
  already carried as `prog_access2`; only Clarington's acceptance is local. Note that Oshawa's
  R.A.M.P. (D184) **also** accepts the Access 2 card as a disability proof — so the card has two
  distinct Durham uses and the rows should cross-reference.
- **Dated facts:** **"Clarington announced acceptance of Access 2 cards on 2 December 2024; the
  policy has not been restated on the Municipality's current accessible-recreation page as at
  22 August 2026, though the underlying free-support-person entitlement is confirmed there."**

---
### D259 Lions Foundation of Canada Dog Guides
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Lions Foundation of Canada Dog Guides; own domain live plus a Central East
     Healthline record. PASS.
  2. *URLs* — **the finder's 404 is confirmed and the replacement is re-derived, as the brief
     requires.** `https://www.dogguides.com/programs/` → **404**; so do `/our-programs/` and
     `/programs`. From `dogguides.com/sitemap_index.xml` → `page-sitemap.xml`, the live parent is
     **`https://www.dogguides.com/get-a-dog-guide/`** — **200, 44,432 b**, listing all seven
     programmes with per-programme application pages. Apex **200, 41,653 b**. Sitemap `lastmod`
     **2026-08-21 — yesterday.** The finder's rule ("a 404 after a relaunch means moved, never
     ended") is vindicated. PASS after repointing.
  3. *Catchment* — *"**All of Canada**"* (healthline) / *"Canadians"* (own site). All eight Durham
     municipalities on identical terms; training is residential in **Oakville**. PASS.
  4. *In-population* — see the age corrections; several programmes sit inside 0–65. PASS.
  5. *Contact* — **the row had only a street address. The healthline record publishes a phone:
     905-842-1585.** With 152 Wilson St, Oakville ON L6K 0G6. PASS after correction.
  6. *Currency* — healthline record *"last completely updated **July 28, 2026**"* and a page-sitemap
     `lastmod` of **2026-08-21**. Two independent, recent. PASS.
- **What moved:**
  - **⚠⚠ THE ROW PUBLISHES A WRONG AGE GATE THAT WOULD SEND A FAMILY TO APPLY FOR SOMETHING THEIR
    CHILD CANNOT GET. Both sides quoted.** Row: *"published age gates — **Autism Assistance 3–12
    only, Seizure Response 10+**."* First-party, `get-a-dog-guide`: *"**Seizure Response** Dog
    Guides are trained to assist Canadians (**14 years or older**) diagnosed with **intractable
    epilepsy**."* The healthline record, refreshed 28 July 2026, agrees on 14+. **The floor is 14,
    not 10** — a four-year error — **and there is a diagnostic gate the row does not have at all:
    intractable epilepsy**, not seizures generally.
  - **THE FULL PUBLISHED AGE AND CONDITION TABLE, none of which was in the row except the autism
    band**: Hearing **16+**, *"deaf or hard of hearing and unable to detect important sounds"* ·
    Seizure Response **14+**, *"intractable epilepsy"* · Service **14+**, *"a physical **or medical**
    disability"* · **Autism Assistance ages 3–12** *(confirmed — the row's one correct band, and its
    12-year ceiling is the real and non-obvious exclusion the finder rightly flagged)* · Diabetes
    Alert **14+**, *"**type 1** diabetes"* — and the healthline adds *"with **hypoglycemic
    unawareness**"* · Canine Vision **14+**, *"blind or visually impaired"*.
  - **ONE OF THE SEVEN IS NOT FOR FAMILIES AT ALL**: *"**Facility Support** dogs are **for
    professional agencies** that assist individuals in traumatic situations."* The row says "seven
    programmes" without that split; six are for individuals.
  - **⚠ THE COST CLAIM NEEDS A QUALIFIER.** Row: *"**Free of charge**, but handlers can help
    fundraise."* Healthline's fee field, verbatim: *"**Free for qualified applicants**."* The
    qualification is the gate, not the money — write it as "no cost to a successful applicant",
    not "free".
  - The row's *"Service Dogs for persons with **mobility** impairment"* (healthline's older summary)
    is narrower than the org's own current wording, *"a physical **or medical** disability"* —
    which is a wider door than our row currently offers.
  - Route confirmed and slightly different from the row's three-step summary: the landing page says
    *"Select a program below to **the view the application process**"* — each programme has its own
    application path, and the org publishes an **applicant and client appeals** page, which is worth
    knowing if a family is refused.
- **Catchment, per municipality:** all eight equally — this is a national programme with no Durham
  delivery point, so the northern three are no worse off than Oshawa. **The real cost is the trip:**
  residential training in Oakville for 15–26 days, which from Brock or Beaverton is a genuine
  logistical undertaking for a family, and the row should say so where it currently says only "the
  only cost to the family is getting to Oakville."
- **Dated facts:** **"index record refreshed 28 July 2026; the organisation's own pages were
  updated 21 August 2026."** Wait times (*"often between 4 months – 1.5 years"*) come from the index,
  not the org — label them as such.

---

### D139 Amputee Clinic — Lakeridge Health
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1. Lakeridge Health, public hospital corporation. PASS. 2.
  `https://www.lh.ca/our-services/rehabilitation/amputee-clinic/` **200, 114,993 b**, read in full.
  PASS. 3. **no catchment published** — the finder's honest MEDIUM stands and I could not close it.
  4. artificial-limb readiness, fitting, training and residual/phantom-pain management — a physical
  disability service, in-population for limb-difference and amputation. **No ages published.** PASS.
  5. **905-576-8711 Ext. 34355 · lhoarc@lh.ca** — confirmed verbatim under the page's own
  **"Contact"** heading, i.e. the label was read and it is the clinic's line, not a switchboard.
  PASS. 6. see the dated fact. PASS-thin.
- **What moved:**
  - **THE RELOCATION IS CONFIRMED VERBATIM AND THE FINDER'S ⭐ IS DESERVED** — this is exactly the
    class of fact that a link check would never catch: *"**NEW LOCATION: As of September 18,2023 the
    Amputee Clinic has moved** to the following location: **Lakeridge Health (Offsite location), 58
    Rossland Road West, Oshawa, ON, L1G 2V5**"*, and *"The clinic is located on the **main floor**.
    Limited free parking is available on the **west side** of the building. Please **check in at the
    Reception Desk in Gym 1** upon entering."* All of it re-read on the live page today, including
    the source's own missing space in *"September 18,2023"*.
  - **⚠ THE CURRENCY IS WEAKER THAN THE ROW IMPLIES, and the relocation notice is the reason.** The
    finder calls the currency *"unusually good"* — but the only dated artifact on the page is a
    **relocation notice that is now nearly three years old**. A "NEW LOCATION" banner still reading
    "as of September 18, 2023" in August 2026 is a sign the page has not been touched since, not a
    sign it is fresh. Phrase it as: **"the clinic moved to 58 Rossland Road West on 18 September
    2023; the page has carried the same notice since, so confirm by phone before travelling."**
  - **WHAT TO BRING is complete on the page and half-missing from the row**: *"Your prosthesis, if
    you have one"* **and** *"**Comfortable clothing and footware appropriate for exercising**"* —
    the row has the first and paraphrases the second.
  - **THE SERVICE LIST is five items, not the row's two**: answering questions about an artificial
    limb · determining whether you are ready for one · resolving pain or phantom pain in the
    residual limb · fitting · *"Helping you with your **ability to use** your artificial limb"*. The
    last is ongoing training and is the one a family plans around.
  - Route confirmed: *"Our clinic sees clients **by referrals from a doctor** when they need fitting
    with an artificial limb"* — physician referral only, no self-referral.
- **Catchment, per municipality:** **not published.** It is a Lakeridge Health service at an Oshawa
  offsite location. Under §DURHAM, do **not** infer region-wide: a person in Uxbridge is inside
  **Oak Valley Health** territory and may be referred elsewhere. Say "a Lakeridge Health clinic in
  Oshawa; ask your referring physician whether it is your clinic."
- **Dated facts:** the relocation, phrased as above so it reads true in both windows.

---

### D093 Durham Warm Water Aquatic Program (DWWAP)
- **VERDICT:** SHIP-WITH-CORRECTION ⚠ **the largest factual movement in this batch — four of the
  row's fields are wrong, and the price has doubled.**
- **Six tests:**
  1. *Entity* — **now properly corroborated, which it was not before.** Own site live, plus the
     org's own footer: *"DWWAP is **Registered Non Profit Charity Organization No. 89646 8303
     RR0001**."* That is the CRA registry witness the row lacked; the finder had only healthline +
     a domain. PASS.
  2. *URLs* — `https://www.dwwap.com/` **200, 3,375 b** (a small static `.shtml` site), plus
     `when.shtml`, `info.shtml`, `howregister.shtml`, `contact.shtml`, `events.shtml` all **200**.
     ⚠ **Zero-byte to a strict `Accept-Encoding` header set, like Oak Ridges and CFMWS.** PASS.
  3. *Catchment* — **CORRECTED, see below.**
  4. *In-population* — arthritis and musculoskeletal; *"particularly beneficial for seniors and
     individuals living with musculoskeletal challenges."* In-population for physical disability;
     not developmental. PASS.
  5. *Contact* — **905-430-1665** confirmed, but the email is **info@dwwap.com** on every page of
     the org's own site — the row carries `registrar@dwwap.com` from the index. Use the org's.
     PASS after correction.
  6. *Currency* — **much better than the index stamps the finder rightly called WEAK**: the events
     page names a live session running **10 July – 11 September 2026**. PASS.
- **What moved:**
  - **⚠ THE PRICE HAS DOUBLED. Both sides quoted.** Row (from healthline): *"**$60 for a 10-week
    program**"* — the finder called it *"one of the few concrete published prices in the sweep."*
    DWWAP's own `when.shtml`: *"**$120.00 for a 10 week session of 40 minute classes.** Fees are
    non-refundable and subject to change at any time."* The events page independently repeats
    *"Payment of **$120.00**."* **Two first-party statements against one index record.** A
    fixed-income family told $60 and asked for $120 at the door is the concrete harm here.
  - **⚠ THE LOCATION IS WRONG IN BOTH DIRECTIONS.** Row: *"**Whitby (PO box) with an Ajax site**"*,
    catchment *"Durham Region"*, with two healthline records treated as a parent and a second site.
    Source: *"Our program **currently operates out of Grandview Kids Facility in Ajax**"*, **1461
    Harwood Ave. N., Ajax**, free parking. Whitby is **only a PO box for mail** (P.O. Box 10042,
    910 Dundas St. W., Whitby L1P 1P7). **There is one class location and it is in Ajax** — the row
    implies two sites and a Whitby base. *(Cross-check: D277 independently puts Grandview Kids'
    headquarters at 1461 Harwood Avenue North, Ajax — the same building.)*
  - **⚠ ONE CLASS TIME IS MEN-ONLY AND THE ROW DOES NOT SAY SO**: *"**Friday's from: 12:30 p.m. To
    5:30 p.m.** · **Friday 5:30 p.m. is a Men only Classes**."* Fridays only, one day a week. A
    caregiver arranging cover for a weekday afternoon needs both facts.
  - **⚠ THE CLOSURE FLAG — the finder said "the closure status is the volatile part" and asked for a
    live re-check. Done, and it is MORE tangled than the row.** The home page banner still reads
    *"**We are not accepting New Registrations at this time**"* — so the row's *"currently not
    accepting new applications"* **holds as at 22 August 2026**. But the events page on the same site
    says *"Current classes for registered participants run from **July 10 to Sept 11, 2026**"* and
    *"**Registration for the next session is on July 10, 2026**."* The site contradicts itself.
    Carry both and route to the phone: **"as at 22 August 2026 DWWAP's home page said it was not
    accepting new registrations, while its events page advertised a session running to 11 September
    2026 — call 905-430-1665 before assuming either."**
  - **THE INTAKE IS A SIX-FORM PAPER PACKAGE BY MAIL, not "a physician's referral".** *"Please
    DOWNLOAD and print the following forms… **You will not be accepted into the program until all
    documentation has been received by DWWAP**"*: **Instructions · Questionnaire · Physician Consent
    Form · DWWAP Waiver · DWWAP Code of Conduct · Grandview Waiver** — mailed to the Whitby PO box.
    *"Once you have been accepted into the program you will be contacted about submitting
    registration fees."* Fees are paid **after** acceptance, by *"cheque, cash or eTransfer"* to
    `info@dwwap.com`. The row's *"Physician's referral required"* radically understates this.
  - **AN EXPLICIT INSTRUCTION NOT TO CALL THE VENUE**: *"**KINDLY do not contact the facility
    directly regarding DWWAP programming.** For all DWWAP inquiries please contact our E-mail:
    info@dwwap.com or by Phone: (905) 430-1665."* Worth carrying — a caregiver's first instinct
    would be to phone Grandview.
  - **REFUND AND PRORATION RULES**: *"make-up classes and refunds **cannot** be provided for classes
    missed by participants **or for cancellations due to pool malfunctions, severe weather, or other
    circumstances beyond our control**. If a statutory holiday occurs during a session, or if you
    join a class after the session has begun, fees will be **prorated**."*
  - Also new: DWWAP was *"founded in the **1990s**"* and its instructors are certified through
    **WaterART Fitness International** and the **Canadian Aquafitness Leader Alliance (CALA)**.
- **Catchment, per municipality:** **one site, Ajax.** The healthline's *"Durham Region"* is a
  directory field. Under §DURHAM there is **no northern access** to this programme — a Beaverton
  participant would drive to Ajax every Friday. Write it as "classes at Grandview Kids in Ajax;
  open to anyone who can get there."
- **Dated facts:**
  - **"the session advertised ran 10 July – 11 September 2026 at $120 for ten 40-minute classes; the
    home page simultaneously stated new registrations were not being accepted."**
  - **"fees are non-refundable and stated to be subject to change at any time."**

---

### D129 Born This Way Dance Inclusion Program (Oshawa)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — no charity number, no registry entry. Its second authoritative witness is
     **Grandview Kids' curated community resource list** — Durham's designated Children's Treatment
     Centre, and per §DURHAM the lead agency in this space. `https://grandviewkids.ca/resources/
     community/` **200, 470,897 b**, and the entry is **still there today**. PASS on a
     recognised-body listing rather than a registry; say so plainly rather than implying a charity
     registration.
  2. *URLs* — **⚠ THE SITE HAS BEEN GUTTED SINCE THE FINDER READ IT.** The finder loaded
     `danceinclusionprog.wixsite.com/mysite` at **132,592 b** with FAQ prose, prices, a staff page
     and three dated news posts, and loaded `/about-us`, `/faq`, `/news`, `/our-staff` all 200.
     Today the same URL returns **200 at 132,318 b of markup but a near-empty rendered body** — nav,
     one sentence, and a contact block. **`/faq` now 404s.** The prices, the FAQ, the news posts and
     the staff list **are gone**. Per the brief this is "moved/rebuilt", not "ended" — and the
     Linktree below proves it. PASS, with the row's evidence base relocated.
  3. *Catchment* — Oshawa. Grandview confirms *"The Dance Inclusion program **takes place in
     Oshawa**"*. The finder's "catchment is genuinely unpublished" stands for anything wider.
  4. *In-population* — *"supports **dancers of all abilities**"* (Grandview), and the finder's
     first-party quote about **1:1 volunteer support** is the clause that carries test 4. PASS.
  5. *Contact* — **danceinclusionprogram@gmail.com · 905-410-2885 · 66 Russett Ave., Oshawa** —
     all still live. ⚠ **A SECOND NUMBER IS IN THE MARKUP AND NOT ON THE PAGE**: the page's own
     `tel:` link resolves to **905-259-6660** while the visible text says 905-410-2885. Read the
     label: the displayed number is the one the org tells people to call. Record both, labelled.
  6. *Currency* — **the finder's honest MEDIUM is now RESOLVED UPWARD.** Finder: *"Newest dated
     items are three news posts dated October 12, 2025… footer reads ©2021… **No 2026 artifact.
     Confirm the class is running before sending a family.**"* The site now routes through
     **`https://linktr.ee/BornThisWayDance`** (200, 41,086 b), whose top link is
     **"2026 Fall Registration"**. That is a live, forward-dated 2026 artifact. **The programme is
     running and taking registrations for fall 2026.** PASS.
- **What moved:**
  - **THE CLASS STRUCTURE, THE SCHEDULE AND THE AGE BANDS — recovered from Grandview after the
    finder's "Our Classes" tab failed to render.** Verbatim: *"They have **three options of classes
    based on age** for dancers **on Sunday afternoons**. **Little Movers** is a class designed for
    dancers **ages seven years old and younger**… **Beginner Movement** is a class for dancers **ages
    eight to thirteen**… **Exploration of Dance for Teens and Adults** is an individualized dance
    class that explores many styles."* The finder recorded only "three levels, separated by age".
    **Sunday afternoons** is the fact a working caregiver plans around and it was unread.
  - **⚠ THE TWO PRICE WITNESSES DISAGREE. Both sides quoted.** Finder, from the site as it then was:
    *"**$10.00 per half hour class and $13.00 per 45 minute class** including all taxes and fees."*
    Grandview, today: *"**Each week's class costs $9.75**."* Neither is currently on the
    organisation's own site, which no longer publishes a price. Carry the range and route to the
    Linktree or the phone: **"published figures range from $9.75 to $13 per class depending on
    length and source; confirm at registration."**
  - **A DETAIL GRANDVIEW HAS THAT NOBODY ELSE DOES, and it is a real accommodation**: *"At the dance
    studio, **parents and guardians are encouraged to stay and watch the class through the large
    viewing window**, where they will **meet other parents whom they can form a connection with**."*
    For a caregiver, "you can stay and watch, and you will meet other parents" answers two different
    questions at once.
  - *"**registration is ongoing throughout the year**"* (Grandview) corroborates the finder's
    *"welcome to join at any point of the season without payment penalties"* from the old site —
    two sources, one claim, still true.
  - **⭐ THE SAME GRANDVIEW PAGE IS A LEAD MINE and I am flagging four in-scope bodies from it**:
    **All Abilities League – Oshawa Kicks Soccer Club** (*"children, youth and adults with physical
    and/or intellectual disabilities"*) · **Challenge League Sports** (*"special sports for unique
    players in Durham Region"*) · **Durham Attack Recreational Volleyball** — *"**free sitting
    volleyball drop-in program on Friday nights for age 10 and over**"*, contact
    **flynn_lawrence@hotmail.com** · and **Durham Rowing Club, Port Perry — "adaptive rowing
    program; participants must be able to swim and follow instructions"**, which is a **northern
    (Scugog)** disability sport programme and therefore directly relevant to §DURHAM.
- **Catchment, per municipality:** Oshawa, at 66 Russett Ave. Nothing wider is published by either
  witness.
- **Dated facts:** **"the programme was advertising 2026 Fall Registration as at 22 August 2026"** —
  which replaces the finder's "no 2026 artifact" caveat. The site footer still reads ©2021 and
  should not be used as a currency signal in either direction.

---
## Phone-ledger items raised by this batch

Per the brief, every phone-only fact goes to `notes/phone_ledger.md`. This batch generated:

| Row | Question that only a phone call settles |
|---|---|
| D113 | The **per-funeral maximum** for Durham's Funerals and Burials benefit — unpublished on durham.ca (2,409-URL sitemap grep), in the budget books, and in HSSC agendas. Call 905-666-6239. |
| D130 / D131 / D132 | Ontario Shores publishes **no phone** on any of the three service pages, and none in the served body of `/contact-us`. Route is a referral form only. |
| D247 | Whether the DRPS **Vulnerable Person Registry is free** — the page never says. Also whether the Autism Registry is separate or a sub-form. |
| D004 | The Whitby Accessibility Improvement Grant's **dollar maximum and deadline** — on neither the policy page nor the site; only in the 183 KB PDF or by phone. |
| D016 | **Adapted swim times** at Diane Hamre — not published; call 905-623-3379 or read the swim schedule. |
| D015 | Whether Clarington still accepts **Access 2 cards** — the claim rests on a December 2024 news post and is not restated on any current page. |
| D093 | Whether DWWAP is **taking new registrations** — its home page and its events page contradict each other. Call 905-430-1665. |
| D129 | The **current class price** — two witnesses give $9.75 and $10/$13, and the organisation's own site no longer publishes one. |
| D239 | Whether the Distress Centre line is genuinely **24/7** — the phrase is not on the page the row cites. Also when the suspended **call-out program** resumes. |
| D277 | The GAP Clinic's **referral route and qualifying criteria** — both unpublished. |
| D105 | The **financial criteria** for child-care fee subsidy — the page says they exist and does not state them. |

---

## Leads and new candidates surfaced (for the orchestrator, not shipped here)

- **North House** — the Region's named year-round ID-replacement service for **Uxbridge, Scugog and
  Brock**; 289-640-1929 / 705-432-8654 ext. 103. The only northern door on the D264 page. *(0 hits
  in `data/`.)*
- **DRPS Autism Registry** — a second, separate police registry, arguably more useful to our
  population than the VPR.
- **Precious Minds — Fitness Zone Gym Program, with Curves, Uxbridge** — funded 2025 by the Region's
  parasport fund; northern, disability-specific. *(0 hits in `data/`.)*
- **Ajax Snow Removal Assistance Program** — the Ajax counterpart to D008 (Pickering), with an
  explicit physical-disability route by doctor's note.
- **Community Care Durham Adult Day Program** — Clarington, Whitby, Pickering and **Uxbridge** at
  $40.75/day; folded into D106 here but deserves its own row.
- **Grove School Secondary Support Program (17-21)** — Ontario Shores with the DDSB, self-referral.
- **Community Living Durham North** — the northern developmental-disability agency, named on the
  DCDSB list; the reason D203 must not be written as Durham-wide.
- **Durham Rowing Club (Port Perry)** — adaptive rowing, northern.
- **Durham Attack sitting volleyball** — free Friday-night drop-in, age 10+, Oshawa area.
- **All Abilities League – Oshawa Kicks Soccer Club**, **Challenge League Sports**.
- **Abilities Centre Membership Assistance Program**, **Sensory Room**, **Therapeutic Recreation**
  stream — three separable rows inside D087.
- **MNO Developmental Services and Support Program** — the clinical sibling of D244.
- **CDCD "North Durham Social Development Council"** — a northern arm of the Region's social
  planning council.
- **AAARD Committee** — 24 named member organisations including all eight municipalities; the
  single best cross-municipal lead list found in this batch (see D177).
- **DTC navigation organisations** — seven federally funded bodies named on the Region's own DTC
  page (see D264).

---

## Instrument notes for the wave

1. **A strict `Accept-Encoding` header makes live sites look dead.** Sending an explicit
   `Accept-Encoding: gzip, deflate, br` alongside `curl --compressed` produced **200 responses with
   ZERO-BYTE bodies** on `oakridgeshospice.com`, `cfmws.ca`, `johnhoward.on.ca`,
   `metisnation.org`, `danceinclusionprog.wixsite.com`, `dwwap.com` and `dogguides.com` — seven
   live sites, including a residential hospice. Omitting the header fixed all seven. **A sweep with
   that header set would have recorded seven false deaths in one batch.**
2. **A body is not a status, again, in both directions.** Measured here: a **53,911-byte 404**
   (durham.ca), an **8,393-byte 404** (drps.ca), a **28,623-byte 404** (ajax.ca), a **24,035-byte
   404** (dogguides.com) — and a **167-byte 404** on the same CCD host that serves 183 KB PDFs.
3. **The uploads directory beats the WAF.** `communitycaredurham.on.ca` 403s every page route to a
   full browser header set *and* to WebFetch (Cloudflare-class), but serves
   `/wp-content/uploads/**` at 200. That is how the CCD Adult Day Program fact sheet was recovered.
4. **Sitemaps re-derive dead URLs at zero search cost.** Three of this batch's 404s
   (`drps.ca/vulnerable-person-registry/`, `dogguides.com/programs/`, and the missing Ajax PECS URL)
   were repointed from `sitemap.xml` / `page-sitemap.xml` without spending a WebSearch.
5. **Two register rows (D122, D277) are extractor defects** — their `name` fields are sub-headings
   and their `rationale`/`already_carried` fields concatenate several unrelated findings. Both were
   recoverable only by opening `05_news.md`, exactly as the wave brief predicted.
