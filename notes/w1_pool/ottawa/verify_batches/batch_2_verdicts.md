# Ottawa — batch 2 verdicts (44 rows)

Verifier pass 2026-08-22. Area: City of Ottawa (single-tier, own CMSM/service-system manager;
genuinely bilingual — francophone axis treated as a parallel service system per
`notes/w1_structural_addenda.md` § OTTAWA).

Method notes that bind on several rows below:
- **e-Laws is a React SPA to plain fetch.** `ontario.ca/laws/regulation/250272` and
  `ontario.ca/lois/reglement/930398/v39` both returned a **byte-identical 54,242-byte shell** to
  `curl --compressed` with a full browser header set — two *different* regulations, same bytes.
  Any e-Laws "LOADED-OK (curl)" in this register is a **misleading-200** and proves nothing about
  the regulation's text. Settled per row via the e-Laws REST/print surfaces instead (below).
- **ottawa.ca cannot be read by any headless client, and a 200 from it is NOT evidence.** Measured
  this session, three ways: plain `curl` with a full browser header set → **HTTP 200, 1,049 bytes**
  (Imperva challenge stub); `curl --http1.1` with the same headers → **200, 1,048–1,053 bytes**
  (still the challenge, on three separate paths); `r.jina.ai` → **403 on all ten** ottawa.ca URLs on
  my first pass, then **200 with the real page** an hour later, i.e. intermittent and
  rate-limited. **Every ottawa.ca fact in this file was read by driving a real Chrome browser and
  fetching same-origin from a loaded ottawa.ca tab** — bodies of 3,000–5,300 characters containing
  the actual dollar figures, phone extensions and boundary streets quoted below. Any
  "LOADED-OK 200" note against an ottawa.ca URL anywhere in this register is almost certainly a
  challenge stub and proves nothing.
- **"A body is not a status", measured again in both directions this session:** a **50,750-byte
  404** on `ottawapolice.ca`, a **24,678-byte 404** on `cfmws.ca`, an **11,568-byte 404** on
  `aphasiaottawa.org`, and — the opposite — a **211,524-byte 200** on `swchc.on.ca` yielding only
  5,464 characters of text with the real programme catalogue absent from it entirely.
- **HTTP/2 + brotli silently produced ten zero-byte bodies** from live hosts (`scsonline.ca`,
  `afchildrensservices.ca`, `sparkcares.ca`, `tamir.ca`, `ottawatherapeuticriding.ca`,
  `horizonsbehaviourconsulting.com`, `neilsquire.ca`, `archdisabilitylaw.ca` among them) because
  `curl` advertised `br` it could not decode. All ten are alive. An `https`-only liveness check
  would have recorded eight real agencies as dead. `cfmws.ca` yielded only to `--http1.1`.
- Corroboration counted **by backend**: 211ontario / 211north / 211central / cneo-nceo are one
  dataset (8-digit ids); champlainhealthline is the healthline backend (5–6 digit ids).

---

### O008 Para Transpo — appeal right, payment tracks, late-night expansion
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Ottawa transit service administered by OC Transpo; eligibility contracted
     to Lifemark Health Group. Both named first-party on octranspo.com. PASS.
  2. *URLs, parent and child, each on its own* — refetched today, all 200 with real bodies:
     `/en/para-transpo/` 72,938b · `/en/para-transpo/para-registration/` 74,965b ·
     `/en/fares/payment/parapay/` 73,503b · `/en/para-transpo/para-fares/` 72,106b ·
     `/en/para-transpo/taxi-coupons/` 67,555b · `/en/our-services/accessibility/` 274,966b ·
     `/en/contact-us/` 18,788b. PASS.
  3. *Catchment* — single-tier: City of Ottawa. First-party adds two facts the row lacks:
     service runs **"between urban and rural areas and to Hull (in Gatineau)"**, and
     **"Trips from a rural address to another rural address are only offered through the Taxi
     coupon program"**. PASS.
  4. *In-population* — "unable to take conventional transit … some or all of the time due to a
     disability"; three IASR-aligned categories quoted on the registration page exactly as the
     row has them. PASS.
  5. *Contact* — ⚠ see What moved. The row's contact block is **internally wrong against OC
     Transpo's own two pages**. PARTIAL.
  6. *Current operation* — fares "effective Jan. 1, 2026"; late-night banner live; site footer
     "© OC Transpo 2026". PASS.
- **What moved:**
  - **THE APPLICATION FAX IS CONTRADICTED BY OC TRANSPO ITSELF, AND THE ROW CARRIES THE WEAKER
    SIDE.** The row says *"Lifemark Health Group (tel/fax 613-218-8417 …, mail 2121 Carling Ave
    Unit 12)"*. The **Registration & eligibility page** — the page that tells you how to apply —
    says, twice, verbatim: *"Lifemark / 2121 Carling Avenue, Unit 12 / Ottawa, ON K2A 1S3 /
    **Fax: 613-721-2151**"*. The **Contact us page** says: *"Application — Mail: Lifemark Health
    Group, 2121 Carling Ave Unit 12 … **613-218-8417 Fax: 613-218-8417**
    paratranspo.lifemark@lifemark.ca"*. Two first-party pages publish **different application
    fax numbers**. Ship the how-to-apply page's number (613-721-2151) as the fax and
    613-218-8417 as **phone and TTY only**, with the conflict noted — this is exactly the
    read-the-label failure the brief flags, and a family faxing a signed application to a voice
    line loses the application silently. → `notes/phone_ledger.md`.
  - **The two Lifemark addresses are not "office" and "second office" — they have different
    JOBS.** Registration page: applications are mailed/faxed/dropped at **2121 Carling Ave Unit
    12, K2A 1S3**; *"Need more information? Lifemark, **105 – 2249 Carling Avenue**, Ottawa, ON
    K2B 7E9, Phone and TTY: 613-218-8417"*. Sending the form to 2249 Carling is the wrong door.
  - **Email confirmed** — `paratranspo.lifemark@lifemark.ca` is first-party on the Contact us
    page (the row had it but the register did not evidence it).
  - **Booking hours are narrower than the row implies.** Contact us: bookings 613-560-5000 opt. 1,
    *"Phone hours: Daily 7:00 am – 5:00 pm"*; cancellations 613-560-5000 opt. 1 / text 57272,
    daily 6:00 am – 12:30 am. A row that says "book by phone" without the 7–5 window sends people
    to a closed line in the evening.
  - **New, not in the row:** text **57272 (5PARA)**, 6:00 am – 9:00 pm daily, for ETA and direct
    cancellation but explicitly **not** for bookings; **My Para Transpo** self-serve booking
    portal; booking must be **one day in advance, up to 7 days for holidays**; support person
    rides free but **"must be registered in advance"**; **seniors 65+ get four free Para trips a
    month** by registered Presto (refunded as credit the following month) — a 65+ fact, out of
    V1's population bound, note only.
  - **Appeal right — confirmed verbatim**, unchanged from the row: *"If the applicant is denied
    eligibility, they have the right to appeal. Information on the appeal process will be sent
    with the eligibility notification letter."* The 14-day rule confirmed verbatim too, both
    limbs: decision within 14 calendar days, and *"If a decision has not been made within 14
    calendar days … the applicant will be granted temporary eligibility until such time as a
    decision can be made."* Emergency/compassionate/visitor confirmed; visitor limb sharpened —
    visitors must be **"eligible for specialized transit in their community"** and visiting
    **"less than four weeks per calendar year"**.
  - **Three payment tracks — confirmed and sharpened.** ParaPay page verbatim: *"Note: PRESTO and
    O‑Payment are now available on Para Transpo"*, and *"You can't use ParaPay for trips on OC
    Transpo buses or the O‑Train."* Sharpening the row: **O-Payment (credit/debit/mobile wallet)
    works for the Adult fare only**, is **not accepted for rural fares**, and cannot be used to
    pay another person's fare. So it is three tracks with unequal reach, not three equivalents.
- **Catchment, per municipality:** n/a — single-tier. City of Ottawa, plus cross-boundary service
  to Hull, Gatineau. Rural zone flat $11.00 one-way confirmed on the fares page.
- **Dated facts:**
  - *"Para Transpo fares effective Jan. 1, 2026"* — **in force now** and the figures on the page
    ($4.15 cash · $4.10 adult · $1.75 Community/EquiPass · $11.00 rural flat · $138.50 adult
    monthly) are the current ones, not a future schedule.
  - Late-night service — phrase that survives its date: *"Para Transpo service **currently runs**
    until 2 am on Friday and Saturday nights"*, live on the page today; it is in effect, not
    forthcoming. (The register called it a "mid-2026 expansion"; it has already happened.)

---

### O023 OC Transpo fare-product interaction: Community vs EquiPass vs Access
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — OC Transpo fare products, first-party. PASS.
  2. *URLs* — the register types ONE url (`/en/fares/reduced-fares/`, 200, 75,179b). The three
     product child pages it reasons about were **not typed and not checked**; I loaded each:
     `/en/fares/reduced-fares/equipass/` (200, 98,714b), `/en/fares/reduced-fares/community-pass/`
     (200, 11,628b), `/en/fares/reduced-fares/access-pass/` (200, 11,115b). PASS after completion.
  3. *Catchment* — City of Ottawa. **Both** Community and Access pass pages add an explicit
     residency test the row lacks: *"Live in Ottawa"*. PASS.
  4. *In-population* — Community pass gate is ODSP receipt; Access pass gate is Para Transpo
     registration. Both disability-keyed. PASS.
  5. *Contact* — 613-560-5000 for all three applications; equipass@ottawa.ca for EquiPass. PASS.
  6. *Current operation* — Community and Para fares pages both stamped *"effective January 1,
     2026"*. ⚠ the Access pass page is stamped *"Transit fares effective January 1, **2025**"*
     while showing the same current $43.25/$4.10 — a stale label on live figures. PASS w/ note.
- **What moved:**
  - **THE ODSP WARNING IS NOT ADVICE, IT IS INELIGIBILITY — the row states it a full step too
    weakly.** Row: *"ODSP recipients are explicitly told NOT to buy EquiPass"* and (in O006)
    *"You should not apply for an EquiPass if: You receive ODSP. The Community pass is a better
    value for you."* That advisory phrasing is real and on the page. But the **same page's FAQ**,
    under the heading ***"Who is not eligible for the EquiPass discount?"***, lists: *"Those
    receiving Ontario Disability Support Program (ODSP) benefits. You are eligible for a Community
    Pass."* And the reduced-fares eligibility table requires the applicant to ***"DO NOT receive
    transportation benefits from Social Services"***. An ODSP family that applies anyway is
    **refused**, not merely overpaying. Ship it as a bar, not a nudge.
  - **The Access-pass warning is confirmed verbatim** and is genuinely a "should not", not a bar:
    *"If you are a Para Transpo customer who never uses OC Transpo, you should not buy the Access
    pass. The pass will not offer you any savings."* So the row's two warnings are **asymmetric**
    — one is an eligibility bar, one is value advice — and the row presents them as a matched
    pair. That asymmetry is the usable fact.
  - **⚠ A HARD AGE CLIFF THE ROW DOES NOT CARRY, AND IT LANDS EXACTLY ON V1's POPULATION BOUND.**
    Community pass page, verbatim: *"You no longer need to renew your pass every two years. Once
    issued, your Community pass will remain valid for as long as you qualify for ODSP **or until
    you turn 65**."* Two facts in one sentence: the two-year renewal is **abolished** (the row
    implies an ongoing product with no renewal rule at all), and the pass **terminates at 65**.
  - **The row's cash quote is not on the page it cites.** Row: *"all discounted fares REQUIRE a
    Presto card — 'Discounted fares are not available when paying cash.'"* That sentence appears
    **nowhere** on `/en/fares/reduced-fares/` (the only URL the row types); the word "cash" occurs
    there exactly once, inside the Access-pass description. The real first-party sentence is on
    the **Para fares** page: *"Discounted single-ride fares must be paid with a Presto card or
    with ParaPay. Discounted fares, including Senior fares, cannot be paid by cash. Cash, credit
    card and debit card payments will be charged the price of an Adult fare."* Same substance,
    different page, and the last clause (you are charged the **Adult** fare, not refused) is the
    part a caregiver needs. Requote.
  - **Presto-vs-ParaPay is not uniform across the three products, and the row treats it as if it
    were.** Community pass: available on **both** Presto and ParaPay ($1.75 / $43.25 each).
    Access pass, verbatim: *"You cannot buy an Access pass through ParaPay."* The Para fares table
    marks Access *"(Not available on ParaPay)"*. So a Para-only rider on ParaPay cannot hold an
    Access pass at all.
  - **Access-pass mechanics missing from the row:** the $2.75 top-up is urban-zone only — in the
    rural zone Access holders pay the **$11.00 flat rate**, not $43.25 + $2.75. Published
    break-even, verbatim: Access beats an Adult pass at *"Less than 32 trips per month on Para
    Transpo"* AND *"13 or more trips per month on OC Transpo"*; the Adult pass wins at *"34 or
    more trips per month on Para Transpo"*.
  - **Application routes differ per product and none are in the row.** Community: phone only,
    613-560-5000, 10 days to approval, discount must be applied within **30 days**. Access: phone
    (10 days), or mail/fax 613-746-7648 (**"at least 3 weeks … plus mailing time"**), or in
    person; same 30-day use-it rule. EquiPass: paper form, submitted **only** by fax
    613-746-7648, mail, or in person; **~30 business days** to a decision; renewal required
    before expiry.
  - **A real cross-product trap, first-party:** *"Customers eligible for both a Senior Pass and
    EquiPass should use two Presto cards … a Presto card can only be set for one type of discount
    at a time … Refunds will not be issued for tapping the wrong card on the wrong day."*
- **Catchment, per municipality:** n/a — single-tier City of Ottawa; **residency in Ottawa is an
  explicit eligibility criterion** for Community and Access (not merely a service area).
- **Dated facts:** Community/Para fares *"effective January 1, 2026"* — current. Access-pass page
  label *"effective January 1, 2025"* — **stale label, current figures**; do not carry the 2025
  date. EquiPass thresholds: *"In 2026, the 2024 threshold is used"* — a rule, not a date that
  expires. Community pass validity: *"as long as you qualify for ODSP or until you turn 65."*

---

### O027 OC Transpo Customer Service Centres are OPEN — the "closed since April 8" banner is dead HTML-comment code
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — OC Transpo Customer Service Centre, Rideau Centre. PASS.
  2. *URLs* — `/en/fares/reduced-fares/` refetched independently today: **200, 75,179 bytes**
     (finder measured 75,165b on 2026-08-21 — a 14-byte drift, same page). PASS.
  3. *Catchment* — City of Ottawa. PASS.
  4. *In-population* — governs the in-person channel for setting a Community/Access/EquiPass
     discount, all three disability- or ODSP-keyed. PASS.
  5. *Contact* — see What moved; the row's contact list is wrong. PARTIAL.
  6. *Current operation* — independently re-derived today, 24h after the finder. PASS.
- **What moved:**
  - **THE MECHANISM IS CONFIRMED INDEPENDENTLY, VERBATIM, AND IT REPRODUCED A DAY LATER.** I
    grepped the raw HTML I fetched myself. The block is present **twice** and is commented out:
    `<style type="text/css">#covid-19-closure { … }</style>` immediately followed by
    `<!--<div id="covid-19-closure"><p>For the health and safety of our customers and staff,
    Customer Service Centres are closed until further notice starting April 8.</p>…</div>-->`.
    The CSS rule survives; the div is inside an HTML comment and **cannot render**. The finder's
    call is right and the class of defect is real: a 200 whose body contains dead comment markup
    that reads as live body copy once tags are stripped but comments are not. **Do not record OC
    Transpo CSCs as closed.**
  - **But the row's positive claim — the route — is wrong, and that is the shippable half.** Row
    route: *"The Rideau OC Transpo Customer Service Centre, a ServiceOttawa Centre, or
    participating Shoppers Drug Mart / Loblaws / Real Canadian Superstores."* That list is taken
    from the **Youth/Pre-teen** discount sections, where it is correct. It is **not** the route
    for the three passes this row says it governs. First-party, from the EquiPass page: you can
    pick up a form at the **Rideau CSC**, at three named **City of Ottawa Client Service
    Centres** — *City Hall / Laurier (110 Laurier Avenue West)*, *Ben Franklin Place / Nepean
    (101 Centrepointe Drive)*, *Orléans (255 Centrum Blvd.)* — or at **City of Ottawa Community
    and Social Support Centres**; and you may submit **only** by fax 613-746-7648, by mail
    (1500 St-Laurent Blvd, K1G 0Z8), or in person at those same locations. Shoppers/Loblaws/RCS
    is where you **load** a Presto card, not where a discount is set.
  - **So the row's own framing is also wrong.** It calls the CSC *"the only in-person channel"*.
    There are at least four in-person locations, and for the Community pass there is **no
    in-person requirement at all** — it is a phone-only application (613-560-5000).
- **Catchment, per municipality:** n/a — single-tier.
- **Dated facts:** the "April 8" in the dead comment is a **COVID-era artifact with no year**; it
  must never be rendered as a current or past service state. Phrasing that survives: *"OC Transpo
  Customer Service Centres are open; a COVID-era closure notice remains in the page source as an
  HTML comment and does not render."*

---

### O040 Para Transpo Taxi Coupon Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of Ottawa / OC Transpo programme; participating taxi firms named. PASS.
  2. *URLs* — `/en/para-transpo/taxi-coupons/` refetched, 200, 67,555b. PASS.
  3. *Catchment* — Ottawa; **materially narrowed by a rule on a different page**, see below. PASS.
  4. *In-population* — eligibility is downstream of Para Transpo registration, which is the
     disability gate. PASS.
  5. *Contact* — 613-842-3670 confirmed on the programme page for **card orders**; the Contact us
     page additionally routes taxi coupons to **613-560-5000 opt. 3, Mon–Fri 9:00–5:00**. Mail
     orders: Para Transpo Taxi Coupon Program, 1500 St. Laurent Blvd, K1G 0Z8. PASS.
  6. *Current operation* — live participating-company list, active Automatic Ordering enrolment,
     Council funding named. PASS.
- **What moved:**
  - **Nothing in the row is wrong.** $18 for a $40 book (55% off), up to 8 books/month, hole
    punches for blind and partially sighted customers, no separate application, phone/mail
    ordering, Automatic Ordering — all confirmed verbatim. Two prior sweeps' habit of "correcting"
    correct rows is worth naming: this one was right.
  - **What was missing is a catchment rule that lives on the *fares* page, not this one, and it
    inverts the programme's role for rural families.** Verbatim: *"Trips from a rural address to
    another rural address are **only** offered through the Taxi coupon program."* For rural-to-
    rural travel the coupons are not an "alternative" to Para Transpo — they are the **only**
    service. The row's framing ("discounted taxi service as an alternative") is the urban story.
  - **Completions, all first-party:** *"Payments are processed on the 1st of the month"* and
    coupons mailed 2–5 business days later; *"please allow two weeks for delivery"* for ordinary
    orders; books contain **$1, $2 and $5 denominations**; **coupons cannot be used to tip** and
    the driver **gives no change**, so a rider must carry cash for the remainder; coupons are
    **non-refundable, not reimbursed if lost or stolen, non-transferable**, and abuse ends
    participation. Participating companies with numbers: **Blue Line 613-238-1111 · Capital Taxi
    613-744-3333 · West-Way 613-727-0101**, with the page's own caveat *"which is subject to
    change"*. Accepted cards for phone orders: **Visa, Mastercard, American Express**; mail orders
    are **cheque or money order only, no cash**, payable to the City of Ottawa.
  - Funding provenance named on the page: *"Council approved funding for these improvements as
    part of the Vehicle-for-Hire Accessibility Fund Report."*
- **Catchment, per municipality:** n/a — single-tier. Effective catchment = wherever a
  participating Ottawa taxi company operates; **rural-to-rural trips are exclusively here.**
- **Dated facts:** none with an expiry. The participating-company list is explicitly volatile
  (*"subject to change"*) — phrase as "as published on 2026-08-22", not as a fixed set.

---

### O006 OC Transpo EquiPass
- **VERDICT:** REJECT as a standalone row — **fold into O023 as the wrong-door interaction**
- **Six tests:** 1 PASS (first-party OC Transpo product). 2 PASS (`/en/fares/reduced-fares/equipass/`
  200, 98,714b, refetched). 3 PASS (City of Ottawa residents). **4 FAIL on the row's own terms** —
  the eligibility test is a federal low-income threshold with **no disability hook whatsoever**,
  and the project's disability-relevance inclusion rule excludes generic low-income programmes.
  5 PASS (equipass@ottawa.ca, 613-560-5000). 6 PASS (2026 thresholds on page).
- **What moved:**
  - **I agree with the finder's own reasoning and am recording the disposition it implies.** The
    register left this at VERIFY-FIRST while its rationale already said *"not a row on its own
    merits"*. It is not. Confirmed: *"The EquiPass is available to people who have a family income
    below the low income threshold"* — income only.
  - **But the reason it is not a row is stronger than the finder had it, and that strength belongs
    in O023.** The finder carried EquiPass only for the soft warning *"The Community pass is a
    better value for you."* The same page's FAQ makes ODSP receipt a **disqualification** — see
    O023. Ship the bar, not the nudge.
  - **The 2026 thresholds are confirmed verbatim and unchanged** from the row: 1 person $25,909 ·
    2 $31,533 · 3 $39,265 · 4 $48,986 · 5 $55,781 · 6 $61,862 · 7+ $67,944. Carry them **inside
    O023**, because a caregiver ruled out of EquiPass by ODSP still needs them for a household
    member who is not on ODSP.
  - **A second exclusion the row never mentions:** Government-Assisted Refugee programme
    recipients over 18 are ineligible while receiving RAP assistance, and *"can apply … after a
    year of their settlement in Canada"*.
- **Catchment, per municipality:** n/a — single-tier.
- **Dated facts:** *"In 2026, the 2024 threshold is used to determine eligibility"* — a standing
  rule that re-points each year; carry the rule, and date the dollar figures to 2026.
- **If REJECT:** the evidence is the page's own eligibility section, which contains no disability
  criterion of any kind. Rejected as a row, **not** as knowledge — every fact above ships inside
  O023, which is where a family meets it.

---

### O194 Ottawa's FLSA designation instrument is O. Reg. 272/25 "Designation of Areas" — City of Ottawa, Area: All
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — a regulation under the French Language Services Act, R.S.O. 1990, c. F.32. PASS.
  2. *URLs* — ⚠ **the register's "LOADED-OK" is a misleading-200.** `ontario.ca/laws/regulation/250272`
     served me a **54,247-byte SPA shell**, byte-identical to `…/930398` except an Imperva session
     token — two different regulations, same bytes, both HTTP 200, both `<title>e-Laws |
     Ontario.ca</title>`. Settled by driving a real browser and reading `document.body.innerText`
     (`read_page` and `get_page_text` both time out on e-Laws: the page never reaches
     `document_idle`; `javascript_tool` works). PASS only via that method.
  3. *Catchment* — **confirmed exactly**: Table item **2**, Column 1 *"City of Ottawa"*, Column 2
     *"All"*. The whole city, no sub-area. PASS.
  4. *In-population* — n/a; this is the legal instrument, not a service.
  5. *Contact* — n/a.
  6. *Current operation* — CURRENT consolidation, *"No amendments."* PASS.
- **What moved:**
  - **The row's operative quote is confirmed verbatim:** *"1. The areas listed in the following
    Table are designated for the purposes of clause 5 (1) (b) of the Act:"* — and Ottawa is item 2.
  - **CURRENCY DATE IS WRONG BY A DAY.** Row: *"e-Laws currency date August 18, 2026"*. Page:
    *"Consolidation period: January 1, 2026 - e-Laws currency date (**August 19, 2026**)"*. Small,
    but it is the field a freshness pass keys on.
  - **THE COMING-INTO-FORCE DATE IS WRONG.** Row: *"the regulation was filed 2025 and came into
    force 2026-01-01"*. The page's own version list shows **two** consolidations: the current one
    (January 1, 2026 →) and a prior one, ***"November 28, 2025 - December 31, 2025"***. The
    regulation has been in force since **2025-11-28**; 2026-01-01 is when the current consolidation
    begins, not when the instrument began. This matters because the addendum's rule — the FLSA's
    own Schedule was repealed 2026-01-01 — is about the *Schedule*, not about when 272/25 started.
  - **A NOT-YET-IN-FORCE PROVISION THE ROW DOES NOT CARRY, AND IT IS THE KIND THAT AGES A ROW
    SILENTLY.** Verbatim: *"Note: On January 1, 2029, items 1, 8, 9, 12, 15 and 24 of the Table to
    section 1 are revoked and the following substituted: (See: O. Reg. 272/25, s. 2 (1))"* and
    *"Note: On January 1, 2029, items 11 and 17 of the Table to section 1 are revoked. (See:
    O. Reg. 272/25, s. 2 (2))"*. **Ottawa is item 2 and is in neither list** — so Ottawa's
    designation is untouched by the 2029 change. That negative is worth carrying explicitly,
    because the next reader who sees "2029 revocations" will otherwise have to re-derive it.
  - The row's tooling note is right and I confirm it from the other side: `get_page_text` on e-Laws
    is useless. It is worse than the row says — **plain `curl` is not merely unhelpful, it is
    actively misleading**, returning a clean 200 with a body that contains no regulation at all.
- **Catchment, per municipality:** n/a — single-tier; Column 2 = "All", i.e. the entire City of
  Ottawa is designated. (For contrast, the same Table gives Hamilton *"All of the City of Hamilton
  as it exists on December 31, 2000"* and Niagara only *"Cities of: Port Colborne and Welland"* —
  Ottawa's "All" is the unusual, unqualified case.)
- **Dated facts:**
  - *"In force since 28 November 2025; the current consolidation runs from 1 January 2026 and is
    current to the e-Laws currency date of 19 August 2026, with no amendments."*
  - *"Scheduled changes take effect 1 January 2029 and **do not** affect Ottawa (item 2)."*
    Reads true both before and after that date.

---

### O282 Ottawa FLSA-designated agencies — the completeness absence is REFUTED BY THE REGULATION ITSELF (Andrew Fleck / CISS)
- **VERDICT:** SHIP-WITH-CORRECTION — **the refutation is right and far too small**
- **Six tests:**
  1. *Entity* — O. Reg. 398/93 *"Designation of Public Service Agencies"* under the FLSA. PASS.
  2. *URLs* — ⚠ **the register's typed URL is the wrong document.** It types
     `ontario.ca/fr/lois/reglement/930398/**v39**` — a **pinned historical version**, not the
     current consolidation. I read the CURRENT consolidation
     (`ontario.ca/laws/regulation/930398`) in a browser. FAIL as typed; PASS after repointing.
  3. *Catchment* — designation is per-agency, not per-area; matched on Ottawa-area agency names.
  4. *In-population* — see the enumeration below.
  5. *Contact* — n/a.
  6. *Current operation* — *"Consolidation period: January 1, 2026 - e-Laws currency date (August
     19, 2026). **Last amendment: 332/25.**"* PASS.
- **What moved:**
  - **THE REFUTATION IS CORRECT AND I CONFIRM IT VERBATIM.** Item 7: *"**Andrew Fleck Child Care
    Services** in respect of the programs carried out on behalf of the Ministry of Children and
    Youth Services."* The operator of CISS (register O046) is designated, and the pass-1 "complete
    set of six" missed it. The operator/brand seam diagnosis is right.
  - **⚠ BUT THE CORRECTION UNDERSTATES ITS OWN CASE BY A FACTOR OF SIX, AND SHIPPING IT AS WRITTEN
    WOULD RE-ASSERT A FALSE COMPLETENESS CLAIM.** Reading the current consolidation, the
    Ottawa-area designated agencies with a real disability or disability-adjacent hook include, at
    minimum — all verbatim item numbers:
    - **6.1** Amethyst Centre Ottawa / Centre Amethyst d'Ottawa (MoH)
    - **7** Andrew Fleck Child Care Services (MCYS) — the finder's addition
    - **8** L'Arche-Ottawa (MCCSS) — in the finder's six
    - **14** Association pour l'intégration sociale d'Ottawa (MCCSS) — in the finder's six
    - **20.2** The Canadian Mental Health Association, Ottawa Branch (MoH)
    - **63.1** **CHEO** (Ministry of Health **and** MCCSS) — see O003, this is decisive
    - **95.1** Counselling and Family Service Ottawa, incl. the **Community Integration Program**
    - **159** Options Bytown Non-Profit Housing Corp of Ottawa-Carleton, *"but only in respect of
      the **Supportive Housing Program**"* (MCSS)
    - **160** Ottawa-Carleton Association for Persons with Developmental Disabilities (OCAPDD),
      *"but only in respect of the community participation services and support, employment
      supports, supported independent living and supported group living settings"* (MCCSS)
    - **161** Ottawa-Carleton Regional Residential Treatment Centre (MCSS)
    - **165** Ottawa Salus Corporation, scoped to community support, residential rehabilitation
      (Fisher, Grove, Crichton), community development (Athlone, Gladstone, MacLaren), transitional
      rehabilitation housing, housing services, forensic supportive housing (MoH)
    - **168** Personal Choice Independent Living / Choix personnel Vie autonome, *"but only in
      respect of **supportive housing services, attendant care services** and case co-ordination
      programs **at the Bronson Avenue site**"* (MoH/LTC)
    - **183** **Service Coordination for Persons with Special Needs** in Ottawa (MCCSS) — this is
      SCS, the agency that runs **DSOER** (see O153), and its designation is **unscoped**
    - **200** Les Sœurs de la charité d'Ottawa — Élisabeth-Bruyère Health Centre, Résidence
      Saint-Louis, Saint-Vincent Hospital (MoH / LTC)
    **Do not ship "the complete set is exactly six plus Andrew Fleck."** Ship the per-row rule the
    addendum asks for: designation is a per-agency field, checked against the current consolidation.
  - **⚠ THE STATUTORY RIGHT AT CISS IS NARROWER THAN THE CORRECTION CLAIMS, AND THE SCOPING CLAUSE
    IS THE REASON.** The correction says *"a francophone family can INSIST on service in French
    from CISS BY STATUTE."* Item 7 designates Andrew Fleck **"in respect of the programs carried
    out on behalf of the Ministry of Children and Youth Services"** — a scoped designation. CISS is
    delivered as the City of Ottawa's Special Needs Resourcing under the child-care envelope
    (Ministry of Education / CWELCC), which is not obviously "on behalf of MCYS". The designation
    is real; whether it reaches *this particular programme* turns on the scoping clause and I
    cannot settle it from the regulation alone. Ship it as *"Andrew Fleck Child Care Services is an
    FLSA-designated agency for its ministry-funded children's programmes"* — a true, checkable
    statement — **not** as an unqualified right at the CISS front desk. Andrew Fleck's own site
    independently offers service in French, so the practical answer is unchanged; the *legal* one
    should not be overstated.
  - **The document is bigger and more churned than either pass says.** Current consolidation:
    **265 numbered items, of which 45 read "Revoked"** (~220 live). The pass-1 figure of *"~215
    numbered items"* came from the pinned v39 and is close by luck, not by method.
- **Catchment, per municipality:** n/a — single-tier; designation attaches to the agency, and
  several attach only to named **sites** (Salus's six named sites; Personal Choice's Bronson Ave
  site; The Ottawa Hospital's **General Campus only**, item 164). Site-level scoping is the trap.
- **Dated facts:** *"Current consolidation from 1 January 2026, current to the e-Laws currency date
  of 19 August 2026; last amendment O. Reg. 332/25."* Because items are revoked and renumbered
  regularly (45 revocations standing), any designation fact must be dated to the consolidation it
  was read from — see O003 for what happens when it is not.

---

### O003 CHEO — Children's Treatment Centre function
- **VERDICT:** SHIP-WITH-CORRECTION — **and it closes the row's own "genuinely unresolved" flag**
- **Six tests:**
  1. *Entity* — CHEO, first-party at cheo.on.ca; designated in its own name in O. Reg. 398/93.
     PASS on two independent backends (Crown regulation + org domain).
  2. *URLs* — `cheo.on.ca/en/about-us/integrated-treatment-centre.aspx` refetched, 200, 40,699b.
     ⚠ the champlainhealthline record (`displayService.aspx?id=211262`) is a **healthline** backend
     (6-digit id); it is the row's only non-CHEO witness for the CTC-West site and is **strong for
     existence and catchment, weak for currency** per the brief. The e-Laws URL as typed is the
     misleading-200 described above. PARTIAL.
  3. *Catchment* — Ottawa + Champlain; CTC function at the Smyth Road campus plus satellites
     including CTC-West Ottawa at WOCRC, 2 MacNeil Court 3rd Floor, Kanata K2L 4H7. PASS.
  4. *In-population* — children's treatment centre, 18 and under, developmental and physical
     disability. PASS.
  5. *Contact* — CHEO Access Team 613-737-2757 / 1-866-391-2914. PASS.
  6. *Current operation* — Integrated Treatment Centre groundbreaking 2025-04-24. PASS.
- **What moved:**
  - **⚠ THE ROW'S QUOTED ITEM IS REVOKED, AND THE ROW PRESENTS IT AS LIVE LAW.** The row quotes
    *"O. Reg. 398/93 s.1, item 162 (quoted verbatim, condensed): 'Ottawa Children's Treatment
    Centre à l'égard des programmes...'"*. In the **current** consolidation, item 162 reads, in
    full: ***"162. Revoked: O. Reg. 551/22, s. 1 (3)."*** The finder read the pinned French
    version **v39**, where the item still stands. This is the same defect as O282 and it is the
    more damaging instance, because the row builds a legal conclusion on it.
  - **AND THE ROW'S "GENUINELY UNRESOLVED" LEGAL QUESTION IS RESOLVED — by a third answer neither
    branch anticipated.** The row asks whether the designation *"transferred to CHEO by operation
    of the amalgamation, or lapsed with OCTC's dissolution and needs fresh designation … a legal
    question this sweep cannot settle."* Neither. **CHEO is separately and currently designated in
    its own name**, item **63.1**: *"CHEO in respect of the programs carried out on behalf of the
    Ministry of Health and the Ministry of Children, Community and Social Services."* OCTC's own
    item was expressly revoked in 2022; CHEO's stands, and it covers **both** ministries — which is
    exactly the pair a CTC function sits across. **The French-language right at CHEO, including its
    CTC function, is intact and needs no inference.** Remove the unresolved flag.
  - The row's naming decision is unaffected and I agree with it: write `ctc_name` as **CHEO**, carry
    *"Ottawa Children's Treatment Centre (OCTC)"* as a **legacy alias** — older referral letters and
    families still say OCTC. The revocation of item 162 is additional evidence for that framing: the
    legal name is gone, the colloquial one is not.
  - **A caution the row should carry:** the site list is explicitly volatile — the Integrated
    Treatment Centre is a six-storey build at 401 Smyth Rd, and satellite sites will move into it.
- **Catchment, per municipality:** n/a — single-tier for Ottawa, but the CTC catchment is
  **Champlain-wide**, which reaches beyond the City (Renfrew, Cornwall). Do not state it as
  "Ottawa" alone.
- **Dated facts:** ITC groundbreaking **2025-04-24** — past, phrase as *"under construction since
  April 2025"*, not as an opening. OCTC's amalgamation into CHEO **2016-10-01** — past, settled.
  Item 162 revocation — by O. Reg. 551/22, i.e. **2022**, four years before this row was written.

---

### O153 DSOER's Ottawa phone line — 613-748-5899 must not ship
- **VERDICT:** SHIP-WITH-CORRECTION — **the negative holds; the reason given for it does not**
- **Six tests:**
  1. *Entity* — Developmental Services Ontario Eastern Region, operated by Service Coordination
     Support (SCS). Two independent backends: SCS's own domain, and **O. Reg. 398/93 item 183**
     (*"Service Coordination for Persons with Special Needs … in Ottawa"*, MCCSS, unscoped). PASS.
  2. *URLs* — `scsonline.ca/services/dsoer/` refetched, 200, 19,923b, real body. ⚠ note the
     register's second URL is `champlainhealthline.ca/mobile/displayservice.aspx?id=212436` — the
     **healthline** backend, and it is the source of the disputed number. PASS.
  3. *Catchment* — first-party, verbatim: *"The Eastern Region includes Ottawa; the United Counties
     of Stormont, Dundas and Glengarry; the United Counties of Prescott and Russell; and Renfrew
     County."* PASS.
  4. *In-population* — verbatim: *"You live in the Eastern Region, have a developmental disability,
     and are 18 years old."* PASS.
  5. *Contact* — see below. PASS after correction.
  6. *Current operation* — live page, active online referral form, Strategic Plan 2023-2028. PASS.
- **What moved:**
  - **THE NEGATIVE IS CONFIRMED FIRST-PARTY.** I searched every phone number on SCS's own DSOER
    page. **613-748-5899 does not appear.** The numbers that do: **1-855-376-3737** (DSOER
    telephone), **1-855-858-3737** (DSOER fax), **admin@dsoer.ca**. Do not ship 613-748-5899.
  - **⚠ BUT THE ROW'S STATED REASON IS FALSE, AND IT IS FALSE IN A WAY THAT WOULD MISLEAD THE NEXT
    READER.** Row, twice: *"scsonline.ca's own DSOER page **states** there is NO separate Ottawa
    local line beyond the 1-855 number."* The page states nothing of the kind. What it publishes,
    in the same footer block, is SCS's **own local Ottawa contact**: *"Service Coordination
    Support/Soutien (SCS), **507 - 1400 boul. St. Laurent Blvd., Ottawa, ON, K1K 4H4**. Main office
    phone number/Numéro de téléphone du bureau principal: **613-748-1788**. Fax: **613-748-1018**.
    admin@scsonline.ca"*. So a local Ottawa line exists — it is 613-748-1788 — and **it sits in the
    same 613-748 exchange as the disputed 613-748-5899**, which makes the directory's number look
    like a real retired SCS line rather than an invention. The correct row is: *DSOER intake is
    1-855-376-3737; SCS's Ottawa main office is 613-748-1788; 613-748-5899 has no first-party
    support and must not be published as an intake number.* Absence of a number is not a statement
    that no number exists — the row asserted a source said something it does not say.
  - **Corroboration collapses to one backend on the disputed side.** The champlainhealthline record
    (id 212436, 6-digit → healthline) and the cneo-nceo record (211 family, 8-digit) are *different*
    backends, so the finder's "two directories" is technically two — but neither is the operator,
    and the operator contradicts both by omission. The row's reasoning (directory strong for
    existence, weak for detail) is right.
  - **Completions worth shipping, all first-party and none in the row** — this is the DSO front door
    and the row carries only a phone number: eligibility documents are *"a psychological assessment
    or report signed by a psychologist or psychological associate registered with the College of
    Psychologists of Ontario"*, proof of age, proof of Ontario residency; **you can start at 16 but
    can only access services at 18**; the assessment is **two meetings of about three hours each**
    and *"you will need to have at least 2 people who know you well … with you at the meetings"*;
    and the expectation-setting sentence a family most needs, verbatim: *"DSOER manages the
    application process and the registry … but **does not deliver these services**. The completion
    of the application package does not guarantee access or the start of services."* Cost: free.
    Online referral: `scsonline.ca/en/intake/application-dsoer/`.
  - **Francophone axis:** SCS is FLSA-designated (item 183, unscoped), and the site runs a genuine
    French version — *"Official Translation to French"* distinguished from a Google Translate
    widget on the same page. The DSO front door is a real parallel-language service, not a
    translated page.
- **Catchment, per municipality:** n/a — single-tier for Ottawa; the DSOER region is **larger than
  the city** (SD&G, Prescott-Russell, Renfrew). A row that says "DSOER = Ottawa" is wrong.
- **Dated facts:** none with an expiry. Strategic Plan 2023-2028 is a currency signal only.
- **Phone ledger:** 613-748-5899 → *do not publish*; 613-748-1788 (SCS main office) and
  1-855-376-3737 (DSOER intake) → `notes/phone_ledger.md`, both first-party.

---

### O184 MCCSS Eastern Regional Office postal code — K1S 3H8 (347 Preston) vs K1S 2T7 (351 Preston)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — a ministry regional office. PASS.
  2. *URLs* — `ontario.ca/page/regional-offices-ministry-children-community-and-social-services`
     refetched, 200, 104,950b, real body. The `211central.ca/record/72359463/` side is the **211
     backend (8-digit id)** and was not reloaded by me — 211 is not a discovery instrument per the
     owner's 2026-08-21 decision, and it is the *only* witness for the 351 Preston / K1S 2T7 half.
     PARTIAL.
  3. *Catchment* — ontario.ca lists the area served: **Cornwall, Durham, Hastings, Kawartha Lakes,
     Kingston, Lanark, Leeds & Grenville, Lennox & Addington, Northumberland, Ottawa, Peterborough,
     Prescott & Russell, Renfrew.** PASS, and much wider than "Ottawa".
  4. *In-population* — this office administers **SSAH and ACSD**, both core in-population. PASS.
  5. *Contact* — confirmed and **completed**, see below. PASS.
  6. *Current operation* — live government page. PASS.
- **What moved:**
  - **THE 347 PRESTON / K1S 3H8 SIDE IS CONFIRMED FIRST-PARTY, VERBATIM**, with two contact details
    the row does not carry: *"**347 Preston Street, 3rd floor**, Ottawa, Ontario **K1S 3H8** · Tel:
    **613-234-1188** · **SSAH / ACSD Fax: 613-787-5284** · Toll-free: **1-800-267-5111**"*. The
    SSAH/ACSD fax is the operational number — those programmes are filed on paper — and it was
    missing.
  - **THE 351 PRESTON / K1S 2T7 SIDE IS NOT CORROBORATED FIRST-PARTY AND RESTS ON ONE BACKEND.**
    The v2 resolution asserts *"K1S 2T7 = 351 Preston St, the ODSP Ottawa income-support office
    (O162) … DIFFERENT BUILDINGS, one shared switchboard (613-234-1188)."* Its only evidence is a
    211-family record. The ontario.ca social-assistance office locator returned **404** to me
    (`/locations/socialassistance/searchresult?q=Ottawa`), so I could not confirm the ODSP address
    from the province's own surface this pass. **Ship the MCCSS half; hold the ODSP half at
    `low` until it is confirmed on the ODSP side.** Per the brief, `low` on a required item does
    not ship — and this is precisely the "two addresses read as one" claim that needs both sides.
  - **THE NAME IS WRONG.** Row: *"MCCSS **Eastern** Regional Office"*. Ontario.ca's own heading is
    ***"East region"***, and the Ottawa office is one of **three** offices under it (347 Preston
    Ottawa; 33 King Street W, 4th Floor, Oshawa L1J 1A1; 11 Beechgrove Lane, Kingston). A caregiver
    told "the Eastern Regional Office" and given one address may be sent to the wrong one of three.
  - **An oddity in the source worth recording rather than smoothing:** ontario.ca publishes the
    **same** Tel 613-234-1188 and toll-free 1-800-267-5111 against **both** the Ottawa and Oshawa
    blocks. Either it is a genuine shared switchboard (which is what the v2 note assumed) or it is a
    publishing error on the province's page. Do not present it as a settled fact either way.
- **Catchment, per municipality:** n/a — single-tier; the office's own area served spans 13 named
  areas across eastern Ontario, so this is **not** an Ottawa-only body.
- **Dated facts:** none.

---

### O131 Funerals — separate application door under EHSS/OW
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1 PASS (City of Ottawa programme). 2 PASS — ⚠ **ottawa.ca is unreadable to any
  headless client**: full-browser-header `curl` returns a **1,049-byte Incapsula JS challenge at
  HTTP 200**, and `r.jina.ai` now returns **403**. Read by driving a real browser. 3 PASS. 4 PASS
  (gate is assistance status, not diagnosis — an ODSP/ACSD household qualifies). 5 PASS. 6 PASS.
- **What moved:**
  - **The single most useful fact is confirmed and must lead the row:** *"Apply to the City
    **before signing a contract** with a service provider (funeral home, mosque or cemetery)"*, and
    *"If a death occurs after hours, on a weekend or holiday, you must inform the service provider
    that you plan to apply for financial help from the City's Social Services."* Sign first and the
    door closes.
  - **THE 3-1-1 PATH IN THE ROW IS INCOMPLETE AND WOULD MISDIAL.** Row: *"Call 3-1-1 -> 4
    (Community and Social Services) -> 3 (Ontario Works)"*. First-party: *"Call 3-1-1 **Monday to
    Friday from 8:30 am to 4 pm** · **Language (1 for English, 2 for French)** · Select 4 for
    Community and Social Services · Select 3 for Ontario Works."* The language selection comes
    **first** and the row omits it, along with the service hours. On a bilingual city's phone tree
    that first prompt is not decoration.
  - **A MEANS TEST THE ROW DOES NOT CARRY, AND IT REACHES THE SURVIVING SPOUSE.** Verbatim: *"To
    determine eligibility, a case worker will consider the financial situation of **the deceased
    person and his/her spouse** at the time of death. This includes, for example, assets, income,
    **RRSPs and life insurance**."* A surviving spouse with an RRSP can disqualify the claim.
  - **THE PROOF-OF-DEATH RULE IS STATED WRONGLY IN THE ROW.** Row: *"City recovers costs from
    estate, withholds Proof of Death Certificate up to 6 months."* First-party: *"The City is
    entitled to recover the costs **from all sources available from the deceased person**. The
    'Proof of Death Certificate' is only released **after the recovery process is complete. This
    can take up to six months.**"* Two corrections: recovery is not limited to the estate, and six
    months is a ceiling on a variable process, not a fixed withholding period.
  - **A workaround the City itself publishes and the row omits** — and it is the practical answer
    to the six-month wait: the funeral home, mosque or cemetery documentation *"can be used ... for
    service cancelations (e.g.: phone, Internet) while you wait for the 'Proof of Death
    Certificate'."*
  - Eligibility confirmed verbatim: *"At the time of death, the deceased must have been: A resident
    of the city of Ottawa **and** Getting Ontario Works or the Ontario Disability Support Program
    (ODSP) **or** Low income and eligible or receiving Essential Health and Social Supports."*
    Invoices within 30 days of application confirmed. **No dollar figure is published** ✓ — the
    row is right that Ottawa does not publish the provincial $2,250 guideline.
  - Contact confirmed: 3-1-1; *"Outside of Ontario: 1-866-261-9799"*; *"D/deaf … Bell Relay 7-1-1
    or Canada Video Relay Service"* (the TTY route was missing from the row).
- **Catchment, per municipality:** n/a — single-tier; residency of the **deceased** at time of
  death, not of the applicant. The row says "resident of the city of Ottawa at time of death" ✓,
  which is the right way round and worth keeping explicit.
- **Dated facts:** *"Invoices must be received within 30 days of application (including burial if
  it has not occurred)"* — a rolling clock, not a fixed date. Six-month recovery ceiling likewise.

---

### O144 City of Ottawa — Residential Services Homes (Domiciliary Hostels) subsidy
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1 PASS. 2 PASS via browser (Incapsula, as above); the register's own URL list
  already records one page that *"LOADED 200 but the home-list section did NOT render through the
  proxy — NOT a verified absence"*, which is the right instinct. 3 PASS. 4 PASS — squarely
  in-population. 5 **the row is wrong**, see below. 6 PASS (live dollar figures).
- **What moved:**
  - **⚠ "NO PROGRAM-SPECIFIC DIRECT LINE FOUND" IS FALSE, AND THIS IS THE ROW'S BIGGEST DEFECT.**
    Row contact: *"3-1-1 / ServiceOttawa; no program-specific direct line found."* The City's own
    page publishes a full programme contact block: ***"Call 613-580-2424 ext. 26586 · Email
    CommunitySupports@ottawa.ca"***, and for submitting the application: ***"Community Supports,
    370 Catherine Street, 3rd floor, Ottawa ON K1R 5T5 · Fax 613-580-2790"***. A family sent to
    3-1-1 for a specialised residential subsidy will be bounced.
  - **THE APPLICATION IS TWO PARTS AND ONE OF THEM IS NOT THE FAMILY'S TO COMPLETE.** Verbatim:
    *"Complete **Part 1 – Applicant Information** … Ask a **health care professional such as a
    doctor, nurse or social worker** to complete **Part 2 – Health Information** … Submit both
    parts of the application form to Community Supports."* Also, quietly: *"(To change language
    preference, **modify your computer settings**)"* — the form's French version is not a link, it
    follows the browser locale. In a designated bilingual city that is a real francophone-access
    defect worth recording.
  - **All the row's money figures are confirmed verbatim** — assets under **$40,000**, current net
    monthly income under **$2101.07** *"(subject to change)"*, *"Couples are treated as separate
    applicants regardless of their choice of living situation"*, and *"Residents who qualify for a
    subsidy must contribute their monthly income to board and lodging costs **less $149 for
    personal needs**."* One wording correction: the row says *"OW and ODSP **recipients** are
    DEEMED FINANCIALLY ELIGIBLE"*; the page says *"Persons who are **eligible for** Ontario Works
    or the Ontario Disability Support Program (ODSP) are deemed financially eligible"* — eligible
    for, not in receipt of, which is broader and helps a family mid-application.
  - **Two eligibility conditions missing from the row, one of them a hard bar:**
    *"Have an **immigration status in Canada other than visitor, student, temporary work visa or
    sponsored immigrant**"*, and *"demonstrate they have **applied for all available income**"*.
  - **The hard mobility exclusion is confirmed verbatim** and the row states it correctly: *"Be
    able to walk and change position or use an assistive device to move and change position
    independently."* Also confirmed: safe non-violent behaviour in a group setting, medication and
    treatment compliance, responsible substance use *"and if applicable, be compliant with a
    prescribed addiction treatment program"*, and independent finances **or** Power of Attorney for
    Finance / Public Guardian and Trustee / *"consent to have money managed by the Operator"*.
  - **Appeal right confirmed but with no window**: *"If you do not qualify for a subsidy, we will
    contact you and give you the reasons why. If you disagree with this decision, you may appeal
    the decision."* No deadline is published — say so rather than implying one.
  - Services confirmed: furnished rooms (*"most are shared accommodation"*), **24-hour urgent
    response**, medication management, meals and snacks, housekeeping and personal laundry, social
    and recreational activities. Placement mechanism confirmed verbatim (*"matching the resident's
    unique profile to the services/features offered within the database of residential services
    homes"*).
- **Catchment, per municipality:** n/a — single-tier; *"Be a resident of the City of Ottawa"* is an
  eligibility condition. The five/six zones in the row are a home-distribution fact, not a
  catchment restriction on the applicant.
- **Dated facts:**
  - **⚠ EDGEWOOD CARE CENTRE — this is one of the two live dated instances the verifier brief names,
    and today is 2026-08-22.** Phrasing that survives its date: *"Edgewood Care Centre is
    **currently operating and is scheduled to close on 30 September 2026**, taking roughly 100 beds
    out of this network."* **Not** "Edgewood has closed" and **not** "beds have left the network".
    Before 30 September a family can still be placed there; after it, the row must be re-read.
  - *"asset limit $40,000 and net monthly income $2,101.07, **as published on 2026-08-22 and marked
    'subject to change' by the City**"*.
  - The 2005-era $41.86/day per-diem is correctly excluded by the row; do not reintroduce it.

---

### O032 City of Ottawa — Inclusive Recreation (specialized programs and services)
- **VERDICT:** SHIP-WITH-CORRECTION — **the row is substantially right, which is worth saying**
- **Six tests:** 1 PASS. 2 PASS with a note: the row types two different paths and **both are
  live** — `/recreation-and-parks/register-courses-and-camps/inclusive-recreation` **302s to**
  `…/register-courses-and-camps/inclusive-recreation/specialized-programs-and-services`, while
  `…/inclusive-recreation-and-accessible-places/specialized-programs-and-services` serves the same
  content on its own path. ⚠ `…/inclusive-recreation-and-accessible-places/inclusive-recreation`
  is a **404** — do not type it. 3 PASS. 4 PASS. 5 PARTIAL, see below. 6 PASS.
- **What moved:**
  - **The structured grid is confirmed exactly as the row has it** — four needs types
    (**Developmental · Cognitive · Therapeutic · Medically fragile or technology dependent**) crossed
    against three age bands (**Adult 18+ · Youth approximate ages 13 to 17 · Child ages 5 to 12**),
    and every named programme the row lists is on the page today: **Variety Adult Day Program ·
    Acquired Brain Injury · Summer Plus camp · Rock, Rattle and Roll · Social recreation camps ·
    Inclusive private swim lessons · Spirit · Inclusive swim colours yellow / coral**. The row was
    accurate; I am recording that explicitly because this pass's default expectation is movement.
  - **The registration split is sharper than the row states, and it is per-programme per-age-band.**
    Verbatim from the grid: **Variety Adult Day Program → "Contact"** · **Acquired Brain Injury →
    "Contact"** · **Spirit (Youth) → "Contact"** but **Spirit (Child) → "Referral by the Children's
    Hospital of Eastern Ontario"** · **Inclusive private swim lessons → "Register Ottawa to view.
    Contact for intake before registering."** · everything else → Register Ottawa. So the CHEO
    referral is not a general rule, it attaches to **Spirit for children only**.
  - **TWO SUPPORT SERVICES THE ROW OMITS ENTIRELY, AND THEY ARE THE PART A CAREGIVER NEEDS FIRST.**
    **Shared Care** — *"A one-to-one program that provides individual integration support to
    children with disabilities, helping them to successfully take part in their chosen camps.
    During the summer months, each person is eligible for **up to two weeks of support** … Shared
    Care is available on a **first-come, first-served** basis, so we recommend registering for
    Shared Care **soon after registering for a summer camp or PA Day-camp**. Please complete an
    **intake assessment well before the start date**."* Three separate operational constraints, all
    absent from the row. And **Inclusive Mentor support** — for children who *"may not need full
    one-to-one support but can benefit from adaptations"*, delivered as training and coaching to
    programme staff rather than to the child.
  - **The row's contact block could not be confirmed on the page.** The four district extensions
    (East x29300, Central x29292, South x28482, West x41226) and
    `RCFSAccessibilityServices@ottawa.ca` appear **nowhere** in the page text — the page routes to a
    generic "Contact us" link. The extensions may well be right but they are not evidenced by the
    URL the row cites; mark contact `medium` and re-source it, per the brief's read-the-label rule.
- **Catchment, per municipality:** n/a — single-tier; city-wide, delivered at named facilities.
- **Dated facts:** none dated on the page — the row's *"no visible 'last updated' date"* is
  correct and honest. Programme names are seasonal (*"Social and recreational offerings change
  frequently"*), so date the programme list to the read, not to the row.

---

### O046 Children's Inclusion Support Services (CISS) — Andrew Fleck Children's Services
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1 PASS on two independent backends — Andrew Fleck's own domain **and O. Reg.
  398/93 item 7** (see O282), which is a Crown instrument, not a directory. 2 PASS
  (`afchildrensservices.ca/childrens-inclusion-support-services/` refetched, 200, 22,823b; the
  ottawa.ca side via browser). 3 PASS. 4 PASS. 5 **the row publishes three numbers with no roles**,
  see below. 6 PASS (*"2026 - All Rights Reserved. © Andrew Fleck Children's Services"*).
- **What moved:**
  - **⚠ THE THREE CONTACTS ARE NOT INTERCHANGEABLE AND THE ROW STRIPS THE LABELS OFF THEM.** Row:
    *"Ginette Bedard 613-736-1913 ext. 231; Meghan Scott ext. 284; Tara Matte ext. 229."* The
    operator's own page is a three-column table with headings: **Intake** → *Ginette Bédard,
    613-736-1913 ext. 231, **intake-ciss@afchildrensservices.ca*** · **Training & Resources** →
    *Meghan Scott, ext. 284, ciss-sije@afchildrensservices.ca* · **Director** → *Tara Matte, ext.
    229, tmatte@afchildrensservices.ca*. A caregiver given three equal-looking numbers has a
    two-in-three chance of reaching training or the executive. **Ship Ginette Bédard / ext. 231 /
    intake-ciss@ as the intake route**, the rest as secondary. This is the exact defect the brief
    describes with the patient-relations line.
  - **THE PUBLIC BRAND IS NOT "CISS" AND THE ROW WOULD BE UNSEARCHABLE.** First-party: *"The
    **ACCESS Inclusion** website and **Inclusion Ottawa** social media pages … Here is the link
    **www.cissnewletter.ca** to view our newsletter. Follow **Inclusion Ottawa** on Facebook and
    Instagram."* Carry ACCESS Inclusion and Inclusion Ottawa as aliases. (The newsletter domain is
    misspelled on their own site — `cissnewletter.ca`, one 's' short of "newsletter"; type it as
    published or it will not resolve.)
  - **A FAMILY-FACING RESOURCE THE ROW MISSES COMPLETELY.** Verbatim: *"Access to a comprehensive
    **Resource Library** which includes materials, books, book kits, **disability awareness kits**
    as well as **toys, equipment and other resources** … available to child care programs **and
    parents/guardians**."* The row frames CISS as *"not a family application"* — true for the
    service, false for the library, which families may use directly.
  - Team composition confirmed and it names a role the row does not: Intake Coordinator, Resource
    Consultants, Resource Consultant Team Leaders, **Behaviour Consultants**, Inclusion
    Facilitators. Enhanced Staff Support Funding confirmed verbatim, and its purpose sharpened —
    *"to hire a **program assistant**"*, paid to the child care programme, not the family ✓.
  - Address confirmed verbatim: **700 Industrial Avenue, Suite 600, Ottawa, Ontario K1G 0Y9**;
    general mailbox `ciss@afchildrensservices.ca`.
  - **Age ceiling still unconfirmed** — the row's own caveat is correct. The operator's site states
    no numeric age cap; only the City's search-indexed description says *"0 to 12 years of age"*.
    Keep at `medium` and note that the linked provincial row `prog_special_needs_resourcing`
    already carries `age_max 12`, so the two are at least consistent.
  - **Francophone:** the operator's site carries an `fr` toggle, and Andrew Fleck is FLSA-designated
    at item 7 — but the designation is scoped to *"programs carried out on behalf of the Ministry
    of Children and Youth Services"*, which is not plainly this Ministry-of-Education-funded
    programme. See O282; ship the practical bilingual fact, not an unqualified statutory right.
- **Catchment, per municipality:** n/a — single-tier; *"licensed child care programs … within the
  City of Ottawa, city-wide, English and French"* ✓.
- **Dated facts:** none with an expiry. `article:modified_time` 2026-08-21 on the operator page,
  refetched clean 2026-08-22.

---

### O108 Community Legal Services of Ottawa (CLSO)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1 PASS (own domain `clsottawa.ca` + *"Funded by Legal Aid Ontario"* on every page
  — a Crown-agency funder, so two independent backends). 2 PASS — the register types **no URLs at
  all** (`urls: not stated`); I supply and verify them: `clsottawa.ca/` 200 9,190b ·
  `/contact-us/` 200 8,565b · `/about-us/financial-eligibility/` 200 8,619b. 3 PASS. 4 PASS.
  5 PASS after completion. 6 PASS — news item **dated 7 August 2026** (AGM), two weeks old.
- **What moved:**
  - **⚠ THE ROW'S HEADLINE ELIGIBILITY QUOTE IS NOT WHAT THE CLINIC SAYS, AND THE DIFFERENCE COSTS
    PEOPLE SERVICE.** Row, in quotation marks: *"People on Ontario Works or ODSP are automatically
    eligible for services."* First-party, verbatim: *"If your main source of income is one of the
    following, then you **automatically qualify financially** for our service: Ontario Works (OW) ·
    Ontario Disability Support Program (ODSP) · **Old Age Security Pension with Guaranteed Income
    Supplement** · **War Veterans' Allowance** · **Canada Pension Plan** · **Workplace Safety and
    Insurance Board (WSIB) benefits**."* Two corrections. (a) It is **financial** qualification,
    not eligibility for services — the clinic still has to take the matter type. (b) The list is
    **six** income sources, not two, and **CPP and WSIB are on it** — so a caregiver on CPP-D, or a
    parent injured at work, qualifies automatically and would have been told by our row that they
    did not.
  - **The income thresholds are published and the row carries none:** *"a single person with no
    children could have an income up to **$22,720 per year**. A single parent with two children
    could have a family income up to **$39,352 per year."* Plus the door the row also misses: *"we
    may be able to provide **some summary advice even if your income is higher than our limits**,
    so call us."*
  - **THE HOURS CONTAIN A HALF-DAY THAT WILL WASTE A TRIP.** All three sites: *"Monday-Wednesday:
    8:30 - 12:00 and 1:00 - 4:30 · **Thursday: 8:30 - 12:00** · Friday: 8:30 - 12:00 and 1:00 -
    4:30."* Thursday afternoon is closed. And access is by appointment: *"Please call one of our
    three locations to **make an appointment** to discuss your legal issue."*
  - **Addresses confirmed and completed with postal codes and a shared fax:**
    **South/Sud** — 1355 Bank Street, Suite 406, Ottawa **K1H 8K7** ·
    **Downtown/Centre-ville** — 1 Nicholas Street, Suite 422, Ottawa **K1N 7B7** ·
    **West/Ouest** — 1299 Richmond Road, Ottawa **K2B 7Y4**.
    All three: Tel **613-733-0140**, **Fax 613-733-0401**.
  - **The organisation's legal name has an "of" in it** — *"Community Legal Services **of** Ottawa /
    Services juridiques communautaires d'Ottawa"*. The row and the finder's grep both used
    "Community Legal Services Ottawa"; the grep happened to be right that we carry no Ottawa clinic
    (we carry seven others, all in Peel/Toronto/Halton), but the name should ship as published.
  - **Two named programmes the row omits**, both listed under "How We Can Help": **Connecting
    Ottawa** and **Tenant Duty Counsel**. Plus *"Affidavits and Legal Forms"*.
  - **The site distinguishes services from information, and that distinction settles O111's second
    limb.** Services: Employment and Work · Health and Disability · Housing Law · Immigration Law ·
    Income Assistance · Refugee Law · Tribunals and Courts. **Criminal Law appears only under
    "Legal Information"**, i.e. self-help material, not representation. So neither ARCH nor CLSO
    provides criminal defence for an accused person with a disability in Ottawa.
  - **Francophone and language access, first-party:** the whole site is bilingual, *"French Language
    Rights"* is a published legal-information topic, and *"Telephone interpretation available in
    **over 200 languages**. Call us, tell us your language and we will get an interpreter on the
    phone."*
- **Catchment, per municipality:** n/a — single-tier. Row's *"generally, only accept clients who
  live in or around Ottawa"* is consistent with the clinic model; the site's own phrasing is *"free
  legal services for persons with low income, **living in Ottawa**."*
- **Dated facts:** AGM news item **7 August 2026**; an IFHP-cuts statement **1 May 2026**. Both
  past, both currency evidence only.

---

### O111 ARCH Disability Law Centre has no Ottawa branch
- **VERDICT:** ABSENCE — confirmed — **but it must ship as EDIT `loc_arch` as well**
- **Six tests:** 1 PASS. 2 ⚠ the register types **no URLs**; `archdisabilitylaw.ca/contact-us/` is a
  **404** and `/contact/` is the live path (200, 11,026b) — the child page moved, exactly the
  failure mode test 2 exists for. 3 PASS (province-wide). 4 PASS. 5 PASS after completion. 6 PASS.
- **What moved:**
  - **THE ABSENCE IS CONFIRMED FIRST-PARTY AT ITS GRAIN.** Grain: *an ARCH office or branch located
    in Ottawa*. Method: ARCH's own Contact page, loaded and read in full. It names exactly one
    location: *"ARCH Disability Law Centre is located at **55 University Avenue, Toronto, Ontario,
    M5J 2H7**. Our office is on the **15th floor**."* No Ottawa address, no second office. This is
    a first-party statement of the org's own footprint, not a fetch-only "not found".
  - **AND IT IS CORRECTLY NOT "NO HELP AVAILABLE"** — ARCH's own page tells an Ottawa caller to
    *"Find your local community legal clinic"*, which is CLSO (O108). The row's framing is right.
  - **⚠ BUT THE ROW SHOULD NOT SHIP AS "A CONFIRMATION ONLY, NO EDIT NEEDED" — `loc_arch` IS
    MISSING THE FACT THAT DECIDES WHETHER THE PHONE IS ANSWERED.** `loc_arch` says *"free summary
    legal advice by phone"* with no hours. First-party, verbatim: ***"ARCH's telephone summary
    advice and referral service is closed between 1:00 PM and 2:00 PM each day, and ALL DAY ON
    MONDAYS."*** An Ottawa caregiver who is told "call ARCH" and calls on a Monday reaches nothing,
    all day. Office hours are 9:00 AM–5:00 PM Monday to Friday — so the office is open on Mondays
    and the advice line is not, which is precisely the kind of distinction no link check catches.
  - **`loc_arch` carries one phone number; ARCH publishes six**, including the two that matter most
    for this population: Telephone **416-482-8255** · Toll-free **1-866-482-2724** (the one we
    carry) · **TTY 416-482-1254** · **TTY toll-free 1-866-482-2728** · Fax 416-482-2981 · Fax
    toll-free 1-866-881-2723.
  - **An accommodation route we do not carry:** *"If you are seeking legal information from ARCH,
    and **cannot contact us via telephone due to disability-related reasons**, we can be contacted
    via email … Please include both your first and last name."*
  - **An after-hours fallback we do not carry:** *"If you are calling when our office is closed and
    you require **urgent** legal advice, you may access the Law Society Referral Service … **at
    1-855-947-5255** or 416-947-5255 (within the GTA)."*
  - **The second limb of the row — no criminal-defence service — is confirmed from ARCH's own nav.**
    Services: Legal Advice · For Lawyers & Paralegals · Law Reform · Legal Education · Test Case
    Litigation. Areas of Law: Accessibility Laws · Attendant Services · Education · Transportation ·
    Human Rights · Accommodation in the Workplace · Decision-Making Rights · Medical Assistance in
    Dying · Other. **No criminal law anywhere.** ✓
  - ARCH's site is fully bilingual (English / Français), so the francophone axis is served
    province-wide even without an Ottawa office.
- **Catchment, per municipality:** n/a — province-wide telephone service; the only physical
  location is in Toronto and is **wheelchair-accessible via a rear entrance on Orillia Street**,
  which ARCH publishes because *"due to bike lanes on University Avenue"* Wheel-Trans cannot use the
  front. ARCH also runs a scent-free policy for office and events.
- **Dated facts:** none.

---

### O170 Tamir (Tamir Foundation)
- **VERDICT:** SHIP-THIN — real, first-party confirmed, **but its own dated artifacts are stale**
- **Six tests:** 1 PASS. 2 **the finder's gap is now closed**: `tamir.ca` 200 (26,781b) and
  `/applying-for-services` 200 (13,900b), both loaded by me. Note the register's own warning was
  right — `tamirfoundation.ca` is a DNS failure and was a guessed name. 3 PASS. 4 PASS. 5 PASS
  after correction. 6 **WEAK**, see below.
- **What moved:**
  - **⚠ THE SINGLE MOST IMPORTANT FACT ON THE PAGE IS A FRANCOPHONE ROUTING RULE, AND NEITHER PASS
    FOUND IT.** Tamir's own site, verbatim, in French, in its site-wide footer:
    ***"Tamir fournit des services en anglais. Pour recevoir des services en français, veuillez
    communiquer avec l'Association pour l'intégration sociale d'Ottawa (AISO) au 613-744-2241
    #211, ou envoyez un courriel à reception@aiso.org."*** — *Tamir provides services in English.
    To receive services in French, contact AISO.* This is a developmental-services agency in a
    fully FLSA-designated city **declaring itself English-only and naming its francophone
    counterpart**. It is consistent with the regulation: Tamir is **not** in O. Reg. 398/93's
    Ottawa list, and **AISO is, at item 14**. This is the parallel-service-system structure the
    Ottawa addendum describes, evidenced on one page, and it is directly actionable for a
    francophone family.
  - **ADDRESS COMPLETED AND NOW FIRST-PARTY.** Row: *"11 Nadolny Sachs Pvt, Ottawa ON K2A 1R9
    (address per WebSearch aggregation, not first-party re-confirmed)."* First-party: **"Tamir, 11
    Nadolny Sachs Private, **Suite # 218**, Ottawa, ON, K2A 1R9 · Telephone: 613-725-3519 · Email:
    **admin@tamir.ca**."* The suite number and the email were missing; the phone is confirmed and
    also appears as *"General Inquiries: 613-725-3519"* on every page.
  - **The DSOER route is confirmed verbatim and is stricter than the row's paraphrase:** *"funded
    primarily by the Ontario Ministry of Children Community and Social Services and **all
    applications for residential or day services supported by the Ministry must be made first
    through Developmental Services Ontario Eastern Region (DSOER)**, the central point of access
    for all provincially funded developmental service supports in the Ottawa area."*
  - **A SECOND DOOR THE ROW DOES NOT CARRY, AND IT IS A PASSPORT/SSAH SPEND DESTINATION.**
    *"**Purchased Services** — Tamir is available to work with families who are interested in
    **purchasing** services for their family member. For more information on this process, please
    call 613-725-3519."* The row only says *"some fees may apply for individuals not fully
    funded"*, which reads as an incidental co-payment rather than a standing private-pay stream a
    family can direct Passport money into without going through DSOER's registry wait.
  - **⚠ CURRENCY IS THE REASON THIS IS THIN, NOT SHIP.** The site is live and 200, but its own
    dated artifacts are old: the homepage's *"What's New at Tamir?"* leads with *"Our **Winter
    2025** Newsletter is now available!"*, and the footer reads ***"©2022, Tamir. All Rights
    Reserved."*** The register already flagged a 2021-22 annual report. Three independent stale
    stamps on a live site is a pattern, not a quirk. The org plainly exists and the contact details
    are internally consistent; what is unproven is that the **programme detail** is current. Ship
    the entity and the routing; do not ship programme specifics without a dated source.
  - Mission confirmed verbatim: *"Tamir supports people with Developmental Disabilities and people
    with Autism to live their best life … while embracing Jewish culture and values."* Service
    streams confirmed from the org's own nav: Residential Services, Day Services, Children & Youth
    Services (**Keshet Community Connections / KCC**), Consultation Services (individual/family and
    organisational), Judaic Outreach incl. an **Accessible Siddur**. The row's claim that Tamir is
    *"one of the few Ottawa DS agencies with BOTH a children's and an adult stream"* is supported by
    the nav.
  - **⛔ The 211-sourced flag is discharged**: every fact above is from tamir.ca itself.
- **Catchment, per municipality:** n/a — single-tier; *"primarily in Ottawa, serving the
  Ottawa-Carleton region"*. Not restated first-party on the pages I read — leave as the row has it,
  at `medium`.
- **Dated facts:** *"Site footer stamped ©2022 and newest 'what's new' item is the Winter 2025
  newsletter, read 2026-08-22"* — record the staleness as a fact, with a refresh trigger, rather
  than treating a 200 as currency.

---

### O247 South-East Ottawa CHC (SEOCHC) — Community Support Services bundle
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1 PASS. 2 ⚠ the register types **no URLs** (`urls: not stated`) despite claiming
  *"every one of the six tests is cleared on a first-party page"* — test 2 cannot be cleared by a
  page nobody names. I supply them: `seochc.on.ca/` 200 37,127b · `/community-support-services`
  200 27,068b. 3 PASS. 4 PASS with a hard caveat, below. 5 **the row has half the contact block**.
  6 WEAK — footer *"© Copyright 2022 by SEOCHC"*.
- **What moved:**
  - **⚠ THE ELIGIBILITY GATE IS A *PHYSICAL* DISABILITY, AND THE ROW QUOTES IT WITHOUT DRAWING THE
    EXCLUSION.** Verbatim: *"**Seniors aged 60+ OR adults aged 18+ with a physical disability** who
    are living at home."* For our population this is decisive: an adult with a developmental
    disability and no physical disability **does not qualify** on the 18+ route and must wait until
    60. That is the same trap the brief names ("Independent Living required a permanent PHYSICAL
    disability"), and this row was one quotation away from repeating it. Ship the exclusion, not
    just the quote.
  - **THERE ARE TWO SITES AND THE ROW HAS ONE.** First-party contact block: **1355 Bank Street,
    Suite 600, Ottawa, ON K1H 8K7** (Mon–Fri 8:30–4:30; bus routes 6, 4, 85) **and 3320 Paul Anka
    Drive, Ottawa, ON K1V 0J9** (Mon–Fri 8:30–4:30; bus routes 92, 87). Two phone numbers, not one:
    **613-737-5115** and **613-247-1600**, plus `office@seochc.on.ca`. The row carries 1355 Bank
    and 613-737-5115 only. (This is the Waterloo "two offices where the register had one" shape.)
  - **The service list is longer than the row's** — first-party: Housekeeping · Home maintenance ·
    Respite care · Caregiver support · **LunchAbility** · Medical transportation · Grocery support ·
    **Friendly Visiting & Handy Helpers**. The row omits Friendly Visiting & Handy Helpers.
  - **The route is confirmed and is not direct:** *"Please visit **Access CSS** or call
    **1-844-726-5115** to inquire or request support"*, and — importantly — *"Clients who live in
    the South-East Ottawa catchment, please visit Access CSS to **determine which service(s) are
    available in your area**."* Availability is sub-catchment-dependent; the row presents the
    bundle as uniformly available.
  - **Service location is not only the office:** *"Client's home, community locations, and/or 1355
    Bank Street"*. Hours Mon–Fri 8:30–4:30, with *"Service hours and events may take place outside
    these hours"*.
  - Language access: the site publishes **العربية · Français du Canada · Español de México** —
    a multilingual CHC, though SEOCHC is not FLSA-designated in O. Reg. 398/93.
  - Note 1355 Bank Street Suite 600 is **the same building and suite** as CLSO's South office
    (O108, Suite 406 at the same address) — a co-located service cluster worth knowing.
- **Catchment, per municipality:** n/a — single-tier; sub-city catchment "South-East Ottawa". The
  row's Snow Go FSA framing (from O016) is a *different* catchment definition than the CHC's own,
  which it does not publish as FSAs. Do not fuse the two.
- **Dated facts:** ⚠ site footer **© 2022** and a "COVID-19 Information" nav item still standing in
  2026 — currency is weak. Phrase as *"contact details read live on 2026-08-22; the site's own
  copyright stamp is 2022."*

---

### O285 Ottawa West Community Support (OWCS) — private-pay Home Support / PSW respite
- **VERDICT:** SHIP-THIN
- **Six tests:** 1 PASS. 2 PASS (`owcs.ca/services/respite-care` 200 11,269b; I also loaded the
  **Service Boundaries** page the row flagged as unloaded — 200, 10,705b). 3 **FAIL as the row
  states it**, see below. 4 WEAK. 5 PASS after completion. 6 WEAK.
- **What moved:**
  - **⚠ THE CATCHMENT IN THE ROW IS NOT PUBLISHED BY OWCS AND ITS SHAPE IS WRONG.** Row:
    *"Ottawa, west-central zone **matching its Snow Go catchment** (Ottawa River to Baseline, E of
    Woodroffe, W of Preston, FSAs K1Y/K1Z/K2A/K2C-part)."* Those FSAs come from the **City's Snow
    Go table** (O016), not from OWCS. I loaded OWCS's own Service Boundaries page: it publishes
    **three separate embedded maps and no text boundary at all** — *"OWCS Service Area"*, ***"Respite
    Care Service Boundaries"*** and *"Aging In Place Program Locations"*. The respite boundary is
    published as **its own map, distinct from the general service area**, so the row's assertion
    that respite matches the Snow Go zone is unsupported by the operator and is contradicted in
    shape by the operator publishing them separately. Ship the catchment as *"a west-central Ottawa
    boundary that OWCS publishes only as a map; the respite programme has its own boundary,
    different from the agency's general service area"* — and do not restate the FSAs as OWCS's.
  - **THE DISABILITY HOOK IS THIN AND THE ROW SAYS SO HONESTLY.** Verbatim: *"The program offers
    assistance and respite to **caregivers as well as clients living alone, recovering from
    health-related issues, or living with chronic illness**."* No disability test, no diagnosis, no
    age floor. Every *other* service in OWCS's nav is seniors-framed (**"Assisted Living Services
    for High Risk Seniors"**, Wheels to Meals, Friendly Visiting, Telephone Assurance, Aging In
    Place). Under the project's disability-relevance rule this ships as **relevant-not-specific**,
    which is exactly what `SHIP-THIN` is for.
  - **Confirmed verbatim and unchanged:** *"This program operates **24 hours a day, 365 days a
    year**"* · *"If you require **more than 15 hours of respite care services weekly**, OWCS does
    require a deposit"* · online payment via PayPal · *"Book an intake call with OWCS"* · address
    **1137 Wellington St W, Ottawa K1Y 2Y8** · phone **613-728-6016**. **New:** **Fax 613-728-3718**
    and **info@owcs.ca**; and the org's bilingual name **"OWCS/SCOO"** with an EN/FR site toggle.
  - **OWCS runs far more than respite and the row narrows it to one line.** Own nav: Adult Day
    Program · Personal Support & Respite Care · Foot Care Clinic · Homemaking and Heavy
    Housecleaning · Home Maintenance · Luncheon Program (Wheels to Meals) · Transportation ·
    Medical Appointments · Personal Shopping · Grocery Shopping · Assisted Living Services for High
    Risk Seniors · Friendly Visiting · Aging In Place · Telephone Assurance (TAP). The **Adult Day
    Program** in particular is a service a caregiver would want named.
  - **⚠ CURRENCY:** the site's own footer reads ***"Copyright ©2005-2023 OWCS"*** on both pages I
    loaded. The row's currency evidence — *"Live own-site service page with an active online-payment
    mechanism"* — is not a dated artifact. There is no dated artifact. This is the second reason for
    `SHIP-THIN`.
- **Catchment, per municipality:** n/a — single-tier; sub-city and **map-only**. See above.
- **Dated facts:** none published. Site copyright stamp 2023; read 2026-08-22.

---

### O250 Somerset West CHC — the pass-1 ABSENCE and the v2 REFUTATION
- **VERDICT:** SHIP-WITH-CORRECTION — **the METHOD was refuted; the FINDING survives the redo**
- **Six tests:** 1 PASS. 2 PASS — `swchc.on.ca/` 200 211,524b but only **5,464 characters of
  extractable text**, which is the tell. 3 PASS (Ottawa; this CHC's own catchment). 4 see below.
  5 not gathered — n/a for an absence. 6 PASS, and better than either pass had it: the dynamic
  collection's sitemap carries **`lastmod 2026-07-24`** and the pages sitemap **`2026-08-20`**.
- **What moved:**
  - **THE MECHANISM IS CONFIRMED INDEPENDENTLY.** `swchc.on.ca/sitemap.xml` is a **WIX-generated
    sitemap index** (`generatedBy="WIX"`) listing five children, one of which is
    `dynamic-programs_p_7106f1f4_66eb_4fad_8707_fc5d49184f35_0_5000-sitemap.xml`. That file
    contains ***exactly 64 `<loc>` entries***. The v2 correction's count is right to the number, and
    the class warning is right: a nav walk of a Wix or JS-rendered site is not an enumeration.
  - **⚠ BUT "REFUTED, NOT MERELY DOWNGRADED" IS TOO STRONG, AND SHIPPING IT AS WRITTEN WOULD
    DISCARD A CORRECT FINDING.** I enumerated all 64 programme slugs. **None is keyed to a physical
    or developmental disability.** The full set is early-years and prenatal (buns-in-the-oven,
    breastfeeding support ×2, prenatal care, what-to-expect ×2, feeding-your-baby, picky-eating,
    playgroups, headstart, after-school, parent-support-calendar), harm reduction and HIV
    (needle-exchange, anonymous-hiv-testing, ACB HIV prevention), community-specific counselling
    (Black, Chinese, Vietnamese, multicultural health navigator, Ottawa Newcomer Clinic, Ottawa
    Language Access, anti-racism), seniors (five separate seniors' programmes), food security
    (good-food-box, good-food-market, community kitchen, clothing cupboard), primary care and
    chronic disease (asthma, COPD, lung health ×2, smoking cessation, obstetrical care, same-day
    access, dental screening, foot care and chiropody), mental health (walk-in counselling clinic,
    mental-health-and-counselling-supports, black-mental-health-program, craving-change), housing
    and social (rooming-house outreach, social-services walk-in, practical assistance, income tax
    clinics, Rochester Heights Community House), plus fitness (chair fitness, tai chi and qigong)
    and three French-language programmes. **So: the pass-1 conclusion was right and its method was
    invalid.** Record it that way — the correction to the correction is that the absence stands,
    now at its proper grain and by a valid method.
  - **⚠ ONE ENTRY IS A GENUINE CANDIDATE AND BOTH PASSES MISSED IT.** `complex-respiratory-care-
    program` — a complex/technology-dependent respiratory service is squarely inside the "medically
    fragile or technology dependent" needs type the City itself uses (O032). It should be checked as
    a candidate rather than folded into an absence. Flagging, not shipping, because I have not read
    its own page.
  - **A francophone finding falls out of the enumeration:** SWCHC publishes at least three
    French-language programmes — **`programme-parascolaire`**, **`les-libellules`**, and
    **`toi,-moi-et-la-mère-l'oie`** — which is real parallel-language delivery at a CHC that is
    **not** FLSA-designated in O. Reg. 398/93. Designation and delivery are different questions.
  - **The transferable rule, restated so it is usable:** for any Wix/JS-rendered agency site, fetch
    `/sitemap.xml`, follow the `dynamic-*-sitemap.xml` children, and enumerate `<loc>` — *then*
    decide. Any CHC absence in this register resting on a nav walk is suspect, and this one was
    re-derived rather than assumed.
- **Catchment, per municipality:** n/a — single-tier; SWCHC's own catchment, which it does not
  publish as FSAs on the pages read.
- **Dated facts:** sitemap `lastmod` values — dynamic programmes **2026-07-24**, pages
  **2026-08-20**, blog posts **2026-07-22**. These are the best currency anchors on the site and
  neither pass used them.

---

### O266 Tungasuvvingat Inuit (TI)
- **VERDICT:** ABSENCE — confirmed, **with the grain restated and the currency supplied**
- **Six tests:** 1 PASS. 2 ⚠ register types **no URLs**; `tiontario.ca/` refetched 200, 30,319b.
  3 PASS (Ottawa-based, province-wide Inuit-specific mandate). 4 n/a — absence. 5 n/a. 6 the row
  says *"currency_evidence: none cited"*; I can supply one, below.
- **What moved:**
  - **THE ABSENCE HOLDS, AND THE PROGRAMME SET IS LARGER THAN THE ROW ENUMERATED.** From TI's own
    site navigation, read in full: Alluriarniq · Employment · Education Policy · Cultural Education ·
    Family Well-Being (Ilagiiqatigiitsiarniq, VAW Counsellor & Advocate, Arsaniq, Najakulugiit,
    Youth Life Promotion, Food Security) · Healing & Wellness (Day Counselling, **Ontario Inuit
    Cancer Program**, Research Department, **Housing Support Services**) · Illipalialisaaqtilugu
    EarlyON Child and Family Centre · Canada Pre-Natal Program · Community Action Program for
    Children (CAPC) · Kamatsiarniq · Mamisarvik Healing Centre · Pisiksik Justice Department
    (Gladue Reports, Restorative Justice, Ikajuriallattiit RJ Committee) · Residential School
    Program. **The row's list omits Housing Support Services, the Ontario Inuit Cancer Program,
    CAPC, Kamatsiarniq, Alluriarniq and the Residential School Program** — and none of the omitted
    ones is disability-keyed either, so the finding is unchanged and now rests on a complete list.
  - **THE ROW'S EARLYON READING IS CORRECT AND WORTH KEEPING**: *"Illipalialisaaqtilugu EarlyON"* is
    an Inuit-specific EarlyON site, not a specialised developmental stream ✓.
  - **⚠ STATE THE ABSENCE THE WAY THE BRIEF REQUIRES — "no programme keyed to disability" is not
    "no help available."** An Inuit family in Ottawa raising a child with a developmental
    disability can and does use TI's EarlyON, Family Well-Being, Housing Support Services and
    Mamisarvik. The row's rationale gestures at this (*"a negative data point for axis 3"*) but the
    shipped sentence must say it, or a future reader will record TI as irrelevant to this
    population, which is false.
  - **Currency supplied**: TI publishes a **"TI-2024-2028 Strategic Plan"** and an Annual Reports
    section — the row cited none.
- **Catchment, per municipality:** n/a — single-tier for Ottawa. ⚠ but the domain is **tiontario**
  .ca and the org's framing is province-wide Inuit-specific, not Ottawa-only; the row's catchment
  *"Ottawa (tiontario.ca)"* infers a city catchment from a **provincial** URL, which is the
  brief's "catchment comes from the record, never from the URL" error in miniature.
- **Dated facts:** Strategic Plan period **2024-2028** — currently in force; phrase as *"its current
  strategic plan runs to 2028"*, not as a date that has passed.

---

### O485 Neil Squire Society, Ottawa office ("Central Regional Office")
- **VERDICT:** EDIT — fold into **O091** as `AMEND-O091`; **not a standalone ship**
- **Six tests:** 1 PASS — two independent backends: `neilsquire.ca` (own domain) and the CRA
  charitable number **#864366174 RR0001** published on their own pages. 2 PASS —
  `neilsquire.ca/contact-us/central-regional-office/` refetched 200, 20,425b. 3 PARTIAL, below.
  4 PASS (*"Individuals 15 years and older with disabilities"*). 5 PASS. 6 PASS — *"© Copyright
  **2026** Neil Squire Society"* first-party.
- **What moved:**
  - **NOTHING IN THE AMENDMENT IS WRONG — this is one of the few genuinely clean records in the
    batch, and I am saying so explicitly.** Every element re-read verbatim from the org's own page:
    *"Our Central Regional Office is located in Ottawa, Ontario. If your inquiry is related to the
    services offered in this area, please contact the Central Regional Office."* · **815 St.
    Laurent Blvd, Room 218, Ottawa, ON K1K 3A7** · **T 613 723 3575** · **F 613 723 3579** ·
    **Toll Free 1 866 939 6345** · **on.info@neilsquire.ca** · **Cheryl Colmer, Regional Director,
    cherylc@neilsquire.ca** · and the delivery caveat verbatim: *"Most of our services are
    available online. This allows us to provide most of our programs to individuals who are unable
    to come into our offices."*
  - **⚠ THE ONE THING TO CORRECT IS THE CATCHMENT, AND IT IS A URL-INFERENCE ERROR.** The record's
    catchment reads *"healthline 'Area Served: Ottawa (City of)'"*. That is the **healthline
    record's** framing (ids 212621/212622 — 6-digit, healthline backend, one witness). The
    **operator** calls this the **Central Regional Office** and never bounds it to the City; its
    peer offices are Pacific (head office), Prairie and Atlantic, so "Central" plainly spans more
    than Ottawa. Ship it as *"a national organisation whose Central regional office is physically
    in Ottawa"*, with the City-of-Ottawa service area attributed to the healthline record rather
    than asserted.
  - **Corroboration count:** the healthline record and the org's own page = **two backends**, which
    clears test 1. There is no 211-family witness here, so nothing collapses.
  - Service content (career exploration, **ergonomic and assistive technology assessment and
    recommendations**, disability-management skills, resume and interview prep, job-search support,
    action plan with staff support), **fee "None"**, and *"Appointment required"* are all consistent
    across both sources.
- **Catchment, per municipality:** n/a — single-tier; office is in Ottawa (Rideau Community Hub,
  815 St. Laurent Blvd). Regional reach undefined by the operator — do not invent one.
- **Dated facts:** *"© Copyright 2026 Neil Squire Society"* (site-wide, current); healthline record
  updated **2026-03-04**. Both current, neither expiring.

---

### O374 Horizons LIFE Program (formerly Algonquin College AAADD)
- **VERDICT:** SHIP-WITH-CORRECTION — **ship it without the tuition figure**
- **Six tests:** 1 PASS (own domain + an SCS news post, SCS being the DSOER administering agency —
  two backends). 2 PASS (`horizonsbehaviourconsulting.com/adult-life-program/` refetched 200,
  28,941b). 3 WEAK — see below. 4 PASS. 5 PASS after correction. 6 PASS.
- **What moved:**
  - **⚠ THE $2,750/TERM FIGURE IS NOT ON THE OPERATOR'S PAGE AND MUST NOT SHIP.** The register
    flags it as *"per WebSearch synthesis … flag as needing a direct page load to confirm verbatim
    before shipping"*. I did the direct page load: the strings `2,750`, `2750` and `tuition` appear
    **zero times**. The finder's own condition was not met. Ship the programme with cost stated as
    *"fee-charging; the fee is not published on the operator's page — ask when you contact them"*,
    which is true and useful, rather than a number a family will budget against.
  - **ADDRESS CORRECTED AND COMPLETED.** Row: *"1010 Morrison Drive (Horizons' main office)"*.
    First-party footer: ***"1010 Morrison Drive, Suite 202, Ottawa, Ontario K2H 8K7."***
  - **⚠ THE ALGONQUIN CLASSROOM ADDRESS IS NOT ON THE OPERATOR'S PAGE EITHER.** The programme is
    titled *"Horizons Life Program **at Algonquin College**"* and "Algonquin" appears four times —
    so the siting claim is real — but **"Woodroffe" appears zero times**. The 1385 Woodroffe Avenue
    address comes only from the SCS-hosted PDF flyer. Attribute it, don't assert it.
  - **A FUNDING ROUTE NEITHER PASS FOUND, AND IT MATTERS MORE THAN THE TUITION.** The operator's own
    page title is ***"Horizons Life Program at Algonquin College - Horizons Behaviour Consulting |
    Approved OAP Provider"***. Horizons is an **approved Ontario Autism Program provider** — so an
    autistic young adult's **OAP** funding, not only Passport, can be directed here. The row names
    Passport only.
  - **The exclusion is confirmed but the row drops a word that changes its force.** Row: *"not
    currently designed for individuals requiring intensive behavioural intervention, medical
    support, or continuous 1:1 supervision"* — the page says *"Please note that this program is
    **not currently designed** for…"*. "Currently" is the operator leaving the door open; keep it,
    because a family told a flat "no" will not ask again.
  - **Programme content confirmed verbatim** and is richer than the row's summary: *"Interactive
    activities such as budgeting practice, cooking, or job preparation · **Community outings to
    practice real-world skills (shopping, banking, transportation)** · Social and leisure activities
    that support relationship-building · Individual and group support"*, with each day *"designed to
    balance learning, practice, socialization, and real-life experience."*
  - **Provenance of the operator:** *"founded in **2018** by Matt Derkach"*; named staff include a
    Registered Behaviour Analyst (Ontario) and **BCBA**. Horizons' wider nav shows In-Home Services,
    Group Programs, Center Based Service, **Respite Service**, Camps, Support Groups, Workshops and
    a Parent Portal — several of which are Passport/SSAH spend destinations in their own right.
  - The row's catchment note is honest and stays: *"not geographically bounded in what's
    published"*. Do not upgrade it.
- **Catchment, per municipality:** n/a — single-tier; not bounded by the operator. Physical sites in
  Ottawa (Morrison Drive office; Algonquin College campus per the SCS flyer).
- **Dated facts:** SCS news post **2026-04-10**; the programme *"launches fall 2026"*. Today is
  2026-08-22, so the phrasing that survives is *"the programme's first Algonquin-campus term starts
  in autumn 2026 and has not yet begun"* — **not** "runs at Algonquin College". Algonquin's own
  AAADD URL returns **410 Gone**, an active retirement signal for the predecessor programme.

---

### O009 Ottawa Hand in Hand (recreation fee assistance)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1 PASS. 2 PASS via browser (Incapsula; the register's *"LOADED-OK 200 2,990b"* is
  suspiciously small for this page — the real extracted text is ~2,628 chars, so the finder was
  probably reading a proxy rendering, not the page). 3 PASS. 4 PASS. 5 PARTIAL. 6 PASS.
- **What moved:**
  - **The row's money facts are confirmed verbatim** and unchanged: *"Each qualifying individual, or
    member of a family, is eligible for an annual amount of fee support (**$185 per person**).
    Applicants are encouraged to pay a **minimum of 25 per cent of the program cost**. A parent or
    guardian can **transfer all, or a portion of their Ottawa Hand in Hand fee support entitlement
    to a child** or children."* ✓
  - **THE DISABILITY DOOR IS BROADER AND MORE CONCRETE THAN THE ROW SAYS.** The row says *"Serves
    ODSP/ACSD recipients among others (income-tested via LICO)"*. First-party, the accepted proofs
    are a list: *"receipt of Essential Health and Social Supports · **Evidence of being in receipt
    of Ontario Disability Support Pension (ODSP)** · **Evidence of being in receipt of Assistance
    for Children with Severe Disabilities (ACSD/MCSS)** · Evidence of being in receipt of a
    Guaranteed Income Supplement (GIS) · **Means test using the Low Income Cut-Off T451E Notice**"*.
    So ODSP and ACSD are **direct documentary routes in**, not merely examples of who might pass a
    LICO test — and the LICO route is only the fallback, by named form (T451E).
  - **The eligibility sentence has a disability limb the row does not quote:** *"If you are already
    a participant in a community or social service agency program, if you are an individual or
    family with a low-income **or a family member with a disability**, you may qualify."*
  - **The in-person rule is confirmed and its scope is wider than the row states.** Row: *"Approvals
    happen ONLY at a recreation or cultural facility, not online."* First-party: *"residents are
    invited to visit their **local recreation or culture facility or any City Client Service
    Centre**."* Client Service Centres count too — the row would send a family past a nearer door.
  - Residency is an eligibility condition: *"**Only residents of the City of Ottawa** may apply …
    on their own behalf or for a dependent."*
  - **Not confirmed:** the row's claim that *"an OW caseworker can complete the application for a
    recipient"* does not appear on this page. Drop it or re-source it.
- **Catchment, per municipality:** n/a — single-tier; City of Ottawa residents only, for RCFS
  programmes.
- **Dated facts:** *"$185 per person per year, as published 2026-08-22"*. The page speaks of an
  annual "subscription period" without fixing dates — do not invent a calendar year.

---

### O016 South-East Ottawa Community Health Centre (Snow Go delivery agency)
- **VERDICT:** SHIP-WITH-CORRECTION — **and it carries the batch's clearest francophone finding**
- **Six tests:** 1 PASS. 2 PASS (City snow page via browser, 5,257 chars; SEOCHC's own site, see
  O247). 3 PASS — the City publishes the FSA table. 4 PASS. 5 PASS after completion. 6 PASS.
- **What moved:**
  - **THE ROW'S CATCHMENT IS CORRECT TO THE WORD.** City page, verbatim: *"South-East Ottawa
    Community Health Centre (SEOCHC) — Serving between **Industrial Avenue and Hunt Club Road
    between St. Laurent Blvd and Bank Street** — **K1B (part), K1G (part), K1H (part), K1V
    (part)**."* Nothing to correct. Saying so, because a clean field is the surprising outcome here.
  - **⚠ THE NINE-AGENCY TABLE IS NOT PURELY GEOGRAPHIC — THERE IS A CITY-WIDE FRANCOPHONE AGENCY
    THAT OVERRIDES THE FSA GRID.** Verbatim row 1 of the City's own table: ***"Montfort Renaissance
    – Centre de service Guigues · Entire city area for Francophone residents · City-wide ·
    Guillaume Gervais: ggervais@mri.ca · 613-241-1266 ext. 457."*** A francophone resident anywhere
    in Ottawa routes to Guigues regardless of postal code. This is the Ottawa addendum's parallel
    service system, published by the City itself, and it is the shippable version of "route by
    language". The register's route line gestures at it (*"or by language, for the francophone
    channel"*) without naming the agency or the contact — name them.
  - **EVERY AGENCY HAS A NAMED CONTACT AND THE ROW ROUTES EVERYONE THROUGH 3-1-1.** For SEOCHC:
    ***Minh-Chau Truong, Minh-ChauT@seochc.on.ca, 613-737-5115 ext. 2316***. Also captured, since
    they bear on O247 and O285: *The Glebe Centre* — Kirsten O'Brien, KOBrien@glebecentre.ca,
    613-230-5730 ext. 327, serving the Glebe/Old Ottawa East/Old Ottawa South/Carleton
    Heights/Heron Park/Riverside Park/West Hunt Club, K1G(part) K1H(part) K1S K1V(part) K2C(part);
    *The Olde Forge CRC* — Ray Brisebois (Snow Go) r.brisebois@oldeforge.ca and Elizabeth Parcher
    (Snow Go Assist) e.parcher@oldeforge.ca, 613-829-9777, K2B K2C(part); *OWCS* — Robert
    Mizobuchi, Robert@owcs.ca, 613-728-6016 ext. 280, K1Y K1Z K2A K2C(part); *The Good Companions*
    — K1G(part) K1K K1L K1M K1N K1P K1R K2P.
  - **TWO PROGRAMMES, NOT ONE, AND ONLY ONE IS MEANS-TESTED.** *"**Snow Go**"* is a **matching**
    service (finds you a contractor at an affordable rate) gated only on *"older adults (60 years or
    older) **or persons with a disability**"* — **no income test**. *"**Snow Go Assist**"* is the
    **subsidy** and adds: *"Be a single person with an annual income below **$46,500** or a
    household (two or more persons) with an annual income below **$56,000**"* **and** — the rule the
    row misses entirely — ***"Have no one living in the home who is physically able to do the
    work."*** A household with an able-bodied adult is out, regardless of income.
  - **Proof of income accepted:** GIS · ODSP · **Canada Pension Plan Disability Benefit** · Ontario
    Works, *"plus proof of disability and/or senior (60 years or older)"*.
  - **A rural top-up neither the row nor O147 mentions:** payment per snow-clearing event *"up to a
    **seasonal maximum of $450**, if you live in a **rural area** and have an excessively high cost
    for your snow removal. The amount paid will depend on the number of applicants and available
    funding."*
- **Catchment, per municipality:** n/a — single-tier, but this row is genuinely **sub-city**: nine
  agencies by FSA plus one city-wide francophone agency. Never answer "Snow Go" city-wide without
  the postal code or the language.
- **Dated facts:** ⚠ **live and time-sensitive, read 2026-08-22**: *"**Applications for the
  2025/2026 winter season are currently closed.** For more information contact your local community
  support agency."* Phrasing that survives: *"the programme runs seasonally; as of 22 August 2026
  applications for the 2025/26 season are closed and the 2026/27 intake had not opened."* A row that
  says "apply through your local agency" without this sends a family to a closed door in August and
  is wrong again in November for the opposite reason.

---

### O021 City of Ottawa French Language Services branch
- **VERDICT:** EDIT — **routing knowledge plus a complaints door, not a service row**
- **Six tests:** 1 PASS. 2 PASS (about-us page via browser, 2,218 chars; By-law 2001-170 page
  named). 3 PASS. **4 n/a — not a disability service.** 5 PASS. 6 PASS.
- **What moved:**
  - **THE ROW ASKS FOR A JUDGEMENT AND THE PAGE SUPPLIES IT: FLS IS AN INTERNAL SUPPORT FUNCTION,
    NOT A DOOR A FAMILY KNOCKS ON.** Verbatim: *"French Language Services (FLS) plays an important
    role in **supporting City departments** in providing quality municipal services in French to its
    residents and staff … FLS **supports all City departments** in the delivery of municipal
    services in French by: **Assisting departments** in developing, implementing and evaluating
    programs and services offered in French; **Working with internal stakeholders** to ensure a
    Francophone lens is applied…"* Its listed priorities are translation services, coordination,
    departmental operational plans, and interpretation **for Committees and City Council**. A
    caregiver does not get a service from FLS.
  - **⚠ EXCEPT FOR ONE LIMB, AND IT IS THE ONE WORTH SHIPPING.** The Bilingualism Policy priorities
    include ***"complaint resolution"*** and *"the promotion and **active offer** of French-language
    services."* So the usable fact is: **if a City disability service is not offered in French, FLS
    is where the complaint goes** — `dsf-flsd@ottawa.ca` / **613-580-2424 x21000**. That is a
    genuine right-enforcement route in a city where O. Reg. 272/25 designates the whole
    municipality, and it belongs as a note on the City service rows rather than as a standalone
    resource.
  - **Legal anchor confirmed:** *"in accordance with the City's **Bilingualism By-law No.
    2001-170** and Bilingualism Policy."* Note the distinction the row blurs: the **By-law** is
    municipal and separate from the provincial **FLSA / O. Reg. 272/25** designation (O194). Ottawa
    is covered by both, for different services — municipal services by the by-law, provincially
    funded services by the regulation. Do not merge them.
- **Catchment, per municipality:** n/a — single-tier, city-wide.
- **Dated facts:** By-law No. 2001-170 — in force; not date-limited.

---

### O045 Accessible Parking Permit (APP) — City of Ottawa privileges
- **VERDICT:** SHIP-WITH-CORRECTION — **the row's cost line is materially over-generous**
- **Six tests:** 1 PASS. 2 PASS (browser, 3,377 chars). 3 PASS. 4 PASS. 5 PASS. 6 PASS.
- **What moved:**
  - **⚠ "FREE PARKING" IS TRUE ONLY ON-STREET, AND THE CARVE-OUTS ARE THE PART THAT MATTERS TO THIS
    POPULATION.** Row cost line: *"Free parking at Pay & Display; extended 4-hour limits; up to 4
    hours in no-parking zones; 20+-space lots must reserve at least one accessible space."* All four
    are confirmed — *"Time limits are extended to four (4) hours at Pay & Display machines … Parking
    at Pay & Display machines is free. Vehicles may be parked up to four (4) hours in 'no parking'
    zones"* and *"All parking lots in the City of Ottawa with 20 or more public parking spaces are
    required to reserve at least one parking space for the use of permit holders."* **But the page
    then removes most of the value:** ***"These parking privileges do not apply to off-street
    parking facilities such as those at federal government buildings and Private Institutions
    (i.e. - Ottawa Macdonald-Cartier International Airport, hospitals, etc.)."*** **Hospital
    parking is not free.** For a family making repeated CHEO or Ottawa Hospital trips that is the
    single most consequential fact on the page, and the row omits it. And City lots are not free
    either: *"For accessible permit rates for City managed parking lots and garages, please refer to
    the Municipal Parking Lots page"* — there is a rate, not an exemption.
  - **A privilege the row misses, with a trap attached:** *"Permit holders may be **picked up and
    dropped off in 'no stopping' and 'loading' zones, as well as in reserved bus lanes and reserved
    bicycle lanes** as long as traffic is not impeded. **Drivers are NOT permitted to wait for
    permit holders to return** after they are dropped off in these locations."*
  - **Restrictions the row omits entirely:** permit holders remain subject to all other traffic and
    parking by-laws *"including respecting the **winter parking bans**"*, and cannot block
    driveways, park in front of a fire hydrant, park **within nine (9) metres of an intersection**,
    park facing oncoming traffic, or block traffic.
  - **Display rule:** *"Your permit must be displayed on the dashboard or sun visor"* with the
    expiry date clearly visible.
  - Route confirmed: ServiceOntario **1-800-267-8097** or a local ServiceOntario centre; *"Any
    person who holds an accessible parking permit (APP) is eligible"*; and the reciprocity clause
    verbatim — the City *"honours valid accessible parking permits, licence plates, markers, or
    devices bearing the international symbol for access, for permit holders from other
    jurisdictions."*
  - **De-duplication question the finder raised:** the URL does sit under the accessibility-city
    hub. I found no competing Ottawa APP row in `data/` (greps hit the provincial row plus Hamilton,
    Burlington, Toronto, Barrie, Orillia, Collingwood, Innisfil, Mississauga, East Gwillimbury,
    York). Ship as the Ottawa instance of the established one-row-per-area pattern.
- **Catchment, per municipality:** n/a — single-tier; privileges apply on City streets and in City
  lots, **not** on federal or private property inside the city.
- **Dated facts:** page carries a live `Published Time` of the read date; no expiring facts.

---

### O056 Ottawa Child Care Fee Subsidy — local delivery fact
- **VERDICT:** EDIT `prog_child_care_fee_subsidy` — **the discrepancy is real; do NOT resolve it
  against the province**
- **Six tests:** 1 PASS. 2 ⚠ **one of the register's typed URLs is dead**: `…/childrens-services/
  **check-your-eligibility-child-care-fee-subsidy**` returns a **404** (409-byte body) today,
  listed as LOADED-OK in the register. `…/get-help-your-child-care-costs` is live (1,036 chars).
  3 PASS. 4 PASS (the extra-support door is the disability hook). 5 PARTIAL — the row's
  `613-580-2424 ext. 24100` is flagged by the finder as search-snippet-sourced and I did not find
  it first-party. 6 PASS.
- **What moved:**
  - **THE DISCREPANCY IS CONFIRMED, VERBATIM, ON BOTH SIDES — which is what a correction requires.**
    Ottawa's own page: *"To qualify for subsidy, you must: **Live in Ottawa** · **Have a child who
    is 12 years-old or younger** · Meet the financial need for care · **Have a reason for care** ·
    **Be a Canadian Citizen, a permanent resident or hold eligible immigration, refugee or Indian
    status**."* Our carried row `prog_child_care_fee_subsidy` says, in its plain-language summary:
    *"your child can stay eligible **up to age 18** instead of 13"*, carries `age_max: 17`, and its
    `diagnosis_gate_notes` say the extra-support door *"extends the age cap from <13 to <18."*
  - **⚠ BUT THE RIGHT RECONCILIATION IS NOT "OTTAWA CAPS AT 12, SO THE PROVINCIAL ROW IS WRONG."**
    Ottawa's page states the **base** eligibility and never mentions the extra-support door at all —
    it is silent, not contradictory. **Municipal silence is not a provincial contradiction**, and
    treating it as one would delete a real disability pathway from every CMSM's row. Ship the note
    as: *"Ottawa publishes a base cap of 12 and does not surface the extra-support-needs extension
    on its public eligibility page; a family relying on the extension should ask Children's Services
    directly."* That is true, checkable, and does not destroy the provincial fact.
  - **TWO ELIGIBILITY CONDITIONS NEITHER ROW CARRIES.** An **immigration-status test** — *"Be a
    Canadian Citizen, a permanent resident or hold eligible immigration, refugee or Indian
    status"* — and *"**Have a reason for care**"*, which is the unnamed work/school/extra-support
    limb. The provincial row explains the "reason for care" concept well; Ottawa's page uses the
    phrase without defining it, so the two need to be read together.
  - **Sequencing confirmed and it is the operational trap:** *"**Before** the City can determine
    child care fee subsidy eligibility, families must **first apply for child care and secure a
    space at a CWELCC-enrolled child care program**."* You cannot get the subsidy first.
  - **A tool the row does not carry:** the City publishes an **eligibility calculator** on the same
    page.
  - **The pass-2 CCRAW special-needs fact stands and is the row's best content:** the special-needs
    section of the CCRAW application *"is not mandatory but helps child care service providers
    prepare to support the child"* — i.e. **a caregiver who skips the optional section gets no
    inclusion preparation**, and it is the hand-off into CISS (O046). Keep it.
  - **Structural question the row raises and I answer:** York has a standalone row
    (`prog_york_child_care_fee_subsidy`) because York's rules genuinely diverge (its own income
    table, a 60-day document clock, a 15-business-day appeal, an inverted activity test). Ottawa's
    published divergence is thinner — an age cap and an immigration clause. **A CMSM note on the
    provincial row is the right shape here, not a standalone Ottawa row.**
- **Catchment, per municipality:** n/a — single-tier; *"Live in Ottawa"* is an eligibility
  condition, and the subsidy covers *"licensed child care programs or licensed home providers in
  Ottawa"*.
- **Dated facts:** the CWELCC-enrolled rate cap of $22/day "as of Jan 1 2025" is a past change
  now in force — phrase as *"capped at $22/day since 1 January 2025"*, not as a forthcoming change.

---

### O071 Spark Lifecare — multi-service fee-for-service agency
- **VERDICT:** SHIP-WITH-CORRECTION — **catchment and address must both change**
- **Six tests:** 1 PASS. 2 PASS — **and the finder's gap is closed**: `sparkcares.ca/locations/
  ottawa/` 200 (23,503b) **and** `sparkcares.ca/funding-source/special-services-at-home/` 200
  (19,412b), which the register lists as *"found via search, not independently loaded"*. 3 **the
  row's catchment is wrong**, below. 4 PASS, but the hook is on a different page than the row
  cites. 5 PASS after completion. 6 PASS — *"© 2026 Spark Lifecare"*.
- **What moved:**
  - **⚠ THE CATCHMENT IS NOT A LIST OF EASTERN ONTARIO TOWNS — THE OPERATOR CLAIMS THE COUNTRY.**
    Row: *"Ottawa, Ottawa Valley, Lanark County, Brockville, Cornwall and other surrounding areas
    (per search summary, not independently re-quoted)."* First-party, site-wide: *"Spark Lifecare is
    an innovative and award-winning inclusive and equity-focused organization that promotes client
    access to personalized, collaborative care and therapy in homes and communities **across Ontario
    and Canada**."* The Ottawa location page adds a standing invitation that confirms coverage is
    demand-led, not bounded: *"If you would like to access additional services in your area, please
    **get in touch with us to express your interest and help us expand our reach**."* Ship it as a
    province-wide/national private provider **with an Ottawa location page**, not as an
    eastern-Ontario agency.
  - **⚠ THE ADDRESS IN THE ROW IS NOT ON THE OPERATOR'S SITE.** Row: *"head office 10 Florence St
    K2P 0W7 (ABI/TBI Connections)."* The string "Florence" occurs **zero times** on the Ottawa
    location page. Do not ship it. The operator's own contact block is: **Phone 1 (613) 290 9709 ·
    Toll-Free 1 (888) 201 0250 · Fax 1 (888) 244 1752 · hello@sparkcares.ca** — the fax and the
    email are both new, and there is **no published street address**, which is consistent with the
    row's own note that two of three lines have "no physical address".
  - **⚠ THE DISABILITY HOOK IS NOT ON THE PAGE THE ROW CITES.** On `/locations/ottawa/` the words
    "disability", "autism", "Passport" and "Special Services" appear **zero times**; the services
    listed are Personal Support, Companion Care, Attendant Care, Case Management and Complementary
    Care (horticulture, life coaching, reflexology, reiki), each tagged Youths / Adults / Seniors.
    The hook is on the **SSAH funding page**, verbatim: *"Our team is **experienced in supporting
    children and youth with developmental and/or physical disabilities**"*. Point the row's
    `eligibility_url` at the funding page, not the location page.
  - **THE SSAH PAGE IS BETTER EVIDENCE THAN EITHER PASS REALISED, AND IT IS THE REASON THIS ROW
    EARNS ITS PLACE.** Verbatim: *"Offering trusted in-home respite care for families receiving SSAH
    funding … we offer in-home respite care that gives you the space to rest and recharge … We
    understand the SSAH program and will match you with a compassionate care provider who fits your
    family's schedule and needs … **we ensure that all invoices meet SSAH funding requirements**,
    making your reimbursement process as smooth and stress-free as possible."* SSAH reimbursement
    is a documented failure point for families; a provider that formats invoices to the programme's
    rules is a concrete, checkable operational fact. It sits under a **"Funding Sources"** section,
    so the site is organised around exactly the Passport/SSAH spend question this project models.
  - **Pricing exists but is not on the web:** *"Download our services brochure for a detailed
    overview of our offerings **and pricing**."* The row's *"no rate card confirmed"* is right;
    say where the rate card lives.
- **Catchment, per municipality:** n/a — single-tier for Ottawa; but see above, the operator does
  not bound itself to Ottawa or to eastern Ontario.
- **Dated facts:** *"© 2026 Spark Lifecare"* — current; nothing expiring.

---

### O085 Aphasia Centre of Ottawa
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1 PASS — own domain plus an active CanadaHelps donation page (two backends).
  2 ⚠ the register types **no URLs at all**; I supply and verify: `aphasiaottawa.org/` 200
  (21,827b, note the **apex redirects from `www.`**), `/contact/` 200 (15,112b — ⚠ `/contact-us/`
  is a **404**), `/ongoing-programs/` 200 (17,738b). 3 **broader than the row**, below. 4 PASS.
  5 PARTIAL — the row's postal code and hours are **not** first-party. 6 PASS.
- **What moved:**
  - **⚠ THE CATCHMENT IS EASTERN ONTARIO, NOT "OTTAWA AREA", AND DELIVERY IS VIRTUAL.** The
    homepage's own headline: ***"We provide Virtual Aphasia Services in Eastern Ontario"*** and
    *"Individual, Group, and Family/Caregiver Support in **Ottawa and Eastern Ontario**."* A family
    outside Ottawa is served, and a family inside Ottawa may never visit Merivale Road. The row's
    *"Ottawa area, 2081 Merivale Rd Suite 300"* reads as an in-person, city-bounded service and is
    wrong on both counts.
  - **THE ADDRESS IS CONFIRMED AND COMPLETED, BUT THE POSTAL CODE AND HOURS ARE NOT FIRST-PARTY.**
    Own contact page: *"Aphasia Centre of Ottawa, **2081 Merivale Road, Suite 300 (Country Place)**,
    Ottawa, ON, Canada … contact us by phone at **613-567-1119**."* The building name **Country
    Place** is new and is what a visitor will look for. But **K2G 1G9** and *"Mon-Fri 9:00-5:00"*
    appear **nowhere** on the org's own pages — they came from third-party listings. Mark both
    `medium` and attribute them.
  - **⚠ THIS IS A MEMBERSHIP ORGANISATION AND NEITHER PASS SAYS SO.** The programme pages speak
    throughout of *"**members**"* — *"For **members** who wish to supplement their group therapy,
    we offer individual speech and language therapy."* Access is by **"Submit a Referral"**, not
    open drop-in. The row's *"route: direct contact"* and *"cost: not confirmed"* are both
    consequences of missing the membership model. Cost is still not published — say that it is a
    membership programme whose fee is not published, rather than leaving cost blank.
  - **The service is much larger than "long-term support" and includes clinical staff:** ongoing
    group therapy; **Individual Speech and Language Therapy** delivered by **Speech-Language
    Pathologists** with **Communicative Disorders Assistants** working under supervision; a
    dedicated **Primary Progressive Aphasia (PPA)** stream with **Social Work** support through the
    stages of the disease, education and workshops for families and caregivers; and an
    **aphasia-friendly Physiotherapy** programme (cardiovascular fitness, flexibility, balance,
    functional strengthening) that explicitly invites family members to participate in their own
    fitness programme.
  - **A francophone and a scope fact in one sentence, and it widens who qualifies:** the
    physiotherapy programme *"is **also offered in French** and **to clients with other
    neurological conditions**."* So the door is not aphasia-only. The site is bilingual
    (Français toggle; *"Workshops/**Ateliers**"*).
  - **Currency, better than the row's *"weak-to-medium"*:** site-wide *"Aphasia Centre of Ottawa
    **© 1990 - 2026**"* — and note the founding year, 1990, which supports the row's
    "long operating history". ⚠ but the contact page carries its own stamp,
    *"Contact Us osamu **2024-10-18**T15:18:00-04:00"* — the contact details have not been touched
    since October 2024. Verify the phone before publishing it.
  - Community recognition: Executive Director **Gillian Gailey**, 2022 Order of Ottawa.
- **Catchment, per municipality:** n/a — single-tier for Ottawa, but the service reaches **Eastern
  Ontario** virtually. Do not bound it to the city.
- **Dated facts:** *"© 1990 - 2026"* current; contact page last modified 2024-10-18; Order of
  Ottawa award 2022 (past, keep as provenance).
- **Phone ledger:** 613-567-1119 → `notes/phone_ledger.md`, first-party but on a page unchanged
  since 2024-10-18.

---

### O118 Down Syndrome Association – National Capital Region (DSANCR)
- **VERDICT:** SHIP-WITH-CORRECTION — **near-clean; the correction is an omission, not an error**
- **Six tests:** 1 PASS on an unusually strong set — own domain, plus the SEAC/CCES rosters of
  **four** school boards (OCDSB, OCSB, CEPEO, CECCE), which are public-body records, not
  directories. 2 PASS (`dsancr.com/` 200 15,017b; `/contact` and `/membership` are **Wild Apricot
  JS-rendered and return no text to curl** — read in a browser). 3 PASS. 4 PASS. 5 PASS —
  **exact match**. 6 PASS, strongest in the batch.
- **What moved:**
  - **EVERY CONTACT DETAIL IN THE ROW IS CONFIRMED FIRST-PARTY, UNCHANGED**: *"Email address:
    **info@dsancr.com** · Phone number: **613-737-0658** · Mailing address: Down Syndrome
    Association - National Capital Region, **PO Box 8025 Stn T, Ottawa ON K1G 3H6, Canada**."*
    Nothing to correct.
  - **THE AGM DATE IS CONFIRMED AND THE VENUE IS A CROSS-LINK WORTH KEEPING**: *"Annual General
    Meeting / **Assemblée générale annuelle** — Wednesday, September 23, 2026, 7:30 PM — **Andrew
    Fleck Child Care Services, 700 Industrial Ave., Suite 600, Ottawa (Ontario) K1G 0Y9**."* That
    is the same operator and suite as **CISS (O046)** and **O. Reg. 398/93 item 7** — the Ottawa
    disability sector is small and interlocking, and this is evidence of it.
  - **⚠ THE ROW LISTS ONE CONCRETE SERVICE AND MISSES A RECURRING ADULT PROGRAMME.** The row's only
    named service is *"hospital visits for families of a newborn diagnosed with Down syndrome"*.
    Live on the calendar: a ***"FREE Weekly Christmas Craft Club for **Adults 21+**"*, running **14
    sessions**, Wednesdays 10:00 AM, at **Diane Deans Community Centre, 363 Lorry Greenberg
    Drive**, sessions dated through September 2026. Adult programming is the scarcest thing in this
    landscape and the row omitted it. Other standing events: Play Group, Annual Picnic (Lac
    Philippe), GO21 Walk, Halloween Dinner and Dance.
  - **The organisation is genuinely bilingual, not translated** — *"Association Syndrome de Down
    Région de la Capitale Nationale"* is its legal French name, its whole nav is duplicated in
    French, and its AGM is billed in both languages. Consistent with the finder's note that CEPEO
    minutes list it as *"Association du Syndrome de Down"* — **same organisation, four board
    rosters, not four bodies**. ✓
  - **Membership fee not confirmed.** The row's *"free for the first year, then $20/year (as of
    2024, per search summary)"* is still search-sourced; the membership page is JS-rendered and I
    did not extract a fee. Keep at `medium` and attribute.
  - **Name-collision warning stands and should ship**: distinct from **Down Syndrome Association of
    Ontario (dsao.ca)**, a separate province-wide body. Our `data/` grep for "down syndrome" hits
    only `prog_dsah_club_gain` (Hamilton) — a different organisation entirely.
- **Catchment, per municipality:** n/a — single-tier for Ottawa, but the self-described catchment is
  the **National Capital Region**, which **crosses the provincial boundary into Gatineau, Quebec**.
  A Quebec family may be a member; Quebec services are out of V1 scope. Say both.
- **Dated facts:** AGM **2026-09-23** — **has not happened yet** (today is 2026-08-22). Phrase as
  *"the 2026 AGM is scheduled for 23 September 2026"*, not as a past event. The craft-club series
  is 14 weekly sessions beginning 9 September 2026 — likewise forthcoming.

---

### O136 Canada-Ontario Housing Benefit — Ottawa local administration (COHB)
- **VERDICT:** SHIP-WITH-CORRECTION — **portability is over-stated by a whole province**
- **Six tests:** 1 PASS. 2 ⚠ **the register's paths are elided and one shape is dead**:
  `/en/living-ottawa/housing/subsidized-housing/portable-housing-benefit` **404s**; the live path is
  `/en/family-and-social-services/housing-and-homelessness/subsidized-housing/portable-housing-
  benefit` (200, 3,056 chars), and `…/rent-supplement-program` **302s** to
  `…/rent-supplement-program/rent-supplement-program-tenants`. 3 PASS. 4 **unresolved, correctly**,
  below. 5 PASS after correction. 6 PASS.
- **What moved:**
  - **⚠ THE BENEFIT IS PORTABLE WITHIN OTTAWA, NOT WITHIN ONTARIO.** Row: *"benefit portable
    anywhere in Ontario once approved."* The City's page says the opposite, twice, verbatim:
    *"The benefit belongs to the individual and can be used to help pay rent **anywhere in
    Ottawa**"* and *"The housing benefit belongs to you. This means you can take it with you if you
    move to another address **anywhere in Ottawa**."* A family told they can carry it to Kingston or
    Toronto would move and lose it. This is the batch's most damaging single error.
  - **THE CITY DOES NOT CALL IT COHB.** The live page's name is the **Portable Housing Benefit**,
    and it says *"Portable Housing Benefits are found **under the Rent Supplement Program**."*
    Carry "Canada-Ontario Housing Benefit / COHB" as the provincial alias, but a family searching
    ottawa.ca for "COHB" finds nothing.
  - **⚠ THE FINDER'S DISABILITY-ELIGIBILITY AMBIGUITY IS STILL UNRESOLVED, AND THAT IS THE CORRECT
    ANSWER — DO NOT SHIP A BOUNDARY.** The live page names **no priority groups at all**: *"Priority
    groups are approved for each Portable Housing Benefit program **when funding is available**.
    Households on the Centralized Wait List…"*. The *"Seniors Aged 60+ and People with Disabilities"*
    phrasing comes from a **council report** (escribe DocumentId=208197), not the City's public
    eligibility page. So whether that is one combined category or two independent routes cannot be
    settled from the operator's own surface. Ship it as: *"priority groups are set per funding
    round and are not published on the City's eligibility page."*
  - **THE APPLICATION ROUTE IS CORRECTED AND MUCH MORE OPERATIONAL.** The row gives a phone number
    (613-526-2088). The page gives the actual mechanism: fill out an *"**Application for
    Rent-Geared-to-Income Housing in Ottawa**"* with **The Social Housing Registry of Ottawa, Suite
    110, 240 Catherine Street, Ottawa, ON K2P 2G8**; *"The Registry is open **Monday, Wednesday,
    Thursday and Friday from 8:30 am to 4:30 pm or Tuesday from 1 pm to 4:30 pm. Please arrive
    before 4 pm** to ensure you will be helped."* And the hard rule: ***"Note: The Registry will not
    accept applications by fax or email."*** Mail or drop-off only.
  - **A trap the row does not carry:** *"**All household members 16 years of age and older must sign
    the form.**"* Plus proof of status in Canada and proof of income for **all** household members.
  - **The benefit formula is confirmed and sharpened** — *"the difference between **30 per cent of
    your net income reported on your notice of assessment, divided by 12**, and **80 per cent of the
    average market rent for Ottawa**"*, using **Line 23600** adjusted family net income. The row had
    the shape; Line 23600 is the field a family actually looks at.
  - Sequencing confirmed: *"You must be on The Social Housing Registry of Ottawa's **Centralized
    Wait List**"* — no separate application ✓, and *"Households must find their own private rental
    market housing in Ottawa"* ✓.
  - **A standing-freshness note:** *"Make sure The Social Housing Registry of Ottawa always has your
    **most up to date contact information**"* — an invitation-only benefit is lost by a stale phone
    number, which is a real and quiet failure mode.
- **Catchment, per municipality:** n/a — single-tier; **and the benefit itself is Ottawa-bounded**,
  which is a catchment fact, not just an administration fact.
- **Dated facts:** the register's dollar history ($11.8M since 2020-21; $2.2M for 2024-25, ~247
  households, avg $954/month; $1.8M added 2023-24 for asylum claimants) is council-report data, not
  on the live page. Date it to the report and do not present it as current-year capacity.

---

### O140 Infant and Child Development Program (ICDP) — Ottawa/Champlain delivery
- **VERDICT:** EDIT `prog_icdp` — **but the catchment in the row is wrong and would misroute
  families in three counties**
- **Six tests:** 1 PASS. 2 PASS (`oaicd.ca/infant-child-development-program` refetched 200,
  25,174b; champlainhealthline id 211262 is the **healthline** backend). 3 **FAIL as written**,
  below. 4 PASS. 5 PARTIAL — CHEO's Access Team numbers are not restated on OAICD; the mailing
  address remains WebSearch-sourced as the row admits. 6 PARTIAL — the row's own registry caveat is
  right.
- **What moved:**
  - **THE DELIVERY AGENT IS CONFIRMED, VERBATIM AND BILINGUAL.** OAICD's province-wide directory
    lists, under the region ***"Ottawa-Carleton Region"***, exactly one entry: ***"CHEO Infant and
    Child Development Service / Service de Développement — Ottawa."*** The row's sharpening is
    right: ICDP in Ottawa sits inside CHEO, not in a separately designated agency. (Note the French
    half is *"Service de Développement"* with no "Ottawa" — the row appends it.)
  - **⚠ AND THE SAME DIRECTORY REFUTES THE ROW'S CATCHMENT.** Row: *"Champlain-region
    children's-treatment-centre catchment; sites at Ottawa, Kanata (WOCRC-hosted CTC-West), East
    Ottawa, **plus Renfrew and Cornwall** (outside this area's boundary)."* OAICD lists **separate
    ICDP programmes, run by different organisations, for the neighbouring counties**:
    **Renfrew County → "Infant and Child Development Program of Renfrew County" (Pembroke)** ·
    **Prescott-Russell United Counties → "Valoris Developmental Services-Children's Services /
    Développement Enfants" (Plantagenet)** · and Stormont, Dundas and Glengarry has its own regional
    listing. **CHEO's ICDP does not serve Renfrew or SD&G.** The row has fused CHEO's *CTC*
    catchment (Champlain-wide) with the *ICDP* catchment (Ottawa-Carleton) — the very conflation its
    own `ages` field warns against, committed one field later. A Pembroke family routed to CHEO's
    Access Team is routed to the wrong agency.
  - **The age caution in the row is correct and should be kept**: CTC-West-Ottawa's *"ages 18 and
    under"* describes the CTC as a whole, not ICDP; ICDP's cap is the provincial row's **0 to
    school entry** (`prog_icdp` carries `age_max 6`).
  - **The fax caution in the row is correct and should be kept**: 613-738-4841 is **First Words'**
    fax; do not assume shared intake.
  - **What still is not done:** CHEO's own ICDP-specific page was not located by the finder and I
    did not locate it either. The delivery fact rests on OAICD (an association directory — strong
    for existence and catchment naming, **weak for currency**, per the brief) plus a healthline
    record. **Two backends, but neither is CHEO.** Ship the EDIT as a CMSM note at `medium`, not as
    a verified operational route.
  - `prog_icdp`'s existing notes already say *"Find a program via the Ontario Association for Infant
    and Child Development (OAICD) directory or a SmartStart Hub"* — so the edit is a
    **region-naming note**, and the URL caution in that row (*"the 'infant-and-child' slug 404s"*)
    is a separate, still-valid trap.
- **Catchment, per municipality:** n/a — single-tier. **Correct catchment for this delivery agent:
  Ottawa-Carleton only.** Renfrew, Prescott-Russell and SD&G have their own ICDP providers and must
  not be folded into an Ottawa row.
- **Dated facts:** none. OAICD is undated — treat as a directory, not a currency anchor.

---

### O186 ANCHOR (Alternate Neighbourhood Crisis Response)
- **VERDICT:** SHIP-WITH-CORRECTION — **the v2 correction is right and the row still types the
  wrong URL for the fact it turns on**
- **Six tests:** 1 PASS. 2 ⚠ **the register types only `…/what-anchor`, and the boundary is not on
  it.** The City publishes a dedicated child page, `…/alternate-neighbourhood-crisis-response-
  anchor/**anchors-boundaries**` (200, 453 chars), plus `…/who-and-when-call`, `…/anchor-action`,
  `…/data-and-monitoring`, `…/testimonials`, `…/partners`. A row typed to `what-anchor` **cannot
  answer "am I inside the zone"**, which is the only question that matters at 2 a.m. 3 PASS after
  repointing. 4 PASS per the scope ruling. 5 PASS. 6 PASS.
- **What moved:**
  - **THE v2 CATCHMENT CORRECTION IS CONFIRMED AND I CAN NOW GIVE ALL FOUR SIDES, VERBATIM.** The
    row carries only the east edge. The City's boundaries page: ***"ANCHOR operates within the
    following boundaries: North: Ottawa River, Beechwood Avenue/Hemlock Road · East: St-Laurent
    Boulevard · South: Carling Avenue, ON-417, Lees Avenue · West: Island Park Drive."*** Plus a
    tool the row does not mention: *"Use the map below to check if ANCHOR is available at your
    location"* — an address lookup. The v2's diagnosis is right: the boundary is published in
    **streets**, and the ward framing is retired.
  - **⚠ THE STALE WARD FRAMING IS STILL LIVE ON THE CITY'S OWN PAGE, WHICH IS WHY THE ROW WAS
    WRONG.** The `what-anchor` page carries an embedded video whose transcript still reads
    *"**Centretown** welcomes a new service, ANCHOR … Community members **in Centretown** can call
    2-1-1."* A text extraction of `what-anchor` yields Centretown and no boundary at all. Two of
    this batch's rows (this and O027) were misled by non-body text on an octranspo/ottawa.ca page —
    a recurring class, not two accidents.
  - **⚠ "CALL 2-1-1 INSTEAD OF 9-1-1" IS NOT UNCONDITIONAL, AND THE ROW STATES IT AS IF IT WERE.**
    The `who-and-when-call` page lists the triggers — *"is experiencing a mental health and/or
    substance use crisis · threatens suicide · is behaving erratically · **is experiencing an
    overdose (If unconscious or nodding out, call 9-1-1)** · requires a well-being check · is in a
    verbal dispute · needs information or referrals"*. **The overdose carve-out is a life-safety
    exception** and must ship with the routing rule, not after it.
  - **A design feature the row omits and that reduces the cost of getting the boundary wrong:**
    *"A key component of ANCHOR is its **'No Wrong Door' approach**. If you are unsure, call 2-1-1
    and trained staff will assess the situation and connect you to the best service."*
  - **Confirmed verbatim, unchanged:** *"ANCHOR launched on **August 15, 2024**. Its services are
    available to **Ottawa residents 16+, 24/7/365**."* Free ✓. Out-of-boundary alternatives
    (9-8-8, Distress Centre 613-238-3311) are the row's, not the page's — attribute them.
  - **Still a pilot.** Verbatim: *"**Currently in its pilot phase**"* — the row does not say this,
    and a pilot is a thing that can end. Provenance: designed per the Guiding Council for Mental
    Health and Addictions' **2023** report *Transforming Mental Health and Substance Use Crisis
    Response in Ottawa*.
  - **The scope ruling is correct and I endorse it.** MHSU crisis response is in scope: for a family
    whose adult child with a developmental disability is in crisis, **who arrives at the door** is
    among the highest-stakes facts in the landscape, and precedent is already shipped twice
    (`loc_coast_halton`, `prog_coast_hamilton`).
- **Catchment, per municipality:** n/a — single-tier, but **strongly sub-city**: a rectangle roughly
  Ottawa River / Beechwood-Hemlock in the north to Carling-417-Lees in the south, Island Park Drive
  in the west to St-Laurent Boulevard in the east. **Most of Ottawa is outside it.** Any city-wide
  answer about ANCHOR is wrong for most families.
- **Dated facts:** launched **2024-08-15** (past) · Year One Update to Community Services Committee
  **2025-11-25** (past) · funded through **March 2027** via the Ministry of the Solicitor General's
  Ontario-Ottawa Agreement — phrasing that survives: *"funded to March 2027 and still in pilot; not
  confirmed beyond that date."* Mid-term evaluation expected Q2–Q3 2026 — that window is **now**, so
  treat this row as due a re-check rather than settled.

---

### O320 Therapeutic Riding Association of Ottawa-Carleton (TROtt)
- **VERDICT:** SHIP-WITH-CORRECTION — **the address and the route both change**
- **Six tests:** 1 PASS — own domain plus **CanTRA accreditation**, a recognised national federation
  (CanTRA is a member of Horses in Education and Therapy International). Two backends. 2 PASS
  (`ottawatherapeuticriding.ca/` 200 151,831b; ⚠ `/contact` and `/contact-us` are both **404** —
  the site has **no contact page**; I enumerated the real page set from
  `/sitemap.xml` → `/pages-sitemap.xml`, **17 pages**, `lastmod 2026-08-13`). 3 PASS. 4 PASS.
  5 **the row publishes the wrong mailbox**, below. 6 PASS — better than the row had it.
- **What moved:**
  - **⚠ THE ROUTE SENDS FAMILIES TO THE WRONG PROGRAMME MAILBOX.** Row: *"Phone 613-821-1844 or
    email **eal@ottawatherapeuticriding.ca** for Equine Assisted Learning; general 'Book a Visit'
    invites a call."* `eal@` is the **Equine Assisted Learning** stream. The site publishes **eight**
    mailboxes, and the one a family joining adaptive riding needs is
    ***riderintake@ottawatherapeuticriding.ca*** — it is the address printed on the
    `/therapeutic-riding` page under **"Apply"**. The others: `dir@`, `operations@`, `camps@`,
    `volcoord@`, `rhonda@`, `stacey@`. Ship `riderintake@` as the intake route.
  - **⚠ THE ADDRESS IS INCOMPLETE AND THE PLACE-NAME IS MISSING.** Row: *"6362 Bank Street (rural
    south Ottawa)"* / *"6362 Bank Street, Ottawa (per search corroboration, not independently
    reloaded)."* First-party footer, on every page: ***"6362 Bank St. Unit 1, Greely, Ontario K4P
    1J4."*** Greely is inside the City of Ottawa post-amalgamation, so "Ottawa" is not wrong — but
    **Unit 1**, **Greely** and **K4P 1J4** are what a family types into a map, and none of them were
    in the row.
  - **A SECOND PHONE NUMBER, AND IT IS THE ONE FOR THE MOST COMMON CALL.** Main line **(613)
    821-1844** ✓ confirmed. New: ***"Cancellations please contact our volunteer coordinator:
    613-857-7019 and volcoord@ottawatherapeuticriding.ca."***
  - **The row's disability quote is confirmed verbatim** — *"individuals with physical, mental, or
    developmental disabilities"* appears on the homepage, alongside the mission statement *"to
    provide accredited therapeutic horseback riding and other equine-assisted programs that enhance
    the quality of life for **persons with disabilities**."* ✓
  - **The programme structure is published and the row has none of it.** Three class types, verbatim:
    *"**Riding skills classes**: riders learn functional riding skills with therapeutic benefits …
    **Developmental classes**: encourages movement exploration and prioritizes the development of
    communication and life skills through **sensory activities and games** … **Combination
    classes**"*. And a capacity fact that answers the first question a parent asks: *"**All lessons
    have a maximum of four riders**, which allows for individualized feedback and instruction."*
    Other streams from the page set: **Ground Based Programming**, **Camp**, Para-Dressage /
    Special Olympics, and a **Sponsor-a-Participant** fund — relevant because the row says cost is
    not published, and a sponsorship route is the answer to that.
  - **CURRENCY IS NOW ESTABLISHED, contra the row's *"not independently dated this pass"***: the
    site footer reads ***"© 2026 Therapeutic Riding Association of Ottawa Carleton"*** and the
    sitemap's `lastmod` is **2026-08-13**, nine days before this read.
  - Accreditation provenance confirmed: *"In **February 2010**, TROtt was awarded Accreditation
    Status by CanTRA and we continue to be the **only accredited therapeutic riding centre in the
    Ottawa area**"*; *"providing therapeutic riding lessons … for **over 50 years**."*
- **Catchment, per municipality:** n/a — single-tier; the facility is in **Greely**, rural south
  Ottawa. There is no published catchment restriction — it is a facility, so travel distance is the
  real constraint and Greely is ~30 km from the west end.
- **Dated facts:** CanTRA accreditation since **February 2010** — continuing ("we continue to be");
  phrase as *"accredited by CanTRA since February 2010 and still the only accredited centre in the
  Ottawa area as of 2026-08-22."*

---

### O325 Hospice Care Ottawa — residential hospice care
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:** 1 PASS — own domain plus **Charitable Registration # 11896 3701 RR0001** published
  on the page (CRA = a second, governmental backend). 2 PASS (`hospicecareottawa.ca/services/
  residential-hospice-care/` refetched 200, 69,532b). 3 PASS — better than the row, below. 4 PASS.
  5 **the row has one number of nine**, below. 6 PASS.
- **What moved:**
  - **⚠ THE ROW PUBLISHES ONE PHONE NUMBER FOR A THREE-SITE SERVICE; THE PAGE PUBLISHES NINE, EACH
    LABELLED.** All verbatim:
    **May Court Hospice — 114 Cameron Avenue, Ottawa, ON K1S 0X1 · Tel 613-260-2906 · Fax
    613-260-5510** ·
    **Ruddy-Shenkman Hospice / Hein House — 110 McCurdy Drive, Kanata, ON K2L 2Z6 · Tel
    613-591-6002 · Fax 613-591-7002** ·
    **Maison de l'Est — c/o Résidence Cité Parkway, 380 ave LeBoutillier, Ottawa, ON K1K 3W3 · Tel
    613-424-6560 · Fax 613-424-6570** ·
    **General inquiries 613-680-0306, Mon–Sun 8:00–18:00.**
    The row had **no addresses at all** for three named sites.
  - **THE ROW'S ONE NUMBER IS CORRECT AND CORRECTLY LABELLED, WHICH IS WORTH SAYING** — the page
    reads *"For more information about Residence Hospice Care **at all sites**, call our
    **Admissions Coordinator at 613-796-6555**."* It is the right number for the right job. This is
    the read-the-label test passed rather than failed, and it should be recorded as such.
  - **⚠ MAISON DE L'EST IS NOT A STANDALONE BUILDING.** It is *"**c/o** Résidence Cité Parkway"* —
    hospice beds inside another residence. A family told "go to Maison de l'Est" needs the host
    building's name to find the door. It is also the **francophone site**, which makes it the
    parallel-system instance in this row.
  - **⚠ "THREE (SOON FOUR) SITES" IS NOT SUPPORTED.** The row asserts a fourth site is coming. I
    found **no fourth-site announcement** on the page. Drop the parenthesis or source it — a family
    waiting for a bed at a hospice that does not exist yet is a real harm.
  - **Catchment is stated by the organisation and is cleaner than the row's:** *"programs and
    services to people living in **the City of Ottawa**"*, and *"All services are offered at **no
    charge** to people we serve and their families."* Free confirmed twice, verbatim, including
    *"no charge to the individuals with life-limiting illnesses and their families we serve,
    therefore donations are welcomed and encouraged."*
  - **The admission criterion is confirmed verbatim and it is a triple test, all three limbs of
    which must hold:** *"Do you have a patient with a **diagnosis of a life-limiting illness**, **is
    within the last days to weeks of life** and **requires 24-hour care**?"* The row quotes it but
    frames the row as "residential hospice care"; the *last days to weeks* limb is the one that
    turns families away, and it should lead.
  - **The row's scope claim holds:** no age qualifier anywhere in the admission language — this is a
    genuinely all-ages hospice, which is why it is in scope for a working-age adult and not a
    seniors row.
  - MAiD: the page documents a **2020-05-26 board policy decision**; carry it as the organisation's
    stated position with its date, not as current practice without one.
- **Catchment, per municipality:** n/a — single-tier; **City of Ottawa**, with the Kanata site
  serving the west end and Maison de l'Est the east/francophone community.
- **Dated facts:** HTTP `Published Time` header dated the read; MAiD board decision **2020-05-26**
  (past, still the stated policy). No expiring facts.

---

### O161 Zero High-Tech visual-aid ADP vendors in Ottawa
- **VERDICT:** ABSENCE — confirmed, **and the row undercounts what IS there by three vendors**
- **Six tests:** 1 PASS (Ontario CKAN open-data, a Crown source). 2 PASS — I pulled the dataset
  itself, not the landing page: `data.ontario.ca` package *"Visual aid services"*,
  `metadata_modified` **2026-03-25T15:57:13** (exactly the row's date), resource
  `visual_aids_vendors_en_march_2026.csv`, 200, 41,732b, **198 rows**. 3 see below. 4 n/a — absence.
  5 n/a. 6 PASS — dated to March 2026.
- **What moved:**
  - **THE ABSENCE IS CONFIRMED EXACTLY, FROM THE PRIMARY DATA.** The `Device` column carries only
    two values province-wide: **`Visual Aids (Low-Tech)` — 175 rows** and **`Visual Aids
    (High-Tech)` — 23 rows**. Filtering `City == "Ottawa"` returns **5 rows, all Low-Tech**:
    *Dr. J.M.C. Martineau Optometry Professional Corporation, 19 Clarence St, K1N 5P4, 613-241-3937*
    · *Eye Institute Opticians, 501 Smyth Rd, K1H 8L6, 613-737-8794* · *Grenville Goodwin O.D., 171
    Sparks St, K1P 5B9, 613-235-6550* · *Ocutech Management Inc., 680 Montreal Rd, K1K 0T3,
    613-745-7844* · *Raman Tuli Medicine Professional Corporation, 2211 Carling Ave, K2B 7E9,
    613-226-5455*. **Zero High-Tech.** ✓
  - **⚠ BUT THE GRAIN IS WRONG, AND THAT CHANGES THE POSITIVE HALF OF THE ROW.** The row says
    *"All **5** Ottawa visual-aid vendor rows are 'Low-Tech'."* The CSV's `City` field is the
    municipality **as the vendor typed it**, and it still carries pre-amalgamation names:
    **Nepean** — *Barrhaven Optometric Centre* and *De Vries and Ladage Optometry Professional
    Corporation* — and **Orleans** — *Drs. Pogue & Trenholm*. Those three are **inside the City of
    Ottawa** (amalgamated 2001). The true count within the city is **8 Low-Tech vendors, not 5**.
    The High-Tech absence survives (all eight are Low-Tech), but a row that tells a family there
    are five vendors sends them past three nearer ones. This is the brief's "catchment comes from
    the record, not the label" failure, applied to a `City` string.
  - **THE MOST USEFUL FACT IS THE ONE THE ROW GESTURES AT WITHOUT SUPPLYING — WHERE TO GO INSTEAD.**
    The row says only that a family *"must go outside the city"*. The nearest High-Tech visual-aid
    vendor in eastern Ontario is ***Altair Electronics Ltd., Kingston*** — the only one east of
    Toronto in the whole dataset, ~2 hours from Ottawa. Province-wide the 23 High-Tech vendors sit
    in Toronto (6), Windsor (3), London (2), Waterloo (2), and one each in Sudbury, Belleville,
    Kingston, Port Elgin, Hamilton, Mississauga, Kapuskasing and St Catharines. **This is a scarce
    device class everywhere, not an Ottawa gap** — and saying so is more honest and more useful
    than framing it as an Ottawa deficiency.
  - **A structural note for whoever models ADP vendors:** a vendor can hold **both** classes —
    Altair Electronics appears twice for Kingston, once Low-Tech and once High-Tech. The rows are
    vendor-×-device pairings, not vendors. Do not de-duplicate by name.
  - **Francophone:** the province publishes a parallel French resource
    (`visual_aids_vendors_fr_march_2026.csv`) — the vendor list is bilingually published, which is
    a small but real instance of the parallel-system pattern.
- **Catchment, per municipality:** n/a — single-tier, but this row is the case where **the
  amalgamated municipality names matter**: Ottawa, Nepean and Orleans are all the City of Ottawa in
  this dataset, and Gatineau (Quebec) is out of scope entirely.
- **Dated facts:** dataset `metadata_modified` **2026-03-25**; resource filename says *March 2026*.
  Phrase as *"as published in the province's March 2026 vendor list"* — vendor lists churn, and the
  absence must be dated to its snapshot, not asserted as permanent.

---

### O203 Ontario-wide OPSEU community/developmental-services strike from 2026-05-25
- **VERDICT:** EDIT — **a dated refresh trigger, not a row**; the row's own framing is right and
  its dated facts have moved
- **Six tests:** n/a in the usual sense — this is not a service. 1 PASS (the strike is real and
  reported across independent outlets and the union's own site). 6 PASS.
- **What moved:**
  - **THE OWNER'S LABOUR-DISRUPTION RULING IS CORRECTLY APPLIED AND I ENDORSE IT.** This does not go
    into rows and it does **not** downgrade any Ottawa agency's confidence. The agencies exist and
    are current regardless of whether their staff are on a picket line. Nothing in this batch —
    OCAPDD, L'Arche Ottawa, Tamir, AISO, SCS — should be marked lower-confidence because of it.
  - **⚠ THE COUNT OF SETTLED AGENCIES HAS CHANGED SINCE THE ROW WAS WRITTEN.** Row, as of 2026-08-06:
    *"still running … with ~21 agencies on picket lines (**two**, in Hamilton and Peterborough, had
    settled)."* As of this verification the settled list is **three**: **Lynwood Charlton Centre**
    (Hamilton) and **Community Living Trent Highlands** (Peterborough) via mediation-arbitration,
    plus **Central West Specialized Developmental Services** (Oakville, OPSEU Local 249), settled
    after two days of mediation. Roughly **21 agencies remain on picket lines**. The strike is
    **still running** as of 2026-08-22 — three months in.
  - **THE PHRASING THAT SURVIVES ITS DATE.** Not *"a strike began on 25 May 2026"* and not *"the
    strike is over"*, but: ***"A province-wide OPSEU strike at community and developmental services
    agencies began 25 May 2026 and was still running on 22 August 2026, with roughly 21 agencies
    still out and three settled. Whether any specific agency is affected must be checked against
    that agency, not assumed."***
  - **THE CATCHMENT CAVEAT IN THE ROW IS THE IMPORTANT PART AND IT HOLDS.** Picketing was confirmed
    in the **Ottawa Valley / Renfrew–Arnprior** — inside DSO Eastern Region's catchment (see O153:
    the region spans Ottawa, SD&G, Prescott-Russell and Renfrew) but **not confirmed inside the City
    of Ottawa**. None of the three settled agencies, and none of the named struck agencies I found
    (Surrey Place, Sistering, Aptus Treatment Centre, Salvation Army Broadview Village), is in
    Ottawa. Do not write an Ottawa service disruption from a provincial strike.
  - Scale confirmed: ~4,000–4,500 OPSEU-represented workers; demands are retroactive Bill 124 pay
    redress and stable funding. ✓
- **Catchment, per municipality:** n/a — provincial, agency-by-agency. The only Ottawa-region
  confirmation is Renfrew County, which is **outside the City**.
- **Dated facts:** as above. Set the refresh trigger on this and re-read it before any Ottawa
  developmental-services agency is deep-dived in the next 6–12 months.

---

### O346 No Ottawa "Blue Envelope"-style police communication-card program
- **VERDICT:** ABSENCE — confirmed, **but the row's method URL is dead and I re-derived it**
- **Six tests:** 1 n/a — absence. 2 ⚠ **the row's evidence URL no longer exists.** OPS has
  restructured: `/en/safety-and-crime-prevention/community-safety-and-well-being.aspx` returns a
  **50,750-byte HTTP 404** — a textbook "a body is not a status", and large enough that a
  size-based check would call it healthy. The live path is
  `/en/**community-safety-and-crime-prevention**/community-safety-and-well-being/` (200, 21,317b).
  3 PASS (OPS jurisdiction = City of Ottawa). 4 n/a. 5 n/a. 6 PASS.
- **What moved:**
  - **THE ABSENCE IS CONFIRMED BY A BETTER METHOD THAN THE ROW USED — an own-site sitemap
    enumeration rather than a nav walk.** `ottawapolice.ca/sitemap.xml` (200, 11,766b) contains
    exactly two children under Community Safety and Well-Being — `/connect-protect/` and
    `/operation-access/` — and **no page matching a communication card, a Blue Envelope, an autism
    driver programme, or any equivalent**. The strings *"Blue Envelope"*, *"communication card"* and
    *"autis…"* return **zero hits** on the CSWB page. Grain: *a police communication-card programme
    branded or operated by Ottawa Police Service for autistic or developmentally disabled drivers.*
    Method: OPS's own sitemap plus its own CSWB page, 2026-08-22.
  - **⚠ THE ROW OVER-READS OPERATION ACCESS.** Row: *"OPS's own … page lists full vulnerable-persons
    support set (Connect Protect + Operation Access)"*. Operation Access, verbatim: *"This program
    helps our **officers and other first responders access apartments and multi-d[welling
    buildings]**."* That is a **building-key programme for responders**, not a vulnerable-persons
    service. Only Connect Protect belongs in the substitute set.
  - **Connect Protect is confirmed and its operator is the important part:** *"The Ottawa Police
    Service (OPS) is **partnered with MedicAlert Foundation Canada** … MedicAlert Connect Protect
    service aims to enhance the safety of the most vulnerable [individuals] in our community."* So
    the functional substitute is a **MedicAlert subscription**, i.e. it has a third-party enrolment
    path and, in general, a fee — materially different from a free card handed out by a police
    service. That difference should ship with the absence.
  - **AN OPS UNIT NEITHER PASS NAMED, AND IT IS IN-POPULATION:** the **Elder and Vulnerable Adult
    Investigations Section**, a standing investigative unit at
    `/en/sections-and-units/investigative-units/elder-vulnerable-adult-investigations-section/`.
    Worth carrying as routing knowledge for a family facing abuse or exploitation of a disabled
    adult — this is the "no programme keyed to this modality is not no help available" rule applied
    properly.
  - The row's *"WebSearch found only U.S. jurisdictions"* is consistent with what I see; Blue
    Envelope programmes are largely a US state-DMV construct.
- **Catchment, per municipality:** n/a — single-tier; OPS's jurisdiction is the City of Ottawa.
- **Dated facts:** none. But **record the site restructure as a URL-freshness trigger** — every
  `ottawapolice.ca/en/safety-and-crime-prevention/*.aspx` URL anywhere in our data is now dead.

---

### O359 MFS-NCR Sensory Lending Library
- **VERDICT:** SHIP-WITH-CORRECTION — **the page is alive on a migrated domain; the register's
  contact address does not match it**
- **Six tests:**
  1. *Entity* — Military Family Services, National Capital Region, under **CFMWS** (Canadian Forces
     Morale and Welfare Services). PASS.
  2. *URLs* — ⚠ **the register types `urls: not stated`, and the host has moved.**
     `cafconnection.ca/National-Capital-Region/…/Sensory-Lending-Library.aspx` no longer resolves —
     it lands on `cfmws.ca/National-Capital-Region/`, and `cfmws.ca/National-Capital-Region/
     Family-Services` is a **404 (24,678 bytes — another large 404)**. I recovered the real page
     from `cfmws.ca/sitemap.xml` (147,943b, fetched with `--http1.1`): ***https://cfmws.ca/
     national-capital-region/military-family-services/family-navigation/sensory-lending-library***
     — **200, 36,073 bytes, real body.** PASS after repointing.
  3. *Catchment* — National Capital Region; gate is military affiliation, not residence. PASS.
  4. *In-population* — verbatim: *"adults and children who are members of military families"* —
     assistive devices and sensory equipment. PASS.
  5. *Contact* — ⚠ **conflict**, below. PARTIAL.
  6. *Current operation* — *"© 2026 CFMWS"* on the live page. PASS.
- **What moved:**
  - **THE INVENTORY IS CONFIRMED VERBATIM AND THE REGISTER HAS IT EXACTLY** — all twelve categories,
    in order: *Fidget Items · Classroom · Focus · Homework Aids · Deep Pressure Therapy · Sensory
    Processing · Weighted Items · Gross and Fine Motor Aids · Sleeping Aids · Sensory Lights ·
    Auditory Items · Assistive Devices.* So is the borrowing rule: *"Once a user is registered, they
    can reserve and sign-out **3 items at a time for a 2-week period**."*
  - **⚠ "OVER 100 ITEMS AVAILABLE TO ALL MILITARY FAMILIES" IS NOT ON THE LIVE PAGE.** The register
    quotes it; the current page does not contain it. It was presumably on the retired
    `cafconnection.ca` version. **Do not ship the item count** — ship the categories, which are
    current.
  - **⚠ THE CONTACT ADDRESS IS IN CONFLICT, AND THE DIFFERENCE IS A TWO-LETTER TRANSPOSITION — THE
    QUIETEST KIND OF FAILURE.** Register: ***mfsncr-sensorylibrary@cfmws.com***. The live page's own
    contact block, under **Family Navigation**, reads ***"Contact msfncr@cfmws.com"*** — **msf**,
    not **mfs**, and no `-sensorylibrary` suffix. One of these is wrong and a mistyped mailbox
    bounces silently or, worse, does not bounce. **Ship the page's address with the conflict flagged
    to `notes/phone_ledger.md`**, and have someone confirm before it reaches a caregiver.
  - **THE BIGGER FIND IS THE PARENT PAGE, AND NEITHER PASS SAW IT.** The library sits under
    ***Family Navigation — "Supporting navigation of services and resources"***, whose own copy
    reads: *"Reach out to our main inbox to find out **what community resources are available to you
    and your family in the National Capital Region**."* MFS-NCR runs a **navigation service** for
    military families in Ottawa — structurally the same job this project does, for a defined
    population. That is worth a row of its own, not a footnote under a lending library.
  - **The page publishes three distinct actions the register does not record**: *"Register for the
    Library"*, *"**Visit the Library**"* and *"Meet with our Team"* — so there is a **physical
    location**, which the register's Microsoft-Forms-only framing hides. The address is not in the
    page text; get it from "Visit the Library".
  - **Adjacent MFS-NCR services found in the same sitemap subtree, several directly caregiver-facing
    and none of them carried anywhere**: a **Veterans** stream including ***care-for-the-caregiver***,
    ***COPE (Couples Overcoming PTSD Everyday)***, Legion Family Support and Mental Health First Aid;
    plus *goodnight-bags*, *child-care-in-the-ncr*, *deployment-support-for-families*, and
    *celebrating-the-military-children-in-ncr*.
  - The site is bilingual (FR toggle; the French estate is `sbmfc.com`).
  - **Why this is no longer thin:** the operator's own page loads, the eligibility sentence and the
    borrowing rule are verbatim first-party, and the currency stamp is 2026. The only unresolved
    items are the item count (dropped) and the mailbox (flagged).
- **Catchment, per municipality:** n/a — single-tier for Ottawa, but the real gate is **military
  family membership**, and the geography is the **National Capital Region**, which crosses into
  Gatineau, Quebec. Not an Ottawa-residency service, and a Quebec-side military family is served by
  it while being outside V1's Ontario scope.
- **Dated facts:** *"© 2026 CFMWS"* — current, non-expiring. **Record the `cafconnection.ca →
  cfmws.ca` migration as a URL-freshness trigger** for every other row pointing at cafconnection.

---

### O379 The READ Initiative — verified absence as a family-facing service
- **VERDICT:** ABSENCE — confirmed, **and the finder's precise claim is right to the word**
- **Six tests:** 1 n/a — absence. 2 PASS — `carleton.ca/accessibility-institute/` 200 (27,279b) and
  `/about/` **302s to `/about-us/`** 200 (26,411b); note the redirect, since typing `/about/` in a
  row would be fragile. 3 n/a. 4 **this is the finding** — see below. 5 n/a. 6 PASS.
- **What moved:**
  - **THE FINDER'S CLAIM IS CONFIRMED EXACTLY, WHICH IS UNUSUAL AND WORTH RECORDING.** The register
    says the READ name *"now only survives as a historical reference on the Institute's own
    'About/Onley Initiative' page."* That is precisely what I found. The **main Institute page**
    carries no mention of READ at all — its nav is About / Research (Projects and Initiatives,
    Active, Completed) / Training (Training and Certifications, **Professional Education for
    Accessibility Competence, PEAC 100, PEAC 200**), and its own copy speaks only of *"Accessibility
    Institute continues Carleton University's commitment to advancing accessibility"* and being
    *"steadfastly focused on a barrier-free future."* The **About-us page** is where the history
    lives: *"**READ Initiative (Research, Education, Accessibility, and Design)**"*, *"[David] Onley
    announced the creation of the READ Initiative"*, *"the **Onley Initiative** or DCOI, the first
    major project to be led by REA[D]"*, and the renaming sentence: *"…it became **Accessibility
    Institute** in recognition [of]…"*. Historical reference only, on the About page, exactly as
    stated.
  - **THE ABSENCE, AT ITS GRAIN:** *no family-facing disability service is offered by the READ
    Initiative or its successor.* The Accessibility Institute is a **research, policy and
    professional-training unit** — its outward-facing product is PEAC, a certification for
    professionals, not a service a caregiver can be referred to. That is the shippable finding.
  - **⚠ AND IT IS NOT "NO HELP AT CARLETON."** The brief's universal-service rule applies: Carleton,
    like every Ontario university, runs a **student accessibility office** that serves enrolled
    students with disabilities. The absence here is about *this named unit*, not about the
    university. A future sweep reading "READ Initiative — absent" must not conclude Carleton offers
    nothing; record the distinction so it cannot.
  - **The `already_carried` grep in the register is sound**: `READ Initiative|Accessibility
    Institute|Onley Initiative` → 0 hits in `data/local_resources.csv` and `data/programs.csv`,
    which is the expected result for an absence.
  - **Confidence:** the register carries `medium` with *"finder's confidence note: not stated"*. On
    the evidence I loaded, the *existence and rebranding* facts are **high**; only the "no
    family-facing service" conclusion rests on reading a nav, and I read the full page set, so it
    is defensible. Upgrade the rebranding to high; leave the service conclusion at medium-high.
- **Catchment, per municipality:** n/a — a university unit, not a geographic service.
- **Dated facts:** the READ → Accessibility Institute rename is undated on the About page; do **not**
  invent a year. Phrase as *"the READ Initiative was renamed the Accessibility Institute; the READ
  name survives only as history on the Institute's About page, read 2026-08-22."*

---

### O394 No local nonprofit door in Ottawa for DTC (T2201) completion or RDSP opening
- **VERDICT:** ABSENCE — accepted, at `medium-high`, **with the grain tightened**
- **Six tests:** 1 n/a. 2 n/a — no URLs typed, correctly, for an absence. 3 the grain is the
  catchment; see below. 4 n/a. 5 n/a. 6 method dated 2026-08-21, re-read 2026-08-22.
- **What moved:**
  - **THE METHOD IS THE STRONGEST IN THIS BATCH AND SHOULD BE HELD UP AS THE PATTERN.** It is an
    **enumerated provider set** — a legal clinic, two financial-empowerment organisations, the
    City's own umbrella page, the DSO/Passport delivery chain, the largest local
    developmental-services agency, and a private accountancy firm included deliberately as a
    **negative control** — with own-site reads on six of seven and the seventh (OCAPDD) closed on
    retry via a browser. That is "own-site leg over the named-and-checked list", done properly, with
    a control. It is a verified absence, not a fetch-only "not found".
  - **THE GRAIN IS EXACTLY RIGHT AND MUST SHIP VERBATIM:** *"a local agency in Ottawa that
    **actively helps complete** a DTC application or open an RDSP, as distinct from an organisation
    that merely **mentions** these programs exist."* Almost every body in the sector does the
    second. That distinction is the whole finding.
  - **⚠ ONE ADDITION FROM MY OWN WORK THAT NARROWS IT FURTHER, AND IT CUTS AGAINST THE ABSENCE
    SLIGHTLY.** CLSO (O108) publishes **"Health and Disability"** and **"Income Assistance"** as
    *services*, not merely information, and its financial-eligibility page names **CPP** and **WSIB**
    recipients as automatically qualifying. A legal clinic that does disability-benefit work is the
    closest thing in Ottawa to a DTC door, and the enumeration included "a legal clinic" without
    naming which. **Before this absence is treated as settled, confirm with CLSO directly whether
    DTC/T2201 assistance falls inside their retainer.** I could not settle it from their site, which
    lists matter types but not forms. Keep the absence, lower the confidence one notch, and log the
    question.
  - **THE ONE THING THAT DOES EXIST IS CORRECTLY NAMED AND CORRECTLY QUALIFIED:** the **GAIN
    Programme**, found by `07_browser` on an unrelated thread — **national, not Ottawa-specific**.
    An absence row that names the national alternative is doing its job; keep it.
  - **The tooling warning in the register should be preserved and promoted**: the finder flagged
    **two WebSearch-summary hallucinations** on this axis. That belongs in the method notes, not
    buried in a row's rationale — a search summary asserting a local DTC clinic that does not exist
    is precisely how a false SHIP enters this pile.
- **Catchment, per municipality:** n/a — single-tier; the grain is *"a local agency in Ottawa"*,
  which is the correct grain for a single-tier city. It does **not** claim anything about eastern
  Ontario, and should not be read that way.
- **Dated facts:** none. Own-site sweep dated 2026-08-21.

---

### O489 Le P'tit Bonheur (Loisirs inclusifs, City of Ottawa)
- **VERDICT:** EDIT — fold into **O243** as `AMEND-O243`; **ship the programme, NOT the activity
  codes**
- **Six tests:** 1 PASS — a City of Ottawa recreation programme, evidenced by a City flyer hosted by
  SCS (the DSOER administering agency). 2 PASS with a caveat: I refetched
  `scsonline.ca/wp-content/uploads/2025/07/Ce-programme.pdf` — **200, 378,730 bytes,
  application/pdf, 1 page** — byte-identical in size to the register's fetch, and extracted the text
  myself. ⚠ **no ottawa.ca page for this programme was located by either pass.** 3 PASS. 4 PASS.
  5 PASS. 6 **WEAK — this is the whole problem**, below.
- **What moved:**
  - **EVERY QUOTED FACT IN THE AMENDMENT IS CONFIRMED VERBATIM FROM THE PDF.** The eligibility
    sentence: ***"Ce programme de loisirs sociaux récréatifs de jour s'adresse aux adultes ayant des
    déficiences développementales et cognitives, qui seront invités à prendre part à une variété
    d'activités telles que les sports, les jeux, la cuisine et le bricolage. Les nouveaux
    participants devront passer par une évaluation préalable."*** Hours ***"Du lundi au vendredi de
    9h à 15h"***. Venue ***"Centre communautaire Richelieu-Vanier, 300, avenue des Pères-Blancs,
    Ottawa, Ontario"***. Registration ***"Rendez-vous à inscription.ottawa.ca ou rendez-vous dans une
    installation de la Ville d'Ottawa"***. Contacts ***loisirsinclusifs@ottawa.ca*** and ***Celia
    Lounas, Administratrice de programme, 613-769-2046, celia.lounas@ottawa.ca***. Nothing to
    correct.
  - **⚠ THE ACTIVITY CODES DESCRIBE THE 2024–25 SEASONS AND MUST NOT SHIP.** The PDF's own season
    headers are ***"Automne — mardi le 3 septembre 2024"*** and ***"Hiver — lundi le 6 janvier
    2025"***, and its internal document stamp is ***202406-12*** — produced in **June 2024**. It was
    re-hosted to scsonline.ca in **July 2025**. So the newest dated artifact for this programme is
    **two seasons old**, and the twelve activity codes (112487, 112512–112516 for Automne;
    112517–112522 for Hiver) are **stale registration codes for terms that have ended**. A caregiver
    given code 112516 in August 2026 will not find a class. **Ship the programme, the venue, the
    hours, the eligibility gate, the prior-assessment requirement and the two contacts; drop the
    codes and say "check inscription.ottawa.ca for the current season's codes."**
  - **The prior-assessment requirement is the operational gate and should lead the row:** *"Les
    nouveaux participants devront passer par une évaluation préalable"* — you cannot simply register
    online as a new participant; there is an assessment first. That sits alongside O032's *"Contact
    for intake before registering"* pattern for City inclusive-recreation programmes.
  - **⚠ COST IS UNVERIFIED AND THE AMENDMENT SAYS SO CORRECTLY.** No fee is printed on the flyer.
    City recreation fees and **Ottawa Hand in Hand** (O009, $185/person/year) would apply — link the
    two rows rather than leaving cost blank.
  - **THIS IS THE FRANCOPHONE PARALLEL SYSTEM IN ITS PUREST FORM.** A City of Ottawa adult
    developmental-disability day-recreation programme, published only in French, at a francophone
    community centre, administered by a City officer with a French job title, and reachable through
    a French-named City mailbox (`loisirsinclusifs@ottawa.ca`). It is **not** on the English
    Inclusive Recreation grid I read for O032. A family that searches ottawa.ca in English will not
    find it. That is the finding, and it validates the Ottawa addendum's rule at row level.
  - **⚠ Note on how it was found:** via a **PDF hosted on a third-party site (SCS)**, not on
    ottawa.ca. The register also records that `211ontario.ca/service/95591449/` returned a
    **757-byte "Verification" interstitial** — a blocked-200, and in any case 211 is not a discovery
    instrument. So the corroboration here is **one document**, republished. Confirm against
    inscription.ottawa.ca before shipping the codes — which is another reason not to ship them.
- **Catchment, per municipality:** n/a — single-tier. Delivered at one site, **Centre communautaire
  Richelieu-Vanier** in Vanier, east-central Ottawa. Not city-wide in practice.
- **Dated facts:** ⚠ the load-bearing one. Phrasing that survives: ***"the programme's published
  flyer describes the autumn 2024 and winter 2025 seasons; the activity codes in it have expired and
  the current season's codes must be looked up on inscription.ottawa.ca."*** **Not** "the programme
  runs Monday to Friday with codes 112487–112522."

---

### O147 City-funded (non-OHA) CSS program under the Community Funding Framework, beyond Snow Go / Hand in Hand
- **VERDICT:** REJECT as an absence — **do not ship; it is a research question wearing an absence's
  clothes**
- **Six tests:** 1 n/a. 2 **FAIL** — `urls: n/a`, and no source was opened. 3 the grain is stated
  but never tested at it. 4 n/a. 5 n/a. 6 **FAIL** — *"currency_evidence: none cited"*.
- **If REJECT — the evidence, not the impression:**
  - **THE FINDER DISOWNS IT IN ITS OWN RATIONALE.** Verbatim: *"explicitly **NOT a settled absence**
    since CFF annual-report PDFs and EORC's own site **were not opened**"*, with
    `[finder's confidence note: low-medium]` and `confidence: medium-low`. The brief is explicit:
    *"A fetch-only 'not found' is NOT a verified absence"* — this is weaker than that. **Nothing was
    fetched at all.** It is a pointer in a hunt-record highlights section, extracted mechanically
    into the register as though it were a finding.
  - **AND THE URL EVIDENCE WOULD HAVE BEEN DEAD ANYWAY.** The City has **relocated the Community
    Funding subtree**. I tried three plausible paths —
    `/en/business/funding-and-grants/community-funding`,
    `/en/business/grants-and-funding/community-funding`,
    `/en/family-and-social-services/housing-and-homelessness/community-funding`,
    `/en/family-and-social-services/housing-and-homelessness/community-funding-framework` and
    `/en/family-and-social-services/housing-and-homelessness/funding-opportunities` — and **all five
    return a genuine rendered 404** (`Title: Page not found | City of Ottawa`, redirecting to
    `/en/system/404`), not a challenge stub. The subtree has moved and I did not find where to. So any absence written against a remembered CFF URL is an artifact of relocation,
    not of a service not existing. Per the wave brief's own warning: **check the new location before
    writing an absence.**
  - **THE ABSENCE IS ALSO CONTRADICTED IN SPIRIT BY MY OWN O016 WORK.** The claim is that no
    City-funded, CFF-branded adult day programme, homemaking service or medical-transportation
    service exists beyond Snow Go and Hand in Hand. But the City's snow page names **nine community
    support agencies** under contract, and their own sites publish exactly those services —
    **SEOCHC** runs housekeeping, home maintenance, respite, caregiver support, LunchAbility and
    **medical transportation** (O247); **OWCS** runs an **Adult Day Program**, homemaking, home
    maintenance, transportation and medical appointments (O285). Whether those are CFF-funded or
    Ontario-Health-at-Home-funded is exactly the question the absence claims to have answered, and
    it is answerable — from the agencies' own funding pages and the City's funding registry — but it
    was not answered.
  - **What to do instead of shipping it:** keep it as an open research item with the grain intact,
    and route it to whoever maps the City's Community Funding Framework. The right first sources are
    OWCS's own **"Funding"** page and SEOCHC's **"About Us"**, both of which exist and neither of
    which was opened.
- **Catchment, per municipality:** n/a — single-tier; the grain was "City of Ottawa Community
  Funding Framework", which is the right grain. The failure is method, not grain.
- **Dated facts:** none, and that is part of the problem.
